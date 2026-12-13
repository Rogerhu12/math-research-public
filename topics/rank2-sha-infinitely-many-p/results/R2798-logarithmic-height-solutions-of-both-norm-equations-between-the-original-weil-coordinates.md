# R2798 — Logarithmic-height solutions of both norm equations between the original Weil coordinates

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-logarithmic-height-solutions-of-both-norm-equations-between-the-original-weil-coordinates.md)。以下保留全部证明正文。

# Logarithmic-height solutions of both norm equations between the original Weil coordinates

Fix $E/\mathbf Q$, an odd integer $n\ge3$, and a rational usual $n$-Selmer covering $\pi:X\to E$. Let $F=\mathbf Q(E[n])$. Take a symplectic basis $T_1,T_2$ for $E[n]$, with their two Weil-coordinate characters as in R2794. Suppose both characters have order $n$. Write $a,b\in F^\times$ for the corresponding representatives, and $F_a=F(a^{1/n})$, $F_b=F(b^{1/n})$ for the actual coordinate fields. There are elements $u\in F_a^\times$ and $v\in F_b^\times$ with
$$
N_{F_a/F}u=b,\qquad N_{F_b/F}v=a,\qquad
h(u)\le h(b)/n+C_E\log(2n),\qquad
h(v)\le h(a)/n+C_E\log(2n). \tag{1}
$$
For the small integral $a,b$ of R2794 both solutions have logarithmic absolute height $O_E(\log(2n))$. The same pair of representatives works for the two equalities. The first formula only requires the first character to have full order. No local-to-global assumption for a norm equation is used: the scalar in (1) is formed in the true eigenspace of the original covering.

If $b$ is a unit, there is also an integral ideal $I$ of $F_a$ with
$$
(u)=I/\sigma I,\qquad
\frac{\log N_{\!F_a/\mathbf Q}I}{[F_a:\mathbf Q]}\ll_E\log(2n), \tag{2}
$$
where $\sigma$ generates $\operatorname{Gal}(F_a/F)$ and the ideal norm in the numerator is positive. The class of $I$ is ambiguous. A unit solution to the first equation exists if and only if this class contains a Galois-invariant fractional ideal. This separates the height bound for a field norm from the additional integrality condition.

## The actual eigenline and the two translations

Use the covering line bundle $L$ and its section space. Put $C=\langle T_1\rangle$. For a point $Z\in\pi^{-1}(0)$ the coset divisor $D=Z+C$ belongs to $|L|$, as $n$ is odd. Its field of definition over $F$ is exactly $F_a$. Indeed over $F$ the translation cocycle acts on the cosets of $C$ through the Weil pairing with $T_1$, and this character has order $n$. The $n$ conjugates of $D$ therefore comprise all the cosets. Nonzero sections cutting out $D$ form a line defined over $F_a$.

