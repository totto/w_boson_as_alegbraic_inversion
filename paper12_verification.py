"""
paper12_verification.py
=======================
Verification tests for Paper 12 claims and new predictions.
Tests:
1. Z boson mass from sin^2(theta_W) = 3/13 and m_W = 47v/144
2. Why do other 20 involutions score 9/13? Is 9 = N_c^2?
3. What subgroup do the 26 Weinberg elements generate?
4. Complete Fano fixed-point distribution across Half 1 and Half 2
5. Action of 26 on binary stratum (arch_31)
6. Where is the Z boson? (self-conjugate element -- not in 26)
"""
import numpy as np
from itertools import product
from collections import Counter, defaultdict
from math import sqrt, gcd

print("=" * 72)
print("  PAPER 12 VERIFICATION TESTS")
print("=" * 72)

# -------------------------------------------------------------------------
# REBUILD PSL(2,7) = GL(3, F_2)
# -------------------------------------------------------------------------

def det_f2(A):
    n = A.shape[0]
    M = A.copy() % 2
    for col in range(n):
        pivot = next((r for r in range(col, n) if M[r, col] == 1), None)
        if pivot is None: return 0
        M[[col, pivot]] = M[[pivot, col]]
        for r in range(col+1, n):
            if M[r, col] == 1: M[r] = (M[r] + M[col]) % 2
    return 1

def mat_inv_f2(A):
    n = A.shape[0]
    aug = np.hstack([A.copy(), np.eye(n, dtype=int)]) % 2
    for col in range(n):
        pivot = next((r for r in range(col, n) if aug[r, col] == 1), None)
        if pivot is None: return None
        aug[[col, pivot]] = aug[[pivot, col]]
        for r in range(n):
            if r != col and aug[r, col] == 1:
                aug[r] = (aug[r] + aug[col]) % 2
    return aug[:, n:] % 2

def mat_key(M): return tuple(M.flatten().tolist())

elems = [np.array(e, dtype=int).reshape(3,3)
         for e in product([0,1], repeat=9)
         if det_f2(np.array(e).reshape(3,3))]
assert len(elems) == 168

e2i  = {mat_key(M): i for i, M in enumerate(elems)}
ID   = e2i[mat_key(np.eye(3, dtype=int))]

mul = np.zeros((168, 168), dtype=int)
for i, A in enumerate(elems):
    for j, B in enumerate(elems):
        mul[i, j] = e2i[mat_key((A @ B) % 2)]

def inv_e(i): return e2i[mat_key(mat_inv_f2(elems[i]))]

def order(i):
    cur = ID
    for k in range(1, 169):
        cur = mul[cur, i]
        if cur == ID: return k
    return -1

ords = [order(i) for i in range(168)]

# Conjugacy classes
assigned = [False] * 168
conj_classes = []
for i in range(168):
    if assigned[i]: continue
    cls = set()
    for g in range(168):
        cls.add(mul[g, mul[i, inv_e(g)]])
    for j in cls: assigned[j] = True
    conj_classes.append(sorted(cls))
conj_classes.sort(key=lambda c: (len(c), c[0]))
e2cls = {e: ci for ci, cls in enumerate(conj_classes) for e in cls}

# Strata
z3   = next(i for i, o in enumerate(ords) if o == 3)
z3sq = mul[z3, z3]
binary_stratum = {i for i, o in enumerate(ords) if o in {1, 2, 4}}
arch_31 = {b for b in binary_stratum
           if sum(1 for x in [b, mul[z3,b], mul[z3sq,b]]
                  if x in binary_stratum) == 1}
assert len(arch_31) == 31
z3_closure = set()
for b in arch_31:
    z3_closure.update([b, mul[z3,b], mul[z3sq,b]])
z3_boundary    = z3_closure - arch_31
ternary_ess    = set(range(168)) - arch_31
purely_ternary = ternary_ess - z3_boundary

# S_3 stabiliser
stab_75 = [g for g in range(168)
           if all(mul[g, mul[t, inv_e(g)]] in purely_ternary
                  for t in purely_ternary)]
assert len(stab_75) == 6

# Weinberg sector (26 order-3 Z_3-boundary elements)
weinberg_26 = {i for i in z3_boundary if ords[i] == 3}
assert len(weinberg_26) == 26

# S_3 involutions
s3_involutions = [g for g in stab_75 if ords[g] == 2]
assert len(s3_involutions) == 3

# The canonical charge-conjugation involution (the one scoring 13/13)
# Identify by matrix: antidiagonal [[0,0,1],[0,1,0],[1,0,0]]
antidiag = np.array([[0,0,1],[0,1,0],[1,0,0]], dtype=int)
C_idx = e2i[mat_key(antidiag)]
assert ords[C_idx] == 2, f"Antidiagonal element has order {ords[C_idx]}, expected 2"

