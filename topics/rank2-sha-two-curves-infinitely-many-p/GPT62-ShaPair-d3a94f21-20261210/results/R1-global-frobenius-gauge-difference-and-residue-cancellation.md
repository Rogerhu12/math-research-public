# R1 — Global Frobenius difference of the two corrected-zeta gauges and exact cancellation of its old/T residues

2026-12-10. Local theorem on the two original curves. Neither Sha endpoint is proved. This connects the actual shifted division logarithm of 8c71a2e4/R1 (3cfda4933d65e295b813d7dd9d624b9d8fe39f8d, blob 26c11e2466defde152abfdec60de3b789ac8d4e9) to the finite homotopy primitive of 2ad0f95d/R1 (local proof in the previous session, reproduced as needed). It gives a common explicit correction for the first four true Newton digits, an exact mixed two-row determinant invariance, and the complete cancellation law for the *difference* of the old and T residues. It does not prove the remaining homotopy T residue is nonzero.

## 1. Fixed notation and global identity

Let d=137 or 219, D=d², E:y²=x³−Dx, T=(0,0), O the identity, p=4k+3≥7 a good prime. Set ω=dx/(2y), δ=d/ω, x_T(P)=x(P+T), y_T(P)=y(P+T). In characteristic zero put

$$u=-\frac{(-1)^{k+1}\binom{2k+2}{k+1}D^{k+1}}{2(p+1)},\quad
P_p^*=y\sum_{j=0}^k\binom{2k+1}{j}(-D)^jx^{2k-2j},\quad r_*=-P_p^*(P+T)/u.$$

Use bars for reductions; in characteristic p write r=bar(r_*), u=bar(u). Let

$$Z_h=-\sum_{j=0}^{p-2}\frac{(-1)^j r^{j+1}\delta^j x}{(j+1)!},\quad S_h=Z_h+y/x.$$

In characteristic zero let ψ_p be the usual odd division polynomial, ρ_p=δψ_p/(pψ_p). The division gauge of 8c71a2e4 is

$$S_d=\overline{-\frac{\rho_p(P+T)+u r_*^p}{p}},\qquad Z_d=S_d-y/x.$$

The subscript d on S_d denotes the division gauge, not a new curve. The cited full proof establishes integrality away from T and pole order ≤2p²−1 there, using the actual division polynomial and the p-rank-zero reduction. Its equations (1),(2),(7) are the only inputs here from that construction. The earlier local homotopy proof is not needed as a black box below.

**Theorem A.** In F_p(E) there is a unique rational H_p with

$$\boxed{S_d=S_h+r x_T^{p^2}+H_p^p,\qquad H_p=y_T\sum_{j=0}^{(p-1)/2}c_{j,p}x_T^{2j},\quad c_{j,p}\in\mathbf F_p,\quad c_{(p-1)/2,p}=u^{-1}.} \tag{1}$$

In particular the entire difference after the indicated derivative term has only (p+1)/2 Frobenius-root coefficients, and its only pole is T, of order exactly 2p+1. This is an identity on the actual curve, not just in a formal neighborhood or at old points.

Proof. At O take w=x^(-1/2) with y=−w^(-3)sqrt(1−Dw⁴). The polynomial bar(P_p^*) is the polar part of (y/x)^p at O, whose sole principal term is −w^(-p). Its derivative is regular globally and constant. At T that constant is −D binom(2k+1,k)(−D)^k=−u, by the elementary quadratic-character formula for 2 (also b73a4e19/R1, equation (2) and its preceding computation). Thus δr=1; r has a sole pole of order p at T and a simple zero at O. The p-fold iterate δ^p is a derivation killing r and hence zero by separability of F_p(E)/F_p(r). The kernel of δ is F_p(E)^p (the field has p-degree p). Also δ^(p−1)x is constant: it is in that kernel, has only O as possible pole of order at most p+1, and a nonconstant pth root would have a sole simple pole on a genus-one curve. Its value is u by Cartier(xω)=h_(k+1)ω, h_n=4^(-n)binom(2n,n)D^n, since the coefficient of w^(p−1) in xω is h_(k+1), and Wilson gives δ^(p−1)x=−h_(k+1)=u mod p. Equivalently this follows by evaluating the explicit derivative of the polar primitive. Differentiating the finite sum defining Z_h telescopes to δZ_h=−x−u r^(p−1). Directly δ(y/x)=x+D/x and x_T=−D/x; hence

