import os
import random
import string
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions
from src.locators import MainPageLocators, AuthLocators, ListingLocators
from src.data import existed_user, local_photo


class TestPlaceListing:

    def test_place_listing_unauth_user(self, driver):
        WebDriverWait(driver, 5).until(
            expected_conditions.visibility_of_element_located(
                MainPageLocators.PLACE_LISTING_BUTTON
            )
        )
        driver.find_element(*MainPageLocators.PLACE_LISTING_BUTTON).click()
        WebDriverWait(driver, 5).until(
            expected_conditions.visibility_of_element_located(AuthLocators.AUTH_POPUP)
        )

        assert driver.find_element(*AuthLocators.AUTH_POPUP).is_displayed()

    def test_place_listing_auth_user(self, driver):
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
        driver.find_element(*MainPageLocators.PLACE_LISTING_BUTTON).click()

        upload_input = WebDriverWait(driver, 10).until(
            expected_conditions.presence_of_element_located(
                (ListingLocators.ADD_PHOTO_INPUT)
            )
        )
        # комментарий для ревьюера - чтобы тест прошел необходимо заменить текущий photo_path в файле data.py на путь до картинки на локальной машине
        photo = local_photo()
        photo_path = os.path.abspath(
            photo
        )
        upload_input.send_keys(photo_path)

        name = "".join(random.sample(string.ascii_letters, 10))
        description = "".join(random.sample(string.ascii_letters, 30))
        price = random.randint(100000, 999999)

        driver.find_element(*ListingLocators.CATEGORY_DROPDOWN_BUTTON).click()
        element_category = WebDriverWait(driver, 10).until(
            expected_conditions.element_to_be_clickable(ListingLocators.CATEGORY_LOCATORS["Книги"])
        )
        element_category.click()
        driver.find_element(*ListingLocators.CITY_DROPDOWN_BUTTON).click()
        element_city = WebDriverWait(driver, 10).until(
            expected_conditions.element_to_be_clickable(ListingLocators.CITY_LOCATORS["Екатеринбург"])
        )
        element_city.click()
        driver.find_element(*ListingLocators.LISTING_NAME_FIELD).send_keys(name)
        driver.find_element(*ListingLocators.DESCRIPTION_FIELD).send_keys(description)
        driver.find_element(*ListingLocators.PRICE_FIELD).send_keys(price)
        driver.find_element(*ListingLocators.SUBMIT_LISTING_BUTTON).click()
        driver.find_element(*ListingLocators.ITEM_CONDITION_RADIOBUTTON_USED).click()

        driver.find_element(*MainPageLocators.PROFILE_BUTTON).click()
        WebDriverWait(driver, 10).until(expected_conditions.url_contains("/profile"))
        assert "/profile" in driver.current_url

        first_card = WebDriverWait(driver, 10).until(
            expected_conditions.presence_of_all_elements_located((ListingLocators.CARD))
        )[0]
        assert first_card.is_displayed()
