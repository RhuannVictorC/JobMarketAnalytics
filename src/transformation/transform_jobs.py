
import json
from pathlib import Path
from datetime import datetime

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[2]


def transform_jobs(input_file=None):
    # 1. Definir o arquivo de entrada
    if input_file is None:
        input_dir = PROJECT_ROOT / "data" / "raw"
        json_files = list(input_dir.glob("jobs_*.json"))

        if not json_files:
            raise FileNotFoundError("Nenhum arquivo JSON encontrado.")

        input_file = max(json_files, key=lambda file: file.stat().st_mtime)

    input_file = Path(input_file)

    # 2. Ler os dados
    with open(input_file, "r", encoding="utf-8") as file:
        data = json.load(file)

    jobs = data.get("data")

    if not isinstance(jobs, list):
        raise ValueError("Formato inesperado na resposta JSON.")

    # 3. Normalizar os dados
    df = pd.json_normalize(jobs)

    # 4. Remover a coluna salary original
    if "salary" in df.columns:
        df = df.drop(columns=["salary"])

    # 5. Remover vagas duplicadas
    if "id" in df.columns:
        df = df.drop_duplicates(subset=["id"])
    else:
        raise ValueError("A resposta não contém a coluna 'id'.")

    # 6. Padronizar campos de texto
    text_columns = [
        "title",
        "workModel",
        "employmentType",
        "seniority",
        "language",
        "company.name",
        "location.city",
        "location.region",
        "location.country",
    ]

    for column in text_columns:
        if column in df.columns:
            df[column] = df[column].apply(
                lambda value: value.strip() if isinstance(value, str) else value
            )

    # 7. Converter campos de data
    date_columns = ["postedAt", "validThrough", "updatedAt"]

    for column in date_columns:
        if column in df.columns:
            df[column] = pd.to_datetime(
                df[column],
                errors="coerce",
                utc=True
            )

    # 8. Converter campos numéricos de salário
    salary_columns = ["salary.min", "salary.max"]

    for column in salary_columns:
        if column in df.columns:
            df[column] = pd.to_numeric(df[column], errors="coerce")

    # 9. Criar diretório de destino
    output_dir = PROJECT_ROOT / "data" / "processed"
    output_dir.mkdir(parents=True, exist_ok=True)

    # 10. Exportar CSV
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_file = output_dir / f"jobs_processed_{timestamp}.csv"

    for column in ["remote.regions", "remote.countries"]:
        if column in df.columns:
            df[column] = df[column].apply(
                lambda value: json.dumps(value, ensure_ascii=False)
                if isinstance(value, (list, dict))
                else value
            )

    df.to_csv(output_file, index=False, encoding="utf-8")

    # 11. Relatório
    print("Transformação concluída!")
    print(f"Arquivo de entrada: {input_file}")
    print(f"Vagas processadas: {len(df)}")
    print(f"Colunas: {len(df.columns)}")
    print(f"Arquivo salvo em: {output_file}")
    print("\nValores ausentes por coluna:")
    print(df.isna().sum())

    return output_file


if __name__ == "__main__":
    transform_jobs()
