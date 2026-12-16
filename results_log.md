# Results log — challenge 2.2

| Date | Step | Result | Figure / file |
| --- | --- | --- | --- |
| 15 Dec | Scale calibration from C–C = 1.42 Å | 0.157 Å/px, field of view 8.0 nm (notebook metadata says 16 nm) | results/baseline.json |
| 15 Dec | Si label check vs HAADF brightness | 965 of 970 Si labels are brighter than the 99th percentile of C; Si/C brightness ≈ 2.8 | results/baseline.json |
| 15 Dec | Si environment | Only 365 of 970 Si labels have 3 neighbours (substitutional); most sit at hole edges or next to amorphous Si | results/baseline.json |
| 15 Dec | Baseline Boltzmann inversion, 3-coordinated atoms only | C–C: r0 = 1.413 ± 0.001 Å, k/kT = 119 ± 4 Å⁻² (92,272 bonds). Si–C: r0 = 1.57 ± 0.01 Å, k/kT = 17 ± 3 Å⁻² (674 bonds) | figures/fig2_baseline_wells.png |
| 15 Dec | Headline ratio (T_eff cancels) | k(Si–C)/k(C–C) = 0.14 ± 0.02 (bootstrap over frames). Not yet corrected for localisation noise | results/baseline.json |
| 15 Dec | Sanity check | If T = 300 K, C–C k = 3.1 eV/Å², roughly 10× softer than literature: the histogram width is dominated by position noise, as expected. Next: noise deconvolution | — |
| 16 Dec | Image noise level (atom-free hole pixels) | White noise (neighbour-pixel correlation 0.02–0.04), Poisson-like: about 4 counts/pixel on the graphene background, 8 at a C peak | results/blur.json |
| 16 Dec | Best possible single-frame C position precision (Cramér–Rao bound, Poisson noise, Gaussian atom image) | 0.086–0.108 Å per axis, so noise alone must give a C–C bond spread ≥ 0.12 Å | results/blur.json |
| 16 Dec | Our own Gaussian re-fit of every atom on the raw images | C precision 0.22 Å per axis (bootstrap), Si 0.09 Å; C–C bond spread 0.22 Å: consistent with pure noise, no thermal signal resolvable | src/positions.py |
| 16 Dec | Provided coordinates: C–C bond spread | 0.088 Å (robust), below the 0.12 Å noise floor. The provided positions must use lattice prior information from the atom-finding network, so their bond spread is partly set by the method, not the physics | figures/fig3_noise_budget.png |
| 16 Dec | Jitter test (tracked C atoms, affine drift removed) | 0.165 Å/axis/frame for provided coords vs 0.088 Å bond spread: neighbour errors are strongly correlated, again pointing to a smoothing prior | results/blur.json |
| 16 Dec | Conclusion of task 1 | Simple noise subtraction is impossible (gives negative thermal variance). Fluctuation-based absolute stiffness is not identifiable from these coordinates | — |
| 16 Dec | Feasibility check: average strain around substitutional Si | First C shell pushed out by +0.17 Å (provided) / +0.19 Å (our fits); second shell ≈ 0; third shell +0.05 / +0.08 Å; standard errors ≈ 0.01 Å. Our unbiased fits show larger displacements than the provided coordinates, consistent with the prior pulling atoms towards the ideal lattice | exploratory |
| 16 Dec | Decision (Dithik) | Switch main measurement from bond-length fluctuations to the average push around Si (static strain field) | decision card |
| 16 Dec | MACE-MP-0 relaxation, Si in 448-atom graphene sheet (independent reference) | MACE C–C 1.427 Å. Si–C 3D 1.804 Å, projected 1.591 Å. Si sits 0.85 Å above its 3 C neighbours and 1.83 Å above the far sheet; the neighbours are lifted 0.98 Å (a bulge). Projected push: shell 1 +0.165, shell 2 +0.046, shell 3 +0.012 Å | results/mace_si_graphene.json |
| 16 Dec | Measured average push (Si-centred minus control C-centred, 50 frames, bootstrap errors) | Shell 1 (1.42 Å): +0.173 ± 0.011 (provided) / +0.197 ± 0.015 (our fits). Shell 2 (2.46 Å): +0.025 ± 0.009 / +0.037 ± 0.013. Shell 3 (2.84 Å): +0.051 ± 0.005 / +0.067 ± 0.007. Shells 4–5 ≈ 0 | results/strain.json, figures/fig4_push_profile.png |
| 16 Dec | Validation: experiment vs MACE | Projected Si–C length agrees to 0.01 Å (provided) / 0.03 Å (our fits); shell 2 agrees within 1–2 s.e.; shell 3 does not (measured +0.05–0.07, MACE +0.01): open question | figures/fig4_push_profile.png |
| 16 Dec | Hold-out check (first vs second half of the movie) | Shell 1: 0.178 / 0.166 Å (provided), consistent within errors | results/strain.json |
