# R1. Polynomial finite-jet stabilization for the actual common joint Euler lattice

**Proved, intermediate (using registered R170, R178, R181, R183 and the common-divisor norm bound).** Keep the same primitive source as R178/R181, in particular the single source at N=548 for the two actual marked functionals. Use the common monic CRT polynomial C of R183, of degree d=O_N((a+1)X), for a finite set P of eligible study primes in [X,2X] at precision a. Set S_C=div_0 C(j_mod), with j_mod the modular j-invariant. The construction has multiplicity at every geometric supersingular point at p in P bounded by M_C=O_N(a+1). Keep the fixed original CM/cusp data; no marked functional is altered.

For any precision j>=1, the joint Serre-jet annihilator modulo p^j has its complete-expansion description already for
$$
 L\ \geq\ C_N (a+j+1)^4 X^9.
$$
Specifically, its sections are exactly the sections with full expansion s D_p for s in Z/p^j, **provided the section exists with the original divisor S_C**. Its entire finite array of exponent covectors is the restriction of (s Lambda,-alpha_p s Lambda in the p-block,0 in every other block). Thus for j=b_p(S_C)+1 and j=1,b_p(S_C) the usual R181 common-array argument gives the precise cyclic cokernel and affine coordinate, now at an effective common polynomial cutoff. Together with the common-divisor norm bound (22872aaa), a sufficient common cutoff for exact integral Smith stabilization at every p in P is O_N((a+1)^8 X^17), in particular O_N(X^17) at fixed a. This is deliberately a coarse polynomial estimate; it is not the linear cutoff needed in the height argument.

## 1. Notation and residual holomorphic presentations

Use exactly the R178 second supplement and R181 joint supplement notation:
$$
 F_{\mathrm{formal}}=L(c_0)+\sum_{t\in P}V_tL(c_t),\qquad
 L(c)=\sum_{r\in{\cal R}}c_r{\cal E}^0_r,\quad V_t q^n=q^{tn}.
$$
Here r is a mismatch prime or the old prime ell, never a study prime, and each primitive coefficient involves only r dividing its index. The background G is the actual primitive holomorphic weight-one CM form; a_t(G)=2 alpha_t, alpha_t=+/-1, for t in P. Write D=D_p=(1-alpha_p V_p)L(Lambda). All formal coefficient arrays have zero constant. The primitive Euler identities of R181 joint supplement give
$$
 (T_r-a_r(G))L(c)=e_r(r)c_rG
$$
at a good mismatch r, and the analogous identity with U_ell at the old r=ell. The scalars e_r(r)=+/-2 or +/-1 are p-units. These identities commute with each study V_t, since r and t are distinct. All series here are the registered primitive series, including the actual old entries.

First work mod p. Allow any effective horizontal pole divisor S, away from the cusps, with special-fiber degree D_S and supersingular multiplicity at most M, where M>=2. Later S will be S_C enlarged by a Hasse lift. Suppose an actual meromorphic weight-one section f with pole bound S agrees with the joint array through L. For L sufficiently large compared with D_S (fixed level constants), T_3 f is globally zero: its first floor(L/3) coefficients vanish, by the formal inert Euler recurrence on every block, and its pole degree is at most 4D_S. The degree test of R183 applies. Schaeffer's Theorem 1.1(b), already used in R183, then says all poles of f are supersingular. In particular Ha^M f is holomorphic of weight k0=1+(p-1)M, where Ha is the characteristic-p Hasse invariant with q-series 1 and simple supersingular zeros on the fine curve. It has exactly the same q-series as f. The Hecke formulas at primes different from p, including the old U_ell, have the same coefficients in the residue field as the weight-one formal formulas, since the added weight is a multiple of p-1.

We work over the descended F_p chart of R181; equivalently faithfully extend to a perfect residue field, with coefficient Frobenius understood in the substitution V_p. For sections with F_p-valued expansions, the meromorphic weight-one realization of V_p is f^p/Ha, by the q-expansion principle. Every use below is in this chart; no assertion of a characteristic-zero V_p endomorphism of the primitive level is made.

