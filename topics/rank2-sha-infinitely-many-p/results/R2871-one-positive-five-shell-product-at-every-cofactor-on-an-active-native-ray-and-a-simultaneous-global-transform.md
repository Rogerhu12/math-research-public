# R2871 — One positive five-shell product at every cofactor on an active native ray and a simultaneous global transform

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-positive-five-shell-product-at-every-cofactor-on-an-active-native-ray-and-a-simultaneous-global-transform.md)。以下保留全部证明正文。

# One positive five-shell product at every cofactor on an active native ray and a simultaneous global transform

Keep $K$, $A=E_{225}$, $B=E_{2025}$ and the original global norm-one numbers $Q_n$. Use the active deepest-three old type $y$ of [the six-shell derivative](../notes/2026-12-12-a-calibration-free-six-shell-ordinary-derivative-on-an-active-nonstrong-ray.md), allowing its inverse as well. Let $l=\beta\bar\beta$ be a sufficiently large split prime with primary $\beta\bmod720=y$, and let $m\ge1$ be **any** integer prime to $l$. Write
$$
 P(x)=1+x+x^2,\qquad h_i=[x^i]P(x)^2,\qquad
 X_{r,m}=\prod_{0\le i\le\min(4,r)} Q_{l^{r-i}m}^{\,2h_i}.
$$
Thus the five multiplicities before doubling are $1,2,3,2,1$. For $r\ge3$, $X_{r,m}$ is a unit at both primes over $l$, even though the individual factors may have nonzero valuations.

For every additive index $L$ of odd order dividing $l-1$,
$$
 L(X_{r,m})=
       12a^*(m)\sum_{j=r-2}^r L(Z_{l^j}),\qquad r\ge3 .                     \tag{1}
$$
For the ordinary logarithm at $\beta$, the original unit root $u_B$ in the opposite embedding, and the actual $\Lambda_l^*$,
$$
 \boxed{\quad
 \frac{\log_l X_{r,m}}{\log_l(1+l)}
   \equiv 12a^*(m)u_B^{r-2}(u_B^2+u_B+1)\Lambda_l^*
                                         \pmod{l^{r-3}},\quad r\ge4.\quad}  \tag{2}
$$
The multiplier $u_B^2+u_B+1$ is nonzero and is an $l$-adic unit except for $O(\sqrt X)$ primes in $[X,2X]$, by the trace bound in the six-shell theorem. The graph symbols and their common integer clearing are those of [the repeated-prime calculation](../notes/2026-12-11-the-repeated-prime-shell-at-its-own-study-prime-and-the-integral-ordinary-point-quotient.md). In particular (1) can replace each $L(Z_{l^j})$ by its known recurrence multiple of $L(Z_l)$.

## The new part of an arbitrary cofactor

Use the rotations $R,S$, $C=(RS)^{-1}$, $J=C-C^{-1}$ and $E=R/S-S/R$ from the six-shell calculation. Their actual eigenpairs are $(1,\zeta^{\pm1})$ and $(\zeta^{\pm1},1)$. Here $\zeta$ is a primitive cube root. For a pair with $Na+Nb=l^rm$, the valuations $(v_l(Na),v_l(Nb))$ now have two possibilities. Equal valuations give $(i,i)$ for $0\le i\le r$. Unequal valuations have minimum exactly $r$ and hence are $(r,r+d)$ or $(r+d,r)$ for $d\ge1$. On dividing out the local factors, the primitive pairs in the latter cases satisfy $Na_0+l^d Nb_0=m$ or $l^d Na_0+Nb_0=m$. There are only finitely many such $d$ and pairs for this $m,l$, and none depends on $r$.

