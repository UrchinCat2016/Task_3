from selenium.webdriver.common.by import By


class CommonLocators:
    CONSTRUCTOR = (By.CSS_SELECTOR, 'header a[href="/"]')
    FEED = (By.CSS_SELECTOR, 'header a[href$="/feed"]')
    ACCOUNT = (By.CSS_SELECTOR, 'header a[href$="/account"]')
    MODAL = (By.CSS_SELECTOR, 'section[class*="Modal_modal_opened"]')
    MODAL_PANELS = (By.CSS_SELECTOR, 'section[class*="Modal_modal__"]')
    CLOSE_MODAL = (By.CSS_SELECTOR, 'section[class*="Modal_modal_opened"] button[class*="Modal_modal__close"]')
    LOADER = (By.CSS_SELECTOR, 'img[alt="loading animation"]')


class LoginLocators:
    EMAIL = (By.CSS_SELECTOR, 'input[name="name"]')
    PASSWORD = (By.CSS_SELECTOR, 'input[type="password"]')
    SUBMIT = (By.XPATH, '//button[text()="Войти"]')
    RECOVERY = (By.CSS_SELECTOR, 'a[href$="/forgot-password"]')


class RecoveryLocators:
    EMAIL = (By.CSS_SELECTOR, 'input[name="name"]')
    SUBMIT = (By.XPATH, '//button[text()="Восстановить"]')


class ResetLocators:
    PASSWORD = (By.CSS_SELECTOR, 'input[name="Введите новый пароль"]')
    PASSWORD_CONTAINER = (By.XPATH, '//input[@name="Введите новый пароль"]/ancestor::div[contains(concat(" ",normalize-space(@class)," ")," input ")][1]')
    SHOW_PASSWORD = (By.CSS_SELECTOR, '.input__icon')
    SUBMIT = (By.XPATH, '//button[text()="Сохранить"]')


class AccountLocators:
    EMAIL = (By.CSS_SELECTOR, 'input[name="name"][type="text"]')
    HISTORY = (By.CSS_SELECTOR, 'a[href$="/account/order-history"]')
    LOGOUT = (By.XPATH, '//button[text()="Выход"]')


class HistoryLocators:
    ORDER = '//a[starts-with(@href,"/account/order-history/")][.//p[text()="#{}"]]'


class MainLocators:
    TITLE = (By.XPATH, '//h1[text()="Соберите бургер"]')
    INGREDIENT = '//a[starts-with(@href,"/ingredient/")][.//p[text()="{}"]]'
    COUNTER = (By.CSS_SELECTOR, '[class*="counter_counter__num"]')
    BASKET = (By.CSS_SELECTOR, 'section[class*="BurgerConstructor_basket__"]')
    PLACE_ORDER = (By.XPATH, '//button[text()="Оформить заказ"]')
    ORDER_NUMBER = (By.CSS_SELECTOR, 'section[class*="Modal_modal_opened"] h2[class*="Modal_modal__title_shadow"]')


class FeedLocators:
    TITLE = (By.XPATH, '//h1[text()="Лента заказов"]')
    ORDERS = (By.CSS_SELECTOR, 'a[href^="/feed/"]')
    ORDER = '//a[starts-with(@href,"/feed/")][.//p[text()="#{}"]]'
    MODAL_NUMBER = (By.CSS_SELECTOR, 'section[class*="Modal_modal_opened"] p.text_type_digits-default')
    COUNTERS = {
        "total": (By.XPATH, '//p[text()="Выполнено за все время:"]/following-sibling::p[1]'),
        "today": (By.XPATH, '//p[text()="Выполнено за сегодня:"]/following-sibling::p[1]'),
    }
    IN_PROGRESS = (By.CSS_SELECTOR, '[class*="OrderFeed_orderStatusBox"] ul:nth-of-type(2)')
