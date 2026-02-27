from selenium.webdriver.common.by import By


class MainPageLocators:
    """Локаторы главной страницы (Конструктор)."""

    CONSTRUCTOR_HEADING = (By.XPATH, "//h1[text()='Соберите бургер']")

    # Вкладки ингредиентов
    BUN_TAB = (By.XPATH, "//span[text()='Булки']/parent::div")
    SAUCE_TAB = (By.XPATH, "//span[text()='Соусы']/parent::div")
    FILLING_TAB = (By.XPATH, "//span[text()='Начинки']/parent::div")

    # Ингредиенты
    INGREDIENT_LINK = (By.CSS_SELECTOR, "a[href*='/ingredient/']")
    FIRST_BUN = (By.XPATH, "(//a[contains(@href,'/ingredient/')])[1]")
    INGREDIENT_COUNTER = (By.XPATH, "(//a[contains(@href,'/ingredient/')])[1]//p[contains(@class,'counter_counter__num')]")

    # Модальное окно с деталями ингредиента
    INGREDIENT_DETAILS_HEADING = (By.XPATH, "//h2[text()='Детали ингредиента']")
    MODAL_CLOSE_BUTTON = (By.XPATH, "//section[contains(@class,'Modal')]//button[contains(@class,'Modal_modal__close')]")
    MODAL_OVERLAY = (By.CSS_SELECTOR, "section[class*='Modal']")

    # Конструктор — область для перетаскивания
    CONSTRUCTOR_AREA = (By.CSS_SELECTOR, "ul[class*='BurgerConstructor_basket__list']")
    CONSTRUCTOR_BUN_TOP = (By.XPATH, "//span[contains(text(),'Перетяните булочку сюда')]/..")

    # Оформление заказа
    ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")
    ORDER_ID_LABEL = (By.XPATH, "//p[text()='идентификатор заказа']")
    ORDER_NUMBER = (By.XPATH, "//p[text()='идентификатор заказа']/preceding-sibling::h2")
    ORDER_STATUS_TEXT = (By.XPATH, "//p[text()='Ваш заказ начали готовить']")