Define the normalized unit part $x^\circ=x(\beta/\bar\beta)^{-v_\beta(x)}$ for a norm-one global element, and for intermediate ratios use the same expression at $\beta$. In an unequal pair with the first norm valuation $i$ and the second $j$, distributing the local factors removes precisely the power of $\beta/\bar\beta$ determined by the difference of their first-prime exponents. The remaining ratio is always $\bar\beta^{j-i}b_0/a_0$. Thus its $\beta$-unit logarithm, tame or wild, is fixed on each of the unequal primitive pairs independently of $r$. Write $b_r^\circ=\mathcal L((Q_{l^rm}^2)^\circ)$ and $B^\circ(x)=\sum b_r^\circ x^r$, initially allowing the individual valuations.

Let $A_v(x)=\sum A_j(v)x^j$ be the primitive logarithmic sums for pairs of $l$-unit norms with sum $l^j m$, for an old weight $v$. On the equal-valuation pairs the kernel for $B^\circ$ is $K=(1-x^2)/P^2$. For the primitive unit-line logarithms $H_r$ of the full matrices, the equal-valuation part has series $((1-x^2)A_w+xA_{Jw})/P$, exactly as in the six-shell calculation. One may choose the equal-part $H_0=A_0(w)$ as there. For $r\ge1$ the unequal pairs contribute to the graph only when all local factors in the two coordinates lie over the same prime. After conjugation their endpoints give twice the first endpoint with weight $R^{-i}S^{-j}w$ and logarithm $\mathcal L(\bar\beta^{j-i}b_0/a_0)$. The dependence on $r$ is purely $(RS)^{-r}$, hence has denominator $P$ and numerator of degree at most one. Extend this formula formally at $r=0$ to define the unequal part of $H_0$, which is not used in (1) or (2).

For unequal pairs the full mass operator is $D_r(R)D_{r+d}(S)$ or its exchanged version, with $D_n(Z)=\sum_{j=0}^n Z^{2j-n}$. On each eigenpair its generating function has the form $U_d(x)/P^2$ with $\deg U_d\le2$. Indeed, if $R=1$, put
$$
 F_d(Z;x)=\sum_{r\ge0}D_{r+d}(Z)x^r
        =\frac{D_d(Z)-xD_{d-1}(Z)}{1-(Z+Z^{-1})x+x^2}.
$$
Use $(xF_d)'$ at $Z=S=\zeta^{\pm1}$, with $D_{-1}=0$. If $S=1$, use $(d+1)F_0+xF_0'$ at $Z=R$. In both cases the numerator has degree at most two before specializing as well. These kernels multiply the fixed unequal-pair unit logarithms, so the same degree bound applies to their sum. Therefore
$$
 \begin{split}
 P^2 B^\circ&=(1-x^2)A_w+N_B,\qquad \deg N_B\le2,\\
 P\sum_{r\ge0}H_rx^r&=(1-x^2)A_w+xA_{Jw}+N_H,\qquad\deg N_H\le1 .          \tag{3}
 \end{split}
$$

## The unmodified product is a unit

Put $\nu_r=v_\beta(Q_{l^rm}^2)$. We prove
$$
                  \sum_{r\ge0}\nu_r x^r=N(x)/P(x)^2,\quad \deg N\le2.       \tag{4}
$$
For the equal pair $(i,i)$ the valuation operator is the sum of $(j-h)R^{2h-i}S^{2j-i}$ over $0\le h,j\le i$. It equals $d_i E$ on the actual rotating span, by its sign under exchange and simultaneous inversion. For $(R,S)=(1,Z)$ at $Z=\zeta$ this coefficient is $(i+1)Z\partial_Z D_i(Z)/(2(Z^{-1}-Z))$. Differentiating the generating function of $D_i$ gives
$$
        \sum_{i\ge0}d_i x^i
             =-\tfrac12\frac d{dx}\left(\frac{x^2}{P^2}\right)
             =-\frac{x(1-x^2)}{P^3}=-\frac{x}{P}K .
