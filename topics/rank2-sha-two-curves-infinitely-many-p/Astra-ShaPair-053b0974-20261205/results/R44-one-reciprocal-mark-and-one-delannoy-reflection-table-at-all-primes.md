# R44. A reciprocal marked function and a common Delannoy reflection table for both splitting types

**Proved intermediate result.** Each original curve has one fixed rational function $\mathscr J_d$ satisfying $\mathscr J_d(1/y)=-y\mathscr J_d(y)$. At every sufficiently large prime its genuine $c_p(d)$ is recovered from $\mathscr J_d$ against the same central Delannoy logarithm, at index $(p-1)/2$. The coefficients on either side of this index have a common fixed-window expansion through precision $p^4$, with a joint coefficient-height bound exponential in the window length.

Use $U=-Y/2$, $X=U^4$, $B(X)=\sum (1/2)_jX^j/(j!(4j+1))$, $W=1/B$, and both complete lists $u=u_{d,b}=v(P_{d,b})/\bar\lambda,\ \gamma=\gamma_{d,b}$ of [the original marked weight formula](../../Astra-2Sha-a091f83b-20261203/results/R3-one-fixed-marked-function-for-two-critical-values.md). Write $p=4s+\epsilon$, $\epsilon=+1$ or $-1$; thus $s=(p-1)/4$ or $(p+1)/4$, respectively. The two original sector functions are
$$
 F_+(X)=\sum_b\frac{\gamma u}{1-16u^4X},\qquad
 F_-(X)=4X\sum_b\frac{\gamma u^3}{1-16u^4X},\qquad
 H_{d,p}=[X^s]F_\epsilon(X)W(X)^p=-2(-2)^{p-1} d^{p/2}c_p(d).            \tag{1}
$$
In this note $F_-$ includes the displayed $4X$. The ordinary central vanishing $F_+(0)=0$ follows from [R4](../../Astra-2Sha-a091f83b-20261203/results/R4-all-prime-third-digit-from-the-same-series.md); $F_-(0)=0$ directly.

## The marked quadratic transformation

Translation on $E_1$ by $A=(1,0)=\beta/2$ sends $v=y_E/x_E$ to $-2/v$, by the addition law. With $\bar\lambda=(1-i)^3=-2-2i$, $\bar\lambda^2=8i$, and $v([i]P)=-i v(P)$, the operation $P\mapsto [i](P+A)$ induces $u\mapsto1/(4u)$. It preserves the full dyadic numerator class since $i(1+d\bar\lambda/2)\equiv1\bmod\bar\lambda$ for odd $d$; at the odd conductor the numerator is multiplied by $i$, which preserves its Jacobi weight. Therefore
$$
                       F_+(1/X)=-F_-(X) .                                  \tag{2}
$$
This uses the original marks with their multiplicities.

Let $\operatorname{sl}(z)$ be the lemniscatic sine, with logarithm $U B(U^4)=\int_0^U(1-u^4)^{-1/2}du$. Its Gaussian dyadic formula is $\operatorname{sl}((1+i)z)=(1+i)\operatorname{sl}(z)/\sqrt{1-\operatorname{sl}(z)^4}$. It follows from the addition law at $z,iz$, or by differentiating the displayed logarithm and checking the initial coefficient. Hence for $\phi(X)=-4X/(1-X)^2$,
$$
 B(\phi(X))=(1-X)^{1/2}B(X).
$$
Set $t_k=[X^k]W(X)^p$ and $M_j^\epsilon=\operatorname{CT}_X\big((1-X)^2/X\big)^j F_\epsilon(X)(1-X)^{\epsilon/2}$, with the square roots of constant one. Multiplying the last transformation by $(1-X)^{2s}$ yields the reciprocal polynomial $\sum_{k=0}^s(-4)^k t_k X^k(1-X)^{2(s-k)}$, agreeing modulo $X^{s+1}$ with $(1-X)^{-\epsilon/2}W(X)^p$. Consequently
$$
 H_{d,p}=\sum_{k=0}^s(-4)^k t_k M_{s-k}^\epsilon .                         \tag{3}
$$
Put $M^\epsilon(S)=\sum_{j\ge0}M_j^\epsilon S^j$. If $w^2=(1+\sqrt{1+4S})/2$, $w(0)=1$, then
$$
 M^\epsilon(S)=\frac{w^{-\epsilon}F_\epsilon(1-w^{-2})}{2w^2-1}.
