# The W Boson as Algebraic Inversion

Computational scripts for Paper 12 of the Merkabit series.

**Paper:** *The W Boson as Algebraic Inversion: Charge Conjugation, the Z2-Bundle Structure of the Weinberg Sector, and the Decomposition m_W/v = [N_c(h+4) - 1]/h^2 = 47/144*

**Author:** Selina Stenberg with Claude Anthropic (March 2026)

## Core Result

The W boson mass emerges from the algebraic structure of PSL(2,7) = GL(3, F_2):

```
m_W = [N_c(h+4) - 1] v / h^2 = 47v/144 = 80.36 GeV
```

where v = 246.22 GeV (Higgs VEV), N_c = 3 (colour charges), h = 12 (Coxeter number of E_6).

**Match to measured m_W = 80.377 GeV: 0.017%**

The numerator decomposes as 47 = N_c(h+1) + dim(SU(3)) = 39 + 8: the Weinberg contribution (3 colours x 13 over-closure period) plus the gluon algebra dimension (N_c^2 - 1 = 8).

## Four Theorems

| # | Theorem | Statement |
|---|---------|-----------|
| 1 | Fano Uniformity | All 26 Weinberg elements have cycle type (3,3,1): exactly 1 fixed Fano point each |
| 2 | Charge Conjugation | The 13+13 split is algebraic inversion e <-> e^-1 under z -> w^2 z-bar; unique 13/13 involution |
| 3 | Z_2-Bundle | 26 = principal Z_2-bundle over 13-point base (h+1 over-closure period) |
| 4 | Z_3 Non-Preservation | Z_3 maps all 26 entirely into the purely ternary (strong) stratum |

## Electroweak Gauge Boson Identification

| Boson | Location | Count | Property |
|-------|----------|-------|----------|
| W+ | Half 1 of Weinberg 26 | 13 | Order-3, Z_3-boundary |
| W- | Half 2 of Weinberg 26 | 13 | Algebraic inverse of W+ under C |
| Z | Fix(C) &cap; binary stratum | 2 | Order-2, self-conjugate, 12/26 coupling |
| gamma | Z_3 grading automorphism | -- | Outside PSL(2,7), Eisenstein substrate |

## Numerical Predictions

| Quantity | Formula | Prediction | Measured | Match |
|----------|---------|------------|----------|-------|
| sin^2(theta_W) | N_c/(h+1) = 3/13 | 0.23077 | 0.23122 | 0.19% |
| m_W | [N_c(h+4)-1]v/h^2 = 47v/144 | 80.36 GeV | 80.377 GeV | 0.017% |
| m_Z | m_W/cos(theta_W) = 47v sqrt(13)/(144 sqrt(10)) | 91.63 GeV | 91.19 GeV | 0.48% |

## Scripts

### Paper 12 (Root Directory)

| Script | Purpose | Description |
|--------|---------|-------------|
| `geometry_26.py` | Core construction | Builds all 168 elements of PSL(2,7) = GL(3,F_2). Classifies three strata (B_31, Z_62, T_75). Extracts 26 Weinberg elements. Computes Fano cycle types, involution scoring, charge conjugation identification, Z_2-bundle structure, Z_3 non-preservation, and the 47/144 mass decomposition. |
| `paper12_verification.py` | Verification suite | Seven independent tests: Z boson mass, involution scoring {13, 9, 9}, generation, Fano distributions, binary stratum action, Z boson location, numerical predictions. |
| `paper12_tests_v2.py` | Extended tests | Z boson identification from 4 Fix(C) candidates. Tests 47 = N_c(h+4)-1 isolation across N_c = 1-5. Photon as Z_3 grading automorphism. |
| `paper12_insert.py` | Section computations | Fano uniformity proof, involution scoring mechanics, bundle construction. |
| `paper12_insert2.py` | Additional inserts | Z_3 non-preservation proof. Dimensional layer table. Force picture cross-references. |
| `paper12_insert3.py` | Further inserts | 47 decomposition analysis. Both-h formula derivation. dim(SU(3)) verification. |
| `electroweak_results.md` | Results summary | Complete electroweak gauge boson identification and numerical results. |

### Paper 13 (`paper13/`)

Scripts for Paper 13 (The Standard Model Gauge Group from PSL(2,7)), verifying SU(3) x SU(2) x U(1) as representation theory of the three-stratum decomposition.

| Script | Description |
|--------|-------------|
| `psl27_core.py` | Core PSL(2,7) construction shared by Paper 13 scripts |
| `psl27_representation_theory.py` | Representation theory of the three-stratum decomposition |
| `automorphism_t75.py` | Automorphism structure of the purely ternary stratum T_75 |
| `b31_orbit_structure.py` | Orbit structure of the binary stratum B_31 |
| `confinement_theorem.py` | Confinement theorem verification |
| `dim7_identification.py` | 7-dimensional identification |
| `generation_recheck.py` | Generation and closure rechecks |
| `interstratum_commutator.py` | Inter-stratum commutator analysis |
| `order4_bridge.py` | Order-4 bridge elements between strata |
| `s3_universality.py` | S_3 universality tests |
| `z4_structure_proof.py` | Z_4 structure proof |
| `z62_missing_elements.py` | Z_62 element completion |

## Dependencies

- Python 3.8+
- NumPy

## Companion Papers

- **Base document:** [The Merkabit](https://doi.org/10.5281/zenodo.18925475) (v4, March 2026)
- **Paper 1:** [alpha = 4/3 in Driven Coherent Systems](https://doi.org/10.5281/zenodo.18980026)
- **Paper 2:** [A Single Geometric Constant](https://doi.org/10.5281/zenodo.18981288)
- **Paper 5:** [Fusion Ignition from E_6 Geometry](https://doi.org/10.5281/zenodo.18984593)
- **Paper 6:** [Geometric Operator on the Eisenstein Lattice](https://doi.org/10.5281/zenodo.19075162)
- **Paper 7:** [The Riemann Zeros as Collapse Events](https://doi.org/10.5281/zenodo.19053965)
- **Paper 8:** [The Merkabit Architecture and the Klein Quartic](https://doi.org/10.5281/zenodo.19066587)
- **Paper 9:** [The Yang-Mills Mass Gap](https://doi.org/10.5281/zenodo.19144885)
- **Paper 10:** [One Group, Four Faces](https://doi.org/10.5281/zenodo.19147064)
- **Paper 11:** [The Standard Model as S_3-Invariant Decomposition](https://doi.org/10.5281/zenodo.19150963)

## License

MIT License. See [LICENSE](LICENSE).
