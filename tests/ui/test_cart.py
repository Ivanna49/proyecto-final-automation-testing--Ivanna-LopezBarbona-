from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from utils.logger import logger


def test_agregar_producto(driver):

    logger.info("Inicio prueba carrito")

    login = LoginPage(driver)

    login.open()

    login.login(
        "standard_user",
        "secret_sauce"
    )

    inventory = InventoryPage(driver)

    producto = inventory.get_first_product_name()

    logger.info(
        f"Producto seleccionado: {producto}"
    )

    inventory.add_first_product()

    logger.info("Producto agregado al carrito")

    assert inventory.get_cart_badge() == "1"

    inventory.open_cart()

    cart = CartPage(driver)

    assert cart.get_cart_product() == producto

    logger.info(
        "Producto validado correctamente en carrito"
    )