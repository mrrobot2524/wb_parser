import pandas as pd


def save_to_excel(products, filename):
    data = [p.to_dict() for p in products]
    df = pd.DataFrame(data)
    df.to_excel(filename, index=False)
