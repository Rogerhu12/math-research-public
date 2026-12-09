# R1: Simultaneous exact Cartier calibration at three fixed two-torsion points

2026-12-09. Proved local identity, not an infinite-prime or Sha theorem.

Let d=137 or 219, D=d², E:y²=x³−Dx, p≥7 good and p≡3 mod 4. Work over a perfect finite residue field k containing the original torsion points and i. Put T0=(0,0), T±=(±d,0), ω=dx/(2y), δx=2y, δy=3x²−D, t=−x/y. In characteristic zero X is the analytic logarithm at O, and ζ is the Weierstrass zeta for ω. Put a=(p+1)/4,
$$h_n=4^{-n}{2n\choose n}D^n,\quad u=-\frac{(-1)^a{2a\choose a}D^a}{2(p+1)},\quad P_p=y\sum_{j=0}^{a-1}{(p-1)/2\choose j}(-D)^jx^{(p-3)/2-2j}.$$
The rational u is a p-unit; when used in k it denotes its reduction. Define
$$r(P)=-P_p(P+T_0)/u,\quad c=D/(3u),\quad
\lambda=\frac{h_a+u}{p}-\sum_{j=1}^a h_{a-j}[v^j]\log\left(\sum_{n=0}^a\frac{h_n}{4n+1}v^n\right)\pmod p.$$
The fraction is evaluated in characteristic zero first. We prove that
$$\rho=r-c(-1/y)^p,\qquad \widehat Z=-\sum_{j=0}^{p-2}\frac{(-1)^j\rho^{j+1}\delta^jx}{(j+1)!}-\lambda t^p$$
satisfy dρ=ω, δZ-hat=−x−uρ^(p−1), and exact finite-jet identities
$$\rho=X+O(X^{3p+1}),\qquad \widehat Z=\zeta(X)-(u/p)X^p+O(X^{3p+1}). \tag{1}$$
The sole poles of ρ are the three fixed T points, of order p, and those of Z-hat are these points of order p(p−1)−1 and O of order one. The ρ is unique under this pole bound and jet; fewer of the three points do not suffice.

## Proof of the two calibrations

Use w=x^(−1/2), y=−w^(−3)sqrt(1−Dw⁴). Then ω=Σh_n w^(4n)dw and X=Σh_n w^(4n+1)/(4n+1). Its coefficients through degree p²−1 are p-integral: whenever p divides 4n+1 the least base-p digit of n is (3p−1)/4, causing a carry in n+n and hence a factor p in the binomial coefficient by Legendre's formula. The denominator has at most one p in this range. Thus the truncated X and its inverse suffice for all the jets here (3p+3<p²).

The identity −t^(−p)=y x^((p−3)/2)(1−D/x²)^((p−1)/2) shows that P_p is precisely its polar part at O. Its leading term is −w^(−p). δP_p is regular everywhere since the principal part is a pth power. Evaluating the constant at T0 gives −D binom(2a−1,a−1)(−D)^(a−1)=−u. Hence δr=1 and r(O)=0. δ^p is a derivation killing r, so it is zero on the separable extension k(E)/k(r). Also ker δ=k(E)^p, an index p subfield. Thus δ^(p−1)x is a pth power with sole possible pole at O of order at most p+1; its root could only have a simple pole, impossible for a nonconstant function on a genus-one curve. It is constant. Cartier(xω) is regular (double pole, residue zero), and its coefficient in the invariant differential basis is h_a, computed at w=0 from w^(p−1)dw. So [X^(p−1)]x=h_a mod p. The quadratic character formula for 2 gives 4^a≡2(−1)^a mod p and hence h_a≡−u. Wilson gives δ^(p−1)x=u.

The CM action i:(x,y)↦(−x,iy) gives r(iP)=ir(P). By δr=1 all nonlinear jet terms through degree 3p have degree divisible by p, and weight i forces degree 1 mod 4. The only possibility is 3p. We calculate its coefficient. Translation by T0 gives x_T=−Dw², y_T=−Dw sqrt(1−Dw⁴), hence
$$r(w)=(D/u)w\sqrt{1-Dw^4}\sum_{j=0}^{a-1}{(p-1)/2\choose j}(-D)^{(p-3)/2-j}w^{p-3-4j}.$$
Modulo p through degree 3p the square root equals (1−Dw⁴)^((p+1)/2) because their quotient is (1−D^pw^(4p))^(−1/2). Only j=0 reaches 3p, with coefficient D/u. Set n=p−a=(3p−1)/4, m=(p−1)/2. Removing the unique p from (2n)! gives binom(2n,n)/p≡−m!/(n!)²; Wilson gives n!≡(−1)^a/(a−1)! and (m!)²≡1. Also 4^n≡2(−1)^a. Substitute u≡−(−1)^a m!D^a/(a!(a−1)!) to obtain u h_n/p≡D/(2a)=2D. Therefore [w^(3p)]X=2D/(3u) modulo p, and r=X+cX^(3p)+O(X^(3p+1)), with c=D/(3u) nonzero.

