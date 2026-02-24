from rich import print

def test_user_crud(auth_session, api_base_url, timeout):
    print( "[bold cyan]test_user_crud: [/bold cyan]")
    #Create
    resp = auth_session.post(f"{api_base_url}/ru/api/v1/main/crud/",
                             json={
                                  "username": "automation 1",
                                  "first_name": "test",
                                  "second_name": "family",
                                  "phone_number": "+998912805652",
                                  "password": "123",
                                  "is_active": True,
                                  "job": 2,
                                  "position": 100,
                                  "verify_by_sms": False,
                                  "disable_gps": False,
                                  "track_the_plan": True,

                                  "branch": [2],
                                  "divisions": [3],
                                  "currencies": [1, 2],
                                  "price_lists": [4, 5],
                                  "stocks": [2, 1],

                                  "agents": [],
                                  "cashboxes": [],
                                  "categories": [],
                                  "request_stocks": [],
                                  "location_points": [],

                                  "delivery_man": None,
                                  "supervisor": None,
                                  "start_location": None,
                                  "new_location_point": None
                             },
                             timeout=timeout)
    assert resp.status_code == 201, resp.text
    user_id = resp.json()["id"]
    print("Create: ",  f"[green]{resp.status_code}[/green]", "id: ", user_id)

    #Read
    resp = auth_session.get(f"{api_base_url}/ru/api/v1/main/crud/{user_id}/", timeout=timeout)
    assert resp.status_code == 200, resp.text
    print("Read: ",  f"[green]{resp.status_code}[/green]")

    #Update
    resp = auth_session.put(f"{api_base_url}/ru/api/v1/main/crud/{user_id}/",
                            json={
                                "username": "automation 2",
                                "first_name": "test2",
                                "second_name": "family",
                                "phone_number": "+998912805652",
                                "password": "123",
                                "is_active": True,
                                "job": 2,
                                "position": 100,
                                "verify_by_sms": False,
                                "disable_gps": False,
                                "track_the_plan": True,

                                "branch": [2],
                                "divisions": [3],
                                "currencies": [1, 2],
                                "price_lists": [4, 5],
                                "stocks": [2, 1],

                                "agents": [],
                                "cashboxes": [],
                                "categories": [],
                                "request_stocks": [],
                                "location_points": [],

                                "delivery_man": None,
                                "supervisor": None,
                                "start_location": None,
                                "new_location_point": None
                            },
                            timeout=timeout)
    assert resp.status_code == 200, resp.text
    print("Update: ",  f"[green]{resp.status_code}[/green]")

    #Delete
    resp = auth_session.delete(f"{api_base_url}/ru/api/v1/main/crud/{user_id}/", timeout=timeout)
    assert resp.status_code in (204, 404), resp.text
    print("Delete: ", f"[red]{resp.status_code}[/red]")

    #check get
    resp = auth_session.get(f"{api_base_url}/ru/api/v1/main/crud/{user_id}/", timeout=timeout)
    assert resp.status_code in [200,404], resp.text
    print("Check: ", f"[green]{resp.status_code}[/green]")