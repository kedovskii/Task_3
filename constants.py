# URL приложения
BASE_URL = "https://stellarburgers.education-services.ru"

# URL пути (для проверки в тестах)
ORDER_HISTORY_PATH = "/account/order-history"
LOGIN_PATH = "/login"
FORGOT_PASSWORD_PATH = "/forgot-password"
RESET_PASSWORD_PATH = "/reset-password"

# Страницы
LOGIN_PAGE = f"{BASE_URL}/login"
FORGOT_PASSWORD_PAGE = f"{BASE_URL}/forgot-password"
RESET_PASSWORD_PAGE = f"{BASE_URL}/reset-password"
FEED_PAGE = f"{BASE_URL}/feed"
PROFILE_PAGE = f"{BASE_URL}/account/profile"
ORDER_HISTORY_PAGE = f"{BASE_URL}/account/order-history"

# API-эндпоинты
REGISTER_ENDPOINT = "/api/auth/register"
LOGIN_ENDPOINT = "/api/auth/login"
USER_ENDPOINT = "/api/auth/user"
ORDERS_ENDPOINT = "/api/orders"
INGREDIENTS_ENDPOINT = "/api/ingredients"

# Таймауты
REQUEST_TIMEOUT = 30
DEFAULT_WAIT = 15

# Retry-параметры
LOGIN_RETRIES = 5
LOGIN_RETRY_DELAY = 5
