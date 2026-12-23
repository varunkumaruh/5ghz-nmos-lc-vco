# Cadence reproduction guide

Requires licensed Cadence Virtuoso, Spectre RF and access to the UMC 180 nm PDK. Device cell names and model files must be selected locally. This guide is reconstructed from the report, not a verified netlist.

## Core schematic
- M0/M1: NMOS, each 2.5 µm per finger, 18 fingers, L=180 nm. Drains at OUTP/OUTN, gates cross-connected to opposite outputs, sources joined at tail, bulks to ground.
- M2: NMOS tail current sink, 10 µm per finger, 15 fingers, L=360 nm; drain at tail, gate at VBIAS, source and bulk grounded.
- M3: diode-connected NMOS reference, 7.5 µm, one finger, L=360 nm; gate/drain at VBIAS, source and bulk grounded. Inject 200 µA into VBIAS.
- Each output connects to VDD through a 700 pH inductor and 2.2 Ω series resistance.
- C2: 150 fF across OUTP and OUTN. Two RF MOS varactors, 24 fingers each, nominal capacitance approximately 1.03 pF, connect the output nodes to Vtune using the PDK-specific terminal mapping shown in the original schematic. Confirm body/well connections and width conventions in the PDK.

## Simulation sequence
1. DC: VDD=1 V, Vtune=0.5 V, Iref=200 µA, kick disabled. Check region, gm and current.
2. Transient: 0–60 ns, conservative preset; differential 200 µA startup pulse at 0.2 ns, width 50 ps. Measure consecutive steady-state peaks near 58–60 ns, differential amplitude and average supply current. Check startup envelope.
3. Shooting PSS: autonomous oscillator, initial frequency 5.205 GHz, 10 harmonics, conservative preset, kick disabled. Verify oscillator node selection and convergence. Pnoise: 1 kHz–100 MHz offsets, 20 points/decade, 10 sidebands. The report also includes a separate 100 Hz spot-noise result; its setup is not specified.
4. Parametric transient: Vtune=0–1 V, step 0.1 V. Extract frequency at each bias and differentiate frequency versus tuning voltage. Compare with the approximate CSV.
5. Inductor testbench: 50 Ω port driving a 1 nH inductor in series with 2.2 Ω to ground. Sweep SP from 1–10 GHz; convert to Z11 and calculate Im(Z11)/Re(Z11). Scale to the 700 pH core only under the fixed-resistance assumption.

See the original report for screenshots. Do not interpret these settings as an independently validated simulation recipe.
