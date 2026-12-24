# Chunking and Ingestion — Theory, Programming, and Examples

**Weeks:** 3–4 (pipeline Week 3, RAG engine Week 4) · **Status:**
reference doc; nothing mastered until a pipeline is implemented and
chunking strategies are compared with measurements.

**How to use code examples here:** reading examples. Week 3 requires
*you* to implement and compare strategies.

## 1. Theory

### 1.1 Why chunk at all

A whole book embedded as one vector matches one vague point; a prompt
can only hold so much context; relevance lives at passage granularity.
Chunking turns documents into retrievable units sized for both the
embedding model’s input limit and the LLM’s context window.

### 1.2 Ingestion pipeline

```mermaid
flowchart LR
    U[Upload / source file] --> P[Parse]
    P --> C[Clean & normalize]
    C --> CH[Chunk]
    CH --> M[Attach metadata]
    M --> E[Embed]
    E --> S[(Vector store + metadata)]
```

Each stage is independently testable — when retrieval fails later
(Week 10 error analysis), you’ll want to know which stage caused it.

### 1.3 Parsing and cleaning

PDF/DOCX/HTML/text each lose different structure on extraction
(columns, tables, headers/footers, boilerplate navigation). Cleaning =
normalize whitespace/Unicode, drop boilerplate, preserve headings.
Dirty text in → meaningless chunks out; compute nothing on garbage.

### 1.4 Chunking strategies (compare, don’t assume)

- **Fixed-size with overlap:** slice by characters/tokens, overlap
  (e.g. 10–20%) so a fact split across a boundary still exists whole
  in some chunk. Simple, structure-blind.
- **Structure-aware/recursive:** split on headings → paragraphs →
  sentences, then pack up to a size limit. Respects document logic.
- **Sentence/paragraph-based:** natural units, variable lengths.
- **Semantic chunking:** split where meaning shifts (embedding-based
  boundaries) — costlier, sometimes better.
- **Parent-child:** embed small chunks for precise matching, return the
  larger parent passage to the prompt (Week 7).
- **Contextual retrieval:** prepend surrounding context to each chunk
  before embedding/indexing (Week 7).

Trade-offs to measure in Week 3/`experiments/chunking/`: chunk size vs.
recall/precision, overlap vs. duplication & cost, structure-aware vs.
fixed-size on *your* document types.

### 1.5 Metadata and source locations

Every chunk carries: document id, chunk id, page/section, character
offsets, category, timestamps/version, tenant, and permissions. Metadata
enables filtering, citations, debugging (“show me chunk X”), and access
control (Weeks 13/17). Chunks without locations cannot be cited — and
uncitable systems hallucinate freely.

## 2. Required programming knowledge

- File I/O with `pathlib`; text vs. binary formats; encodings
- Regular expressions for whitespace/boilerplate cleanup
- Typed records (`dataclass` for `Chunk` with metadata fields)
- Token counting concepts (approximate now; tokenizer-accurate later)
- Parser libraries per format — introduced and justified in Week 3, one at a time

## 3. Code examples (reading examples)

Paragraph-aware starter idea (illustrative; Week 3 compares real strategies):

```python
paragraphs = [p.strip() for p in text.split("\n\n") if p.strip()]
```

A chunk record with the metadata every later week relies on:

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class Chunk:
    chunk_id: str
    document_id: str
    text: str
    page: int | None
    section: str | None
    start_char: int
    end_char: int
    category: str
    tenant_id: str
```

Sliding-window slicing idea (fixed-size + overlap, simplified):

```python
# step = size - overlap; always advance by step, never by size, or
# boundary content disappears. Full implementation is your Week 3 work.
window_starts = range(0, len(text), step)
```

## 4. Common pitfalls

- Chunking before cleaning (boilerplate becomes searchable “content”).
- No overlap + unlucky boundaries = facts that exist in *no* chunk.
- Huge chunks: precise matches diluted, prompt flooded.
- Tiny chunks: no context, pronouns (“it”, “the system”) unresolvable.
- Dropping locations: citations and debugging become impossible.

## 5. Evidence required to mark mastered

- [ ] Week 3: pipeline parsing a real document type into cleaned, located chunks
- [ ] Measured comparison of ≥2 chunking strategies (`experiments/chunking/`)

## Related

`embeddings.md` · `retrieval.md` · `week-03/` · `projects/custom-rag/`
