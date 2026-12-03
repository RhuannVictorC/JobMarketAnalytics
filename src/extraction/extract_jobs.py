
import json
import time
from pathlib import Path
from datetime import datetime, timezone

import requests


PROJECT_ROOT = Path(__file__).resolve().parents[2]
API_URL = "https://www.joonow.com/api/v1/jobs"

PAGE_SIZE = 50
MAX_PAGES = 50
REQUEST_INTERVAL = 6.2


def extract_jobs(days=None):
    params = {
        "country": "BR",
        "limit": PAGE_SIZE
    }

    # Quando days for informado, realiza uma busca incremental.
    if days is not None:
        params["days"] = days
        params["sort"] = "date"

    all_jobs = []
    cursor = None
    pages_fetched = 0
    page_data = {}

    with requests.Session() as session:

        while pages_fetched < MAX_PAGES:

            request_params = params.copy()

            if cursor:
                request_params["cursor"] = cursor

            if pages_fetched > 0:
                print("Aguardando intervalo entre requisições...")
                time.sleep(REQUEST_INTERVAL)

            response = session.get(
                API_URL,
                params=request_params,
                timeout=30
            )

            response.raise_for_status()

            page_data = response.json()

            if (
                not isinstance(page_data, dict)
                or not isinstance(page_data.get("data"), list)
            ):
                raise ValueError(
                    "Formato inesperado na resposta da API."
                )

            all_jobs.extend(page_data["data"])
            pages_fetched += 1

            print(
                f"Página {pages_fetched}: "
                f"{len(page_data['data'])} vagas recebidas."
            )

            cursor = page_data.get("nextCursor")

            if not cursor:
                break

    data = page_data.copy()
    data["data"] = all_jobs
    data["nextCursor"] = cursor

    output_dir = PROJECT_ROOT / "data" / "raw"
    output_dir.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now(timezone.utc).strftime(
        "%Y%m%d_%H%M%S"
    )

    output_file = output_dir / f"jobs_{timestamp}.json"

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(
            data,
            file,
            ensure_ascii=False,
            indent=4
        )

    print("\nExtração concluída!")
    print(f"Páginas consultadas: {pages_fetched}")
    print(f"Total de vagas recebidas: {len(all_jobs)}")

    if days is not None:
        print(f"Filtro incremental: últimos {days} dias.")

    if cursor:
        print(
            "Atenção: o limite de páginas foi atingido. "
            "Ainda existe um cursor para continuar a consulta."
        )

    print(f"Arquivo salvo em: {output_file}")

    return output_file


if __name__ == "__main__":
    extract_jobs()
