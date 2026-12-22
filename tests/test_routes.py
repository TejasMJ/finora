import pytest

from app import create_app


@pytest.fixture
def client():
    app = create_app()
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client


@pytest.mark.parametrize(
    "route",
    [
        "/",
        "/dashboard",
        "/scenarios",
        "/insights"
    ]
)
def test_page_loads(client, route):
    response = client.get(route)

    assert response.status_code == 200
    assert response.data