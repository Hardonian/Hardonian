<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hardonia-system-map.svg" />
  <source media="(prefers-color-scheme: light)" srcset="assets/hardonia-system-map-light.svg" />
  <img src="assets/hardonia-system-map.svg" alt="Hardonia Deterministic Boundary Stack: Observe (TokenGoblin), Control (ReadyLayer), Operate (XLAxiom and kernel isolation), Prove (UNIFORM and Lean 4), and Reconcile (Settler)" width="100%" />
</picture>

<br />

[![Focus: Applied AI & Platform Infrastructure](https://img.shields.io/badge/FOCUS-APPLIED_AI_%7C_PLATFORM_INFRA-0369a1?style=for-the-badge&labelColor=0f172a)](#what-i-build)
[![Isolation: Postgres RLS & eBPF](https://img.shields.io/badge/ISOLATION-POSTGRES_RLS_%7C_eBPF-047857?style=for-the-badge&labelColor=0f172a)](#architecture-at-a-glance)
[![Role: Solutions Architect at McGraw Hill](https://img.shields.io/badge/MCGRAW_HILL-SOLUTIONS_ARCHITECT-3730a3?style=for-the-badge&labelColor=0f172a)](#about)
[![Profile CI workflow status](https://img.shields.io/github/actions/workflow/status/Hardonian/Hardonian/profile-ci.yml?branch=main&style=for-the-badge&label=PROFILE_CI&labelColor=0f172a&logo=githubactions&logoColor=white)](https://github.com/Hardonian/Hardonian/actions/workflows/profile-ci.yml)
[![Connect with Scott Hardie on LinkedIn](https://img.shields.io/badge/LINKEDIN-SCOTTRMHARDIE-0A66C2?style=for-the-badge&labelColor=0f172a&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/scottrmhardie/)

# Scott Hardie

## Senior / Staff Applied AI & Platform Engineer · Distributed Systems · Enterprise Architecture

**Toronto, Canada** · [Executive Brief](EXECUTIVE_BRIEF.md) · [Architecture Playbook](architecture-playbook/README.md) · [LinkedIn](https://www.linkedin.com/in/scottrmhardie/) · [Email](mailto:scottrmhardie@gmail.com?subject=Role%20or%20systems%20conversation)

<p align="center">
  <strong>Deterministic infrastructure around foundation models:</strong> policy-gated tool execution, PostgreSQL <code>FORCE RLS</code> &amp; eBPF/WASM isolation, compiler verification, Lean 4 kernel proofs, and replayable audit ledgers.
</p>

[**Start Here**](#start-here) · [**Flagship Systems**](#what-i-build) · [**Architecture**](#architecture-at-a-glance) · [**Failure Modes**](#production-failure-modes--kernel-mitigations) · [**Proof Matrix**](#proof-backed-systems) · [**Technical Writing**](#technical-writing) · [**About**](#about)

</div>

---

## Start here

Two audience entry points, each tied to a dated, verified artifact:

| If you are… | Start with |
| :--- | :--- |
| **Enterprise AI / Staff-SA** | **[AgentAxiom](https://github.com/Hardonian/AgentAxiom)** — offline, credential-free agent contract checks (pass + tampered fail-closed proof). Verified: [contracts CI, 2026-12-06](https://github.com/Hardonian/AgentAxiom/actions/runs/47602857614) · [PyPI `1.0.0`](https://pypi.org/project/agentaxiom/). **[XLAxiom](https://github.com/Hardonian/XLAxiom)** — hybrid Rust/Python compiler verification, PJRT ABI checks and proof-carrying receipts. Verified: [`v3.3.0` release, 2026-12-10](https://github.com/Hardonian/XLAxiom/releases/tag/v3.3.0). |
| **Formal Methods / Research** | **[UNIFORM](https://github.com/Hardonian/UNIFORM)** — Lean 4.36.0 exact-rational regret certificates with explicit claim limits. Verified: [CI run, 2026-12-20](https://github.com/Hardonian/UNIFORM/actions/runs/50665395488) · [Dec 2026 paper](https://hexagonmath.org/2612.01161v1). **[XLAxiom](https://github.com/Hardonian/XLAxiom)** — compiler/numerical-fidelity **tooling** for the research workflow (not a Lean theorem or proof assistant). Verified: [`v3.3.0` release, 2026-12-10](https://github.com/Hardonian/XLAxiom/releases/tag/v3.3.0). |

---

## Why teams bring me in

| Engineering Pillar | Execution in Code | Shipped Public Proof |
| :--- | :--- | :--- |
| **Architecture ↔ Implementation** | Define system boundaries across security, product, and leadership, then ship the Rust, Go, C++, TypeScript, Python, SQL, and CI gates that enforce them. | [ControlPlane](https://github.com/Hardonian/ControlPlane) · [FORGE (`v1.0.0` tag)](https://github.com/Hardonian/FORGE) · [Requiem (`C++/TS`)](https://github.com/Hardonian/Requiem) |
| **Probabilistic AI, Deterministic Kernels** | Keep the model unprivileged; enforce capability auth in external MCP gateways, tenant isolation via PostgreSQL `FORCE RLS`, and sandboxing in ZK-eBPF and Wasmtime. | [ReadyLayer](https://github.com/Hardonian/ReadyLayer) · [Settler (`v1.6.0`)](https://github.com/Hardonian/Settler/releases/tag/v1.6.0) · [zerokernel (`v1.0.0` tag)](https://github.com/Hardonian/zerokernel) · [WorldVM (`WASM`)](https://github.com/Hardonian/WorldVM) |
| **Machine-Checkable Proof Over Demos** | Back architectural and numerical claims with Lean 4.36.0 zero-axiom proofs, Quint state models, exact `Fraction`/Sturm certificates, PJRT/StableHLO checks, and agent regression contracts. | [UNIFORM](https://github.com/Hardonian/UNIFORM) · [veridag (`v1.0.0`)](https://github.com/Hardonian/veridag/releases/tag/v1.0.0) · [GRAPH-Lab (`v0.1.0`)](https://github.com/Hardonian/GRAPH-Lab/releases/tag/v0.1.0) · [XLAxiom (`v3.3.0`)](https://github.com/Hardonian/XLAxiom/releases/tag/v3.3.0) · [AgentAxiom (PyPI `1.0.0`)](https://pypi.org/project/agentaxiom/) |
| **Enterprise Delivery & Inference FinOps** | Pair institutional identity/compliance delivery (`OAuth 2.0`, `OIDC`, `SCIM`, `LTI 1.3`, `CASE`, `SOC 2`, `FERPA`; **McGraw Hill Solutions Architect · President's Award**) with token telemetry and GPU roofline modeling. | [TokenGoblin](https://github.com/Hardonian/TokenGoblin) · [TokPulse](https://github.com/Hardonian/TokPulse) · [Cred-bridge](https://github.com/Hardonian/Cred-bridge) · [Executive Brief](EXECUTIVE_BRIEF.md) |

| `< 1 ms` | `FORCE RLS` | `0 Syscalls` | `Zero Axioms` | `PyPI + GH` |
| :---: | :---: | :---: | :---: | :---: |
| **Token Telemetry & Quota Gate**<br />Sub-ms stream ingestion ([TokenGoblin](https://github.com/Hardonian/TokenGoblin) · [TokPulse](https://github.com/Hardonian/TokPulse)) | **Kernel Tenant Isolation**<br />Session JWTs bound in Postgres ([Settler `v1.6.0`](https://github.com/Hardonian/Settler/releases/tag/v1.6.0)) | **Ambient Host Surface**<br />eBPF ZK-VM sandboxing ([zerokernel `v1.0.0` tag](https://github.com/Hardonian/zerokernel)) | **Formal Verification**<br />Lean 4.36.0 &amp; Quint ([UNIFORM](https://github.com/Hardonian/UNIFORM) · [GRAPH-Lab](https://github.com/Hardonian/GRAPH-Lab) · [veridag](https://github.com/Hardonian/veridag)) | **Published Releases**<br />[`XLAxiom v3.3.0`](https://github.com/Hardonian/XLAxiom/releases/tag/v3.3.0) · [`agentaxiom 1.0.0`](https://pypi.org/project/agentaxiom/) · [`Settler v1.6.0`](https://github.com/Hardonian/Settler/releases/tag/v1.6.0) · [`veridag v1.0.0`](https://github.com/Hardonian/veridag/releases/tag/v1.0.0) · [`GRAPH-Lab v0.1.0`](https://github.com/Hardonian/GRAPH-Lab/releases/tag/v0.1.0) |

---

## What I build

| System Domain | Architectural Approach & Enforced Invariants | Shipped Repositories & Releases |
| :--- | :--- | :--- |
| **AI Platform, Evals & Agent Governance** | Keep foundation models unprivileged; enforce MCP capability contracts, Vertex/Gemini regression contracts (OTel GenAI capture, Promptfoo golden eval export, Extism WASM runner), and policy-gated delivery. | **[ReadyLayer](https://github.com/Hardonian/ReadyLayer)** `TS` · **[AgentAxiom](https://github.com/Hardonian/AgentAxiom)** ([PyPI `1.0.0`](https://pypi.org/project/agentaxiom/) · [`v0.5.0`](https://github.com/Hardonian/AgentAxiom/releases/tag/v0.5.0)) · **[FORGE](https://github.com/Hardonian/FORGE)** `v1.0.0 tag` · **[agent-infra](https://github.com/Hardonian/agent-infra)** `Go` |
| **Multi-Tenant Data, RAG & Kernel Isolation** | Enforce tenant and sub-document RBAC boundaries in PostgreSQL (`FORCE RLS`), verify SHA-256 RAG citation provenance, and isolate untrusted code in ZK-eBPF and WASM sandboxes. | **[Settler](https://github.com/Hardonian/Settler)** ([`v1.6.0`](https://github.com/Hardonian/Settler/releases/tag/v1.6.0) release · `v1.8.0` tag · `TS`) · **[zerokernel](https://github.com/Hardonian/zerokernel)** `v1.0.0 tag · Rust/eBPF` · **[WorldVM](https://github.com/Hardonian/WorldVM)** `Rust/Wasmtime` · **[RAG Verifier](scripts/rag_citation_verifier.py)** |
| **Inference Economics, FinOps & GPU Roofline** | Measure token throughput, tail latency, and spend in sub-millisecond streams; compile PagedAttention KV-cache & quantization topologies against hardware rooflines. | **[TokenGoblin](https://github.com/Hardonian/TokenGoblin)** `Go` · **[TokPulse](https://github.com/Hardonian/TokPulse)** `Go/JS` · **[KV Roofline Compiler](scripts/kv_roofline_compiler.py)** `Py/Triton` |
| **Deterministic Distributed & Native Execution** | Specify causal state transitions, PostgreSQL exactly-once RPC queues, and native C++/Rust runtimes validated against Quint formal models. | **[veridag](https://github.com/Hardonian/veridag)** ([`v1.0.0`](https://github.com/Hardonian/veridag/releases/tag/v1.0.0) · `Rust/Quint`) · **[ControlPlane](https://github.com/Hardonian/ControlPlane)** `TS` · **[Requiem](https://github.com/Hardonian/Requiem)** `C++/TS` · **[JobForge](https://github.com/Hardonian/JobForge)** `Postgres/RPC` |
| **ML Compilers & Numerical Fidelity** | Hybrid Rust/Python differential verification, bit-exact ULP & HLO delta-minimization, versioned PJRT ABI capability checks, StableHLO text profile validation, and fail-closed proof-carrying receipts. | **[XLAxiom](https://github.com/Hardonian/XLAxiom)** ([`v3.3.0`](https://github.com/Hardonian/XLAxiom/releases/tag/v3.3.0) · [PyPI `3.2.0`](https://pypi.org/project/xlaxiom/) · `Py/Rust`) |
| **Formal Methods, SMT & Enterprise Standards** | Pair exact `Fraction`/Sturm rational arithmetic, `QF_NRA` SMT campaigns, and SAT solving with Lean 4.36.0 zero-axiom kernel proofs and signed EdTech (`CASE`) ledgers. | **[UNIFORM](https://github.com/Hardonian/UNIFORM)** (`Py/Rust/Lean 4.36.0` · [Paper](https://hexagonmath.org/2612.01161v1)) · **[GRAPH-Lab](https://github.com/Hardonian/GRAPH-Lab)** ([`v0.1.0`](https://github.com/Hardonian/GRAPH-Lab/releases/tag/v0.1.0) · `Rust/Lean 4`) · **[SAT-Frontier](https://github.com/Hardonian/SAT-Frontier)** `v0.2.9 tag` · **[Cred-bridge](https://github.com/Hardonian/Cred-bridge)** `CASE` |

---

## Architecture at a glance

Production AI requires strict deterministic boundaries around probabilistic models. The model proposes candidate intent; typed policy services authorize what may happen; isolated kernels execute only approved work; cryptographic ledgers make every outcome inspectable and replayable.

<div align="center">

<img src="assets/hardonian-control-plane.svg" alt="Hardonian Control Plane Architecture" width="100%" />

</div>

### Production failure modes & kernel mitigations

| Production Failure Mode | Why Naïve Agent Wrappers Fail | Hardonian Kernel / Protocol Mitigation | Verified Implementation |
| :--- | :--- | :--- | :--- |
| **Prompt-injected cross-tenant read/write** | Application-layer `WHERE tenant_id = ?` filters are easily omitted by generated queries or bypassed by ORM bugs. | Session-scoped JWT claims bound directly in the PostgreSQL kernel via `FORCE ROW LEVEL SECURITY`, verified by automated negative tests. | [Settler (`v1.6.0`)](https://github.com/Hardonian/Settler/releases/tag/v1.6.0) · [RLS Architecture Note](OPENAI_CAMPAIGN/content/01_safe_multi_tenant_ai_agents_postgres_rls.md) |
| **Unauthorized tool execution & privilege creep** | Passing raw API credentials or broad tool schemas to a model lets an injected prompt trigger destructive side effects. | Unprivileged planner emits typed intent; an external MCP policy gateway validates capability scope and mints single-use approval tokens. | [ReadyLayer](https://github.com/Hardonian/ReadyLayer) · [MCP Authorization Note](OPENAI_CAMPAIGN/content/02_enterprise_tool_calling_authorization_outside_model.md) |
| **Runaway agent loops & unmeasured token spend** | Multi-step retries and recursive tool calls compound tail latency and exhaust budgets long before billing alerts fire. | Sub-millisecond token stream ingestion, tenant-level hard quota circuit breakers, and deterministic fallback model routing. | [TokenGoblin](https://github.com/Hardonian/TokenGoblin) · [TokPulse](https://github.com/Hardonian/TokPulse) |
| **Out-of-order distributed state mutation** | Concurrent workers and network retries violate causal ordering when state transitions are implicit. | Quint state-machine specifications, capability-checked causal DAG transitions, and ZK-proved eBPF sandboxes. | [veridag (`v1.0.0`)](https://github.com/Hardonian/veridag/releases/tag/v1.0.0) · [zerokernel (`v1.0.0` tag)](https://github.com/Hardonian/zerokernel) · [ZK eBPF & DAG Note](OPENAI_CAMPAIGN/content/04_zero_knowledge_ebpf_sandboxing_and_causal_dags.md) |
| **Silent compiler numerical divergence** | Floating-point discrepancies inside multi-thousand-node JAX/OpenXLA graphs are intractable to isolate by hand. | Automated HLO graph delta-minimization, bit-exact ULP checks, PJRT capability verification, and fail-closed provenance receipts. | [XLAxiom (`v3.3.0`)](https://github.com/Hardonian/XLAxiom/releases/tag/v3.3.0) · [GPU Roofline Note](OPENAI_CAMPAIGN/content/06_gpu_kv_cache_roofline_and_serving_topology.md) |
| **RAG role leakage & hallucinated citations** | Post-filtering ANN vector search leaks restricted chunks across roles, and prompt-level citations can be fabricated. | Pre-filtered `FORCE RLS` + BM25/`pgvector` RRF fusion paired with cryptographic `[cite:id@sha256]` span verification. | [AgentAxiom (PyPI `1.0.0`)](https://pypi.org/project/agentaxiom/) · [RAG Verifier](scripts/rag_citation_verifier.py) · [RAG Provenance Note](OPENAI_CAMPAIGN/content/05_permission_aware_hybrid_rag_and_citation_provenance.md) |
| **Unverified algorithmic or mathematical bounds** | Heuristic search scripts can misreport extremal counterexamples without machine-checked proof obligations. | Exact `Fraction`/Sturm rational certificates, `QF_NRA` SMT, and SAT solving paired with Lean 4.36.0 zero-axiom kernel witnesses. | [UNIFORM](https://github.com/Hardonian/UNIFORM) · [GRAPH-Lab (`v0.1.0`)](https://github.com/Hardonian/GRAPH-Lab/releases/tag/v0.1.0) · [SAT-Frontier (`v0.2.9` tag)](https://github.com/Hardonian/SAT-Frontier) |

---

## Proof-backed systems

These four canonical repositories represent how I design, test, and verify software. The table below is generated from a [versioned manifest](profile-projects.json), audited against live GitHub endpoints in CI, and separates `stable`, `beta`, and `research` maturity tiers.

<!-- profile-projects:start -->
_Public project metadata last verified **2026-12-21** · [source manifest](profile-projects.json) · [verification policy](CONTRIBUTING.md#project-metadata)_

| Project | Problem | Public evidence |
| --- | --- | --- |
| **[TokenGoblin](https://github.com/Hardonian/TokenGoblin)** · Go<br />Measure · `beta`<br />[![View TokenGoblin GitHub Actions CI workflow](https://github.com/Hardonian/TokenGoblin/actions/workflows/ci.yml/badge.svg)](https://github.com/Hardonian/TokenGoblin/actions/workflows/ci.yml) | LLM workloads need cost, usage, and routing data before teams can control inference spend. | Public ingestion benchmarks, cost and routing tests, and a repository-level CI workflow.<br />[Architecture](https://github.com/Hardonian/TokenGoblin/blob/main/docs/ARCHITECTURE_AND_SPEC.md) · [Evidence](https://github.com/Hardonian/TokenGoblin/blob/main/internal/ingestion/benchmark_test.go) |
| **[ReadyLayer](https://github.com/Hardonian/ReadyLayer)** · TypeScript<br />Govern · `beta`<br />[![View ReadyLayer GitHub Actions CI workflow](https://github.com/Hardonian/ReadyLayer/actions/workflows/security-gates.yml/badge.svg)](https://github.com/Hardonian/ReadyLayer/actions/workflows/security-gates.yml) | AI-assisted delivery needs policy, review, and evidence before generated changes reach production. | Public policy contracts, evidence export documentation, test suites, and CI quality gates.<br />[Architecture](https://github.com/Hardonian/ReadyLayer/blob/main/docs/runner/ARCHITECTURE.md) · [Evidence](https://github.com/Hardonian/ReadyLayer/blob/main/docs/EVIDENCE.md) |
| **[veridag](https://github.com/Hardonian/veridag)** · Rust<br />Prove · `research`<br />[![View veridag GitHub Actions CI workflow](https://github.com/Hardonian/veridag/actions/workflows/formal.yml/badge.svg)](https://github.com/Hardonian/veridag/actions/workflows/formal.yml) | Distributed execution needs explicit ordering, capability security, and cross-language conformance. | A public protocol specification, Quint formal models, test vectors, and dedicated conformance workflows.<br />[Architecture](https://github.com/Hardonian/veridag/blob/main/docs/architecture.md) · [Evidence](https://github.com/Hardonian/veridag/blob/main/formal/README.md) |
| **[Settler](https://github.com/Hardonian/Settler)** · TypeScript<br />Reconcile · `stable` · [`v1.6.0`](https://github.com/Hardonian/Settler/releases/tag/v1.6.0)<br />[![View Settler GitHub Actions CI workflow](https://github.com/Hardonian/Settler/actions/workflows/security.yml/badge.svg)](https://github.com/Hardonian/Settler/actions/workflows/security.yml) | Payment, banking, and operational records diverge unless matching and evidence rules are explicit. | Multi-tenant reconciliation engine v1.8.0 (tagged), 20+ CI gates, and a public benchmark suite; v1.6.0 is the latest published GitHub release.<br />[Architecture](https://github.com/Hardonian/Settler/blob/main/docs/ARCHITECTURE.md) · [Evidence](https://github.com/Hardonian/Settler/blob/main/benchmarks/reconciliationBenchmark.ts) |
<!-- profile-projects:end -->

---

## Technical writing

Architecture monographs and reference specifications grounded directly in the production systems above:

| Monograph / Specification | Core Architectural Thesis | Companion Codebase |
| :--- | :--- | :--- |
| **[01 // Building Safe Multi-Tenant AI Agents with Postgres RLS](OPENAI_CAMPAIGN/content/01_safe_multi_tenant_ai_agents_postgres_rls.md)** | Why application-layer `WHERE` filtering fails in autonomous workflows, and how to bind session-scoped JWT tenant claims directly to PostgreSQL `FORCE ROW LEVEL SECURITY`. | [Settler (`v1.6.0`)](https://github.com/Hardonian/Settler/releases/tag/v1.6.0) |
| **[02 // Enterprise Tool Calling: Authorization Outside the Model](OPENAI_CAMPAIGN/content/02_enterprise_tool_calling_authorization_outside_model.md)** | Decoupling probabilistic planning from privileged execution via policy-gated MCP reverse proxies and single-use cryptographic approval tokens. | [ReadyLayer](https://github.com/Hardonian/ReadyLayer) · [FORGE (`v1.0.0` tag)](https://github.com/Hardonian/FORGE) |
| **[03 // From Prototype to Production: Enterprise AI Agents](OPENAI_CAMPAIGN/content/03_from_prototype_to_production_enterprise_agents.md)** | End-to-end production hardening across model routing abstractions, deterministic state boundaries, CI evaluation gates, OpenTelemetry tracing, and FinOps circuit breakers. | [TokenGoblin](https://github.com/Hardonian/TokenGoblin) · [TokPulse](https://github.com/Hardonian/TokPulse) |
| **[04 // Zero-Knowledge eBPF Sandboxing & Causal DAG Execution](OPENAI_CAMPAIGN/content/04_zero_knowledge_ebpf_sandboxing_and_causal_dags.md)** | Formalizing causal state-machine preconditions in Quint, isolating untrusted execution inside deterministic eBPF ZK-VMs, and emitting replayable SHA-256 evidence envelopes. | [zerokernel (`v1.0.0` tag)](https://github.com/Hardonian/zerokernel) · [veridag (`v1.0.0`)](https://github.com/Hardonian/veridag/releases/tag/v1.0.0) · [ControlPlane](https://github.com/Hardonian/ControlPlane) |
| **[05 // Permission-Aware Hybrid RAG & Cryptographic Citation Provenance](OPENAI_CAMPAIGN/content/05_permission_aware_hybrid_rag_and_citation_provenance.md)** | Pre-filtered PostgreSQL `FORCE RLS` + BM25/`pgvector` Reciprocal Rank Fusion (RRF) and deterministic `[cite:chunk@sha256]` claim grounding verification. | [RAG Verifier](scripts/rag_citation_verifier.py) · [AgentAxiom (PyPI `1.0.0`)](https://pypi.org/project/agentaxiom/) · [Settler (`v1.6.0`)](https://github.com/Hardonian/Settler/releases/tag/v1.6.0) |
| **[06 // GPU KV-Cache Roofline Modeling & Deterministic Serving Topology](OPENAI_CAMPAIGN/content/06_gpu_kv_cache_roofline_and_serving_topology.md)** | Modeling GQA PagedAttention KV-cache footprints, memory-bandwidth vs. compute rooflines, and Triton fused `INT4` dequant-GEMV kernels across heterogeneous GPUs. | [KV Roofline Compiler](scripts/kv_roofline_compiler.py) · [XLAxiom (`v3.3.0`)](https://github.com/Hardonian/XLAxiom/releases/tag/v3.3.0) · [TokenGoblin](https://github.com/Hardonian/TokenGoblin) |
| **[07 // Hardonia Sovereign AI Architecture Playbook](architecture-playbook/README.md)** | System topology, bounded contexts (`Observe → Control → Operate → Prove → Reconcile`), verified release tags, and cryptographic evidence boundaries. | [Hardonian](https://github.com/Hardonian/Hardonian) · [Executive Brief](EXECUTIVE_BRIEF.md) |
| **[08 // Formal Verification & Exact Arithmetic for Stochastic Games](https://github.com/Hardonian/UNIFORM/blob/main/docs/VERIFICATION_SOLAN_VIEILLE_2026-12-18.md)** | Exact Python `Fraction` evaluation and Sturm algebraic root-isolation certificates, Lean 4.36.0 kernel proofs strictly `⊆ {propext, Classical.choice, Quot.sound}` (zero `sorry`/`native_decide`), the `Solan–Vieille (2002/2003)` worked verification record, and the Dec 10–11 cyclic quitting-games paper ([`hexagonmath.org/2612.01161v1`](https://hexagonmath.org/2612.01161v1)). | [UNIFORM](https://github.com/Hardonian/UNIFORM) · [Paper (`2612.01161v1`)](https://hexagonmath.org/2612.01161v1) · [GRAPH-Lab (`v0.1.0`)](https://github.com/Hardonian/GRAPH-Lab/releases/tag/v0.1.0) |

---

## Working stack

<div align="center">

![Rust](https://img.shields.io/badge/Rust-111827?style=for-the-badge&logo=rust&logoColor=white)
![Go](https://img.shields.io/badge/Go-0369a1?style=for-the-badge&logo=go&logoColor=white)
![C++](https://img.shields.io/badge/C%2B%2B-1e3a8a?style=for-the-badge&logo=cplusplus&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-1e40af?style=for-the-badge&logo=typescript&logoColor=white)
![Python](https://img.shields.io/badge/Python-1d4ed8?style=for-the-badge&logo=python&logoColor=white)
![Lean 4 & Quint](https://img.shields.io/badge/Lean_4_%7C_Quint-3730a3?style=for-the-badge)

![PostgreSQL RLS](https://img.shields.io/badge/PostgreSQL_RLS-1e3a8a?style=for-the-badge&logo=postgresql&logoColor=white)
![Supabase](https://img.shields.io/badge/Supabase-065f46?style=for-the-badge&logo=supabase&logoColor=white)
![Redis](https://img.shields.io/badge/Redis-991b1b?style=for-the-badge&logo=redis&logoColor=white)
![OpenTelemetry](https://img.shields.io/badge/OpenTelemetry-111827?style=for-the-badge&logo=opentelemetry&logoColor=white)
![MCP Protocol](https://img.shields.io/badge/MCP_Gateway-4338ca?style=for-the-badge)
![WebAssembly](https://img.shields.io/badge/Wasmtime_%7C_WASM-3730a3?style=for-the-badge&logo=webassembly&logoColor=white)

![NVIDIA CUDA](https://img.shields.io/badge/NVIDIA_CUDA_%7C_Triton-15803d?style=for-the-badge&logo=nvidia&logoColor=white)
![PyTorch & JAX](https://img.shields.io/badge/PyTorch_%7C_OpenXLA-9a3412?style=for-the-badge&logo=pytorch&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-0369a1?style=for-the-badge&logo=docker&logoColor=white)
![Kubernetes](https://img.shields.io/badge/Kubernetes-1d4ed8?style=for-the-badge&logo=kubernetes&logoColor=white)
![Linux & eBPF](https://img.shields.io/badge/Linux_%7C_eBPF-111827?style=for-the-badge&logo=linux&logoColor=white)

</div>

### Owned local compute & inference testbed

I operate a dedicated hardware lab for local model routing, quantized inference benchmarking, multi-GPU failure-mode injection, and telemetry soak testing:

| Compute Tier | Hardware / Runtime Specification | Public Tooling & Workloads |
| :--- | :--- | :--- |
| **Server & Accelerator Rack** | **AMD EPYC 7452** (32C/64T server host) · **NVIDIA Tesla V100 / P40 / RTX 3060** multi-GPU array | Quantized LLM serving, OpenXLA compiler bisecting, [KV Roofline Compiler](scripts/kv_roofline_compiler.py) |
| **Edge & NPU Workstation** | **AMD Ryzen AI 9 HX370** (XDNA 2 NPU + Radeon 890M) · `aarch64` / Linux container parity | Local agent control loops, low-latency MCP gateway testing, [RAG Citation Verifier](scripts/rag_citation_verifier.py) |
| **Routing & Observability Plane** | Ollama-compatible model routers · Docker/OCI · Prometheus & OpenTelemetry collectors | [model-tools](https://github.com/Hardonian/model-tools) · [autopilot](https://github.com/Hardonian/autopilot) · [api-tools](https://github.com/Hardonian/api-tools) |

<details>
<summary><strong>Reproduce &amp; verify this profile locally</strong></summary>

<br />

Every project claim, live CI workflow badge, local SVG asset, and external link in this README is continuously verified by automated test suites:

```bash
git clone https://github.com/Hardonian/Hardonian.git
cd Hardonian
python -m unittest discover -s tests -v
python scripts/profile-metadata.py --check --verify-remote
python scripts/profile-link-audit.py
```

</details>

---

## About

I am a **Solutions Architect at McGraw Hill** and build the Hardonia ecosystem independently from Toronto. My career combines enterprise-scale technical strategy with hands-on systems engineering: designing distributed control planes, formal state models, multi-tenant TypeScript/Rust/Go services, and database-kernel security boundaries.

I also contribute specialized part-time expertise to confidential frontier-AI evaluation and systems initiatives (client, model, dataset, and internal research details remain strictly private).

- **Enterprise Architecture & Integration:** Deep field experience integrating identity providers, event buses, and institutional platforms (`OAuth 2.0`, `Keycloak OIDC`, `SCIM`, `LTI 1.3 Advantage`, `OneRoster 1.2`, `MCP`, and `OpenTelemetry`).
- **Security & Governance:** Proven track record leading institutional security, data residency, `SOC 2`, and `FERPA` compliance architecture reviews.
- **Commercial Impact:** Recipient of the **President's Award for Sales Excellence**, reflecting the ability to translate rigorous systems engineering into customer trust and enterprise revenue.
- **Target Roles:** Senior / Staff Applied AI Engineer · AI Platform Engineer · Distributed Systems Engineer · Principal / Solutions Architect.

---

## Let’s talk

| Audience | Scope & Focus | Direct Channel |
| :--- | :--- | :--- |
| **Hiring Leaders & Executive Recruiters** | Senior / Staff / Principal Applied AI Engineer · AI Platform Engineer · Distributed Systems Engineer · Principal Solutions Architect | [LinkedIn](https://www.linkedin.com/in/scottrmhardie/) · [Email](mailto:scottrmhardie@gmail.com?subject=Engineering%20or%20Architecture%20Role) · [Executive Brief](EXECUTIVE_BRIEF.md) |
| **Founders, Investors & Technical Advisory** | AI control-plane architecture reviews, multi-tenant database isolation audits, LLM FinOps governance, and technical due diligence | [LinkedIn](https://www.linkedin.com/in/scottrmhardie/) · [Email](mailto:scottrmhardie@gmail.com?subject=Architecture%20Advisory%20or%20Due%20Diligence) · [Architecture Playbook](architecture-playbook/README.md) |

<div align="center">

[![Read the Executive Brief](https://img.shields.io/badge/DOSSIER-EXECUTIVE_BRIEF-0369a1?style=for-the-badge&labelColor=0f172a)](EXECUTIVE_BRIEF.md)
[![Explore the Architecture Playbook](https://img.shields.io/badge/PLAYBOOK-SYSTEM_ARCHITECTURE-047857?style=for-the-badge&labelColor=0f172a)](architecture-playbook/README.md)
[![Connect with Scott Hardie on LinkedIn](https://img.shields.io/badge/LINKEDIN-SCOTT_HARDIE-0A66C2?style=for-the-badge&labelColor=0f172a&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/scottrmhardie/)
[![Send an email to Scott Hardie](https://img.shields.io/badge/EMAIL-SCOTTRMHARDIE%40GMAIL.COM-4338ca?style=for-the-badge&labelColor=0f172a&logo=gmail&logoColor=white)](mailto:scottrmhardie@gmail.com?subject=Role%20or%20systems%20conversation)

<br />

<sub><strong>Hardonia</strong> · Local Compute · Deterministic Control · Kernel Isolation · Verifiable Outcomes</sub>

</div>

<!-- HARDONIAN-OSS-CREDITS:START -->
---

## Built With Respect — Upstream Open-Source Credits

Hardonian builds on and respectfully credits these permissively licensed open-source foundations (all SPDX headers and `ATTRIBUTION.md` notices preserved in-repo):

| Upstream Project | License | Used / Referenced For |
| :--- | :--- | :--- |
| **Google** `openxla/xla`, `openxla/stablehlo`, `openxla/shardy`, `ChromeDevTools/chrome-devtools-mcp` | Apache-2.0 | PJRT C-ABI, StableHLO/Shardy compiler contracts, and live browser MCP inspection |
| **Cedar Policy** `cedar-policy/cedar` | Apache-2.0 | Deterministic, formally verifiable recursive authorization policies |
| **DBOS** `dbos-inc/dbos-transact-ts` | MIT | Postgres-native durable workflow & step checkpointing architecture |
| **Bytecode Alliance & Extism** `bytecodealliance/wasmtime`, `extism/js-sdk` | Apache-2.0 / BSD-3 | Capability-isolated WASM sandboxing on ARM64 & cloud |
| **Stripe** `stripe/ai` | MIT | Token-billing meter event schemas and scoped Agent API key MCP patterns |
| **in-toto & DSSE** `in-toto/attestation`, `secure-systems-lab/dsse` | Apache-2.0 | Cross-runtime (TS ↔ Rust) Statement v1 provenance envelopes |
| **OpenTelemetry & Promptfoo** `open-telemetry/semantic-conventions`, `promptfoo/promptfoo` | Apache-2.0 / MIT | `gen_ai.*` span schemas and automated anomaly-to-eval regression suites |
| **Turso & Rig** `tursodatabase/turso`, `0xPlaygrounds/rig` | MIT | Embedded SQLite/Turso benchmark ledgers and Rust agent traits |
| **Vercel, Microsoft & NVIDIA** `vercel/ai`, `microsoft/playwright`, `NVIDIA-NeMo/Guardrails` | Apache-2.0 / MIT | Streaming primitives, PWA verification, and pre-flight guardrail patterns |
<!-- HARDONIAN-OSS-CREDITS:END -->
