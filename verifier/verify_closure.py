#!/usr/bin/env python3
"""
Axiom Research — Zero-Trust Independent 4-Layer Closure Verifier
================================================================
Pure Python 3 standard library (zero third-party dependencies).
Designed to be read and audited end-to-end in 5 minutes by any reviewer.

Verifies ALL FOUR mathematical layers of closure for every published paper:
  Layer 1 — Formal Deductive Closure:
      Audits every Lean 4 proof in `proofs/*.lean` for zero escape hatches
      (`sorry`, `admit`, `axiom`, `unsafe`, `implemented_by`, `native_decide`);
      paired with `lean` execution in `verify.sh` and GitHub Actions CI.
  Layer 2 — Lossless Algorithmic Information (MDL) Closure:
      Independently decodes every self-delimiting `.axc` binary certificate
      using a standalone pure-Python:
        * Mode 0x01: Dihedral D4 horizontal mirror quotient decoder
        * Mode 0x02: Cyclic Z_256 modular transposition shift decoder
        * Mode 0x03: Noether discrete XOR-parity conservation decoder
        * Mode 0x04: Binary Lambda Calculus (BLC) de Bruijn evaluator
        * Mode 0x05: Larsson-Moffat Re-Pair Straight-Line Grammar (SLP) expander
      and verifies BIT-FOR-BIT reconstruction (`decoded == raw`, SHA-256 match)
      AND strict compression (`cert_bits < raw_bits`).
  Layer 3 — Semantic, Galois Ontology, Causal AMC & Active Science Closure:
      Verifies symmetry MDL ledgers + zero noise false positives, symmetric
      Janzing-Schölkopf AMC arithmetic & swap antisymmetry + noise abstention,
      FCA Galois concept lattice closure monotonicity, active scientist
      epistemic surprise collapse & law compression, and non-LLM prediction.
  Layer 4 — Cryptographic Provenance & Tamper-Evidence Closure:
      Verifies `MANIFEST.sha256` against every file in the paper directory and
      checks `PROVENANCE.json` root digest binding.
"""

from __future__ import annotations

import hashlib
import json
import re
import struct
import sys
from pathlib import Path
from typing import Any


FORBIDDEN_LEAN_PATTERNS = [
    (r"\bsorry\b", "sorry"),
    (r"\badmit\b", "admit"),
    (r"(?m)^\s*axiom\s+", "axiom"),
    (r"\bunsafe\b", "unsafe"),
    (r"\bimplemented_by\b", "implemented_by"),
    (r"\bnative_decide\b", "native_decide"),
]


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


# =============================================================================
# Standalone Pure Binary Lambda Calculus (BLC) Parser & Evaluator (Mode 0x04)
# =============================================================================

def parse_blc_bits(bits: str) -> tuple[Any, int]:
    """Parse standard BLC prefix encoding: 00=Lam, 01=App, 1^k 0=Var(k)."""
    def parse_at(pos: int) -> tuple[Any, int]:
        if pos >= len(bits):
            raise ValueError("unexpected end of BLC bitstream")
        if bits[pos] == "0":
            if pos + 1 >= len(bits):
                raise ValueError("truncated BLC tag")
            if bits[pos + 1] == "0":
                body, nxt = parse_at(pos + 2)
                return ("lam", body), nxt
            f, p1 = parse_at(pos + 2)
            a, p2 = parse_at(p1)
            return ("app", f, a), p2
        k = 0
        while pos + k < len(bits) and bits[pos + k] == "1":
            k += 1
        if pos + k >= len(bits) or bits[pos + k] != "0":
            raise ValueError("unterminated BLC variable index")
        return ("var", k), pos + k + 1

    term, end = parse_at(0)
    if end != len(bits):
        raise ValueError(f"BLC bitstream has {len(bits) - end} trailing bits")
    return term, end


class Thunk:
    """Call-by-need lazy closure for fast exact Krivine BLC evaluation."""
    __slots__ = ("term", "env", "val")

    def __init__(self, term: Any, env: tuple[Thunk, ...]):
        self.term = term
        self.env = env
        self.val: Any = None


