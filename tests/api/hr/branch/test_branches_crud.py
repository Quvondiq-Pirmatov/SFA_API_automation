def test_branch_crud(auth_session, api_base_url, timeout):
    print("test_branch_crud: ")
    # Create
    resp = auth_session.post(
        f"{api_base_url}/ru/api/v1/main/branch/",
        json={
            "name": "automation branch1",
            "currency": 1,
            "location": {"lat": 1.32565922588236, "lon": 69.32834255717373},
            "price_list": 4,
            "users": []
        },
        timeout=timeout
    )
    assert resp.status_code == 201, resp.text
    branch_id = resp.json()["id"]
    print("Create:", resp.status_code)

    # Read
    resp = auth_session.get(f"{api_base_url}/ru/api/v1/main/branch/{branch_id}/", timeout=timeout)
    assert resp.status_code == 200, resp.text
    print("Read:", resp.status_code)

    #Update
    resp = auth_session.put(f"{api_base_url}/ru/api/v1/main/branch/{branch_id}/", json={"name": "automation branch2"}, timeout=timeout)
    assert resp.status_code == 200, resp.text
    print("Update:", resp.status_code)

    # Delete
    resp = auth_session.delete(f"{api_base_url}/ru/api/v1/main/branch/{branch_id}/", timeout=timeout)
    assert resp.status_code in (204, 404), resp.text
    print("Delete:", resp.status_code)

    #checkt get
    resp = auth_session.get(f"{api_base_url}/ru/api/v1/main/branch/{branch_id}/", timeout=timeout)
    assert resp.status_code == 404, resp.text
    print("Check:", resp.status_code)