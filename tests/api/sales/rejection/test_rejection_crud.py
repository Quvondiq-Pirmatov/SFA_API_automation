from rich import print
from datetime import datetime, timedelta

def today():
    return datetime.now().strftime("%Y-%m-%d")

def tomorrow():
    return (datetime.now() + timedelta(days=1)).strftime("%Y-%m-%d")

created_date = f"{today()} 00:00"

def test_rejection_crud(api_base_url, auth_session, timeout):
    print("[bold cyan]test_rejection_crud[/bold cyan]")
    #Create
    resp = auth_session.post(f"{api_base_url}/ru/api/v1/market/rejection/",
                             json={
                                  "comment": "Точка закрыт",
                                  "created_mobile_time": 1769666031399,
                                  "distance": 90.74544221552567,
                                  "location": {
                                    "lat": 41.33388166666667,
                                    "lon": 69.326855
                                  },
                                  "market_uuid": "d045db3d-d7e7-4155-bc45-ea7d683b8da6",
                                  "photo_uid": [],
                             },
                             timeout=timeout)
    rejection_id = resp.json()["id"]
    assert resp.status_code == 201, resp.text
    print("Create:", f"[green]{resp.status_code}[/green]", rejection_id)

    #Read
    resp = auth_session.get(f"{api_base_url}/ru/api/v1/market/rejection/{rejection_id}/", timeout=timeout)
    assert resp.status_code == 200, resp.text
    print("Read:", f"[green]{resp.status_code}[/green]")

    # #Update
    # resp = auth_session.put(f"{api_base_url}/ru/api/v1/market/rejection/{rejection_id}/", json={"reason": "automation rejection2"}, timeout=timeout)
    # assert resp.status_code == 200, resp.text
    # print("Update:", f"[green]{resp.status_code}[/green]")
    #
    # #Delete
    # resp = auth_session.delete(f"{api_base_url}/ru/api/v1/market/rejection/{rejection_id}/", timeout=timeout)
    # assert resp.status_code in (204, 404), resp.text
    # print("Delete:", f"[green]{resp.status_code}[/green]")
    #
    # #Check
    # resp = auth_session.get(f"{api_base_url}/ru/api/v1/market/rejection/{rejection_id}/", timeout=timeout)
    # assert resp.status_code == 404, resp.text
    # print("Check:", f"[green]{resp.status_code}[/green]")