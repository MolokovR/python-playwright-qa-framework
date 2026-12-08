import pytest


@pytest.mark.api
def test_get_user(api_context):
    response = api_context.get("/api/users/2")
    assert response.status == 200
    assert response.json()["data"]["first_name"] == "Janet"


@pytest.mark.api
def test_create_user(api_context):
    payload = {"name": "Roman", "job": "QA Engineer"}
    response = api_context.post("/api/users", data=payload)
    assert response.status == 201
    assert response.json()["id"]
    assert response.json()["name"] == "Roman"


@pytest.mark.api
def test_update_user(api_context):
    payload = {"name": "Roman Molokov", "job": "Senior QA"}
    response = api_context.put("/api/users/2", data=payload)
    assert response.status == 200
    assert response.json()["name"] == "Roman Molokov"
    assert response.json()["job"] == "Senior QA"


@pytest.mark.api
def test_delete_user(api_context):
    response = api_context.delete("/api/users/2")
    assert response.status == 204


@pytest.mark.api
def test_get_user_not_found(api_context):
    response = api_context.get("/api/users/23")
    assert response.status == 404
    assert response.json() == {}
