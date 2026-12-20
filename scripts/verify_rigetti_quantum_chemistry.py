#!/usr/bin/env python3
"""
Standalone Offline Raw-Archive Replay, 33-Circuit Pure-NumPy Statevector STO-3G Hamiltonian
Verification, Spatial-Multiplexing Super-Circuit Unpacking Audit, Dual-Wave Molecular Energy &
Shot-Uncertainty Recomputation, Billing Audit & Strict Black-Box IP-Boundary Verifier for
`prometheus-rigetti-quantum-chemistry`
(Python 3 + numpy only; 0 Qiskit, 0 Braket SDK, 0 cloud credentials).
"""

from __future__ import annotations

import csv
import gzip
import hashlib
import json
import math
from pathlib import Path
import re
import time
from typing import Any, Dict, List, Tuple

import numpy as np

REPO_ROOT = Path(__file__).resolve().parent.parent

FORBIDDEN_SUBSTRINGS = (
    "candidate_origin",
    "chosen_origin",
    "committed_origin",
    "prometheus_routed",
    "active_qubits",
    "per_circuit_regions",
    "recommended_avoid_qubits",
    "recommended_avoid_couplers",
    "quarantined_fault_qubits",
    "localized_fault_qubits",
    "avoid_qubits",
    "avoid_couplers",
    "island_1_qubits",
    "island_2_qubits",
    "prom_qubits",
    "prometheus_multi_candidate_selector",
    "min_hops_to_algorithm",
    "spectator",
    "canary",
    "canaries",
    "essp",
    "gamma_coherence",
    "alpha_scission",
    "golden_lambda",
    "localoracle",
    "genesis_v5",
    "pinn",
    "vorticity",
    "vacuum_memory",
    "rg_asymptote",
    "flux_per_tick",
    "debt_rg",
    "alpha_limit",
    "alpha_fraction",
    "resource_cost_end",
    "betti_1",
    "euler_characteristic",
    "stagger",
    "bipartite",
    "checkerboard",
    "sublattice",
    "2-color",
    "two-color",
    "xy4",
    "xy-4",
    "half-interval",
    "half_interval",
    "dd_windows",
    "dd_x_pulses",
    "ibu_mem",
    "ibu_method",
    "ibu_iterations",
    "kronecker",
    "butterfly",
    "morozov",
    "trex",
    "twirl",
    "ddmode",
    "dd_mode",
    "standard_dd_strategy",
    "optimize1q",
    "fire_opal",
    "fire opal",
    "median_p01",
    "median_p10",
    "per_qubit_p01",
    "per_qubit_p10",
    "users\\willi",
    "users/willi",
)

FORBIDDEN_WORD_RE = re.compile(r"\b(ibu|p01|p10|r_exec)\b", re.IGNORECASE)


def _eval_qasm_angle(expr: str) -> float:
    s = expr.strip().replace("pi", str(math.pi))
    if not re.fullmatch(r"[0-9eE+\-*/(). ]+", s):
        raise ValueError(f"Unsupported angle expression: {expr}")
    return float(eval(s, {"__builtins__": {}}, {}))


def _apply_1q_gate(sv: np.ndarray, n_q: int, q: int, mat: np.ndarray) -> np.ndarray:
    t = sv.reshape((2,) * n_q)
    axis = n_q - 1 - q
    t = np.tensordot(mat, t, axes=([1], [axis]))
    t = np.moveaxis(t, 0, axis)
    return t.reshape(-1)


def _apply_cx_gate(sv: np.ndarray, n_q: int, ctrl: int, targ: int) -> np.ndarray:
    t = sv.reshape((2,) * n_q)
    c_ax = n_q - 1 - ctrl
    t_ax = n_q - 1 - targ
    idx_c1: List[Any] = [slice(None)] * n_q
    idx_c1[c_ax] = 1
    sub = t[tuple(idx_c1)]
    t_ax_sub = t_ax if t_ax < c_ax else t_ax - 1
    t = t.copy()
    t[tuple(idx_c1)] = np.flip(sub, axis=t_ax_sub)
    return t.reshape(-1)


