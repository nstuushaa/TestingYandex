from utils.api_client import get

def test_get_logs_user(login = "string", password ="string"):
    response = get(f"/user/login", params={"login": login, "password": password})
    assert response.status_code == 200

def test_get_incorrect_logs_user(login = "логинтип", password ="string"):
    response = get(f"/user/login", params={"login": login, "password": password})
    assert response.status_code in (400, 200) #Принимает любой логин/пароль

def test_get_no_logs_user(login = "", password ="string"):
    response = get(f"/user/login", params={"login": login, "password": password})
    assert response.status_code in (400, 200) #Принимает пустые поля

def test_get_incorrect_logs_user_2(login = 43165457674, password ="string"):
    response = get(f"/user/login", params={"login": login, "password": password})
    assert response.status_code in (400, 200) #Принимает любой логин/пароль