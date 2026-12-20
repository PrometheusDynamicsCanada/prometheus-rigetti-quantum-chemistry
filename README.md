# Prometheus Rigetti Cepheus-1 Study: Buffered Spatial Multiplexing & Expectation-Regime Molecular Chemistry

*Empirical Evidence Repository #21 · `9` Live AWS Braket `ProgramSet` Tasks on `108Q` Rigetti `Cepheus-1-108Q` (`95` Operational Qubits) · `326` Compiled Verbatim Executables · `119,808` Chronological Shot Bitstrings · `53.6184 USD` Settled Promotional Credits (`0.00 USD` Cash) · [Portfolio Overview Hub](https://github.com/PrometheusDynamicsCanada/prometheus-quantum-overview) · [Detailed Technical Report](DETAILED_TECHNICAL_REPORT.md) · [Public Disclosure & IP Boundary](PUBLIC_DISCLOSURE.md)*

## 1. Executive Summary (`N = 9` Live AWS Braket `ProgramSet` Tasks, `326` Verbatim Executables, `119,808` Physical Shots, `53.6184 USD` Settled Credits)

Variational and active-space quantum chemistry workloads require evaluating dozens of qubit-wise commuting (`QWC`) Pauli-clique measurement circuits per molecular geometry. On per-shot billed cloud quantum processors such as Amazon Braket (`108Q` Rigetti `Cepheus-1-108Q`, billed at `0.30 USD` per task plus `0.000425 USD` per shot), naive single-circuit execution leaves over `90%` of the `95` operational qubits idle on every shot while accumulating multi-chiplet coherent phase drift and asymmetric readout bias across deep Jordan-Wigner parity ladders.

To evaluate **Prometheus Full-Lattice Halo-Buffered Spatial Multiplexing (`d_G >= 3`)** and **Prometheus Randomized Expectation-Regime Execution** against **Stock Qiskit SABRE O3 (`optimization_level=3`)** and **Stock Quantinuum TKET (`DefaultMappingPass` + `SynthesiseTket`)** across `5` exact STO-3G active-space configurations (`33` `QWC` Pauli-clique circuits spanning `4Q H2`, `6Q Frozen-Core LiH`, and `8Q Linear H4`), we executed `9` counterbalanced `#pragma braket verbatim` `ProgramSet` tasks on **`arn:aws:braket:us-west-1::device/qpu/rigetti/Cepheus-1-108Q`** immediately following its `2026-12-20T16:00:00Z` daily calibration (`1,024` combined logical shots per `QWC` group across forward Wave 1 and mirror-reversed Wave 2):
- **Pre-Execution `108Q` Characterization Task (`10 x 512 = 5,120` Shots, `5.70 s`, `2.4760 USD`):** `arn:aws:braket:us-west-1:893688540163:quantum-task/4d4e3849-982b-482a-9899-f693f487f8f7`
- **Stock Qiskit SABRE O3 Unpacked (`W1` + `W2`, `66 x 512 = 33,792` Shots, `14.9616 USD`):** `.../5f47d721-1380-4c4e-b5ef-64576f59fb72` and `.../9ab0b6ca-ad3e-46aa-84dd-3710c1393d3f`
- **Stock Quantinuum TKET Unpacked (`W1` + `W2`, `66 x 512 = 33,792` Shots, `14.9616 USD`):** `.../76f9dbf9-3b22-47e4-9c56-551659e79af2` and `.../79e70f1c-b237-4233-9eb1-fedbc8324fbc`
- **Prometheus Expectation Regime Unpacked (`W1` + `W2`, `132 x 256 = 33,792` Shots, `14.9616 USD`):** `.../3a526c38-76a3-4cce-be34-213334c8696e` and `.../594ac883-5ddf-43e5-b247-c7fd24cfded0`
- **Prometheus Multiplexed Halo-Packed (`d_G >= 3`, `W1` + `W2`, `52 x 256 = 13,312` Shots, `6.2576 USD`):** `.../2b932f8e-d914-4553-ba7c-ef1825651763` and `.../5b257377-f5bc-4e43-8c38-64454ec3744e`

