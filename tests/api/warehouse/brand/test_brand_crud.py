def test_brand_crud(auth_session, api_base_url, timeout):
    print("test_brand_crud: ")
    #CREATE
    resp = auth_session.post(
        f"{api_base_url}/ru/api/v1/main/brand/",
        json={
            "name": "avto brand2",
            "division": 9
        },
        timeout=timeout
    )
    assert resp.status_code == 201, resp.text
    print("Create:", resp.status_code)
    brand_id = resp.json()["id"]

    #READ
    resp = auth_session.get( f"{api_base_url}/ru/api/v1/main/brand/{brand_id}/", timeout=timeout )
    assert resp.status_code == 200, resp.text
    print("Read:", resp.status_code)

    #UPDATE
    resp = auth_session.put(
        f"{api_base_url}/ru/api/v1/main/brand/{brand_id}/", json={"name": "avto brand3"}, timeout=timeout
    )
    assert resp.status_code == 200, resp.text
    print("Update:", resp.status_code)

    #DELETE
    resp = auth_session.delete(f"{api_base_url}/ru/api/v1/brand/{brand_id}/", timeout=timeout)
    assert resp.status_code in (204, 404), resp.text
    print("Delete:", resp.status_code)

    #chek get
    resp = auth_session.get( f"{api_base_url}/ru/api/v1/brand/{brand_id}/", timeout=timeout )
    assert resp.status_code == 404, resp.text
    print("Checked:", resp.status_code)