$$\delta S_h=-x_T-u r^{p-1}.\tag{2}$$

The function S_h is regular at O: Z_h has principal part 1/w (or use (2) and the homotopy sum, each term of which has pole order at most one at O), and y/x has principal part −1/w. Its only possible pole is T of order at most p(p−1)−1: in the sum the last term has factor r^(p−1) but δ^(p−2)x is odd and vanishes at T; all earlier terms have pole bound p(p−2). Adding y/x does not increase this bound.

The classical sigma division identity implies exactly δρ_p=p(x−x∘[p]) in characteristic zero. Differentiating the integral division gauge on the affine complement of T and reducing gives

$$\delta S_d=x_T^{p^2}-x_T-u r^{p-1}.\tag{3}$$

Indeed E/F_p has trace zero by pairing x and −x in the character sum; Frobenius F satisfies F²=[−p], so x∘[p]=x^(p²). The derivative of u r_*^p/p is u r_*^(p−1)δr_* with integral reduction, not zero. This proves (3) even though one must divide the original expression before reducing. Subtract (2) and δ(r x_T^(p²))=x_T^(p²). The difference belongs to F_p(E)^p, proving existence and uniqueness of H_p. All three terms are regular off T. At T the term −r x_T^(p²) has exact order 2p²+p, strictly larger than either S_d or S_h, with leading coefficient −1/u in the parameter w(P+T). Thus H_p has exact order 2p+1.

The automorphism i sends r to i r, x_T to −x_T, both gauges to −i times themselves (for Z_h use its finite sum and δ^j x(iP)=i^(−2−j)δ^j x(P); for S_d use the division logarithm and p≡3 mod4). Therefore H_p(iP)=i H_p(P). Since H_p is regular on E−{T}, in the translated affine coordinate ring it is a polynomial in x_T,y_T of y_T-degree ≤1. The i-eigenvalue i forces the form y_T times an even polynomial in x_T; the distinct pole orders 3+4j give the bound in (1). Its highest basis vector has principal coefficient −1 at T; comparing pth powers gives c_top=1/u. Everything descends to F_p because all functions before taking the unique pth root are defined there. This proves (1).

## 2. Original diagonals and explicit common scalar

Keep the original conductor f=8d, Q=Ω_d c/f for units c modulo f in Z[i], a_Q=conj(ψ°(c))/(4f), e_Q=E_1^*(Q), and the original corrected Kronecker kernel as in 8c71a2e4/R1, (3),(4). For any of the two gauges Z_g, g=h,d, let

$$K_b^g(P)=\sum_Q a_Q[Y^b]\exp\left((e_Q+T_Q(P)+Z_g(P))Y-\sum_{j=2}^b\delta^{j-2}x(P+Q)Y^j/j!+G(Y)\right),$$

where T_Q=(y−y(Q))/(x−x(Q)) and G=log(Y/σ(Y)). All reductions use the actual fixed torsion values, never independent variables. These kernels are regular at O, simple at the old −Q and otherwise can have poles only at T. The local coordinate X is the integral truncated characteristic-zero logarithm through degree <p². Let C_l denote the true normalized digit bar(u^l b_l/p^l) (not an independently selected coefficient), and put B_l=[X^(pl)]K_(l+1)^h for 0≤l≤p−2. Both B_0 and C_0 are zero, since the regular local coefficient of K_1 is Σ a_Q e_Q, the actual central vanishing. The homotopy gauge has no constant correction at O by i-weight. The actual extraction identity, and the exact division-gauge logarithmic carry L_p, are the published 8c71a2e4/R1 equations (2)–(4):

$$C_l=[X^{pl}Y^{l+1}]\exp(L_p(X)Y)\sum_{b=0}^{p-1}K_b^d(X)Y^b,\qquad
L_p=u X^p\log(1+u^{-1}\bar S_{<p}(X)^p/X),\tag{4}$$

where S=ζ+y/x in characteristic zero. The carry starts (D/3)X^(4p−1). The equality is in the truncated rings, with denominators units, as established there. Here only Y-degrees ≤p−1 are used.

By (1), on the entire stated window we may replace exp(L_pY)K^d by

$$\exp((L_p(X)+H_p(X)^p)Y)\sum_{b=0}^{p-1}K_b^h(X)Y^b,\tag{5}$$

