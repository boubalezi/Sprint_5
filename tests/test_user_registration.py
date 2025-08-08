from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions
from src.locators import MainPageLocators, AuthLocators
from src.data import existed_user


class TestUserRegistration:

    def test_user_registration_valid_email(self, registration_form, valid_email, password):
        registration_form.find_element(*AuthLocators.EMAIL_FIELD).send_keys(valid_email)
        registration_form.find_element(*AuthLocators.PASSWORD_FIELD).send_keys(password)
        registration_form.find_element(*AuthLocators.SUBMIT_PASSWORD_FIELD).send_keys(
            password
        )
        registration_form.find_element(*AuthLocators.CREATE_ACCOUNT_BUTTON).click()
        WebDriverWait(registration_form, 5).until(
            expected_conditions.visibility_of_element_located(
                MainPageLocators.LOGOUT_BUTTON
            )
        )

        user_name_text = registration_form.find_element(
            *MainPageLocators.USER_NAME
        ).text
        avatar_element = registration_form.find_element(*MainPageLocators.AVATAR)

        # комментарий для ревьюера - тест упадет на первом assert, так как на сайте есть баг -
        # - в текущей имлпементации после создания нового пользователя
        # откроется страница https://qa-desk.stand.praktikum-services.ru/regiatration
        assert (
           registration_form.current_url
           == "https://qa-desk.stand.praktikum-services.ru/"
       )
        assert user_name_text == "User."
        assert avatar_element.is_displayed()

    def test_user_registration_invalid_email(self, registration_form, invalid_email):
        registration_form.find_element(*AuthLocators.EMAIL_FIELD).send_keys(
            invalid_email
        )
        registration_form.find_element(*AuthLocators.CREATE_ACCOUNT_BUTTON).click()
        email_error = WebDriverWait(registration_form, 5).until(
            expected_conditions.visibility_of_element_located(AuthLocators.EMAIL_ERROR)
        )
        error_fields_border = registration_form.find_element(
            *AuthLocators.FIELDS_ERROR
        ).value_of_css_property("border-bottom-color")

        assert email_error.is_displayed()
        assert "255, 105, 114, 1" in error_fields_border

    def test_registration_existed_user(self, driver):
        email, password = existed_user()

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

        driver.find_element(*AuthLocators.EMAIL_FIELD).send_keys(email)
        driver.find_element(*AuthLocators.PASSWORD_FIELD).send_keys(password)
        driver.find_element(*AuthLocators.SUBMIT_PASSWORD_FIELD).send_keys(password)
        driver.find_element(*AuthLocators.CREATE_ACCOUNT_BUTTON).click()
        WebDriverWait(driver, 10).until(
            expected_conditions.visibility_of_element_located(AuthLocators.EMAIL_ERROR)
        )

        error = driver.find_element(*AuthLocators.EMAIL_ERROR)

        assert error.is_displayed()
