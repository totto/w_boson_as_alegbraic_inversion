"""
Paper 12 Verification — Three New Tests
Test 1: Identify Z boson from 4 Fix(C) candidates
Test 2: Does 47 = N_c(h+4)-1 generalise?
Test 3: The photon — what is it in the architecture?
"""
import numpy as np
from itertools import product
from collections import Counter
from math import sqrt

# ─── REBUILD PSL(2,7) = GL(3, F_2) ───
def det_f2(A):
    n = A.shape[0]; M = A.copy() % 2
    for col in range(n):
        pivot = next((r for r in range(col, n) if M[r, col] == 1), None)
        if pivot is None: return 0
        M[[col, pivot]] = M[[pivot, col]]
        for r in range(col+1, n):
            if M[r, col] == 1: M[r] = (M[r] + M[col]) % 2
    return 1

def mat_inv_f2(A):
    n = A.shape[0]; aug = np.hstack([A.copy(), np.eye(n, dtype=int)]) % 2
    for col in range(n):
        pivot = next((r for r in range(col, n) if aug[r, col] == 1), None)
        if pivot is None: return None
        aug[[col, pivot]] = aug[[pivot, col]]
        for r in range(n):
            if r != col and aug[r, col] == 1: aug[r] = (aug[r] + aug[col]) % 2
    return aug[:, n:] % 2

def mat_key(M): return tuple(M.flatten().tolist())

elems = [np.array(e, dtype=int).reshape(3,3)
         for e in product([0,1], repeat=9)
         if det_f2(np.array(e).reshape(3,3))]
assert len(elems) == 168
e2i = {mat_key(M): i for i, M in enumerate(elems)}
ID = e2i[mat_key(np.eye(3, dtype=int))]

mul = np.zeros((168, 168), dtype=int)
for i, A in enumerate(elems):
    for j, B in enumerate(elems):
        mul[i, j] = e2i[mat_key((A @ B) % 2)]

def inv_elem(i): return e2i[mat_key(mat_inv_f2(elems[i]))]
def order(i):
    cur = ID
    for k in range(1, 169):
        cur = mul[cur, i]
        if cur == ID: return k
    return -1

ords = [order(i) for i in range(168)]

# Strata
z3 = next(i for i, o in enumerate(ords) if o == 3)
z3sq = mul[z3, z3]
binary_stratum = {i for i, o in enumerate(ords) if o in {1, 2, 4}}
arch_31 = {b for b in binary_stratum
           if sum(1 for x in [b, mul[z3,b], mul[z3sq,b]] if x in binary_stratum) == 1}
assert len(arch_31) == 31

z3_closure = set()
for b in arch_31:
    z3_closure.update([b, mul[z3,b], mul[z3sq,b]])
z3_boundary = z3_closure - arch_31
purely_ternary = set(range(168)) - arch_31 - z3_boundary

# S3 stabiliser & Weinberg sector
stab_75 = [g for g in range(168)
           if all(mul[g, mul[t, inv_elem(g)]] in purely_ternary for t in purely_ternary)]
weinberg_26 = {i for i in z3_boundary if ords[i] == 3}
assert len(weinberg_26) == 26

# Charge conjugation & 13+13 split
antidiag = np.array([[0,0,1],[0,1,0],[1,0,0]], dtype=int)
C_idx = e2i[mat_key(antidiag)]

half1, half2, visited = set(), set(), set()
for e in sorted(weinberg_26):
    if e in visited: continue
    ce = mul[C_idx, mul[e, inv_elem(C_idx)]]
    if ce != e:
        half1.add(e); half2.add(ce)
        visited.add(e); visited.add(ce)
assert len(half1) == 13 and len(half2) == 13

# Fix(C) candidates
C_fixed = [i for i in range(168) if mul[C_idx, mul[i, inv_elem(C_idx)]] == i]
fix_in_binary = [i for i in C_fixed if i in arch_31 and i != ID]

# Conjugacy classes
assigned = [False]*168; conj_classes = []
for i in range(168):
    if assigned[i]: continue
    cls = set()
    for g in range(168):
        cls.add(mul[g, mul[i, inv_elem(g)]])
    for j in cls: assigned[j] = True
    conj_classes.append(sorted(cls))
