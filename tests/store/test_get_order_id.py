from utils.api_client import get

def test_get_order_id(order_id = 10):
    response = get(f"/store/order/{order_id}")
    assert response.status_code == 200

def test_get_order_invalid_id(order_id = 1):
    response = get(f"/store/order/{order_id}")
    assert response.status_code == 404

def test_get_order_invalid_id_2(order_id = "asd,l.sdkasd"):
    response = get(f"/store/order/{order_id}")
    assert response.status_code == 404

def test_get_order_no_id(order_id = None):
    response = get(f"/store/order/{order_id}")
    assert response.status_code == 404
