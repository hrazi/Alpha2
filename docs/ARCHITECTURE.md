# Technical Architecture: AI Investment Research Platform

## Goals
Cited, committee-ready deal analysis for PE/VC and asset managers. Every claim traces to a source passage; all numbers come from a deterministic engine, never the LLM.

## Components
1. **Web app** (Next.js/TypeScript): deal workspace, cited Q&A, memo editor with source side panel, IC view.
2. **API**: auth, tenancy, deals, documents, memos, decision log.
3. **Ingestion pipeline** (queue + workers): intake, OCR, layout/table extraction, chunking, embedding, indexing.
4. **Retrieval service**: hybrid BM25 + vector search (Postgres + pgvector), reranker, table-aware chunks, per-tenant filters.
5. **LLM gateway**: provider-agnostic, prompt registry, caching, cost/latency metering, redaction, no-training policy.
6. **Agents**: Q&A, memo drafter, gap detector, IC advisor; structured outputs with citation IDs.
7. **Financial engine**: deterministic scenario/what-if math over LLM-extracted, human-confirmed assumptions.
8. **Eval harness**: golden dataset; citation precision, faithfulness, numeric accuracy; gates releases in CI.
9. **Audit/decision log**: append-only record of views, edits, approvals, exports.

## Data model (core)
Tenant, User, Deal, Document, Chunk(embedding, page, bbox), Citation, Memo(section, version), Assumption, Scenario, ChecklistItem, Decision, AuditEvent.

## Infrastructure
Postgres + pgvector, S3-compatible storage, queue (SQS or similar), containers (K8s/ECS), Terraform, OpenTelemetry + LLM trace store.

## Security
SSO/SAML + SCIM, RBAC, per-tenant keys, row-level security, signed URLs, audit logging, SOC 2 controls from day one.

## Key flows
- **Ingest:** upload, scan, OCR/extract, chunk, embed, index, status event.
- **Cited Q&A:** retrieve, rerank, LLM with citation schema, verify each citation against chunk text, respond.
- **Memo:** per-section retrieval and draft, citation verification, human review, export with source appendix.
- **Scenario:** extract assumptions, user confirms, engine computes, LLM narrates only.

## Key decisions
- Postgres + pgvector first; revisit a dedicated vector store at scale.
- Citation verification is a hard gate; uncited claims are flagged.
- The LLM never performs arithmetic.
