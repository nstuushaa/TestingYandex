from utils.api_client import delete

def test_delete_order(order_id = 10):
    response = delete(f"/store/order/{order_id}")
    assert response.status_code == 200

def test_delete_order_no_id(order_id = None):
    response = delete(f"/store/order/{order_id}")
    assert response.status_code == 404

def test_delete_order_invalid_id(order_id = "asd,l.sdkasd"):
    response = delete(f"/store/order/{order_id}")
    assert response.status_code == 404

def test_delete_order_invalid_id_2(order_id = 1):
    response = delete(f"/store/order/{order_id}")
    assert response.status_code == 404