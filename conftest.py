import pytest
import random
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions
from src.locators import MainPageLocators, AuthLocators


@pytest.fixture()
def driver():
    driver = webdriver.Chrome()
    driver.get("https://qa-desk.stand.praktikum-services.ru/")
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


@pytest.fixture
def valid_email():
    email = f"user{random.randint(100000, 999999)}@example.com"
    return email


@pytest.fixture
def invalid_email():
    email = f"user{random.randint(100000, 999999)}@example"
    return email


@pytest.fixture
def password():
    password = str(random.randint(100000, 999999))
    return password

