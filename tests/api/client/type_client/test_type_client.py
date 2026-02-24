from rich import print

def test_type_client(auth_session, api_base_url, timeout):
    print("test_type_client: ")
    #Create
    resp = auth_session.post(f"{api_base_url}/ru/api/v1/market/market_type/", json={"name": "automation type client", "parent": None}, timeout=timeout)
    assert resp.status_code == 201, resp.text
    type_client_id = resp.json()["id"]
    print("Create: ", f"[green]{resp.status_code}[/green]")

    #Read
    respo = auth_session.get(f"{api_base_url}/ru/api/v1/market/market_type/{type_client_id}/", timeout=timeout)
    assert respo.status_code == 200, respo.text
    print("Read: ", f"[green]{respo.status_code}[/green]")

    #Update
    res = auth_session.put(f"{api_base_url}/ru/api/v1/market/market_type/{type_client_id}/", json={"name": "automation type client2", "parent": None}, timeout=timeout)
    assert res.status_code == 200, res.text
    print("Update:", f"[green]{res.status_code}[/green]")

    #Delete
    resp = auth_session.delete(f"{api_base_url}/ru/api/v1/market/market_type/{type_client_id}/", timeout=timeout)
    assert resp.status_code in (204, 404), resp.text
    print("Delete:", resp.status_code)

    #check
    resp = auth_session.get(f"{api_base_url}/ru/api/v1/market/market_type/{type_client_id}/", timeout=timeout)
    assert resp.status_code == 404, resp.text
    print("Checked:", resp.status_code)

