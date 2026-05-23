import requests

from urls import CREATE_ORDER_URL


class TestGetUserOrders:

    def test_get_user_orders_with_authorization_success(self, authorized_user, ingredient_ids):
        user_data, access_token = authorized_user

        create_order_response = requests.post(
            CREATE_ORDER_URL,
            headers={"Authorization": access_token},
            json={"ingredients": ingredient_ids}
        )

        response = requests.get(
            CREATE_ORDER_URL,
            headers={"Authorization": access_token}
        )

        assert create_order_response.status_code == 200
        assert response.status_code == 200
        assert response.json()["success"] is True
        assert "orders" in response.json()
        assert isinstance(response.json()["orders"], list)

    def test_get_user_orders_without_authorization_returns_error(self):
        response = requests.get(CREATE_ORDER_URL)

        assert response.status_code == 401
        assert response.json()["success"] is False
        assert response.json()["message"] == "You should be authorised"