Let B0 be a positive integer larger than the weight-k0 divisor degree at the primitive level, and larger than the fixed old indices. We may choose B0=O_N((M+1)p). Vanishing through B0 of a holomorphic section of that weight implies zero.

## 2. Effective elimination of remote study blocks without raising to their product level

Fix t in P different from p, and r in the mismatch/old list. Apply the actual operator T_r-a_r(G), or U_ell-a_ell(G) at ell, to Ha^M f; call the resulting holomorphic form g_r. Through floor(L/r), its expansion agrees with
$$
 e_r(r)\left(c_{0,r}G+\sum_{v\in P}c_{v,r}V_vG\right).
$$
Use the weight-k0 good T_t on this form. It acts on the formal series G by 2 alpha_t and commutes with V_v for v different from t. In the formal q-series module it satisfies
$$
 T_t V_tG=G+V_t^2G,\qquad
 H_t:=(T_t-2\alpha_t)V_tG=(1-2\alpha_t V_t+V_t^2)G.
$$
In particular H_t has coefficient 1 at q^1 and zero constant. Direct calculation, with the same formal Hecke formula T_t=U_t+V_t, gives
$$
 T_t H_t=V_t H_t,\qquad
 T_tV_t^h H_t=V_t^{h-1}H_t+V_t^{h+1}H_t\quad(h\geq1).
$$
Define integral polynomials P_0=1, P_1=Z, P_{h+1}=ZP_h-P_{h-1}. Then P_h(T_t)H_t=V_t^h H_t as formal series. This equality follows by induction; in particular one must not replace T_t^h itself by V_t^h.

Choose the least positive h_t with t^{h_t}>B0. The **actual holomorphic form**
$$
 P_{h_t}(T_t)(T_t-2\alpha_t)g_r
$$
agrees through floor(L/(r t^{h_t+1})) with e_r(r)c_{t,r} V_t^{h_t}H_t. This bound follows at each step from the Fourier formula: an operator T_t uses only indices through t times the desired output length, and a degree-h_t polynomial in T_t has the same bound as h_t compositions. The formal series on the right vanishes through B0 and has coefficient e_r(r)c_{t,r} at t^{h_t}. If
$$
 L\geq r t^{2h_t+1},
$$
the actual holomorphic form is therefore zero by the degree test, and its coefficient at t^{h_t} forces c_{t,r}=0. This proof does not divide by t+1 or t-1, nor does it use the product of the remote levels.

Consequently, to eliminate every remote contribution through a prescribed length R it suffices to take
$$
 L\geq R\max_{t\in P-\{p\}}t^{2h_t}.
$$
Indeed only r<=R/t can contribute to V_t L(c_t) through R, and for those r the preceding inequality follows. The maximum of an empty set is taken as 1. Since t^{h_t}<=t(B0+1), this costs at most (2X)^2(B0+1)^2 times R.

## 3. A finite test for the p-depleted primitive array

For any meromorphic weight-one form w with only supersingular poles of order at most M, define its actual p-depletion w^[p] as follows. Apply the weight-k0 holomorphic T_p to Ha^M w and divide by Ha^M, obtaining a meromorphic form U w. Its q-series is U_p w, since k0>1 and the p^{k0-1} term vanishes. Then put
$$
 w^{[p]}=w-V_p U w.
$$
This is meromorphic, of pole order at most K=pM+1 at supersingular points, holomorphic elsewhere (including cusps), and its q-series is precisely the p-depleted series. For the background G the same construction gives G^[p]=(1-2 alpha_p V_p+V_p^2)G, with pole bound at most p+1. Both have holomorphic presentations after multiplying by Ha^K, of common weight k1=1+(p-1)K.