def simulate_openqasm2_probs_dict(qasm_str: str) -> Tuple[int, Dict[str, float]]:
    n_q = 0
    lines = [ln.strip() for ln in qasm_str.splitlines() if ln.strip() and not ln.strip().startswith("//")]
    for ln in lines:
        m_q = re.match(r"qreg\s+q\[(\d+)\];", ln)
        if m_q:
            n_q = int(m_q.group(1))
            break
    if n_q <= 0:
        raise ValueError("Missing qreg declaration in OpenQASM 2.0 string.")

    sv = np.zeros(1 << n_q, dtype=np.complex128)
    sv[0] = 1.0 + 0.0j
    inv_s2 = 1.0 / math.sqrt(2.0)
    h_mat = np.array([[inv_s2, inv_s2], [inv_s2, -inv_s2]], dtype=np.complex128)
    x_mat = np.array([[0.0, 1.0], [1.0, 0.0]], dtype=np.complex128)
    sdg_mat = np.array([[1.0, 0.0], [0.0, -1.0j]], dtype=np.complex128)
    s_mat = np.array([[1.0, 0.0], [0.0, 1.0j]], dtype=np.complex128)
    sx_mat = 0.5 * np.array([[1.0 + 1.0j, 1.0 - 1.0j], [1.0 - 1.0j, 1.0 + 1.0j]], dtype=np.complex128)

    for ln in lines:
        if ln.startswith(("OPENQASM", "include", "qreg", "creg", "measure", "barrier")):
            continue
        m_cx = re.match(r"cx\s+q\[(\d+)\]\s*,\s*q\[(\d+)\];", ln)
        if m_cx:
            sv = _apply_cx_gate(sv, n_q, int(m_cx.group(1)), int(m_cx.group(2)))
            continue
        m_1q = re.match(r"([a-z0-9]+)(?:\(([^)]+)\))?\s+q\[(\d+)\];", ln)
        if not m_1q:
            raise ValueError(f"Unsupported OpenQASM 2.0 statement: {ln}")
        gname, param_s, q_s = m_1q.group(1), m_1q.group(2), int(m_1q.group(3))
        if gname == "h":
            sv = _apply_1q_gate(sv, n_q, q_s, h_mat)
        elif gname == "x":
            sv = _apply_1q_gate(sv, n_q, q_s, x_mat)
        elif gname == "sdg":
            sv = _apply_1q_gate(sv, n_q, q_s, sdg_mat)
        elif gname == "s":
            sv = _apply_1q_gate(sv, n_q, q_s, s_mat)
        elif gname == "sx":
            sv = _apply_1q_gate(sv, n_q, q_s, sx_mat)
        elif gname == "rz":
            th = _eval_qasm_angle(param_s)
            mat = np.array([[np.exp(-0.5j * th), 0.0], [0.0, np.exp(0.5j * th)]], dtype=np.complex128)
            sv = _apply_1q_gate(sv, n_q, q_s, mat)
        elif gname == "rx":
            th = _eval_qasm_angle(param_s)
            c, s = math.cos(0.5 * th), -1j * math.sin(0.5 * th)
            mat = np.array([[c, s], [s, c]], dtype=np.complex128)
            sv = _apply_1q_gate(sv, n_q, q_s, mat)
        elif gname == "ry":
            th = _eval_qasm_angle(param_s)
            c, s = math.cos(0.5 * th), math.sin(0.5 * th)
            mat = np.array([[c, -s], [s, c]], dtype=np.complex128)
            sv = _apply_1q_gate(sv, n_q, q_s, mat)
        else:
            raise ValueError(f"Unsupported 1Q gate: {gname}")

    probs = np.abs(sv) ** 2
    probs /= float(np.sum(probs))
    return n_q, {format(i, f"0{n_q}b"): float(p) for i, p in enumerate(probs) if float(p) > 1e-15}


def _is_valid_spin_sector(bs: str, m_spatial: int, n_alpha: int, n_beta: int) -> bool:
    # Jordan-Wigner block-spin convention (`q[0..M-1]` alpha = rightmost M bits, `q[M..2M-1]` beta = leftmost M bits)
    beta_bits = bs[:m_spatial]
    alpha_bits = bs[m_spatial:]
    return (alpha_bits.count("1") == n_alpha) and (beta_bits.count("1") == n_beta)


