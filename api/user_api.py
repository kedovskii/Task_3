import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

from constants import BASE_URL, REQUEST_TIMEOUT, REGISTER_ENDPOINT, LOGIN_ENDPOINT, USER_ENDPOINT


def _create_session():
    """Создание сессии с автоматическими повторами при ошибках соединения."""
    session = requests.Session()
    retry = Retry(total=3, backoff_factor=1, status_forcelist=[502, 503, 504])
    adapter = HTTPAdapter(max_retries=retry)
    session.mount("https://", adapter)
    session.mount("http://", adapter)
    return session


class UserAPI:
    """Методы для работы с эндпоинтами пользователя."""

    def __init__(self):
        self.base_url = BASE_URL
        self.session = _create_session()

    def create_user(self, user_data):
        """Регистрация нового пользователя."""
        url = f"{self.base_url}{REGISTER_ENDPOINT}"
        return self.session.post(url, json=user_data, timeout=REQUEST_TIMEOUT)

    def login_user(self, credentials):
        """Авторизация пользователя."""
        url = f"{self.base_url}{LOGIN_ENDPOINT}"
        return self.session.post(url, json=credentials, timeout=REQUEST_TIMEOUT)

    def delete_user(self, token):
        """Удаление пользователя."""
        url = f"{self.base_url}{USER_ENDPOINT}"
        headers = {"Authorization": token}
        return self.session.delete(url, headers=headers, timeout=REQUEST_TIMEOUT)
