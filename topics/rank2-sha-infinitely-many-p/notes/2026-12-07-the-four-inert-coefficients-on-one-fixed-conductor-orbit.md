# The four signed coefficients on a single fixed conductor orbit

Use $E_0:y^2=x^3+1$, $\eta=dx/(2y)$, $D=d/\eta$, and the notation for the characters $w_j$ and conductor marks $T_b$ in the [two curves at 37](2026-12-07-a-nonzero-tagged-first-tame-coefficient-of-the-rank-two-source-at-thirty-seven.md). Let $p>5$ be a sufficiently large good inert prime, $q=p^2$, $M=q-1$. Use the **original** strict Lubin–Tate coordinate $Y$ on this model in the special fiber. Its invariant differential is $dY$. The [whole signed criterion](../results/R1229-four-native-coefficients-for-the-inert-plus-quadratic-term.md) evaluates four coefficients of the native meromorphic function $G_j$ at orders $dM$, with $d=2p+1,p+2,3,2$ and respective multipliers $1,2,1,2$. Passing from the models $E_{37^j}$ to this common model is justified by the full tame and wild sum in the note linked above. We keep the full set of fixed marks.

For $m\ge 2$ let $F_m$ be the rational function on $E_0/\mathbb F_p$ having no pole away from $O$ and expansion $Y^{-m}+O(Y)$. It exists by the principal-parts criterion, since $Y^{-m}\eta$ has residue zero, and subtracting a constant fixes it uniquely. The coordinate descends to $\mathbb F_p$: the original model, parameter, and two lifts of Frobenius in the strict Lubin–Tate isomorphism are defined over $\mathbb Z_p$. Equivalently uniqueness of the strict isomorphism with the model $[-p]Y=Y^q-pY$ gives this descent. In particular
$$
F_m^p=F_{pm},\qquad [\nu]^*F_m=\nu^{-m}F_m\quad(\nu\in\mu_6).
$$
When $6\mid m$, $F_m$ is a polynomial of degree $m/6$ in $x^3$, with its additive normalization taken in $Y$. When $6\nmid m+1$, comparison at $O$ gives $DF_m=-mF_{m+1}$, since the only possible discrepancy is a constant of nontrivial $\mu_6$-type. The same differentiation at $m\equiv 0\bmod6$ uses $6\nmid m+1$.

Define the actual single-pole kernel
$$
K=F_{(2p+1)M+1}+2F_{(p+2)M+1}+F_{3M+1}+2F_{2M+1}.
$$
The original signed coefficient of either rank-two character obeys
$$
B_j=\sum_{b\in(\mathcal O/f)^\times} w_j(b)K(T_b),\qquad f=2\sqrt{-3}\cdot37,\qquad j=1,3. \tag{1}
$$
In fact the residue of $F_{m+1}G_j\eta$ at $O$ is $[Y^m]G_j$, and its residues at the only remaining poles are $-w_j(b)F_{m+1}(T_b)$. The rank-zero normalization constants are immaterial for every positive coefficient. Thus (1) uses only the fixed conductor points and the single pole at $O$. Equivalently $K$ is the derivative of the following polynomial in $x^3$:
$$
K=D\left(F_{(2p+1)M}+F_{(p+2)M}+\tfrac13F_{3M}+F_{2M}\right).
$$
All these identities are in characteristic $p$.

## Exact descent of the complete kernel

The four pole orders modulo $p$ are $0,-1,-2,-1$. The formula for $D F_m$ therefore gives
$$
DK=2F_{pq+2q-p}+2F_{3q-1}+2F_{2q},\qquad
D^2K=2F_{3q}=-2y^q,\qquad D^3K=0.
$$
Here $F_3=-y$, as follows from the short model and the normalized formal parameter. The top summand of $K$ is itself $F_{2q+p-2}^p$.

Let $S_p$ be the [single-pole primitive](2026-12-07-rational-primitive-for-the-inert-plus-four-coefficients.md) with $DS_p=1$, and let $C_p\ne0$ be its coefficient of $Y^{-p}$. There are unique rational functions $X_p,Y_p$ on the curve with
$$
Y_p^p=DK+2S_p y^q,\qquad
X_p^p=K-S_p DK-S_p^2 y^q .
$$
Their right sides have zero differential, so they are $p$th powers over the perfect ground field. Their sole poles are at $O$, with exact orders respectively $q+2p-1$ for $Y_p$ and $2q+p-2$ for $X_p$. The highest-order term in each case is unique for $p>5$. The resulting identity is
$$
K=X_p^p+S_pY_p^p-S_p^2y^q. \tag{2}
$$
Only the sum of the three evaluations is the signed coefficient.

## Simultaneous character comparison on a fixed Frobenius class

Take primes whose arithmetic Frobenius at a chosen prime of the fixed conductor field, including $K$ and the marked coordinates, acts by complex conjugation $c$. This is a Chebotarev set of positive density, with the choice of a prime upstairs made within its conjugacy class. Both residue characters and points have degree at most two over $\mathbb F_p$. Write $c(T_1)=T_h$, so $h\bar h=1\bmod f$ and $c(T_b)=T_{h\bar b}$. Choose a fixed odd integer $n>1$ congruent to one modulo the additive order of the marking. With $\psi_n$ the division polynomial put
$$
A_b=\frac{D\log\psi_n(T_b)}{n(1-n)},\qquad
d_b=\frac{x([37\sqrt{-3}]T_b)}{x([37\sqrt{-3}]T_1)} .
$$
The first value is the algebraic completed zeta value at the marking. The fixed torsion formula for the single-pole primitive gives $S_p(T_b)=C_p A_{h\bar b}$. The argument of $x$ in $d_b$ is a nonzero dyadic point. Since $\epsilon_0(b)b=1\bmod2\sqrt{-3}$ and $x([\nu]P)=\nu^{-2}x(P)$ for $\nu\in\mu_6$, this gives $d_b=\epsilon_0(b)^2$.

Using $(1)$ and $(2)$ at every $T_b$, and reindexing with $b\mapsto h\bar b$, gives the complete formula
$$
B_j=w_j(h)\sum_b w_{6-j}(b)d_b
\left( X_p(T_b)+C_p A_bY_p(T_b)-C_p^2 A_b^2 y(T_{h\bar b})\right).
\tag{3}
$$
Indeed the two root functions are defined over $\mathbb F_p$, $y(T_b)^q=y(T_b)$, and $w_j(\bar b)=w_j(b)^{-1}=w_{6-j}(b)d_b$. The two original rank-two coefficients thus read the **same** marked function in the two indicated characters. For $j=1$ the character after this reindexing is the rank-zero character $w_5$, including the displayed dyadic weight. Its known nonzero central value is a different marked function. Formula (3) leaves the simultaneous nonvanishing of at least one actual coefficient at infinitely many inert primes open.