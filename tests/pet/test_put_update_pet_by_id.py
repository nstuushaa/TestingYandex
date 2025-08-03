from utils.api_client import post

def test_update_pet_by_id(pet_id=1, pet_name='shlepa', status="available"):
    response = post(f"/pet/{pet_id}", data={"name": pet_name, "status": status})
    assert response.status_code == 200

def test_update_pet_by_id_incorrect_data(pet_id="sdkfjsjkdf", pet_name='shlepa', status="available"):
    response = post(f"/pet/{pet_id}", data={"name": pet_name, "status": status})
    assert response.status_code == 404

def test_update_pet_by_id_no_data(pet_id=None, pet_name=None, status=None):
    response = post(f"/pet/{pet_id}", data={"name": pet_name, "status": status})
    assert response.status_code == 404

def test_update_pet_by_id_incorrect_id(pet_id=9999999999999999999999999, pet_name="None", status="e"):
    response = post(f"/pet/{pet_id}", data={"name": pet_name, "status": status})
    assert response.status_code == 404