from selenium.webdriver.common.by import By


class CartPage:

    def __init__(self, driver):
        self.driver = driver

    def get_cart_product(self):

        return self.driver.find_element(
            By.CLASS_NAME,
            "inventory_item_name"
        ).text