Let B1 be larger than the weight-k1 degree bound at the fixed tame enlargement used for the 2-depletion/self-twist in the R183 appendix (for example X_1(16N)), larger than the old Fourier minor indices J, and larger than p and the fixed matched prime s0 of that appendix. We have B1=O_N((M+1)p^2). Take R0 large enough that R0>=B1^2, R0>=s0 B1, and R0>=B0 and the fixed old indices. We can take R0=O_N((M+1)^2 p^4).

We claim: if the p-prime coefficients of w through R0 are those of L(c) for an arbitrary finite primitive array c (and its constant is zero), then
$$
 w^{[p]}=sD^{[p]}
$$
for a scalar s, and c_r=s Lambda_r for every r<=R0. Here D^[p] is the actual depletion of the R170/R181 tangent; it exists since D mod p has pole order at most 2, by the R181 common-array supplement.

Here are the finite eigenpacket details. The formal series G^[p]+u L(c)^[p], u^2=0, has the normalized Euler table of the registered primitive source at every index through R0, with p-factor 1 (both series are depleted). At every good prime not p it has determinant epsilon(r) in the residue field, and at the old primes exactly the original one-sided factors. The factor at p says the weight-k1 T_p eigenvalue is zero; this agrees with the genuine U action modulo p. Multiplying the actual G^[p]+u w^[p] by Ha^K leaves these coefficients unchanged. It has first coefficient 1, because the derivative at 1 is zero. As in the R183 appendix, the fixed s0 is matched with trace -2, and congruent to 1 mod N. The equation (T_s0+2) of the actual presentation is zero by its first B1 coefficients. The integral Eisenstein quotient has T_s0 scalar 1+s0^{k1-1}=2 mod p, so subtracting this scalar puts the form into the saturated cuspidal space and acts by -4 on it. Thus the entire presentation is cuspidal over F_p[u]/u^2; this does not assume vanishing at the other cusps beforehand. Integral base change in this high weight is as in R183.

For n<=B1 the Euler table proves the T_n eigen-equation through B1, using only indices up to B1^2, including the old U operators and the p-depleted factor. The degree test over the dual-number ring gives the actual equation. The T_n, n<=B1, span the integral cusp Hecke algebra by the Fourier-functional pairing and the Sturm/Nakayama argument of the R183 appendix; hence the normalized packet gives a homomorphism on the whole Hecke algebra. Its self-twist by chi_-4 at all good primes follows by comparing its 2-depleted presentation and chi_-4 twist through B1 on the same fixed enlarged level. The Euler support on odd integers of the finite array gives this equality; the p-depletion commutes with that comparison. The degree bound on the enlarged level promotes it to a complete identity.

Now the trace-algebra, quadratic self-twist, and Gaussian anti-class-field argument of R181 applies verbatim to this actual packet: its residual good representation is Ind eta and absolutely irreducible, its determinant is fixed, its good inert trace is zero, and the character on G_K is eta(1+u kappa) with kappa^c=-kappa unramified outside Np. The anti-character group is one-dimensional as in R181. Thus the derivative of every good trace has precisely the scalar-s Lambda value, including zero at good matched and inert primes. This argument only uses the good Hecke algebra; the p-depleted U eigenvalue zero is immaterial, and was separately verified. The U_2 differential is the original zero one, and U_p is zero. All coefficients of Ha^K(w^[p]-sD^[p]) outside multiples of ell therefore vanish by the complete Hecke recurrences. The old ell-slot proof in R181 applies at this same weight and primitive character: rescaling tau/ell, the lower and upper unipotents on the full tame level generate SL_2(F_ell), contradicting its nontrivial quadratic character unless the form is zero. This proves the asserted complete equality. At r<=R0, r is prime to p and e_r(r)=+/-2 or +/-1 is a unit, so the individual coefficients at r recover c_r=s Lambda_r. This proves the claim. All inputs are the registered R181 finite-ring proof, its joint supplement and the R183 appendix, with only the p-depleted Euler factor changed and explicitly verified here.

## 4. Complete residual classification at an effective window, even for M>=p

