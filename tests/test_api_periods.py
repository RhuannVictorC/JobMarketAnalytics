
import requests
import time

url = "https://www.joonow.com/api/v1/jobs"

periods = [1, 2, 3, 7]

with requests.Session() as session:
    for days in periods:
        params = {
            "country": "BR",
            "days": days,
            "sort": "date",
            "limit": 1
        }

        response = session.get(
            url,
            params=params,
            timeout=30
        )

        response.raise_for_status()

        data = response.json()

        print(f"\nÚltimos {days} dias:")
        print(f"Total informado: {data.get('total')}")
        print(
            "Total é limite inferior:",
            data.get("totalIsLowerBound")
        )

        time.sleep(6.2)