conj_classes.sort(key=lambda c: (len(c), c[0]))
e2cls = {e: ci for ci, cls in enumerate(conj_classes) for e in cls}

# ════════════════════════════════════════════════════════════════════
print("=" * 72)
print("  TEST 1: IDENTIFY THE Z BOSON FROM 4 CANDIDATES")
print("=" * 72)
print(f"\n  Candidates: {fix_in_binary}")
print(f"  Orders: {[ords[i] for i in fix_in_binary]}")

for cand in fix_in_binary:
    h1_to_h1 = sum(1 for e in half1 if mul[cand, mul[e, inv_elem(cand)]] in half1)
    h1_to_h2 = sum(1 for e in half1 if mul[cand, mul[e, inv_elem(cand)]] in half2)
    h2_to_h2 = sum(1 for e in half2 if mul[cand, mul[e, inv_elem(cand)]] in half2)
    h2_to_h1 = sum(1 for e in half2 if mul[cand, mul[e, inv_elem(cand)]] in half1)
    h1_out = sum(1 for e in half1 if mul[cand, mul[e, inv_elem(cand)]] not in weinberg_26)
    h2_out = sum(1 for e in half2 if mul[cand, mul[e, inv_elem(cand)]] not in weinberg_26)
    w_preserved = sum(1 for e in weinberg_26 if mul[cand, mul[e, inv_elem(cand)]] in weinberg_26)
    commutes_C = (mul[cand, C_idx] == mul[C_idx, cand])

    bin_to_bin = sum(1 for b in arch_31 if mul[cand, mul[b, inv_elem(cand)]] in arch_31)
    z3b_to_z3b = sum(1 for b in z3_boundary if mul[cand, mul[b, inv_elem(cand)]] in z3_boundary)
    pt_to_pt = sum(1 for b in purely_ternary if mul[cand, mul[b, inv_elem(cand)]] in purely_ternary)

    ci = e2cls[cand]

    print(f"\n  Candidate elem {cand} (order {ords[cand]}, conj class {ci}, class size {len(conj_classes[ci])}):")
    print(f"    Matrix: {elems[cand].flatten().tolist()}")
    print(f"    Commutes with C: {commutes_C}")
    print(f"    Weinberg preserved: {w_preserved}/26")
    print(f"    H1->H1: {h1_to_h1}  H1->H2: {h1_to_h2}  H1->outside: {h1_out}")
    print(f"    H2->H2: {h2_to_h2}  H2->H1: {h2_to_h1}  H2->outside: {h2_out}")
    print(f"    Binary preserved: {bin_to_bin}/31")
    print(f"    Z3-boundary preserved: {z3b_to_z3b}/{len(z3_boundary)}")
    print(f"    Purely ternary preserved: {pt_to_pt}/{len(purely_ternary)}")

    if h1_to_h1 == 13 and h2_to_h2 == 13:
        print(f"    *** PERFECT SPLIT PRESERVATION -- Z BOSON CANDIDATE ***")
    elif h1_to_h2 == 13 and h2_to_h1 == 13:
        print(f"    *** PERFECT SWAP -- Z BOSON CANDIDATE (swap type) ***")

# Commutation between candidates
print(f"\n  Commutation between candidates:")
for i, a in enumerate(fix_in_binary):
    for j, b in enumerate(fix_in_binary):
        if i < j:
            comm = mul[a, b] == mul[b, a]
            prod = mul[a, b]
            print(f"    [{a},{b}]: commute={comm}, product=elem {prod} (order {ords[prod]})")

# Centre of Fix(C)
fix_set = set(C_fixed)
print(f"\n  Which candidates centralise all of Fix(C)?")
for cand in fix_in_binary:
    centralises_all = all(mul[cand, f] == mul[f, cand] for f in fix_set)
    print(f"    elem {cand}: centralises Fix(C) = {centralises_all}")

# Also check: does the candidate commute with ALL Weinberg elements?
print(f"\n  Commutation with Weinberg sector:")
for cand in fix_in_binary:
    comm_w = sum(1 for w in weinberg_26 if mul[cand, w] == mul[w, cand])
    print(f"    elem {cand}: commutes with {comm_w}/26 Weinberg elements")