The function g=−1/y has divisor 3O−T0−T+−T− and jet X³+O(X⁷); subtract cg^p to get (1) for ρ. At T0 the principal coefficients at order p of r,g^p are 1/u,1/D respectively, since δy(T0)=−D. At T± they are 0,−1/(2D) since δy=2D. The new coefficients are 2/(3u) and 1/(6u), all nonzero. The CM weight of ρ is i. Any other candidate differs from r by h^p; the pole bound gives h at most simple poles at the three T, while the jet forces vanishing order at least three at O with fixed leading coefficient. The divisor of g implies h is a unique scalar multiple of g, proving uniqueness and necessity of all three points.

For any f, write J_ρ(f)=Σ_(j=0)^(p−2)(−1)^jρ^(j+1)δ^jf/(j+1)!. Differentiating telescopes to δJ_ρ(f)=f+ρ^(p−1)δ^(p−1)f, proving the derivative identity. Z_ρ=−J_ρ(x) has at most a simple pole at O, whose principal part is 1/X by its derivative. At T_j the last summand has nominal order p(p−1), lowered by one because δ^(p−2)x is odd under negation and vanishes at the two-torsion points. Earlier summands have order ≤p(p−2). Its derivative has order exactly p(p−1), so its pole order is exactly p(p−1)−1. The term λt^p has poles of order p at T± only, preserving the bound. Z_ρ and t^p both have weight i^(−1).

Integration of −xω gives ζ(X(w))=w^(−1)−Σ_(n≥1) h_n w^(4n−1)/(4n−1). Through degree 3p the only positive exponent divisible by p is p. Since h_a≡−u and X(w)^p≡w^p through degree 3p modulo p, the corrected ζ is integral there, also after the integral inverse substitution. Its derivative differs from δZ_ρ above degree 3p−1 only. The CM weight thus permits only a discrepancy λX^p. To find it, expand any f uniquely as Σ_(i=0)^(p−1)f_i^pρ^i. The finite J_ρ sends each summand to f_i^pρ^(i+1)/(i+1) for i<p−1 and to zero for i=p−1: this is the binomial sum Σ_(j=0)^i (−1)^j binom(i,j)/(j+1)=1/(i+1) and, at i=p−1, Σ_(j=1)^(p−1)1/j=0. Thus Z_ρ has zero constant p-basis projection, i.e. its Laurent expansion in ρ contains no exponent divisible by p. Since ρ agrees with X through 3p and the pole is simple, [X^p]Z_ρ=0. The discrepancy is therefore ([X^(p−1)]x+u)/p in characteristic zero, reduced mod p. Compute by residue:
$$[X^{p-1}]x=\operatorname{Res}_O(xX^{-p}dX)=[v^a](\sum_{n=0}^a h_nv^n)A(v)^{-p},\quad A(v)=\sum_{n=0}^a h_nv^n/(4n+1),\quad v=w^4.$$
The truncated log A is integral since a<p and all 4n+1 are units here. A^(−p)≡1−p log A modulo (p²,v^(a+1)). This proves the stated λ formula. Finally t^p=X^p+O(X^(5p)) modulo p, so subtract λt^p to obtain (1). No infinite integral logarithm or infinite corrected ζ is asserted.

## Exact identity for the actual row

Use the original CM conductor f=8d and original period lattice Ω_d Z[i], Q_c=Ω_dc/f for units c mod f, weights a_Q=conj(ψ°(c))/(4f) for the finite character of the original curve. Put A=area(lattice)/π, e(Q)=ζ(z_Q)−conj(z_Q)/A. The original coefficients are given by
$$H_Q=Y e^{-Y\bar z_Q/A}\frac{\sigma(z_Q+X+Y)}{\sigma(z_Q+X)\sigma(Y)},\quad C_Q=H_Qe^{-(u/p)(X^pY+XY^p)},$$
$$R_j=j!(p/u)^j[X^{pj}Y^{j+1}]H_Q,\quad b_l=\sum_Q a_Q\Delta^lR_0/l!.$$
These are the original critical-weight normalization (classical Kronecker expansion, Bannai–Kobayashi Thm 1.17; Jaswal v1 §6.1). For 1≤l≤3,
$$u^lb_l/p^l=\sum_Qa_Q[X^{pl}Y^{l+1}]C_Q.$$
Indeed XY^p is invisible for j≤l, and expanding exp((u/p)X^pY) expresses R_j as Σ_(a=0)^j(j)_a(p/u)^a[X^(pa)Y^(a+1)]C_Q; Δ^l/l! selects a=l.

The original torsion points have order f prime to p and remain distinct under reduction. e(Q) is algebraic and integral: for an odd n=f±1 prime to p the sigma division identity gives 2y(Q)ψ_n'(x(Q))/(nψ_n(x(Q)))=e([n]Q)−ne(Q)=−fe(Q); the denominator ψ_n(Q) is a unit since its roots are nonzero n-torsion. The weights are integral and sum to zero by a_(iQ)=i a_Q. Use their reductions e_Q,a_Q below.

