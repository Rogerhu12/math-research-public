# R23: The original normal coefficient from fixed horizontal marked Taylor functions

**Proved intermediate result.** 2026-12-03. The actual six normal coefficients are expressed using a fixed characteristic-zero parameter and fixed marked functions. Their required nonvanishing for infinitely many primes is not proved here.

Use #17 [R21](R21-fixed-rational-template-for-the-original-normal-coefficients.md), commit f287390f11fc05cfaecf32f356a9450f3e1742fb, and #16 [R14](../../Astra-2Sha-a091f83b-20261203/results/R14-fixed-characteristic-zero-functions-for-all-marked-cartier-polynomials.md). Take the original E:y²=x³−x and each separate f_d=(d log R_d)/ω for d=137,219. R14's construction is linear on the marked divisor and applies to each genuine R_d: the same norm identity of #17 R6 supplies its fixed distribution relation, and the same fixed marking order M may be used. Its fixed rational functions F_{d,i} on E^natural have fiber degree i, ∂_u F_{d,i}=i F_{d,i−1}, F_{d,0}=f_d. They are regular over O in the chart v=u−1/t, t=−x/y. All formulas hold for sufficiently large good inert p, p≥11, q=p², N=q−1. Use the canonical strict LT parameter w, its law F over Z_p, its logarithm ℓ, and X(w)=exp_E(ℓ(w)) in the invariant frame; the associated t(X(w)) is integral with leading term w. Over the special fiber dw=ω for the genuine marking. Use k=F_q or its fixed unramified extension if needed. In the R14 notation let a=a_p=C(xω)/ω∈F_p^×, g^p=bar A_p, Dg=a, g=−t^{-p}+O(t), where D is the invariant derivation and C the absolute Cartier operator. Use a tilde a∈Z_p^× for any lift of a. Let φ denote unramified Frobenius lifting x↦x^p on the residue field; it fixes the LT frame and tilde a.

Define the fixed characteristic-zero formal functions

    J_{d,i}(z)=F_{d,i}(exp_E z,ζ(z)).

Here ζ is the formal Weierstrass zeta in the fixed R14 chart, ζ'=-x(exp_E z), ζ(z)=z^{-1}+O(z³). These J are regular at z=0: ζ(z)−1/t(exp_E z) is regular and O is not a marked fiber. This is a statement in the regular fiber chart; separate summands of a formula in u need not be regular. Taylor coefficients of the J are in the fixed marking field.

For an R21 block (u,v), s∈[0,u+1], l=u+1−s, 0≤i, 1≤j, i+j≤v+2, form

    α_{d;s,i}=tilde a^{−i}[w^{sN+i p}] J_{d,i}(ℓ(w)),
    β_{d;l,j}=tilde a^{1−j}[w^{lN+j p−1}] J_{d,j−1}(ℓ(w)).       (1)

Let W=W(u,v;s,i,j) be exactly the characteristic-zero rational weight in #17 R21. Then, for each fixed u,v,s, the entire sum Σ_{i,j} W α_{a;s,i} β_{b;l,j} is integral. The original S_{uv}^{a,b}(p−1,0) in R21 is the reduction of φ applied to the sum of these integral contractions over s. Thus the exact low normal coefficient is obtained by R21's original −κ_p/N times Σ e_{uv}/(v+1)(σ S_{ab}−S_{ba}), with σ=(30003/p). There is no claim of integrality of the separate horizontal entries in (1). No separate periods or unproved identification with an ordinary Gauss sum occur.

**The common Cartier section.** Put U=(a w−g(X(w)))^{1/p} in the characteristic-p Laurent series field. Dg=a and ω=dw give existence; the coefficient field is perfect. The pole description gives U−1/t regular. For C_i(h)=C(w^i h dw)/dw the relation a w=g+U^p yields, by Cartier semilinearity and R14(1),

    C_i(f_d)=a^{−i}F_{d,i}(X(w),U(w)).                              (2)