def eval_qwc_group_counts(
    counts: Dict[str, int],
    terms: List[List[Any]],
    n_qubits: int,
    postselect: bool,
    n_alpha: int,
    n_beta: int,
) -> Tuple[float, float, float]:
    raw_tot = sum(int(v) for v in counts.values() if int(v) > 0)
    m_sp = n_qubits // 2
    filt: List[Tuple[str, int]] = []
    val_shots = 0
    for b_r, c_r in counts.items():
        c = int(c_r)
        if c <= 0:
            continue
        bs = str(b_r).zfill(n_qubits)[-n_qubits:]
        ok = _is_valid_spin_sector(bs, m_sp, n_alpha, n_beta)
        if ok:
            val_shots += c
        if not postselect or ok:
            filt.append((bs, c))
    ret = val_shots / float(raw_tot)
    eff = sum(c for _, c in filt)
    if eff <= 0:
        filt = [(str(k).zfill(n_qubits)[-n_qubits:], int(v)) for k, v in counts.items() if int(v) > 0]
        eff = raw_tot

    act_terms = [([i for i, ch in enumerate(str(pl)) if ch != "I"], float(cf)) for pl, cf in terms]
    sg, sg2 = 0.0, 0.0
    for bs, c in filt:
        gv = 0.0
        for pos, cf in act_terms:
            par = 0
            for idx in pos:
                if bs[idx] == "1":
                    par ^= 1
            gv += (-cf if par else cf)
        sg += c * gv
        sg2 += c * (gv * gv)
    mg = sg / float(eff)
    var_m = (max(0.0, (sg2 - eff * mg * mg) / float(eff - 1)) / float(eff)) if eff > 1 else 0.0
    return mg, var_m, ret


def unpack_supercircuit_histograms(super_hists: List[Dict[str, int]], slices: List[List[List[int]]]) -> List[Dict[str, int]]:
    out: List[Dict[str, int]] = []
    for h_s, sl_list in zip(super_hists, slices):
        tot_w = sum(int(s[1]) for s in sl_list)
        for cl_off, n_cl in sl_list:
            sub_h: Dict[str, int] = {}
            # Qiskit big-endian bitstring: `c[cl_off .. cl_off + n_cl - 1]` occupies `[tot_w - cl_off - n_cl : tot_w - cl_off]`
            hi = tot_w - int(cl_off)
            lo = hi - int(n_cl)
            for bs_raw, cnt in h_s.items():
                bs = str(bs_raw).zfill(tot_w)[-tot_w:]
                sub_bs = bs[lo:hi]
                sub_h[sub_bs] = sub_h.get(sub_bs, 0) + int(cnt)
            out.append(sub_h)
    return out


