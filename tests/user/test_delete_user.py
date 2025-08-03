from utils.api_client import delete

def test_delete_user(user_name = "string"):
    response = delete(f"/user/{user_name}")
    assert response.status_code == 200

def test_delete_user_incorrect_username(user_name = "Bob"):
    response = delete(f"/user/{user_name}")
    assert response.status_code == 404

def test_delete_user_no_username(user_name = None):
    response = delete(f"/user/{user_name}")
    assert response.status_code == 404

def test_delete_user_incorrect_username_2(user_name = 111):
    response = delete(f"/user/{user_name}")
    assert response.status_code == 404