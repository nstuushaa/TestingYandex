import pytest

@pytest.fixture
def pet_payload():
    return {
        "id": 0,
        "category": {
            "id": 0,
            "name": "string"
        },
        "name": "doggie",
        "photoUrls": [
            "string"
        ],
        "tags": [
            {
                "id": 0,
                "name": "string"
            }
        ],
        "status": "available"
    }

@pytest.fixture
def pet_payload_fake():
    return {
        "id": "wklsdjaskdjksdj",
        "category": {
            "id": "dwlalsdkladkslas",
            "name": "string"
        },
        "name": "doggie",
        "photoUrls": [
            "string"
        ],
        "tags": [
            {
                "id": "sadjkkajdkasd",
                "name": "string"
            }
        ],
        "status": "available"
    }

@pytest.fixture
def pet_payload_fake_id():
    return {
        "id": 99999999999999999999999999999,
        "category": {
            "id": 99999999999999999999999999999,
            "name": "string"
        },
        "name": "doggie",
        "photoUrls": [
            "string"
        ],
        "tags": [
            {
                "id": 99999999999999999999999999999,
                "name": "string"
            }
        ],
        "status": "available"
    }

@pytest.fixture
def pet_payload_no_body():
    return {
        "id": 99999999999999999999999999999,
        "category": {
            "id": 99999999999999999999999999999,
            "name": None
        },
        "name": None,
        "photoUrls": [
            None
        ],
        "tags": [
            {
                "id": 99999999999999999999999999999,
                "name": None
            }
        ],
        "status": None
    }

@pytest.fixture
def order():
    return {
        "id": 0,
        "petId": 0,
        "quantity": 0,
        "shipDate": "2025-08-02T15:41:50.494Z",
        "status": "placed",
        "complete": "true"
    }

@pytest.fixture
def incorrect_order():
    return {
        "id": "aksdlkadsla",
        "petId": 0,
        "quantity": 0,
        "shipDate": "2025-08-02T15:41:50.494Z",
        "status": "placed",
        "complete": "true"
    }

@pytest.fixture
def list_user():
    return [
        {
            "id": 1,
            "username": "string",
            "firstName": "string",
            "lastName": "string",
            "email": "string",
            "password": "string",
            "phone": "string",
            "userStatus": 0
        }
    ]

@pytest.fixture
def list_users():
    return [
        {
            "id": 1,
            "username": "string",
            "firstName": "string",
            "lastName": "string",
            "email": "string",
            "password": "string",
            "phone": "string",
            "userStatus": 0
        },
        {
            "id": 2,
            "username": "string",
            "firstName": "string",
            "lastName": "string",
            "email": "string",
            "password": "string",
            "phone": "string",
            "userStatus": 0
        }
    ]

@pytest.fixture
def incorrect_list_user():
    return [
        {
            "id": "fsdghfgdhhdt",
            "username": "string",
            "firstName": "string",
            "lastName": "string",
            "email": "string",
            "password": "string",
            "phone": "string",
            "userStatus": 0
        }
    ]

@pytest.fixture
def incorrect_list():
    return {
            "id": 1,
            "username": "string",
            "firstName": "string",
            "lastName": "string",
            "email": "string",
            "password": "string",
            "phone": "string",
            "userStatus": 0
        }

@pytest.fixture
def empty_list():
    return {
    }

@pytest.fixture
def update_user():
    return {
      "id": 1,
      "username": "string",
      "firstName": "string",
      "lastName": "string",
      "email": "string",
      "password": "string",
      "phone": "string",
      "userStatus": 0
    }

@pytest.fixture
def incorrect_update_user():
    return {
            "id": "sakldklasdklkads",
            "username": "string",
            "firstName": "string",
            "lastName": "string",
            "email": "string",
            "password": "string",
            "phone": "string",
            "userStatus": 0
    }
