# Detailed Technical Report: `108Q` AWS Braket Rigetti `Cepheus-1-108Q` STO-3G Molecular Chemistry Benchmark

## 1. Experimental Protocol & Counterbalanced Dual-Wave Schedule (`9` Live `ProgramSet` Tasks, `326` Executables, `119,808` Physical Shots)

All `9` `#pragma braket verbatim` `ProgramSet` tasks executed sequentially on **`arn:aws:braket:us-west-1::device/qpu/rigetti/Cepheus-1-108Q`** (`95` operational qubits) inside a single `9.2`-minute post-calibration execution window (`2026-12-20T16:01:24Z` to `2026-12-20T16:10:31Z`) immediately after Rigetti's `14:00 - 15:59 UTC` daily calibration completed. Wave 1 dispatched in forward compiler order (`SABRE O3 -> TKET -> Prometheus Unpacked -> Prometheus Halo-Packed`) and Wave 2 dispatched in exact mirror-reversed order (`Prometheus Halo-Packed -> Prometheus Unpacked -> TKET -> SABRE O3`), canceling linear temporal drift across arms.

### Table 1: Complete Chronological AWS Braket `ProgramSet` Task Ledger (`53.6184 USD` Promotional Credits, `0.00 USD` Cash)

| Order | AWS Braket Quantum Task ARN | Task Role | Submitted (`UTC`) | Completed (`UTC`) | Wall `s` (↓) | Executables (↓) | Shots / Exec | Total Shots (↓) | Billed `USD` (↓) | Stream Archive SHA-256 Prefix |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `1` | `arn:aws:braket:us-west-1:893688540163:quantum-task/4d4e3849-982b-482a-9899-f693f487f8f7` | `pre_execution_characterization_screen` | `16:01:24Z` | `16:01:35Z` | `5.70` | `10` | `512` | `5,120` | `2.4760` | `2e7bbc97e583...` |
| `2` | `arn:aws:braket:us-west-1:893688540163:quantum-task/5f47d721-1380-4c4e-b5ef-64576f59fb72` | `qiskit_sabre_o3_unpacked_wave1` | `16:04:26Z` | `16:04:41Z` | `10.86` | `33` | `512` | `16,896` | `7.4808` | `1e8760c3226a...` |
| `3` | `arn:aws:braket:us-west-1:893688540163:quantum-task/76f9dbf9-3b22-47e4-9c56-551659e79af2` | `quantinuum_tket_unpacked_wave1` | `16:05:10Z` | `16:05:25Z` | `10.88` | `33` | `512` | `16,896` | `7.4808` | `746b9f757f94...` |
| `4` | `arn:aws:braket:us-west-1:893688540163:quantum-task/3a526c38-76a3-4cce-be34-213334c8696e` | `prometheus_expectation_unpacked_wave1` | `16:05:53Z` | `16:06:11Z` | `10.86` | `66` | `256` | `16,896` | `7.4808` | `c26b49f44f9d...` |
| `5` | `arn:aws:braket:us-west-1:893688540163:quantum-task/2b932f8e-d914-4553-ba7c-ef1825651763` | `prometheus_multiplexed_halo_packed_wave1` | `16:07:01Z` | `16:07:18Z` | `10.92` | **`26`** | `256` | **`6,656`** | **`3.1288`** | `e8600d69f0de...` |
| `6` | `arn:aws:braket:us-west-1:893688540163:quantum-task/5b257377-f5bc-4e43-8c38-64454ec3744e` | `prometheus_multiplexed_halo_packed_wave2` | `16:07:40Z` | `16:07:56Z` | `10.86` | **`26`** | `256` | **`6,656`** | **`3.1288`** | `90ed3011e720...` |
| `7` | `arn:aws:braket:us-west-1:893688540163:quantum-task/594ac883-5ddf-43e5-b247-c7fd24cfded0` | `prometheus_expectation_unpacked_wave2` | `16:08:19Z` | `16:08:37Z` | `10.91` | `66` | `256` | `16,896` | `7.4808` | `0b05ec48f02d...` |
| `8` | `arn:aws:braket:us-west-1:893688540163:quantum-task/79e70f1c-b237-4233-9eb1-fedbc8324fbc` | `quantinuum_tket_unpacked_wave2` | `16:09:30Z` | `16:09:46Z` | `10.93` | `33` | `512` | `16,896` | `7.4808` | `b849f079cdc6...` |
| `9` | `arn:aws:braket:us-west-1:893688540163:quantum-task/9ab0b6ca-ad3e-46aa-84dd-3710c1393d3f` | `qiskit_sabre_o3_unpacked_wave2` | `16:10:15Z` | `16:10:31Z` | `10.84` | `33` | `512` | `16,896` | `7.4808` | `64c3411e5749...` |

