from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions
from src.locators import MainPageLocators, AuthLocators
from src.data import existed_user

def test_user_logout(driver):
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
    driver.find_element(*MainPageLocators.LOGOUT_BUTTON).click()
    WebDriverWait(driver, 5).until(
        expected_conditions.visibility_of_element_located(
            MainPageLocators.REGISTRATION_BUTTON
        )
    )
    WebDriverWait(driver, 5).until(
        expected_conditions.invisibility_of_element_located(MainPageLocators.USER_NAME)
    )
    WebDriverWait(driver, 5).until(
        expected_conditions.invisibility_of_element_located(MainPageLocators.AVATAR)
    )

    assert driver.find_element(*MainPageLocators.REGISTRATION_BUTTON).is_displayed()
