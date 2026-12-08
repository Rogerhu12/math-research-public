# R1342 — 固定原 Heegner 展开的两种 Newton 斜率及共同分母

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-two-newton-slopes-and-the-common-denominators-of-the-original-fixed-heegner-germ.md)。以下保留全部证明正文。

# The two Newton slopes and the common denominators of the original fixed Heegner germ

Use the two fixed indefinite maps in the [integral whole-disk comparison](R1296-the-canonical-and-opposite-weight-readings-of-the-original-integral-heegner-quotient.md), with their actual old characters, projected numerator on $B$ and reference on $E$. Use the algebraic horizontal coordinate $\tau=B(t)/A(t)$ with $\tau'(0)=1$. Here $A(t),B(t)$ denote the two fixed Picard–Fuchs solutions of $y^2=x^3+tx+1$. Both marked maps have values on $E_{-72}$. The reference point at the center is a fixed nonzero algebraic multiple of $P_0=(6,12)$ in the old point space. Work outside the fixed exceptional set of these comparisons, with $v_p(p)=1$. Write $\varepsilon=(-3/p)$ and $d=p-\varepsilon$, so $6\mid d$.

The fixed sixfold projected numerator primitive, with integration constant removed, is
$$
 H(\tau)=\sum_{6\mid m,\ m>0}h_m\tau^m,\qquad
 m!h_m=\frac{\beta a_m}{864\cdot72^{m-1}}.                              \tag{1}
$$
The integers $a_m$ and the characteristic-zero choice $\beta^6=1944$ are given by the [fixed sextic trace](../notes/2026-12-08-a-fixed-sextic-integer-trace-for-both-types-of-prime-in-the-original-heegner-test.md). In particular $a_6=638668800$. Before taking the sixfold average the six-branch trace gives the same formula in multiples of three. Only multiples of six occur below. Multiplying the primitive by one common fixed nonzero algebraic factor leaves all the statements unchanged outside fixed primes.

## The zero arithmetic weight

Let $F_p$ be the original integral Heegner ratio for the selected split or inert comparison and $s_p=\operatorname{ord}_{T=0}F_p(T)$. It is finite and at least one by the signed nonzero Heegner comparison. An integral unit-power change of the topological generator preserves $s_p$. Put $N_h=dp^h$. Then $a_{N_h}\ne0$ for all sufficiently large $h$ at each such $p$, and
$$
 v_p(a_{N_{h+1}})-v_p(a_{N_h})=(1-\varepsilon)p^h+s_p.                \tag{2}
$$
At inert primes there is a limit in $\mathbf Q_p$ of ratios of the rational integers themselves:
$$
 \lim_{h\to\infty}p^{-2p^h}\frac{a_{dp^{h+1}}}{a_{dp^h}}=p^{s_p}.    \tag{3}
$$

At an inert prime put $k=p^h$. Use the true normalized coefficient of the [complete first-shell comparison](R1305-one-complete-first-shell-integral-for-the-original-heegner-derivative.md),
$$
 p^{k-1}h_{i,dk}=\lambda^k\binom{dk}{k}S_i(k),\qquad
 S_B(k)=F_p(b^{dk}-1)S_E(k).
$$
The same fixed old factor as in (1), if needed, multiplies both numerator instances at consecutive indices. Here $b$ is the original wild character value with $v_p(b-1)>0$ and $\log b\ne0$. The reference has limit $S_E(0)=\alpha_{\rm old}\log_{E_{-72}}(P_0)/p\ne0$. These limits use $k=p^h$; a common analytic disk for all individually interpolated summands is unnecessary. Write $F_p(T)=T^{s_p}V_p(T)$, $V_p(0)\ne0$. The ratio of its values at successive indices tends to $p^{s_p}$ since $((1+x)^p-1)/x\to p$ as $x\to0$. This also holds after a common unit-power change of variable. The binomial has valuation zero by Lucas, and $v_p((dk)!)=(dk-2)/(p-1)$ by the digit-sum formula. Combining the factors gives
$$
 v_p(a_{dk})=\frac{2(k-1)}{p-1}+s_p h+C_p
$$
eventually, with $C_p$ independent of $h$. This proves (2) at inert primes.

For the unit in (3), take $\pi^d=p$. The reduction modulo $\pi$ of $A(\pi x)/(B(\pi x)/(\pi x))$ is $1+\lambda_p x^d$. The exceptional Picard–Fuchs coefficient is rational, giving $\lambda_p\in\mathbf F_p^\times$. The strict integral parameter has the same scaled reduction. The exact first-shell factor has $\lambda=-1/a$ with $\bar\lambda=\lambda_p$. Thus $\lambda^{(p-1)p^h}\to1$. The algebraic $\beta$ cancels by (1) before reducing; $72^{d(p-1)p^h}\to1$ as well. This does not require Frobenius to fix each of the six old labeled centers.

