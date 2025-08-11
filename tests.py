import pytest
import requests

BASE_URL = 'http://127.0.0.1:5000'


def test_api_is_live():
    response = requests.get(f'{BASE_URL}/is-live')
    assert response.status_code == 200
    assert "message" in response.json()


def test_admin_login():

    payload = {
        "username": "admin",
        "password": "admin"
    }
    response = requests.post(f'{BASE_URL}/login', json=payload)

    assert response.status_code == 200

    assert "message" in response.json()


def test_admin_login_and_fail():

    payload = {
        "username": "asdsa"
    }
    response = requests.post(f'{BASE_URL}/login', json=payload)

    assert response.status_code == 400
    assert "message" in response.json()
    assert "Favor informar o campo 'password'" == response.json()['message']

    payload = {
        "username": "asdasd",
        "password": "nonepassowrd"
    }

    response = requests.post(f'{BASE_URL}/login', json=payload)

    assert response.status_code == 400
    assert "message" in response.json()
    assert "Credenciais invalidas" == response.json()["message"]


def test_logout():
    payload = {
        "username": "admin",
        "password": "admin"
    }

    response = requests.post(f'{BASE_URL}/login', json=payload)

    print(response.headers)


def test_create_a_meal():
    payload = {
        "username": "admin",
        "password": "admin"
    }
    response = requests.post(f'{BASE_URL}/login', json=payload)

    print(response.headers)
