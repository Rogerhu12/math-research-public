# R2547 — One unweighted tame CM orbit realizes all genuine division digits with height independent of the study prime apart from its logarithm

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-unweighted-tame-cm-orbit-realizes-all-genuine-division-digits-with-height-independent-of-the-study-prime-apart-from-its-logarithm.md)。以下保留全部证明正文。

# One unweighted tame CM orbit realizes all genuine division digits with height independent of the study prime apart from its logarithm

Use the two weight-zero fixed residue maps, the rank-two division-difference homomorphism $\mathfrak d_r$ and the full orbit field $L$ of [the two-generated fixed field](../notes/2026-12-12-one-two-generated-fixed-field-with-zero-whole-weil-chatelet-primary-and-prime-supported-division-differences-of-the-original-points.md). The external characteristic $q$ is fixed and inert; its place of $F$ has residue field $k_0$ and scalar Frobenius $m=(-q)^f$. For every sufficiently large strong ordinary $r=\alpha\rho$ write $\Delta=\operatorname{Gal}(F_{r,1}/F)=\mathbf F_r^\times$ for the pure tame orbit. Use the coordinates $T_\alpha E_1\oplus T_\rho E_1$ of $\mathfrak d_r$, equivalently the two CM division differences. The theorem is unchanged if either coordinate is multiplied by a unit in making the comparison with integer $r$-division.

There is one fixed nonconstant map $f:X\to E_1$ based at the original mark $P_0$ such that for **every** primitive level-$r$ CM point the actual unweighted point $Q=f(P_{\zeta_r})$ has primitive readings in both components. It is supported only at $r$ among the large strong study primes. If its coordinates are $x_r,y_r$, both $r$-adic units in Tate bases, then throughout the whole tame orbit
$$
        \mathfrak d_r(\sigma_a Q)=(\langle a\rangle x_r,
                       \langle a\rangle^{-1}y_r),\qquad a\in\Delta,     \tag{1}
$$
where here $\langle a\rangle$ denotes the Teichmüller lift of the residue $a$ (not its principal-unit part).

At every precision $r^N$ every pair of target coordinates is realized by an actual point $B Q$ with $B\in\mathbf Z[\Delta]$ and
$$
                  \|B\|_1\le 6(9^N-1)/8,\qquad
                  \widehat h(B Q)\ll_f 81^N\log r.                     \tag{2}
$$
No integral CM multiplier on the point is needed. In particular two ordinary integer combinations of translates realize independent primitive directions at any depth; the entire orbit used has degree $r-1$ prime to $r$.

## The two local characters on an individual point

Use a fixed map $f$ from the [elliptic power of the fine curve](../notes/2026-12-11-full-kummer-rank-of-the-individual-quasi-canonical-cm-points-in-one-fixed-elliptic-power.md) with $f^*\omega_{E_1}(P_0)\ne0$. Such a map exists because the reference differential, a fixed linear combination of these pullbacks, is nonzero there. Exclude the fixed primes of the maps, marking, and derivative.

At each of the two selected study places the completed regular parameter of the fine modular curve at the canonical lift is, up to an integral change with unit derivative over the unramified local extension, the Serre–Tate parameter $t-1$. The primitive mixed cyclic $r$-isogeny gives a primitive $r$th root for $t$: the two axes are interchanged at the other place, leaving the same conductor-one-step assertion. Equivalently the deformation admits the conductor-$r$ CM order, so its Serre–Tate coordinate is killed by $r$ and is not the canonical coordinate one; this follows from the lifting equation for CM endomorphisms on the multiplicative Serre–Tate parameter. The strong old marking identifies the canonical quotient with the same center. Since $f(P_0)=0$ and its derivative is a unit, the formal elliptic parameter of $Q$ has valuation $1/(r-1)$ at both places.

First work at the place where $\alpha$ is connected. The orbit local field is totally tamely ramified of degree $r-1$. Tame inertia with label $a$ acts on its first parameter quotient by $a$, by its cyclotomic action on the first-order term of $\zeta_r-1$. Project $Q$ modulo $\alpha$ onto this tame character using the idempotent with coefficients $a^{-1}/(r-1)$. The projected point still has a nonzero first parameter term, because the formal group law is addition on this quotient. One may use integral representatives of the idempotent on the point for this assertion. It is not $\alpha$-divisible in the local orbit field. A root must be formal since the connected isogeny has trivial geometric special-fiber kernel; on the maximal ideal its linear coefficient has positive valuation and its higher terms have degree at least two, so its output has zero first parameter term. This proof needs no estimate for the logarithm of a torsion-boundary point.

By prime-to-$r$ descent, the projected residual Kummer class is a nonzero class over $\mathbf Q_r$ in the unramified line with character $\overline{\Psi_\alpha/\vartheta}=\bar\Psi_\rho$. Its Frobenius scalar is nontrivial by nonanomaly, and its local $H^1$ is one-dimensional. The marked commutator $h_{z,v}$ detects every such nonzero class, by the [residual normal-basis evaluation](../notes/2026-12-12-one-exterior-prime-reads-the-genuine-ordinary-central-derivative-to-every-prescribed-precision.md) and the unit tame averaging factor. At the conjugate study place the tame label $a$ acts on the first parameter term by $a^{-1}$, since $\vartheta$ there is inverse cyclotomic on tame inertia. The connected line is $\rho$, the corresponding projected local class has nontrivial unramified character $\bar\Psi_\alpha$, and the conjugate reader detects it by the same argument. The point is unramified at every other study prime.

