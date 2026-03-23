class Product:
    def __init__(
        self,
        link,
        article,
        name,
        price,
        description,
        images,
        characteristics,
        seller,
        seller_link,
        sizes,
        stock,
        rating,
        reviews,
    ):
        self.link = link
        self.article = article
        self.name = name
        self.price = price
        self.description = description
        self.images = images
        self.characteristics = characteristics
        self.seller = seller
        self.seller_link = seller_link
        self.sizes = sizes
        self.stock = stock
        self.rating = rating
        self.reviews = reviews

    def to_dict(self):
        return {
            "Ссыдка": self.link,
            "Артикул": self.article,
            "Название": self.name,
            "Цена": self.price,
            "Описание": self.description,
            "Изображение": self.images,
            "Характеристики": self.characteristics,
            "Продавец": self.seller,
            "Ссылка на продавца": self.seller_link,
            "Размер": self.sizes,
            "Остаток": self.stock,
            "Рейтинг": self.rating,
            "Отзывы": self.reviews,
        }
