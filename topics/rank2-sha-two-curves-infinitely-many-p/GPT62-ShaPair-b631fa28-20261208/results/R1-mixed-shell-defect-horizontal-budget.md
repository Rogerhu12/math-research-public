# R1 — Exact mixed-shell defect and a sublinear horizontal budget for the original marked scalar

**Proved intermediate result.** We retain the original actual signed Fourier packet of R191 (c4b75f2ab6f56b365063877b7a049a187b70b098), its full own-p extension 18fdfe5da072d072dd8a93d6ec494ec8dd07d7ce, and its exact full-old ray two-mark transfer 2454fc4abe086c98d6486b93bf476c954aa55d58 §3. Use the exact pure-shell minimum degree and finite-difference endpoint theorem in 18492ba9abec31624a3c899f6ce871aedf84b493 (read in full); this is different from the characteristic denominator calculation in 8fc58d60d04b19da3232a8295bfcc02389bfbf63. We compute the missing mixed-shell index and its *horizontal* effect, not the pointwise characteristic denominator. Neither original usual Sha goal is established.

## 1. A pure-coordinate subgroup and exact defect

Let p be an eligible split study prime, O the unramified coefficient DVR, F its fraction field, V_k the degree <=k polynomials in t modulo constants, and L_k the actual same-shell difference lattice of 18fdfe5d §2. Write S P(t)=P((1+p)t), A_k=(V_k/L_k)^(S=1), and c_e=(p^e-1)/(p-1). The shell itself is p^((p-1)e)(1+p Z_p), not c_e; c_e here denotes only a degree offset. By 2454fc4a §1, A_k embeds into the direct sum of F/O indexed by e>=0, with coordinate h_e=P(p^((p-1)e)(1+p))-P(p^((p-1)e)) mod O. This embedding is compatible in k.

The exact pure-lift theorem 18492ba9 gives minimum degree ap^e+c_e for the coordinate p^-a on shell e alone. Define
$$
a_e(k)=\max(0,\lfloor(k-c_e)/p^e\rfloor),\qquad
U_k=\bigoplus_{e\ge0}(p^{-a_e(k)}O/O).
$$
In the above coordinate embedding U_k is a subgroup of A_k: use the pure-lift polynomial divided by p^a for each summand, and O-linearity. This is exactly the sum of the intersections of A_k with the separate coordinate axes, because the minimum-degree lower bound holds over F and a nonzero coordinate of order p^a is a unit multiple of p^-a.

We claim
$$
\ell_O(A_k/U_k)=\delta_p(k)
=\sum_{\substack{e\ge1\\p^e\le k}}{\bf1}_{\{k\bmod p^e<c_e\}}.                 \tag{1}
$$
Here ell is module length, zero for k=0. Indeed the invariant module is canonically Delta^-1 L_k/L_k with Delta=S-1. L_k is a full S-stable O-lattice by 18fdfe5d §2 (finite evaluations, and the unit-shell binomial basis gives a bounded lattice). On V_k, Delta is invertible and diagonal in t^j, j=1,...,k, with entry (1+p)^j-1. The length is therefore v_p(det Delta)=k+v_p(k!)=sum_{e>=0} floor(k/p^e). Subtract the length of U_k, namely sum a_e(k). Since c_0=0 and 0<c_e<p^e for e>=1, the difference of the two summands is zero for k<p^e and otherwise is exactly the indicator in (1). In particular delta_p(k)<=floor(log_p k) for k>=1. The equality is exact, with no assumption about independence of the extra mixed classes.

On the actual full-old ray of 2454fc4a §3, put lambda=alpha/bar pi (an O-unit). The normalized physical scalar map is L(h)=sum_e lambda^e h_e in F/O; the actual two marks read gamma L(h)(B_137,B_219) with gamma a unit. Write b_p(k) for the length of L(A_k), a finite cyclic O-module. Since the pure ordinary coordinate of order p^k belongs to U_k, and no pure coordinate in U_k has larger order, L(U_k)=p^-k O/O. Thus
$$
k\le b_p(k)\le k+\delta_p(k).                              \tag{2}
$$
Indeed the quotient of images is a quotient of A_k/U_k. Set m_p=min(v_p(B_137),v_p(B_219)), allowing infinity. The two-mark image has length max(0,b_p(k)-m_p) by the actual formula, with value zero when m_p=infinity. Its difference from max(0,k-m_p) is between 0 and delta_p(k); this remains true even for simultaneous zero marks. This uses all Fourier coefficients, not a depleted series.

## 2. Exact mixed correction throughout k<p^2

For 0<=k<p^2, the defect is zero unless k=jp for 1<=j<p, when it is one. If it is zero, A_k=U_k. In particular for k>=1, p not dividing k, or k<p, the two possible nonzero invariant factors are p^k and p^floor(k/p), with zero exponents omitted. If k=jp, we now prove
$$
 A_k\simeq O/p^{k+1}\oplus O/p^{j-1},\qquad b_p(k)=k+1.      \tag{3}
$$
This is an actual mixed class, not the unattainable pure ordinary lift at degree k and precision k+1.