def whnf(term: Any, env: tuple[Thunk, ...], steps: list[int]) -> tuple[Any, tuple[Thunk, ...]]:
    """Exact call-by-need weak-head normal form reducer for 1-based de Bruijn BLC."""
    stack: list[Thunk] = []
    cur_t, cur_e = term, env
    while True:
        steps[0] += 1
        if steps[0] > 500_000:
            raise RuntimeError("BLC evaluation exceeded step budget")
        tag = cur_t[0]
        if tag == "app":
            stack.append(Thunk(cur_t[2], cur_e))
            cur_t = cur_t[1]
        elif tag == "lam":
            if not stack:
                return cur_t, cur_e
            arg = stack.pop()
            cur_e = (arg,) + cur_e
            cur_t = cur_t[1]
        elif tag == "var":
            idx = cur_t[1]
            if idx <= len(cur_e):
                th = cur_e[idx - 1]
                if th.val is None:
                    th.val = whnf(th.term, th.env, steps)
                cur_t, cur_e = th.val
            else:
                if not stack:
                    return ("free", idx - len(cur_e)), ()
                # Re-wrap neutral application of free sentinel
                res: Any = ("free", idx - len(cur_e))
                while stack:
                    res = ("napp", res, stack.pop())
                return res, ()
        elif tag in ("free", "napp"):
            res = cur_t
            while stack:
                res = ("napp", res, stack.pop())
            return res, ()
        else:
            raise ValueError(f"unknown BLC node {tag!r}")


_SCOTT_TRUE = ("lam", ("lam", ("var", 2)))
_SCOTT_FALSE = ("lam", ("lam", ("var", 1)))
_SCOTT_NIL = ("lam", ("lam", ("var", 1)))


def encode_scott_list(items: list[Any]) -> Any:
    acc = _SCOTT_NIL
    for item in reversed(items):
        # \c.\n. c item acc  (item & acc are closed => no shift needed!)
        acc = ("lam", ("lam", ("app", ("app", ("var", 2), item), acc)))
    return acc


def encode_byte_scott(b: int) -> Any:
    bits = [_SCOTT_TRUE if ((b >> (7 - i)) & 1) else _SCOTT_FALSE for i in range(8)]
    return encode_scott_list(bits)


def decode_scott_bool(th: Thunk, steps: list[int]) -> int:
    head, henv = whnf(th.term, th.env, steps)
    s_true = Thunk(("free", 1), ())
    s_false = Thunk(("free", 2), ())
    if head[0] != "lam":
        raise ValueError("expected Scott bool lambda")
    h2, e2 = whnf(head[1], (s_true,) + henv, steps)
    if h2[0] != "lam":
        raise ValueError("expected 2nd Scott bool lambda")
    out, _ = whnf(h2[1], (s_false,) + e2, steps)
    if out == ("free", 1):
        return 1
    if out == ("free", 2):
        return 0
    raise ValueError(f"unexpected Scott bool result {out!r}")


def decode_byte_scott(term: Any, env: tuple[Thunk, ...], steps: list[int]) -> int:
    bits: list[int] = []
    cur_t, cur_e = term, env
    # Cons sentinel `\h.\t. (free 3) h t` and Nil sentinel `free 4`
    cons_probe = Thunk(("lam", ("lam", ("app", ("app", ("free", 3), ("var", 2)), ("var", 1)))), ())
    nil_probe = Thunk(("free", 4), ())
    for _ in range(16):
        head, henv = whnf(cur_t, cur_e, steps)
        if head[0] != "lam":
            raise ValueError(f"expected Scott list lambda, got {head!r}")
        h2, e2 = whnf(head[1], (cons_probe,) + henv, steps)
        if h2[0] != "lam":
            raise ValueError(f"expected 2nd Scott list lambda, got {h2!r}")
        out, _ = whnf(h2[1], (nil_probe,) + e2, steps)
        if out == ("free", 4):
            break
        if out[0] == "napp" and out[1][0] == "napp" and out[1][1] == ("free", 3):
            hd_th = out[1][2]
            tl_th = out[2]
            bits.append(decode_scott_bool(hd_th, steps))
            cur_t, cur_e = tl_th.term, tl_th.env
        else:
            raise ValueError(f"malformed Scott list probe {out!r}")
    if len(bits) != 8:
        raise ValueError(f"expected 8 bits from BLC byte predictor, got {len(bits)}")
    val = 0
    for b in bits:
        val = (val << 1) | b
    return val


