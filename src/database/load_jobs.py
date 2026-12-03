
from pathlib import Path

import pandas as pd

from sqlalchemy import (
    MetaData,
    Table,
    Column,
    String,
    Text,
    Boolean,
    DateTime,
    Numeric,
)
from sqlalchemy.dialects.mysql import insert as mysql_insert

from src.database.connection import get_engine


PROJECT_ROOT = Path(__file__).resolve().parents[2]

BATCH_SIZE = 500

metadata = MetaData()

jobs_table = Table(
    "jobs",
    metadata,
    Column("id", String(50), primary_key=True),
    Column("title", Text),
    Column("url", Text),
    Column("apply_url", Text),
    Column("work_model", String(50)),
    Column("remote", Boolean),
    Column("remote_scope", String(50)),
    Column("remote_regions", Text),
    Column("remote_countries", Text),
    Column("employment_type", String(50)),
    Column("seniority", String(50)),
    Column("language", String(10)),
    Column("posted_at", DateTime),
    Column("valid_through", DateTime),
    Column("updated_at", DateTime),
    Column("native", Boolean),
    Column("company_id", String(50)),
    Column("company_name", String(255)),
    Column("company_url", Text),
    Column("company_logo", Text),
    Column("location_city", String(150)),
    Column("location_region", String(10)),
    Column("location_country", String(2)),
    Column("salary_min", Numeric(12, 2)),
    Column("salary_max", Numeric(12, 2)),
    Column("salary_currency", String(3)),
    Column("salary_period", String(30)),
)


def load_jobs(input_file=None):

    # 1. Definir o arquivo de entrada
    if input_file is None:
        input_dir = PROJECT_ROOT / "data" / "processed"
        csv_files = list(input_dir.glob("jobs_processed_*.csv"))

        if not csv_files:
            raise FileNotFoundError(
                "Nenhum CSV processado encontrado."
            )

        input_file = max(
            csv_files,
            key=lambda file: file.stat().st_mtime
        )

    input_file = Path(input_file)

    # 2. Ler o CSV
    df = pd.read_csv(input_file)

    # 3. Padronizar os nomes das colunas
    df = df.rename(columns={
        "applyUrl": "apply_url",
        "workModel": "work_model",
        "employmentType": "employment_type",
        "postedAt": "posted_at",
        "validThrough": "valid_through",
        "updatedAt": "updated_at",
        "company.id": "company_id",
        "company.name": "company_name",
        "company.url": "company_url",
        "company.logo": "company_logo",
        "location.city": "location_city",
        "location.region": "location_region",
        "location.country": "location_country",
        "remote.scope": "remote_scope",
        "remote.regions": "remote_regions",
        "remote.countries": "remote_countries",
        "salary.min": "salary_min",
        "salary.max": "salary_max",
        "salary.currency": "salary_currency",
        "salary.period": "salary_period",
    })

    # 4. Converter datas para datetime sem fuso horário
    date_columns = [
        "posted_at",
        "valid_through",
        "updated_at"
    ]

    for column in date_columns:
        df[column] = (
            pd.to_datetime(
                df[column],
                errors="coerce",
                utc=True
            )
            .dt.tz_localize(None)
        )

    # 5. Converter valores booleanos
    for column in ["remote", "native"]:
        df[column] = df[column].map({
            True: True,
            False: False,
            "True": True,
            "False": False,
        })

    # 6. Converter valores ausentes para None
    df = df.astype(object).where(pd.notna(df), None)

    records = df.to_dict(orient="records")

    # 7. Criar tabela e carregar dados em lotes
    engine = get_engine()

    try:
        metadata.create_all(engine)

        total_batches = (
            (len(records) + BATCH_SIZE - 1) // BATCH_SIZE
        )

        with engine.begin() as connection:

            for start in range(0, len(records), BATCH_SIZE):

                batch = records[start:start + BATCH_SIZE]

                statement = mysql_insert(jobs_table).values(batch)

                update_values = {
                    column.name: statement.inserted[column.name]
                    for column in jobs_table.columns
                    if column.name != "id"
                }

                statement = statement.on_duplicate_key_update(
                    **update_values
                )

                connection.execute(statement)

                current_batch = start // BATCH_SIZE + 1

                print(
                    f"Lote {current_batch}/{total_batches} "
                    f"concluído: {len(batch)} vagas."
                )

        print("\nCarga concluída!")
        print(f"Arquivo utilizado: {input_file}")
        print(f"Registros processados: {len(records)}")
        print(f"Lotes executados: {total_batches}")

        return len(records)

    finally:
        engine.dispose()


if __name__ == "__main__":
    load_jobs()
