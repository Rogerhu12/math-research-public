# R2867 — A calibration-free six-shell ordinary derivative on an active nonstrong ray

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-calibration-free-six-shell-ordinary-derivative-on-an-active-nonstrong-ray.md)。以下保留全部证明正文。

# A calibration-free six-shell ordinary derivative on an active nonstrong ray

Fix the nonidentity old type $y$ supported on the deepest norm-one subgroup at three in [the nonstrong first layer](../notes/2026-12-12-the-nonstrong-native-prime-layer-of-the-fixed-global-sequence-and-an-unbounded-rank-of-rational-correction-factors.md), and let $l=\beta\bar\beta$ with primary $\beta\equiv y\bmod720$. In particular $l\equiv1\bmod720$, but its own direction occurs actively in the fixed global $Q_n$. Fix $1\le m<l$. For every $r\ge0$, the actual $Q_{l^r m}$ is a unit at both primes over $l$. Put
$$
 b_r=\frac{\log_l(Q_{l^r m}^2)}{\log_l(1+l)},\qquad
 g_r=b_r+b_{r-1}+b_{r-2},
$$
using the embedding at $\beta$, and negative indices zero. Take $u_B$, $\Lambda_l^*$ and the common integer clearing from [the original repeated-prime theorem](../notes/2026-12-11-the-repeated-prime-shell-at-its-own-study-prime-and-the-integral-ordinary-point-quotient.md); in particular the unit root $u_B$ uses the opposite embedding. For every $r\ge2$,
$$
       \boxed{\quad g_{r+3}-g_r
             \equiv 12a^*(m)u_B^r(u_B^3-1)\Lambda_l^*
                                          \pmod{l^{r-1}}.\quad}              \tag{1}
$$
Here $a^*(m)$ is the original old progression coefficient of $E_{2025}$, with $a^*(1)=1$. The left side uses only six original global numbers; both the rational correction of the first layer and all the higher corrections have disappeared at the indicated precision. The factor $u_B^3-1$ is nonzero at every such prime. Except for $O(\sqrt X)$ primes $l\in[X,2X]$ it is a unit. With $m=1$, a nonzero residue in (1) implies finiteness of the full usual $\Sha(E_{225}/\mathbf Q)[l^\infty]$.

There is an exact tame formula as well. Take any additive index $L$ of odd order dividing $l-1$ and now set $b_r=L(Q_{l^rm}^2)$. If $V_{m,y}$ is the positive rational correction of the linked first-layer theorem, then
$$
          12a^*(m)L(Z_{l^r})=g_r+c_r L(V_{m,y}),\qquad r\ge1,              \tag{2}
$$
where $c_r=1,-1,0$ for $r=1,2,0\bmod3$, respectively. In particular every third exact tame depth is already free of this correction.

## The scalar kernel on the two actual angular sectors

Let $R,S$ rotate the first and second old coordinate by $y$, acting on weights, and set $C=(RS)^{-1}$, $J=C-C^{-1}$. The [actual angular decomposition](../notes/2026-12-11-two-angular-characters-of-the-entire-ordinary-table-and-its-exact-possible-valuation-strata.md) implies that every occurring pair of eigenvalues of $(R,S)$ on the rotating span of $w$ is one of
$$
                   (1,\zeta),\ (1,\zeta^{-1}),\
                   (\zeta,1),\ (\zeta^{-1},1),                              \tag{3}
$$
with $\zeta$ a primitive cube root. In fact the $\theta_2,\theta_6$ are trivial on this deep subgroup, whereas the second-slot ratio $\Omega$ is nontrivial on the branch with $\sqrt{-3}\mid a$. Exchange, conjugation and the integer skew projection give (3) on the whole span. The weights $w$ and $Jw$ are respectively odd and even under simultaneous conjugation, and both are skew under exchange. In particular $Jw$ has integral values.

If $Na+Nb=l^rm$ with nonzero coordinates then $v_l(Na)=v_l(Nb)=i$ for some $0\le i\le r$. Indeed different valuations would give the smaller one equal to $r$, and the larger would require a norm at least $l^{r+1}>l^rm$. After removing all factors above $l$, the residual pair $(a_0,b_0)$ has both norms prime to $l$ and sum of norms $l^{r-i}m$. Its lifts at level $i$ are
$$
       a=\beta^{h}\bar\beta^{\,i-h}a_0,\qquad
       b=\beta^{j}\bar\beta^{\,i-j}b_0,\qquad 0\le h,j\le i .
$$
The shifted weight is $R^{2h-i}S^{2j-i}w$ and $b/a=\gamma_l^{\,j-h} b_0/a_0$, where $\gamma_l=\beta/\bar\beta$.

Write $D_i(T)=\sum_{h=0}^iT^{2h-i}$. The full weight sum over the two exponents acts by the same scalar $k_i=(i+1)D_i(\zeta)$ on all of (3). Its generating series is
$$
             K(x)=\sum_{i\ge0}k_i x^i=\frac{1-x^2}{(1+x+x^2)^2},
$$
by differentiating $x/(1+x+x^2)$. This identity holds over the integers and $k_0=1$.

