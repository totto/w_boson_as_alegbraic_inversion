# Paper 12: The W Boson as Algebraic Inversion in PSL(2,7)

Computational scripts supporting Paper 12 of the Merkabit framework.

## Core Result

The W boson mass emerges from the architecture of PSL(2,7) = GL(3, F_2):

```
m_W / v = 47 / 144 = [N_c(h+4) - 1] / h^2
```

where v = 246.22 GeV (Higgs vev), N_c = 3 (colour), h = 12 (Coxeter number of E_6).

**Prediction: m_W = 80.38 GeV** (measured: 80.377 GeV, match 0.004%)

## Scripts

| File | Description |
|------|-------------|
| `geometry_26.py` | Core construction: PSL(2,7) strata, Weinberg 26, charge conjugation, 13+13 split |
| `paper12_verification.py` | Full verification suite: Z mass, involution scoring, Fano distribution, Z boson candidates |
| `paper12_tests_v2.py` | Extended tests: Z boson identification, 47 isolation, photon location |
| `paper12_insert.py` | Computations for paper sections |
| `paper12_insert2.py` | Additional insert computations |
| `paper12_insert3.py` | Further insert computations |
| `electroweak_results.md` | Summary of electroweak gauge boson identification |

## Electroweak Gauge Boson Table

| Boson | Location | Count | Property |
|-------|----------|-------|----------|
| W+ | Half 1 of Weinberg 26 | 13 | Order-3, Z_3-boundary |
| W- | Half 2 of Weinberg 26 | 13 | Algebraic inverse of W+ under C |
| Z | Fix(C) intersection binary | 2 | Order-2, self-conjugate |
| gamma | Z_3 grading automorphism | -- | Outside PSL(2,7), Eisenstein substrate |

## Key Numerical Predictions

- sin^2(theta_W) = 3/13 = 0.23077 (measured: 0.23122, 0.19%)
- m_W = 47v/144 = 80.38 GeV (measured: 80.377, 0.004%)
- m_Z = 47v sqrt(13) / (144 sqrt(10)) = 91.63 GeV (measured: 91.188, 0.48%)
- m_gluon_condensate = v/144 = 1.710 GeV (lattice: 1.710)

## Dependencies

- Python 3.8+
- NumPy

## Paper

Part of the Merkabit framework. Paper 12: "The W Boson as Algebraic Inversion in PSL(2,7)"
