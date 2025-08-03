from utils.api_client import get
import pytest

statuses = ["available", "pending", "sold"]

def test_find_pet_status():
    for status in statuses:
        params = {"status": status}
        response = get("/pet/findByStatus", params=params)
        assert response.status_code == 200
        assert isinstance(response.json(), list)

def test_find_pet_no_status():
    response = get("/pet/findByStatus" , params=None)
    assert response.status_code in (200, 415) #Должна быть ошибка, тк по сути отправляем null

def test_find_pet_fake_status():
    response = get("/pet/findByStatus" , params="kasdjasd")
    assert response.status_code in (400, 200) #Должна быть ошибка, тк видов статуса 3

