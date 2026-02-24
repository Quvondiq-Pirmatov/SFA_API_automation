from rich import print

def test_quiz_crud(api_base_url, auth_session, timeout):
    print("[bold cyan]Testing quiz crud...[/bold cyan]")
    #Create
    resp = auth_session.post(f"{api_base_url}/ru/api/v1/main/quiz/",
                             json={
                                  "name": "automation oprosnik",
                                  "position": "14",
                                  "is_active": True,
                                  "options": [
                                    {
                                      "name": "automation oprosnik",
                                      "select_type": "radio",
                                      "field_type": "text",
                                      "multi_limit": 1,
                                      "products": [],
                                      "balls": [],
                                      "values": ["ha ishlavotti", "yo'q ishlamayapti", "3 ball"
                                      ]
                                    }
                                  ]
                                },
                             timeout=timeout
    )
    quiz_id = resp.json()["id"]
    assert resp.status_code == 201, resp.text
    print("Create: ", f"[green]{resp.status_code}[/green]")

    #Read
    resp = auth_session.get(f"{api_base_url}/ru/api/v1/main/quiz/{quiz_id}/", timeout=timeout)
    assert resp.status_code == 200, resp.text
    print("Read: ", f"[green]{resp.status_code}[/green]")

    #Update
    resp = auth_session.put(f"{api_base_url}/ru/api/v1/main/quiz/{quiz_id}/",
                            json={
                              "name": "automation oprosnik 2",
                              "position": "9",
                              "is_active": True,
                              "is_required": False,
                              "has_ball_system": False,
                              "is_store_check": False,
                              "comment": None,
                              "options": [
                                {
                                  "name": "oprosnik ishlavottimi update",
                                  "select_type": "radio",
                                  "field_type": "text",
                                  "multi_limit": 1,
                                  "is_required": False,
                                  "is_rival": False,
                                  "check_amount": False,
                                  "check_price": False,
                                  "position": None,
                                  "products": [],
                                  "balls": [],
                                  "values": [
                                    "ha ishlavotti",
                                    "yo'q ishlamayapti"
                                  ]
                                }
                              ]
                            },
                            timeout=timeout
    )
    assert resp.status_code == 200, resp.text
    print("Update: ", f"[green]{resp.status_code}[/green]")

    #Delete
    resp = auth_session.delete(f"{api_base_url}/ru/api/v1/main/quiz/{quiz_id}/", timeout=timeout)
    assert resp.status_code in (200, 204), resp.text
    print("Delete: ", f"[red]{resp.status_code}[/red]")

    #Check
    resp = auth_session.get(f"{api_base_url}/ru/api/v1/main/quiz/{quiz_id}/", timeout=timeout)
    assert resp.status_code in (200, 404), resp.text
    print("Read: ", f"[green]{resp.status_code}[/green]")

