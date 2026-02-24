from rich import print
def test_provider_crud(auth_session, api_base_url, timeout):
    print("[bold cyan]test_provider_crud:[/bold cyan]")
    #Create
    resp = auth_session.post(f"{api_base_url}/ru/api/v1/stock/provider/",
                             json={
                                 "name": "automation provider",
                                  "address": "mesto",
                                  "branch": 1,
                                  "division": 3,
                                  "category": 76,
                                  "contacts": [
                                    {
                                      "name": "test aka",
                                      "phone": "+998997077707"
                                    }
                                  ]
                             },
                             timeout=timeout)
    assert resp.status_code == 201, resp.text
    provider_id = resp.json()["id"]
    print("Create: ", f"[green]{resp.status_code}[/green]", provider_id)

    #Read
    resp = auth_session.get(f"{api_base_url}/ru/api/v1/stock/provider/{provider_id}/", timeout=timeout)
    assert resp.status_code == 200, resp.text
    print("Read: ", f"[green]{resp.status_code}[/green]")

    #Update
    resp = auth_session.put(f"{api_base_url}/ru/api/v1/stock/provider/{provider_id}/",
                            json={
                                  "name": "automation 2 provider",
                                  "address": "mesto",
                                  "branch": 1,
                                  "division": 3,
                                  "category": 76,
                                  "contacts": [
                                    {
                                      "name": "test aka",
                                      "phone": "+998997077707"
                                    }
                                  ]
                            },
                            timeout=timeout)
    assert resp.status_code == 200, resp.text
    print("Update: ", f"[green]{resp.status_code}[/green]")

    #Delete
    resp = auth_session.delete(f"{api_base_url}/ru/api/v1/stock/provider/{provider_id}/", timeout=timeout)
    assert resp.status_code in (204, 404), resp.text
    print("Delete: ", f"[red]{resp.status_code}[/red]")

    #check get
    resp = auth_session.get(f"{api_base_url}/ru/api/v1/stock/provider/{provider_id}/", timeout=timeout)
    assert resp.status_code in [200, 404], resp.text
    print("Check: ", f"[green]{resp.status_code}[/green]")