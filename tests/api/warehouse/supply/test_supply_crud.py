from rich import print
import datetime
Today = datetime.date.today()
print(f"today is : {Today}")
def test_supply_crud(auth_session, api_base_url, timeout):
    print("[bold cyan]test_supply_crud:[/bold cyan]")
    #Create
    resp = auth_session.post(f"{api_base_url}/ru/api/v1/stock/supply/",
                             json={
                                 "provider": 4,
                                  "stock": 2,
                                  "branch": 2,
                                  "division": 4,
                                  "currency": 1,
                                  "date_delivery": f"{Today}",
                                  "payment_type": "bank",
                                  "is_confirmed": True,
                                  "is_from_supply": True,
                                  "products": [
                                    {
                                      "product": 5,
                                      "amount": "10.000",
                                      "cost": 90000,
                                      "series_number": None,
                                      "series_expiration_date": None,
                                      "marks": None
                                    },
                                    {
                                      "product": 6,
                                      "amount": "10.000",
                                      "cost": 80000,
                                      "series_number": None,
                                      "series_expiration_date": None,
                                      "marks": None
                                    }
                                  ]
                             },
                             timeout=timeout)
    assert resp.status_code == 201, resp.text
    supply_id = resp.json()["id"]
    print("create: ", f"[green]{resp.status_code}[/green]", supply_id)

    #Read
    resp = auth_session.get(f"{api_base_url}/ru/api/v1/stock/supply/{supply_id}/", timeout=timeout)
    assert resp.status_code == 200, resp.text
    print("get: ", f"[green]{resp.status_code}[/green]")

    #Update
    resp = auth_session.put(f"{api_base_url}/ru/api/v1/stock/supply/{supply_id}/",
                            json={
                                "provider": 4,
                                  "stock": 2,
                                  "branch": 2,
                                  "division": 4,
                                  "currency": 1,
                                  "date_delivery": f"{Today}",
                                  "payment_type": "bank",
                                  "is_confirmed": True,
                                  "is_from_supply": True,
                                  "products": [
                                    {
                                      "product": 5,
                                      "amount": "8.000",
                                      "cost": 90000,
                                      "series_number": None,
                                      "series_expiration_date": None,
                                      "marks": None
                                    },
                                    {
                                      "product": 6,
                                      "amount": "7.000",
                                      "cost": 80000,
                                      "series_number": None,
                                      "series_expiration_date": None,
                                      "marks": None
                                    }
                                  ]
                            },
                            timeout=timeout)
    assert resp.status_code == 200, resp.text
    print("update: ", f"[green]{resp.status_code}[/green]")

    #Delete    Cancel
    resp = auth_session.post(f"{api_base_url}/ru/api/v1/stock/supply/cancel/",
                             json={
                                 "pk": supply_id,
                                 "status": 3
                             },
                             timeout=timeout)
    assert resp.status_code == 200, resp.text
    print("delete: ", f"[red]{resp.status_code}[/red]")

    #check get
    resp = auth_session.get( f"{api_base_url}/ru/api/v1/stock/supply/{supply_id}/", timeout=timeout )
    assert resp.status_code in [200,404], resp.text
    print("checked: ", f"[green]{resp.status_code}[/green]")