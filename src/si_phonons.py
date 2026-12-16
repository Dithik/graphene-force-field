"""Check MACE's Si-C stiffness against measured vibrations of Si in graphene.

DFT phonon calculations, validated by atom-resolved vibrational EELS, put the in-plane
phonon density of states projected on a substitutional Si (Si-C3) at a peak near 55 meV
(Bao et al. 2023, arXiv:2310.08399). Here the same quantity is computed with MACE-MP-0:
the Hessian of all atoms within R_DYN of the Si is built by finite differences (atoms
further out held fixed), mass-weighted and diagonalised; the Si in-plane projected DOS is
the eigenvector weight on Si (x, y), broadened by 8 meV (as in Bao et al.). Holding the
outer atoms fixed stiffens the lowest modes slightly, so the peak is an upper bound.

Usage: python si_phonons.py <out_dir>
"""
import json
import sys
from pathlib import Path

import numpy as np
from ase.io import read

R_DYN = 5.0
STEP = 0.01
HBAR_EV_S = 6.582119569e-16
AMU = 1.66053906660e-27
EV = 1.602176634e-19


def main(out_dir):
    from mace.calculators import mace_mp
    out_dir = Path(out_dir)
    calc = mace_mp(model="medium", default_dtype="float64", device="cpu")
    at = read(out_dir / "results" / "mace_si_graphene_relaxed.xyz")
    at.calc = calc
    i_si = at.get_chemical_symbols().index("Si")
    cell = np.diag(at.cell)
    d = at.positions - at.positions[i_si]
    d[:, :2] -= cell[:2] * np.round(d[:, :2] / cell[:2])
    dyn = np.where(np.linalg.norm(d, axis=1) < R_DYN)[0]
    n = len(dyn)
    f0 = at.get_forces()[dyn].reshape(-1)
    H = np.zeros((3 * n, 3 * n))
    for a, i in enumerate(dyn):
        for c in range(3):
            t = at.copy(); t.calc = calc
            t.positions[i, c] += STEP
            fp = t.get_forces()[dyn].reshape(-1)
            t.positions[i, c] -= 2 * STEP
            fm = t.get_forces()[dyn].reshape(-1)
            H[3 * a + c] = -(fp - fm) / (2 * STEP)
    H = 0.5 * (H + H.T)
    m = np.repeat(at.get_masses()[dyn], 3)
    D = H / np.sqrt(np.outer(m, m))                          # eV / (A^2 amu)
    w2, vec = np.linalg.eigh(D)
    omega = np.sqrt(np.clip(w2, 0, None) * EV / (1e-20 * AMU))  # rad/s
    E = HBAR_EV_S * omega * 1e3                              # meV
    a_si = int(np.where(dyn == i_si)[0][0])
    w_inplane = vec[3 * a_si, :] ** 2 + vec[3 * a_si + 1, :] ** 2
    w_out = vec[3 * a_si + 2, :] ** 2
    grid = np.linspace(0, 220, 1101)
    s = 8 / 2.355
    broad = lambda wt: (wt[None] * np.exp(-(grid[:, None] - E[None]) ** 2 / (2 * s ** 2))).sum(1)
    pin, pout = broad(w_inplane), broad(w_out)
    # same for a C far from Si inside the region (reference)
    far = [k for k, i in enumerate(dyn) if np.linalg.norm(d[i, :2]) < 3.0 and i != i_si]
    res = dict(n_dynamic_atoms=int(n), Si_inplane_peak_meV=float(grid[np.argmax(pin)]),
               Si_out_of_plane_peak_meV=float(grid[np.argmax(pout)]),
               Si_inplane_mean_meV=float((w_inplane * E).sum() / w_inplane.sum()),
               reference_DFT_vEELS_meV=55.0, reference="Bao et al. 2023, arXiv:2310.08399",
               grid_meV=grid[::5].tolist(), pdos_Si_inplane=pin[::5].tolist(), pdos_Si_out=pout[::5].tolist())
    (out_dir / "results" / "si_phonons.json").write_text(json.dumps(res, indent=2))
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(6.5, 3.6))
    ax.plot(grid, pin / pin.max(), color="#E8743B", label="Si in-plane (MACE-MP-0)")
    ax.plot(grid, pout / pin.max(), color="#3B82C4", alpha=0.7, label="Si out-of-plane (MACE-MP-0)")
    ax.axvline(55, color="k", ls="--", lw=1, label="DFT + vibrational EELS, 55 meV")
    ax.set_xlabel("phonon energy (meV)"); ax.set_ylabel("Si-projected DOS (norm.)")
    ax.set_title("Vibrations of substitutional Si: independent check of the Si–C stiffness", fontsize=10)
    ax.legend(fontsize=8); fig.tight_layout()
    fig.savefig(out_dir / "figures" / "fig7_si_phonons.png", dpi=150)
    print(json.dumps({k: v for k, v in res.items() if not isinstance(v, list)}, indent=2))


if __name__ == "__main__":
    main(sys.argv[1])