# =============================================================================
# Standalone Self-Delimiting `.axc` Lossless Decoders (Modes 0x01 .. 0x05)
# =============================================================================

def decode_axc(data: bytes) -> bytes:
    if not data:
        raise ValueError("empty .axc certificate")
    mode = data[0]

    if mode == 1:
        # Mode 0x01: Dihedral D4 horizontal mirror quotient
        _, width, height, flags = struct.unpack_from(">BBBB", data, 0)
        if flags != 0:
            raise ValueError(f"unsupported D4 flags {flags}")
        half_w = (width + 1) // 2
        payload = data[4:]
        if len(payload) != height * half_w:
            raise ValueError("D4 payload size mismatch")
        out = bytearray()
        for r in range(height):
            left = payload[r * half_w : (r + 1) * half_w]
            out.extend(left)
            mirror_src = left[:-1] if (width % 2 == 1) else left
            out.extend(reversed(mirror_src))
        return bytes(out)

    if mode == 2:
        # Mode 0x02: Cyclic Z_256 modular transposition shift
        _, lag, delta, total_len = struct.unpack_from(">BBBH", data, 0)
        seed = data[5:]
        if len(seed) != lag:
            raise ValueError("Z_256 seed length mismatch")
        out = bytearray(seed)
        for i in range(lag, total_len):
            out.append((out[i - lag] + delta) & 0xFF)
        return bytes(out[:total_len])

    if mode == 3:
        # Mode 0x03: Noether discrete XOR-parity conservation
        _, window, inv, blocks = struct.unpack_from(">BBBB", data, 0)
        payload = data[4:]
        if len(payload) != blocks * (window - 1):
            raise ValueError("Noether payload size mismatch")
        out = bytearray()
        stride = window - 1
        for k in range(blocks):
            chunk = payload[k * stride : (k + 1) * stride]
            acc = inv
            for b in chunk:
                out.append(b)
                acc ^= b
            out.append(acc)
        return bytes(out)

    if mode == 4:
        # Mode 0x04: Pure Binary Lambda Calculus recurrence program
        _, total_len, seed_len, prog_bits = struct.unpack_from(">BHBH", data, 0)
        seed = data[6 : 6 + seed_len]
        prog_bytes = data[6 + seed_len :]
        bitstr = "".join(f"{b:08b}" for b in prog_bytes)[:prog_bits]
        prog_term, _ = parse_blc_bits(bitstr)
        out = bytearray(seed)
        steps = [0]
        for k in range(seed_len, total_len):
            # Causal dyadic lags [C_{k-1}, C_{k-2}, C_{k-4}, ...] (most recent first)
            lags = []
            d = 1
            while d <= k:
                lags.append(encode_byte_scott(out[k - d]))
                d *= 2
            row_term = encode_scott_list(lags)
            pred_byte = decode_byte_scott(("app", prog_term, row_term), (), steps)
            out.append(pred_byte)
        return bytes(out)

    if mode == 5:
        # Mode 0x05: Lossless Larsson-Moffat Re-Pair SLP grammar
        _, num_rules, seq_len, slp_bits = struct.unpack_from(">BHHI", data, 0)
        packed = data[9:]
        bit_pos = 0

        def read_bits(width: int) -> int:
            nonlocal bit_pos
            val = 0
            for _ in range(width):
                byte_idx = bit_pos >> 3
                shift = 7 - (bit_pos & 7)
                val = (val << 1) | ((packed[byte_idx] >> shift) & 1)
                bit_pos += 1
            return val

        rules: list[tuple[int, int]] = []
        for r_idx in range(num_rules):
            w = (256 + r_idx - 1).bit_length()
            l = read_bits(w)
            r = read_bits(w)
            if l >= 256 + r_idx or r >= 256 + r_idx:
                raise ValueError("cyclic/out-of-range Re-Pair rule")
            rules.append((l, r))

        sym_w = (256 + num_rules - 1).bit_length()
        seq = [read_bits(sym_w) for _ in range(seq_len)]
        if bit_pos != slp_bits:
            raise ValueError(f"Re-Pair bitstream length mismatch: {bit_pos} != {slp_bits}")

        memo: dict[int, bytes] = {}

        def expand(sym: int) -> bytes:
            if sym < 256:
                return bytes([sym])
            if sym not in memo:
                l, r = rules[sym - 256]
                memo[sym] = expand(l) + expand(r)
            return memo[sym]

        out = bytearray()
        for sym in seq:
            out.extend(expand(sym))
        return bytes(out)

    raise ValueError(f"unknown .axc mode 0x{mode:02x}")


