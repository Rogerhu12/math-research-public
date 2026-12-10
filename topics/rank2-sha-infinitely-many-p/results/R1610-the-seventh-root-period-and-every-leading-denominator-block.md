# R1610 — The seventh-root period and every leading denominator block

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-seventh-root-period-the-exact-universal-denominator-and-all-its-leading-blocks-at-every-large-prime.md)。以下保留全部证明正文。

# The seventh-root period, the exact universal denominator and all the leading blocks at every large prime

**Proved.** Work on the old marked curve with discriminant ten and its original elliptic map to $C=E_{225}$. Keep the full torus choice of the [single algebraic parameter](../notes/2026-12-10-one-horizontal-residue-in-an-algebraic-parameter-for-all-primes-on-the-original-heegner-curve.md). Write $G$ for the elliptic logarithm of the map at the CM origin and $Z$ for the horizontal parameter. By the actual seventh and thirteenth angles
$$
 G=H_7 Z^7+H_{13} Z^{13}+\cdots,\qquad H_7H_{13}\ne0,
$$
with only degrees one modulo six. Choose the **fixed characteristic-zero** coordinates
$$
 X=(G/H_7)^{1/7}=Z+O(Z^7),\qquad F=X^6,\qquad Z=X A(F).
$$
Here $X$ is a formal coordinate, not claimed algebraic over the curve. These series are over one number field, $A(0)=1$, $A_1=[F]A=-H_{13}/(7H_7)$.

Let $p$ run through all sufficiently large primes, $\chi=\chi_{-3}(p)$ and $m=(p-\chi)/6$. Normalize each marked valuation by $v(p)=1$. Put
$$
              U=A^\chi,\qquad U_0=\sum_{i=0}^{m-1} [F^i]U\,F^i .
$$
The polynomial $U_0$ is integral, and $c_p=p[F^m]U$ is a unit. For each integer $j$, **every** $k\ge0$ and $0\le i<m$,
$$
 p^k[F^{km+i}]U^j\ \text{is integral},\qquad
 p^k[F^{km+i}]U^j\equiv
      c_p^k\binom jk [F^i]U_0^{\,j-k}\pmod p .                    \tag{1}
$$
This keeps all offsets in a block, even for $k\ge p$. In particular the single fixed series $D=A+2A^{-1}$ satisfies
$$
          \min_{0\le j\le N} v_p([F^j]D)=-\lfloor N/m\rfloor.       \tag{2}
$$
Away from a fixed finite set the least positive integer clearing all coefficients up to $N$ is consequently exactly
$$
                         \prod_p p^{\lfloor 6N/(p-\chi_{-3}(p))\rfloor}.
$$
The product omits the fixed exceptional set. Formula (2) holds also after every conjugate marking for which the fixed old data are transported, so no choice of a prime over $p$ is required to clear the coefficients.

## A ring retaining the entire first block

Put $e=6m$ and work over the completed unramified integers $O$ containing the good markings. In any variable $u$ use the ring
$$
 \mathscr R_u=O[[u,V]]/(u^e-pV),\qquad V=u^e/p .
$$
It embeds by this substitution in $\operatorname{Frac}(O)[[u]]$, since each series has unique representative of $u$-degree below $e$ with coefficients in $O[[V]]$. Its reduction is $k_0[[V]][u]/(u^e)$ for the residue field $k_0$. A series is in this ring precisely if its coefficients in degrees $ke,\ldots,(k+1)e-1$ are integral after multiplication by $p^k$. Reduction of an ordinary integral series simply truncates it at degree $e-1$.

Take $u$ to be $q-1$ in the ordinary Serre–Tate disk or the strict Honda parameter in the inert disk. At either center
$$
                     X=u B(u),\qquad B\in\mathscr R_u^\times ,
$$
and $\bar B$ is independent of $V$. To check this, let $t(u)$ be the algebraic target uniformizer pulled back by the translated morphism. It belongs to $u^7 O[[u]]$ with a unit leading term. In the expansion of the formal logarithm in $t$, the coefficient of $t^l$ has valuation at least $-v_p(l)$ because the differential is integral. After division by $u^7$ every term with $p\mid l$ vanishes in the reduction of $\mathscr R_u$: indeed $7(l-1)\ge (v_p(l)+1)e$ and the excess divided by $e$ tends to infinity. Terms with $p\nmid l$ are integral in the ordinary sense. The same claims follow for $B$ by taking the seventh root at the specified unit constant, since $p>7$.

This change of coordinates induces an isomorphism $\mathscr R_X\simeq\mathscr R_u$ with $X^e/p\mapsto VB^e$. Modulo $p$ this is an invertible substitution on the truncated variable, and multiplication of $V$ by a unit of that truncated algebra. The isomorphism lifts by $p$-adic completeness, separation and absence of $p$-torsion. Write $u=X C_0(X)$, so $C_0\in\mathscr R_X^\times$ has reduction depending only on $X\bmod X^e$. Denote $V_X=X^e/p$. We now show
$$
           U\bmod p=\bar U_0(F)+\bar c_p V_X
                               \quad\text{in }\mathscr R_X/p.        \tag{3}