$$
Indeed the Laurent kernel $1/(1+2S-S(X+X^{-1}))$ has $X^k$-coefficient $\xi^{|k|}/\sqrt{1+4S}$, where $\xi=(1+2S-\sqrt{1+4S})/(2S)=1-w^{-2}$.

Take $S=-r^2,\ v=r/w$; then $w^2+v^2=1,\ wv=r$, and $1-v^{-2}=(1-w^{-2})^{-1}$. By (2), $M^+(-r^2)+M^-(-r^2)/r$ is the sum of the plus expression at $w$ and at $v$. For a single mark, writing $\lambda_b=16u^4$, its term at $w$ is $\gamma u\,w/((w^2-v^2)(w^2+\lambda_b v^2))$. Adding the exchanged term gives
$$
 M^+(-r^2)+M^-(-r^2)/r=\frac{C_d(r)}{\sqrt{1+2r}},\qquad
 C_d(r)=\sum_b \gamma u
       \frac{\lambda_b+(\lambda_b-1)r}{\lambda_b+(\lambda_b-1)^2r^2}.       \tag{4}
$$
Here $\sqrt{1+2r}=w+v$. By (3), extracting the even index $2s$ for $\epsilon=1$ and the odd index $2s-1$ for $\epsilon=-1$ proves
$$
 H_{d,p}=(-1)^s[r^{m}]\frac{C_d(r)}{\sqrt{1+2r}}W(4r^2)^p,\qquad
 m=(p-1)/2 .                                                               \tag{5}
$$

## One Delannoy logarithm and a self-reciprocal law for the full marking

Set $r=2y/(1-y)^2$, $\sqrt{1+2r}=(1+y)/(1-y)$, and put
$$
 \mathscr J_d(y)=\frac{C_d(2y/(1-y)^2)}{1-y},\qquad
 B_D(y)=\sum_{k\ge0}\frac{D_k}{2k+1}y^k,\qquad
 D_k=\sum_{a=0}^k\binom ka\binom{k+a}a .
$$
The real-period normalization and all original scalars in (1) give
$$
 \boxed{\quad \mathscr J_d(1/y)=-y\mathscr J_d(y),\quad \mathscr J_d(0)=0,\qquad
 H_{d,p}=(-1)^s2^{-m}[y^m]\mathscr J_d(y)B_D(y)^{-p} .\quad}                        \tag{6}
$$
For the first assertions $r(1/y)=r(y)$ and $C_d(0)=\sum_b\gamma u=0$. For the coefficient identity, change variables in (5) as a formal residue. The factor $r^{-m-1}dr/\sqrt{1+2r}$ becomes $2^{-m}y^{-m-1}(1-y)^{2m}dy$, where $2m=p-1$. Writing $y=v_0^2,\ U=2v_0/(1-v_0^2)$ gives
$$
 \frac{dU}{\sqrt{1-U^4}}=\frac{2\,dv_0}{\sqrt{1-6v_0^2+v_0^4}},
 \qquad (1-y)W(16y^2/(1-y)^4)=B_D(y)^{-1}.
$$
The branch at zero has $D(y)=(1-6y+y^2)^{-1/2}=\sum D_k y^k$ of constant one: sum $\binom ka\binom{k+a}a=\binom{2a}a\binom{k+a}{2a}$ in $k,a$ to check the generating function. Its normalized branch at infinity is $y^{-1}D(1/y)$, with leading term $y^{-1}$; analytic continuation along other paths can change the sign of a square root. The rational inversion in (6) has no branch choice. The coefficient of $y^m$ in $B_D$ is $D_m/p$; $\mathscr J_d(0)=0$ makes the original coefficient in (6) independent of this entry even in characteristic zero. Every earlier entry is $p$-integral.

## An integral reflection table in a fixed window

Write $\beta_u=D_u/(2u+1)$. For a fixed large integer $N$ choose $L=\lfloor3N/4\rfloor$, $4N/5<p\le N$, and $1\le j\le\lfloor N/4\rfloor-1$. Then $0\le m-j\le m+j\le L<p$. Define
$$
 T_L(x)=\sum_{a=0}^L\binom xa\binom{x+a}a,\qquad
 A_k(j)=[v^k]T_L(j-\tfrac12+v),\quad
 E_k(j)=\sum_{u=0}^k A_u(j)(-1/j)^{k-u}.