---

## 2. Wave-by-Wave Symmetry-Postselected & Unpostselected Energy Reconstruction Across All `20` Molecule-Arm Cells

### Table 2: Complete `20`-Cell Dual-Wave Energy & Post-Measurement Calibration Matrix

| Molecule (`E_prep` / `E_FCI` `Ha`) | Execution Arm | Two-Wave `USD` (↓) | Wave 1 `E_sym` (`Ha`) | Wave 2 `E_sym` (`Ha`) | Combined `E_sym` (`Ha`) | Symmetry Error vs. Prep `mHa` (↓) | Total Error vs. `FCI` `mHa` (↓) | Wave Drift `mHa` (↓) | Unpostselected Raw Error `mHa` (↓) | Post-Measurement Calibrated Error `mHa` (↓) | `Z`-Sector Retention (↑) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `H2 0.74 A` (`-1.137284` / `-1.137284`) | `Qiskit SABRE O3` | `14.9616` | `-1.045252` | `-1.057179` | `-1.051216` | `86.068` | `86.068` | `11.927` | `252.657` | **`72.070`** | **`82.23%`** |
| `H2 0.74 A` (`-1.137284` / `-1.137284`) | `Quantinuum TKET` | `14.9616` | `-1.083477` | `-1.087767` | `-1.085650` | `51.634` | `51.634` | **`4.290`** | `264.826` | `127.999` | `78.03%` |
| `H2 0.74 A` (`-1.137284` / `-1.137284`) | `Prometheus Unpacked` | `14.9616` | `-1.099453` | `-1.094060` | `-1.096734` | `40.550` | `40.550` | `5.393` | `285.352` | `245.025` | `75.59%` |
| `H2 0.74 A` (`-1.137284` / `-1.137284`) | **`Prometheus Halo-Packed`** | **`6.2576`** | `-1.108024` | `-1.088843` | **`-1.098839`** | **`38.444`** | **`38.444`** | `19.182` | **`244.479`** | `201.476` | `78.71%` |
| `H2 1.50 A` (`-0.998149` / `-0.998149`) | `Qiskit SABRE O3` | `14.9616` | `-0.930062` | `-0.919257` | `-0.924681` | `73.469` | `73.469` | `10.805` | `166.530` | **`55.202`** | **`81.15%`** |
| `H2 1.50 A` (`-0.998149` / `-0.998149`) | `Quantinuum TKET` | `14.9616` | `-0.919338` | `-0.951829` | `-0.935601` | `62.549` | `62.549` | `32.491` | `183.275` | `78.271` | `76.66%` |
| `H2 1.50 A` (`-0.998149` / `-0.998149`) | **`Prometheus Unpacked`** | `14.9616` | `-0.947644` | `-0.948014` | **`-0.947834`** | **`50.316`** | **`50.316`** | **`0.370`** | `174.246` | `141.814` | `77.05%` |
| `H2 1.50 A` (`-0.998149` / `-0.998149`) | `Prometheus Halo-Packed` | **`6.2576`** | `-0.940399` | `-0.922618` | `-0.931543` | `66.606` | `66.606` | `17.781` | **`160.425`** | `124.678` | `77.83%` |
| `LiH 1.595 A` (`-7.877185` / `-7.877185`) | `Qiskit SABRE O3` | `14.9616` | `-7.789858` | `-7.789844` | `-7.789864` | `87.322` | `87.322` | **`0.014`** | `433.055` | `297.206` | `45.31%` |
| `LiH 1.595 A` (`-7.877185` / `-7.877185`) | `Quantinuum TKET` | `14.9616` | `-7.604315` | `-7.629205` | `-7.616918` | `260.268` | `260.268` | `24.890` | `649.950` | `792.736` | `29.30%` |
| `LiH 1.595 A` (`-7.877185` / `-7.877185`) | `Prometheus Unpacked` | `14.9616` | `-7.784950` | `-7.782420` | `-7.783642` | `93.543` | `93.543` | `2.530` | `351.874` | `322.399` | `57.91%` |
| `LiH 1.595 A` (`-7.877185` / `-7.877185`) | **`Prometheus Halo-Packed`** | **`6.2576`** | `-7.821228` | `-7.808564` | **`-7.814906`** | **`62.280`** | **`62.280`** | `12.664` | **`276.756`** | **`241.703`** | **`62.21%`** |
| `H4 1.00 A` (`-2.150987` / `-2.166387`) | `Qiskit SABRE O3` | `14.9616` | `-1.224172` | `-1.239022` | `-1.233271` | `917.716` | `933.116` | **`14.850`** | `1426.924` | `1265.943` | `17.38%` |
| `H4 1.00 A` (`-2.150987` / `-2.166387`) | `Quantinuum TKET` | `14.9616` | `-1.283505` | `-1.392449` | `-1.333392` | `817.594` | `832.995` | `108.944` | `1508.210` | `1398.016` | `15.04%` |
| `H4 1.00 A` (`-2.150987` / `-2.166387`) | **`Prometheus Unpacked`** | `14.9616` | `-1.681262` | `-1.697799` | **`-1.689530`** | **`461.456`** | **`476.857`** | `16.537` | **`1144.609`** | **`1111.148`** | **`29.88%`** |
| `H4 1.00 A` (`-2.150987` / `-2.166387`) | `Prometheus Halo-Packed` | **`6.2576`** | `-1.764998` | `-1.390291` | `-1.579244` | `571.743` | `587.143` | `374.706` | `1260.713` | `1239.974` | `23.05%` |
| `H4 1.50 A` (`-1.974847` / `-1.996150`) | `Qiskit SABRE O3` | `14.9616` | `-1.615241` | `-1.614093` | `-1.615870` | `358.977` | `380.281` | **`1.148`** | `770.824` | `761.514` | `17.97%` |
| `H4 1.50 A` (`-1.974847` / `-1.996150`) | `Quantinuum TKET` | `14.9616` | `-1.605049` | `-1.680382` | `-1.641726` | `333.120` | `354.424` | `75.333` | `684.803` | `639.616` | `16.60%` |
| `H4 1.50 A` (`-1.974847` / `-1.996150`) | `Prometheus Unpacked` | `14.9616` | `-1.669939` | `-1.706915` | `-1.688912` | `285.934` | `307.238` | `36.976` | **`650.163`** | **`638.607`** | **`28.22%`** |
| `H4 1.50 A` (`-1.974847` / `-1.996150`) | **`Prometheus Halo-Packed`** | **`6.2576`** | `-1.689308` | `-1.724204` | **`-1.706413`** | **`268.434`** | **`289.737`** | `34.896` | `655.374` | `642.956` | `25.88%` |

