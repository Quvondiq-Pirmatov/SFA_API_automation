import os
import pytest
import requests
from requests.auth import HTTPBasicAuth

import pytest
from dotenv import load_dotenv
load_dotenv()

@pytest.fixture
def api_base_url():
    return os.getenv("SRM_BASE_URL")

@pytest.fixture
def timeout():
    return int(os.getenv("SRM_TIMEOUT", 10))

@pytest.fixture
def auth_session(api_base_url, timeout):
    s = requests.Session()
    s.auth = HTTPBasicAuth(os.getenv("SRM_LOGIN"), os.getenv("SRM_PASSWORD"))

    # login_payload = {
    #     # "server": os.getenv("SRM_SERVER")
    #     "can_handle_2fa": "true",
    #     "password": os.getenv("SRM_PASSWORD"),
    #     "rememberMe": "true",
    #     "username": os.getenv("SRM_LOGIN")
    # }
    # resp = s.post(
    #     f"{api_base_url}/ru/api/v1/main/user/auth/",
    #     json=login_payload,
    #     timeout=timeout
    # )
    # assert resp.status_code == 200, resp.text
    #
    # token = resp.json().get("token")
    # assert token, "Token not found in login response"
    # print(token)
    #
    # s.headers.update({
    #     "Authorization": f"Bearer {token}",
    # })
    yield s
    s.close()
