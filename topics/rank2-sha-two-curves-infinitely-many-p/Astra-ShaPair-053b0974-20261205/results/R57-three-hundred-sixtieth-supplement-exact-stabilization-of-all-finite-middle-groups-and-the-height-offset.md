# An eventual exact elementary-divisor formula for the full finite companions

R57 Supplement 360. This combines R243 and R353–357. For either original curve, fix two independent rational points and a sufficiently large rational study prime \(p\) of **either** splitting type. Exclude primes dividing their index modulo torsion. Put
\[
  q_p=p-\chi_{-4}(p),\quad t_m=q_pp^{m-1},\quad
  B_{j,m}=\mathcal B_d(jt_m)[p^\infty]\qquad (m,j\ge1).
\]
All these are actual finite groups on the rational lattices of R354. In particular they have the perfect alternating pairings with compatible Weil polarizations of R355. Let \(F\) be the finite quotient by the maximal divisible subgroup of the original usual \(\mathrm{Sha}[p^\infty]\), write \(p^e\) for its exponent (one if trivial), \(h=\log_p\#F\), and \(c\) for the original Sha corank.

There is an integer \(\nu\ge0\) given by the valuation of the nonzero anticyclotomic Mordell–Weil height in the normalization below. If \(c=0\), then **for every** \(j,m\) with \(m+v_p(j)>e+\nu\),
\[
        B_{j,m}\ \simeq\ F\ \oplus\
               (\mathbf Z/p^{m+\nu+v_p(j)})^2.                      \tag{1}
\]
The summands here are abstract groups. An orthogonal decomposition exists for the finite perfect alternating forms, with the actual elliptic Cassels–Tate form on the finite quotient. Neither canonical lifts from \(F\) nor a splitting at infinite level are required as input data.

Regardless of \(c\), there is a simultaneous sharp dichotomy for the **whole orders**, with \(M=m+v_p(j)\):
\[
 \frac{\#B_{j,m}}{p^{2M}}=
                p^{h+2\nu}\quad(c=0,\ M>e+\nu),\qquad
 \frac{\#B_{j,m}}{p^{2M}}\ge
                p^{h+cM}\quad(c>0,\ M\ge e).                       \tag{2}
\]
In the second branch \(c\ge2\). In particular, for fixed \(p\) the normalized orders are eventually constant for **all unit multipliers simultaneously** or tend to infinity at least exponentially in \(M\). As a concrete consequence, for any \(p\) under consideration, if for some \(j,m\) one has
\[
                  \#B_{j,m} < p^{4M}
\]
then the original primary is finite, and the strict inequality holds at all sufficiently large \(M\) if the primary is finite. This last consequence is only a pointwise criterion.

## The marked numerator at either kind of prime

It suffices to take the unit multiplier \(u=j/p^{v_p(j)}\) and depth \(M\), since the two lattices and forms are literally the same at \(jt_m=u t_M\). On the saturated rational plane let \(P_{i,M}\) denote Kummer images under R354. We claim
\[
      p^M\langle P_{1,M},P_{2,M}\rangle_{B_{u,M}}
                \equiv u H_p(P_1,P_2)\pmod{p^M},                 \tag{3}
\]
where the left side means taking a representative in \(p^{-M}\mathbf Z_p\) and multiplying it by \(p^M\) **before** reduction. The alternating integral form \(H_p\) is independent of \(M,u\), and nonzero. Define \(\nu=v_p H_p(P_1,P_2)\). An integral change of saturated basis has unit determinant. At inert primes this is R357 (1), \(k=M\). The scalar extension there is unramified and the induced bases can be taken from the fixed CM decomposition of R354: if \(v\) is its rank-one generator the evaluation maps tensor by \(b(v)^{u t_M}\). The split character action after this identification is the same as in R357; a common determinant convention from the Weil form therefore gives the corresponding scalar extension of (3). In particular the finite numerators, and hence their limit, descend.

For clarity here is the ordinary calculation as well. Choose \(K\to\mathbf Q_p\) at \(\mathfrak p\) and use \(\psi=\kappa_{\mathfrak p}\) on the corresponding component of \(T_pE\), as in R243. In R354 the multiplier on that component over \(K\) is \((\psi/\psi^c)^{u t_M}\), on the other component its inverse. Modulo \(p^{2M}\) the two multipliers are
\[
          1\pm u p^M\ell,\qquad
          \ell=(p-1)(\log_p\psi-\log_p\psi^c)/p .
\]
The torsion part is killed by \(p-1\); all higher exponential terms vanish at this precision. Local invariants of each character at both primes are zero, by the ordinary trace and inertia checks in R354. The integral usual condition is the full connected and zero étale condition, with exact reductions. A primitive linear combination \(x\) of \(P_1,P_2\) in their \(\mathbf Z_p\)-span has localization zero at the rational study prime by the one-dimensional logarithm, and hence at both primes over it; at the fixed old primes the cohomology vanishes. Complete \(x\) to a basis \(x,y\).

Use (2) of R355 with the actual companion, and the strict first-input calculation of R357. Namely for \(x\) use a ground integral lift globally and the coboundaries of its local trivializations at the places of \(S\). On the first CM component the global coboundary divided by \(p^M\) is \(u\ell\cup e_\mathfrak p x\); the local differences are precisely the corresponding cone terms. On the second component replace \(\ell\) by \(-\ell\). The two terms in the compact trace agree by conjugation, which in this case also swaps the two places over \(p\). Their sum divided by the restriction degree two gives the trace on the first component. Hence the form on the right of (3) on \(x,y\) is, up to the common sign,
\[
 \operatorname{tr}_{K,S}(\ell\cup (e_\mathfrak p x)_c\cup e_{\bar{\mathfrak p}} y).
\]
It equals the Poincaré height on this strict pair for the idele character \(\ell\): as in R357, at each of the two study places the projection of the lifted class is zero, so the splitting evaluates only the central multiplicative class. Thus we may use exactly the ordinary rigidified splittings of R243. Here we take the bilinear Poincaré form itself, without replacing it by a separately normalized quadratic form. In particular there is no normalization ambiguity in the valuation, since (3) defines the number by its reductions.

The one-place Poincaré matrix in these slots minus its transpose gives the alternating matrix for \(\log_p\psi-\log_p\psi^c\), by conjugation, symmetry and CM adjunction as in R243. Its off-diagonal difference is nonzero: the comparison (7)–(9) in R243 identifies its class modulo \(\mathcal L_p\) with a nonzero rational multiple of the difference of the two indicated semiabelian logarithms. This applies on the original rational basis, before passing to the strict linear combination. Multiplication by \((p-1)/p\) and an invertible basis change preserve nondegeneracy over \(\mathbf Q_p\). The compact cup formula is integral and gives (3) on \(x,y\), hence on the whole plane by alternation. This proves the claim.

## Recovering the whole group, including the offset

By R354 and the elliptic Kummer sequence, as abstract groups
\[
              B_{u,M}[p^M]\simeq
        (\mathbf Z/p^M)^{2+c}\oplus F[p^M].
\]
Indeed the divisible subgroup splits and the finite quotient is the one specified above. This already gives (2) when \(c>0\), and \(\#B_{u,M}\ge p^{4M}\) in that case at **every** depth, by parity.

Suppose \(c=0\) and \(M>e+\nu\). A finite abelian \(p\)-group with a perfect alternating form is an orthogonal sum of hyperbolic pairs of cyclic factors of matching order. To check this, take an element of largest order and a partner pairing to a fraction with that denominator, by perfectness. Normalize the partner by a unit. The pair is perfect and splits off orthogonally by subtracting the two cross coordinates. Induct on the order. In particular the multiset of exponents determines the isometry class.

Thus there is exactly one long pair \(L=(\mathbf Z/p^a)^2\) of exponent \(a\ge M\) in \(B_{u,M}\). The other pairs have the exponents of \(F\), since truncation at \(M\) retains all of them. They form a summand \(F'\) isometric to \(F\) with its perfect Cassels–Tate form. The projections of the two indicated Kummer classes to \(L[p^M]\) form a basis: after multiplication by \(p^{M-1}\) the short summand vanishes, while the two original residual Kummer classes are independent by the choice of study primes. This gives independence modulo \(p\) in the free length-\(M\) pair and proves the assertion.

The two classes pair in the whole group to a value of exact order \(p^{M-\nu}\) by (3). The contribution of \(F'\) has order at most \(p^e<p^{M-\nu}\). Thus the projected pair has that same exact order. But the pairing on a basis of \(L[p^M]=p^{a-M}L\) has order \(p^{\max(2M-a,0)}\), by multiplying the primitive pairing by \(p^{2(a-M)}\) and by a unit determinant. It follows that \(a=M+\nu\). This proves (1) and all of (2). In particular a nonzero height on the rational plane detects the exact offset on the finite branch; its nonvanishing alone does not remove the additional divisible directions on the other branch.

For example, whenever the original primary is finite,
\[
 \lim_{M\to\infty}\frac{\#\mathcal B_d(q_p p^{M-1})[p^\infty]}{p^{2M}}
     =\#\mathrm{Sha}(E_d/\mathbf Q)[p^\infty]\cdot
                    |H_p(P_1,P_2)|_p^{-2},
\]
with eventual equality. Otherwise the same limit is \(+\infty\). These are statements about the actual full middle groups, not about their truncations alone. This pointwise formula gives no cross-prime upper estimate.
