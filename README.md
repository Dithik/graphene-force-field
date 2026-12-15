# Graphene force-field discovery from STEM movies

MIC Hackathon 3 (15–17 Dec 2026), challenge **2.2 Graphene Force-Field Discovery**.

We turn a 50-frame HAADF-STEM movie of Si-doped graphene into measured interaction laws
(energy curves U(r) and bond stiffnesses) for the Si–C and C–C bonds, and validate them
against independent simulations and published values.

> Work in progress. Results below are the day-1 baseline and are not yet corrected for
> atom-localisation noise. See `results_log.md` for the running record.

## Approach

1. **Clean and calibrate:** set the pixel size from the 1.42 Å C–C bond (gives 0.157 Å/px,
   8.0 nm field of view), check Si labels against HAADF brightness, keep only bonds between
   three-coordinated atoms (substitutional Si in intact lattice).
2. **Baseline force field:** Boltzmann-invert bond-length histograms,
   `U(r)/kT_eff = -ln[P(r)/r]`, and fit a harmonic well `U = ½ k (r − r0)²`.
   Error bars from bootstrap over frames. Headline: the ratio k(Si–C)/k(C–C), in which the
   unknown effective temperature cancels.
3. **Correct and extend (in progress):** remove localisation noise, calibrate T_eff on C–C,
   infer the Si out-of-plane height from its short projected bonds, add bond-angle terms.
4. **Independent validation (planned):** MACE-MP-0 relaxation and MD of Si in graphene,
   hold-out frames, abTEM image simulation.

## Baseline results (15 Dec)

| Bond | Bonds used | r0 (Å) | k / kT_eff (Å⁻²) |
| --- | --- | --- | --- |
| C–C | 92,272 | 1.413 ± 0.001 | 119 ± 4 |
| Si–C | 674 | 1.57 ± 0.01 | 17 ± 3 |

k(Si–C)/k(C–C) = 0.14 ± 0.02 (uncorrected).

![Baseline wells](figures/fig2_baseline_wells.png)

## Run it

```bash
pip install -r requirements.txt
bash data/fetch_data.sh          # downloads the two .npy files from the challenge repo
python src/baseline.py data .    # writes results/baseline.json and figures/
```

Runs in about 5 s on a laptop CPU.

## Repository layout

| Path | Contents |
| --- | --- |
| `src/baseline.py` | Calibration, Si label check, bond extraction, Boltzmann inversion, harmonic fits |
| `results/` | Machine-readable results (`baseline.json`) |
| `figures/` | Figures used in the summary and video |
| `results_log.md` | Dated log of every step and number |
| `literature.md` | References and the Valency MCP search log |

## Data

Kalinin, Dyck, Jesse, Ziatdinov, *Science Advances* 7, eabd5084 (2021),
[arXiv:2006.10267](https://arxiv.org/abs/2006.10267). Mirrored in the
[challenge repository](https://github.com/KalininGroup/2026_ML_for_Microscopy).
The data files are not committed here (52 MB); `data/fetch_data.sh` downloads them.
