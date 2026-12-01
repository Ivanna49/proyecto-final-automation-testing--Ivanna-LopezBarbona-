import requests

from utils.logger import logger

BASE_URL = "https://jsonplaceholder.typicode.com"


def test_get_post():

    logger.info("Ejecutando GET")

    response = requests.get(
        f"{BASE_URL}/posts/1"
    )

    assert response.status_code == 200

    logger.info("GET exitoso")


def test_create_post():

    logger.info("Ejecutando POST")

    payload = {
        "title": "Mi post",
        "body": "Prueba",
        "userId": 1
    }

    response = requests.post(
        f"{BASE_URL}/posts",
        json=payload
    )

    assert response.status_code == 201

    logger.info("POST exitoso")


def test_delete_post():

    logger.info("Ejecutando DELETE")

    response = requests.delete(
        f"{BASE_URL}/posts/1"
    )

    assert response.status_code == 200

    logger.info("DELETE exitoso")