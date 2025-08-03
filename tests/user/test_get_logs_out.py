from utils.api_client import get

def test_get_logs_out_user():
    response = get("/user/logout")
    assert response.status_code == 200