# Reconstruct the 13+13 split under C
half1 = set()
half2 = set()
visited = set()
for e in sorted(weinberg_26):
    if e in visited: continue
    ce = mul[C_idx, mul[e, inv_e(C_idx)]]
    if ce == e:
        print(f"WARNING: Fixed point found: {e}")
    else:
        half1.add(e)
        half2.add(ce)
        visited.add(e)
        visited.add(ce)

print(f"\n  Setup complete: |Half 1| = {len(half1)}, |Half 2| = {len(half2)}")
assert len(half1) == 13 and len(half2) == 13


# -------------------------------------------------------------------------
# TEST 1: Z BOSON MASS
# -------------------------------------------------------------------------
print("\n" + "=" * 72)
print("  TEST 1: Z BOSON MASS PREDICTION")
print("=" * 72)

v      = 246.22  # Higgs vev (GeV)
h      = 12      # Coxeter number
N_c    = 3
h_plus = h + 1   # = 13

sin2_theta_W = N_c / h_plus          # = 3/13
cos2_theta_W = 1 - sin2_theta_W      # = 10/13
m_W          = v * 47 / (h**2)       # = 47v/144

m_Z_pred = m_W / sqrt(cos2_theta_W)
m_Z_meas = 91.1876  # GeV (PDG 2024)

print(f"\n  sin^2(theta_W) = {N_c}/{h_plus} = {sin2_theta_W:.5f}")
print(f"  cos^2(theta_W) = 1 - 3/13 = 10/13 = {cos2_theta_W:.5f}")
print(f"  cos(theta_W) = sqrt(10/13) = {sqrt(cos2_theta_W):.6f}")

print(f"\n  m_W = 47v/144 = {m_W:.4f} GeV")
print(f"  m_Z = m_W / cos(theta_W) = {m_W:.4f} / {sqrt(cos2_theta_W):.6f}")
print(f"  m_Z predicted = {m_Z_pred:.4f} GeV")
print(f"  m_Z measured  = {m_Z_meas:.4f} GeV")
print(f"  Difference    = {abs(m_Z_pred - m_Z_meas):.4f} GeV")
print(f"  Match         = {abs(m_Z_pred - m_Z_meas)/m_Z_meas*100:.3f}%")

print(f"\n  m_Z/v = 47*sqrt(13) / (144*sqrt(10))")
print(f"       = {47*sqrt(13)/(144*sqrt(10)):.6f}")

# Ratio m_Z/m_W
print(f"\n  m_Z/m_W = {m_Z_pred/m_W:.6f}")
print(f"  1/cos(theta_W) = sqrt(13/10) = {sqrt(13/10):.6f}")

# -------------------------------------------------------------------------
# TEST 2: INVOLUTION SCORING -- IS IT ALWAYS 9 = N_c^2?
# -------------------------------------------------------------------------
print("\n" + "=" * 72)
print("  TEST 2: INVOLUTION SCORING -- IS 9 = N_c^2?")
print("=" * 72)

all_involutions = [i for i, o in enumerate(ords) if o == 2]
assert len(all_involutions) == 21

print(f"\n  Scoring all 21 involutions on the 13+13 split:")
print(f"  (Score = how many elements of Half 1 have their C-image in Half 2)")
print()

score_distribution = Counter()
score_13_involutions = []
for inv_elem in all_involutions:
    score = sum(1 for e in half1 if mul[inv_elem, mul[e, inv_e(inv_elem)]] in half2)
    score_distribution[score] += 1
    if score == 13:
        score_13_involutions.append(inv_elem)
    in_s3 = inv_elem in stab_75
    print(f"  Inv {inv_elem:3d}: score {score:2d}/13  S3={in_s3}")

print(f"\n  Score distribution: {dict(sorted(score_distribution.items()))}")
print(f"  Involutions scoring 13/13: {score_13_involutions}")
print(f"  N_c^2 = {N_c**2}")
print(f"  All non-13 scores: {set(s for s in score_distribution if s != 13)}")
is_nc2 = all(s == 13 or s == N_c**2 for s in score_distribution)
print(f"  Is the non-perfect score always 9 = N_c^2? {is_nc2}")


# -------------------------------------------------------------------------
# TEST 3: SUBGROUP GENERATED BY THE 26
# -------------------------------------------------------------------------
print("\n" + "=" * 72)
print("  TEST 3: SUBGROUP GENERATED BY THE 26 WEINBERG ELEMENTS")
print("=" * 72)

def subgroup_generated_by(generators, mul_table, identity):
    subgroup = {identity}
    queue = list(generators)
    while queue:
        g = queue.pop()
        if g not in subgroup:
            subgroup.add(g)
        new_elems = set()
        for h_elem in list(subgroup):
            for x in [mul_table[g, h_elem], mul_table[h_elem, g]]:
                if x not in subgroup:
                    new_elems.add(x)
        for x in new_elems:
            subgroup.add(x)
            queue.append(x)
    return frozenset(subgroup)

