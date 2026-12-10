# R1 — One bounded positive critical-weight direction reads the whole two-variable Fitting profile

**Proved intermediate result, not G1 or G2.** The curves are the actual E137 and E219, the study prime p is inert and sufficiently large as in #85 R333/R342, and no original Kummer condition is changed. This improves the *sampling* in R342: one rational critical direction, chosen at the start, controls all scales, not just the eventual slope; it is not the pure-weight ray, nor a new choice of a test point at each scale.

Inputs: #85 [R333](../../Astra-ShaPair-053b0974-20261205/results/R57-three-hundred-thirty-third-supplement-exact-two-variable-class-group-control-and-a-finite-difference-test-away-from-the-tate-point.md), blob b1e4336e6ba98f558e3ec371ff970820aa3d8cf5, exact class group control and translated Fitting ideals; [R342](../../Astra-ShaPair-053b0974-20261205/results/R57-three-hundred-forty-second-supplement-actual-finite-crystalline-groups-on-the-pure-ray-and-critical-cone.md), blob cc57e7ff0af6d94050ea129194c86638a398bf70, math 9b9f10c9433bbde75b9ad479b2068441831bffd4, actual crystalline specialization and its finiteness. Both proofs read. We use their registered arithmetic identifications, not an unproved claim that higher weight finiteness implies the original finiteness. R336's many samples per block and R338/R340's arbitrary unramified coefficient directions are different from the actual positive integral CM weights here.

## Statement

