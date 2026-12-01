from pages.login_page import LoginPage


def test_menu_hamburguesa(driver):

    login = LoginPage(driver)

    login.open()

    login.login(
        "standard_user",
        "secret_sauce"
    )

    menu = driver.find_element(
        "id",
        "react-burger-menu-btn"
    )

    assert menu.is_displayed()