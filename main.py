import time
from config import DELAY, MAX_PAGES, MAX_PRICE, MIN_RATING, QUERY
from services.parser import parse_products, parse_product_detail
from services.wb_api import create_session, fetch_products
from utils.excel import save_to_excel
from utils.filters import filter_products
from services.wb_card import fetch_product_detail


def main():
    print("STARTED")

    session = create_session()  
    all_products = []

   
    for page in range(1, MAX_PAGES + 1):
        data = fetch_products(QUERY, page, session=session)
        products = parse_products(data)

        if not products:
            break

        all_products.extend(products)
        print(f"Страница {page} — товаров: {len(products)}")
        time.sleep(DELAY)

    
    save_to_excel(all_products, "catalog.xlsx")
    print("Все товары сохранены в catalog.xlsx")

   
    filtered = filter_products(all_products, MIN_RATING, MAX_PRICE)
    save_to_excel(filtered, "filtered.xlsx")
    print("Отфильтрованные товары сохранены в filtered.xlsx")

    
    print("Подгружаем детали товаров...")
    for idx, p in enumerate(all_products, 1):
        detail = fetch_product_detail(p.article)
        if not detail:
            print(f"[{idx}/{len(all_products)}] Пропущен товар {p.article}")
            continue

        extra = parse_product_detail(detail)
        p.description = extra.get("Описание", "")
        p.characteristics = extra.get("Характеристики", {})
        p.country = extra.get("Страна", "")
        print(f"[{idx}/{len(all_products)}] Обработан товар {p.article}")
        time.sleep(0.1)  

    print("Готово! Подробные данные загружены.")
    if all_products:
        print("Пример товара:", all_products[0].to_dict())


if __name__ == "__main__":
    main()