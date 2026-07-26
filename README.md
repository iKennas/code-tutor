# code-tutor

LeetCode-style practice problems with **Socratic hints** — the API nudges you toward the
right mental model without dumping the solution. Tracks what you've solved and how many
hints you needed.

Built for my own interview loop. Hints are hand-written question chains, not an LLM.

## Backend

```bash
cd server
pip install -r requirements.txt
uvicorn app.main:app --reload
```

| Endpoint | What it does |
|----------|--------------|
| `GET /problems` | List problems |
| `GET /problems/{id}` | Full statement + starter code |
| `POST /hints/{id}` | Next Socratic hint (`level` increments) |
| `GET /progress/{user}` | Solved count + per-problem stats |
| `POST /progress/solve` | Mark a problem done |

## Frontend

```bash
cd web
npm install
npm run dev
```

Vite proxies `/api` → FastAPI in dev.

## Layout

```
server/app/     problems, hints, progress store
web/src/        React problem browser
```

## Tests

```bash
pip install -r server/requirements.txt pytest httpx
pytest server -q
```

## License

MIT — see [LICENSE](LICENSE).
