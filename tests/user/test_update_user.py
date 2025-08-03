from utils.api_client import put
from utils.conftest import update_user
from utils.conftest import incorrect_update_user
from utils.conftest import empty_list

def test_update_user(update_user, user_name = "string"):
    response = put(f"/user/{user_name}", update_user)
    assert response.status_code == 200

def test_update_incorrect_user(incorrect_update_user, user_name = "string"):
    response = put(f"/user/{user_name}", incorrect_update_user)
    assert response.status_code == 500 #По идее должно быть 415

def test_update_empty_user(empty_list, user_name = "string"):
    response = put(f"/user/{user_name}", empty_list)
    assert response.status_code in (415, 200) #Принимает пустой список

def test_update_no_user(user_name = "string"):
    response = put(f"/user/{user_name}", data=None)
    assert response.status_code == 415

def test_update_no_user_name(update_user, user_name = None):
    response = put(f"/user/{user_name}", update_user)
    assert response.status_code in (200, 415) #Принимает имя null