from rich import print
print("[bold cyan]test_market_option_crud: Atribut CRUD can not run because 'Кэш-атребут магазина' don't allowed!!![/bold cyan]")


# def test_market_option_crud(auth_session, api_base_url, timeout):
#     print("test_market_option_crud: ")
#     #Create
#     resp = auth_session.post(f"{api_base_url}/ru/api/v1/market/options/",
#                              json={
#                                  "name": "automation market option1",
#                                  "field_type": "text",
#                                  "market_cache_number": 10,
#                                  "is_all_type": True,
#                                  "is_required": False
#                              },
#                              timeout=timeout)
#     assert resp.status_code == 201, resp.text
#     option_id = resp.json()["id"]
#     print("Create: ", f"[green]{resp.status_code}[/green]")
#
#     #Read
#     resp = auth_session.get(f"{api_base_url}/ru/api/v1/market/options/{option_id}/", timeout=timeout)
#     assert resp.status_code == 200, resp.text
#     print("Read: ", f"[green]{resp.status_code}[/green]")
#
#     #Update
#     resp = auth_session.put(f"{api_base_url}/ru/api/v1/market/options/{option_id}/",
#                             json={
#                                 "name": "automation market option2",
#                                 "field_type": "text",
#                                 "market_cache_number": 10,
#                                 "is_all_type": True,
#                                 "is_required": False
#                             },
#                             timeout=timeout)
#     assert resp.status_code == 200, resp.text
#     print("Update: ", f"[green]{resp.status_code}[/green]")
#
#     #Delete
#     resp = auth_session.delete(f"{api_base_url}/ru/api/v1/market/options/{option_id}/", timeout=timeout)
#     assert resp.status_code in (204, 404), resp.text
#     print("Delete: ", f"[red]{resp.status_code}[/red]")
#
#     #check get
#     resp = auth_session.get(f"{api_base_url}/ru/api/v1/market/options/{option_id}/", timeout=timeout)
#     assert resp.status_code in (200,404), resp.text
#     print("Check: ", f"[green]{resp.status_code}[/green]")