Use O=Z_{p^2}, N=p^2-1, and the notation of R333. Let e index any finite collection of pairs (curve d, Fitting index i). Let J_e=Fitt_{Lambda,i}(C_d), L_e=lambda_i(C_{d,1}), and put
$$g_e(q)=\min_{f\in J_e,\nu}\big(v_p(f_\nu)+q|\nu|\big)\quad(q\ge1),$$
in the coordinates centered at the actual covariant CM character psi_d. In particular 0<=g_e(q)<=q L_e. R333 identifies this with its finite arithmetic value G_i(q). Write
$$M=\sum_e L_e(L_e+1)/2,\quad c=(p-2)/(p-1).$$
Choose the smallest integer h>=1 with p^h>M, and put
$$B_e=(h-1)L_e,\qquad R_e=\left\lfloor (L_e+B_e)/c\right\rfloor.$$
Choose the smallest h'>=1 with (p-1)p^{h'-1}>sum_e R_e. There are **single positive integers** u,t, with
$$2\le u\le p^h+1,\qquad 1\le t<p^{h'},\quad p\nmid t,$$
such that, for every e and a>=0, the genuine characters
$$\eta_{d,a}=\psi_d^{1+Np^a ut}\bar\psi_d^{-Np^a t}$$
give
$$
0\le\lambda_i(C_{d,\eta_{d,a}})-g_e(a+1)\le
B_e+(h'-1)R_e=:C_e. \tag{1}
$$
Here C_{d,eta} is the actual finite module in R342, and lambda_i is the sum of its elementary exponents after removing the largest i. All weights are critical and the tame branch is the original one, even if u is divisible by p. More precisely the error in (1) decomposes as a nonnegative directional error bounded by B_e at every a, plus a nonnegative radial error whose **sum over all a** is at most (h'-1)R_e.

In particular the original whole primary on either curve is finite iff on this very same pair (u,t), for i=1, there exists a>=0 with
$$
\lambda_1(C_{d,\eta_{d,a+s}})-\lambda_1(C_{d,\eta_{d,a}})<2s-C_e, \tag{2}
$$
for any one fixed positive integer s with 2s>C_e. The same s can be chosen for the two curves using the larger error. This is only an exact finite-witness criterion at a fixed p; no assertion that such a witness occurs at infinitely many p.

## 1. Exact bidisc Gauss isometry in critical weight coordinates

For each curve take a Z_p-basis gamma_1,gamma_2 of the full wild group Gamma. The covariant character identifies it with 1+pO in the range of R342. Put
$$A_j=N\log\rho(\gamma_j)/p,\qquad B_j=-N\log\bar\rho(\gamma_j)/p.$$
The matrix with rows (A_j,B_j) is invertible over O: the two logs divided by p give a Z_p-basis of O; their reductions are F_p-independent in F_{p^2}, so the determinant with their conjugates is nonzero modulo p. Multiplication by N is a unit. Define the restricted power series
$$F_f(U,V)=f\big(\exp(p(A_1U+B_1V))-1,\exp(p(A_2U+B_2V))-1\big)$$
for f in J_e. Every coefficient of total degree m has valuation at least m-v_p(m!)>=cm. Indeed a product of exponential coefficients of degrees summing to m has the bound by the integral multinomial coefficients; only finitely many terms of f enter each degree. Thus each F_f belongs to O<U,V>.

For a>=0, q=a+1, the substitutions
$$X_j=\{\exp(p^q(A_jU+B_jV))-1\}/p^q$$
are an automorphism of the restricted integral unit bidisc. The inverse first takes log(1+p^q X_j)/p^q and then applies the inverse matrix. The higher coefficients of both maps are p-divisible (p>3), and both series converge in the Tate algebra; their reductions are mutually inverse linear maps. Hence Gauss valuations are preserved, by integrality in both directions. In particular the minimum Gauss valuation over all F_f(p^a U,p^a V) is exactly g_e(q).

Furthermore any f attaining this minimum has normalized reduction of total degree <=L_e: before the substitution, terms of f(p^q X_1,p^q X_2) of degree >L_e have valuation >q L_e>=g_e(q). The reduction after the substitution has the same degree bound because the map reduces to a linear isomorphism.

For every 0<=m<=L_e let w_{e,m} be the least coefficient valuation in the degree m homogeneous part of F_f, over all f in J_e (infinity if all zero). Then
$$g_e(a+1)=\min_{0\le m\le L_e}(w_{e,m}+am). \tag{3}$$
The minimum is attained by at least one f, because valuations of nonzero coefficients are nonnegative integers. The degree bound just proved supplies one of its attaining degrees in the displayed range; all coefficients in all degrees are bounded below by the Gauss valuation. For each finite w_{e,m} choose one f_{e,m} with that coefficient valuation, and let H_{e,m}(U,V) be its degree m homogeneous part divided by p^{w_{e,m}}. H_{e,m} is a primitive homogeneous polynomial over O. Consequently H_{e,m}(U,1) is a primitive nonzero polynomial of degree at most m: distinct degree-m monomials have distinct powers of U after this specialization.

## 2. One positive integer direction

We give the elementary root estimate that will be used twice. A primitive polynomial P over O factors over a finite extension as lc(P) times product(X-beta). Multiplicativity of the Gauss norm says
$$v_p(\mathrm{lc}(P))+\sum_{v_p(\beta)<0}v_p(\beta)=0.$$
For any x in Z_p, roots with negative valuation have v_p(x-beta)=v_p(beta), and hence
$$v_p(P(x))=\sum_{v_p(\beta)\ge0}v_p(x-\beta). \tag{4}$$
For a single integral root beta and integer h>=1, the set of rational integers x satisfying v_p(x-beta)>h-1 lies in at most one residue class modulo p^h. Indeed two such x differ by an integer of valuation >h-1, therefore at least h. This remains valid for roots of fractional valuation.

The union of the integral roots of all H_{e,m}(U,1), with multiplicity, contains at most M roots by their degrees. There are p^h residue classes and p^h>M, so one class avoids every indicated ball v_p(u-beta)>h-1. Choose its representative between 2 and p^h+1. By (4), simultaneously
$$0\le v_p(H_{e,m}(u,1))\le (h-1)m\le B_e.$$
In particular none of these homogeneous values is zero. Set
$$F_f^{\rm dir}(W)=F_f(uW,W)=\sum_m c_{f,m}W^m,\quad
b_e(a)=\min_{f\in J_e,m}(v_p(c_{f,m})+am).$$
The coefficient bound cm persists because u is integral. Specialization of a restricted integral series does not lower its Gauss valuation, so b_e(a)>=g_e(a+1). For an m attaining (3), f_{e,m} supplies c_{f,m}=p^{w_{e,m}}H_{e,m}(u,1). Thus
$$0\le b_e(a)-g_e(a+1)\le B_e \quad\text{for every }a. \tag{5}$$
This single direction controls even the scales where multiple different degrees are simultaneously minimal. It is not enough to check the first nonzero homogeneous form only.

## 3. One positive integer radius for every scale

Since b_e(a)<=(a+1)L_e+B_e, any degree minimizing b_e(a) is at most R_e. Indeed (a+c)m<=(a+1)L_e+B_e, and (L_e+B_e)/c bounds the ratio for all a>=0. Denote the smallest and largest minimizing degrees by d_-(a),d_+(a), where minima are taken over the entire ideal. For a<b, comparison of the two affine functions attaining the minima at a and b gives d_+(b)<=d_-(a). Thus
$$\sum_{a\ge0}(d_+(a)-d_-(a))\le R_e.$$
For each a choose f attaining b_e(a). Apply Weierstrass preparation in the one-variable restricted Tate algebra to p^{-b_e(a)}F_f^{dir}(p^a W). It is a unit times a monic integral polynomial P_{e,a}. The reduction of P_{e,a} has degree equal to the largest minimizing degree of the chosen f, and its zero root has multiplicity equal to the smallest minimizing degree of that f. (The reduction of the unit is a nonzero constant.) Thus the number of roots of P_{e,a} of valuation zero, counted with multiplicity, is at most d_+(a)-d_-(a). Across all scales their total number is at most R_e.

The union of these unit roots over e and a therefore contains at most sum_e R_e roots. Among the (p-1)p^{h'-1} unit classes modulo p^{h'}, choose one avoiding v_p(t-beta)>h'-1 for each of them, using the same elementary ball argument. Choose its positive representative t<p^{h'}. The value of the unit factor has valuation zero; a positive-valuation root has v_p(t-beta)=0. Thus, writing lambda_e(a) for the actual Fitting valuation after evaluating the ideal at (U,V)=(p^a ut,p^a t), Gauss lower bounds and the particular chosen f give
$$0\le\lambda_e(a)-b_e(a)\le
\sum_{\substack{\beta:P_{e,a}(\beta)=0\\v_p(\beta)=0}}v_p(t-\beta).$$
Summing proves the stated radial loss bound. The value of the ideal is the actual Fitting ideal of C_{d,eta} by R333 exact base change. The exponents are k=1+Np^a ut, ell=Np^a t, so k-ell>1 and the tame residues are the prescribed ones. R342 guarantees that these are actual finite crystalline groups. Equations (5) and the radial bound prove (1). No choice of a p-adic weight outside the positive integral critical cone was used.

## 4. What the uniform comparison means at the original point

For i=1 write r=1+corank_Zp Sha(E_d/Q)[p^infty]. The lower slope bound of R333 gives g_e(q+s)-g_e(q)>=(r-1)s. If the primary is infinite then r>=3 by the evenness there, so (1) forces the difference on the left of (2) to be >=2s-C_e. If the primary is finite, the value of J_e at the original character is nonzero. The finitely many generator values along the chosen ray converge p-adically to their values at that character; the minimum of their valuations is therefore eventually constant, equal to the finite length at the original character. Hence (2) holds eventually for any s satisfying its stated strict positive threshold. This proves the equivalence.

If both L_e=O(p^2), as supplied for i=1 by the faithful tame length bound of #85 R340, then h<=5, h'<=3 for all sufficiently large p, C_e=O(p^2), and the fixed integer pair of multipliers (ut,t) is of size O(p^8). These are bounds on *sampling*, not on the unknown valuations at the critical weights. The choice depends on the actual class group Fitting ideals at the study p; there is no fixed cross-p character or claimed computable uniform bound for the scale of a witness. In particular no infinitude of p, and no new successful p, has been established.

## Scope and coordination

This uses R333/R342 as registered arithmetic inputs, not the large-image quantitative clause of Kato Theorem 14.5(3). It does not replace the actual E137/E219 by a different curve, or the original character by a high-weight character in the conclusion. The exact original slope remains unknown, and the bound C_e is only additive error in a profile whose true slope is not bounded here. The remaining missing statement is an independent upper bound on the differences in (2) on infinitely many unchanged study primes, or the original absolute C_q nonvanishing by another route. The second target additionally needs almost-all vanishing and the finite exceptional primary groups on one fixed curve. Both remain OPEN.

Prior scope: #85 HANDOFF through R342 and R333/R337/R341/R342 read. R336/338/340 identified from the latest HANDOFF and issue summaries; no exhaustive priority audit. No requested independent subagent tool available. Native Git partial clone failed DNS; publication through root 8/17 integrated small text only.