Choose R=p R0 (increase R0 by a fixed-level constant if necessary). Use section 2 to eliminate all remote terms through R. Then the remaining finite array for f agrees through R with L(c_0)+V_pL(c_p). The p-prime coefficients of f through R0 are those of L(c_0). Section 3 applied to f proves f^[p]=sD^[p]. In particular all the p-prime coefficients of f-sD vanish globally. Moreover each c_{0,r}=s Lambda_r for r<=R, since the p-prime coefficients at these r are in the original prefix through R and the complete depletion equality has now been proved.

We recover the entire form, not just the p-prime coefficients. Choose the rational weight-one frame s0' with unit expansion of R183 (not the matched prime s0). The rational function Ha(f-sD)/(s0')^p has expansion supported on multiples of p. Its differential has zero expansion, hence is identically zero by injectivity of expansion of a rational differential at a smooth point. Over the perfect residue field, the kernel of the differential on the function field of the smooth curve consists of p-th powers. Taking a p-th root gives an actual meromorphic weight-one form H such that f-sD=V_p H. Its character is the original quadratic character, by injectivity of Frobenius. It has no poles at ordinary points or cusps. Since f-sD has supersingular pole order at most M, a supersingular pole of H of order m>0 would have image of order pm+1; thus H has pole order at most M (indeed at most floor((M-1)/p)). Its expansion has zero constant.

Through R/p=R0, H has the primitive Euler coefficients L(c_p+alpha_p s Lambda), because D=(1-alpha_p V_p)L(Lambda), c_0 has already been identified through R, and the remote terms have been removed through R. Apply section 3 again, this time to H. Its p-prime coefficients force c_{p,r}+alpha_p s Lambda_r=v Lambda_r for every r<=R0. Its **whole** prefix through R0 consequently agrees with vL(Lambda), since only primes r dividing an index enter that coefficient. Therefore (1-alpha_p V_p)H-vD has zero expansion through R0. Its pole bound is at most max(M,2)=M: V_pH=f-sD already has this bound, and H itself has it. Multiplying by Ha^M and using R0>=B0 makes it zero globally.

If v is nonzero, the equation (1-alpha_p V_p)(H/v)=D contradicts the original pole bound of D: any supersingular pole of H/v of order m>0 produces a pole of order pm+1>2, of strictly greater order than the other summand, so cannot cancel. Hence H is holomorphic. Its coefficients on the fixed full holomorphic minor J vanish, since its prefix agrees with vL(Lambda) and J is fixed and prime to the study p, where L(Lambda) and D agree. Thus H=0, contradicting vD!=0. If v=0, H=alpha_p V_pH and its zero constant and leading-positive-exponent argument give H=0 as well. It follows that f=sD. The exact raw joint pivots n=r,tr from R178 now give the asserted covectors **at every coordinate through the original length L**, not only through R.

This works without the small-pole hypothesis p>M of R183's shorter injectivity result. The price is the extra finite Hecke tests and the polynomially longer window. From the choices above it suffices to take
$$
 L\geq C_N(1+D_S)+(2X)^2(B0+1)^2pR0
       = O_N(1+D_S+(M+1)^4 X^9).
$$
The equality is an upper bound on a sufficient cutoff; one takes a sufficiently large constant in the displayed order. No product over study levels occurs.

## 5. Lifting the effective classification to finite depth and exact Smith stabilization

Fix p and j. Enlarge the original pole bound S_C by B times the finite flat Hasse-lift divisor Sigma of E_{p-1}, where B>=2 and B is the maximum of the explicit R170 representative pole bounds through precision j. R170 gives B=O(j+1). This is just an auxiliary divisor for a proof of rigidity: the requested representation always remains on S_C. For the enlarged divisor S'=S_C+B Sigma we have D_{S'}=O_N(d+Bp) and special-fiber supersingular multiplicity M<=max(2,M_C+B)=O_N(a+j+1). The cutoff of section 4 on S' thus gives a uniform sufficient L=O_N((a+j+1)^4X^9).

