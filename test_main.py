from main import app
from fastapi.testclient import TestClient

client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200


def test_countries():
    response = client.get("/countries")
    assert response.status_code == 200
    assert sorted(response.json()) == ["England", "France", "Germany", "Italy", "Peru", "Portugal", "Spain"]


def test_country_cities():
    """Return the city names for a known country."""
    response = client.get("/countries/Spain")
    assert response.status_code == 200
    assert response.json() == ["Seville"]


def test_unknown_country():
    """Return the agreed error for an unknown country."""
    response = client.get("/countries/Atlantis")
    assert response.status_code == 404
    assert response.json() == {"detail": "Country not found"}


def test_country_cities_rejects_post():
    """Only allow GET requests on the country city-list route."""
    response = client.post("/countries/Spain")
    assert response.status_code == 405


def test_country_cities_openapi_path():
    """Include the country city-list route in the OpenAPI schema."""
    response = client.get("/openapi.json")
    assert response.status_code == 200
    assert "/countries/{country}" in response.json()["paths"]


def test_monthly_average():
    """Preserve the monthly weather response for Seville."""
    response = client.get("/countries/Spain/Seville/January")
    assert response.status_code == 200
    assert response.json() == {"high": 61, "low": 41}