### Principal Measured Outcomes (`5` STO-3G Molecular Geometries, `33` `QWC` Circuits x `2` Counterbalanced Waves)

1. **`-58.18%` Lower Steady-State AWS Braket Billed Spend (`2.39x` Cost Reduction) AND `-33.87%` Lower Mean Energy Error Simultaneously (`0` Extra SWAP `CZ` Gates):** By packing the `33` `QWC` circuits into `13` disjoint full-lattice halo-isolated super-circuits (`d_G >= 3` minimum graph distance, maintaining the exact `543`-gate minimum `CZ` count with **zero SWAP overhead** vs. unpacked routing and `-18.35%` fewer `CZ` gates than Stock TKET's `665`), **Prometheus Multiplexed Halo-Packed (`d_G >= 3`)** reduced two-wave AWS Braket spend from `14.9616 USD` (`33,792` physical shots) to **`6.2576 USD` (`13,312` physical shots; `-58.18%` steady-state, or `-41.63%` at `8.7336 USD` even when charging `100%` of the one-time `2.4760 USD` characterization screen to a single `2`-wave campaign)** while reducing symmetry-postselected active-space energy error from `304.710 mHa` *(mean)* / `87.322 mHa` *(median)* (`SABRE O3`) and `305.033 mHa` *(mean)* / `260.268 mHa` *(median)* (`TKET`) down to **`201.501 mHa` *(mean)* (`-33.87%`) / `66.606 mHa` *(median)* (`-23.72%` vs. SABRE O3; `-74.41%` vs. TKET)**.
2. **`5 / 5` (`100%`) Molecular Wins by Prometheus, Including `3 / 5` Outright `#1` Finishes by the `-58.18%`-Cost Multiplexed Arm:** Across all `5` STO-3G geometries, Prometheus outperformed both stock baselines on `5 / 5` (`100%`) of molecules. Notably, the **`-58.18%` lower-cost multiplexed arm** beat Stock Qiskit SABRE O3 on **`5 / 5` (`100%`)** of molecules (`38.444 vs. 86.068 mHa` on `H2 0.74 A`, `66.606 vs. 73.469 mHa` on `H2 1.50 A`, `62.280 vs. 87.322 mHa` on `LiH 1.595 A`, `571.743 vs. 917.716 mHa` on `H4 1.00 A`, and `268.434 vs. 358.977 mHa` on `H4 1.50 A`) and placed **#1 outright across all 4 arms** on `4Q H2 (0.74 A)`, `6Q Frozen-Core LiH (1.595 A)` (`4.18x` more accurate than TKET's `260.268 mHa`), and `8Q Stretched Linear H4 (1.50 A)`.
3. **`-38.84%` Lower Mean Energy Error at `100.0%` Matched Unpacked Spend (`Prometheus Expectation Regime Unpacked`):** At identical `14.9616 USD` two-wave spend (`33,792` shots, `543` `CZ` gates), **Prometheus Expectation Regime (Unpacked)** achieved **`186.360 mHa` *(mean)*** (`-38.84%` vs. SABRE O3; `-38.90%` vs. TKET), cutting `8Q Linear H4 (1.00 A)` error nearly in half (`461.456 mHa` vs. `917.716 mHa` SABRE O3 and `817.594 mHa` TKET) and achieving `0.370 mHa` inter-wave repeatability on `4Q H2 (1.50 A)`.
4. **`#1` Unpostselected Raw & Post-Measurement Calibrated Accuracy (`100%` Shots Retained):** Without spin-sector postselection, `Prometheus Multiplexed Halo-Packed` achieved the lowest unpostselected raw energy error (`519.549 mHa` *(mean)* / `276.756 mHa` *(median)* vs. `609.998` / `433.055 mHa` SABRE O3 and `658.213` / `649.950 mHa` TKET) and the lowest zero-extra-task post-measurement Pauli-calibrated error (**`490.157 mHa` *(mean)* / `241.703 mHa` *(median)***), with post-measurement calibration improving `19 / 20` (`95%`) of molecule-arm evaluations and `4 / 4` (`100%`) of cohort means.

![Live 108Q AWS Braket Rigetti Cepheus-1 Molecular Chemistry Spend and Accuracy Overview](assets/fig0_rigetti_chemistry_spend_and_accuracy.png)

### Table 1: Rigetti `Cepheus-1-108Q` Dual-Wave Molecular Chemistry Cohort Summary (`N = 9` AWS Braket `ProgramSet` Tasks, `326` Verbatim Executables, `119,808` Physical Shots, `53.6184 USD` Credits)

| Execution Arm (`5` STO-3G Geometries, `33` `QWC` Circuits x `2` Waves) | Super-Circuits / Wave (↓) | Physical Shots (`2` Waves) (↓) | Compiled `CZ` / Pass (↓) | Two-Wave Braket Spend `USD` (↓) | Steady-State Spend `% Delta` (↓) | Symmetry Energy Error vs. Prep `mHa` (↓) `*(mean / median)*` | Symmetry Error `% Delta` vs. Best Baseline (↓) | Total Error vs. Exact `FCI` `mHa` (↓) `*(mean)*` | Unpostselected Raw Error `mHa` (↓) `*(mean / median)*` | Post-Measurement Calibrated Error `mHa` (↓) `*(mean / median)*` | `Z`-Sector Particle Retention (↑) `*(mean)*` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Prometheus Multiplexed Halo-Packed (`d_G >= 3`)** | **`13`** | **`13,312`** | **`543`** | **`6.2576`** | **`-58.18%`** (`-41.63%` incl. screen) | `201.501` / **`66.606`** | `-33.87%` *(mean)* / **`-23.72%` *(median)*** | `208.842` | **`519.549`** / **`276.756`** | **`490.157`** / **`241.703`** | `53.54%` |
| **Prometheus Expectation Regime (Unpacked)** | `33` | `33,792` | **`543`** | `14.9616` | `0.00%` | **`186.360`** / `93.543` | **`-38.84%` *(mean)*** / `+7.12%` *(median)* | **`193.701`** | `521.249` / `351.874` | `491.799` / `322.399` | **`53.73%`** |
| **Qiskit SABRE O3 Stock (Unpacked)** | `33` | `33,792` | **`543`** | `14.9616` | `0.00%` | `304.710` / `87.322` | `0.00%` *(Reference Best Stock)* | `312.051` | `609.998` / `433.055` | `490.387` / `297.206` | `48.81%` |
| **Quantinuum TKET Stock (Unpacked)** | `33` | `33,792` | `665` | `14.9616` | `0.00%` | `305.033` / `260.268` | `+0.11%` *(mean)* / `+198.06%` *(median)* | `312.374` | `658.213` / `649.950` | `607.328` / `639.616` | `43.13%` |

---

## 2. Per-Molecule STO-3G Active-Space Energy Breakdown (`W1 + W2` Combined, `1,024` Logical Shots / `QWC` Circuit)

![Per-Molecule STO-3G Energy Error Across All 5 Geometries on 108Q Rigetti Cepheus-1](assets/fig1_per_molecule_rigetti_chemistry.png)

### Table 2: Symmetry-Postselected Active-Space Energy Error (`|E_meas - E_prep| +- SE`, `mHa`) & Spin-Sector Retention

| STO-3G Molecular Configuration | Qubits / `QWC` Groups | Exact `E_prep` (`Ha`) | Exact `E_FCI` (`Ha`) | Qiskit SABRE O3 `mHa` (↓) | Quantinuum TKET `mHa` (↓) | Prometheus Unpacked `mHa` (↓) | Prometheus Halo-Packed (`d_G >= 3`) `mHa` (↓) | Best Prometheus `% Delta` vs. Best Stock (↓) | `Z`-Sector Retention (`SABRE` / `TKET` / `Prom 1x` / `Prom Packed`) (↑) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`H2` Equilibrium (`0.74 A`)** | `4Q` / `5` | `-1.137284` | `-1.137284` | `86.068 +- 12.742` | `51.634 +- 9.824` | `40.550 +- 9.300` | **`38.444 +- 8.577`** | **`-25.55%`** (`-55.33%` vs. SABRE) | **`82.23%`** / `78.03%` / `75.59%` / `78.71%` |
| **`H2` Stretched (`1.50 A`)** | `4Q` / `5` | `-0.998149` | `-0.998149` | `73.469 +- 7.128` | `62.549 +- 6.926` | **`50.316 +- 6.862`** | `66.606 +- 7.255` | **`-19.56%`** (`-31.51%` vs. SABRE) | **`81.15%`** / `76.66%` / `77.05%` / `77.83%` |
| **`LiH` Frozen-Core (`1.595 A`)** | `6Q` / `13` | `-7.877185` | `-7.877185` | `87.322 +- 12.115` | `260.268 +- 19.875` | `93.543 +- 10.679` | **`62.280 +- 8.316`** | **`-28.68%`** (`-76.07%` vs. TKET) | `45.31%` / `29.30%` / `57.91%` / **`62.21%`** |
| **`Linear H4` (`1.00 A`)** | `8Q` / `5` | `-2.150987` | `-2.166387` | `917.716 +- 58.083` | `817.594 +- 55.770` | **`461.456 +- 40.311`** | `571.743 +- 47.899` | **`-43.56%`** (`-49.72%` vs. SABRE) | `17.38%` / `15.04%` / **`29.88%`** / `23.05%` |
| **`Linear H4` (`1.50 A`)** | `8Q` / `5` | `-1.974847` | `-1.996150` | `358.977 +- 27.070` | `333.120 +- 25.951` | `285.934 +- 22.790` | **`268.434 +- 22.563`** | **`-19.42%`** (`-25.22%` vs. SABRE) | `17.97%` / `16.60%` / **`28.22%`** / `25.88%` |

---

## 3. Standalone Offline Replay & Pure-`numpy` Statevector Chemistry Verifier

Reconstruct all `326` executable histograms from `119,808` raw chronological shot bitstrings across all `9` AWS Braket `ProgramSet` Task ARNs, simulate all `33` unrouted OpenQASM 2.0 `QWC` circuits in pure `numpy` to verify exact noiseless `E_ideal_measured_ha` across all `5` STO-3G Hamiltonians, unpack the `13` spatially multiplexed super-circuits back into `33` `QWC` distributions per wave, recompute all `20` molecule-arm dual-wave symmetry-postselected and unpostselected energies, covariance-aware shot standard errors, `Z`-sector retentions, post-measurement calibrated energies, and `53.6184 USD` AWS Braket billing with **zero cloud credentials, zero Braket SDK, and zero Qiskit dependency**:

```bash
python scripts/verify_rigetti_quantum_chemistry.py
```

- **Dependencies:** Python 3.9+ and `numpy` only (`0` Qiskit, `0` Braket SDK, `0` scipy, `0` cloud tokens).
- **Full Task-by-Task & Wave-by-Wave Tables:** See [`DETAILED_TECHNICAL_REPORT.md`](DETAILED_TECHNICAL_REPORT.md), [`data/ALL_9_RIGETTI_CHEMISTRY_TASKS_LEDGER.csv`](data/ALL_9_RIGETTI_CHEMISTRY_TASKS_LEDGER.csv), and [`PUBLIC_DISCLOSURE.md`](PUBLIC_DISCLOSURE.md).
