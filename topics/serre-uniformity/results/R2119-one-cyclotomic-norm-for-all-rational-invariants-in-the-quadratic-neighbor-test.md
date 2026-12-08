# R2119 — One cyclotomic norm bounds all rational invariants in the quadratic marked-neighbor test

Keep the notation and rational point $Y$ of the [quadratic marked-neighbor construction](R2119-a-rational-quadratic-mordell-twist-from-all-original-isogeny-neighbors.md). Fix $p>37$. Let $\mathcal J_p$ be the set of distinct nonintegral rational $J$ for which an original non-CM curve $E/\mathbf Q$ with that invariant and actual nonsplit Cartan normalizer prime $p$ has torsion $Y$. This includes all inputs on which the particular rational quadratic target $C^{(D)}$ has rank zero. The Cartan fields and discriminants of the curves in $\mathcal J_p$ can all vary. For a fixed nonsquare $b\bmod p$ put
$$
 F=\mathbf Q(\zeta_p)^+,\quad S_n=\sum_{x\in\mathbf F_p}\eta(x^2-b)\zeta_p^{nx},\quad
 S=S_1,\quad N_p=|N_{F/\mathbf Q}S|.
$$
Here $\eta$ is the Legendre symbol and $S_n=-1$ if $p\mid n$. The original denominator is $H_J$. We prove the simultaneous assertion
$$
                 \prod_{J\in\mathcal J_p} H_J^{1/p}\ \mid\ N_p,\qquad
           |\mathcal J_p|\le\frac{\log N_p}{\log(2p-1)}<\frac{p-1}{4}.
                                                                    \tag{1}
$$
In particular a fixed rational prime cannot reuse its part of this integer for multiple different rational invariants. The stronger local conclusion below specifies a unique candidate in $\mathbf Q_q$ and an explicit unit congruence when the first two Fourier slots have coprime reductions. The argument gives necessary conditions at every original shallow pole. It does not assert that a locally admissible candidate is rational or that it has an exceptional representation.

## The exact equation independent of the original curve

Write $Q$ for the Tate parameter at a pole $q$, normalized by $j(Q)=Q^{-1}+744+\cdots$. Write $Q=w^{6p}$. We give the exact normalization of both cusp directions, since the multiplicative summand matters for uniqueness. For the standard Tate differential $\omega_0=dz/z$ the universal form of the preceding note is
$$
 f(\tau)=p^2\eta_{\rm Ded}(p\tau)^4\eta_{\rm Ded}(\tau)^{-4\epsilon},
 \qquad k=2(1-\epsilon)\in\{0,4\}.