$$
The summands are polynomials in $x(x+1)$ since their numerators are $\prod_{v=0}^{a-1}(x(x+1)-v(v+1))$. Thus $T_L(-1-x)=T_L(x)$, and $T_L(u)=D_u$ for all integers $0\le u\le L$. In particular, for $\delta=\pm1$,
$$
 \beta_{m+\delta j}=
 \frac{T_L(j-\tfrac12+\delta p/2)}{p+\delta\,2j}
 \equiv\frac{\delta}{2j}\sum_{k=0}^3(\delta p/2)^k E_k(j)\pmod {p^4}.       \tag{7}
$$
This is the same table for the two splitting types. The Taylor congruence is legitimate at $p$ because $(L!)^2T_L\in\mathbf Z[x]$, $p>L$, and $2j$ is a unit there. The sum of the two reflected coefficients involves only $p E_1(j)/(2j)+p^3 E_3(j)/(8j)$ at this precision. Formula (7) makes no replacement at $j=0$.

A joint denominator of all entries of (7) apart from powers of $p$, and the maximum archimedean absolute value after clearing that denominator, are bounded by $\exp(O(N))$. In detail, for $0\le k\le3$ a joint denominator for the $A_k(j)$ is
$$
 2^{4L}\operatorname{lcm}(1,\ldots,2L)^k k!.
$$
The integer-valued polynomial $T_L$ has its Newton expansion in $\binom xd$, $d\le2L$, with integral finite-difference coefficients. These integers are $\exp(O(L))$, since $0\le T_L(i)\le D_i\le c^{2L}$ for $0\le i\le2L$ and some fixed $c$. In the shift of $\binom{j-1/2+v}{d}$ read $v^k$ as the coefficient of $x^d$ in $(1+x)^{j-1/2}\log(1+x)^k/k!$. The half-integer factor through degree $2L$ has denominator dividing $2^{4L}$ by the central-binomial expansion, and the logarithmic factors cost the displayed least common multiple. Their archimedean coefficients in this range are $\exp(O(L))$. The factors $j^{-(k-u)}$ and $1/(2j)$ in (7) require at most one further $2\operatorname{lcm}(1,\ldots,N)^4$. The displayed $(p/2)^k$ adds at most a factor eight to this denominator. This proves the bound for the entire table. A resulting determinant would still require estimates on its own size.

There is also one common table covering **all** $1\le j\le m$. For $N/2+2<p\le N$ take $L=N$, so $m+j\le p-1\le L<2p$. The exact equality in (7) still holds. Its congruence now holds with the sum extended through $k=5$, at the same precision $p^4$. Indeed, every Taylor coefficient of $T_N$ at a half-integer has valuation at least $-2$ by the polynomial denominator $(N!)^2$ and $v_p(N!)\le1$. For $k\le5$ the Newton expansion above also gives $v_p(A_k(j))\ge-k$, since $2N<p^2$ and $p>5$. Thus $v_p(E_k(j))\ge-\min(k,2)$ for these six entries. Multiplying the Taylor series and the geometric expansion of $(p+\delta\,2j)^{-1}$, every term of total power at least six has valuation at least four. The common denominator bound for the six fixed columns is still $\exp(O(N))$: use $2^{4N}\operatorname{lcm}(1,\ldots,2N)^5\,5!$, then $2^6\operatorname{lcm}(1,\ldots,N)^6$ for the remaining displayed factors. In particular, for the reciprocal completion $P_m=A_m-y^{2m}A_m(1/y)$, $A_m=[B_D]_{<m}$, the entire high correction in the exact identity
$$
 (2y\partial_y+1)P_m=\sum_{u=0}^{2m} D_u y^u-D_m y^m+
  \sum_{j=1}^{m}(D_{m-j}-D_{m+j}-2p\beta_{m-j}) y^{m+j}
$$
is accessible on this single prior-to-prime window. The $D$ terms can be evaluated by the same Taylor numerator as (7).

The common reciprocal law concerns the original marked rational functions. Formula (7) controls the reflected coefficients of $B_D$; it does not eliminate the quadratic and cubic convolutions in $B_D^{-p}$ at the original index. A common matrix in which the arithmetic condition forces an excess of determinant valuations remains to be constructed.
