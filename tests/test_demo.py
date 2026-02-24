from asyncio import new_event_loop

import requests
import pytest

# task 1
# response = requests.get("https://jsonplaceholder.typicode.com/users")
#
# status_code = response.status_code
# length = len(response.json())
# user1 = response.json()[0]
#
# print(status_code)
# print(length)
# print(f"id: {user1["id"]}, name is:{user1["name"]}")

# task 2
# response1 = requests.get("https://jsonplaceholder.typicode.com/users/1")
#
# status_code1 = response1.status_code
# if status_code1 == 200:
#     print(response1.json()["name"])
# else:
#     print(response1.text)
#
# response2 = requests.get("{https://jsonplaceholder.typicode.com}/users/999")
#
# status_code2 = response2.status_code
# if status_code2 == 200:
#     print(response2.json()["name"])
# else:
#     print(response2.text)

# task 3
# response3 = requests.post(
#     "https://jsonplaceholder.typicode.com/posts/",
#     json={
#         "title": "API automation",
#         "body": "learning requests",
#         "userId": 1
#     }
# )
# status_code3 = response3.status_code
# print(status_code3)
#
# if status_code3 == 201:
#     print("Post created successfully")
#     print(response3.json())
# else:
#     print(response3.text)

# def test_get_user_list(http_session, api_base_url):
#
#     response = http_session.get(f"{api_base_url}/users/", timeout = 10)
#
#     # print(response.json())
#
#     # 1. checking status code
#     assert response.status_code == 200
#
#     # 2. checking body is JSON
#     data = response.json()
#     assert isinstance(data, list)
#
#     # 3. checking list is not empty
#     assert len (data) > 0

# task 1
# def test_get_users(http_session, api_base_url):
#     response2 = http_session.get(f"{api_base_url}/users", timeout = 10)
#     assert response2.status_code == 200
#
#     data = response2.json()
#     assert type(data) == list
#     assert len(data) > 0
#
#     user1 = data[0]
#     assert "id" in user1
#     assert "name" in user1

# task 2
# @pytest.mark.parametrize("user_id", range(1, 10))
# def test_get_user_by_id(http_session, api_base_url, user_id):
#     response2 = http_session.get(f"{api_base_url}/users/{user_id}", timeout = 10)
#     assert response2.status_code == 200
#
#     user1 = response2.json()
#     assert isinstance(user1, dict)
#     assert user1["id"] == user_id
#     print(user1["id"], user1["name"])
#     assert user1["name"] != ""

# task 3
# def test_create_post(http_session, api_base_url):
#     payload = {
#             "title": "pytest api",
#             "body": "learning pytest",
#             "userId": 1
#     }
#     response3 = http_session.post(f"{api_base_url}/posts/", json = payload, timeout = 10)
#     assert response3.status_code == 201
#     data = response3.json()
#     assert data["title"] == payload["title"]
#     assert "id" in data


#                                               Parametrized tests

# @pytest.mark.parametrize("user_id, expected_status", [
#     (1, 200),
#     (2, 200),
#     (999, 404) # ba'zi API'larda 404, jsonplaceholder’da esa ba’zan 200 + {}
# ])
# def test_get_user_by_id_status(http_session, api_base_url, user_id, expected_status):
#     resp = http_session.get(f"{api_base_url}/users/{user_id}", timeout = 10)
#
#     if user_id == 999:
#         if resp.status_code == 404:
#             assert True
#         else:
#             data = resp.json()
#             assert data == {}    # bo'sh object
#             print(data.text)
#     else:
#         assert resp.status_code == expected_status
#
#         user = resp.json()
#         assert user["id"] == user_id
#         assert user["name"] != ""
#         print(user["id"], user["name"])

# Validation Post request
# @pytest.mark.regression
# @pytest.mark.api
# def test_create_product(auth_session, api_base_url):
#     payload = {
#         "name": "pytest valid product9",
#         "type": 4,
#         "measurement": 15,
#         "division": 4,
#         "prices": [{
#              "cash_currency": 1,
#              "cash_price": "12000.000",
#              "price_list": 4,
#              "transfer_currency": 1,
#              "transfer_price": "12000.000"
#         }]
#     }
#     resp = auth_session.post(f"{api_base_url}/ru/api/v1/main/product/", json = payload, timeout = 10)
#     assert resp.status_code == 201
#
#     data = resp.json()
#     assert "id" in data
#     assert data["name"] == payload["name"]
#     assert data["type"]["id"] == payload["type"]

# Negative validation test POST  create product
# def test_create_product_without_name(auth_session, api_base_url):
#
#     payload = {
#         "type": 4,
#         "measurement": 15,
#         "division": 4,
#         "prices": [{
#              "cash_currency": 1,
#              "cash_price": "12000.000",
#              "price_list": 4,
#              "transfer_currency": 1,
#              "transfer_price": "12000.000"
#         }]
#     }
#
#     resp = auth_session.post(f"{api_base_url}/ru/api/v1/main/product/", json = payload, timeout = 10)
#     assert resp.status_code == 405
#     data = resp.json()
#     assert "name" in data
#     assert len(data["name"]) > 0
#     assert data["name"][0] == "Это поле обязательно к заполнению"
    # print(data)


# def test_change_order_status(auth_session, api_base_url):
#     STATUSES = {
#         "Not confirmed",
#         "During",
#         "In stock",
#         "transferred to deliver",
#         "Delivered",
#         "Canceled"
#     }

# @pytest.mark.api
# @pytest.mark.regression
# @pytest.mark.parametrize("new_status", ["0", "1", "2", "3", "5"])
# def test_change_order_status(auth_session, api_base_url, new_status):
#     payload={
#         "change_is_paid": False,
#         "change_user": False,
#         "deal_type": "0",
#         "delivery_date_to_accepted": False,
#         "order_list": ["328"],  # mavjud order id
#         "status_change": True,
#         "status": new_status
#     }
#     # 2- change order status
#     status_resp = auth_session.post(
#         f"{api_base_url}/ru/api/v1/sales/order/bulk_update/",
#         json = payload,
#         timeout = 10
#     )
#     assert status_resp.status_code == 200, status_resp.text
#
#     get_resp = auth_session.get(
#         f"{api_base_url}/ru/api/v1/sales/order/328",
#         timeout = 10
#     )
#
#     assert get_resp.status_code == 200
#     order = get_resp.json()
#     assert order["status"] == f"{new_status}"
    # print(order)

# def test_auth_works(auth_session, api_base_url, timeout):
#     resp = auth_session.get(f"{api_base_url}/ru/api/v1/main/product/", timeout=timeout)
#     assert resp.status_code == 200
    # data = resp.json()
    # assert data["count"] == 70

