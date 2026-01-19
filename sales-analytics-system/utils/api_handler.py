import requests

def fetch_all_products():
    """
    Fetch all products from DummyJSON API
    Returns: list of product dictionaries
    """
    url = "https://dummyjson.com/products?limit=100"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        return data.get("products", [])
    except Exception as e:
        print("❌ API Error:", e)
        return []


def create_product_mapping(api_products):
    """
    Convert API product list into mapping dictionary:
    { product_id: product_info_dict }
    """
    mapping = {}

    for p in api_products:
        product_id = p.get("id")
        if product_id is not None:
            mapping[str(product_id)] = {
                "title": p.get("title"),
                "category": p.get("category"),
                "brand": p.get("brand"),
                "price": p.get("price"),
                "rating": p.get("rating")
            }

    return mapping
