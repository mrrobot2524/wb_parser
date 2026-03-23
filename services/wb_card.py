import requests


def fetch_product_detail(nm_id):
    url = f"https://wbx-content-v2.wbstatic.net/ru/{nm_id}.json"

    try:
        response = requests.get(url, timeout=10)

        if response.status_code != 200:
            print(f"Нет карточки: {nm_id}")
            return {}

        return response.json()

    except requests.RequestException as e:
        print(f"Ошибка запроса {nm_id}: {e}")
        return {}