We verify the unit assertion before taking any local logarithm. The exponent of $\gamma_l$ from a primitive pair is obtained from $\sum_{h,j}(j-h)R^{2h-i}S^{2j-i}$. On (3) this operator is a fixed scalar depending on $i$ times $R/S-S/R$, where $R/S=RS^{-1}$. Indeed both expressions change sign under exchange and under inverting both eigenvalues, and the second expression is nonzero on all four pairs. Write $w'=(R/S-S/R)w$. Its sum on every complete norm shell is zero: the two terms are the weights after left multiplication of the old matrix by $D(y,0)$ and $D(\bar y,0)$, whose axis weights vanish in the old Hecke identity. The argument also applies outside the old support, where both sides are zero. For indices $l^r m$ the complete mass is the convolution by the same $k_i$ of the masses of the primitive pairs. Inverting the series $K$ with constant one proves that every primitive mass of $w'$ vanishes too. Thus the total exponent of $\gamma_l$ in the product giving $Q_{l^rm}^2$ is exactly zero. All remaining factors $b_0/a_0$ are units above $l$.

## Exact primitive-column expansion

Use either the normalized $l$-adic logarithm on units or the tame index $L$, writing $\mathcal L$ for the chosen additive map. For any shifted integral weight $v$ write
$$
     A_j(v)=\sum_{\substack{Na+Nb=l^jm\\l\nmid NaNb}}
                          v(a,b)\mathcal L(b/a),\qquad
     A_v(x)=\sum_{j\ge0} A_j(v)x^j .
$$
The full series of the readings of $Q_{l^rm}^2$ is $B_w(x)=K(x)A_w(x)$, by the vanishing exponent and scalar expansion just proved.

At $r\ge1$ define $H_r$ using the primitive unit lines at $\beta^r$ of all norm-$l^r m$ matrices with their weights $w$. If both norms are units, use the first-column rational slope. If $i\ge1$, precisely the endpoints $h=j=0$ and $h=j=i$ have a primitive unit line: at the first use the slope of the first column, at the second the slope of the second column. Other assignments either have axis reduction or a matrix divisible at $\beta$. Thus the first endpoint has slope $b_0/a_0$ and weight $C^i w$. The second has slope $-\bar a_0/\bar b_0$ and weight $C^{-i} w$, and contributes the same sum after conjugation, since $\mathcal L(-1)=0$ and $w$ is odd under conjugation. Set $H_0=A_0(w)$. These choices give actual lifts of all retained slopes and the formal identity
$$
 \begin{split}
 \sum_{r\ge0}H_rx^r
   &=A_w(x)+2\sum_{i\ge1}x^i A_{C^iw}(x)\\
   &=(1+x+x^2)B_w(x)+\frac{x}{1+x+x^2}A_{Jw}(x).                          \tag{4}
 \end{split}
$$
Indeed $C+C^{-1}=-1$ on (3), and $(1+Cx)/(1-Cx)=(1+(C-C^{-1})x-x^2)/(1+x+x^2)$.

For each primitive image line modulo $\beta^r$ fix one generating matrix of norm $l^r$. Multiplication on the right by all matrices of norm $m$ counts exactly the matrices of norm $l^rm$ with that line, since $m$ is an $l$-unit. On a norm-$l^r$ generator $T$, writing the unitary argument $T/\beta^r$ contributes the scalar $\varepsilon_B(y)^r$ by the old central action; the original graph normalization $(\beta/\alpha_B)^r$ cancels it. The weight on $T$ is consequently the original marked weight at this depth. Summing the cofactor by the old Hecke identity as in the first layer gives $H_r=12a^*(m)L(Z_{l^r})$ exactly in the tame case, and
$$
                 H_r\equiv12a^*(m)u_B^r\Lambda_l^*\pmod{l^{r-1}},
                    \qquad r\ge2
$$
for the normalized $l$-adic logarithm, by (1) of the repeated-prime theorem. Only the congruence at precision $r-1$ is asserted for the chosen wild lifts.

## The three-step removal

For $j\ge1$ the evenness of $Jw$ gives
$$
               2 A_j(Jw)=\sum_{\substack{Na+Nb=l^jm\\l\nmid NaNb}}
                                 (Jw)(a,b)\mathcal L(Nb/Na).
$$
In fact conjugate the whole sum and add. Every ratio $Nb/Na$ here is $-1\bmod l^j$. Thus $A_j(Jw)=0$ for the odd tame index, and $A_j(Jw)\in l^{j-1}\mathbf Z_l$ for the normalized wild logarithm. At $j=0$, the product of the ratios with weight $Jw=(RS)^{-1}w-RSw$ is $C_{m,y}\bar C_{m,y}=V_{m,y}$ by conjugation, so $A_0(Jw)=\mathcal L(V_{m,y})$. The coefficients of $x/(1+x+x^2)$ now give (2).

In the wild case let $\Delta_r=\sum_{j=0}^{r-1}c_{r-j}A_j(Jw)$. Its three-step change is exactly $A_{r+2}(Jw)-A_{r+1}(Jw)$, and is divisible by $l^r$. Subtraction of (4) three steps apart therefore proves (1). No estimate on the size or vanishing of the rational norm correction is needed.

Finally $u_B$ is an embedding of a Frobenius number of complex absolute value $\sqrt l$, so $u_B^3\ne1$. Its reduction modulo $l$ equals $a_l(B)$. For large $l$, if this trace is $1\bmod l$ it equals one by the Hasse bound. This is excluded since $B$ has a rational point of order three and $l\equiv1\bmod3$. Otherwise $l\mid u_B^3-1$ implies $l\mid a_l(B)^2+a_l(B)+1$. For $l\in[X,2X]$ there are $O(\sqrt X)$ integer traces, and each such positive integer of size $O(X)$ has only $O(1)$ prime divisors at least $X$. This proves the exceptional count. At $m=1$ the normalized three-step readings thus recover the original $\Lambda_l^*$, including its full initial precision outside this sparse exception. To settle the fixed-curve question using this ray, one still needs nonzero readings at infinitely many different $l$.