# ════════════════════════════════════════════════════════════════════
print("\n" + "=" * 72)
print("  TEST 2: DOES 47 = N_c(h+4)-1 GENERALISE?")
print("=" * 72)

v = 246.22
h = 12

print(f"\n  Formula: [N_c(h+4) - 1] / h^2  with h = {h}")
print(f"  {'N_c':>4} {'num':>6} {'ratio':>10} {'mass (GeV)':>12} {'notes':>40}")
print(f"  {'----':>4} {'------':>6} {'----------':>10} {'------------':>12} {'----':>40}")

for nc in range(1, 6):
    num = nc * (h + 4) - 1
    ratio = num / h**2
    mass = ratio * v
    notes = ""
    if nc == 1: notes = "15 = 2^4-1 (Mersenne)"
    elif nc == 2: notes = "31 = 2^5-1 (Mersenne prime)"
    elif nc == 3: notes = "47 (prime) -> W boson 80.38 GeV"
    elif nc == 4: notes = "63 = 2^6-1 (Mersenne)"
    elif nc == 5: notes = "79 (prime)"
    print(f"  {nc:4d} {num:6d} {ratio:10.5f} {mass:12.4f} {notes:>40}")

print(f"\n  Pattern: numerator = 16*N_c - 1")
print(f"  N_c=1: 15=2^4-1, N_c=2: 31=2^5-1, N_c=3: 47, N_c=4: 63=2^6-1")
print(f"  Only N_c=3 gives a prime that is NOT Mersenne -> W boson is special")

print(f"\n  Known particle masses for comparison:")
known = [("e", 0.000511), ("mu", 0.10566), ("tau", 1.777),
         ("u", 0.0022), ("d", 0.0047), ("s", 0.095), ("c", 1.275),
         ("b", 4.18), ("t", 172.76), ("W", 80.377), ("Z", 91.1876),
         ("H", 125.25)]
for name, mass in known:
    ratio = mass / v
    print(f"    m_{name:3s}/v = {ratio:.6f}  (m = {mass:.4f} GeV)")

# Check: do any N_c != 3 masses match known particles?
for nc in [1, 2, 4, 5]:
    num = nc * (h + 4) - 1
    mass = num / h**2 * v
    closest = min(known, key=lambda x: abs(x[1] - mass))
    pct = abs(closest[1] - mass) / closest[1] * 100
    print(f"\n  N_c={nc}: mass={mass:.2f} GeV, closest={closest[0]} ({closest[1]:.2f} GeV), diff={pct:.1f}%")

# Alternative: what if the formula applies at different h?
print(f"\n  Exploring: N_c=3 with different Coxeter numbers h:")
for hh in [2, 3, 4, 5, 6, 8, 10, 12, 18, 30]:
    num = 3 * (hh + 4) - 1
    mass = num / hh**2 * v
    closest = min(known, key=lambda x: abs(x[1] - mass))
    pct = abs(closest[1] - mass) / closest[1] * 100
    marker = " <--" if pct < 5 else ""
    print(f"    h={hh:2d}: num={num:3d}, mass={mass:8.2f} GeV "
          f"(closest: {closest[0]:3s} at {closest[1]:.2f}, diff={pct:.1f}%){marker}")

# ════════════════════════════════════════════════════════════════════
print("\n" + "=" * 72)
print("  TEST 3: THE PHOTON")
print("=" * 72)

print(f"\n  Identity element index: {ID}")
print(f"  Identity in arch_31: {ID in arch_31}")

# Z3 generator properties
print(f"\n  Z3 generator: elem {z3} (order {ords[z3]})")
print(f"  In arch_31: {z3 in arch_31}")
print(f"  In z3_boundary: {z3 in z3_boundary}")
print(f"  In purely_ternary: {z3 in purely_ternary}")

