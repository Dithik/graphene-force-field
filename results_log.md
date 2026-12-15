# Results log — challenge 2.2

| Date | Step | Result | Figure / file |
| --- | --- | --- | --- |
| 15 Dec | Scale calibration from C–C = 1.42 Å | 0.157 Å/px, field of view 8.0 nm (notebook metadata says 16 nm) | results/baseline.json |
| 15 Dec | Si label check vs HAADF brightness | 965 of 970 Si labels are brighter than the 99th percentile of C; Si/C brightness ≈ 2.8 | results/baseline.json |
| 15 Dec | Si environment | Only 365 of 970 Si labels have 3 neighbours (substitutional); most sit at hole edges or next to amorphous Si | results/baseline.json |
| 15 Dec | Baseline Boltzmann inversion, 3-coordinated atoms only | C–C: r0 = 1.413 ± 0.001 Å, k/kT = 119 ± 4 Å⁻² (92,272 bonds). Si–C: r0 = 1.57 ± 0.01 Å, k/kT = 17 ± 3 Å⁻² (674 bonds) | figures/fig2_baseline_wells.png |
| 15 Dec | Headline ratio (T_eff cancels) | k(Si–C)/k(C–C) = 0.14 ± 0.02 (bootstrap over frames). Not yet corrected for localisation noise | results/baseline.json |
| 15 Dec | Sanity check | If T = 300 K, C–C k = 3.1 eV/Å², roughly 10× softer than literature: the histogram width is dominated by position noise, as expected. Next: noise deconvolution | — |
