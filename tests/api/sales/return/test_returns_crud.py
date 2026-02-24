from rich import print
from datetime import datetime, timedelta

def today():
    return datetime.now().strftime("%Y-%m-%d")

def tomorrow():
    return (datetime.now() + timedelta(days=1)).strftime("%Y-%m-%d")

created_date = f"{today()} 00:00"

def test_return_crud(api_base_url, auth_session, timeout):
    print("[bold cyan]test_return_crud:[/bold cyan]")
    #Create
    resp = auth_session.post(f"{api_base_url}/ru/api/v1/sales/order_return/from_client/",
                             json={
                                  "price_list": "1",
                                  "created_date": created_date,
                                  "order_return": 0,
                                  "service_date": None,
                                  "stock": 2,
                                  "delivery_man": 240,
                                  "market": 117,
                                  "zero_balances": False,
                                  "products": [
                                    {
                                      "order_product_id": 1086,
                                      "amount": "1.000",
                                      "product": 139
                                    }
                                  ]
                             },
                             timeout=timeout
                             )
    return_id = resp.json()["id"]
    assert resp.status_code == 201, resp.text
    print("Create: ", f"[green]{resp.status_code}[/green]", return_id)

    #Read
    resp = auth_session.get(f"{api_base_url}/ru/api/v1/sales/order_return/{return_id}/", timeout=timeout)
    assert resp.status_code == 200, resp.text
    print("Read: ", f"[green]{resp.status_code}[/green]")

    #Update
    resp = auth_session.put(f"{api_base_url}/ru/api/v1/sales/order_return/{return_id}/from_client_update/",
                            json={
                              "client": 117,
                              "delivery_man": 240,
                              "market": 117,
                              "stock": 2,
                              "currency": 1,
                              "custom_payment_type": "cash",
                              "created_date": created_date,
                              "service_date": None,
                              "comment": "return updated",
                              "products": [
                                {
                                  "id": 108,
                                  "order_product_id": 1086,
                                  "product": 139,
                                  "amount": 2,
                                  "cost": 0
                                }
                              ]
                            },
                            timeout=timeout)
    assert resp.status_code == 200, resp.text
    print("Update: ", f"[green]{resp.status_code}[/green]")

    #Delete
    resp = auth_session.post(f"{api_base_url}/ru/api/v1/sales/order_return/{return_id}/cancel/", json={}, timeout=timeout)
    assert resp.status_code in (200, 204, 404), resp.text
    print("Delete: ", f"[red]{resp.status_code}[/red]")

    #Check
    resp = auth_session.get(f"{api_base_url}/ru/api/v1/sales/order_return/{return_id}/", timeout=timeout)
    assert resp.status_code in (200, 404), resp.text
    print("Check: ", f"[green]{resp.status_code}[/green]")