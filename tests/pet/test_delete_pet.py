from utils.api_client import delete

def test_delete_pet(pet_id = 1):
    response = delete(f"/pet/{pet_id}")
    assert response.status_code == 200

def test_delete_pet_fake_id(pet_id = 99999999999999999999999999):
    response = delete(f"/pet/{pet_id}")
    assert response.status_code == 404

def test_delete_pet_no_id(pet_id = None):
    response = delete(f"/pet/{pet_id}")
    assert response.status_code == 404