Write T_Q(P)=(y(P)−y(Q))/(x(P)−x(Q)), S_Q=e_Q+T_Q+Z-hat, x_Q=x(P+Q), y_Q=y(P+Q). Define
$$B_2=(S^2-x)/2,\quad B_3=(S^3-3Sx-2y)/6,\quad B_4=(S^4-6S^2x-3x^2-8Sy+2D)/24+D/60,$$
$$K_b=\sum_Q a_Q B_b(S_Q,x_Q,y_Q).$$
Indeed the first four log derivatives of σ are ζ,−x,−2y,−6x²+2D; Y/σ(Y)=1+(D/60)Y⁴+O(Y⁸). The ζ addition law identifies the first derivative after correction with e(Q)+T_Q+ζ(X)−(u/p)X^p. Its poles cancel at O; the slope jet after its principal part is integral by geometric expansion in x(Q)/x(P), and translated coordinates are regular integral. Using (1) proves integrality and exact equality
$$C_l^{orig}:=\overline{u^lb_l/p^l}=[X^{pl}]K_{l+1}=[\rho^{pl}]K_{l+1}. \tag{2}$$
There is no triangular transformation and no coordinate correction.

At −Q in its invariant local parameter s, T_Q=s^(−1)+O(s): the numerator and denominator have expansions −2y(Q)+(3x(Q)^2−D)s+... and −2y(Q)s+(3x(Q)^2−D)s²+..., respectively. Thus S_Q=s^(−1)+A0+A1s+..., A0=e_Q+Z-hat(−Q); x_Q=s^(−2)+O(s²), y_Q=−s^(−3)+O(s). Substituting in the three polynomials cancels every pole of order ≥2 and gives residues A0, A0²/2, A0³/6 respectively. In B4 the coefficients at −4,−3,−2 in the numerator are 1−6−3+8, (4−12+8)A0, (6−6)A0²+(4−12+8)A1; at −1 the A2 and A0 A1 terms cancel and 4A0³ remains. The analogous B2 and B3 checks are immediate. K_b is regular at O, has at most simple poles at −Q, and at T_j pole order ≤(b−1)(p(p−1)−1): the highest pure power of Z-hat cancels since Σa_Q=0. No other poles occur.

Let η_l=Cartier(ρ^(p−1)K_(l+1)ω). In local parameter s Cartier maps a_n s^n ds to a_(pn+p−1)^(1/p)s^n ds, so a pole of order M becomes at most floor((M−1)/p)+1. The input has order ≤(l+1)p(p−1)−l at each T. After one and two Cartier applications the bounds there are (l+1)(p−1) and l+1 respectively; the old simple poles remain at most simple. Since dρ=ω, (2) is exactly
$$C_l^{orig}=([\rho^l](\eta_l/\omega))^p. \tag{3}$$
Equivalently the p-basis projection gives (η_l/ω)^p=Σ_(j=0)^(p−1)(−ρ)^jδ^jK_(l+1)/j!: apply −δ^(p−1) to ρ^(p−1)K and use Leibniz and Wilson.

There is a fixed global residue dual: take F_1=x, F_2=−y, F_3=x². Their principal parts at O in ρ are precisely ρ^(−l−1), with no other negative powers, from the analytic expansions x=X^(−2)+O(X²), y=−X^(−3)+O(X) and (1). Thus Res_O(F_lη_l)=[ρ^l](η_l/ω). Cartier commutes with pth-power multiplication and sends residues to their pth roots. The residue theorem applied to F_lη_l and followed by Frobenius now yields
$$\boxed{C_l^{orig}=-\sum_Q a_QF_l(-Q)^p\rho(-Q)^{p-1}\frac{(e_Q+\widehat Z(-Q))^l}{l!}-\sum_{T=T_0,T_+,T_-}\operatorname{Res}_T(F_l^p\rho^{p-1}K_{l+1}\omega).} \tag{4}$$
This is the original weighted row with no new marking or character.

## Scope

(4) still permits cancellation, and the rational functions and residues depend on p although the support is fixed. The result does not control higher precision when the first digits vanish. No new successful study prime, infinite-prime lower bound, or either Sha endpoint follows.

This refines the prior local unsubmitted 2ad0f95d rational-zeta descent by removing both its finite-jet ambiguities. References: K. Bannai and S. Kobayashi, Algebraic theta functions and p-adic interpolation of Eisenstein–Kronecker numbers, arXiv:math/0610163, Thm 1.17; M. Jaswal, Hexagon 2612.00903v1 (9 Dec 2026), §6.1 for the normalization only. Its unreviewed global determinant/valuation theorem is not used. #84 R5 and #85 R57.217 remain relevant to the unproved cross-prime problem. Full repository deduplication and independent subagent review have not been completed.
