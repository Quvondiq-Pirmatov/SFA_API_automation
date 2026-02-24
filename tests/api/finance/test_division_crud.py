def test_division_crud(auth_session, api_base_url, timeout):
    print("test_division_crud: ")
    #Create
    resp = auth_session.post(
        f"{api_base_url}/ru/api/v1/main/division/", json={ "name": "automation division"}, timeout=timeout
    )
    assert resp.status_code == 201, resp.text
    division_id = resp.json()["id"]
    print("create: ", resp.status_code)

    #Read
    resp = auth_session.get( f"{api_base_url}/ru/api/v1/main/division/{division_id}/", timeout=timeout )
    assert resp.status_code == 200, resp.text
    print("get: ", resp.status_code)

    #Update
    resp = auth_session.put( f"{api_base_url}/ru/api/v1/main/division/{division_id}/", json={"name": "update division"}, timeout=timeout )
    assert resp.status_code == 200, resp.text
    print("update: ", resp.status_code)

    #Delete
    resp = auth_session.delete(f"{api_base_url}/ru/api/v1/main/division/{division_id}/", timeout=timeout )
    assert resp.status_code in (204, 404), resp.text
    print("delete: ", resp.status_code)

    #check get
    resp = auth_session.get(f"{api_base_url}/ru/api/v1/main/division/{division_id}/", timeout=timeout )
    assert resp.status_code == 404, resp.text
    print("check: ", resp.status_code)