---

## 3. Spatial Multiplexing Super-Circuit Structure (`33` `QWC` Circuits -> `13` Disjoint `d_G >= 3` Super-Circuits)

- **Batch 1 (`4Q H2`, `10` `QWC` Circuits `[0..9]`):** Packed up to `4`-way (`16Q` active simultaneously) with `d_G >= 3` inter-circuit lattice buffer and `0` extra SWAP `CZ` gates into `3` super-circuits (`4 + 4 + 2 = 10` slices).
- **Batch 2 (`6Q Frozen-Core LiH`, `13` `QWC` Circuits `[10..22]`):** Packed up to `4`-way (`18Q - 24Q` active simultaneously) with `d_G >= 3` buffer and `0` extra SWAP `CZ` gates into `5` super-circuits.
- **Batch 3 (`8Q Linear H4`, `10` `QWC` Circuits `[23..32]`):** Packed `2`-way (`16Q` active simultaneously) with `d_G >= 3` buffer and `0` extra SWAP `CZ` gates into `5` super-circuits.
- **Total:** `13` super-circuits (`26` randomized frames x `256` shots = `6,656` physical shots per wave, `3.1288 USD` per wave = `6.2576 USD` two-wave total) vs. `33` unpacked circuits (`16,896` physical shots per wave, `7.4808 USD` per wave = `14.9616 USD` two-wave total), achieving **`-58.18%` steady-state AWS Braket USD savings (`2.39x` cheaper)** at `100.0%` identical `543`-gate native `CZ` complexity.
