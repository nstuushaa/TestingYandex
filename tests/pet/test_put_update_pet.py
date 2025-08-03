from utils.api_client import put
from utils.conftest import pet_payload
from utils.conftest import pet_payload_fake
from utils.conftest import pet_payload_fake_id
from utils.conftest import pet_payload_no_body

def test_pet_update_success(pet_payload):
    response = put("/pet", pet_payload)
    assert response.status_code == 200

def test_pet_update_incorrect_id(pet_payload_fake_id):
    response = put("/pet", pet_payload_fake_id)
    assert response.status_code == 500

def test_pet_update_incorrect_body(pet_payload_fake):
    response = put("/pet", pet_payload_fake)
    assert response.status_code == 500

def test_pet_update_incorrect_body_2(pet_payload_no_body):
    response = put("/pet", pet_payload_no_body)
    assert response.status_code == 500

def test_pet_update_no_body(pet_payload_fake):
    response = put("/pet", data=None)
    assert response.status_code == 415
