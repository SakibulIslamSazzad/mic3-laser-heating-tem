# How does pulse width change laser heating in a TEM?

MIC Hackathon 3, challenge 2.9 (Waviks), by Sakibul Islam Sazzad.

We model laser heating of amorphous WSeₓ on suspended graphene and on suspended MoSe₂ (785 nm, 9.2 mW). From the model and the published movies, we decide whether a 300 µs pulse is worth testing on MoSe₂.

## Answer

**Yes, test it, but at about 12–13 mW, not at 9.2 mW.**

- **The temperature ratio is robust.** At the same 9.2 mW, a 300 µs pulse gives **0.74×** the 10 ms temperature rise on MoSe₂ (Monte Carlo 0.65–0.79). This holds under every calibration and material assumption we tried.
- **Matching takes about 12.4 mW.** Reaching the 10 ms end-of-pulse temperature needs ≈ **12.4 mW** (11.6–14.2 mW).
- **At matched temperature, heating is far more confined.** Each pulse deposits **3.7 µJ instead of 92 µJ**. The SiNx membrane 10 µm away rises **~45 % less**.
- **The reason is two heating timescales.** The suspended hole heats in under a microsecond. The SiNx membrane keeps heating slowly, roughly logarithmically, for milliseconds. A 300 µs pulse cuts most of that slow tail.
- **A one-temperature model misses this.** Its time constant is 0.2–18 µs, so it reaches steady state long before 300 µs and predicts no pulse-width effect. The C and G it fits are reported below anyway.

**Proposed experiment.** Run a 300 µs power ladder on MoSe₂ from 9.2 to 14 mW, keeping the published 5 pulses per step. Compare the crystallisation onset power with the 10 ms series.
- If crystallisation is set by the end-of-pulse temperature, the onset should shift up by ≈ 1/0.74 ≈ 1.35×.
- A larger shift would mean time-at-temperature, or kinetics, controls crystallisation.

**A measurement that could change this.** Measure the temperature during the pulse, for example with EELS gated at 0.3 ms and 10 ms on precursor-covered MoSe₂.
- If ΔT(0.3 ms)/ΔT(10 ms) is close to 1, the grid sinks heat much better than a free SiNx membrane. A 300 µs pulse could then be tested at the same 9.2 mW, with no confinement gain.
- The 785 nm absorptance of the WSeₓ/MoSe₂ stack at 298 K would decide between H1 and H2 (below). That would fix the absolute temperatures.

## End-of-pulse temperatures at 9.2 mW

Values are hole-averaged temperatures (start 298 K), given as nominal [5–95 %].

| Case | H1: all absorption scaled by η | H2: shortfall only in bare MoSe₂ |
|---|---|---|
| S1 graphene, 10 ms | 377 K [347–405] | 838 K [694–993] |
| S2 MoSe₂, 10 ms | 541 K [476–571] | 1188 K [901–1415] |
| S2 MoSe₂, 300 µs | 478 K [421–495] | 960 K [697–1147] |

**Why the ranges are wide.** The dominant uncertainty is how much power is absorbed.

- **The CW check.** Converting the Fig. S10 EELS A-exciton shifts to temperature with the O'Donnell law gives **15.3 K/mW** (11–17 K/mW depending on the exciton temperature coefficient). The published value is ~17 K/mW. With the metadata absorptance (5–7 %) and literature conductivities, the geometry alone predicts ~106 K/mW.
- **The calibration factor η.** To match the CW data, only **η ≈ 0.15** (0.10–0.22) of the nominal absorbed power can be heating the film. We fit η to the CW data, and that fit is stated here.
- **Two hypotheses.**
  - **H1:** η applies to every absorber. Graphene would then be only ~380 K at its observed crystallisation onset, which is too cool to crystallise WSeₓ in milliseconds.
  - **H2:** η applies only to bare MoSe₂ at 77 K, for example because the A exciton detunes from 785 nm. This makes graphene ~900 K at onset, which is plausible. However, MoSe₂ at the higher powers in Movie S2 would then exceed ~1500 K.
  - The truth lies between H1 and H2. The pulse-width ratio and the recommendation hold under both.
