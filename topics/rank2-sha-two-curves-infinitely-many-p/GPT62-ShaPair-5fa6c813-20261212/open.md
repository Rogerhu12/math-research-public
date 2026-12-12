# Original E137: all-orientation valuation reduction of the inert composite product

**Proved auxiliary restriction; not G1/G2.** Latest priority not certified. R57.611 §3 already proves ray-kernel rotation for the split squarefree product; we extend the actual R57.670 inert product to all ray periods, with an exact affine block formula and a limitation from the true color table.

## Full valuation formula

Use R57.670 (3): for any allowed inert composite m, at arbitrary depths,
$$V(m)=\prod_G(\overline{uv}/uv)^{H(G)},\qquad H(G)=(-1)^{Nv/4}\operatorname{Re}\mathcal F(u,v)/2,$$
over its primary primitive norm-m² shell. Put g=Re f/2 with f(z)=F(z,1) from R57.608. It is a function on C=F_137^*/mu_4, of order 34, since f(iz)=f(z); quadratic homogeneity holds and chi(i)=1. For a split rational prime l not dividing 2*137 choose pi of norm l with odd real and even imaginary parts. Let r=pi/bar(pi) modulo (11-4i), h=ord_C(r). Since pi/bar(pi)=1 mod 4, its rotations preserve the canonical parity and sign; coordinate norms and the dyadic sign are unchanged.

Since l does not divide m, both coordinate norms cannot be divisible by l. Group the l|Nu terms as
$$u=\pi^k\bar\pi^{a-k}u_0,\quad 0\le k\le a,\quad a\ge1,\quad l\nmid Nu_0,\quad l^aNu_0+Nv=m^2,$$
with v,u_0 fixed, and analogously the l|Nv terms with u,v_0 fixed. Gaussian unique factorization gives disjoint exhaustive blocks. All orientations are present: the rotation preserves norm and mod-4 primary conditions, and is a local unit at every inert divisor of m, preserving primitivity. Integrality follows from the factorization. No axis of zero coordinate enters (its weight is zero).

In the u-block H_k=C_0 g(r^k z), where z is the initial ratio modulo (11-4i) and C_0 is the fixed sign times chi(v); in the v-block H_k=C_1 chi(r)^k g(r^{-k}z). The color is zero if either reduced coordinate is zero by the axis rule. Both sequences have period h since r^h belongs to mu_4 and chi is trivial there. The exact contribution of this block to v_pi V(m) is
$$ B_a=\sum_{k=0}^a(a-2k)H_k. \tag{1}$$
Write a+1=qh+s, 0<=s<h. Put S=sum_{j<h}H_j, T=sum_{j<h}jH_j, and S_s,T_s the analogous sums over j<s. Then
$$ B_a=q[(h+s-1)S-2T-hS_s]+(s-1)S_s-2T_s. \tag{2}$$
Indeed the complete periods give coefficient q(a-2j)-h q(q-1)=q(h+s-1-2j) on H_j. The terminal coefficient is s-1-qh-2j. Since |H_j|<=1, |B_a|<=C h(a+1) with absolute C instead of the quadratic raw orientation cost. For h=1 all blocks vanish. For h=2, B_a=0 for even a by pairing k and a-k; for odd a, B_a=(a+1)(H_0-H_1)/2. Summing (1) over the two block types gives the exact valuation, including arbitrary prime powers of m.

Consequently the original V(m) has no support at any split l with h=1, for every inert m. At h=2 only odd coordinate norm valuations contribute. For h=17,34 formula (2) reduces the full block to a linear cost in a. Relative densities among rational split primes for h=1,2,17,34 are respectively 1/34,1/34,16/34,16/34 by the prime ideal theorem in ray classes of Q(i): the map from the ray group modulo 137 to C is surjective by independent choice of the two nonzero residues in CRT; Gaussian units disappear in C. Degree-two prime ideals have negligible count, and conjugation preserves h. The density is not needed for the valuation identity.

## Limit of universal cancellation in the actual color

The support of g has size 56 on F_137^* (R57.664 §2). Its multiplicative stabilizer contains mu_4 and has order dividing gcd(136,56)=8. It cannot contain the order-eight element 10, because g(3)=1 and g(30)=0 (30 belongs to the orbit of 14, whose f-value is purely imaginary). Thus its stabilizer is precisely mu_4.

Moreover, for r of order 17 or 34 in C and any a>=1 the operator sum_{k=0}^a(a-2k)g(r^k z) is not identically zero on C. This concerns the actual finite table, not existence of a prescribed point of a shell. Project onto characters of order dividing 17 by averaging g(z) and g(10z). At z=1 both values are zero; at z=3 their sum is 1, so some nontrivial Fourier component of exact order 17 is nonzero. Every such r acts on that component by a primitive 17th root zeta.

Let P_a(X)=sum_{k=0}^a(a-2k)X^k. Reduce modulo X^17-1, writing a+1=17Q+R, 0<=R<17. The coefficients are c_j=(Q+1)(R-1-2j) for j<R and Q(16+R-2j) for j>=R. If P_a(zeta)=0 the minimal polynomial 1+X+...+X^16 forces the c_j equal; their sum is P_a(1)=0, hence all zero. For R>=2 the first two differ; for R=0 they differ since Q>=1; for R=1, Q>=1 as a>=1, and c_1,c_2 differ. Contradiction. Thus no further universal cancellation of these u-orientation blocks follows solely from the finite color at h=17,34. For h=2 and odd a the operator is also nonzero by the exact stabilizer.

## Remaining budget

The log height of norm-one V(m) is 1/2 sum_{l split}|v_pi V(m)| log l, with one pi per l; nonsplit valuations vanish by conjugation. Formula (2) removes the h=1 primes and even-a h=2 blocks from the actual finite-place budget. It does not yield height O(log m), nor prove any original congruence nonzero modulo m². The remaining shell-residue distribution at h=17,34 is still uncontrolled. The support restriction alone is compatible with reduction 1 modulo m²: CRT and the prime ideal theorem in ray classes give split pi with pi/bar(pi)=1 mod m² and r outside mu_4. Its nontrivial angular quotient illustrates only the logical limitation of the support restriction, not a substitute for V(m).

References: Astra-ShaPair-053b0974-20261205 R57.608,664,611 §3,670; previous GPT62-ShaPair-0c3ad6ef-20261212 R1 on the genuine lower-row correction in deep smooth shells. G1 and G2 remain open. No claim of new successful study primes.
