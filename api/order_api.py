import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

from constants import BASE_URL, REQUEST_TIMEOUT, ORDERS_ENDPOINT, INGREDIENTS_ENDPOINT


def _create_session():
    """Создание сессии с автоматическими повторами при ошибках соединения."""
    session = requests.Session()
    retry = Retry(total=3, backoff_factor=1, status_forcelist=[502, 503, 504])
    adapter = HTTPAdapter(max_retries=retry)
    session.mount("https://", adapter)
    session.mount("http://", adapter)
    return session


class OrderAPI:
    """Методы для работы с эндпоинтами заказов."""

    def __init__(self):
        self.base_url = BASE_URL
        self.session = _create_session()

    def create_order(self, order_data, token=None):
        """Создание заказа."""
        url = f"{self.base_url}{ORDERS_ENDPOINT}"
        headers = {}
        if token:
            headers["Authorization"] = token
        return self.session.post(url, json=order_data, headers=headers, timeout=REQUEST_TIMEOUT)

    def get_ingredients(self):
        """Получение списка ингредиентов."""
        url = f"{self.base_url}{INGREDIENTS_ENDPOINT}"
        return self.session.get(url, timeout=REQUEST_TIMEOUT)