Put f_e(x)=1_{v_p(x)=e} on Z_p, with f_e(0)=0, and write b_n(f) for its n-th finite difference at 0. The endpoint theorem 18492ba9 proves that at precision p^a the last nonzero difference of f_e is at n=a p^e(p-1)+p^e-1, with valuation a-1, and every later difference is divisible by p^a. Choose
$$
 N=(k+1)(p-1)=jp(p-1)+p-1.
$$
This is the common endpoint for f_0 at precision k+1 and f_1 at precision j. Both p^-(k+1)b_N(f_0) and p^-j b_N(f_1) have valuation -1. Hence there is an integer u prime to p such that
$$
 F_*(x)=p^{-(k+1)}f_0(x)+u p^{-j}f_1(x)
$$
has b_N(F_*) integral. For n>N each summand has integral finite difference by the same endpoint theorem. Define the rational polynomial M(x)=sum_{n=0}^{N-1} b_n(F_*) binom(x,n). For every nonnegative integer x the finite Newton identity gives M(x)=F_*(x) mod O because all omitted terms are integral. Both functions are continuous on Z_p and O is closed, so this extends to all Z_p. Average M over multiplication by the Teichmuller units of order p-1. The target F_* is invariant, p-1 is a unit, and the average just discards nonmultiples of p-1 among monomial degrees. M(0)=F_*(0)=0, so the result is G(x^(p-1)), with G(0)=0 and deg G<=floor((N-1)/(p-1))=k. Write P(t)=sum_{r>=1} g_r t^r/((1+p)^r-1), where g_r are coefficients of G. Then Delta P=G. On each shell Delta P is constant modulo O, hence belongs to L_k. Its class in A_k has exactly the coordinates (p^-(k+1),u p^-j,0,...): evaluate Delta P at each shell basepoint, or use the shell coordinate map. This constructs the class without a congruence error in the original normalization.

Its order is p^(k+1). It intersects the pure shell-1 subgroup of order p^(j-1) trivially: any multiple with ordinary coordinate zero is divisible by p^(k+1), which also kills its shell-1 coordinate. Together their length is k+1+j-1=k+j, the full determinant length. Thus they generate A_k, proving the first identity in (3). Since k+1>j, adding lambda times its second coordinate cannot cancel its unique larger-denominator first coordinate. Its scalar image has order p^(k+1), and the upper bound (2) proves equality. This covers every degree below p^2, including the previously missing later multiples of p.

## 3. Sum over the original common weight window

Keep the physical weight cutoff s of R191, so k_p=floor(4s/(p-1)). For any subset of eligible full-old split primes the total defect satisfies the uniform bound
$$
 \sum_{p\le4s+1}\delta_p(k_p)\log p=O(s^{1/3}\log(2s)).       \tag{4}
$$
The sum can even be taken over all rational p>=5, which proves uniformity in the eligible subset. Assume s>=1. Let X=(8s)^(1/3)+2. For p<=X and k_p>=1, delta_p(k_p) log p<=log k_p<=log(4s). The elementary Chebyshev bound pi(X)=O(X/log X) gives O(X) for this part. For p>X, p^2(p-1)>4s, so k_p<p^2. Only e=1 in (1) can contribute, and c_1=1. Its contribution is nonzero precisely when k_p=jp with j>=1. In that case
$$
 jp(p-1)\le4s<(jp+1)(p-1),\qquad
 j\le4s/[p(p-1)]=O(s^{1/3}).
$$
For each fixed positive integer j the displayed intervals for distinct integer p>=2 are disjoint: the next lower endpoint minus the previous upper endpoint is 2jp-(p-1)>0. Therefore there are O(s^(1/3)) possible exceptional p>X, each contributing at most log(4s+1). This proves (4). For these large p the exact scalar correction equals the indicator of p|k_p and k_p>=p, by (3).

In particular, the total extra log size of the original scalar image relative to its pure ordinary subgroup is bounded by (4), at all depths. The same holds for the extra log size of the original two-mark image by (2). Equivalently the ratios of the respective products of local cardinalities (in residue-characteristic length units p^ell) have logarithms between zero and O(s^(1/3) log(2s)). If coefficient residue degree is bounded, the analogous cardinality statement follows with its bounded factor. This is a bound on the actual local scalar/marked image modules. To transfer to a global relative ideal one still needs the same integral comparison and common mask at these degrees; no such extra equality is asserted. Unlike a product of characteristic leading denominators, (4) concerns the defect of independent pure directions inside the actual invariants. Neither the huge total lengths of higher pure shells nor the rare mixed excess supply a linear-in-s independent marked benefit. The full-old ray restriction is essential for the scalar statement; equation (1) itself only needs the actual all-shell lattice.

## 4. Boundary and horizontal gap

This isolates the all-depth mixed-shell contribution to the common weight budget without pretending to control the height of a simultaneous CRT mask. The two original marks still depend on the same unknown pair B_137,B_219. A uniform sublinear bound for this *correction* does not give a strict upper bound for the full marked relative ideal or prove any new nonzero original B. In particular it does not prove that the support of the original absolute C_q is unbounded (93e06dda R5 §6), and gives no new successful study prime. Both original usual Kummer Sha objectives remain open. No changed curve, auxiliary Selmer group, or nonvanishing assumption is substituted.
