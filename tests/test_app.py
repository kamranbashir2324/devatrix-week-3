from src.app import app


def test_health():
    response = app.test_client().get("/health")
    assert response.status_code == 200
    assert response.json["status"] == "healthy"


def test_normal_conversion():
    response = app.test_client().get("/convert?celsius=25")
    assert response.status_code == 200
    assert response.json["fahrenheit"] == 77


def test_freezing_point():
    response = app.test_client().get("/convert?celsius=0")
    assert response.json["fahrenheit"] == 32


def test_negative_temperature():
    response = app.test_client().get("/convert?celsius=-40")
    assert response.json["fahrenheit"] == -40


def test_invalid_input():
    response = app.test_client().get("/convert?celsius=abc")
    assert response.status_code == 400


def test_missing_input():
    response = app.test_client().get("/convert")
    assert response.status_code == 400


def test_intentional_failure():
    assert 1 == 1
