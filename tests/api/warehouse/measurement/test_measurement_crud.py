def test_crud_measurement(auth_session, api_base_url, timeout):
    print("test_crud_measurement: ")
    # CREATE
    resp = auth_session.post(f"{api_base_url}/ru/api/v1/main/measurement/", json={"name": "avto measurment"}, timeout=timeout)
    assert resp.status_code == 201, resp.text
    measurement_id = resp.json()["id"]
    print("create: ", resp.status_code)

    #READ
    resp = auth_session.get(f"{api_base_url}/ru/api/v1/main/measurement/{measurement_id}/", timeout=timeout)
    assert resp.status_code == 200, resp.text
    print("get: ", resp.status_code)

    #UPDATE
    resp = auth_session.put(
        f"{api_base_url}/ru/api/v1/main/measurement/{measurement_id}/",
        json={"name": "update measurement"},
        timeout=timeout
    )
    assert resp.status_code == 200, resp.text
    print("update: ", resp.status_code)

    #DELETE
    resp = auth_session.delete(
        f"{api_base_url}/ru/api/v1/main/measurement/{measurement_id}/",
        timeout=timeout
    )
    assert resp.status_code in (200, 204), resp.text
    print("delete: ", resp.status_code)

    #check get
    res = auth_session.get(
        f"{api_base_url}/ru/api/v1/main/measurement/{measurement_id}/",
        timeout=timeout
    )
    assert res.status_code == 404, res.text
    print("checked: ", res.status_code)


