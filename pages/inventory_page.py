from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


class InventoryPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

    def get_title(self):
        return self.wait.until(
            EC.visibility_of_element_located((By.CLASS_NAME, "title"))
        ).text

    def get_first_product_name(self):
        return self.wait.until(
            EC.visibility_of_element_located((By.CLASS_NAME, "inventory_item_name"))
        ).text

    def add_first_product(self):
        # Espera el primer botón de agregar producto en el catálogo
        boton = self.wait.until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, ".inventory_item button[id^='add-to-cart']")
            )
        )
        boton.click()

    def open_cart(self):
        self.wait.until(
            EC.element_to_be_clickable((By.CLASS_NAME, "shopping_cart_link"))
        ).click()

    def get_cart_badge(self):
        try:
            badge = WebDriverWait(self.driver, 5).until(
                EC.visibility_of_element_located(
                    (By.CSS_SELECTOR, ".shopping_cart_badge, [data-test='shopping-cart-badge']")
                )
            )
            return badge.text.strip()
        except TimeoutException:
            return "0"