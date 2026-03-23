import time
import requests
import gzip
import json
from config import BASE_URL, HEADERS


def create_session():
    session = requests.Session()
    session.headers.update(HEADERS)

    from config import COOKIES
    for cookie in COOKIES.split("; "):
        if "=" in cookie:
            name, value = cookie.split("=", 1)
            session.cookies.set(name.strip(), value.strip())

    return session


def fetch_products(query, page, session=None, retries=3, delay=1):
    if session is None:
        session = create_session()

    params = {
        "query": query,
        "page": page,
        "resultset": "catalog",
        "sort": "popular",
        "limit": 100,
        "ab_testing": "false",
        "appType": 1,
        "curr": "rub",
        "dest": -1257786,
        "lang": "ru",
        "scale": 5,
        "spp": 30,
        "suppressSpellcheck": "false",
    }

    for attempt in range(1, retries + 1):
        try:
            response = session.get(BASE_URL, params=params, timeout=10)
            print(f"[Page {page}] STATUS: {response.status_code}")

            if response.status_code == 429:
                wait = 10 * attempt
                print(f"429 — ждём {wait} секунд...")
                time.sleep(wait)
                continue

            response.raise_for_status()

            if not response.text:
                print("Пустой ответ, повторяем запрос...")
                time.sleep(delay)
                continue

            try:
                return response.json()
            except Exception:
                decompressed = gzip.decompress(response.content)
                return json.loads(decompressed)

        except (requests.ConnectionError, requests.Timeout) as e:
            print(f"Сетевая ошибка: {e}. Попытка {attempt}/{retries}")
            time.sleep(delay * attempt)

    print(f"Не удалось получить данные для страницы {page} после {retries} попыток")
    return {}