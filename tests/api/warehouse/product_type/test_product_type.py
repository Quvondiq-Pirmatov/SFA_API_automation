from rich import print

def test_product_type_crud(auth_session, api_base_url, timeout):
    print("[bold cyan]test_product_type_crud[/bold cyan]")
    # Create
    resp = auth_session.post(
        f"{api_base_url}/ru/api/v1/main/product_type/",
        json={
            "division": 3,
            "name": "avtomation type",
            "image": None,
            "order": 5
        },
        timeout=timeout
    )
    assert resp.status_code == 201, resp.text
    type_id = resp.json()["id"]
    print("[blue]Create[/blue]:", resp.status_code)
    # print(f"Create:", resp.status_code)

    #Read
    resp = auth_session.get( f"{api_base_url}/ru/api/v1/main/product_type/{type_id}/", timeout=timeout )
    assert resp.status_code == 200, resp.text
    print(f"[cyan]Read[/cyan]:", f"[green]{resp.status_code}[/green]")


    #Update
    resp = auth_session.put(
        f"{api_base_url}/ru/api/v1/main/product_type/{type_id}/",
        json={"name": "avtomation type2", "division": 3},
        timeout=timeout
    )
    assert resp.status_code == 200, resp.text
    print(f"[yellow]Update[/yellow]:", f"[green]{resp.status_code}[/green]")

    #Delete
    resp = auth_session.delete(f"{api_base_url}/ru/api/v1/main/product_type/{type_id}/", timeout=timeout)
    assert resp.status_code in (204, 404), resp.text
    print("[magenta]Delete[/magenta]:", f"[red]{resp.status_code}[/red]")

    #chek get
    resp = auth_session.get( f"{api_base_url}/ru/api/v1/main/product_type/{type_id}/", timeout=timeout )
    assert resp.status_code == 404, resp.text
    print(f"[green]Check[/green]:", f"[green]{resp.status_code}[/green]")