Write $V(n)=(pn)!/(p^n n!)$, the product of the positive integers up to $pn$ prime to $p$. For fixed $t$ and $n=c p^h$ with $h\ge t$, partition this product into complete residue blocks modulo $p^t$. Their unit products equal $-1$ modulo $p^t$ by inverse pairing. Therefore $V(cp^h)\to(-1)^c$ for fixed positive $c$, also checking the sign in $V(n)=(-1)^{pn+1}\Gamma_p(pn+1)$. In particular
$$
 \frac{\binom{dpk}{pk}}{\binom{dk}{k}}=\frac{V(dk)}{V(k)V(pk)}\to1,
 \qquad V(dk)\to1.
$$
The factorial ratio in (1) is $p^{dk}V(dk)$. The ratio of the two powers from $p^{1-k}$ is $p^{-(p-1)k}$, leaving $p^{2k}$. The other unit ratios above, including $S_E(pk)/S_E(k)$, tend to one. This proves (3).

For split $p$, use the [fixed Serre–Tate moment comparison](../notes/2026-12-08-the-original-ordinary-heegner-ratio-and-fixed-serre-tate-moments.md). The Igusa coordinate gives $\tau=c_p\log q$ with $c_p$ a unit. At $m=dk$ the true bounded unit measure satisfies
$$
 \mathcal M_B(\langle b\rangle^m-1)
 =\left(1-a_pw\rho^m/p+w^2\rho^{2m}/p\right)c_p^m\,m!h_m .
$$
The parenthesis is a unit for $m\ge2$, and $\mathcal M_E(0)\ne0$. The ratio $\mathcal M_B/\mathcal M_E$ is $F_p$ up to a common unit power. Hence $v_p(a_{dp^h})=s_p h+C_p$ eventually. A full unit limit at split $p$ is unnecessary.

## A complementary column of the same physical coefficients

For every good split prime and every $m\ge6$ with $m\equiv6\bmod(p-1)$ one has
$$v_p(m!h_m)=0.                                                        \tag{4}$$
At an inert prime, if $m=6+dk$ and $k\ge0$, then
$$
    mp^k h_m\text{ is integral},\qquad
    mp^k h_m\equiv 6h_6\binom{6+dk}{k}\lambda_p^k\pmod{\pi}.          \tag{5}
$$
The reduction uses the given embedding of the fixed coefficient field; $6h_6$ is a unit outside fixed primes.

The fixed sixfold average is taken in the horizontal parameter under its six root-of-unity rotations. The fixed CM multiplications by $\delta=\sqrt{-3}$ and $\omega$ give period ratios $-1$ and $\omega^2$ on the original markings, up to simultaneously reversing the rotations. This is the complete marked correspondence of the [six-physical-neighbor comparison](../notes/2026-12-08-one-descending-three-isogeny-and-the-complete-six-physical-two-neighbors.md). In particular the minus sign is induced by the degree-three isogeny. At good primes pass to a fixed common fine tame cover distinguishing the finitely many kernels and old markings. A specified prime-to-$p$ subgroup extends étale, so both degeneracy maps extend to the integral smooth disks at the marked points. Pulling back the regular differentials and taking their fixed finite average are integral there after clearing fixed denominators. Thus in the algebraic parameter $t$ the derivative $g(t)=dH(\tau(t))/dt$ satisfies
$$g(t)\in t^5\mathcal O[[t]],\qquad [t^5]g=6h_6,$$
by (1) and $\tau'(0)=1$. This assertion uses an integral differential of the finite correspondences; it does not assert integrality of the coefficients in the projective period coordinate.

At split $p$ the unrestricted Amice measure of this integral differential gives $c_p^m m!h_m=\int_{\mathbf Z_p}x^{m-1}\,d\mu(x)$. If $m\equiv6\bmod(p-1)$, then $x^{m-1}\equiv x^5\bmod p$ throughout $\mathbf Z_p$, including nonunits because both exponents are positive. The moment is congruent to the unit $c_p^6 6!h_6$. This proves (4). At inert $p$ write $L(t)=t/\tau(t)$. Lagrange inversion in the fixed algebraic coordinate followed by $t=\pi x$ gives
$$mp^k h_m=[x^{m-1}]\,\pi^{-5}g(\pi x)L(\pi x)^m,$$
since $\pi^{m-6}=p^k$. The first factor reduces modulo $\pi$ to $6h_6 x^5$, and the second base to $1+\lambda_p x^d$. Extraction gives (5). It is only the reduction modulo $\pi$ of the individual scaled factors that is used; the original $mp^k h_m$ is in the unramified coefficient field for sufficiently large $p$. A nonzero reduction gives valuation zero. In particular if adding $k$ to $pk+6$ has no base-$p$ carry, then $v_p(h_m)=-k-v_p(m)$. For $k=B p^J$, $J\ge1$, $1\le B<p$, the digits $6,B,B$ occur at positions $0,J,J+1$ in $m$, and Lucas gives a unit. For $J=0$ the binomial is a unit whenever $B+6<p$.

