def filter_products(products, min_rating, max_price):
    return [
        p
        for p in products
        if (p.rating or 0) >= min_rating and (p.price or 0) <= max_price
    ]