# =============================================================================
# 4-Layer Paper Closure Verification
# =============================================================================

def verify_paper(paper_dir: Path) -> dict[str, Any]:
    print(f"=== Verifying 4-Layer Closure: {paper_dir.name} ===")

    # -------------------------------------------------------------------------
    # Layer 4: Cryptographic Manifest & Provenance Chain Integrity
    # -------------------------------------------------------------------------
    manifest_path = paper_dir / "MANIFEST.sha256"
    prov_path = paper_dir / "PROVENANCE.json"
    assert manifest_path.is_file(), f"missing {manifest_path}"
    assert prov_path.is_file(), f"missing {prov_path}"

    manifest_entries: dict[str, str] = {}
    for line in manifest_path.read_text().splitlines():
        line = line.strip()
        if not line:
            continue
        digest, rel = line.split(None, 1)
        rel = rel.lstrip("*")
        target = paper_dir / rel
        assert target.is_file(), f"manifest references missing file: {rel}"
        actual = sha256_file(target)
        assert actual == digest, f"SHA-256 mismatch on {rel}: expected {digest}, got {actual}"
        manifest_entries[rel] = digest

    # Ensure no unmanifested files exist inside the paper bundle
    for sub in (
        "PAPER.tex",
        "PAPER.md",
        "references.bib",
        "lakefile.toml",
        "lean-toolchain",
        "ro-crate-metadata.json",
        "proofs",
        "figures",
        "artifacts",
        "evidence",
    ):
        p = paper_dir / sub
        if p.is_file():
            assert sub in manifest_entries, f"unmanifested file: {sub}"
        elif p.is_dir():
            for child in sorted(p.rglob("*")):
                if child.is_file():
                    rel = child.relative_to(paper_dir).as_posix()
                    assert rel in manifest_entries, f"unmanifested file: {rel}"

    prov = json.loads(prov_path.read_text())
    assert prov["manifest_sha256"] == sha256_file(manifest_path), (
        "PROVENANCE.json manifest_sha256 does not match MANIFEST.sha256!"
    )
    print(f"  [Layer 4 ✓] Cryptographic manifest verified ({len(manifest_entries)} files, root={prov['manifest_sha256'][:16]}...)")

    # -------------------------------------------------------------------------
    # Layer 1: Formal Deductive Closure & 1-to-1 Lean 4 Blueprint Audit
    # -------------------------------------------------------------------------
    lean_files = sorted((paper_dir / "proofs").glob("*.lean"))
    assert lean_files, "paper must contain at least one Lean 4 proof file"
    total_theorems = 0
    declared_by_file: dict[str, set[str]] = {}
    all_declared_theorems: set[str] = set()
    for lf in lean_files:
        src = lf.read_text()
        code_only = re.sub(r"/-.*?-/", "", src, flags=re.DOTALL)
        code_only = re.sub(r"--[^\n]*", "", code_only)
        for pat, label in FORBIDDEN_LEAN_PATTERNS:
            assert not re.search(pat, code_only), f"forbidden Lean escape hatch `{label}` in {lf.name}"
        ns_stack: list[str] = []
        file_thms: set[str] = set()
        for line in code_only.splitlines():
            t = line.strip()
            m_ns = re.match(r"^namespace\s+([A-Za-z0-9_.']+)", t)
            if m_ns:
                ns_stack.append(m_ns.group(1))
                continue
            m_end = re.match(r"^end\s+([A-Za-z0-9_.']+)", t)
            if m_end and ns_stack and ns_stack[-1] == m_end.group(1):
                ns_stack.pop()
                continue
            m_thm = re.match(r"^theorem\s+([A-Za-z0-9_']+)", t)
            if m_thm:
                name = m_thm.group(1)
                qual = f"{'.'.join(ns_stack)}.{name}" if ns_stack else name
                file_thms.add(name)
                file_thms.add(qual)
                all_declared_theorems.add(name)
                all_declared_theorems.add(qual)
                total_theorems += 1
        assert file_thms, f"no theorems found in {lf.name}"
        declared_by_file[f"proofs/{lf.name}"] = file_thms

    # Blueprint 1-to-1 cross-check: PAPER.tex \lean{...} + evidence/blueprint.json <-> proofs/*.lean
    bp_path = paper_dir / "evidence" / "blueprint.json"
    tex_path = paper_dir / "PAPER.tex"
    bp_verified = 0
    if bp_path.is_file():
        bp = json.loads(bp_path.read_text())
        assert bp.get("schema") == "axiom-research/lean4-blueprint/v1"
        assert bp.get("nodes"), "blueprint.json must list formal nodes"
        for node in bp["nodes"]:
            decl = node.get("lean_decl", "")
            lfile = node.get("lean_file", "")
            if decl:
                assert lfile in declared_by_file, f"blueprint references missing Lean file {lfile}"
                assert decl in declared_by_file[lfile], (
                    f"blueprint declaration `{decl}` not found in `{lfile}`!"
                )
                bp_verified += 1
    if tex_path.is_file():
        tex_src = tex_path.read_text()
        assert "\\documentclass" in tex_src and "\\begin{abstract}" in tex_src
        assert "\\bibliography{references}" in tex_src
        assert "/Users/" not in tex_src and "/home/" not in tex_src, "local path leak in PAPER.tex!"
        assert (paper_dir / "references.bib").is_file(), "missing references.bib"
        assert (paper_dir / "lakefile.toml").is_file(), "missing lakefile.toml"
        assert (paper_dir / "lean-toolchain").is_file(), "missing lean-toolchain"
        for m in re.finditer(r"\\lean\{([^}]+)\}", tex_src):
            raw_list = m.group(1).replace("\\_", "_")
            for decl in [d.strip() for d in raw_list.split(",") if d.strip()]:
                if decl.startswith("#"):
                    continue  # macro definition `\newcommand{\lean}[1]{... #1}`
                assert decl in all_declared_theorems, (
                    f"PAPER.tex \\lean{{{decl}}} does not resolve to any kernel-verified Lean 4 theorem!"
                )
    print(
        f"  [Layer 1 ✓] Formal Lean 4 static + Blueprint audit passed "
        f"({len(lean_files)} files, {total_theorems} theorems, {bp_verified} Blueprint 1-to-1 bindings, 0 sorry/axiom/unsafe)"
    )

    # -------------------------------------------------------------------------
    # Layer 2: Lossless Algorithmic Information (MDL) Bit-Exact Reconstruction
    # -------------------------------------------------------------------------
    certs_path = paper_dir / "evidence" / "mdl_certificates.json"
    certs = json.loads(certs_path.read_text())
    assert certs, "mdl_certificates.json must be non-empty"
    for c in certs:
        raw_path = paper_dir / c["raw_file"]
        cert_path = paper_dir / c["cert_file"]
        raw_bytes = raw_path.read_bytes()
        cert_bytes = cert_path.read_bytes()
        assert sha256_bytes(raw_bytes) == c["raw_sha256"], f"raw hash mismatch on {c['name']}"
        assert sha256_bytes(cert_bytes) == c["cert_sha256"], f"cert hash mismatch on {c['name']}"
        assert len(raw_bytes) * 8 == c["raw_bits"]
        assert len(cert_bytes) * 8 == c["cert_bits"]
        assert c["cert_bits"] < c["raw_bits"], f"certificate {c['name']} failed strict MDL compression!"
        decoded = decode_axc(cert_bytes)
        assert decoded == raw_bytes, f"BIT-EXACT RECONSTRUCTION FAILED on {c['name']}!"
    print(f"  [Layer 2 ✓] Lossless bit-exact reconstruction verified ({len(certs)}/{len(certs)} baseline certificates: D4, Z_256, Noether, pure BLC, Re-Pair SLP)")

    live_certs_path = paper_dir / "evidence" / "live_mdl_certificates.json"
    if live_certs_path.is_file():
        live_certs = json.loads(live_certs_path.read_text())
        assert live_certs, "live_mdl_certificates.json must be non-empty when present"
        for c in live_certs:
            raw_path = paper_dir / c["raw_file"]
            cert_path = paper_dir / c["cert_file"]
            raw_bytes = raw_path.read_bytes()
            cert_bytes = cert_path.read_bytes()
            assert sha256_bytes(raw_bytes) == c["raw_sha256"], f"live raw hash mismatch on {c['name']}"
            assert sha256_bytes(cert_bytes) == c["cert_sha256"], f"live cert hash mismatch on {c['name']}"
            assert len(raw_bytes) * 8 == c["raw_bits"]
            assert len(cert_bytes) * 8 == c["cert_bits"]
            assert c["cert_bits"] < c["raw_bits"], f"live certificate {c['name']} failed strict MDL compression!"
            decoded = decode_axc(cert_bytes)
            assert decoded == raw_bytes, f"LIVE BIT-EXACT RECONSTRUCTION FAILED on {c['name']}!"
        print(
            f"  [Layer 2B ✓] Live real-world bit-exact reconstruction verified "
            f"({len(live_certs)}/{len(live_certs)} milestone domain .axc certificates!)"
        )

    # -------------------------------------------------------------------------
    # Layer 3: Semantic, Galois Ontology, Symmetry, Causal AMC & Active Science
    # -------------------------------------------------------------------------
    ev = paper_dir / "evidence"

    # 3a. Symmetry + honest white-noise abstention
    sym_m = json.loads((ev / "symmetry_mirror16.json").read_text())
    sym_mel = json.loads((ev / "symmetry_melody.json").read_text())
    sym_n = json.loads((ev / "symmetry_noether.json").read_text())
    sym_noise = json.loads((ev / "symmetry_noise.json").read_text())
    assert sym_m["best_gain_bits"] > 500
    assert sym_mel["best_gain_bits"] > 500
    assert sym_n["best_gain_bits"] > 200
    assert sym_noise["findings"] == [] and sym_noise["best_gain_bits"] == 0, "white noise must abstain!"

    # 3b. Janzing-Schölkopf Algorithmic Causal Direction: exact arithmetic + swap antisymmetry + noise abstention
    c_xy = json.loads((ev / "causal_xy.json").read_text())
    c_yx = json.loads((ev / "causal_yx.json").read_text())
    c_noise = json.loads((ev / "causal_noise.json").read_text())
    for rep in (c_xy, c_yx, c_noise):
        assert rep["forward_total"] == rep["k_x"] + rep["k_y_given_x"]
        assert rep["reverse_total"] == rep["k_y"] + rep["k_x_given_y"]
        assert rep["margin_bits"] == rep["reverse_total"] - rep["forward_total"]
    assert c_xy["direction"] == "X->Y" and c_xy["margin_bits"] > 200
    assert c_yx["direction"] == "Y->X" and c_yx["margin_bits"] < -200
    assert c_noise["direction"] == "indeterminate", "independent random streams must abstain!"

    # 3c. FCA Galois Concept Lattice closure monotonicity (exact subset duality!)
    ont = json.loads((ev / "ontology.json").read_text())
    assert ont["library_size"] >= 40 and ont["total_theories"] >= 100_000
    concepts = {c["id"]: c for c in ont["concepts"]}
    assert concepts, "ontology must contain closed formal concepts"
    edge_count = 0
    for c in ont["concepts"]:
        c_ext = set(c["extent"])
        c_int = set(c["intent"])
        for pid in c["parents"]:
            parent = concepts[pid]
            p_ext = set(parent["extent"])
            p_int = set(parent["intent"])
            # Exact Galois order-reversing duality across every Hasse edge:
            assert c_ext.issubset(p_ext) and len(c_ext) < len(p_ext), (
                f"Galois extent strict-subset monotonicity violated: {pid} -> {c['id']}"
            )
            assert p_int.issubset(c_int) and len(p_int) < len(c_int), (
                f"Galois intent strict-superset monotonicity violated: {pid} -> {c['id']}"
            )
            edge_count += 1
    assert edge_count > 0, "ontology Hasse diagram must contain covering edges"
    mmd_text = (ev / "ontology.mmd").read_text()
    assert mmd_text.startswith("flowchart TD") and "-->" in mmd_text

    # 3d. Closed-loop autonomous active scientist
    sci_bit = json.loads((ev / "scientist_bitwise.json").read_text())
    sci_lk = json.loads((ev / "scientist_lockkey.json").read_text())
    assert sci_bit["late_mean_surprise_bits"] < sci_bit["early_mean_surprise_bits"]
    assert sci_bit["discovered_law"] is not None and sci_bit["discovered_law"]["gain_bits"] > 50
    assert sci_lk["late_mean_surprise_bits"] < sci_lk["early_mean_surprise_bits"]
    assert sci_lk["late_mean_reward"] >= 6.0, "Lock-and-Key must escape myopic 2.0 trap!"

    # 3e. Non-LLM Grammar-CTS multi-byte prediction
    pred = json.loads((ev / "predict_lean4.json").read_text())
    assert pred["predicted_hex"] == "792073696d70"  # exact ASCII "y simp"
    assert pred["mean_entropy_bits"] < 0.1

    # 3f. Resource-Bounded Gödel Machine Pareto-dominance gate
    godel = json.loads((ev / "godel_policy.json").read_text())
    if godel["accepted"]:
        inc = godel["incumbent"]
        best = godel["best_candidate"]
        assert best["saved_bits"] > inc["saved_bits"], "Gödel gate requires strict holdout bit gain!"
        assert best["bits_per_million_steps"] >= inc["bits_per_million_steps"], (
            "Gödel gate requires non-regressing bits/Mstep efficiency!"
        )

    # 3g. Vector Figures & FAIR RO-Crate 1.1 Academic Metadata Closure
    roc_path = paper_dir / "ro-crate-metadata.json"
    if roc_path.is_file():
        roc = json.loads(roc_path.read_text())
        assert roc.get("@context") == "https://w3id.org/ro/crate/1.1/context"
        graph_ids = {item.get("@id") for item in roc.get("@graph", [])}
        assert "ro-crate-metadata.json" in graph_ids and "./" in graph_ids
        assert "PAPER.tex" in graph_ids and "references.bib" in graph_ids
    for svg_name in ("galois_lattice.svg", "blueprint_graph.svg", "domain_compression.svg"):
        sp = paper_dir / "figures" / svg_name
        if sp.is_file():
            svg_txt = sp.read_text()
            assert svg_txt.startswith("<svg ") and "</svg>" in svg_txt, f"malformed SVG {svg_name}"

    emp_path = ev / "empirical_findings.json"
    if emp_path.is_file():
        emp = json.loads(emp_path.read_text())
        assert emp.get("schema") == "axiom-research/empirical-findings/v1"
        assert emp.get("distinct_domains", 0) >= 1 and emp.get("total_real_saved_bits", 0) > 0
        for cf in emp.get("causal_findings", []):
            assert cf["forward_total"] == cf["k_x"] + cf["k_y_given_x"]
            assert cf["reverse_total"] == cf["k_y"] + cf["k_x_given_y"]
            assert cf["margin_bits"] == cf["reverse_total"] - cf["forward_total"]

    # 3i. Output-Side Algorithmic Evolution & Autonomous Narrative Planner Audit
    ee_path = ev / "expression_evolution.json"
    if ee_path.is_file():
        ee = json.loads(ee_path.read_text())
        assert ee.get("schema") == "axiom-research/expression-evolution/v1"
        assert len(ee.get("planned_section_order", [])) >= 4, "must plan non-empty dynamic section order"
        clm = ee.get("corpus_language_model", {})
        assert clm.get("corpus_bytes_trained", 0) > 0, "corpus language model must train on real bytes"
        assert clm.get("min_round_trip_fidelity_x1000", 0) == 1000, (
            "all selected expression rules must achieve 1000/1000 lossless round-trip fidelity!"
        )
        rules = ee.get("selected_expression_rules", [])
        assert len(rules) >= 2, "must emit audited evolved expression rules"
        for rule in rules:
            assert rule["fidelity_x1000"] == 1000
        ign = ee.get("metacognitive_ignorance_frontier", {})
        assert "autonomous_agenda" in ign and "weak_domains" in ign

    # 3j. Unified Language-Science Closure & Emergent Concept Multiverse Audit
    lmv_path = ev / "language_multiverse.json"
    if lmv_path.is_file():
        lmv = json.loads(lmv_path.read_text())
        assert lmv.get("schema") == "axiom-research/language-multiverse/v1"
        by_src = lmv.get("episodes_by_source", {})
        assert sum(by_src.values()) == lmv.get("episodes_total", -1), (
            "dialogue episode provenance counts must conserve episodes_total!"
        )
        gr = lmv.get("grammar", {})
        assert gr.get("folding_depth", 0) >= 1, "unbounded ADIOS folding_depth must be >= 1"
        assert gr.get("induced_mdl_bits", 1) <= gr.get("raw_mdl_bits", 0), (
            "unsupervised ADIOS grammar must satisfy non-regressing MDL!"
        )
        mv = lmv.get("multiverse", {})
        assert mv.get("nodes", 0) >= 1 and mv.get("edges", -1) >= 0
        for br in lmv.get("emergent_scientific_bridges", []):
            assert br.get("hops", 0) >= 1 and br.get("bridge_mi_mb", 0) > 0
            assert len(br.get("path_keys", [])) == br["hops"] + 1, (
                "ConceptMultiverse bridge path_keys length must equal hops + 1!"
            )

    print(
        f"  [Layer 3 ✓] Semantic, Galois ({len(concepts)} concepts, {edge_count} Hasse edges), "
        f"Symmetry, Causal AMC (+{c_xy['margin_bits']}/-{abs(c_yx['margin_bits'])} bits, noise=indeterminate), "
        f"Active Scientist, Gödel Policy (+{godel['best_candidate']['saved_bits'] - godel['incumbent']['saved_bits']} holdout bits), "
        f"Grammar-CTS, Vector SVGs & FAIR RO-Crate verified!"
    )
    return prov


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    targets = [Path(p) for p in sys.argv[1:]] if len(sys.argv) > 1 else sorted((root / "papers").iterdir())
    papers = [p for p in targets if p.is_dir() and ((p / "PAPER.tex").is_file() or (p / "PAPER.md").is_file())]
    if not papers:
        print("No paper directories found to verify.", file=sys.stderr)
        return 1
    prev_prov: dict[str, Any] | None = None
    for p in papers:
        prov = verify_paper(p)
        if prev_prov is not None and len(sys.argv) == 1:
            assert prov.get("parent_paper_id") == prev_prov.get("paper_id"), (
                f"hash-chain parent_paper_id mismatch on {p.name}"
            )
            assert prov.get("parent_manifest_sha256") == prev_prov.get("manifest_sha256"), (
                f"hash-chain parent_manifest_sha256 mismatch on {p.name}!"
            )
        prev_prov = prov
    cff = root / "CITATION.cff"
    if cff.is_file():
        assert "cff-version:" in cff.read_text(), "malformed CITATION.cff"
    print(f"\nALL CLOSURE CHECKS PASSED FOR {len(papers)} PAPER(S) [ZERO-TRUST + HASH-CHAIN VERIFIED].")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
