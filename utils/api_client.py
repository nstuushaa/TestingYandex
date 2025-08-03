import requests

BASE_URL = 'https://petstore.swagger.io/v2'

def get(path, params=None):
    return requests.get(f"{BASE_URL}{path}", params=params)
def post(path, data=None, files=None, json=None):
    if files:
        return requests.post(f"{BASE_URL}{path}", files=files)
    elif json:
        return requests.post(f"{BASE_URL}{path}", json=json)
    else:
        return requests.post(f"{BASE_URL}{path}", data=data, headers={"Content-Type": "application/x-www-form-urlencoded"})
def put(path, data=None):
    return requests.put(f"{BASE_URL}{path}", json=data)
def delete(path):
    return requests.delete(f"{BASE_URL}{path}")