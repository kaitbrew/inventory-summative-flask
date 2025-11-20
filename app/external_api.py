import requests

BASE_URL = 'https://world.openfoodfacts.org'


def fetch_product_by_barcode(barcode: str):
    url = f'{BASE_URL}/api/v0/product/{barcode}.json'
    resp = requests.get(url, timeout=5)
    if resp.ok and resp.json().get('status') == 1:
        return resp.json()['product']
    return None