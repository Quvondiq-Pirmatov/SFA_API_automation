def test_product_crud(auth_session, api_base_url, timeout):
    print("test_product_crud: ")
    res = auth_session.post(
        f"{api_base_url}/ru/api/v1/main/product/",
        json={
            "name": "yangi testga",
            "type": 6,
            "division": 3,
            "measurement": 15,
            # "barcodes": ['', ""],
            "prices": [
                {
                    "price_list": 4,
                    "cash_price": "12000.000",
                    "cash_currency": 1,
                    "transfer_price": "12000.000",
                    "transfer_currency": 1
                }
            ]
        },
        timeout=timeout
    )
    # Create
    assert res.status_code == 201, res.text
    # print(res.json())
    product_id = res.json()['id']
    print("Create:", res.status_code)

    # Read
    res = auth_session.get(f"{api_base_url}/ru/api/v1/main/product/{product_id}/", timeout=timeout)
    assert res.status_code == 200, res.text
    print("Read:", res.status_code)

    # Update
    res = auth_session.put(f"{api_base_url}/ru/api/v1/main/product/{product_id}/",
                           json={"name": "yangi testga update", "type": 6, "measurement": 15, "division": 3,},
                           timeout=timeout)
    assert res.status_code == 200, res.text
    print("Update:", res.status_code)

    # Delete
    res = auth_session.delete(f"{api_base_url}/ru/api/v1/main/product/{product_id}/", timeout=timeout)
    assert res.status_code in (204, 404), res.text
    print("Delete:", res.status_code, "id: ", product_id)

    #check get
    res = auth_session.get(f"{api_base_url}/ru/api/v1/main/product/{product_id}/", timeout=timeout)
    assert res.status_code in [200, 404], res.text
    print("Checked:", res.status_code)