- **Other effects on the range:**
  - **Spot size:** reading the reported 5.2 × 3.7 µm spot as FWHM rather than 1/e² lowers the absorbed fraction in the hole.
  - **SiNx properties:** a higher SiNx κ or a smaller sink radius lowers all temperatures, and mostly the slow 10 ms tail.

**Checks**
- **Zero power:** the film stays at 298 K to machine precision.
- **CW check:** the calibrated model reproduces 15.3 K/mW (range 11.3–17) by construction. Fitted values: η; nominal κ_MoSe₂ = 65 W/m/K, κ_SiN = 3 W/m/K, sink radius 250 µm.

**One-temperature model, C dΔT/dt = P_abs − GΔT, fitted to the radial model (nominal; the same under H1 and H2).**
- MoSe₂: G ≈ 0.4–0.6 µW/K and τ = C/G ≈ 0.2–0.8 µs.
- Graphene: G ≈ 0.8 µW/K and τ ≈ 18 µs.
- Both time constants are far shorter than 300 µs, so a single temperature misses the membrane tail. That is why it predicts no pulse-width effect.

**Stretch goal: center-to-edge difference.** At the end of the 300 µs pulse, the hole center is **151 K (H1) to 554 K (H2) hotter than the hole edge** on MoSe₂. Graphene shows 10–68 K. This gradient sets up within microseconds, so it is identical at 10 ms. It does not change the pulse-width recommendation. It does mean crystallisation should start near the hole center, so images should be taken there. "The temperature" of the region is a hole average.

## Movies

**FFT crystallinity index.** For each frame we take the peak-to-median ratio of FFT power in the 0.25–0.32 nm (in-plane WSe₂) and 0.60–0.78 nm (layer) bands.
- In Movie S1 (graphene) the in-plane index stays at baseline up to 9.2 mW, rises from **~10.4 mW**, and peaks near 16 mW.
- So 9.2 mW is right at the threshold.

**Annotated region (S1, frame 78, 9.2 mW).** The region shows edge-on layered stacks. Measured spacings are **0.71–0.83 nm**, with the local FFT peak at **0.76 nm**. This matches the ~0.7 nm in the worked example and shows local layered order.

**Movie S2 (MoSe₂).** The crystallinity onset and annotated region are produced by the same scripts once `data/nn1c00571_si_003.mp4` is present.

## Video

[Narrated walkthrough](video/mic3_c29_laser_heating_video.mp4) (1:53). Frames come from `scripts/v01_frames.py`. The voiceover is synthetic (Kokoro TTS, `scripts/v02_narrate.py`).

## Run

```bash
pip install numpy scipy pandas matplotlib opencv-python jupyter
jupyter nbconvert --to notebook --execute laser_heating_tem.ipynb     # ~1 min, CPU only
```

Or run `scripts/s01…s05` in order from the repository root.

The scripts are flat (no functions). Power, pulse widths and all physical ranges are variables at the top of `scripts/s02_heat_model.py`.

## Data

- **`data/*.csv`:** the verified starter package by Ben Wolf (Waviks): exposure metadata, digitised Fig. S5 pulse schedule, Fig. S10 CW EELS peaks, and the frame-to-power map.
- **Movies:** Movies S1 and S2 from Liu et al., *ACS Nano* **15**, 8638–8652 (2021), [doi:10.1021/acsnano.1c00571](https://doi.org/10.1021/acsnano.1c00571), licensed CC BY-NC 4.0. Download `nn1c00571_si_002.mp4` and `nn1c00571_si_003.mp4` from the [ACS figshare collection](https://acs.figshare.com/collections/Understanding_Substrate-Guided_Assembly_in_van_der_Waals_Epitaxy_by_i_in_Situ_i_Laser_Crystallization_within_a_Transmission_Electron_Microscope/5409492) into `data/`. They are not redistributed here.

## Assumptions and limits

- **Geometry:** axisymmetric, one hole, and neighbouring holes ignored. The SiNx membrane is a disk with an isothermal edge at 200–300 µm.
- **Material properties:** constant (temperature-independent) properties. The precursor is a thin conductor that absorbs but conducts little.
- **Absorption:** set by the metadata absorptance times the CW-calibrated factor η. Beam heating of the electron-transparent film is ignored.
- **Crystallisation index:** a contrast-based proxy, sensitive to focus and drift. The onset powers carry roughly one power step (~0.4 mW) of uncertainty.