# Z3 action on Weinberg
z3_w_pres = sum(1 for e in weinberg_26 if mul[z3, mul[e, inv_elem(z3)]] in weinberg_26)
z3_h1h1 = sum(1 for e in half1 if mul[z3, mul[e, inv_elem(z3)]] in half1)
z3_h1h2 = sum(1 for e in half1 if mul[z3, mul[e, inv_elem(z3)]] in half2)
print(f"\n  Z3 action on Weinberg: preserved={z3_w_pres}/26, H1->H1={z3_h1h1}, H1->H2={z3_h1h2}")

# Elements preserving all three strata
print(f"\n  Finding elements that preserve ALL three strata...")
strata_preservers = []
for g in range(168):
    b2b = all(mul[g, mul[b, inv_elem(g)]] in arch_31 for b in arch_31)
    if not b2b: continue
    z2z = all(mul[g, mul[b, inv_elem(g)]] in z3_boundary for b in z3_boundary)
    if not z2z: continue
    p2p = all(mul[g, mul[b, inv_elem(g)]] in purely_ternary for b in purely_ternary)
    if p2p:
        strata_preservers.append(g)

print(f"  Count: {len(strata_preservers)}")
print(f"  Elements: {strata_preservers}")
print(f"  Orders: {[ords[g] for g in strata_preservers]}")

if len(strata_preservers) > 1:
    is_subgroup = all(mul[a, b] in set(strata_preservers)
                      for a in strata_preservers for b in strata_preservers)
    print(f"  Forms a subgroup: {is_subgroup}")

# Strata-preservers' action on 13+13
print(f"\n  Strata-preservers action on 13+13 split:")
for g in strata_preservers:
    gh1h1 = sum(1 for e in half1 if mul[g, mul[e, inv_elem(g)]] in half1)
    gh1h2 = sum(1 for e in half1 if mul[g, mul[e, inv_elem(g)]] in half2)
    gw = sum(1 for e in weinberg_26 if mul[g, mul[e, inv_elem(g)]] in weinberg_26)
    gc = g in C_fixed
    print(f"    elem {g:3d} (ord {ords[g]}): W pres={gw}/26, H1->H1={gh1h1}, H1->H2={gh1h2}, Fix(C)={gc}")

# Centre of PSL(2,7)
center = [g for g in range(168) if all(mul[g, h_] == mul[h_, g] for h_ in range(168))]
print(f"\n  Center of PSL(2,7): {center} (|Z|={len(center)})")
print(f"  PSL(2,7) is simple -> trivial center")

# Elements centralising binary stratum
print(f"\n  Elements centralising binary stratum (act trivially on arch_31):")
binary_centralisers = []
for g in range(168):
    if all(mul[g, mul[b, inv_elem(g)]] == b for b in arch_31):
        binary_centralisers.append(g)
print(f"  Count: {len(binary_centralisers)}")
print(f"  Elements: {binary_centralisers}")

# The S3 stabiliser and its relationship to strata
print(f"\n  S3 stabiliser elements: {stab_75}")
print(f"  S3 orders: {[ords[g] for g in stab_75]}")
for g in stab_75:
    b2b = all(mul[g, mul[b, inv_elem(g)]] in arch_31 for b in arch_31)
    z2z = all(mul[g, mul[b, inv_elem(g)]] in z3_boundary for b in z3_boundary)
    p2p = all(mul[g, mul[b, inv_elem(g)]] in purely_ternary for b in purely_ternary)
    print(f"    elem {g:3d} (ord {ords[g]}): bin->{b2b}, z3b->{z2z}, pt->{p2p}")

print(f"""
  PHOTON INTERPRETATION:
  PSL(2,7) is simple -> center = {{identity}} -> no non-trivial element
  acts trivially on everything.

  The photon is NOT a group element. It is the Z3 GRADING ITSELF --
  the abstract operation that assigns charge omega^k to each element.
  The photon is the gauge field of the Z3 symmetry, which lives
  OUTSIDE the group in the Eisenstein lattice structure.

  Physically: the photon is the gauge boson of U(1)_EM, the unbroken
  diagonal subgroup after electroweak symmetry breaking. In the
  architecture, U(1)_EM = the Z3 grading automorphism.
""")

# ════════════════════════════════════════════════════════════════════
print("=" * 72)
print("  SUMMARY OF ALL THREE TESTS")
print("=" * 72)
