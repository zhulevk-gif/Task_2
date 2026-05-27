import allure
import requests

from data import (
    CHANGE_EMAIL,
    CHANGE_PASSWORD,
    CHANGE_NAME,
    UNAUTHORIZED_MESSAGE
)
from urls import USER_DATA_URL, LOGIN_USER_URL


class TestChangeUserData:

    @allure.title("Авторизованный пользователь может изменить email")
    def test_change_user_email_with_authorization_success(self, authorized_user):
        user_data, access_token = authorized_user

        response = requests.patch(
            USER_DATA_URL,
            headers={"Authorization": access_token},
            json={"email": CHANGE_EMAIL}
        )

        assert response.status_code == 200
        assert response.json()["success"] is True
        assert response.json()["user"]["email"] == CHANGE_EMAIL
        assert response.json()["user"]["name"] == user_data["name"]

    @allure.title("Авторизованный пользователь может изменить имя")
    def test_change_user_name_with_authorization_success(self, authorized_user):
        user_data, access_token = authorized_user

        response = requests.patch(
            USER_DATA_URL,
            headers={"Authorization": access_token},
            json={"name": CHANGE_NAME}
        )

        assert response.status_code == 200
        assert response.json()["success"] is True
        assert response.json()["user"]["name"] == CHANGE_NAME
        assert response.json()["user"]["email"] == user_data["email"]

    @allure.title("Авторизованный пользователь может изменить пароль")
    def test_change_user_password_with_authorization_success(self, authorized_user):
        user_data, access_token = authorized_user

        response = requests.patch(
            USER_DATA_URL,
            headers={"Authorization": access_token},
            json={"password": CHANGE_PASSWORD}
        )

        assert response.status_code == 200
        assert response.json()["success"] is True

        login_response = requests.post(
            LOGIN_USER_URL,
            json={
                "email": user_data["email"],
                "password": CHANGE_PASSWORD
            }
        )

        assert login_response.status_code == 200
        assert login_response.json()["success"] is True

    @allure.title("Неавторизованный пользователь не может изменить email")
    def test_change_user_email_without_authorization_returns_error(self):
        response = requests.patch(
            USER_DATA_URL,
            json={"email": CHANGE_EMAIL}
        )

        assert response.status_code == 401
        assert response.json()["success"] is False
        assert response.json()["message"] == UNAUTHORIZED_MESSAGE

    @allure.title("Неавторизованный пользователь не может изменить имя")
    def test_change_user_name_without_authorization_returns_error(self):
        response = requests.patch(
            USER_DATA_URL,
            json={"name": CHANGE_NAME}
        )

        assert response.status_code == 401
        assert response.json()["success"] is False
        assert response.json()["message"] == UNAUTHORIZED_MESSAGE

    @allure.title("Неавторизованный пользователь не может изменить пароль")
    def test_change_user_password_without_authorization_returns_error(self):
        response = requests.patch(
            USER_DATA_URL,
            json={"password": CHANGE_PASSWORD}
        )

        assert response.status_code == 401
        assert response.json()["success"] is False
        assert response.json()["message"] == UNAUTHORIZED_MESSAGE