import pytest
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions
from src.locators import MainPageLocators, AuthLocators
from src.data import Urls


@pytest.fixture()
def driver():
    driver = webdriver.Chrome()
    driver.get(Urls.BASE)
    yield driver
    driver.quit()


@pytest.fixture
def registration_form(driver):
    driver.find_element(*MainPageLocators.REGISTRATION_BUTTON).click()
    WebDriverWait(driver, 10).until(
        expected_conditions.visibility_of_element_located(
            AuthLocators.NO_ACCOUNT_BUTTON
        )
    )
    driver.find_element(*AuthLocators.NO_ACCOUNT_BUTTON).click()
    WebDriverWait(driver, 10).until(
        expected_conditions.visibility_of_element_located(AuthLocators.EMAIL_FIELD)
    )
    return driver
