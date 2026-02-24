from rich import print
from datetime import datetime, timedelta

def today():
    return datetime.now().strftime("%Y-%m-%d")

def tomorrow():
    return (datetime.now() + timedelta(days=1)).strftime("%Y-%m-%d")

created_date = f"{today()} 00:00"

def test_supply_return_crud(auth_session, api_base_url, timeout):
    print("[bold cyan]test_supply_return_crud:[/bold cyan]")
    #Create
    resp = auth_session.post(f"{api_base_url}/ru/api/v1/stock/supply_return/",
                             json={
                                  "provider": 4,
                                  "branch": 2,
                                  "division": 4,
                                  "currency": 1,
                                  "price_list": 4,
                                  "from_stock": 2,
                                  "payment_type": "cash",
                                  "created_date": created_date,
                                  "return_products": [
                                    {
                                      "product": 16,
                                      "amount": "5.000",
                                      "cost": "12000.000"
                                    },
                                    {
                                      "product": 15,
                                      "amount": "5.000",
                                      "cost": "12000.000"
                                    }
                                  ]
                                },
                             timeout=timeout)
    assert resp.status_code == 201, resp.text
    supply_return_id = resp.json()["id"]
    print("Create: ",  f"[green]{resp.status_code}[/green]")

    #Read
    resp = auth_session.get(f"{api_base_url}/ru/api/v1/stock/supply_return/{supply_return_id}/", timeout=timeout)
    assert resp.status_code == 200, resp.text
    print("Read: ",  f"[green]{resp.status_code}[/green]")

    #Update
    resp = auth_session.put(f"{api_base_url}/ru/api/v1/stock/supply_return/{supply_return_id}/",
                            json={
                                  "provider": 4,
                                  "branch": 2,
                                  "division": 4,
                                  "currency": 1,
                                  "price_list": 4,
                                  "from_stock": 2,
                                  "payment_type": "bank",
                                  "created_date": created_date,
                                  "comment": None,
                                  "return_products": [
                                    {
                                      "product": 37,
                                      "amount": "8.000",
                                      "cost": "12000.000"
                                    },
                                    {
                                      "product": 15,
                                      "amount": "7.000",
                                      "cost": "0.000"
                                    }
                                  ]
                                },
                            timeout=timeout)
    assert resp.status_code == 200, resp.text
    print("Update: ",  f"[green]{resp.status_code}[/green]")

    #Confirm
    # resp = auth_session.put(f"{api_base_url}/ru/api/v1/stock/supply_return/{supply_return_id}/given/",
    #                         json={
    #                           "order": 18,
    #                           "stock": 2,
    #                           "date": created_date
    #                         }
    #                         ,
    #                         timeout=timeout)
    # assert resp.status_code == 200, resp.text
    # print("Confirm: ",  f"[green]{resp.status_code}[/green]")

    #Delete
    resp = auth_session.post(f"{api_base_url}/ru/api/v1/stock/supply_return/{supply_return_id}/cancel/", timeout=timeout)
    assert resp.status_code in (200, 204, 404), resp.text
    print("Delete: ",  f"[red]{resp.status_code}[/red]")

    #Check
    resp = auth_session.get(f"{api_base_url}/ru/api/v1/stock/supply_return/{supply_return_id}/", timeout=timeout)
    assert resp.status_code in (200, 404), resp.text
    print("Check: ",  f"[green]{resp.status_code}[/green]")