from utils.api_client import post
from utils.conftest import update_user
from utils.conftest import incorrect_update_user
from utils.conftest import empty_list

def test_post_create(update_user):
    response = post("/user", json=update_user)
    assert response.status_code == 200

def test_post_create_incorrect_data(incorrect_update_user):
    response = post("/user", json=incorrect_update_user)
    assert response.status_code == 500 #По идее должно быть 415

def test_post_create_no_data():
    response = post("/user")
    assert response.status_code == 415

def test_post_create_empty_data(empty_list):
    response = post("/user", json=empty_list)
    assert response.status_code == 415