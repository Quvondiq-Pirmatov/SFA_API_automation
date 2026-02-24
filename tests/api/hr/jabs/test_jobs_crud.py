def test_jobs_crud(auth_session, api_base_url, timeout):
    print("test_jobs_crud: ")
    #Create
    resp = auth_session.post(
        f"{api_base_url}/ru/api/v1/main/jobs/",
        json={"name": "automation job"},
        timeout=timeout
    )
    jobs_id = resp.json()["id"]
    assert resp.status_code == 201, resp.text
    print("Create:", resp.status_code, "id: ", jobs_id)

    # Read
    resp = auth_session.get(f"{api_base_url}/ru/api/v1/main/jobs/{jobs_id}/", timeout=timeout)
    assert resp.status_code == 200, resp.text
    print("Read:", resp.status_code)


    #Update
    resp = auth_session.put(f"{api_base_url}/ru/api/v1/main/jobs/{jobs_id}/", json={"name": "automation job2"}, timeout=timeout)
    assert resp.status_code == 200
    print("Update:", resp.status_code, "id: ", jobs_id)

    #Delete
    resp = auth_session.delete(f"{api_base_url}/ru/api/v1/main/jobs/{jobs_id}/", timeout=timeout)
    assert resp.status_code in (204, 404), resp.text
    print("Delete:", resp.status_code, "id: ", jobs_id)

    #check get
    resp = auth_session.get(f"{api_base_url}/ru/api/v1/main/jobs/{jobs_id}/", timeout=timeout)
    assert resp.status_code == 404, resp.text
    print("Check:", resp.status_code)

