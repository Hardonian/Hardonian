# Scott Hardie — Applied AI & Distributed Systems Architect

Deterministic boundaries around probabilistic models: kernel tenant isolation (`FORCE RLS`, eBPF/WASM), formal verification (`Lean 4.36`, `Quint`), and ML compiler correctness. **Solutions Architect @ McGraw Hill** (President's Award) · Toronto · **[Interactive Proof Hub](https://hardonian.github.io/Hardonian/)** · [Executive Brief](EXECUTIVE_BRIEF.md) · [Architecture Playbook](architecture-playbook/README.md) · [LinkedIn](https://www.linkedin.com/in/scottrmhardie/) · [Email](mailto:scottrmhardie@gmail.com?subject=Role%20or%20systems%20conversation)

<a href="https://hardonian.github.io/Hardonian/">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/hardonia-telemetry-strip.svg" />
    <source media="(prefers-color-scheme: light)" srcset="assets/hardonia-telemetry-strip-light.svg" />
    <img src="assets/hardonia-telemetry-strip.svg" alt="Hardonia Live Verified Proof and CI Telemetry Strip" width="100%" />
  </picture>
</a>

- **[Settler](https://github.com/Hardonian/Settler) ([Settler.dev](https://www.settler.dev)):** Multi-tenant reconciliation engine ([`v1.6.0`](https://github.com/Hardonian/Settler/releases/tag/v1.6.0) release, `v1.8.0` tag); session JWTs bound to Postgres `FORCE RLS` across 20+ CI gates.
- **[UNIFORM](https://github.com/Hardonian/UNIFORM):** Closed Cardozo's Dec 2026 finite *n*-player absorbing/quitting uniform-equilibrium theorem ([`arXiv:2612.27766v1`](https://arxiv.org/abs/2612.27766v1)) — **[Lean 4.36.0, 1,052 non-frontier theorems, `0 sorry`](https://github.com/Hardonian/UNIFORM/blob/main/lean/Uniform/CardozoAbsorbing2026.lean)**.
- **[XLAxiom](https://github.com/Hardonian/XLAxiom) & [pjrt-xdna2-rs](https://github.com/Hardonian/pjrt-xdna2-rs):** [`XLAxiom v3.3.0`](https://github.com/Hardonian/XLAxiom/releases/tag/v3.3.0) ([PyPI `3.2.0`](https://pypi.org/project/xlaxiom/) · [Live Site](https://hardonian.github.io/XLAxiom/)) 0-ULP HLO/Shardy verifier + [`pjrt-xdna2-rs v0.2.0`](https://github.com/Hardonian/pjrt-xdna2-rs/releases/tag/v0.2.0) Miri-verified OpenXLA PJRT v0.56 plugin & `#![no_std]` XDNA 2 SRAM kernel.
- **[ReadyLayer](https://github.com/Hardonian/ReadyLayer) ([Live](https://ready-layer.vercel.app)) & [TokenGoblin](https://github.com/Hardonian/TokenGoblin):** Out-of-band MCP capability gateway (single-use SHA-256 tokens) + `< 1 ms` Go LLM stream telemetry and quota circuit breakers.

[![Interactive Proof Hub](https://img.shields.io/badge/PROOF_HUB-INTERACTIVE_LIVE-0f766e?style=flat-square&labelColor=0f172a)](https://hardonian.github.io/Hardonian/) [![Focus: Applied AI & Platform Infrastructure](https://img.shields.io/badge/FOCUS-APPLIED_AI_%7C_PLATFORM_INFRA-0369a1?style=flat-square&labelColor=0f172a)](#flagship-systems) [![Isolation: Postgres RLS & eBPF](https://img.shields.io/badge/ISOLATION-POSTGRES_RLS_%7C_eBPF-047857?style=flat-square&labelColor=0f172a)](#architecture--failure-mitigations) [![Profile CI workflow status](https://img.shields.io/github/actions/workflow/status/Hardonian/Hardonian/profile-ci.yml?branch=main&style=flat-square&label=PROFILE_CI&labelColor=0f172a&logo=githubactions&logoColor=white)](https://github.com/Hardonian/Hardonian/actions/workflows/profile-ci.yml) [![Connect with Scott Hardie on LinkedIn](https://img.shields.io/badge/LINKEDIN-SCOTTRMHARDIE-0A66C2?style=flat-square&labelColor=0f172a&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/scottrmhardie/)

---

## Flagship Systems

| Repository | Core Proof / Architecture | Stack & Status |
| :--- | :--- | :--- |
| **[Settler](https://github.com/Hardonian/Settler)** · [Live](https://www.settler.dev) | Session-JWT Postgres `FORCE RLS`, 2-way ledger matching, SHA-256 replay | TS, Postgres · [`v1.6.0`](https://github.com/Hardonian/Settler/releases/tag/v1.6.0) |
| **[UNIFORM](https://github.com/Hardonian/UNIFORM)** | Cardozo ([`2612.27766v1`](https://arxiv.org/abs/2612.27766v1)) *n*-player uniform equilibrium (`0 sorry`, std axioms); `QF_NRA` SMT | Lean 4.36, Py, Rust · `rc1` |
| **[XLAxiom](https://github.com/Hardonian/XLAxiom)** · [Site](https://hardonian.github.io/XLAxiom/) | 6-crate zero-dep Rust 0-ULP HLO/Shardy e-graph verifier, FP8 abstract interp | Rust, Py · [`v3.3.0`](https://github.com/Hardonian/XLAxiom/releases/tag/v3.3.0) · [PyPI](https://pypi.org/project/xlaxiom/) |
| **[pjrt-xdna2-rs](https://github.com/Hardonian/pjrt-xdna2-rs)** | Miri-verified PJRT v0.56 C-ABI, StableHLO→MLIR-AIE, `#![no_std]` SRAM kernel | Rust `no_std` · [`v0.2.0`](https://github.com/Hardonian/pjrt-xdna2-rs/releases/tag/v0.2.0) |
| **[ReadyLayer](https://github.com/Hardonian/ReadyLayer)** · [Live](https://ready-layer.vercel.app) | Out-of-band MCP policy gateway minting single-use SHA-256 capability tokens | TypeScript, MCP · `beta` |
| **[TokenGoblin](https://github.com/Hardonian/TokenGoblin)** | `< 1 ms` LLM stream ingestion, tenant spend circuit breakers, fallback routing | Go, OTel · `beta` |
| **[AgentAxiom](https://github.com/Hardonian/AgentAxiom)** | Gemini/Vertex regression contracts, OTel `gen_ai.*`, Promptfoo + WASM runner | Py, WASM · [PyPI `1.0.0`](https://pypi.org/project/agentaxiom/) |
| **[veridag](https://github.com/Hardonian/veridag)** | Capability-checked causal DAG validated against Quint models & test vectors | Rust, Quint · [`v1.0.0`](https://github.com/Hardonian/veridag/releases/tag/v1.0.0) |
| **[zerokernel](https://github.com/Hardonian/zerokernel)** | Zero-syscall eBPF ZK-VM sandbox with metering & cryptographic receipts | Rust, eBPF, ZK · `v1.0.0` |

<details>
<summary><strong>Secondary, Experimental &amp; Supporting Systems (15 repositories &amp; verifiers)</strong></summary>

- **[TokPulse](https://github.com/Hardonian/TokPulse)** ([Live](https://tokpulse.vercel.app) · `Go/JS`, `v3.0.0` tag) — Real-time token observability, tail-latency tracking, Prometheus/OTel spend alerts.
- **[ControlPlane](https://github.com/Hardonian/ControlPlane)** (`Rust/TS`, `v1.0.0` tag) — Deterministic workflow runtime with bounded buffers and telemetry backpressure.
- **[FORGE](https://github.com/Hardonian/FORGE)** (`TS/Py`, `v1.0.0` tag) — Governed enterprise AI system builder and policy-gated lifecycle runner.
- **[WorldVM](https://github.com/Hardonian/WorldVM)** (`Rust/Wasmtime`, `beta`) — Capability-isolated WASM sandbox (`27µs p99` frame budget, `28/28` synthetic tests).
- **[Requiem](https://github.com/Hardonian/Requiem)** (`C++/TS`, `beta`) — Native C++ deterministic execution engine with TypeScript CLI and operator console.
- **[GRAPH-Lab](https://github.com/Hardonian/GRAPH-Lab)** (`Rust/Lean 4`, [`v0.1.0`](https://github.com/Hardonian/GRAPH-Lab/releases/tag/v0.1.0)) — Combinatorial counterexample search backed by zero-axiom Lean 4 witnesses.
- **[SAT-Frontier](https://github.com/Hardonian/SAT-Frontier)** (`Python`, `v0.2.9` tag) — Reproducible CPU-first exact model counting and SAT counterexample benchmarks.
- **[JobForge](https://github.com/Hardonian/JobForge)** (`TS/Postgres RPC`, `beta`) — Multi-tenant transactional job queue and exactly-once RPC router.
- **[Cred-bridge](https://github.com/Hardonian/Cred-bridge)** (`TS/CASE`, `beta`) — LTI 1.3 + 1EdTech CASE 1.1 + Open Badges 3.0 signed competency ledger.
- **[agent-infra](https://github.com/Hardonian/agent-infra)** (`Go`, `beta`) — Agent execution engine, policy governance, mesh networking, and MCP firewall.
- **[RAG Verifier](scripts/rag_citation_verifier.py)** & **[KV Roofline Compiler](scripts/kv_roofline_compiler.py)** (`Py/Triton`) — Pre-filtered `FORCE RLS` + BM25/`pgvector` RRF `[cite:id@sha256]` verifier; GQA PagedAttention & `INT4` roofline compiler.
- **[model-tools](https://github.com/Hardonian/model-tools)** · **[autopilot](https://github.com/Hardonian/autopilot)** · **[api-tools](https://github.com/Hardonian/api-tools)** — Ollama routers, runnerless FinOps automation, and webhook verification.

</details>

<details>
<summary><strong>CI-Verified Canonical Evidence Matrix (<code>profile-projects.json</code>)</strong></summary>

<!-- profile-projects:start -->
_Public project metadata last verified **2026-12-26** · [source manifest](profile-projects.json) · [verification policy](CONTRIBUTING.md#project-metadata)_

| Project | Problem | Public evidence |
| --- | --- | --- |
| **[Settler](https://github.com/Hardonian/Settler)** · TypeScript<br />Reconcile · `stable` · [`v1.6.0`](https://github.com/Hardonian/Settler/releases/tag/v1.6.0)<br />[![View Settler GitHub Actions CI workflow](https://github.com/Hardonian/Settler/actions/workflows/security.yml/badge.svg)](https://github.com/Hardonian/Settler/actions/workflows/security.yml) | Multi-tenant financial and operational records leak or diverge without database-enforced isolation and deterministic matching. | Live Settler.dev, PostgreSQL FORCE RLS isolation, 20+ CI gates, and reconciliation benchmarks (v1.8.0 tag; v1.6.0 published release).<br />[Architecture](https://github.com/Hardonian/Settler/blob/main/docs/ARCHITECTURE.md) · [Evidence](https://github.com/Hardonian/Settler/blob/main/benchmarks/reconciliationBenchmark.ts) |
| **[UNIFORM](https://github.com/Hardonian/UNIFORM)** · Lean 4 / Python<br />Prove · `research`<br />[![View UNIFORM GitHub Actions CI workflow](https://github.com/Hardonian/UNIFORM/actions/workflows/ci.yml/badge.svg)](https://github.com/Hardonian/UNIFORM/actions/workflows/ci.yml) | Finite n-player absorbing and quitting game equilibrium claims require kernel-checked formal proofs, not informal grids. | Closed Cardozo (arXiv:2612.27766v1) in Lean 4.36.0 (1,052 non-frontier theorems, 0 sorry, standard axioms) plus exact Fraction/SMT.<br />[Architecture](https://github.com/Hardonian/UNIFORM/blob/main/docs/ARCHITECTURE.md) · [Evidence](https://github.com/Hardonian/UNIFORM/blob/main/lean/Uniform/CardozoAbsorbing2026.lean) |
| **[XLAxiom](https://github.com/Hardonian/XLAxiom)** · Rust / Python<br />Verify · `stable` · [`v3.3.0`](https://github.com/Hardonian/XLAxiom/releases/tag/v3.3.0)<br />[![View XLAxiom GitHub Actions CI workflow](https://github.com/Hardonian/XLAxiom/actions/workflows/ci.yml/badge.svg)](https://github.com/Hardonian/XLAxiom/actions/workflows/ci.yml) | Silent ML compiler and FP8/subnormal numerical regressions evade standard assert_allclose checks. | 6-crate zero-dep Rust 0-ULP e-graph verifier, FP8 interval abstract interpreter, interactive HTML diff reports, and PyPI package.<br />[Architecture](https://github.com/Hardonian/XLAxiom/blob/main/docs/architecture/overview.md) · [Evidence](https://github.com/Hardonian/XLAxiom/blob/main/docs/assets/report-sample-checkpoint.html) |
| **[pjrt-xdna2-rs](https://github.com/Hardonian/pjrt-xdna2-rs)** · Rust (no_std)<br />Compile · `beta` · [`v0.2.0`](https://github.com/Hardonian/pjrt-xdna2-rs/releases/tag/v0.2.0)<br />[![View pjrt-xdna2-rs GitHub Actions CI workflow](https://github.com/Hardonian/pjrt-xdna2-rs/actions/workflows/assurance-checks.yml/badge.svg)](https://github.com/Hardonian/pjrt-xdna2-rs/actions/workflows/assurance-checks.yml) | Edge NPU accelerators need memory-safe OpenXLA PJRT plugins and verifiable SRAM tiling without C++ UB. | Miri-verified PJRT v0.56 C-ABI plugin, 6-pass StableHLO-to-MLIR-AIE compiler, #![no_std] XDNA 2 SRAM kernel, Ed25519 receipts.<br />[Architecture](https://github.com/Hardonian/pjrt-xdna2-rs/blob/main/README.md) · [Evidence](https://github.com/Hardonian/pjrt-xdna2-rs/blob/main/crates/pjrt-xdna2-plugin/tests/pjrt_e2e.rs) |
| **[ReadyLayer](https://github.com/Hardonian/ReadyLayer)** · TypeScript<br />Govern · `beta`<br />[![View ReadyLayer GitHub Actions CI workflow](https://github.com/Hardonian/ReadyLayer/actions/workflows/security-gates.yml/badge.svg)](https://github.com/Hardonian/ReadyLayer/actions/workflows/security-gates.yml) | AI-assisted delivery needs out-of-band policy, capability authorization, and evidence before changes reach production. | Live ready-layer.vercel.app, MCP single-use SHA-256 capability contracts, evidence export specs, and security CI gates.<br />[Architecture](https://github.com/Hardonian/ReadyLayer/blob/main/docs/runner/ARCHITECTURE.md) · [Evidence](https://github.com/Hardonian/ReadyLayer/blob/main/docs/EVIDENCE.md) |
| **[TokenGoblin](https://github.com/Hardonian/TokenGoblin)** · Go<br />Observe · `beta`<br />[![View TokenGoblin GitHub Actions CI workflow](https://github.com/Hardonian/TokenGoblin/actions/workflows/ci.yml/badge.svg)](https://github.com/Hardonian/TokenGoblin/actions/workflows/ci.yml) | LLM workloads burn spend and tail latency without sub-millisecond stream accounting and hard circuit breakers. | Public Go ingestion benchmarks (< 1 ms), per-tenant spend circuit breakers, fallback routing tests, and green CI.<br />[Architecture](https://github.com/Hardonian/TokenGoblin/blob/main/docs/ARCHITECTURE_AND_SPEC.md) · [Evidence](https://github.com/Hardonian/TokenGoblin/blob/main/internal/ingestion/benchmark_test.go) |
<!-- profile-projects:end -->

</details>

---

## Architecture & Failure Mitigations

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hardonia-system-map.svg" />
  <source media="(prefers-color-scheme: light)" srcset="assets/hardonia-system-map-light.svg" />
  <img src="assets/hardonia-system-map.svg" alt="Hardonia Deterministic Boundary Stack" width="100%" />
</picture>

`Observe → Control → Execute → Prove → Reconcile`: models emit unprivileged intent; external gateways authorize scope; isolated kernels execute; formal specs and SHA-256 ledgers verify replay.

| Failure Mode | Kernel / Protocol Mitigation | Monograph |
| :--- | :--- | :--- |
| **Cross-tenant prompt injection** | Session-JWT claims bound in Postgres `FORCE RLS` + negative CI tests | [01 // Postgres RLS Agents](OPENAI_CAMPAIGN/content/01_safe_multi_tenant_ai_agents_postgres_rls.md) |
| **Tool-calling privilege creep** | External MCP proxy validates scope and mints single-use approval tokens | [02 // Out-of-Band Tool Auth](OPENAI_CAMPAIGN/content/02_enterprise_tool_calling_authorization_outside_model.md) |
| **Runaway loops & token burn** | `< 1 ms` stream telemetry, tenant quota circuit breakers, fallback routing | [03 // Enterprise AI Agents](OPENAI_CAMPAIGN/content/03_from_prototype_to_production_enterprise_agents.md) |
| **Out-of-order state mutation** | Quint causal DAG preconditions, eBPF ZK-VMs, SHA-256 trace envelopes | [04 // ZK-eBPF & Causal DAGs](OPENAI_CAMPAIGN/content/04_zero_knowledge_ebpf_sandboxing_and_causal_dags.md) |
| **RAG leakage & fake citations** | Pre-filtered `FORCE RLS` + BM25/`pgvector` RRF + `[cite:chunk@sha256]` verification | [05 // Hybrid RAG Provenance](OPENAI_CAMPAIGN/content/05_permission_aware_hybrid_rag_and_citation_provenance.md) |
| **Compiler drift & KV bottlenecks** | 0-ULP HLO delta-minimization, PJRT ABI guards, GQA/Triton `INT4` rooflines | [06 // GPU KV-Cache Rooflines](OPENAI_CAMPAIGN/content/06_gpu_kv_cache_roofline_and_serving_topology.md) |
| **Control-plane drift** | Bounded contexts, verified tags, and audit boundaries across [Hardonian](https://github.com/Hardonian/Hardonian) | [07 // Architecture Playbook](architecture-playbook/README.md) |
| **Unproved game-theory bounds** | Exact `Fraction`/Sturm, `QF_NRA` SMT, Lean 4.36.0 `0 sorry` proofs ([Cardozo](https://arxiv.org/abs/2612.27766v1), [2612.01161v1](https://hexagonmath.org/2612.01161v1)) | [08 // Stochastic Games Record](https://github.com/Hardonian/UNIFORM/blob/main/docs/VERIFICATION_SOLAN_VIEILLE_2026-12-18.md) |

<details>
<summary><strong>Control-Plane Execution Diagram &amp; Live Verifier Output</strong></summary>

<br />

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hardonian-control-plane.svg" />
  <source media="(prefers-color-scheme: light)" srcset="assets/hardonian-control-plane-light.svg" />
  <img src="assets/hardonian-control-plane.svg" alt="Hardonian Control Plane Architecture" width="100%" />
</picture>

<br />

**XLAxiom Zero-Code Pytest Forensics (`pytest --xlaxiom-rich-asserts`)** — [Sample Checkpoint Diff Report](https://github.com/Hardonian/XLAxiom/blob/main/docs/assets/report-sample-checkpoint.html):

<img src="https://raw.githubusercontent.com/Hardonian/XLAxiom/main/docs/assets/terminal-demo.svg" alt="XLAxiom pytest rich numerical assertion forensics terminal demo" width="100%" />

**Lean 4.36.0 Axiom Verification (`Uniform.CardozoAbsorbing2026`, `0 sorry`)**:

```bash
cd lean && lake build Uniform.CardozoAbsorbing2026
# #print axioms Uniform.CardozoAbsorbing2026.exists_uniform_equilibrium_absorbing_finite
# => [propext, Classical.choice, Quot.sound]
```

</details>

---

## Enterprise Delivery & Contact

- **McGraw Hill — Solutions Architect** (Toronto) · **President's Award for Sales Excellence**: Institutional architecture, identity, and compliance (`OAuth 2.0`, `Keycloak OIDC`, `SCIM`, `LTI 1.3 Advantage`, `OneRoster 1.2`, `1EdTech CASE`, `MCP`, `OpenTelemetry`, `SOC 2`, `FERPA`). Part-time confidential frontier-AI evaluation & systems contributor (NDA).
- **Roles:** Senior / Staff / Principal Applied AI, AI Platform, Distributed Systems, or Principal Architect — [Email](mailto:scottrmhardie@gmail.com?subject=Engineering%20or%20Architecture%20Role) · [Executive Brief](EXECUTIVE_BRIEF.md).
- **Advisory:** AI control planes, Postgres `FORCE RLS` audits, inference FinOps — [Advisory Email](mailto:scottrmhardie@gmail.com?subject=Architecture%20Advisory%20or%20Due%20Diligence) · [Architecture Playbook](architecture-playbook/README.md).

[![Read the Executive Brief](https://img.shields.io/badge/DOSSIER-EXECUTIVE_BRIEF-0369a1?style=flat-square&labelColor=0f172a)](EXECUTIVE_BRIEF.md) [![Explore the Architecture Playbook](https://img.shields.io/badge/PLAYBOOK-SYSTEM_ARCHITECTURE-047857?style=flat-square&labelColor=0f172a)](architecture-playbook/README.md) [![Connect with Scott Hardie on LinkedIn](https://img.shields.io/badge/LINKEDIN-SCOTT_HARDIE-0A66C2?style=flat-square&labelColor=0f172a&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/scottrmhardie/) [![Send an email to Scott Hardie](https://img.shields.io/badge/EMAIL-SCOTTRMHARDIE%40GMAIL.COM-4338ca?style=flat-square&labelColor=0f172a&logo=gmail&logoColor=white)](mailto:scottrmhardie@gmail.com?subject=Role%20or%20systems%20conversation)

<details>
<summary><strong>Working Stack, Local Multi-GPU / XDNA 2 Lab &amp; Profile Verification</strong></summary>

<br />

![Rust](https://img.shields.io/badge/Rust-111827?style=for-the-badge&logo=rust&logoColor=white) ![Go](https://img.shields.io/badge/Go-0369a1?style=for-the-badge&logo=go&logoColor=white) ![C++](https://img.shields.io/badge/C%2B%2B-1e3a8a?style=for-the-badge&logo=cplusplus&logoColor=white) ![TypeScript](https://img.shields.io/badge/TypeScript-1e40af?style=for-the-badge&logo=typescript&logoColor=white) ![Python](https://img.shields.io/badge/Python-1d4ed8?style=for-the-badge&logo=python&logoColor=white) ![Lean 4 & Quint](https://img.shields.io/badge/Lean_4_%7C_Quint-3730a3?style=for-the-badge) ![PostgreSQL RLS](https://img.shields.io/badge/PostgreSQL_RLS-1e3a8a?style=for-the-badge&logo=postgresql&logoColor=white) ![Supabase](https://img.shields.io/badge/Supabase-065f46?style=for-the-badge&logo=supabase&logoColor=white) ![Redis](https://img.shields.io/badge/Redis-991b1b?style=for-the-badge&logo=redis&logoColor=white) ![OpenTelemetry](https://img.shields.io/badge/OpenTelemetry-111827?style=for-the-badge&logo=opentelemetry&logoColor=white) ![MCP Protocol](https://img.shields.io/badge/MCP_Gateway-4338ca?style=for-the-badge) ![WebAssembly](https://img.shields.io/badge/Wasmtime_%7C_WASM-3730a3?style=for-the-badge&logo=webassembly&logoColor=white) ![NVIDIA CUDA](https://img.shields.io/badge/NVIDIA_CUDA_%7C_Triton-15803d?style=for-the-badge&logo=nvidia&logoColor=white) ![PyTorch & JAX](https://img.shields.io/badge/PyTorch_%7C_OpenXLA-9a3412?style=for-the-badge&logo=pytorch&logoColor=white) ![Docker](https://img.shields.io/badge/Docker-0369a1?style=for-the-badge&logo=docker&logoColor=white) ![Kubernetes](https://img.shields.io/badge/Kubernetes-1d4ed8?style=for-the-badge&logo=kubernetes&logoColor=white) ![Linux & eBPF](https://img.shields.io/badge/Linux_%7C_eBPF-111827?style=for-the-badge&logo=linux&logoColor=white)

- **Server Rack:** `AMD EPYC 7452` (32C/64T) + `NVIDIA V100 / P40 / RTX 3060` — quantized serving, OpenXLA bisection, [KV Roofline Compiler](scripts/kv_roofline_compiler.py).
- **Edge & NPU:** `AMD Ryzen AI 9 HX370` (XDNA 2 NPU + Radeon 890M) + `aarch64` parity — [`pjrt-xdna2-rs`](https://github.com/Hardonian/pjrt-xdna2-rs), MCP loops, [RAG Verifier](scripts/rag_citation_verifier.py).

```bash
python -m unittest discover -s tests -v
python scripts/profile-metadata.py --check --verify-remote
python scripts/profile-link-audit.py
```

</details>

<details>
<summary><strong>Upstream Open-Source Credits &amp; Attribution</strong></summary>

<!-- HARDONIAN-OSS-CREDITS:START -->
---

## Built With Respect — Upstream Open-Source Credits

Auto-aggregated from `ATTRIBUTION.md` across active Hardonian repositories (all SPDX headers and upstream licenses preserved in-repo):

- **Bytecode Alliance Wasmtime (`bytecodealliance/wasmtime`)** — Apache-2.0: Capability-based WASM isolation model.
- **Cedar Policy (`cedar-policy/cedar`)** — Apache-2.0: Deterministic policy syntax and WASM authorization model.
- **Cedar Policy (`cedar-policy/cedar`)** — Apache-2.0: Formal authorization semantics mirrored in `recursion_guard.rs`.
- **Chrome DevTools MCP (`ChromeDevTools/chrome-devtools-mcp`)** — Apache-2.0: Live browser inspection & debugging protocol.
- **CocoIndex (`cocoindex-io/cocoindex`)** — Apache-2.0: Incremental content-addressed dataflow caching pattern.
- **DBOS Transact (`dbos-inc/dbos-transact-ts`)** — MIT: Postgres-native durable workflow & step checkpointing architecture.
- **DSSE / in-toto Envelope ()** — Apache-2.0: Dead Simple Signing Envelope structure.
- **ed25519-dalek ()** — BSD-3-Clause: Strict Ed25519 verification semantics.
- **Extism JS SDK (`extism/js-sdk`)** — BSD-3-Clause: Pure-WASM capability-isolated plugin execution on ARM64/Termux.
- **Google ADK ()** — Apache-2.0: Clean multi-provider agent boundary patterns.
- **in-toto Attestation (`in-toto/attestation`)** — Apache-2.0: Statement v1 envelope structure.
- **in-toto Attestation (`in-toto/attestation`)** — Apache-2.0: Statement v1 envelope validation contract.
- **in-toto Attestation (`in-toto/attestation`)** — Apache-2.0: Statement v1 provenance receipt schema.
- **Mastra Core ()** — Apache-2.0: TypeScript workflow orchestration concepts.
- **Noble Ed25519 () & Zod ()** — MIT: Referenced for edge/browser Ed25519 and schema validation parity.
- **Open Policy Agent (`open-policy-agent/opa`)** — Apache-2.0: Deterministic compliance policy evaluation model.
- **OpenTelemetry (`open-telemetry/semantic-conventions`)** — Apache-2.0: Trace-to-dataset export conventions.
- **OpenTelemetry Semantic Conventions (`open-telemetry/semantic-conventions`)** — Apache-2.0: `gen_ai.*` span attribute schema.
- **OpenXLA PJRT (`openxla/xla`)** — Apache-2.0: C-ABI struct_size handshake invariant.
- **OpenXLA PJRT C-ABI (`openxla/xla`)** — Apache-2.0: Forward-compatible `struct_size` and API version negotiation pattern.
- **OpenXLA Shardy (`openxla/shardy`)** — Apache-2.0: Mesh axis and tensor sharding representation concepts.
- **OpenXLA StableHLO (`openxla/stablehlo`)** — Apache-2.0: Portable ML graph serialization contract.
- **Prisma (`prisma/prisma`)** — Apache-2.0: WASM/driverAdapter database schema conventions.
- **Promptfoo ()** — MIT: Automated LLM eval, latency assertion, and regression suite format.
- **RFC 8785 JCS (`cyberphone/json-canonicalization`)** — Apache-2.0: Deterministic cross-language JSON canonicalization.
- **RFC 8785 JCS (`cyberphone/json-canonicalization`)** — Apache-2.0: Deterministic JSON canonicalization rules.
- **Rig ()** — MIT: Typed Rust agent & tool-calling trait patterns.
- **Stripe AI & MCP (`stripe/ai`)** — MIT: Token-billing meter event schema and scoped Agent API key MCP integration.
- **Trigger.dev (`triggerdotdev/trigger.dev`)** — Apache-2.0: Durable background job & idempotency patterns.
- **Turso ()** — MIT: Rust-native SQLite-compatible embedded database & edge CDC model.
- **Typst (`typst/typst`)** — Apache-2.0: High-speed Rust-based PDF typesetting engine for compliance passports.
- **Umami (`umami-software/umami`)** — MIT: Privacy-first storefront UTM & CRO analytics event schema.
- **Unsloth (`unslothai/unsloth`)** — Apache-2.0: ShareGPT/ChatML fine-tuning dataset schema conventions.
<!-- HARDONIAN-OSS-CREDITS:END -->

</details>
