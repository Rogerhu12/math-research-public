# R3244 — Almost every ordinary study prime has a short inert reduction with many actual Kummer values in every large set of first directions

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-almost-every-ordinary-study-prime-has-a-short-inert-reduction-with-many-actual-kummer-values-in-every-large-set-of-first-directions.md)。以下保留全部证明正文。

# Almost every ordinary study prime has a short inert reduction with many actual Kummer values in every large set of first directions

Let $A=E_{225}$, $K=\mathbf Q(\sqrt{-3})$, and fix the original old toric map on the indefinite quaternionic curve for $(-3,10)$. Use the strong split study ray and the graph coordinate of the [direct fixed-curve construction](../notes/2026-12-13-direct-points-on-the-fixed-coefficient-225-curve-generate-the-specified-global-heegner-orbit-at-every-wild-depth.md). Write $M$ for a fixed sufficiently divisible fine old level, divisible by $3$, and clear the fixed old denominators. For all but a relative density-zero set of study primes $p$ on this ray there is a good inert prime $q$ with
$$
 q\equiv-1\pmod {Mp},\qquad p^{19/10}<q\ll_M p^{25/13}.                         \tag{1}
$$
The following conclusions hold at the same $q$ simultaneously. At the reduced maximal-order CM root $x$, write $S$ for any subset of the $p-1$ nonhorizontal first directions. Follow all the $p$ forward second steps from each direction in $S$. If $|S|\ge p^{12/13+\epsilon}$, the resulting **actual** original old-projected raw conductor-$p^2$ points have at least
$$
                 c_M\,p^2/q\ \gg_M p^{1/13}                                     \tag{2}
$$
different values in $A[p]$ after reduction and multiplication by $k=(q+1)/p$. The implied lower bound holds for all sufficiently large $p$ for each fixed $\epsilon>0$. Differences may be taken from a fixed base point. At all but $O_M(q/p+1)$ of the first directions there is even a projective frame on its full next $p$-sphere for which the **linear angular moment** of the actual $A[p]$ readings is nonzero. The frame and the nonzero coefficient component in this last statement may depend on the direction.

## A short reduction for the required study primes