print(f"\n  Generating subgroup from all 26 Weinberg elements...")
gen_26 = subgroup_generated_by(list(weinberg_26), mul, ID)
print(f"  |<26 Weinberg elements>| = {len(gen_26)}")

n = len(gen_26)
ord_dist = dict(sorted(Counter(ords[g] for g in gen_26).items()))
print(f"  Order distribution: {ord_dist}")

known_groups = {
    1: "trivial", 3: "Z3", 6: "S3", 7: "Z7",
    12: "A4", 24: "SL(2,3) = P24", 56: "order 56",
    168: "PSL(2,7)"
}
print(f"  Group of order {n}: {known_groups.get(n, 'unknown')}")

if n == 168:
    print(f"  The 26 Weinberg elements GENERATE the full PSL(2,7)")

# Try pairs
print(f"\n  Subgroup sizes from pairs of Weinberg elements (sample):")
pair_sizes = Counter()
w_list = sorted(weinberg_26)
for i in range(min(8, len(w_list))):
    for j in range(i+1, min(8, len(w_list))):
        sg = subgroup_generated_by([w_list[i], w_list[j]], mul, ID)
        pair_sizes[len(sg)] += 1
print(f"  {dict(sorted(pair_sizes.items()))}")


# -------------------------------------------------------------------------
# TEST 4: FANO FIXED-POINT DISTRIBUTION
# -------------------------------------------------------------------------
print("\n" + "=" * 72)
print("  TEST 4: FANO FIXED-POINT DISTRIBUTION")
print("=" * 72)

fano_points = []
for bits in product([0,1], repeat=3):
    if any(b for b in bits):
        fano_points.append(np.array(bits, dtype=int))
assert len(fano_points) == 7
fano_labels = [''.join(map(str, fp.tolist())) for fp in fano_points]

def fixed_fano_point(elem_idx):
    M = elems[elem_idx]
    fixed = []
    for fp, label in zip(fano_points, fano_labels):
        image = (M @ fp) % 2
        if np.array_equal(image, fp):
            fixed.append(label)
    return fixed

h1_fixed = Counter()
for e in sorted(half1):
    fixed = fixed_fano_point(e)
    h1_fixed.update(fixed)

h2_fixed = Counter()
for e in sorted(half2):
    fixed = fixed_fano_point(e)
    h2_fixed.update(fixed)

print(f"\n  Fixed-point frequency in Half 1 (W+):")
for pt in fano_labels:
    print(f"    {pt}: {h1_fixed[pt]} times")

print(f"\n  Fixed-point frequency in Half 2 (W-):")
for pt in fano_labels:
    print(f"    {pt}: {h2_fixed[pt]} times")

print(f"\n  Identical distributions? {h1_fixed == h2_fixed}")

total_fixed = h1_fixed + h2_fixed
print(f"\n  Total across all 26:")
for pt in fano_labels:
    print(f"    {pt}: {total_fixed[pt]} (H1:{h1_fixed[pt]}, H2:{h2_fixed[pt]})")


# -------------------------------------------------------------------------
# TEST 5: ACTION OF THE 26 ON BINARY STRATUM
# -------------------------------------------------------------------------
print("\n" + "=" * 72)
print("  TEST 5: ACTION OF 26 ON BINARY STRATUM (arch_31)")
print("=" * 72)

w_on_binary = {}
for w in sorted(weinberg_26):
    images_in_binary = sum(1 for b in arch_31
                           if mul[w, mul[b, inv_e(w)]] in arch_31)
    w_on_binary[w] = images_in_binary

binary_counts = Counter(w_on_binary.values())
print(f"\n  Distribution of 'binary preserved' counts under Weinberg conjugation:")
for count, freq in sorted(binary_counts.items()):
    print(f"    {count}/31 binary preserved: {freq} Weinberg elements")

h1_binary = sorted(w_on_binary[w] for w in half1)
h2_binary = sorted(w_on_binary[w] for w in half2)
print(f"\n  Half 1 (W+): {h1_binary}")
print(f"  Half 2 (W-): {h2_binary}")
print(f"  Mean H1: {sum(h1_binary)/len(h1_binary):.2f}")
print(f"  Mean H2: {sum(h2_binary)/len(h2_binary):.2f}")


# -------------------------------------------------------------------------
# TEST 6: WHERE IS THE Z BOSON?
# -------------------------------------------------------------------------
print("\n" + "=" * 72)
print("  TEST 6: THE Z BOSON -- SELF-CONJUGATE ELEMENT")
print("=" * 72)

