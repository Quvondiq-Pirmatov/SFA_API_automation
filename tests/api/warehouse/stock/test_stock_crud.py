from rich import print

def test_stock_crud(auth_session, api_base_url, timeout):
    print("test_stock_crud: ")
    #Create
    resp = auth_session.post(
        f"{api_base_url}/ru/api/v1/stock/stock/",
        json={
            "name": "automation stock4",
            "address": "address",
            "branch": 2,
            "full_name": "full name",
            "location": {"lat": 41.3176116991457, "lon": 69.2405399036538},
            "stock_manager": 195,
            "stock_type": "basic",
            "track_min_amount": False

        }, timeout=timeout)
    assert resp.status_code == 201, resp.text
    print(resp.json())
    stock_id = resp.json()["id"]
    print("Create: ", f"[green]{resp.status_code}[/green]", "id: ", stock_id)

    #Read
    resp = auth_session.get(f"{api_base_url}/ru/api/v1/stock/stock/{stock_id}/", timeout=timeout)
    assert resp.status_code == 200, resp.text
    print("Read: ", f"[green]{resp.status_code}[/green]", "id: ", stock_id)

    #Update
    resp = auth_session.put(f"{api_base_url}/ru/api/v1/stock/stock/{stock_id}/",
                            json={
                                "name": "automation stock2",
                                "address": "address",
                                "branch": 2,
                                "full_name": "full name",
                                "location": {"lat": 41.3176116991457, "lon": 69.2405399036538},
                                "stock_manager": 195,
                                "stock_type": "basic",
                                "track_min_amount": False
                            }, timeout=timeout)
    assert resp.status_code == 200, resp.text
    print("Update: ", f"[green]{resp.status_code}[/green]")

    #Delete
    # resp = auth_session.delete(f"{api_base_url}/ru/api/v1/stock/stock/{stock_id}/", timeout=timeout)
    # assert resp.status_code in (204, 404), resp.text
    # print("Delete: ", f"[red]{resp.status_code}[/red]")

    #check
    resp = auth_session.get(f"{api_base_url}/ru/api/v1/stock/stock/{stock_id}/", timeout=timeout)
    assert resp.status_code == 404, resp.text
    print("Check: ", f"[green]{resp.status_code}[/green]")