$$
Every complete mass of $Ew$ is zero by the old Hecke identity at the two axes $D(y,0),D(\bar y,0)$. Thus $K$ times its primitive mass series equals minus its unequal-pair mass series. The equal contribution to the full valuation can consequently be replaced by $x/P$ times the unequal-pair mass series of $Ew$.

Consider now the case $(i,j)=(r,r+d)$ and one eigenpair. Write $K_d=U_d/P^2$ for its total mass kernel. The unequal valuation is obtained by weighting each term by the difference of the two first-prime exponents. If $R=1,S=Z$ this is $(d+Z\partial_Z)K_d/2$, evaluated at $\zeta^{\pm1}$ after differentiating the unspecialized denominator $1-(Z+Z^{-1})x+x^2$. In this derivative the term from the denominator is $(Z-Z^{-1})x K_d/P$. The equal contribution just found adds $E xK_d/P=(Z^{-1}-Z)xK_d/P$, exactly its negative. Only a numerator of degree at most two over $P^2$ remains. For $S=1,R=Z$ the valuation uses $(d-Z\partial_Z)K_d/2$ and $E=Z-Z^{-1}$, with the same cancellation. The case $(i,j)=(r+d,r)$ follows by exchanging the coordinates and negating the valuation operator. Summing over the finitely many unequal pairs proves (4). All identities may be checked over $K$ on the four eigenpairs; they are identities for the original integer exponents. Now $[x^r]P^2\nu=0$ for every $r\ge3$. Since the original numbers have norm one, this proves the asserted unit property at both places. It also allows $[x^r]P^2 B^\circ$ to be read on the actual global product $X_{r,m}$.

## Native logarithms and the joint transform

Subtract the two equations (3) at index $r\ge3$. The only remaining difference between the logarithm of $X_{r,m}$ and $H_r+H_{r-1}+H_{r-2}$ is $-A_{r-1}(Jw)$. The last weight is conjugation-even. Pairing conjugate terms writes twice its reading as the sum with the logarithms of $Nb/Na$, each $-1\bmod l^{r-1}$. This vanishes for the odd tame index and belongs to $l^{r-2}\mathbf Z_l$ for the normalized wild logarithm. On a norm-$l^j$ generator the old scalar cancels against the graph normalization as in [the first nonstrong layer](../notes/2026-12-12-the-nonstrong-native-prime-layer-of-the-fixed-global-sequence-and-an-unbounded-rank-of-rational-correction-factors.md). For $j\ge1$, multiplication by the unrestricted prime-to-$l$ norm-$m$ cofactor and the old Hecke scalar give exactly $H_j=12a^*(m)L(Z_{l^j})$ in the tame case, and $H_j\equiv12a^*(m)u_B^j\Lambda_l^*\bmod l^{j-1}$ in the wild case for $j\ge2$. The cofactor assembly uses the same full right-ideal count and requires only $l\nmid m$. This proves (1) and (2).

In particular define a single multiplicative integer function $h$ by its Euler polynomials $\sum_i h(p^i)x^i$: use $(1-x)^2$ at a strong prime, $P^2$ at the indicated active types, and $1$ elsewhere. Define
$$
                           Y_n=\prod_{d\mid n}Q_{n/d}^{\,2h(d)} .
$$
At $n=l^r m$ with $r\ge3$, (1) for this same $Y_n$ replaces $a^*(m)$ by $(h*a^*)(m)$; so does (2) at $r\ge4$. This follows by applying the local formula at each cofactor divisor with its integral exponent. At any strong $q$ with $n=q^s b$, $q\nmid b$, the original two-difference identity gives $Y_n=Z_{q^s}^{12(h*a^*)(b)}\bmod\pi_q^s$ at all $s\ge1$. These statements hold simultaneously at every indicated prime factor of one and the same global number. In particular an active exterior prime and a strong prime can both be native places without imposing mutually incompatible upper bounds on their cofactors. A nonvanishing conclusion still requires a bound for the actual local class of a native product.