because x_T at O has order 2 and r has order 1, so r x_T^(p²) has order 2p²+1. This is an exact formula for every original l≤p−2. In particular only the Taylor coefficients of H_p at degrees 1,5,9,...≤l can enter, by i-weight. Equivalently, since y_T and x_T have orders 1 and 2 at O, only c_(j,p) with 4j+1≤l are needed. This reduces the pth-power ambiguity in each bounded diagonal window to at most floor((l−1)/4)+1 scalars, although computing the homotopy kernel itself still depends on p.

Let α=[X^p]H_p(X)^p. For l≤4, H_p(X)^p=α X^p modulo X^(pl+1). In particular the *complete* first four digits obey

$$\boxed{C_l=\sum_{j=0}^l\frac{\alpha^j}{j!}B_{l-j}
+\mathbf 1_{l=4}\frac D3[X]K_4^h,\quad 1\le l\le4.}\tag{6}$$

At l=4 the term of L_p of degree 4p−1 is the only carry; any product with H_p^p or higher powers of L_p has too high X-degree. This explains why a fourth-digit comparison must keep the carry. For a coefficient with X-index p the scalar α is independent of Q and all weights. We can compute it explicitly without division polynomials at precision p³ or evaluations at old points:

$$\boxed{\alpha=\overline{\frac{u^*-u}{p}}+[w^p]\bar J(w)\bar Z_{<p}(w),}\tag{7}$$

where u*=−h_(k+1), X(w)=Σ h_n w^(4n+1)/(4n+1), A=X(w)/w, J=wX'/X, and Z_<p=w^(-1)−Σ_(1≤4n−1<p) h_n w^(4n−1)/(4n−1). The coefficient in (7) is calculated in the residue field; the first quotient is taken before reduction. In particular α=−D c_(0,p) raised to the pth power, by δy_T(O)=−D. There is no unknown old-point Fermat quotient in α.

Proof of (7). The earlier exact shear b73a4e19/R1 gives r=X+O(X^(3p)); replacing r by X in the homotopy sum for [X^p]Z_h does not change that coefficient: in the jth term the change has order at least j+3p minus the pole order j+2, hence ≥3p−2. Since δ=d/dX at this precision, the contribution of [X^(p−1)]x to [X^p]Z_h is its negative times

$$\sum_{j=0}^{p-2}\frac{(-1)^j(p-1)_j}{(j+1)!}
=\sum_{j=1}^{p-1}1/j=0\quad\text{in }\mathbf F_p,$$

where (p−1)_j is the falling factorial. No other x coefficient can contribute. Hence [X^p]Z_h=0. The division-gauge carry (4) starts after degree p; by (1) we get α=[X^p]bar(ζ−(u/p)X^p). In w this corrected zeta has integral jet through degree p, equal there to Z_<p+(u*−u)w^p/p: integrate dζ=−xω, and the only resonant positive exponent up to p is p, while X^p=w^p+O(w^(p+4)). The ratio u/u*=(-1)^(k+1)2^((p−1)/2)/(p+1) is 1 mod p, so the quotient is integral. The formal residue change from X to w gives [w^p]J A^(−p) times the corrected zeta jet. Mod p the A factor is 1 through degree p+1 (Frobenius and A=1+O(w⁴)), which also accounts for its multiplication by w^(-1). Since J(0)=1 we obtain (7). Finally the slope of H_p at O is −D c_(0,p), proving the stated relation. This proof does not assert that α is nonzero.

## 3. Two-row common-scale determinant

For clarity normalize both actual curves to E_1:y²=x³−x by (x,y)=(λ² x_1,λ³ y_1), λ=sqrt(d). Retain each original Q and a_Q; scaling does not change the original Selmer problem or replace the Hecke character. The homotopy construction gives r_d=λ^(−1)r_1, Z_(h,d)=λ Z_(h,1) since δ_d=λ δ_1. In characteristic zero u_d=λ^(p+1)u_1 and P_(p,d)^*=λ^p P_(p,1)^*, and ρ_(p,d)=λρ_(p,1) from the sigma division identity. Thus the integral division gauge scales by λ too. Mod p, λ belongs to F_(p²), so r_d x_(T,d)^(p²)=λ r_1 x_(T,1)^(p²). By (1) H_(p,d)^p=λ H_(p,1)^p. Substitution X_1=λ X_d yields α_d=λ^(p+1)α_1. This also follows directly from corrected zeta scaling.

