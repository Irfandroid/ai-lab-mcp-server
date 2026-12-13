from fastapi.testclient import TestClient
from app import app

client = TestClient(app)

def test_page_lists_tools():
    response = client.get("/")
    assert response.status_code == 200
    assert "search_docs" in response.text

def test_exchange_rate_call():
    response = client.post("/rate", data={"currency": "USD"})
    assert response.status_code == 200
    assert "16250" in response.text or "16,250" in response.text

def test_unknown_currency_is_reported():
    response = client.post("/rate", data={"currency": "XXX"})
    assert "unsupported currency" in response.text