$$

For the split case $Z=c\log(1+u)$ with $c$ a unit by the [ordinary horizontal comparison](../notes/2026-12-10-the-split-serre-tate-logarithm-of-the-tame-heegner-point-and-its-exact-local-index-on-the-original-curve.md). In $\log(1+u)/u$ the only positive $V$ contribution modulo $p$ is $V$, from $u^{p-1}/p$. For any other index $l$ divisible by $p$ one has $l-1\ge(v_p(l)+1)(p-1)$. Consequently the only term involving $V_X$ in $Z/X$ is $c V_X C_0^p$, whose multiplier reduces to a constant unit since $X^{p-1}=0$ in the reduction.

For the inert case use the [horizontal Honda formula (1)](../notes/2026-12-10-the-all-orders-horizontal-reduction-and-a-global-cartier-primitive-for-the-heegner-differential.md) on the canonical disk, transporting the old mark if needed. In $\mathscr R_u$ the ratio $cu/Z$ reduces to $1-V$, with $c$ a unit. Hence in $X/Z$ the term involving $V_X$ is $-c^{-1}V_X C_0^p$ after reduction. Now $X^{p+1}=0$, so one must check the linear term of $C_0$. It is zero already in characteristic zero: $Z=cu+O(u^{p+2})$ and $X=Z+O(Z^7)$. This proves the constant-unit assertion in this case too.

In both cases the part independent of $V_X$ is necessarily the truncation of $U$, since $U$ depends only on $F=X^6$. This proves (3). Raising (3) to any integral power gives (1). At offset zero in $D$, the leading coefficient in block one is $-c_p$ or $c_p$ according as $\chi=1$ or $-1$; for $k\ge2$ it is $2(-c_p)^k$ or $(-c_p)^k$, respectively. The initial constant is three. This proves (2).

## The original test in the strip just below the first denominator

Put $i=m-1$. The [primitive Hermite test](../notes/2026-12-10-one-primitive-hermite-ratio-at-the-first-weight-above-either-study-prime-and-the-complete-ordinary-horizontal-row.md) becomes
$$
 H_{1+6m}\equiv
  \begin{cases}
     -7H_7 [F^i]\log A,&\chi=1,\\
     (7H_7/2)[F^i]A^{-2},&\chi=-1
  \end{cases}\pmod p .                                           \tag{4}
$$
Indeed Lagrange inversion with $n=1+6m$ gives
$$
      H_n=\frac{7H_7}{n}[F^{m-1}]A^{-n}.
$$
For $n=p$ use the finite polynomial in the exponent for this coefficient (degree at most $i<p$, constant term zero). Division by $p$ before reduction gives the logarithm with the indicated minus sign. For $n=p+2$ reduce the exponent modulo $p$. The coefficients needed are integral by (3). By the [all-prime comparison](../notes/2026-12-10-the-full-inert-and-split-conductor-one-field-in-one-elliptic-coordinate-and-its-integral-index.md), a nonzero residue suffices for the vanishing of the entire usual primary group at this prime.

## A single column of the same denominator array

Set $D_j=[F^j]D$. For $k\ge2$, the ratio $D_{km+i}/D_{km}$ is integral, with
$$
       \frac{D_{km+i}}{D_{km}}\equiv P_i(-1-k),\qquad
       P_i(s)=[F^i]U_0^s \quad\text{over the residue field}.        \tag{5}
$$
This follows because the $U$ summand has zero leading block there, whereas $U^{-1}$ has leading multiplier $(-c_p)^k$. The polynomial has exact degree $i$: its highest coefficient is $(\chi A_1)^i/i!$, nonzero at every retained prime by the thirteenth angle. In particular in **each** set of $p$ consecutive blocks starting at $k\ge2$ at least $p-i$ values have the full denominator $p^k$ in this fixed offset. This counts the last offset as well.

At $i=m-1$ the inert test in (4) is $P_i(2)$. Consequently it is nonzero exactly when $D_{(p-2)m-1}$ has valuation $-(p-3)$: take $k=p-3$ in (5). In the split case the test is $P_i'(0)$. The $i+1$ ratios in (5) for $2\le k\le i+2$ recover it by ordinary polynomial interpolation. More explicitly, with $x_k=-1-k$ and
$$
        l_k(S)=\prod_{\substack{2\le j\le i+2\\j\ne k}}
                          \frac{S-x_j}{x_k-x_j},
$$
the test is the reduction of $\sum_{k=2}^{i+2}l_k'(0)D_{km+i}/D_{km}$. No local periods or unknown $c_p$ enter these ratios. A zero derivative or a zero at two is still compatible with the many full denominators in the column. Their count alone does not prove infinitely many successes of (4).
