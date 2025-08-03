from utils.api_client import get

def test_get_store_inventory():
    response = get("/store/inventory")
    assert response.status_code == 200
    data = response.json()
    print(data)