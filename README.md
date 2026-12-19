# Axiom Research — Verifiable Zero-LLM Scientific Monographs

[![Verify 4-Layer Closure & Build Academic PDFs](https://github.com/branshlee/axiom-research/actions/workflows/verify-closure.yml/badge.svg)](https://github.com/branshlee/axiom-research/actions/workflows/verify-closure.yml)
[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)

**Axiom Research** is the public, zero-trust scientific publication archive of **Axiom** — a strictly **zero-LLM, zero-neural-weight, pure-integer Minimum Description Length (MDL)** autonomous discovery engine built over Binary Lambda Calculus (BLC), Context Tree Switching (CTS-8), Re-Pair Context-Free Grammars, Equality Saturation, Formal Concept Analysis, Algorithmic Causal Inference, MC-AIXI-CTS sequential planning, and Resource-Bounded Gödel Machines.

Every monograph in this archive is **natively synthesized by Axiom's pure-Rust `axiom publish` engine** directly from the content-addressed knowledge store (zero LLM prose) and published under the **International Four-Layer + Lean 4 Blueprint Academic Standard**:

- **arXiv-Ready LaTeX + Reproducible CI-Compiled Typeset PDF**: Full AMS-style `PAPER.tex` + 17-reference `references.bib` + vector TikZ diagrams, reproducibly compiled to `PDF` and packaged into submission-ready `arxiv-bundle.tar.gz` releases directly inside public GitHub Actions CI via `tectonic`.
- **Standalone Lean 4.30.0 `lake build` Project + 1-to-1 Formal Blueprint**: Every paper directory is an independent zero-Mathlib Lean 4 Lake package (`lakefile.toml`, `lean-toolchain`, `proofs/*.lean`), with `evidence/blueprint.json` and `\lean{...}` LaTeX macros cryptographically audited 1-to-1 against kernel-verified declarations (`0 sorry`, `0 axiom`, `0 unsafe`, `0 native_decide`).
- **Bit-Exact Lossless `.axc` Reconstruction Certificates**: Independent pure-Python decoders (`verifier/verify_closure.py`, zero dependencies) reconstruct every public benchmark artifact bit-for-bit (`SHA-256` exact match, strictly fewer bits than raw).
- **FAIR International Scientific Metadata**: Every monograph ships with W3C **`ro-crate-metadata.json`** (`ScholarlyArticle` / `Dataset`), standalone vector SVG figures (`figures/*.svg`), root **`CITATION.cff`**, and SHA-256 hash-chained `MANIFEST.sha256` + `PROVENANCE.json`.

---

## Published Research Monographs

| ID | Monograph & Formats | Axiom Commit | Verified Knowledge State | Lean 4.30.0 Kernel Decls | Lossless Certs | Closure & PDF CI |
| :---: | :--- | :---: | :--- | :---: | :---: | :---: |
| **0001** | [Genesis Milestone `r1280`](papers/0001-zero-llm-algorithmic-closure/PAPER.md) ([PDF](https://github.com/branshlee/axiom-research/releases/download/paper-0001/Axiom-Paper-0001-r1280.pdf) · [LaTeX](papers/0001-zero-llm-algorithmic-closure/PAPER.tex) · [arXiv](https://github.com/branshlee/axiom-research/releases/download/paper-0001/Axiom-Paper-0001-r1280-arxiv-bundle.tar.gz)) | `a8baf8a` | `221,691` theories, `47` primitives, `20`-concept Galois lattice | **21** (`0 sorry`) | **5/5** bit-exact (`1.13×–12.31×`) | ✓ Verified |
| **0002** | [Milestone `r1281-1380`](papers/0002-milestone-r1281-1380/PAPER.md) ([PDF](https://github.com/branshlee/axiom-research/releases/download/paper-0002/Axiom-Paper-0002-r1281-1380.pdf) · [LaTeX](papers/0002-milestone-r1281-1380/PAPER.tex) · [arXiv](https://github.com/branshlee/axiom-research/releases/download/paper-0002/Axiom-Paper-0002-r1281-1380-arxiv-bundle.tar.gz)) | `589de21` | `334,571` theories (`107,003` real across `27` domains), `224` primitives (`+177`), CERN causal AMC, live Gödel policy, **Output Evolution v3.0** (corpus CTS-8 LM + RSA dynamic narrative + self-diagnosed ignorance frontier) | **27** (`21 + 6 live`, `0 sorry`) | **13/13** bit-exact (`5` base + `8` live real `.axc`, up to `7.24×`) | ✓ Verified |
| **0003** | [Milestone `r1381-1480`](papers/0003-milestone-r1381-1480/PAPER.md) ([PDF](https://github.com/branshlee/axiom-research/releases/download/paper-0003/Axiom-Paper-0003-r1381-1480.pdf) · [LaTeX](papers/0003-milestone-r1381-1480/PAPER.tex) · [arXiv](https://github.com/branshlee/axiom-research/releases/download/paper-0003/Axiom-Paper-0003-r1381-1480-arxiv-bundle.tar.gz)) | `155dced` | `393,940` theories (`27` real domains, `L1` reaches **`27/27`** domains, CERN `0.7500 -> 0.6648`), `239` primitives (`+15`), `1,094` active laws, **Output Evolution v3.0** | **27** (`21 + 6 live`, `0 sorry`) | **13/13** bit-exact (`5` base + `8` live real `.axc`) | ✓ Verified |

*Upcoming milestones: Paper #0004 will be natively synthesized by `axiom publish`, locally verified via Lean 4.30.0 `lake build` + `./verify.sh`, and automatically compiled to typeset PDF + arXiv bundle in public GitHub Actions CI upon completion of live pure-raw multimodal batch `r1481–1580`.*

---

## One-Command Independent Verification

Anyone with Python 3 and [Lean 4.30.0](https://github.com/leanprover/elan) (and optionally [Tectonic](https://tectonic-typesetting.github.io/)) can independently verify **every single theorem, counterexample, lossless certificate, Galois edge, Blueprint binding, RO-Crate, and SHA-256 chain** across all published monographs in seconds:

```bash
git clone https://github.com/branshlee/axiom-research.git
cd axiom-research
./verify.sh
```

### Repository Layout

```text
axiom-research/
├── README.md                              # Public scientific archive index & CI badges
├── CITATION.cff                           # Citation File Format 1.2.0 (GitHub "Cite" metadata)
├── verify.sh                              # One-command Lean 4 + Lake + 4-layer + LaTeX verifier
├── verifier/
│   └── verify_closure.py                  # Dependency-free pure-Python 3 zero-trust auditor
├── .github/workflows/verify-closure.yml   # Public CI: Lean 4 + Lake + Verifier + Tectonic PDF Releases
└── papers/
    └── NNNN-<slug>/
        ├── PAPER.tex                      # arXiv-ready AMS LaTeX monograph + TikZ figures
        ├── references.bib                 # Complete peer-reviewed BibTeX bibliography
        ├── PAPER.md                       # Concise GitHub-rendered summary & PDF/arXiv links
        ├── lakefile.toml                  # Standalone zero-dependency Lean 4.30.0 Lake project
        ├── lean-toolchain                 # Pinned leanprover/lean4:v4.30.0
        ├── ro-crate-metadata.json         # W3C RO-Crate 1.1 FAIR ScholarlyArticle metadata
        ├── proofs/                        # Kernel-checked Lean 4 foundational & live milestone proofs
        ├── figures/                       # Standalone publication-grade vector SVGs (Galois & Blueprint)
        ├── artifacts/                     # Public raw benchmarks & self-delimiting .axc certificates
        ├── evidence/                      # Full machine-auditable JSON ledgers + blueprint.json
        ├── PROVENANCE.json                # Hash-chained provenance receipt
        └── MANIFEST.sha256                # Complete FIPS 180-4 SHA-256 integrity manifest
```
