from utils.api_client import get

def test_get_user_name(user_name = "string"):
    response = get(f"/user/{user_name}" )
    assert response.status_code == 200

def test_get_user_incorrect_name(user_name = "Bobi"):
    response = get(f"/user/{user_name}" )
    assert response.status_code == 404

def test_get_user_no_name(user_name = None):
    response = get(f"/user/{user_name}" )
    assert response.status_code == 404