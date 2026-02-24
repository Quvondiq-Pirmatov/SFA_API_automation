from rich import print
from datetime import datetime, timedelta

def today():
    return datetime.now().strftime("%Y-%m-%d")

def tomorrow():
    return (datetime.now() + timedelta(days=1)).strftime("%Y-%m-%d")

created_date = f"{today()} 00:00"
date_delivery = tomorrow()
payment_date = tomorrow()


def test_order_crud(auth_session, api_base_url, timeout):
    print("[bold cyan]test_order_crud:[/bold cyan]")
    #Create
    resp = auth_session.post(f"{api_base_url}/ru/api/v1/sales/order/",
                             json={
                                  "stock": 2,
                                  "currency": 1,
                                  "created_date": created_date,
                                  "date_delivery": date_delivery,
                                  "payment_date": payment_date,
                                  "payment_type": "bank",
                                  "custom_payment_type": "bank",
                                  "payment_term": 1,
                                  "deal_type": 0,
                                  "delivery_type": "delivery",
                                  "delivery_man": 240,
                                  "market": 125,
                                  "price_list": 4,
                                  "user": 195,
                                  "is_confirmed": True,
                                  "with_net_cost": False,
                                  "products": [
                                    {
                                      "product": 6,
                                      "amount": "2.000",
                                      "custom_price": "12000.000"
                                    },
                                    {
                                      "product": 5,
                                      "amount": "2.000",
                                      "custom_price": "12000.000"
                                    }
                                  ],
                                  "services": []
                            },
                             timeout=timeout)
    order_id = resp.json()["id"]
    assert resp.status_code == 201, resp.text
    print("create: ", f"[green]{resp.status_code}[/green]", "order_id: ", order_id)

    #Read
    resp = auth_session.get(f"{api_base_url}/ru/api/v1/sales/order/{order_id}/", timeout=timeout)
    assert resp.status_code == 200, resp.text
    print("Read: ", f"[green]{resp.status_code}[/green]")

    #Update
    resp = auth_session.put(f"{api_base_url}/ru/api/v1/sales/order/{order_id}/",
                            json={
                              "deal_type": 0,
                                "stock": 2,
                                "currency": 1,
                                "market": 125,
                                "price_list": 4,
                                "user": 195,
                                "delivery_man": 240,
                                "delivery_type": "delivery",
                                "payment_type": "cash",
                                "custom_payment_type": "cash",
                                "date_delivery": date_delivery,
                                "payment_date": payment_date,
                                "is_confirmed": True,
                                "products": [
                                    {"product": 6, "amount": "3.000", "custom_price": "12000.000"}
                                ],
                                "services": []
                            },
                            timeout=timeout
    )
    assert resp.status_code == 200, resp.text
    print("Update: ", f"[green]{resp.status_code}[/green]")

    #Delete
    resp = auth_session.post(f"{api_base_url}/ru/api/v1/sales/order/{order_id}/cancel/", json={}, timeout=timeout)
    assert resp.status_code in (200, 204, 404), resp.text
    print("Delete: ", f"[red]{resp.status_code}[/red]")

    #Check
    resp = auth_session.get(f"{api_base_url}/ru/api/v1/sales/order/{order_id}/", timeout=timeout)
    assert resp.status_code in (200, 404), resp.text
    print("Check: ", f"[green]{resp.status_code}[/green]")