def main() -> None:
    t0 = time.perf_counter()

    manifest = json.loads((REPO_ROOT / "REPO_SHA256_MANIFEST.json").read_text(encoding="utf-8"))
    for rel_p, exp_sha in manifest["files"].items():
        fp = REPO_ROOT / rel_p
        assert fp.is_file(), f"Missing tracked file: {rel_p}"
        act_sha = hashlib.sha256(fp.read_bytes()).hexdigest()
        assert act_sha == exp_sha, f"SHA-256 mismatch on {rel_p}: {act_sha} != {exp_sha}"
        if not rel_p.endswith((".png", ".gz", "verify_rigetti_quantum_chemistry.py")):
            txt = fp.read_text(encoding="utf-8")
            assert "\u2014" not in txt and "\u2013" not in txt, f"Em/en-dash found in {rel_p}"
            if rel_p.endswith(".md"):
                assert "$" not in txt, f"Raw '$' symbol found in markdown file {rel_p}"
            low = txt.lower()
            for bad in FORBIDDEN_SUBSTRINGS:
                assert bad not in low, f"Forbidden IP token '{bad}' found in {rel_p}"
            m_fw = FORBIDDEN_WORD_RE.search(txt)
            assert m_fw is None, f"Forbidden IP word '{m_fw.group(0)}' found in {rel_p}"

    # 1. Pure-NumPy statevector simulation of all 33 logical QWC circuits & 5 STO-3G ideal energies
    suite_doc = json.loads((REPO_ROOT / "data" / "LOGICAL_CHEMISTRY_SUITE.json").read_text(encoding="utf-8"))
    assert len(suite_doc["logical_circuits"]) == 33
    ideal_probs_33: List[Dict[str, float]] = []
    for c_obj in suite_doc["logical_circuits"]:
        q_txt = c_obj["openqasm2"]
        assert hashlib.sha256(q_txt.encode("utf-8")).hexdigest() == c_obj["qasm_sha256"]
        _, p_dict = simulate_openqasm2_probs_dict(q_txt)
        ideal_probs_33.append(p_dict)

    models = suite_doc["molecular_models"]
    assert len(models) == 5
    for m in models:
        e_id = float(m["identity_constant_ha"])
        for g in m["groups"]:
            p_d = ideal_probs_33[int(g["circuit_index"])]
            for p_lbl, coeff in g["terms"]:
                pos = [i for i, ch in enumerate(str(p_lbl)) if ch != "I"]
                exp_v = 0.0
                for bs, pv in p_d.items():
                    par = 0
                    for idx in pos:
                        if bs[idx] == "1":
                            par ^= 1
                    exp_v += (-pv if par else pv)
                e_id += float(coeff) * exp_v
        assert abs(e_id - float(m["e_ideal_measured_ha"])) < 2e-5, (
            f"Ideal Hamiltonian energy mismatch on {m['molecule_id']}: {e_id} vs {m['e_ideal_measured_ha']}"
        )

    # 2. Verify all 9 AWS Braket ProgramSet stream archives & CSV/JSON ledgers
    ledger = json.loads((REPO_ROOT / "data" / "ALL_9_RIGETTI_CHEMISTRY_TASKS_LEDGER.json").read_text(encoding="utf-8"))
    csv_rows = list(csv.DictReader((REPO_ROOT / "data" / "ALL_9_RIGETTI_CHEMISTRY_TASKS_LEDGER.csv").open("r", encoding="utf-8")))
    assert len(ledger["records"]) == len(csv_rows) == 9
    csv_by_arn = {r["hardware_task_arn"]: r for r in csv_rows}

    cal_raw = (REPO_ROOT / ledger["calibrated_energies_relpath"]).read_bytes()
    assert hashlib.sha256(cal_raw).hexdigest() == ledger["calibrated_energies_sha256"]
    cal_txt = gzip.decompress(cal_raw).decode("utf-8")
    for bad in FORBIDDEN_SUBSTRINGS:
        assert bad not in cal_txt.lower()
    assert FORBIDDEN_WORD_RE.search(cal_txt) is None
    cal_doc = json.loads(cal_txt)

    seen_arns = set()
    tot_execs, tot_shots, tot_usd = 0, 0, 0.0
    streams_by_arn: Dict[str, Dict[str, Any]] = {}

    for rec in ledger["records"]:
        arn = rec["task_arn"]
        assert arn not in seen_arns
        seen_arns.add(arn)
        gz_b = (REPO_ROOT / rec["stream_archive_relpath"]).read_bytes()
        assert hashlib.sha256(gz_b).hexdigest() == rec["stream_archive_sha256"]
        d_txt = gzip.decompress(gz_b).decode("utf-8")
        for bad in FORBIDDEN_SUBSTRINGS:
            assert bad not in d_txt.lower(), f"Forbidden token '{bad}' in {rec['stream_archive_relpath']}"
        assert FORBIDDEN_WORD_RE.search(d_txt) is None

        st = json.loads(d_txt)
        assert st["task_arn"] == arn
        assert len(st["pub_bitstrings"]) == len(st["pub_histograms"]) == int(rec["physical_executables"])
        t_sh = 0
        for b_list, h_d in zip(st["pub_bitstrings"], st["pub_histograms"]):
            assert len(b_list) == int(rec["shots_per_executable"])
            rb: Dict[str, int] = {}
            for bs in b_list:
                rb[bs] = rb.get(bs, 0) + 1
            assert rb == h_d, f"Bitstring vs histogram mismatch in {arn}"
            t_sh += len(b_list)
        assert t_sh == int(rec["physical_shots"])
        exp_usd = round(0.30 + t_sh * 0.000425, 4)
        assert abs(exp_usd - float(rec["settled_usd"])) < 1e-6

        cr = csv_by_arn[arn]
        assert int(cr["physical_executables"]) == int(rec["physical_executables"])
        assert int(cr["physical_shots"]) == t_sh
        assert abs(float(cr["settled_usd"]) - exp_usd) < 1e-6

        tot_execs += int(rec["physical_executables"])
        tot_shots += t_sh
        tot_usd += exp_usd
        streams_by_arn[arn] = st

    assert tot_execs == 326
    assert tot_shots == 119808
    assert abs(tot_usd - 53.6184) < 1e-6

    # 3. Recompute all 20 molecule-arm dual-wave energies, SEs, and Z-sector retentions from raw bitstrings
    checked_cells = 0
    for ak, aobj in ledger["arms"].items():
        fpc = int(aobj["frames_per_supercircuit"])
        slices = aobj["supercircuit_clbit_slices"]
        n_sup = int(aobj["supercircuits_per_wave"])
        assert len(slices) == n_sup

        w_unpacked: Dict[str, List[Dict[str, int]]] = {}
        for wtag, arn_k in (("w1", "w1_task_arn"), ("w2", "w2_task_arn")):
            st = streams_by_arn[aobj[arn_k]]
            sup_h: List[Dict[str, int]] = []
            for si in range(n_sup):
                mg: Dict[str, int] = {}
                for fi in range(fpc):
                    for bs in st["pub_bitstrings"][si * fpc + fi]:
                        mg[bs] = mg.get(bs, 0) + 1
                sup_h.append(mg)
            u33 = unpack_supercircuit_histograms(sup_h, slices)
            assert len(u33) == 33
            w_unpacked[wtag] = u33

        comb_33 = []
        for i in range(33):
            mc = dict(w_unpacked["w1"][i])
            for k, v in w_unpacked["w2"][i].items():
                mc[k] = mc.get(k, 0) + int(v)
            comb_33.append(mc)

        rep_mols = {m["molecule_id"]: m for m in aobj["molecular_evaluation"]["molecules"]}
        sym_errs = []
        raw_errs = []
        for m in models:
            mid = m["molecule_id"]
            nq = int(m["num_qubits"])
            na, nb = int(m["n_alpha"]), int(m["n_beta"])
            idc = float(m["identity_constant_ha"])
            tail = float(m.get("unmeasured_tail_offset_ha", 0.0))
            eprep = float(m["e_prep_full_ha"])

            es_cb, vs_cb, zret = idc, 0.0, 1.0
            er_cb = idc
            for g in m["groups"]:
                ci = int(g["circuit_index"])
                isz = bool(g.get("is_z_basis", False))
                gm_s, gv_s, r_s = eval_qwc_group_counts(comb_33[ci], g["terms"], nq, isz, na, nb)
                gm_r, _, _ = eval_qwc_group_counts(comb_33[ci], g["terms"], nq, False, na, nb)
                es_cb += gm_s
                vs_cb += gv_s
                er_cb += gm_r
                if isz:
                    zret = r_s

            err_s = abs((es_cb + tail) - eprep) * 1000.0
            se_s = math.sqrt(max(0.0, vs_cb)) * 1000.0
            err_r = abs((er_cb + tail) - eprep) * 1000.0
            rm = rep_mols[mid]
            assert abs(err_s - float(rm["exec_error_vs_prep_sym_mha"])) < 5e-3, f"Sym err mismatch {ak} {mid}"
            assert abs(se_s - float(rm["se_sym_mha"])) < 5e-3, f"Sym SE mismatch {ak} {mid}"
            assert abs(err_r - float(rm["exec_error_vs_prep_raw_mha"])) < 5e-3, f"Raw err mismatch {ak} {mid}"
            assert abs(zret * 100.0 - float(rm["z_symmetry_retention_pct"])) < 2e-2, f"Z-ret mismatch {ak} {mid}"
            sym_errs.append(err_s)
            raw_errs.append(err_r)
            checked_cells += 1

        assert abs(float(np.mean(sym_errs)) - float(aobj["molecular_evaluation"]["mean_exec_error_sym_mha"])) < 5e-3
        assert abs(float(np.median(sym_errs)) - float(aobj["median_exec_error_sym_mha"])) < 5e-3
        assert abs(float(np.mean(raw_errs)) - float(aobj["molecular_evaluation"]["mean_exec_error_raw_mha"])) < 5e-3
        assert len(cal_doc[ak]) == 5

    assert checked_cells == 20
    pk_usd = float(ledger["arms"]["prometheus_multiplexed_halo_packed"]["two_wave_settled_usd"])
    sab_usd = float(ledger["arms"]["qiskit_sabre_o3_unpacked"]["two_wave_settled_usd"])
    savings_pct = (1.0 - pk_usd / sab_usd) * 100.0
    assert abs(savings_pct - 58.1756) < 0.02

    dt_s = time.perf_counter() - t0
    print("VERIFIED OK: prometheus-rigetti-quantum-chemistry")
    print(f"  [PASS] SHA-256 Manifest & Black-Box Audit : {len(manifest['files'])} / {len(manifest['files'])} files verified (0 '$' in .md, 0 em/en-dashes, 0 IP leaks)")
    print("  [PASS] Raw Shot-Stream & Braket Billing   : 9 / 9 AWS Braket ProgramSet tasks, 326 executables, 119,808 shots, 53.6184 USD settled")
    print("  [PASS] Pure-NumPy STO-3G Statevectors     : 33 / 33 OpenQASM 2.0 QWC circuits & 5 / 5 exact Hamiltonian energies verified (< 2e-5 Ha)")
    print(f"  [PASS] Dual-Wave & Super-Circuit Unpacking: 20 / 20 molecule-arm energies, SEs, and Z-retentions recomputed; Packed spend = {pk_usd:.4f} USD (-{savings_pct:.2f}% vs. unpacked)")
    print(f"  [TIME] Offline Pure-NumPy Runtime         : {dt_s:.3f} s")


if __name__ == "__main__":
    main()
