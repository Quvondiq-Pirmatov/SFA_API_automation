def test_measurement_negative(auth_session, api_base_url, timeout):
    res = auth_session.post(
        f"{api_base_url}/ru/api/v1/main/measurement/",
        json={},
        timeout=timeout
    )
    assert res.status_code == 400, res.text
