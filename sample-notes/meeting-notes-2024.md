# Meeting Notes — Q4 2024

## 2024-10-15: Sprint Planning

**Attendees**: Alice, Bob, Charlie, Diana

### Action Items
- [ ] Alice: Set up staging environment for the new search feature
- [x] Bob: Fix the login timeout bug (P1)
- [ ] Charlie: Write integration tests for the payment API
- [ ] Diana: Review the database migration plan

### Decisions
- We'll use **PostgreSQL full-text search** instead of Elasticsearch for the MVP. Simpler to deploy, good enough for our scale (~100k documents).
- Sprint duration stays at 2 weeks
- Code freeze for v2.0 release: November 1st

---

## 2024-10-29: Architecture Review

**Attendees**: Alice, Bob, Eve

### Topic: Migrating to Microservices

Current monolith is getting hard to deploy. Discussed breaking into:

1. **Auth service** — handles login, signup, tokens
2. **Search service** — full-text search + indexing
3. **API gateway** — routing, rate limiting

### Concerns
- Eve raised valid point about **distributed transactions** — what happens when user signup needs to create entries in both auth and billing?
- Bob suggested using an **event-driven architecture** with a message queue
- Need to evaluate: RabbitMQ vs Kafka vs NATS

### Next Steps
- Alice builds a proof-of-concept with the auth service extracted
- Bob investigates message queue options
- Follow-up meeting in 2 weeks

---

## 2024-11-12: Incident Postmortem

**Incident**: Production database ran out of disk space at 3 AM

### Timeline
- 02:45 — Monitoring alert: disk at 95%
- 03:00 — On-call (Charlie) paged
- 03:15 — Identified cause: orphaned temp tables from failed migration
- 03:30 — Cleaned up temp tables, disk back to 60%
- 04:00 — Root cause confirmed, incident closed

### Root Cause
The migration script creates temporary tables but doesn't clean them up on failure. Over 3 months, failed migration retries accumulated ~200GB of orphaned tables.

### Action Items
- [x] Fix migration script to clean up on failure
- [ ] Add disk space monitoring with earlier warning threshold (80%)
- [ ] Document the migration rollback procedure
