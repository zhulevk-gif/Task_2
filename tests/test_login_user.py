import requests

from urls import LOGIN_USER_URL


class TestLoginUser:

    def test_login_existing_user_success(self, create_user):
        user_data, create_response = create_user()

        response = requests.post(
            LOGIN_USER_URL,
            json={
                "email": user_data["email"],
                "password": user_data["password"]
            }
        )

        assert create_response.status_code == 200
        assert response.status_code == 200
        assert response.json()["success"] is True
        assert "accessToken" in response.json()
        assert "refreshToken" in response.json()
        assert response.json()["user"]["email"] == user_data["email"]
        assert response.json()["user"]["name"] == user_data["name"]

    def test_login_with_wrong_email_and_password_returns_error(self):
        response = requests.post(
            LOGIN_USER_URL,
            json={
                "email": "wrong_email@ya.ru",
                "password": "wrong_password"
            }
        )

        assert response.status_code == 401
        assert response.json()["success"] is False
        assert response.json()["message"] == "email or password are incorrect"