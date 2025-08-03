from utils.api_client import post
from utils.conftest import update_user
from utils.conftest import incorrect_update_user
from utils.conftest import empty_list

#Аналогичен с test_post_createUser (эндпоинт /pet/createWithList). Оба принимают массив объектов Pet.

def test_post_create_user(update_user):
    response = post("/user", update_user)
    assert response.status_code == 200

def test_post_incorrect_create_user(incorrect_update_user):
    response = post("/user", incorrect_update_user)
    assert response.status_code == 500

def test_post_empty_create_user(empty_list):
    response = post("/user", empty_list)
    assert response.status_code in (200, 500) #Принимает пустой список

def test_post_no_create_user():
    response = post("/user", data=None)
    assert response.status_code == 415