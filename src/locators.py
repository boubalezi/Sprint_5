from selenium.webdriver.common.by import By

class MainPageLocators:
    REGISTRATION_BUTTON = By.XPATH, "//div[contains(@class, 'header_flexRow')]/button[text()='Вход и регистрация']"
    PLACE_LISTING_BUTTON = By.XPATH, "//div[contains(@class, 'header_flexRow')]/button[text()='Разместить объявление']"
    AVATAR = By.CSS_SELECTOR, "svg.svgSmall"
    PROFILE_BUTTON = By.CSS_SELECTOR, "button.circleSmall"
    USER_NAME = By.CSS_SELECTOR, "h3.profileText.name"
    LOGOUT_BUTTON = By.XPATH, "//button[text()='Выйти']"


class AuthLocators:
    NO_ACCOUNT_BUTTON = By.XPATH, "//div[contains(@class, 'popUp_buttonRow')]/button[text()='Нет аккаунта']"
    EMAIL_FIELD = By.NAME, "email"
    PASSWORD_FIELD = By.NAME, "password"
    SUBMIT_PASSWORD_FIELD = By.NAME, "submitPassword"
    CREATE_ACCOUNT_BUTTON = By.XPATH, "//div[contains(@class, 'popUp_buttonRow')]/button[text()='Создать аккаунт']"
    EMAIL_ERROR = By.XPATH, "//span[contains(@class, 'input_span') and text()='Ошибка']"
    FIELDS_ERROR = By.XPATH, "//*[contains(@class, 'input_inputError')]"
    AUTH_POPUP = By.XPATH, "//*[contains(@class, 'popUp_inputColumn__')]"
    LOGIN_BUTTON = By.XPATH, "//div[contains(@class, 'popUp_buttonRow')]/button[text()='Войти']"


class ListingLocators:
    ADD_PHOTO_INPUT = By.XPATH, "//input[@name='img1']"
    LISTING_NAME_FIELD = By.XPATH, "//div[contains(@class, 'input_inputDefault')]/input[@name='name']"
    DESCRIPTION_FIELD = By.XPATH,"//div[contains(@class, 'textarea_inputDefault')]/textarea[@name='description']"
    PRICE_FIELD = By.XPATH, "//div[contains(@class, 'input_inputDefault')]/input[@name='price']"
    CATEGORY_DROPDOWN_BUTTON = By.XPATH, "//input[@name='category']/parent::div/button"
    CITY_DROPDOWN_BUTTON = By.XPATH, "//input[@name='city']/parent::div/button"
    SUBMIT_LISTING_BUTTON = By.XPATH, "//button[@type='submit' and contains(@class, 'buttonPrimary') and normalize-space(text())='Опубликовать']"
    ITEM_CONDITION_RADIOBUTTON_USED = By.XPATH, "//label[text()='Б/У']"
    CARD = By.CLASS_NAME, "card"
    CATEGORY_LOCATORS = {
        "Авто": (By.XPATH, "//button[.//span[text()='Авто']]"),
        "Книги": (By.XPATH, "//button[.//span[text()='Книги']]"),
        "Садоводство": (By.XPATH, "//button[.//span[text()='Садоводство']]"),
        "Хобби": (By.XPATH, "//button[.//span[text()='Хобби']]"),
        "Технологии": (By.XPATH, "//button[.//span[text()='Технологии']]"),
    }
    CITY_LOCATORS = {
        "Москва": (By.XPATH, "//button[.//span[text()='Москва']]"),
        "Санкт-Петербург": (By.XPATH, "//button[.//span[text()='Санкт-Петербург']]"),
        "Новосибирск": (By.XPATH, "//button[.//span[text()='Новосибирск']]"),
        "Екатеринбург": (By.XPATH, "//button[.//span[text()='Екатеринбург']]"),
        "Нижний Новгород": (By.XPATH, "//button[.//span[text()='Нижний Новгород']]"),
        "Казань": (By.XPATH, "//button[.//span[text()='Казань']]"),
    }

