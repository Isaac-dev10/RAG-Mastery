# Programming Foundations — Required Knowledge for This Program

**Status:** reference doc. Assumes existing C#/.NET + Next.js experience
(per `docs/RAG_Engineering_Learning_Plan.md`); focuses on the Python/NumPy/
testing/Git knowledge the RAG weeks actually use, and the C# side only
where integration happens (Weeks 1, 11–13).

## 1. Environment and reproducibility

- `python -m venv .venv`, activate (`.venv\Scripts\Activate.ps1` on Windows PowerShell), `pip install <pkg>`
- Pin/record versions: `pip freeze > requirements.txt`; record Python version in every experiment (`experiments/*/README.md`)
- One dependency = one reason: explain what it does before installing (AGENTS.md rule)

## 2. Core Python used throughout

- **Types:** `list`, `dict`, `set`, `tuple`, `str`, `int/float`, `None`; comprehensions idiomatically.
- **Functions:** type hints everywhere after Day 2:
  ```python
  def top_k(scores: list[float], k: int) -> list[int]:
      ...
  ```
- **Dataclasses** for records (`Document`, `Chunk`, `SearchResult` — examples in topic docs).
- **Files/paths:** `pathlib.Path`, UTF-8 reads/writes, `json` load/dump; JSONL = one JSON object per line for datasets.
- **Errors:** raise/return explicit failures (`ValueError` on bad input, missing env var fails loudly); never swallow exceptions silently.
- **Modules/packages:** small files, meaningful names, imports at top; layout grows in Week 1 `project/` (`embeddings/`, `retrieval/`, `evaluation/`, `api/`, `tests/`).

## 3. NumPy essentials

- Arrays have `shape` and `dtype`; a batch of embeddings is `(n, dims)`.
- Broadcasting and `@` (matrix multiply) power one-shot scoring.
- `np.linalg.norm` per-vector (`axis=1` keeps dimensions aligned).
- Float32 halves memory vs float64; scores in float32 are fine, accumulation careful.
- Pitfall family: silent `NaN`s from 0/0; always sanity-print shapes and a norm in prototypes.

## 4. Testing (pytest)

- Test files mirror modules (`tests/test_similarity.py` ↔ `embeddings/similarity.py`).
- Arrange–Act–Assert; name tests by behavior (`test_orthogonal_vectors_have_zero_cosine`).
- Edge cases are the point: identical, orthogonal, opposite, zero-length, empty inputs.
- Run tests before claiming anything works; record actual output in session notes.

```python
def test_addition():
    assert add(2, 3) == 5  # placeholder pattern — your real tests target your real functions
```

## 5. HTTP and APIs (Weeks 1, 11)

- JSON request/response contracts; status codes are semantics, not decoration.
- FastAPI + Pydantic models give typed endpoints with docs for free (pattern in `production.md`).
- Config from environment (`os.environ[...]`), secrets never in code/git.
- Client side (C#): `HttpClient` + `PostAsJsonAsync`, `await`, `EnsureSuccessStatusCode()` before reading body.

## 6. C# touchpoints (existing strength — only what changes)

- Top-level statements console client (Day 5) → ASP.NET Core services (Week 11).
- `async/await` end-to-end; cancellation/timeout via `HttpClient.Timeout`/tokens (later weeks).
- Dependency injection for clients/config in real services; records/`init` types for DTOs.

## 7. Git workflow used by this repo

- Commit at checkpoints with the whole learning record (`docs: record week 01 checkpoint`, `feat: implement ...`).
- `.gitignore` excludes `.venv`, `.env`, caches. Empty folders keep `.gitkeep` until filled.
- Secrets, Chrome profiles (TD-006), and datasets with licensing limits stay out of git.

## 8. Reading code you didn’t write

Official docs first (`resources/references.md`); read a library’s example,
identify the API shape, then write your own minimal version. Frameworks
(LangChain/LlamaIndex/LangGraph) arrive only at their plan weeks
(14+) — before that, NumPy + stdlib by hand.

## Evidence required (program-wide)

- [ ] Day 2: venv created, dependencies installed with versions recorded
- [ ] Day 3+: pytest suites written by learner and run (actual output recorded)
- [ ] Every experiment: reproducibility table filled with actuals

## Related

`docs/roadmap.md` (stack §4) · `docs/technical-decisions.md` · topic docs in this folder