Define scaled original digit A_(d,l)=λ^(−((p+1)l+1))C_l(d) and scaled homotopy digit J_(d,l)=λ^(−((p+1)l+1))B_l(d). The scale is the exact one from the Kronecker generating function (X^pl Y^(l+1)); it is a unit. Equation (6) now uses the same α_1 for both d. In particular

$$\boxed{
A_{137,1}A_{219,2}-A_{137,2}A_{219,1}
=J_{137,1}J_{219,2}-J_{137,2}J_{219,1}.}\tag{8}$$

Indeed the first column is unchanged and α_1 times the first is added to the second. The fourth-digit carry in (6) remains to be added to that homotopy column before making the analogous four-column triangular comparison. This determinant is precisely of the indicated normalized Newton digits, not an assertion about a raw differently normalized CLS determinant or its higher p-adic precision. No nonvanishing of (8) is proved.

## 4. Exact full residue difference and what remains

Use the complete dual D_(l,p) of b73a4e19/R1 equation (7), retaining its shear carries. For g=h,d and 1≤l≤3 let

$$O_l^g=\sum_Q D_{l,p}(-Q)\frac{a_Q(e_Q+Z_g(-Q))^l}{l!},\qquad
T_l^g=\operatorname{Res}_T(D_{l,p}K_{l+1}^g\omega).$$

The kernels have simple old poles of exactly the displayed residue by the sigma-ratio local calculation in 8c71a2e4/R1. The global residue theorem and the same original X-extraction give B_l=−O_l^h−T_l^h, C_l=−O_l^d−T_l^d. Here there are no omitted moving poles: D_(l,p) has possible poles only O and T. Equation (6) therefore gives the exact cancellation identity

$$\boxed{T_l^d-T_l^h=-(O_l^d-O_l^h)-\sum_{j=1}^l \alpha^j B_{l-j}/j!,\quad1\le l\le3.}\tag{9}$$

In particular, if earlier homotopy digits vanish, all changes in the entire old-point Fermat-quotient sum are precisely canceled by changes at T at that digit. The full new T-pole difference is thus not an independent unknown competing with the old Fermat sum. This pays the difference of the two prescribed residue calculations exactly; it does not compute T_l^h by itself. The homotopy gauge has a smaller pole than the division gauge and only rational finite differentiation, and (7) pays its common slope. Equations (1),(5),(8),(9) are the new global comparison; the local triangularity for the first three digits alone was already established by 2ad0f95d and 7d21c9af.

## 5. Scope and sources

No proof of cross-prime nonvanishing of the homotopy determinant (8), any necessary higher p-adic depth, or the original absolute class C_q follows from this identity. It is incorrect to regard the fixed old Fermat quotients or the high pole coefficient c_top as independent evidence for a low critical digit: (9) gives their precise cancellation under a change of gauge. Both original Sha objectives remain open. No new successful study prime is asserted.

Read in full 8c71a2e4/R1 at the above commit, b73a4e19/R1 f4a596014c227d468eb06858ccb8ebfe675a7d20, 7518d5b0/R1 a0a028b5264d7b676555399184348665b690f59f, 6d0c71a4/R1 c9bdd08f9d7fabae76ce71309e23d939906ff2dd, and the local 2ad0f95d homotopy proof. Standard sigma division identity, invariant differentiation, Cartier, and residue theorem used. No numerical assertion is required for this uniform proof and no new computational run is claimed.

Literature increment: the author manuscript of Manvir Jaswal, Tame theta elements and the Tate–Shafarevich group of congruent number curves of rank two, https://manvirjaswal.github.io/papers/congruent-rank-two/ , was retrieved as text in this run; abstract and Theorems 1.1–1.3 state fixed-p quadratic tame detection, fixed inert critical-value bounds and E34 finite range. Its introduction explicitly leaves infinite primes open. Its new global arguments are not independently verified here or used. Incremental searches of arXiv, Zenodo and openai/math did not supply a verified cross-prime theorem; older audits only reused within recorded scope. No new Lean input. Neither paper-wide nor repository-wide priority review is complete. Both native Git access tests failed DNS; three rule blobs match the latest recorded versions by API, not actual pull. Prescribed independent subagents unavailable; no changes to topic README, QUEUE, source or other sessions.
