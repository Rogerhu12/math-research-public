# R2019 — The exact double carry in the original Gram and a reduced denominator at weight index $p^2-1$

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-exact-double-carry-of-the-original-gram-and-the-denominator-at-weight-index-p-squared-minus-one.md)。以下保留全部证明正文。

# The exact double carry in the original Gram and a reduced denominator at weight index $p^2-1$

Let $p$ be any sufficiently large inert prime for the coefficient-225 curve and $r=p+1$. Use the exact normalization of [the complete native Gram](../notes/2026-12-11-the-complete-native-gram-at-every-weight-and-the-digital-unit-locus-of-the-original-projection.md):
$$
 A(d)=\frac{p^d\mathcal G_{dr}}{(dr)!(B\bar B)^d},
 \qquad G_0=\sum_s|V_s(0,0)|^2,\qquad B=p[z^{p+1}]90\log(\sigma/z).
$$
Thus $G_0,B$ are units and $V_s$ ranges over the actual transported old tensors. At the first index excluded by the digital unit condition the valuation is **exactly two**:
$$
                      A(p-1)\equiv p^2G_0\pmod {p^3}.                         \tag{1}
$$
The consequence is a denominator criterion on the genuine single CM packet. Put $X_n=[q]P_nH_{1,n}$ with its original rational differential and old scale. Then
$$
     pX_{p^2-1}\in\mathcal O_p,\qquad
     pX_{p^2-1}\equiv-2 X_{p+1}/p\pmod p,\qquad
     v_p(X_{p^2-1})=v_p(N_p(p-1))-1.                                          \tag{2}
$$
In particular the reduced denominator at index $p^2-1$ contains $p$ exactly once if and only if the original divided first digit at $p+1$ is a unit. This implies finiteness of the usual primary group. If that primary group is infinite the original projection at $p^2-1$ is integral at $p$. Integrality alone permits additional zeros of the divided first digit even when the primary group is finite.

## The zero residues in the complete convolution

Put $d=p-1$. For $0\le k\le d$ let
$$
 L(k)=\frac{(rk)!}{p^k(k!)^2},\quad
 U(k)=\frac{(pk)!}{p^k k!},\quad c=(p-1)!.
$$
Then $L(k)=U(k)\binom{rk}{k}$ and $U(k)\equiv c^k\bmod p^3$. Indeed each complete block of units satisfies
$$
 \prod_{i=1}^{p-1}(pj+i)\equiv c\bmod p^3 .
$$
The linear elementary symmetric sum of $i^{-1}$ vanishes modulo $p^2$: pair $i$ with $p-i$ and use $\sum_{i=1}^{(p-1)/2}i^{-2}=0\bmod p$ for $p>3$. The second elementary symmetric sum vanishes modulo $p$ by the same complete inverse-square sum. This proves the block congruence directly.

First compute the unweighted convolution
$$
 E=\sum_{k+l=d} L(k)L(l).
$$
Over the rationals let $T=1+zT^r$, $u=T-1$ and
$$
 H(z)=\sum_{j\ge0}\binom{rj}{j}z^j=\frac{1+u}{1-pu}.
$$
In the coefficient residue for $H^2$, substitute $z=u/(1+u)^r$ and $dz/z=(1-pu)du/(u(1+u))$. This gives exactly
$$
 [z^d]H^2=[u^d]\frac{(1+u)^{rd+1}}{1-pu}
       =\sum_{i=0}^d p^i\binom{p^2}{p-1-i}.
$$
For $1\le j<p$, $\binom{p^2}{j}/p^2=\binom{p^2-1}{j-1}/j$ reduces to $(-1)^{j-1}/j$. Thus every $i=1,\ldots,d-1$ term is divisible by $p^3$, and $p^d$ is also. The $i=0$ term divided by $p^2$ is one modulo $p$. Hence $E=c^d[z^d]H^2+O(p^3)\equiv p^2\bmod p^3$.

Now restore the true old weights $W^s=W^s_{0,0}(k,l)$ in equation (3) of the complete native Gram computation. The corrected-coefficient bound there gives
$$
 W^s\overline W^s=|w_s|^2+
        p(a_s k+b_s l)+p^2 Q_s(k,l)\pmod {p^3},
 \qquad \deg Q_s\le2
$$
with integral coefficients independent of $k,l$. Terms with Newton degree $h\ge3$ disappear because $h-\lfloor h(p+1)/(5(p-1))\rfloor\ge3$ for $p\ge17$. Through degree two the corrected coefficients are integral. By symmetry $\sum kL(k)L(l)=\sum lL(k)L(l)=dE/2$, so the linear part vanishes modulo $p^3$ after its factor $p$. For $k+l=p-1$, $L(k)L(l)\equiv1\bmod p$. The sum of $Q_s(k,d-k)$ over all $k\in\mathbf F_p$ vanishes since its degree is at most two. Thus the entire zero-residue contribution is $p^2G_0$ modulo $p^3$.

## The other residues

It remains to handle every $t=1,\ldots,p$. For $k+l=p-2$ put
$$
 L_t(k)=L(k)(rk+1)\cdots(rk+t).
$$
Exactly one of $k+t$ and $l+r-t$ is at least $p$, since their sum is $2p-1$, and each is below $2p$. Hence $p\mid L_t(k)L_{r-t}(l)$. After division the dependence on $k$ has a uniform explicit reduction:
$$
              \frac{L_t(k)L_{r-t}(l)}p
                      \equiv (-1)^t(k+1)^2\pmod p .                             \tag{3}
$$
For $k+t\ge p$ write $b=k+t-p$, so $l+r-t=p-1-b$. The exceptional factor in the first rising product is $p(k+1)$. The remaining products reduce respectively to $(p-1)!\,b!/k!$ and $(p-1-b)!/l!$. Also $L(k)L(l)\equiv(-1)^{p-2}=-1$. Now $b!(p-1-b)!\equiv(-1)^{b+1}$ and $k!l!\equiv(-1)^k/(k+1)$, which gives (3). If the second rising product contains the exceptional factor, interchange $(k,t)$ and $(l,r-t)$. The parity of $r-t$ equals that of $t$, and $(l+1)^2=(k+1)^2\bmod p$.

The remaining Newton weights $W^s_{t,r-t}\overline W^s_{t,r-t}$ reduce to their constant corrected coefficient, independent of $k,l$. This uses the whole original section and the same radius estimate as in (3) of the native Gram proof. Since $\sum_{k=0}^{p-2}(k+1)^2=0\bmod p$, each $t,s$ contributes a multiple of $p^2$ before the exterior factor $p/(B\bar B)$. This proves (1).

## Returning to the actual projector

Recall the exact all-depth identity
$$
 X_{dr}=\frac{D_*}{\delta}\,
        \frac{L(d)\,(p/B)d\,N_p(d)\,\overline M_S(d)}{A(d)},
 \qquad M_S(d)\equiv S(0)\bmod p.
$$
Here $N_p$ is the original first-slot restricted Newton series, of constant reduction; the full reference does not vary. At $d=p-1$, $L(d)\equiv1$ and (1) pays exactly the two powers of $p$ in the denominator. At $d=1$, $L(1)\equiv-1$ and $A(1)\equiv-2G_0$. Substituting twice gives (2) with its sign and factor two, without dividing by $N_p(1)$. The projections in both weights are nonzero in characteristic zero by the fixed-19 theorem. An independent proof that the true $p^2-1$ projection has this simple denominator for infinitely many study primes would prove finiteness at those primes. The unconditional norm calculation (1) controls the projector denominator before possible cancellation with its actual testing numerator.