Use the lower bound of [Baker and Harman, *The Brun–Titchmarsh theorem on average*, Theorem 1](https://doi.org/10.1007/978-1-4612-4086-0_4), with fixed residue $-1$ and exponent $13/25$. For moduli $d$ on a dyadic interval of size $X^{13/25}$ it gives $\pi(X;d,-1)\gg X/(\varphi(d)\log X)$ outside $O_A(X^{13/25}/\log^A X)$ exceptional integer moduli. For $P\le p<2P$ take $X=(2MP)^{25/13}$ and $d=Mp$. The exceptional primes are $O_{A,M}(P/\log^A P)$, which remains negligible after imposing any fixed positive-density strong splitting conditions on $p$. Trivially the candidates below $p^{19/10}$ account for $O_M(p^{9/10}+1)$, whereas the lower bound is $\gg_M p^{12/13}/\log p$. This gives (1). The fixed multiple $M$ belongs in the sieve modulus: a result restricted to prime moduli would not suffice here.

## The fixed map and the first-direction collisions

On the fixed fine old cover the old point map $\Phi$ is a finite sum of the rational parametrization composed with old right translations, multiplied on the elliptic target by the old character coefficients in $\mathcal O_K$. The translations act on the canonical tower over $\mathbf Q$. Thus $\Phi$ is defined over $K$ on this tower, up to an additive base-point normalization which can also be removed by differences. The old mark and character are kept when following a study edge. The [old differential calculation](../notes/2026-12-10-the-two-fixed-waldspurger-values-in-the-first-differential-of-the-actual-heegner-parametrizations.md) describes these translations; the [direct point comparison](../notes/2026-12-13-direct-points-on-the-fixed-coefficient-225-curve-generate-the-specified-global-heegner-orbit-at-every-wild-depth.md) gives a nonzero old-projected germ on the original row, although its first differential at the initial point vanishes. In particular $\Phi$ has a fixed positive degree $D$ on the component of $x$. After finitely many fixed exclusions its reductions there are finite of degree $D$. The strong split study ray can include $p\equiv1\bmod M$, so all the endpoints at even distance lie on this same component.

The supersingular points can be given the scalar $-q$ model over $\mathbf F_{q^2}$; its full old mark descends because $-q\equiv1\bmod M$. Equivalently, on the supersingular Shimura set the square of geometric Frobenius acts by the central scalar at $q$, which is trivial on the prescribed old markings. The fixed map and all point differences in question therefore take values over $\mathbf F_{q^2}$. Since $a_q(A)=0$, its squared arithmetic Frobenius equals $[-q]$ and $A(\mathbf F_{q^2})=A[q+1]$. Multiplication by $k$ realizes its quotient by $pA(\mathbf F_{q^2})$ as $A[p]$, with at most $k^2$ elements above each value.

Let $y_t$ be the first neighbor for a slope $t$ and put $v_S=\sum_{t\in S}\delta_{y_t}$. The total number $C$ of ordered collisions of distinct first directions at a common marked endpoint satisfies, for every $\eta>0$,
$$
                       C\ll_{\eta,M}(1+p^2/q)p^\eta.                              \tag{3}
$$
Indeed compose the first arrow with the dual of the second, identifying their marked endpoints. The result has norm $p^2$, preserves the root old mark (the dual contributes the scalar $p\equiv1\bmod M$), and has cyclic kernel. Otherwise it is $p$ times an automorphism of the marked root, which the fine level makes trivial, and the directions coincide. A cyclic norm-$p^2$ arrow has a unique middle subgroup of order $p$ and recovers the ordered pair, with at worst bounded multiplicity if one retains the original fixed stabilizers. In the [explicit maximal order at this CM root](../notes/2026-12-13-six-actual-supersingular-returns-on-the-fixed-quaternionic-curve-give-a-nonzero-original-angular-digit-at-every-depth.md), the norm equation is
$$
                        N(u)+10qN(v)=3p^2,\qquad u,v\in\mathcal O_K .
$$
There are $O(1+p^2/q)$ lattice choices for $v$. For each, the number of choices for $u$ is $O_\eta(p^\eta)$ by the divisor bound in the Eisenstein integers, including the single representation of zero. Dropping the order congruence can only increase the count. Consequently $\|v_S\|_2^2\le |S|+C$ for **every** $S$.

## Two steps and a linear moment on the second sphere

The old marked Brandt set has $V\asymp_M q$ centers on the norm fiber of the second step, by the mass formula. Its norm quotient has bounded size depending only on the fixed old level. All first endpoints have the same norm. The projection of $T_p v_S$ to the norm characters is therefore $(p+1)|S|/V$ on the target norm fiber. On the orthogonal complement $T_p$ has operator norm at most $2\sqrt p$ by Jacquet–Langlands and Deligne; the fine principal level makes the vertex measures equal. See the [marked Brandt argument](../notes/2026-12-13-prescribed-original-flag-transforms-on-genuine-returns-with-exactly-two-kolyvagin-conductor-primes-and-no-uncontrolled-euler-factor.md). In $T_p v_S$ the backtracking edges contribute exactly $|S|\delta_x$. They affect only one target. Thus the fraction of the fiber missed by all forward children is at most
$$
               \frac1V+\frac{4pV(|S|+C)}{(p+1)^2|S|^2}.                         \tag{4}
$$
For the stated size of $S$, (1) and (3) make this $o(1)$ uniformly in $S$. These forward children are exactly the original two-step cyclic graph points with slope lifting $t\bmod p$. At least $(1-o(1))V/D$ distinct raw elliptic images occur, and dividing this bound by $k^2$ proves (2).

For the last assertion let $S_0$ comprise first directions for which the full $(p+1)$-entry list of $[k]\Phi$ readings at $y_t$ is constant. Its returning entry is always $[k]\Phi(x)$, so every forward endpoint of $S_0$ lies in a **single** fiber of $[k]\Phi$, of size at most $Dk^2=o(V)$. If $|S_0|\gg q/p$, then $C=o(q/p)$ by (1) and (3). Formula (4), with a sufficiently large fixed implied constant in the lower bound on $|S_0|$, forces at least half the target fiber to be reached. It follows that $|S_0|=O_M(q/p+1)$.

Finally write $w(z)=z$ on $\mathbf F_p$ and $w(\infty)=0$. On a full sphere the difference $w(z+1)-w(z)$ equals $1-\mathbf1_{\infty}$. Conjugating by $\operatorname{PSL}_2(\mathbf F_p)$ puts the exceptional point at every possible flag. If every frame gave zero linear moment for a list $F$ valued in $A[p]$, it would follow that $F(L)=\sum_{L'}F(L')$ for every $L$. This forces constancy, proving the assertion outside $S_0$. An additive point normalization has zero linear moment. The argument detects many actual reductions already at depth two. The projective frame at a first neighbor is free in the nonvanishing assertion. The original usual-primary criterion prescribes the frame and a global angular weighting of the entire orbit.
