from rich import print

def test_provider_category_crud(auth_session, api_base_url, timeout):
    print("[bold cyan]test_provider_category_crud:[/bold cyan]")

    #Create
    resp = auth_session.post(f"{api_base_url}/ru/api/v1/stock/provider_category/",
                             json={"name": "automation provider category"},
                             timeout=timeout)
    assert resp.status_code == 201, resp.text
    provider_category_id = resp.json()["id"]
    print("Create: ", f"[green]{resp.status_code}[/green]", provider_category_id)

    #Read
    resp = auth_session.get(f"{api_base_url}/ru/api/v1/stock/provider_category/{provider_category_id}/", timeout=timeout)
    assert resp.status_code == 200, resp.text
    print("Read: ", f"[green]{resp.status_code}[/green]")

    #Update
    resp = auth_session.put(f"{api_base_url}/ru/api/v1/stock/provider_category/{provider_category_id}/", json={"name": "automation provider category2"}, timeout=timeout)
    assert resp.status_code == 200
    print("Update: ", f"[green]{resp.status_code}[/green]")

    #Delete
    resp = auth_session.delete(f"{api_base_url}/ru/api/v1/stock/provider_category/{provider_category_id}/", timeout=timeout)
    assert resp.status_code in (204, 404), resp.text
    print("Delete: ", f"[red]{resp.status_code}[/red]")

    #check get
    resp = auth_session.get(f"{api_base_url}/ru/api/v1/stock/provider_category/{provider_category_id}/", timeout=timeout)
    assert resp.status_code in (204, 404), resp.text
    print("Check: ", f"[green]{resp.status_code}[/green]")
