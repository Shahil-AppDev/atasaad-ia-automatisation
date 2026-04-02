"""
Local integration test — runs against the live uvicorn server on port 8000.
"""
import httpx
import sys
import uuid

BASE = "http://127.0.0.1:8000"
PASS = "\033[92m PASS\033[0m"
FAIL = "\033[91m FAIL\033[0m"

results = []

def check(name: str, condition: bool, detail: str = ""):
    icon = PASS if condition else FAIL
    print(f"{icon}  {name}" + (f" — {detail}" if detail else ""))
    results.append(condition)

with httpx.Client(base_url=BASE, timeout=10) as c:

    # 1. Health
    r = c.get("/health")
    check("Health check", r.status_code == 200 and r.json()["status"] == "ok", r.json().get("mode",""))

    # 2. OpenAPI spec
    r = c.get("/api/openapi.json")
    paths = list(r.json().get("paths", {}).keys())
    check("OpenAPI spec loaded", r.status_code == 200 and len(paths) > 0, f"{len(paths)} routes")
    for p in paths:
        print(f"        {p}")

    # 3. Register (unique email per run)
    test_email = f"ci_{uuid.uuid4().hex[:6]}@tikflow.ai"
    r = c.post("/api/v1/auth/register", json={"name": "Test User", "email": test_email, "password": "TestPass123"})
    check("Register new user", r.status_code == 201, f"status={r.status_code}")
    token = r.json().get("access_token", "") if r.status_code == 201 else ""

    # 4. Login
    r = c.post("/api/v1/auth/login", json={"email": test_email, "password": "TestPass123"})
    check("Login", r.status_code == 200, "JWT received")
    token = r.json().get("access_token", token)

    # 5. Duplicate register -> 409
    r = c.post("/api/v1/auth/register", json={"name": "Dup", "email": test_email, "password": "TestPass123"})
    check("Duplicate register blocked", r.status_code == 409, r.json().get("detail",""))

    # 6. Wrong password → 401
    r = c.post("/api/v1/auth/login", json={"email": "ci@tikflow.ai", "password": "WrongPass!"})
    check("Wrong password rejected", r.status_code == 401)

    auth = {"Authorization": f"Bearer {token}"}

    # 7. List videos (authenticated)
    r = c.get("/api/v1/videos/", headers=auth)
    check("List videos (authed)", r.status_code == 200, f"{len(r.json())} videos")

    # 8. List videos without token -> 401/403
    r = c.get("/api/v1/videos/")
    check("Videos blocked without token", r.status_code in (401, 403), f"got {r.status_code}")

    # 9. List automations
    r = c.get("/api/v1/automations/", headers=auth)
    check("List automations (authed)", r.status_code == 200, f"{len(r.json())} automations")

    # 10. List accounts
    r = c.get("/api/v1/accounts/", headers=auth)
    check("List accounts (authed)", r.status_code == 200, f"{len(r.json())} accounts")

    # 11. n8n webhook — wrong secret -> 401
    r = c.post("/api/v1/webhooks/n8n", json={"event": "test"}, headers={"x-webhook-secret": "wrong"})
    check("Webhook wrong secret -> 401", r.status_code == 401)

    # 12. n8n webhook — valid secret, unknown event -> ignored (no Redis needed)
    r = c.post("/api/v1/webhooks/n8n", json={"event": "unknown.event"}, headers={"x-webhook-secret": "change_me"})
    ok = r.status_code == 200 and r.json().get("status") == "ignored"
    check("Webhook unknown event -> ignored", ok, f"status={r.status_code} body={r.text[:60]}")

    # 13. Create automation
    r = c.post("/api/v1/automations/", json={"name": "Test Workflow", "n8n_workflow_id": "wf-001", "trigger_type": "manual"}, headers=auth)
    check("Create automation", r.status_code == 201, f"status={r.status_code}")

print()
passed = sum(results)
total = len(results)
if passed == total:
    print(f"\033[92m{'='*40}\n  ALL {total}/{total} TESTS PASSED\n{'='*40}\033[0m")
else:
    print(f"\033[91m{'='*40}\n  {total-passed} TESTS FAILED ({passed}/{total} passed)\n{'='*40}\033[0m")
    sys.exit(1)
