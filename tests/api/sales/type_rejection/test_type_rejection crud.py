from rich import print
def test_type_rejection_crud(api_base_url, auth_session, timeout):
    print("[bold cyan]test_type_rejection_crud[/bold cyan]")
    #Create
    resp = auth_session.post(f"{api_base_url}/ru/api/v1/market/rejection_type/", json={"name": "automation type rejection", "solution": "automation resheniya"}, timeout=timeout)
    rejection_id = resp.json()["id"]
    assert resp.status_code == 201, resp.text
    print("Create: ",  f"[green]{resp.status_code}[/green]", rejection_id)

    #Read
    resp = auth_session.get(f"{api_base_url}/ru/api/v1/market/rejection_type/{rejection_id}/", timeout=timeout)
    assert resp.status_code == 200, resp.text
    print("Read: ", f"[green]{resp.status_code}[/green]")

    #Update
    resp = auth_session.put(f"{api_base_url}/ru/api/v1/market/rejection_type/{rejection_id}/", json={"name": "automation type rejection 2", "solution": "automation resheniya 2"}, timeout=timeout)
    assert resp.status_code == 200, resp.text
    print("Update: ", f"[green]{resp.status_code}[/green]")

    #Delete
    resp = auth_session.delete(f"{api_base_url}/ru/api/v1/market/rejection_type/{rejection_id}/", timeout=timeout)
    assert resp.status_code in (204, 404), resp.text
    print("Delete: ", resp.status_code)

    #Check
    resp = auth_session.get(f"{api_base_url}/ru/api/v1/market/rejection_type/{rejection_id}/", timeout=timeout)
    assert resp.status_code in (200, 404), resp.text
    print("Check: ", resp.status_code)
