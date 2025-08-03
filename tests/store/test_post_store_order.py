from utils.api_client import post
from utils.conftest import order
from utils.conftest import incorrect_order

def test_post_store_order(order):
    response = post("/store/order", order)
    assert response.status_code == 200

def test_post_store_incorrect_order(incorrect_order):
    response = post("/store/order", incorrect_order)
    assert response.status_code == 500

def test_post_store_ino_order():
    response = post("/store/order", data=None)
    assert response.status_code == 415
