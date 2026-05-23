import random
import string

import pytest
import requests

from urls import CREATE_USER_URL, USER_DATA_URL, GET_INGREDIENTS_URL


def generate_random_string(length=10):
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for _ in range(length))


def generate_user_data():
    return {
        "email": f"{generate_random_string(10)}@ya.ru",
        "password": generate_random_string(10),
        "name": generate_random_string(10)
    }


@pytest.fixture
def create_user():
    created_users = []

    def _create_user():
        user_data = generate_user_data()
        response = requests.post(CREATE_USER_URL, json=user_data)

        if response.status_code == 200 and response.json().get("success") is True:
            access_token = response.json()["accessToken"]
            created_users.append(access_token)

        return user_data, response

    yield _create_user

    for access_token in created_users:
        requests.delete(USER_DATA_URL, headers={"Authorization": access_token})


@pytest.fixture
def authorized_user():
    user_data = generate_user_data()
    create_response = requests.post(CREATE_USER_URL, json=user_data)

    access_token = create_response.json()["accessToken"]

    yield user_data, access_token

    requests.delete(USER_DATA_URL, headers={"Authorization": access_token})


@pytest.fixture
def ingredient_ids():
    response = requests.get(GET_INGREDIENTS_URL)
    ingredients = response.json()["data"]

    return [ingredients[0]["_id"], ingredients[1]["_id"], ingredients[2]["_id"]]