from rich import print

def test_permissions_crud(auth_session, api_base_url, timeout):
    print("[bold cyan]test_permissions_crud[/bold cyan]")
    #Create
    resp = auth_session.post(f"{api_base_url}/ru/api/v1/main/position/", json={"name": "automation permission", "groups": [205]}, timeout=timeout)
    assert resp.status_code == 201, resp.text
    permission_id = resp.json()["id"]
    print("Create: ",  f"[green]{resp.status_code}[/green]")

    #Read
    resp = auth_session.get(f"{api_base_url}/ru/api/v1/main/position/{permission_id}/", timeout=timeout)
    assert resp.status_code == 200, resp.text
    print("Read: ",  f"[green]{resp.status_code}[/green]")

    #Update
    res = auth_session.put(f"{api_base_url}/ru/api/v1/main/position/{permission_id}/", json={"name": "automation permission2", "groups": [205]}, timeout=timeout)
    assert res.status_code == 200, res.text
    print("Update: ",  f"[green]{resp.status_code}[/green]")

    #Delete
    res = auth_session.delete(f"{api_base_url}/ru/api/v1/main/position/{permission_id}/", timeout=timeout)
    assert res.status_code in (204, 404), res.text
    print("Delete: ",  res.status_code)

    #check get
    resp = auth_session.get(f"{api_base_url}/ru/api/v1/main/position/{permission_id}/", timeout=timeout)
    assert resp.status_code == 404, res.text
    print("Check: ", resp.status_code)