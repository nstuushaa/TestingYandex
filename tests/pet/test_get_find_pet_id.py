from utils.api_client import get

def test_find_pet_id(pet_id = 1):
    response = get(f"/pet/{pet_id}", params=None)
    assert response.status_code == 200

def test_find_pet_fake_id( pet_id = 999999999999999999999999):
    response = get(f"/pet/{pet_id}", params=None)
    assert response.status_code == 404
def test_find_pet_no_id(pet_id = None):
    response = get(f"/pet/{pet_id}", params=None)
    assert response.status_code == 404