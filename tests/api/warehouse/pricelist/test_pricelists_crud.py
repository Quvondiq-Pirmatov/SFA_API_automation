def test_pricelist_crud(api_base_url, auth_session, timeout):
    print("test_pricelist_crud: ")
    #CREATE
    resp = auth_session.post(
        f"{api_base_url}/ru/api/v1/sales/price_list/",
        json={
            "position": 1,
            "currency": 1,
            "name": "automation pricelist7",
            "connected_price_list": None,
            "calc_method": None,
            "method_values": []
        },
        timeout=timeout
    )
    assert resp.status_code == 201, resp.text
    pricelist_id = resp.json()["id"]
    print("create: ", resp.status_code)

    #read
    resp = auth_session.get(f"{api_base_url}/ru/api/v1/sales/price_list/{pricelist_id}/")
    assert resp.status_code == 200, resp.text
    print("get: ", resp.status_code)

    #UPDATE
    resp = auth_session.put(
        f"{api_base_url}/ru/api/v1/sales/price_list/{pricelist_id}/", json={"name": "automation proo7", "currency":1}, timeout=timeout
    )
    assert resp.status_code == 200, resp.text
    print("update: ", resp.status_code)
    #
    #delete
    resp = auth_session.delete(f"{api_base_url}/ru/api/v1/sales/price_list/{pricelist_id}/")
    assert resp.status_code in (204, 404), resp.text
    print("delete: ", resp.status_code)

    #check get
    resp = auth_session.get(f"{api_base_url}/ru/api/v1/sales/price_list/{pricelist_id}/")
    assert resp.status_code == 404, resp.text
    print("checked: ", resp.status_code)

