from utils.api_client import post
from utils.conftest import list_user
from utils.conftest import list_users
from utils.conftest import incorrect_list_user
from utils.conftest import incorrect_list
from utils.conftest import empty_list

def test_post_list_user(list_user):
    response = post("/user/createWithList", list_user)
    assert response.status_code == 200

def test_post_list_users(list_users):
    response = post("/user/createWithList", list_users)
    assert response.status_code == 200

def test_post_incorrect_list_user(incorrect_list_user):
    response = post("/user/createWithList", incorrect_list_user)
    assert response.status_code == 500

def test_post_incorrect_list(incorrect_list):
    response = post("/user/createWithList", incorrect_list)
    assert response.status_code == 500

def test_post_non_list():
    response = post("/user/createWithList", data=None)
    assert response.status_code == 415

def test_post_empty_list(empty_list):
    response = post("/user/createWithList", empty_list)
    assert response.status_code == 500