# Axiom Research — Verifiable Zero-LLM Scientific Monographs

[![Verify 4-Layer Scientific Closure](https://github.com/branshlee/axiom-research/actions/workflows/verify-closure.yml/badge.svg)](https://github.com/branshlee/axiom-research/actions/workflows/verify-closure.yml)

**Axiom Research** is the public scientific publication archive of **Axiom** — a strictly **zero-LLM, zero-neural-weight, pure-integer Minimum Description Length (MDL)** algorithmic discovery engine built over Binary Lambda Calculus (BLC), Context Tree Switching (CTS-8), Re-Pair Context-Free Grammars, Formal Concept Analysis, Algorithmic Causal Inference, and MC-AIXI-CTS sequential planning.

Every monograph in this repository is designed for **zero-trust public auditability**: even though Axiom's core engine and raw data store remain private, **every single mathematical theorem, lossless compression claim, symmetry law, causal arrow, concept lattice, and active-science trajectory** published here can be independently verified end-to-end by any human or machine using only **Lean 4.30.0** and our ~350-line dependency-free verifier ([`verifier/verify_closure.py`](verifier/verify_closure.py)).

---

## Four-Layer Mathematical Closure Guarantee

Every published paper directory `papers/NNNN-<slug>/` must pass all four independent closure checks in public GitHub Actions CI before publication:

1. **Layer 1 — Formal Deductive Closure (`proofs/*.lean`)**: Standalone, zero-Mathlib Lean 4.30.0 proofs independently type-checked by the Lean kernel (`0 sorry`, `0 axiom`, `0 unsafe`, `0 native_decide`).
2. **Layer 2 — Lossless Algorithmic Information Closure (`artifacts/*.axc` -> `artifacts/*.raw`)**: Self-delimiting compressed certificates decoded **bit-for-bit** back to the unmodified input data (`SHA-256` exact match, strictly fewer bits than raw) by independent public decoders (pure BLC λ-calculus reducer, Re-Pair SLP expander, Dihedral $D_4$ / cyclic $\mathbb{Z}_{256}$ / Noether quotient decoders).
3. **Layer 3 — Semantic, Galois & Causal Closure (`evidence/*.json`)**: Automated verification of FCA Galois order-reversing lattice closure, Janzing–Schölkopf AMC arithmetic & swap antisymmetry, honest white-noise abstention, Gödel Machine Pareto dominance, and active-scientist epistemic surprise collapse.
4. **Layer 4 — Cryptographic Provenance Closure (`MANIFEST.sha256` & `PROVENANCE.json`)**: Tamper-evident SHA-256 manifest covering every file in the paper bundle and chaining successive papers (`0001 -> 0002 -> ...`).

---

## Published Research Monographs

| ID | Title | Axiom Commit | Milestone | Lean 4 Theorems | Lossless Certs | Closure Status |
| :---: | :--- | :---: | :--- | :---: | :---: | :---: |
| **0001** | [Zero-LLM Algorithmic Scientific Discovery with Four-Layer Independently Verifiable Mathematical Closure](papers/0001-zero-llm-algorithmic-closure/PAPER.md) | `a694ac8` | `r1280` (`221,691` theories, `47` primitives) + Frontier Baseline | **21** (`0 sorry`) | **5/5** bit-exact (`1.13×–12.31×`) | ✓ Verified |

| **0002** | [Evolutionary Milestone `r1281-1380` — Live Algorithmic Knowledge Growth & Formal Closure](papers/0002-milestone-r1281-1380/PAPER.md) | `dd8543f` | `r1281-1380` (`334,571` theories, `224` primitives) | **21+** (`0 sorry`) | **5/5** bit-exact | ✓ Verified |

*Upcoming milestones: Paper #0002 will be automatically generated, locally closure-verified, and published upon completion of live pure-raw multimodal batch `r1281–1380` (197+ Cambrian evolved primitives + first live `axiom-a694ac8` Lean 4 conjecture & Gödel policy boundary).*

---

## One-Command Independent Verification

Anyone with Python 3 and [Lean 4.30.0](https://github.com/leanprover/elan) can independently verify **every single claim** across all published monographs in under 10 seconds:

```bash
git clone https://github.com/branshlee/axiom-research.git
cd axiom-research
./verify.sh
```

### Repository Layout

```text
axiom-research/
├── README.md                              # Public scientific index & live CI badge
├── verify.sh                              # One-command full 4-layer verification script
├── verifier/
│   └── verify_closure.py                  # Dependency-free pure-Python 3 verifier (~350 LOC)
├── .github/workflows/verify-closure.yml   # Public GitHub Actions automated peer-review CI
└── papers/
    └── 0001-zero-llm-algorithmic-closure/
        ├── PAPER.md                       # International academic monograph (KaTeX + Mermaid)
        ├── proofs/                        # Standalone Lean 4.30.0 formal proofs
        ├── artifacts/                     # Public raw inputs & self-delimiting .axc certs
        ├── evidence/                      # Full machine-auditable JSON/Mermaid ledgers
        ├── PROVENANCE.json                # Immutable provenance & hash-chain receipt
        └── MANIFEST.sha256                # Complete SHA-256 integrity manifest
```
