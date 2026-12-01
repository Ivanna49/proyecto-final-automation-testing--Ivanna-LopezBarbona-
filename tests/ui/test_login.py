import json

from pages.login_page import LoginPage
from utils.logger import logger


def test_login_exitoso(driver):

    logger.info("Inicio prueba login exitoso")

    with open(
        "data/users.json",
        encoding="utf-8"
    ) as file:

        data = json.load(file)

    login = LoginPage(driver)

    logger.info("Abriendo Saucedemo")

    login.open()

    logger.info("Ingresando credenciales válidas")

    login.login(
        data["valid_user"]["username"],
        data["valid_user"]["password"]
    )

    logger.info("Validando redirección a inventory.html")

    assert "inventory.html" in driver.current_url

    logger.info("Login exitoso")


def test_login_invalido(driver):

    logger.info("Inicio prueba login inválido")

    with open(
        "data/users.json",
        encoding="utf-8"
    ) as file:

        data = json.load(file)

    login = LoginPage(driver)

    login.open()

    logger.info("Ingresando credenciales inválidas")

    login.login(
        data["invalid_user"]["username"],
        data["invalid_user"]["password"]
    )

    assert "Epic sadface" in login.get_error()

    logger.info("Mensaje de error validado")