We give the integral covariance to see that these projected evaluations are the ones of the unweighted point. For any point over $F_{r,1}$, the connected Kummer evaluation at the opposite-place local commutator is zero: the indicated isogeny there is étale, and the commutator belongs to inertia of the finite orbit field because it fixes that abelian field. At the connected place choose the tame lift $\tau$ of the reader with connected character a primitive Teichmüller unit $w$. The product $h_{z,v}$ sums the conjugates $\tau^j h_0\tau^{-j}$, $0\le j<r-1$, on the point Kummer evaluations. Conjugating the product by $\tau$ leaves its evaluation unchanged, since the wrapped term is conjugated by $\tau^{r-1}$ which fixes the point and acts trivially on its connected Tate line. Every term already fixes all the old orbit points and the torsion, so the evaluations used in this cyclic permutation are additive. Kummer functoriality now multiplies the reading of $\tau Q$ by $w$ relative to that of $Q$. On the other connected line the same global orbit label multiplies the value by $w^{-1}$. This proves (1) first for arbitrary points at this tame level, then shows the projected nonzero residual evaluations just obtained are exactly those of $Q$. The two coordinates are therefore primitive. The canonical map has pure $r$ support on this orbit by the unramified-place calculation.

In the height for the symmetric degree-one divisor on $E_1$ one also has
$$
             \widehat h(Q)=\frac{6\deg f}{\deg(j:X\to\mathbf P^1)}
                                      \log r+O_f(\sqrt{\log r}).
$$
Indeed the stable Faltings conductor correction is exactly $\tfrac12\log r$ for a split conductor prime. The stable Faltings and absolute $j$-height comparison then gives $h(j)=6\log r+O(\log\log r)$. The pullback of the symmetric divisor differs from $(\deg f/\deg j)j^*\mathcal O(1)$ by a rational divisor of degree zero; its height is $O_f(\sqrt{1+h(j)})$ by the Jacobian height pairing. These are the height and degree computations of the [individual-point theorem](../notes/2026-12-11-full-kummer-rank-of-the-individual-quasi-canonical-cm-points-in-one-fixed-elliptic-power.md) and the [stable conductor formula, Theorem 1.3](https://doi.org/10.1186/s40993-017-0077-7). All translates have the same height by Galois invariance.

## A bounded carry in the actual tame group ring

Divide the two coordinate targets by $x_r,y_r$ in $\mathbf Z_r$. Then evaluation of $\mathbf Z[\Delta]$ is the ring map $\sigma_a\mapsto(\langle a\rangle,\langle a\rangle^{-1})$. Modulo $r$ every ordered pair is a sum of six entries $(a,a^{-1})$. In fact for a prescribed nonzero first coordinate $u$, take two entries indexed by $a,u-a$ with $a\ne0,u$. Their second-coordinate sum is $u/(a(u-a))$ and has exactly $(r-1)/2$ possible values, by the involution $a\leftrightarrow u-a$ with its single fixed point. Decompose any desired first coordinate as a sum of three nonzero $u_i$. Cauchy–Davenport applied to the three second-coordinate sets then fills $\mathbf F_r$ for $r\ge7$.

There is an $a\ne0,-1$ for which $x=\langle a\rangle+1-\langle a+1\rangle$ has valuation exactly one. If every such sum vanished modulo $r^2$, induction from $1$ would give $\langle j\rangle\equiv j\bmod r^2$ for $1\le j\le r-1$, contradicted by $\langle-1\rangle=-1$. Put $y=\langle a\rangle^{-1}+1-\langle a+1\rangle^{-1}$. If $y=0\bmod r$, then $a^2+a+1=0\bmod r$. For $r>3$ this makes $\langle a\rangle$ a nontrivial cube root, and $\langle a+1\rangle=-\langle a\rangle^2=1+\langle a\rangle$, contradicting the choice of $x$. Thus $y$ is a unit.

With the involution $\sigma_a^\vee=\sigma_{a^{-1}}$, take
$$
             A=\sigma_a+1-\sigma_{a+1},\qquad H=A A^\vee .
$$
Its two evaluations are exactly $(xy,xy)$. In particular $\eta=xy$ is a common uniformizer and $\|H\|_1\le9$. Realize the first residue of a desired pair by a six-term sum $B_0$, subtract its actual pair and divide by $\eta$ in both coordinates. Repeat this operation $N$ times. The integer operator $\sum_{j=0}^{N-1}H^j B_j$ gives the required pair modulo $r^N$ with the stated geometric-series length. Finally the triangle inequality for $\sqrt{\widehat h}$ bounds $\widehat h(BQ)$ by $\|B\|_1^2\widehat h(Q)$. This proves (2).

## Independence of the finite external-place precision

At the common fixed external place, $L$ is completely split, so the group $E_1(L)$ embeds in the fixed compact group $E_1(F_v)$. The graph of the division difference on the actual group is dense in
$$
              \overline{E_1(L)}^{\,v}\ \times\ \prod_r T_r E_1 .
$$
For a finite list of depths use the pure supports and (2) to realize all target residues. The integer $(m-1)q^j$ kills the finite residual point group and puts every point in any prescribed identity neighborhood for large $j$, uniformly in the point, by compactness and the formal group at $v$. It is a unit at every study prime in the list; predivide the prescribed residues by it. This realizes all finite vertical targets over arbitrarily small external neighborhoods. Translating by actual points proves the whole graph assertion. This describes freedom on the full point group and on integer combinations of a tame orbit. The original numerator in its designated angular window is a specified combination, and (2) does not assert its nonvanishing.
