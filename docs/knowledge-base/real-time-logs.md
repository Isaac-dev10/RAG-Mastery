# Real-Time Data Processing & Log Intelligence

Permanent notes for Weeks 14–15 (Module 6). **Reading ≠ mastered** —
status advances only with demonstrated evidence in
`docs/learning-progress.md` and `docs/assessments/`. Code here is reading
example material, not exercise solutions.

## 1. Streaming fundamentals

An **event** is an immutable record of something that happened
(`{"ts": "...", "service": "auth", "level": "ERROR", ...}`). A stream is
events ordered by time. Roles:

- **Producer** publishes events; **consumer** processes them
  independently, at its own pace.
- The **broker** (queue/log) decouples them: producers don't wait for
  consumers, bursts are buffered, and a crashed consumer resumes where
  it left off (offset/ack bookkeeping).

Pull vs push: consumers usually *pull* from the broker, which gives
natural backpressure — if embedding is slower than ingestion, the queue
grows instead of the producer being blocked.

## 2. RabbitMQ first, Kafka later

- **RabbitMQ** — message broker with queues and explicit acks. Start
  here: one queue per consumer group, dead-letter exchange for poison
  messages. Fits Week 12's async-ingestion foundations.
- **Apache Kafka** — distributed append-only log with partitioned
  topics and consumer offsets; built for very high throughput and
  replay. Learn it *after* streaming fundamentals, only if the design
  needs replay/scale. You do not need both at once.

Minimal producer/consumer shape (reading example, `pika`):

```python
import json, pika

def publish(ch, queue: str, event: dict) -> None:
    ch.basic_publish(queue, "logs", json.dumps(event),
                     pika.BasicProperties(delivery_mode=2))  # persistent

def on_message(ch, method, props, body: bytes) -> None:
    event = json.loads(body)
    if already_processed(event["id"]):   # idempotency (section 3)
        ch.basic_ack(method.delivery_tag)
        return
    process(event)                       # parse -> enrich -> store/embed
    ch.basic_ack(method.delivery_tag)    # ack only AFTER processing
```

Ack **after** processing = at-least-once delivery. Ack before = you can
lose events. That single ordering decision drives the rest of section 3.

## 3. Duplicates, retries, ordering, failures

At-least-once delivery means duplicates are normal:

- **Idempotency:** every event carries a unique `id`; consumers keep a
  processed-id store (or upsert on that id) so re-delivery is a no-op.
- **Retries:** transient failures (DB down) retry with backoff; after N
  attempts the message goes to a **dead-letter queue (DLQ)** for
  inspection/replay instead of blocking the queue forever.
- **Ordering:** brokers order within a partition/queue, not globally.
  If order matters (event applied before event B overwrites it), carry a
  per-entity sequence/version and reject stale writes.
- **Out-of-order & late events:** timestamps come from the event, not
  arrival time; store event time separately from ingestion time.

## 4. Log processing

Log sources: application, server, API, infrastructure — each with its
own format. Pipeline:

1. **Parse** — JSON logs parse directly; text logs need a format
   template/regex; stack traces are multi-line records, not one event
   per line. Extract timestamp, level, service, message, exception.
2. **Normalize** — one internal schema regardless of source:
   `{ts, level, service, env, correlation_id, message, error_code, ...}`.
3. **Enrich** — add service/environment (from broker routing or config),
   correlation/trace IDs, host, deployment version.
4. **Classify** — severity + error category (auth failure, DB
   connection, timeout…) via rules first; ML classification only if
   rules measurably fail.
5. **Redact** — detect and strip secrets/PII (tokens, passwords, emails,
   connection strings) **before** storage or embedding. Logs are a
   classic secret-leak surface.

Correlation IDs are how you answer "what happened *before* this HTTP
500?": one id ties gateway → service → DB logs into a single incident.

## 5. Selective embedding (the key design decision)

**Not every log line becomes an embedding.** Log volume is huge, most
lines are routine (`INFO` heartbeats), and embedding everything wastes
money/latency and pollutes retrieval. Split by content:

- **Structured storage (PostgreSQL):** all records with queryable fields
  — timestamp, level, service, error code, correlation ID. Time-range,
  service, and severity filters are SQL `WHERE` clauses: exact, fast.
- **Semantic index (vector DB):** embeddings for meaningful content —
  error messages, stack-trace summaries, incident descriptions. This is
  what "errors related to SQL Server connection failures" searches.

Retrieval then combines both: metadata filters narrow the candidate set,
dense/hybrid search ranks within it, and recency can be a ranking
signal (freshness-aware retrieval). Answers cite the source log records
(timestamp + service + correlation ID), never "the model said so".

## 6. Incremental indexing & updates

Batch re-embedding a whole corpus per new log is wasteful. Incremental
pipeline: event → process → upsert into structured store → embed →
upsert vector (keyed by the same record id). Updates/deletes flow the
same way: a redacted or corrected record updates both stores, keeping
them consistent by that shared id.

## 7. Observability for the pipeline itself

Instrument the pipeline, not just the RAG queries (OpenTelemetry):

- **Ingestion latency:** event time → queryable time, per stage.
- **Queue depth & DLQ rate:** backlog and poison-message alarms.
- **Processing errors:** parse failures, redaction hits, dedup drops.
- **Retrieval quality:** reuse Week 9–10 evaluation on log questions
  ("why did auth fail recently?" needs labeled incidents as ground
  truth).

## Connections

Builds on Week 12 (queues/workers), Week 13 (secrets/permissions —
redaction is the log-world equivalent), Weeks 5–6 (hybrid retrieval +
filters). Feeds Week 20–21 (distributed design, observability).

See also: [`production.md`](production.md) · [`retrieval.md`](retrieval.md) ·
[`week-14/`](../../week-14/README.md) · [`week-15/`](../../week-15/README.md) ·
[`projects/real-time-log-intelligence/`](../../projects/real-time-log-intelligence/README.md)
