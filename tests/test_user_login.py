from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions
from src.locators import MainPageLocators, AuthLocators
from src.data import existed_user

def test_user_login(driver):
    email, password = existed_user()

    driver.find_element(*MainPageLocators.REGISTRATION_BUTTON).click()
    WebDriverWait(driver, 10).until(
        expected_conditions.visibility_of_element_located(AuthLocators.LOGIN_BUTTON)
    )
    driver.find_element(*AuthLocators.EMAIL_FIELD).send_keys(email)
    driver.find_element(*AuthLocators.PASSWORD_FIELD).send_keys(password)
    driver.find_element(*AuthLocators.LOGIN_BUTTON).click()
    WebDriverWait(driver, 5).until(
        expected_conditions.visibility_of_element_located(
            MainPageLocators.LOGOUT_BUTTON
        )
    )

    user_name_text = driver.find_element(*MainPageLocators.USER_NAME).text
    avatar_element = driver.find_element(*MainPageLocators.AVATAR)

    # комментарий для ревьюера - тест упадет на первом assert, так как на сайте есть баг -
    # - в текущей имлпементации после логина пользователя на сайте
    # откроется страница https://qa-desk.stand.praktikum-services.ru/login
    assert driver.current_url == "https://qa-desk.stand.praktikum-services.ru/"
    assert user_name_text == "User."
    assert avatar_element.is_displayed()
