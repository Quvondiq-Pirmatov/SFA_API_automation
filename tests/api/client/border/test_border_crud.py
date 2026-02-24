from rich import print
def test_border_crud(auth_session, api_base_url, timeout):
    print("[bold cyan]test_border_crud:[/bold cyan]")
    resp = auth_session.post(f"{api_base_url}/ru/api/v1/market/border/",
                             json={
                                 "title": "automation border3",
                                  "branch": 2,
                                  "coordinates": {
                                    "type": "Polygon",
                                    "coordinates": [None]
                                  },
                                  "update_market_border": True

                             },
                             timeout=timeout
    )
    border_id = resp.json()["id"]
    assert resp.status_code == 201, resp.text
    print("create: ", f"[green]{resp.status_code}[/green]", "market_id: ", border_id)

    #Read
    resp = auth_session.get(f"{api_base_url}/ru/api/v1/market/border/{border_id}/", timeout=timeout)
    assert resp.status_code == 200, resp.text
    print("Read: ", f"[green]{resp.status_code}[/green]")

    #Update
    resp = auth_session.put(f"{api_base_url}/ru/api/v1/market/border/{border_id}/",
                            json={
                                "title": "testik 2",
                                  "branch": 2,
                                  "coordinates": {
                                    "type": "Polygon",
                                    "coordinates": [None]
                                  },
                                  "update_market_border": True
                            },
                            timeout=timeout
    )
    assert resp.status_code == 200, resp.text
    print("Update: ", f"[green]{resp.status_code}[/green]")

    #Delete
    resp = auth_session.delete(f"{api_base_url}/ru/api/v1/market/border/{border_id}/", timeout=timeout)
    assert resp.status_code in (204, 404), resp.text
    print("Delete: ", f"[red]{resp.status_code}[/red]")

    #Check
    resp = auth_session.get(f"{api_base_url}/ru/api/v1/market/border/{border_id}/", timeout=timeout)
    assert resp.status_code == 404, resp.text
    print("Check: ", resp.status_code)