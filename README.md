# 5 GHz Cross-Coupled NMOS LC VCO

**UMC 180 nm CMOS | Cadence Virtuoso | Spectre RF | Analog/RF IC Design**

Author: Varunkumar U H

## Overview
A schematic-level design and characterization of a differential LC voltage-controlled oscillator targeting 5 GHz at a 1 V supply. A cross-coupled NMOS pair compensates tank loss, MOS varactors tune resonance, and a current mirror establishes bias.

![Core schematic](assets/schematics/vco-core.png)

## Results
| Metric | Reported result |
|---|---:|
| Supply | 1 V |
| Transient frequency | 5.205 GHz |
| PSS frequency | 5.21224 GHz |
| Differential peak amplitude | 517.7 mV |
| DC power | 3.81 mW |
| Monotonic tuning window | 0.3–0.9 V |
| Tuning span | 171 MHz |
| Peak Kvco | 487.97 MHz/V |
| Estimated core inductor Q | 10.42 |
| Estimated startup margin | 2.9–3.6× |

![Steady-state waveform](assets/results/steady-state.png)

![Tuning curve](assets/results/tuning-curve.jpeg)

## Characterization
1. DC operating point and transistor saturation.
2. Transient startup and oscillation frequency.
3. Periodic steady state and periodic noise.
4. Tuning voltage sweep and VCO gain.
5. S-parameter inductor Q and startup margin.

## Repository contents
- [Original report](docs/project-report.pdf) — full design and results.
- [Reproduction guide](docs/reproduction.md) — schematic connections, dimensions and simulation settings.
- [Figure index](docs/figures.md) — original Cadence screenshots extracted from the report.
- [Data notes](docs/data-notes.md) — CSV provenance and limitations.
- `data/` — transcribed report tables.
- `scripts/check_design.py` — standalone analytical checks (Python 3, no dependencies).

Run `python scripts/check_design.py` to calculate resonance capacitance, inductor Q, startup margin and frequency from the reported period. This is not a transistor-level simulator.

## Limitations
The original Cadence library, Spectre netlist, raw waveforms and UMC PDK were not supplied. This is a documented design portfolio, not a directly runnable Cadence project. All simulation results are from the supplied report; simulations have not been rerun. Frequency is above target and the tuning span is below the 230 MHz target. The phase noise (approximately −176.5 dBc/Hz at 1 MHz) is unusually optimistic and not validated against silicon. PSS waveform asymmetry requires investigation. No layout, extracted parasitics or silicon measurements are included.

## Next steps
Retune tank capacitance, improve bias noise filtering, verify PSS configuration, use realistic passive models and perform layout extraction.

## Attribution
Original academic report by Varunkumar U H. No third-party PDK files are distributed. No license is assigned pending confirmation of redistribution rights. The original PDF contains an academic registration number; review before public upload.
