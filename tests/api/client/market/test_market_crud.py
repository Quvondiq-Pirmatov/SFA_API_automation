from rich import print

def test_market_crud(auth_session, api_base_url, timeout):
    print("[bold cyan]test_market_crud:[/bold cyan]")
    #Create
    resp = auth_session.post(f"{api_base_url}/ru/api/v1/market/market/",
                             json={
                                  "name": "automation 1 market",
                                  "address": "adress",
                                  "guide": "orientr",
                                  "branch": 1,
                                  "market_type": 117,
                                  "responsible_agent": 195,
                                  "visit_frequency": 1,

                                  "contact_name": "test aka",
                                  "phones": [
                                    {
                                      "phone": "+998331023232"
                                    }
                                  ],

                                  "location": {
                                    "lat": 41.31204881489659,
                                    "lon": 69.24304962158203
                                  },

                                  "market_options": [
                                    {
                                      "option_id": 8,
                                      "option_value": "fullname"
                                    }
                                  ],

                                  "is_active": True,
                                  "is_confirmed": True,
                                  "without_bonus": False,
                                  "price_list": None
                             },
                             timeout=timeout
                             )
    assert resp.status_code == 201, resp.text
    market_id = resp.json()["id"]
    print("create: ", f"[green]{resp.status_code}[/green]", market_id)

    #Read
    resp = auth_session.get(f"{api_base_url}/ru/api/v1/market/market/{market_id}/", timeout=timeout)
    assert resp.status_code == 200, resp.text
    print("get: ", f"[green]{resp.status_code}[/green]")

    #Update
    resp = auth_session.put(f"{api_base_url}/ru/api/v1/market/market/{market_id}/",
                            json={
                                "name": "automation 2 market",
                                "address": "adress",
                                "guide": "orientr",
                                "branch": 1,
                                "market_type": 117,
                                "responsible_agent": 195,
                                "visit_frequency": 1,

                                "contact_name": "test aka",
                                "phones": [
                                    {
                                        "phone": "+998331023232"
                                    }
                                ],

                                "location": {
                                    "lat": 41.31204881489659,
                                    "lon": 69.24304962158203
                                },

                                "market_options": [
                                    {
                                        "option_id": 8,
                                        "option_value": "fullname"
                                    }
                                ],

                                "is_active": True,
                                "is_confirmed": True,
                                "without_bonus": False,
                                "price_list": None
                            },
                            timeout=timeout)
    assert resp.status_code == 200, resp.text
    print("update: ", f"[green]{resp.status_code}[/green]")

    #Delete
    resp = auth_session.delete(f"{api_base_url}/ru/api/v1/market/market/{market_id}/", timeout=timeout)
    assert resp.status_code in (204, 404), resp.text
    print("delete: ", f"[red]{resp.status_code}[/red]")

    #check get
    resp = auth_session.get(f"{api_base_url}/ru/api/v1/market/market/{market_id}/", timeout=timeout)
    assert resp.status_code in [200, 404], resp.text
    print("checked: ", f"[green]{resp.status_code}[/green]")

