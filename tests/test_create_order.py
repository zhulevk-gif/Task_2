import requests

from urls import CREATE_ORDER_URL


class TestCreateOrder:

    def test_create_order_with_authorization_and_ingredients_success(
        self,
        authorized_user,
        ingredient_ids
    ):
        user_data, access_token = authorized_user

        response = requests.post(
            CREATE_ORDER_URL,
            headers={"Authorization": access_token},
            json={"ingredients": ingredient_ids}
        )

        assert response.status_code == 200
        assert response.json()["success"] is True
        assert "order" in response.json()
        assert "number" in response.json()["order"]

    def test_create_order_without_authorization_and_with_ingredients_success(
        self,
        ingredient_ids
    ):
        response = requests.post(
            CREATE_ORDER_URL,
            json={"ingredients": ingredient_ids}
        )

        assert response.status_code == 200
        assert response.json()["success"] is True
        assert "order" in response.json()
        assert "number" in response.json()["order"]

    def test_create_order_without_ingredients_returns_error(self):
        response = requests.post(
            CREATE_ORDER_URL,
            json={"ingredients": []}
        )

        assert response.status_code == 400
        assert response.json()["success"] is False
        assert response.json()["message"] == "Ingredient ids must be provided"

    def test_create_order_with_wrong_ingredient_hash_returns_error(self):
        response = requests.post(
            CREATE_ORDER_URL,
            json={"ingredients": ["wrong_hash"]}
        )

        assert response.status_code == 500