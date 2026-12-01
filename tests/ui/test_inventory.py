from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from utils.logger import logger


def test_catalogo(driver):

    logger.info("Inicio prueba catálogo")

    login = LoginPage(driver)

    login.open()

    login.login(
        "standard_user",
        "secret_sauce"
    )

    inventory = InventoryPage(driver)

    logger.info("Validando título Products")

    assert inventory.get_title() == "Products"

    logger.info("Validando productos visibles")

    assert inventory.get_first_product_name() != ""

    logger.info("Catálogo validado correctamente")