Suppose an actual section on S_C modulo p^j has the joint finite prefix. Regard it on S'. Reducing modulo p, section 4 identifies it globally with sD and identifies every raw coordinate modulo p by the pivots. Subtract a lift of s times the true R170 representative at precision j on S'. The difference reduces to zero globally as a section, and hence divides by p to a section on S' modulo p^{j-1}: the line bundle is flat and multiplication by p identifies the lower-depth sheaf with the p-times subsheaf at depth j. This division is global because the local preimages are unique at the lower depth. Its finite covectors divide by p as well, since the individual coordinates have the proven congruences. Repeat on the same S' (which allows every R170 representative needed). The result is a complete expansion s_j D modulo p^j, with every covector precisely the restriction of (s_j Lambda,-alpha_p s_j Lambda,0). In particular a primitive annihilator, meaning some covector coordinate is a unit, implies s_j is a unit. Dividing the **original** section by that scalar proves representability of D on the original S_C. This step neither assumes representability at the higher depth nor substitutes the enlarged divisor in the conclusion.

Relative Serre duality and the integral q-jet comparison of R181 joint supplement identify the annihilator of the actual homogeneous geometric exponent image with the finite section space just classified. The homogeneous sections commute with reduction once L exceeds the fixed Riemann-Roch bound, included above. The rational image is surjective by R178, so the cokernel is finite. Its mod-p dual has dimension one: D has its R170 representative on S_C at precision a>=1 by the CRT construction, and a unit coordinate of Lambda occurs within the cutoff by the R181 argument (alternatively the degree test on the pole-two D gives a nonzero coefficient at O_N(p), and the raw pivots detect it). At depth b=b_p(S_C), that representative gives a primitive annihilator. At b+1 no primitive annihilator is possible by the finite-depth classification and the definition of b. Thus the unique cyclic Smith exponent is exactly b, and the quotient coordinate is precisely (w_0-alpha_p w_p).Lambda mod p^b as in R181. The R181 affine calculation, on the same divisor and with the unchanged fixed CM/cusp principal parts, therefore holds at this effective cutoff as well.

For a common cutoff use the previously registered single global nonzero norm certificate of 22872aaa:
$$
 \sum_{p\in P}b_p(S_C)\log p\ll_N (d+1)(d+1+\log H(C))
     \ll_N(aX+1)^2.
$$
Take one integer j_* larger than every b_p, for example a sufficiently large fixed-level constant times 1+(aX+1)^2/log X, rounded upward. Substitution in the proved cutoff gives O_N((a+1)^8 X^17), uniformly in the actual eligible finite study set. The finite-depth proof is valid up to j_* even if the auxiliary Hasse multiplicity exceeds p; section 4 was included precisely to avoid the restriction p>M. The stated result is only a sufficient bound, not a claim that this cutoff is close to optimal.

## Sources and exact limitation

Registered original proofs: Astra-ShaPair-053b0974-20261205/results/R170-a-linear-pole-order-bound-for-the-original-tangent-at-every-precision.md; R178-second-supplement-the-common-primitive-euler-map-and-its-short-ordinary-correction.md; R181-the-cyclic-integral-obstruction-for-the-original-marked-euler-exponents.md (863edf41); R181-supplement-one-obstruction-at-each-prime-for-the-common-primitive-euler-problem.md (62484b9f); R183-the-linear-fourier-window-for-the-two-original-marked-euler-functionals.md (f1c15a94); GPT62-ShaPair-6fa21c90-20261207/results/R1-common-CRT-divisor-global-depth-budget.md (22872aaa). Schaeffer, Hecke stability and weight 1 modular forms, Math. Z. 281 (2015), Theorem 1.1(b), used in R183. The finite eigenpacket and anti-character proof is the registered R181 argument, not a new unverified external nonvanishing theorem.

The full finite-cutoff common Smith obstruction is now effective, but the window is far too large for the required common short-height contradiction. In particular the exact affine cosets when both original M' are zero remain integrally solvable at all the finitely selected p. No new original marked nonvanishing or successful study prime is proved; both usual Sha objectives remain open.
