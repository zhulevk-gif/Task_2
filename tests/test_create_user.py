import requests

from urls import CREATE_USER_URL


class TestCreateUser:

    def test_create_unique_user_success(self, create_user):
        user_data, response = create_user()

        assert response.status_code == 200
        assert response.json()["success"] is True
        assert response.json()["user"]["email"] == user_data["email"]
        assert response.json()["user"]["name"] == user_data["name"]
        assert "accessToken" in response.json()
        assert "refreshToken" in response.json()

    def test_create_user_that_already_exists_returns_error(self, create_user):
        user_data, first_response = create_user()
        second_response = requests.post(CREATE_USER_URL, json=user_data)

        assert first_response.status_code == 200
        assert second_response.status_code == 403
        assert second_response.json()["success"] is False
        assert second_response.json()["message"] == "User already exists"

    def test_create_user_without_required_field_returns_error(self):
        user_data = {
            "email": "testtest@ya.ru",
            "password": "123456"
        }

        response = requests.post(CREATE_USER_URL, json=user_data)

        assert response.status_code == 403
        assert response.json()["success"] is False
        assert response.json()["message"] == "Email, password and name are required fields"