print(f"\n  The Z boson is self-conjugate (Z = Z-bar).")
print(f"  In group theory: z is FIXED by charge conjugation C.")
print(f"  C has zero fixed points on the 26 Weinberg elements.")
print(f"  So the Z boson is NOT in the Weinberg sector.")

C_fixed = [i for i in range(168) if mul[C_idx, mul[i, inv_e(C_idx)]] == i]
print(f"\n  Elements fixed by C: |Fix(C)| = {len(C_fixed)}")

fix_ord_dist = dict(sorted(Counter(ords[i] for i in C_fixed).items()))
print(f"  Order distribution of Fix(C): {fix_ord_dist}")

fix_in_binary = [i for i in C_fixed if i in arch_31]
fix_in_z3b    = [i for i in C_fixed if i in z3_boundary]
fix_in_pt     = [i for i in C_fixed if i in purely_ternary]

print(f"\n  Fixed elements by stratum:")
print(f"    Binary (arch_31): {len(fix_in_binary)}")
print(f"    Z3-boundary:      {len(fix_in_z3b)}")
print(f"    Purely ternary:   {len(fix_in_pt)}")

fix_in_z3b_ord3 = [i for i in fix_in_z3b if ords[i] == 3]
fix_in_z3b_ord7 = [i for i in fix_in_z3b if ords[i] == 7]
print(f"\n  Self-conjugate Z3-boundary elements:")
print(f"    Order 3 (Weinberg): {len(fix_in_z3b_ord3)} (expected 0)")
print(f"    Order 7 (roots):    {len(fix_in_z3b_ord7)}")


# -------------------------------------------------------------------------
# TEST 7: NUMERICAL PREDICTIONS SUMMARY
# -------------------------------------------------------------------------
print("\n" + "=" * 72)
print("  TEST 7: NUMERICAL PREDICTIONS AND 47 DECOMPOSITION")
print("=" * 72)

print(f"\n  Clarifying the 47 decomposition:")
print(f"    47 = N_c(h+1) + (N_c^2 - 1)")
print(f"       = 3*13 + 8 = 39 + 8 = 47")
print(f"    8 = dim(SU(3)) = N_c^2 - 1 = 9-1 = 8 (gluon count)")
print(f"    NOT dim(Im(O)) = 7")
print(f"")
print(f"  Cleaner form:")
print(f"    47 = N_c(h+1) + N_c^2 - 1")
print(f"       = N_c(h + 1 + N_c) - 1")
print(f"       = N_c(h + 4) - 1")
print(f"       = 3*16 - 1 = 48 - 1 = 47")
print(f"    m_W/v = [N_c(h+4) - 1] / h^2 = 47/144")

sin2_W = N_c / (h+1)
cos2_W = 1 - sin2_W
m_W    = v * 47 / h**2
m_Z    = m_W / sqrt(cos2_W)
m_g    = v / h**2

print(f"\n  All predictions:")
print(f"  sin^2(theta_W) = {sin2_W:.5f}  (meas 0.23122, {abs(sin2_W-0.23122)/0.23122*100:.2f}%)")
print(f"  m_W = {m_W:.4f} GeV  (meas 80.377, {abs(m_W-80.377)/80.377*100:.2f}%)")
print(f"  m_Z = {m_Z:.4f} GeV  (meas 91.1876, {abs(m_Z-91.1876)/91.1876*100:.3f}%)")
print(f"  m_glue = {m_g:.4f} GeV  (meas 1.710, {abs(m_g-1.710)/1.710*100:.2f}%)")
print(f"  m_Z/m_W = sqrt(13/10) = {sqrt(13/10):.6f}")


# -------------------------------------------------------------------------
# SUMMARY
# -------------------------------------------------------------------------
print("\n" + "=" * 72)
print("  SUMMARY")
print("=" * 72)
print(f"""
  Test 1 -- Z boson: m_Z = {m_Z:.2f} GeV ({abs(m_Z-91.1876)/91.1876*100:.2f}% match)
  Test 2 -- Involution scores: {dict(sorted(score_distribution.items()))}
            9 = N_c^2 as unique non-perfect score: {is_nc2}
  Test 3 -- <26 Weinberg> generates group of order {len(gen_26)}
  Test 4 -- H1/H2 fixed-point distributions identical: {h1_fixed == h2_fixed}
  Test 5 -- Binary preservation mean: H1={sum(h1_binary)/13:.1f}, H2={sum(h2_binary)/13:.1f}
  Test 6 -- |Fix(C)| = {len(C_fixed)}, Fix(C) in Weinberg = {len(fix_in_z3b_ord3)}
  Test 7 -- CORRECTION: 8 = dim(SU(3)) = N_c^2-1, not dim(Im(O))
            Cleanest form: m_W/v = [N_c(h+4)-1] / h^2
""")
