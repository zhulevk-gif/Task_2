import requests
import pytest

from urls import USER_DATA_URL, LOGIN_USER_URL


class TestChangeUserData:

    @pytest.mark.parametrize("field_name, field_value", [
        ("email", "newemail@ya.ru"),
        ("password", "newpassword123"),
        ("name", "NewName")
    ])
    def test_change_user_data_with_authorization_success(
        self,
        authorized_user,
        field_name,
        field_value
    ):
        user_data, access_token = authorized_user

        response = requests.patch(
            USER_DATA_URL,
            headers={"Authorization": access_token},
            json={field_name: field_value}
        )

        assert response.status_code == 200
        assert response.json()["success"] is True

        if field_name == "email":
            assert response.json()["user"]["email"] == field_value
            assert response.json()["user"]["name"] == user_data["name"]

        if field_name == "name":
            assert response.json()["user"]["name"] == field_value
            assert response.json()["user"]["email"] == user_data["email"]

        if field_name == "password":
            login_response = requests.post(
                LOGIN_USER_URL,
                json={
                    "email": user_data["email"],
                    "password": field_value
                }
            )

            assert login_response.status_code == 200
            assert login_response.json()["success"] is True

    @pytest.mark.parametrize("field_name, field_value", [
        ("email", "newemail@ya.ru"),
        ("password", "newpassword123"),
        ("name", "NewName")
    ])
    def test_change_user_data_without_authorization_returns_error(
        self,
        field_name,
        field_value
    ):
        response = requests.patch(
            USER_DATA_URL,
            json={field_name: field_value}
        )

        assert response.status_code == 401
        assert response.json()["success"] is False
        assert response.json()["message"] == "You should be authorised"