from app import app

def test_home_page():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert b"GitHub Actions CI Demo" in response.data

def test_add_api():
    client = app.test_client()
    response = client.get("/add?a=10&b=20")
    assert response.status_code == 200
    assert response.get_json() == {"result": 30}