The radius of $H$ in the fixed coordinate at all sufficiently large $p$ is exactly $p^{-1/(p-\varepsilon)}$. For split primes the unrestricted integral measure gives the factorial lower valuation bound at all coefficients, with equality on (4). For inert primes the same extraction applies for all $6\mid m\ge6$: the factor on the left is $m\pi^{m-6}h_m$, and the right side is integral. Along $m=6+d p^J$ equation (5) gives equality. Fixed powers of the Euler operator, with its inverse taken on zero-constant germs, preserve the radius since $v_p(m)=O(\log m)$.

## Adelic denominators

For any fixed integer $e$, let $D_N^{(e)}$ be the least positive integer clearing all algebraic denominators of $m^e h_m$ for $6\mid m\le N$. Then
$$\lim_{N\to\infty}\frac{\log D_N^{(e)}}{N\log N}=1.                  \tag{6}$$
The primes of each of the two types separately contribute $1/2$ to the limit. For $e=0$, (1) gives the divisibility $D_N^{(0)}\mid C^N N!$ with a fixed integer $C$. For $e<0$ the extra factor $\operatorname{lcm}(1,\ldots,N)^{|e|}$ has logarithm $O_e(N)$; the same upper bound holds for $e\ge0$ without this factor. The contributions of $v_p(N!)$ for each prime type sum to $(1/2+o(1))N\log N$, by $v_p(N!)=N/(p-1)+O(1+\log_p N)$ and partial summation of the prime number theorem in the two reduced progressions modulo three. The finitely many exceptional primes contribute $O_e(N)$.

For split $p\le N$ choose the largest $m\le N$ in (4). It exceeds $N-(p-1)$ and is divisible by six. Thus
$$v_p(D_N^{(e)})\ge N/(p-1)-O_e(1+\log_p N).$$
The sum of the weighted errors over $p\le N$ is $O_e(N)$ since $\sum_{p\le N}\log p=O(N)$ and $\pi(N)\log N=O(N)$. This gives the full split lower bound.

For inert $p$ fix $0<\delta<1$ and take $\theta=\log p/\log N\in[\delta,1]$. Remove intervals of radius $\eta>0$ around the finitely many $1/j$ in or adjoining this range. Their contribution to $\sum(\log p)/p$ is $O_\delta(\eta)\log N+o(\log N)$ by the same prime number theorem and partial summation. For each remaining $p$ let
$$ x=(N-6)/(p+1),\quad J=\lfloor\log_p x\rfloor,\quad
 B=\lfloor x/p^J\rfloor,\quad k=Bp^J. $$
On every retained closed subinterval of $(1/(J+2),1/(J+1))$ one has $x/p^J\asymp N^{1-(J+1)\theta}\to\infty$ while $x/p^{J+1}\asymp N^{1-(J+2)\theta}\to0$, uniformly. Therefore $B\to\infty$, $B/p\to0$, and $k=(1-o(1))x$ uniformly over all retained primes. The choices satisfy the no-carry test of (5), including $B+6<p$ when $J=0$. The resulting $m=6+dk\le N$ gives
$$v_p(D_N^{(e)})\ge (1-o(1))N/(p+1)-O_e(1+\log_p N).$$
Sum over these inert primes, take $N\to\infty$, then $\eta\to0$ and $\delta\to0$. The liminf of their contribution divided by $N\log N$ is at least $1/2$. The factorial upper bound proves (6).

The complementary columns, exact radii and (6) hold even under the premise that the original derivative vanishes at every sufficiently large prime. In that premise the zero-weight slopes in (2) have $s_p\ge2$, while (4) and (5) use the different residue $6\bmod(p-\varepsilon)$. An algebraicity argument requiring an improvement of the common denominator growth of this fixed germ cannot obtain it from that premise. The order $s_p$ has no upper bound supplied here. The infinitude of study primes with finite whole usual primary group remains open.
