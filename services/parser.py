from models.product import Product


def parse_products(data):
    products = data.get("products", [])

    print(f"Найдено товаров: {len(products)}")

    if products:
        print("Первый товар:", products[0])
    else:
        print("Полный ответ:", data) 

    result = []

    for item in products:
        nm_id = item.get("id")
        link = f"https://www.wildberries.ru/catalog/{nm_id}/detail.aspx"

        
        pics_count = item.get("pics", 1)
        images = [
            f"https://images.wbstatic.net/c246x328/{nm_id}-{i}.jpg"
            for i in range(1, pics_count + 1)
        ]

       
        sizes = [size.get("name") for size in item.get("sizes", []) if size.get("name")]

        
        price = (item.get("salePriceU") or item.get("priceU") or 0) / 100

        product = Product(
            link=link,
            article=nm_id,
            name=item.get("name"),
            price=price,
            description="",
            images=images,
            characteristics="",
            seller=item.get("brand"),
            seller_link="",
            sizes=sizes,
            stock="",
            rating=item.get("reviewRating"),
            reviews=item.get("feedbacks"),
        )
        result.append(product)

    return result


def parse_product_detail(detail):
   
    description = detail.get("description", "")

    
    characteristics = detail.get("options", [])
    char_dict = {}
    for opt in characteristics:
        if opt.get("name") and opt.get("value"):
            char_dict[opt.get("name")] = opt.get("value")

    
    country = char_dict.get("Страна производства", "")

    return {
        "Описание": description,
        "Характеристики": char_dict,
        "Страна": country,
    }