Translation of the covering by $T_2$ or by $-T_2$ acts projectively on the section space over $F$. Choose the sign and an $F$-linear lift $V$ so that it carries zero divisors by one of these translations and
$$
V^n=b\,\mathrm{id}. \tag{3}
$$
Here is the normalization. For odd $n$, the $n$th-power scalar of an $F$-rational theta lift represents the Weil coordinate modulo $F^{\times n}$ (Cremona–Fisher–O'Neil–Simon–Stoll, Lemma 3.11 and Corollary 3.12). On the dual space or with the inverse translation convention the coordinate is inverted. Using $T_2$ and $-T_2$ supplies both representatives up to $n$th powers, since inverse lifts have reciprocal powers. Scale the selected lift by an element of $F^\times$ to obtain the *specified* $b$. Equivalently one can start over a flex with the untwisted order-$n$ lift and descend it using the scalar $n$th-root coordinate. The two possible conventions change the generator below but leave its field norm unchanged.

The chosen translation of $D$ is $\sigma D$ for some generator $\sigma$ of $\operatorname{Gal}(F_a/F)$, since $T_2\bmod C$ has order $n$. If $s$ cuts out $D$ over $F_a$, there is consequently a scalar $u\in F_a^\times$ with $V(s)=u\,\sigma s$. As $V$ is defined over $F$, iterating this equality and using (3) proves $N_{F_a/F}(u)=b$.

## Controlling the scalar at every place

Use the geometric supremum norms of R2778, relative to one rational reference divisor and its constant $B_0$. For a section $s$ of the line of $D$, the weighted sum of its local mean logarithms is $-B_0$, since the divisor lies in $\pi^{-1}(0)$. The weighted sum of the differences between log supremum and local mean is nonnegative and $O_E(\log(2n))$ by the Green function estimate for $E/C$ in that result. This estimate can be applied over $F_a$, where the line is defined, by base change to check each local identity and normalization. Further, $\log\operatorname{rd}(F_a)\ll_E\log(2n)$ by containment in the full division and flex field as in R2794.

Scale $s$ by an element of $F_a^\times$ with the fractional-ideal Minkowski argument of R2778. Writing $z_w=\log\|s\|_{\sup,w}$ and $d_w=[(F_a)_w:\mathbf Q_v]/[F_a:\mathbf Q]$, the result is
$$
z_w\le0\quad(w\text{ finite}),\qquad
z_w\le -B_0+C_E\log(2n)\quad(w\mid\infty),\qquad
\sum_wd_wz_w\ge -B_0. \tag{4}
$$
Multiplication by the chosen scalar leaves the sum of the means unchanged by the product formula.

At every place $V$ acts on these section norms by an exact similarity of ratio $|b|_w^{1/n}$. To verify the scalar assertion, use formula (2) of R2778: translating the divisor translates its normalized sum of local Néron functions, and the implementing lift changes the pointwise translated metric by a constant. The constant is independent of the section, as the ratio of any two sections is a rational function whose transform is its translate. Hence the same ratio holds for supremum norms. Applying $V$ exactly $n$ times and using (3) determines the ratio. We get
$$
\log|u|_w=\tfrac1n\log|b|_w+z_w-z_{\sigma^{-1}w}.
$$
Let $\gamma_w$ be zero at the finite places and $-B_0+C_E\log(2n)$ at infinity. This common envelope is invariant under $\sigma$. By (4),
$$
\sum_w d_w\max(0,z_w-z_{\sigma^{-1}w})
\le\sum_wd_w(\gamma_w-z_{\sigma^{-1}w})\ll_E\log(2n).
$$
Taking positive parts proves (1) for $u$. Interchange $T_1,T_2$ and use the corresponding generator (the inverse orientation is harmless) to obtain $v$.

## The remaining unit-norm obstruction

Suppose $b\in\mathcal O_F^\times$. For $w\mid\ell$ finite, put
$$
r_w=-e(w/\ell)z_w/\log\ell,\qquad
I=\prod_{w\text{ finite}}\mathfrak p_w^{\lfloor r_w\rfloor}.
$$
The exponents are nonnegative by (4) and almost all are zero. Since $b$ is a unit, $v_w(u)=r_w-r_{\sigma^{-1}w}$ is integral. Taking floors therefore preserves this difference and proves the ideal identity in (2). Moreover
$$
\frac{\log N I}{[F_a:\mathbf Q]}
\le-\sum_{w\text{ finite}}d_w z_w
\le C_E\log(2n)
$$
by the archimedean upper bound and the global lower bound in (4).

All other solutions to $N u'=b$ have the form $u'=u\,\sigma(z)/z$ by Hilbert 90. Its principal ideal is trivial precisely when $I/(z)$ is invariant, proving the criterion. Scaling the original eigenline changes $u$ by such a factor, as it must. When $F_a/F$ is unramified at all finite places every invariant fractional ideal is extended from $F$, so the criterion in that case is membership in the image of the base ideal class group. Formula (2) supplies a small representative of the possible obstruction but does not prove that it vanishes.

## Sources

- J. E. Cremona, T. A. Fisher, C. O'Neil, D. Simon and M. Stoll, [*Explicit n-descent on elliptic curves I. Algebra*](https://www.dpmms.cam.ac.uk/~taf1000/papers/n-descent-I.pdf), Lemma 3.11 and Corollary 3.12 for the theta scalar and its Weil coordinate. The existence of a split obstruction algebra for these coverings is part of that construction.
- [R2778, the exact local section norms and the total oscillation estimate](../notes/2026-12-12-small-symmetric-splitting-points-on-every-odd-elliptic-selmer-covering-including-multiplicative-reduction.md).
- [R2794, integral polynomial-house resolvents in the original coordinate fields](../notes/2026-12-12-integral-small-resolvents-for-the-actual-weil-radicals-of-every-usual-selmer-lift.md).
