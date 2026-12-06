# R1. Exact augmentation order of the actual primitive Miller residue operator

**Proved intermediate theorem.** This uses the actual second Frobenius root and residue tensor in [6c07c6c9](https://github.com/Rogerhu12/math-research-public/commit/6c07c6c922c72ff3790b7990111844fdebade8aa), not the older norm-label convolution operator. All hypotheses and normalizations of that result remain in force (in particular an ordinary study prime p>3 and the fixed exclusions). The following determines the translation module of the complete original rational kernel, but not the nonvanishing of the original weighted functional.

## 1. Actual slopes on the cyclic étale p²-torsion

Work over k=overline(F_p). Use the previous notation J_d=J^{(2)}_{d,p}, G_d=G_{d,p}, B, M, and choose a generator S_0 of the geometric cyclic group E[p²](k). Write Y_0=[M]S_0, κ=D log f_{Y_0}, ρ=D log g_{pY_0}, with f_Y and g_X the normalized functions of the cited R1 §4, and b_n the coefficient there, n=p². All three κ,ρ,b_n are nonzero. Let

$$C=M^{-1}(-b_n^{-1}\rho^p\kappa^{p-2})^{1/p^2}\in k^\times.$$

For each 1≤r≤p−1, the previous chord identity, iterated r−1 times, gives
$$\kappa_{rY_0}=r\kappa.$$
Indeed for successive nonzero multiples with nonzero sum the divisor comparison is
$$ f_{U+V}=f_U f_V\ell_{U,V}^{p^2}.$$
The normalized leading coefficient is 1, and the logarithmic derivative of the last factor is zero. All points used in the induction are nonzero since r<p². The previous R1 also proves additivity of X↦ρ_X on E[p]. Consequently for 0≤j<p its exact affine difference formula gives
$$ B((r+pj)S_0)=b_r+Cj/r,\qquad b_r=B(rS_0). \tag{1}$$
Here r and j on the right are their images in F_p. Indeed the factor r^{p−2}=r^{-1} and the factor j^p=j are in F_p and are unchanged by the inverse Frobenius square. The row B is zero at all multiples of pS_0. The b_r are the actual Miller jets, not arbitrary choices in the application; the calculation below does not require their values.

## 2. Exact group algebra factorization

Put R=k[X]/(X^{p²}−1)=k[u]/(u^{p²}), u=X−1, and define the actual polynomial
$$\mathcal B(X)=\sum_{a=0}^{p^2-1} B(aS_0)X^a,\quad
A(X)=\sum_{r=1}^{p-1} b_r X^r,\quad
L(X)=\sum_{r=1}^{p-1}r^{-1}X^r.$$
Using (1), and writing Y=X^p, we have the polynomial identity
$$\mathcal B(X)=A(X)\sum_{j=0}^{p-1}Y^j+C L(X)\sum_{j=0}^{p-1}jY^j.$$
In characteristic p these sums are (Y−1)^{p−1} and −Y(Y−1)^{p−2}, respectively (differentiate the first identity and multiply by Y). Thus
$$\mathcal B(X)=(X^p−1)^{p−2}\big((X^p−1)A(X)−CX^pL(X)\big). \tag{2}$$
Since inversion permutes F_p^\times, L(1)=0, whereas L'(1)=p−1=−1 in k. Hence L has a simple zero at 1. The A-term in the bracket has order at least p; the second term has exact order one and coefficient C at X−1. There is no cancellation at that order. It follows that, in R,
$$\boxed{\mathcal B=u^{(p−1)^2}U,\quad U\in R^\times,\quad U(1)=C.} \tag{3}$$
The order (p−1)² is strictly less than p², so the same assertion holds in the finite group algebra, not merely for a polynomial lift. In particular its multiplication map on R has image u^{(p−1)^2}R of dimension 2p−1 and kernel u^{2p−1}R. This is independent of all resonant offsets b_r, but not a replacement of those offsets by zero.

There is also an exact offset-free subgroup difference. With N=\sum_{j=0}^{p−1}X^{pj}=(X^p−1)^{p−1}, multiply (2) by X^p−1. Since (X^p−1)^p=0 in R and X^pN=N, this gives
$$\boxed{(X^p−1)\mathcal B=−C N L(X).} \tag{4}$$
Its order is p(p−1)+1; it is nonzero. A second multiplication by X^p−1 kills it. Thus (4) is a nonzero exact relative trace operator, not an assertion of a nonzero trace after applying the original arithmetic weight.

## 3. Faithfulness for the actual old rows and exact cyclic dimension

Let T act on k(E) by (Tf)(P)=f(P−S_0), so T^{p²}=1, and use the induced action on k(E)/k. For either d=137 or 219 the old function G_d has only simple poles in E[M] and has nonzero residue vector a_d by 6c07c6c9. The p² translates T^a G_d have poles in the disjoint cosets E[M]+aS_0. These cosets are disjoint since gcd(M,p)=1. A linear relation between their classes modulo constants forces each coefficient to vanish by taking the residue at any translate of a point where a_d is nonzero. Thus their span modulo constants is a free cyclic copy of R, via X↦T, 1↦[G_d].

The exact previous theorem gives J_d=C_d+\mathcal B(T)G_d, with a constant C_d. Combining this with (3) and the free cyclic copy yields:
$$\boxed{\dim_k \operatorname{span}\{T^a[J_d]:0\le a<p²\}=2p−1,\qquad
\operatorname{Ann}_R([J_d])=(u^{2p−1}).} \tag{5}$$
In fact (5) holds for the actual functions without quotienting by constants: (T−1)^{2p−1} kills both C_d and \mathcal B(T)G_d by (3), while the same operator to power 2p−2 does not even kill [J_d]. Every smaller polynomial annihilator would contradict the free cyclic copy. In particular
$$(T−1)^{2p−1}J_d=0,\qquad (T−1)^{2p−2}J_d\ne0.$$
Equation (4) becomes the precise function identity
$$
J_d(P−pS_0)−J_d(P)
=−C\sum_{r=1}^{p−1}\frac1r\sum_{j=0}^{p−1}G_d(P−(r+pj)S_0). \tag{6}
$$
Its right side is nonzero by faithfulness. The second difference under translation by pS_0 is zero. Both curves have exactly the same universal operator, without losing any of their own old signed coefficients.

## 4. Scope for the original arithmetic pairing

Let \mathcal W_{p,q}(f)=\sum_{P\in E[q]\setminus\{O\}} w(P)f(P) for the actual q and actual norm labels of the earlier R3/R47. Every translate here is regular on this nonzero grid, because gcd(q,Mp)=1. Since \mathcal W_{p,q}(1)=0, (3) gives the exact identity
$$ W_d/c=\mathcal W_{p,q}\big((T−1)^{(p−1)^2}U(T)G_d\big). \tag{7}$$
In (7) the unit U only needs its class modulo u^{2p−1}, but all its coefficients there must be the actual ones from (2). Replacing U by an arbitrary unit changes the prescribed functional. The group action in (5)–(6) does not preserve E[q]\setminus\{O\}; indeed translating any point of E[q] by a nonzero p-power torsion point leaves E[q]. In particular neither nonzero (6), nor its nonzero residue vector, nor invertibility of U gives a nonzero value of (7). The annihilator and dimension in (5) are statements over k for each fixed p, not a characteristic-zero fixed lattice bound.

This determines exactly the available translation rank for the original Miller residue operator and removes dependence on the unknown resonant offsets in its first p-subgroup difference. It does not show a single new successful study prime. The remaining arithmetic problem is nonvanishing of the specified original pairing for infinitely many p, or the separate exact complete-progression C_q criterion. Neither completion criterion for Sha is established.