This uses all holomorphic terms in R14, including the fiber over O. The homomorphism X↦(FX,−g(X)) of #16 R14 gives g(X+Y)=g(X)+g(Y)−c(X,Y)^p, where c=ζ(X+Y)−ζ(X)−ζ(Y) is the rational zeta addition correction. Hence the exact cocycle of U on the formal group is c(X,Y)+a G(w,y), G=(F̄(w,y)−w−y)^{1/p}.

**A short integral formula for the entire needed Witt correction.** In Z_p[[w,y]] put H=(F(w,y)^p−F(w^p,y^p))/p. This is integral. From [−p](w)=−p w+w^q and the homomorphism identity one obtains modulo p²

    (F(w,y)^q−F(w^q,y^q))/p ≡ F̄(w,y)−w−y .

Here the reductions of both partial derivatives of F are 1, by the invariant differential dw or R21. On the other hand F(w,y)^p≡F(w^p,y^p) modulo p; raising to p preserves equality modulo p². The left hand side is therefore H̄(w^p,y^p)=H̄(w,y)^p. Frobenius injectivity proves H̄=G. Since [δ](w)=δw for δ∈μ_N, the LT law has no nonlinear term below total degree q, so F(w^p,y^p)−w^p−y^p starts at degree pq. Through all total degrees <p³, (F(w,y)^p−w^p−y^p)/p is integral with reduction G.

**The horizontal section through degree p³−1.** Write U_c(w)=ζ(ℓ(w)), t=t(X(w)), b_p=[w^p](U_c−1/t), and Ṽ=U_c−1/t−b_p w^p. Then p b_p≡−a mod p: the invariant derivative of ζ gives −x(X(w))ℓ'(w); ℓ'≡1 modulo p and C(xω)=aω yields [w^{p−1}]x(X(w))=a in the special frame. The contribution of 1/t is integral before multiplication by p. The series Ṽ is integral through degrees <p³. Indeed the formal law of E^natural over O in the regular chart v=u−1/t has fiber correction an integral series in the two base parameters (outside fixed bad denominators). The addition defect of Ṽ beyond that correction is −b_p(F(w,y)^p−w^p−y^p), integral in this range by the previous paragraph. If n<p³ is the first nonintegral coefficient then every binomial(n,j)[w^n]Ṽ, 0<j<n, is integral by comparison of the homogeneous degree-n mixed terms. All lower coefficients are integral and the linear term of F is w+y. Some binomial is a p-unit unless n is a p-power (Lucas). The pth coefficient was subtracted. The linear and qth coefficients vanish by the CM law [i](w)=iw and the weight −i of ζ and 1/t, since q≡1 modulo 4 and p is inert. The constant term is zero in the regular chart. This proves integrality.

The reduction Ũ of U_c−b_p w^p is taken after passage to this integral Laurent series through degree <p³. Its addition correction there is c+aG. Compare with the actual U using the regular v chart. The difference is additive for the LT law to degree <p³ and has CM weight −i (for U, use g(iX)=i g(X) and i^p=−i). Its first nonzero term must have p-power degree by the mixed-term binomial test. Besides degree p the other possible such degrees, 1 and q, are ruled out by CM. Also w^p is itself additive modulo total degree p³ since F̄−w−y starts at degree q. Consequently, in the same canonical frame, U=Ũ+c_p w^p modulo w^{p³}, with c_p∈F_p. All base and quasi-period data here are over F_p. No change of parameter is used for the comparison or the claimed contraction.

**The actual extraction and cancellation.** From the definition of C_i, the R21 entries A_{s,i}=f_{a,p−1+(sp+i)N}, B_{l,j}=f_{b,(lp+j)N} are the p-th powers of the coefficients at degrees sN+i p, lN+j p−1 in (2) with index i,j−1 respectively. Both degrees are <p³ since s,l≤7, i,j≤8, p≥11. Working in the regular chart ensures the stated truncation is valid under substitution in F_{d,i}. Evaluate F_{d,i}(X,U_c+ h tilde a w^p) in place of F_{d,i}(X,U_c) in (1). Its α- and β-columns are respectively

    α_i(h)=Σ_{t=0}^i binom(i,t)h^{i−t} α_t,
    β_j(h)=Σ_{t=1}^j binom(j−1,t−1)h^{j−t} β_t,

