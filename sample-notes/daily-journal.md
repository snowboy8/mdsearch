# Daily Journal

## 2024-12-01 — Sunday

Quiet day at home. Spent the morning reading "Designing Data-Intensive Applications" by Martin Kleppmann — the chapter on replication was eye-opening. The distinction between synchronous and asynchronous replication finally clicked.

Made sourdough bread in the afternoon. The starter was extra bubbly after yesterday's feeding. Got the best oven spring I've had in months. The crumb was open and airy with a slightly sour tang.

In the evening, did some coding on the mdsearch project. Set up the basic project structure with Python and SQLite. Full-text search with FTS5 looks promising — the built-in tokenizer handles Unicode well, which is important for my Japanese study notes.

## 2024-12-02 — Monday

Back to work. Long morning standup discussing the search feature migration. The team decided to go with PostgreSQL full-text search for now. Funny that I'm using SQLite FTS5 for my personal project — the concepts are very similar.

Had a one-on-one with my manager. Discussed career growth — I want to move toward more systems-level work. She suggested contributing to the infrastructure team's Rust rewrite of the logging pipeline.

Gym after work. Deadlift PR: 180kg. Everything else felt heavy today though.

## 2024-12-03 — Tuesday

Frustrating debugging session. Spent 3 hours tracking down a race condition in the async job processor. The bug only appeared under load — a classic TOCTOU (time-of-check to time-of-use) issue. Fixed it with a simple database-level advisory lock.

Interesting conversation with Eve at lunch about event sourcing vs traditional CRUD. She's been reading about the Axon Framework and thinks we should consider it for the order service. I'm skeptical about the complexity but the auditability benefits are real.

Cooked pasta for dinner. Used the garlic cream sauce recipe I perfected last month. Quick and comforting after a long day.

## 2024-12-04 — Wednesday

Remote day. Productive morning — knocked out three pull requests before noon.

Attended a webinar on WebAssembly and its future for server-side computing. The idea of running sandboxed, portable binaries on the edge is compelling. Rust compiles to WASM beautifully; Go support is getting better but still has a large runtime overhead.

Japanese study session in the evening. Finished Genki Chapter 12. Grammar point of the day: ～てしまう (expressing regret or completion). 全部食べてしまった — "I ended up eating it all."

## 2024-12-05 — Thursday

Code review day. Reviewed Charlie's payment API integration tests — solid work. Suggested a few edge cases he missed (expired cards, network timeouts, idempotency keys).

The team's sprint retrospective went well. Main takeaway: we need better observability. Decided to add structured logging with correlation IDs across services.

Read an interesting paper: "Attention Is All You Need" — the original transformer paper from 2017. Rereading it now with the context of what transformers have become (GPT, Claude, etc.) gives it a completely different weight. The multi-head attention mechanism is such an elegant idea.