$$
The reference subgroup at infinity is $\mu_p$. The matrix $\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$ interchanges it with the étale line having parameter $Q^{1/p}$ and no root-of-unity phase; in the upper half-plane coordinates it exchanges the generators $1/p$ and $\tau/p$ of the corresponding lattice lines, up to sign. Hence in the standard source differential the latter line has normalization $\tau^{-k}f(-1/\tau)$. The transformation $\eta_{\rm Ded}(-1/z)=\sqrt{-iz}\,\eta_{\rm Ded}(z)$, with the multiplier fixed by [DLMF 23.18.5–23.18.7](https://dlmf.nist.gov/23.18), gives exactly
$$
         \tau^{-k}f(-1/\tau)=
         (-i)^k\eta_{\rm Ded}(\tau/p)^4\eta_{\rm Ded}(\tau)^{-4\epsilon}
         =\eta_{\rm Ded}(\tau/p)^4\eta_{\rm Ded}(\tau)^{-4\epsilon}.          \tag{2}
$$
The $p^2$ cancels the fourth power of the square root of $1/p$. The remaining fourth powers make the square-root convention immaterial. The fixed source sixth root is $w^p h(Q)$, $h(q)=\prod_{m\ge1}(1-q^m)^4$. Multiplying (2) by the $\epsilon$th power of this source root selects $w h(w^6)$ as the étale neighbor root. The universal substitutions $w\mapsto\zeta_p^a w$ now give $\zeta_p^{j/6}w h(\zeta_p^j w^6)$ for every label $j$. For $\mu_p$, the exact normalized sixth root on the quotient with differential $p^{-1}dz'/z'$ is $p^2 w^{p^2} h(w^{6p^2})$. The factor $p^2$ cancels in its marked coordinates against $p^4$ and $p^6$.

These identities apply to a potentially multiplicative local source in its original rational differential. In a Tate splitting extension write its pullback as $\alpha\omega_0$. The source discriminant is then $\alpha^{-12}\Delta(Q)$ and the quotient invariants have the factors $\alpha^{-4},\alpha^{-6},\alpha^{-12}$. Since the normalized modular form has weight $k$, its value acquires the factor $\alpha^{-k}$. On choosing the source sixth root $\alpha^{-2}w^p h(Q)$, the quotient sixth roots used on the fixed good curve change by $\alpha^{-k-2\epsilon}=\alpha^{-2}$. This cancels in both marked coordinates. In particular a quadratic twist or the choice of sign of the Tate uniformization gives the same equation. Another sixth root multiplies every formal logarithm by the same sixth root of unity, which does not affect its zero. This argument proves (2) over the universal Tate disk before specialization.

Use the good curve $Y^2=X^3-1728$. With the usual algebraic Tate signs, $c_4(u)=1+240u+O(u^2)$ and $c_6(u)=-1+504u+O(u^2)$. Put $L(z)$ equal to the formal logarithm of the marked point with Tate parameter $u=z^6$ and chosen root $z h(u)$. In the parameter $t=-X/Y$, the marked point has
$$
 t=-z h(z^6)c_4(z^6)/c_6(z^6)=z(1+740z^6+O(z^{12})).
$$
For $Y^2=X^3+B$, $X=t^{-2}-Bt^4+O(t^{10})$ and $dX/(2Y)=(1+3Bt^6+O(t^{12}))\,dt$. Hence, for $B=-1728$,
$$
 L(z)=\sum_{n\equiv1\ (6),\,n>0}\frac{c_n}{n}z^n,\qquad
          c_1=1,\qquad c_7=7\cdot740-5184=-4.                              \tag{3}
$$
Every $c_n$ is $q$-integral for $q>3$ by the good invariant differential and the integral Tate substitution. Changing the overall sign convention gives the same equation after division by the common leading unit. For the convergence bounds one can use (3) on $v_q(z)>1/(q-1)$ as in the predecessor.

In the chart $j\mapsto\mathbf F_p(v+jv_\infty)$ the coefficient of $j^2$ in its norm-form polynomial is $N(v_\infty)$. Consequently the exact ratio of the sign of the $j$th line to the sign of the multiplicative line is $\eta((j-j_0)^2-b_q)$ with $b_q$ nonsquare. The factor formerly removed as a global sign therefore cancels in the multiplicative summand too. Set $w_*=\zeta_p^{j_0/6}w$ and $Z=w_*^6$. In the multiplicative slot $w_*^{p^2}=w^{p^2}$, and $Z^p=Q$. On writing $b_q=bv^2$, $v\in\mathbf F_p^\times$, the change $j-j_0=vx$ identifies all the Fourier slots through the *same* embedding of $F$ into $\overline{\mathbf Q}_q$ (the change $\zeta_p\mapsto\zeta_p^{v/6}$). Dividing the logarithm of the signed sum by the sign at infinity and by $w_*$ gives the following fixed power series with coefficients in $F$:
$$
 \begin{split}
 G(Z)={}&\sum_{k\ge0}\frac{c_{1+6k}S_{1+6k}}{1+6k}Z^k\\
 &\quad +Z^{(p^2-1)/6}\sum_{j\ge0}\frac{c_{1+6j}}{1+6j}Z^{p^2j}.
 \end{split}                                                               \tag{4}
$$
Thus for each $J\in\mathcal J_p$ having a pole at $q$, some embedding of this one series has a zero of valuation $v_q(H_J)/p\ge1$, with $Z^p$ the unique small Tate parameter of that $J$. The torsion hypothesis kills the formal logarithm. Additional preimages or zeros cannot create fictitious rational invariants in the upper bound.

## Valuations of all the roots on one disk

Every pole $q$ satisfies $q\ge2p-1$ and $q\equiv\pm1\bmod p$, so it splits completely in $F$. Fix one degree-one prime $\mathfrak q$ of $F$ over it. Put $t=v_{\mathfrak q}(S)$. The earlier Plancherel estimate $N_p\le(p+1)^{(p-1)/4}$ gives $t<(p-1)/4$. Denote the coefficient of $Z^k$ in (4) by $g_k$. It has
$$
 v_{\mathfrak q}(g_k)\ge-v_q(1+6k).
$$
Indeed any term from the second sum has $1+6k=p^2(1+6j)$ and $q\ne p$. Thus $G(qX)$ belongs to the restricted integral power series ring and its coefficients tend to zero. Let $m$ be the minimum valuation of its coefficients and let $r$ be the last index attaining $m$. The constant coefficient gives $m\le t$. For an index with $v_q(1+6k)=a\ge1$ one has
$$
       k-a\ge (q^a-1)/6-a\ge(q-7)/6>(p-1)/4>t .
$$
Such an index cannot attain the minimum. At every other index the valuation is at least $k$, so $r\le m$. The restricted-series Weierstrass preparation theorem, [Bosch, *Lectures on Formal and Rigid Geometry*, §2.2, Corollary 9](https://math.bu.edu/people/yangzhe/Bosch_FormalRigidGeometry.pdf#page=25), applied to $q^{-m}G(qX)$, gives a monic degree-$r$ polynomial with integral coefficients, times a unit with unit constant term. Equivalently this is the Newton polygon for its closed unit disk. The sum of the valuations of all its zeros $X_i$ on that disk, taken with multiplicity in an algebraic closure, is $t-m$, and their number is $r$. In the original coordinate this proves
$$
                 \sum_{\substack{G(Z)=0\\ v_q(Z)\ge1}}v_q(Z)
                       = r+t-m\le t.                                         \tag{5}
$$
If $t=0$ there is no admissible zero. Distinct rational $J$ with pole at this $q$ have distinct Tate parameters since $j(Q)$ is a function, so they cannot correspond to the same root in (5). Choose one actual embedding and root for each such $J$; there are finitely many roots available. Summing (5) over the primes of $F$ over $q$ yields
$$
              \sum_{J\in\mathcal J_p}v_q(H_J)/p\le v_q(N_p).
$$
This holds for each possible pole $q$; every $J$ counted has at least one. It proves both the finiteness and the product in (1), and the cardinality follows from $H_J^{1/p}\ge2p-1$.

## The second Fourier slot and the actual rational unit

Let $\sigma_7(\zeta_p)=\zeta_p^7$, interpreted on $F$. At a pole and embedding with $t>0$ and $v_{\mathfrak q}(\sigma_7S)=0$, the derivative of (4) at zero is the unit $-4\sigma_7S/7$. The restricted series $G(qX)/q$ has reduction equal to a linear polynomial with nonzero linear term: for $k\ge2$ the coefficient valuation after the division is at least one by the preceding bounds. Hensel's lemma and (5), or its degree-one Weierstrass polynomial, give one admissible root in $\mathbf Q_q$. It has valuation exactly $t$, since in (4) all terms after the linear one have valuation at least $2v_q(Z)$ at a root of positive integral valuation. The bound for indices divisible by $q$ follows from $(k-2)v_q(Z)\ge v_q(1+6k)$ there. Hence at this embedding the only possible rational $J$ obeys
$$
 \frac{J^{-1}}{q^{pt}}\equiv
          \left(\frac{7S}{4q^t\,\sigma_7S}\right)^p\bmod q^t,\qquad
                       v_q(H_J)=pt,                                          \tag{6}
$$
with the right side viewed via $\mathfrak q$. Indeed $Z\equiv7S/(4\sigma_7S)\bmod q^{2t}$, while $J^{-1}=Q+O(Q^2)$ and $Q=Z^p$. The at-most-one assertion concerns the entire $q$-adic value through (4); the finite congruence alone is a necessary test.

For completeness $F=\mathbf Q(S)$. If $\sigma_uS=S$, the unique rational relation among $1,\zeta_p,\ldots,\zeta_p^{p-1}$ and equal coefficient sums imply $\eta(x^2-b)=\eta(u^2x^2-b)$ for every $x$. If $u\ne\pm1$ the product polynomial has four distinct roots and no rational root in $\mathbf F_p$, so its quadratic character sum has absolute value at most $3\sqrt p$ by the Weil bound, whereas the asserted equality gives $p$. This proves the claim for $p>37$. If $q\mid N_p$ and $q\nmid[\mathcal O_F:\mathbf Z[S]]$, then $q\ne p$ (the sum $S$ is $-1$ modulo $1-\zeta_p$). Its minimal polynomial has a simple linear factor at zero modulo $q$, since $q$ is unramified and prime to this index. Thus exactly one prime over $q$ has $t>0$ and it has degree one. Since $F$ is Galois, $q\equiv\pm1\bmod p$ already follows. No conjugate other than $S$ vanishes at that prime; in particular $\sigma_7 S$ is a unit because $7\ne\pm1\bmod p$. For an actual input using this pole, (6) consequently has $t=v_q(N_p)$ and supplies the sole possible rational $J$ at this $q$. When $q$ divides the order index, (5) and the total budget (1) continue to hold. The index caveat shows why the original Tate congruence alone cannot be used to discard the degree-one prime factors of $N_p$.


## Verification and quantitative scope

The complete [immutable source](https://github.com/Rogerhu12/math-research-public/blob/03a1680dae548998cc1013856f17b769e199ade0/topics/serre-uniformity/notes/2026-12-08-one-norm-for-all-rational-invariants-in-the-quadratic-marked-neighbor-test.md) has been read in full by two independent reviewers. The exact eta transformation, cancellation of differential factors, the common Fourier embedding in every slot, and the coefficient \(c_7=-4\) were checked separately. The root reviewer also directly read the cited restricted-series theorem, including its unit criterion and order convention.

Here the order used in preparation is the **last** coefficient of maximal absolute value. For the normalized series \(q^{-m}G(qX)\), that order is \(r\). Its Weierstrass polynomial has all roots on the closed unit disk, since it is monic with integral coefficients. The remaining factor is a unit of Gauss norm one and has constant term of valuation zero. Thus the product of all polynomial roots has valuation \(t-m\), which justifies the equality, as well as the upper bound, in (5). This is why zeros with valuation exactly one in the original coordinate are counted correctly.

This simultaneous theorem strengthens the preceding single-input divisibility: it permits changes of \(E\), \(K\) and \(\Delta\) while retaining one finite integer and one power series for fixed \(p\). It still requires the actual marked-neighbor point \(Y\) to be torsion; rank zero of its stated rational target is sufficient but is not imposed on all curves. In particular the count in (1) is not a uniform bound on all non-CM rational points of \(X_{\rm ns}^+(p)\).