by the Appell identity ∂_u F_{d,i}=iF_{d,i−1} and the exact indices in (1). For fixed u,v,s the rational W of R21 satisfies

    (i+1)W(s,i+1,j)+j W(s,i,j+1)=0

whenever i+j+1≤v+2: both terms have the identical derivative order v+1−i−j in R21, identical remaining factorials, and opposite signs. Thus the derivative in h of Σ W α_i(h)β_j(h) vanishes pair by pair, including the boundary of the triangular range. This is a characteristic-zero polynomial identity, so arbitrary h is allowed even with p-denominators. First take h=−b_p/tilde a to replace U_c by the integral Ũ lift: this proves integrality of the contraction. Then in the residue field use h=c_p/a to replace Ũ by the actual U; the same identity gives the identical result. Finally φ on the complete integral contraction accounts for the simultaneous pth powers in each product (W rational p-integral). Summing over s proves exactly the assertion. Scaled parameters are unnecessary. These identities remove all common vertical pth divided-power constants in the actual finite templates. They do not assert that the resulting marked moving Taylor coefficients are nonzero for infinitely many p.

**Removing the moving Lubin–Tate parameter.** Write L_k=[w^{1+kN}]ℓ(w), L_0=1. All other degrees vanish by μ_N homogeneity. The needed exponents are <8N+1 for p≥11. Comparing coefficients in ℓ(−pw+w^q)=−pℓ(w) gives

    (−p−(−p)^{1+kN})L_k=Σ_{0≤j<k} L_j binom(1+jN,k−j)(−p)^{1+jN−(k−j)},

where a zero binomial contributes zero. Thus L_1=−1/[p(1−p^N)] and v(L_1+1/p)=N−1. For 2≤k≤8 the j=0 term vanishes, and inductively v(L_j)≥−j. Each surviving summand has valuation at least 1+jN−k, and the left multiplier has valuation one. Consequently v(L_k)≥N−k. A denominator estimate for the horizontal functions is needed before using this congruence. By the integral regular chart lift U_c−b_pw^p and the characteristic-zero Appell formula, each coefficient [w^n]J_{d,i}(ℓ(w)) for n<p³ has valuation ≥−i. In ℓ^{-1}(z)=z+Σ_{k≥1}b_k z^{1+kN}, v(b_k)≥−k for k≤8: solve ℓ(ℓ^{-1})=z in this graded support, observing that the coefficient weights k add under composition and that v(L_j)≥−j. Thus up to the needed degree v([z^n]J_{d,i})≥−i−floor(n/N). Now substitute w−w^q/p for ℓ(w) in (1). Every coefficient of their difference through the required range has valuation ≥N−8. A composition monomial at any such index uses at most eight nonlinear factors, each other nonlinear factor having valuation ≥−1 (or only the single linear term). The other denominator from [z^n]J_{d,i} is bounded by 15, since i≤7 and floor(n/N)≤8. Thus the error in each column has valuation ≥N−31. Individual columns have valuation ≥−i or ≥1−j by the preceding estimates; the error in each product remains >0. The replacement therefore preserves the integral contraction and its original Frobenius reduction. The α-entry in (1) may explicitly be replaced by

    tilde a^{−i} Σ_{t=0}^s (−1/p)^{s−t} binom(tN+i p,s−t)[z^{tN+i p}]J_{d,i}(z),

and the β-entry by the same formula with s,i p,i replaced by l,j p−1,j−1. These contractions use the ordinary Taylor coefficients of the fixed characteristic-zero marked functions in their fixed parameter z, and entirely explicit rational p-dependent coefficients. Reducing separate possibly fractional entries first would invalidate this conclusion.


