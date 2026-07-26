from fastapi.testclient import TestClient

from app.hints import next_hint
from app.main import app
from app.progress import ProgressStore

client = TestClient(app)


def test_list_problems():
    r = client.get("/problems")
    assert r.status_code == 200
    problems = r.json()["problems"]
    assert len(problems) >= 3
    assert all("id" in p and "difficulty" in p for p in problems)


def test_problem_detail():
    r = client.get("/problems/two-sum")
    assert r.status_code == 200
    data = r.json()
    assert data["title"] == "Two Sum"
    assert "starter_code" in data


def test_unknown_problem():
    assert client.get("/problems/nope").status_code == 404


def test_socratic_hints_never_empty():
    h = next_hint("two-sum", 0)
    assert h["hint"]
    assert "answer" not in h["hint"].lower()


def test_hint_api_records_progress():
    r = client.post("/hints/two-sum", json={"user_id": "alice", "level": 0})
    assert r.status_code == 200
    assert "hint" in r.json()
    prog = client.get("/progress/alice").json()
    assert prog["details"]["two-sum"]["hints_used"] == 1


def test_progress_solve_flow():
    store = ProgressStore()
    store.record_attempt("bob", "two-sum")
    store.mark_solved("bob", "two-sum")
    out = store.get("bob")
    assert "two-sum" in out["solved"]
    assert out["solved_count"] == 1


def test_solve_endpoint():
    r = client.post(
        "/progress/solve",
        json={"user_id": "carol", "problem_id": "valid-parens"},
    )
    assert r.status_code == 200
    assert "valid-parens" in r.json()["solved"]
