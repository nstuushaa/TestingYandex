from utils.api_client import post
from utils.conftest import pet_payload
from utils.conftest import pet_payload_fake

def test_post_add_pet_success(pet_payload):
    response = post("/pet", pet_payload)
    assert response.status_code == 200
    assert response.json()["category"] == pet_payload["category"]
    assert response.json()["name"] == pet_payload["name"]
    assert response.json()["photoUrls"] == pet_payload["photoUrls"]
    assert response.json()["tags"] == pet_payload["tags"]
    assert response.json()["status"] == pet_payload["status"]


def test_post_add_pet_duplicate_id(pet_payload):
    response = post("/pet", pet_payload)
    assert response.status_code == 200
    response2 = post("/pet", pet_payload)
    assert response2.status_code in (200, 409)

def test_post_add_pet_invalid_body():
    response = post("/pet", data={})
    assert response.status_code in (200, 404)  #Отправка пустых данных
    code = response.status_code
    print(code)

def test_post_add_pet_invalid_body2(pet_payload_fake):
    response = post("/pet", pet_payload_fake)
    assert response.status_code in (400, 500)

def test_post_add_pet_no_bode(pet_payload_fake):
    response = post("/pet", data=None)
    assert response.status_code in (500, 415)
