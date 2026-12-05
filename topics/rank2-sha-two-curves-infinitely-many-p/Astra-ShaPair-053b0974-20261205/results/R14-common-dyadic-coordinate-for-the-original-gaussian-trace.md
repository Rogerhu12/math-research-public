# R14. A common variable for the two dyadic blocks of the actual Gaussian sum

**Proved intermediate result.** This calculation begins with the precise original two-digit criterion R12 (7). Use $\rho=1+i$, $w=y/x$, $t=x^2$ on $E=E_1$. For each nonzero Gaussian integer $u$ of norm prime to $p$, write $k_u=U([u]Z)-\bar u\,U(Z)$. Then $k_u(iZ)=-i k_u(Z)$, as also $w(iZ)=-iw(Z)$. Consequently $R_u(t)=k_u(Z)/w(Z)$ is rational on the fixed $t$-line, the quotient by $\mu_4$. Its degree is exactly $\lfloor Nu/4\rfloor$ (zero for a constant function). Indeed $w$ has simple poles at $O,T_0$ and simple zeros at the other two order-two points. The odd function $k_u$ vanishes at each order-two point outside its pole set. If $Nu$ is odd, $O$ is the sole common pole and cancellation gives pole degree $Nu-1$ before quotient. For $Nu=2\bmod4$, both $O,T_0$ cancel, giving $Nu-2$. When $4\mid Nu$ both zeros of $w$ produce double poles, and the total degree is $Nu$. The constant case $u$ a unit is immediate.

The degree-two endomorphism has
$$
 k_\rho=w/\rho,\qquad
 s=\Phi(t)=x([\rho]Z)^2=-\frac{(t-1)^2}{4t},\qquad
 B(t)=w([\rho]Z)/w(Z)=\frac{t+1}{\rho(t-1)}.
$$
The first identity follows from the degree just proved and the residue at $O$. For the others use $[\rho]Z=Z+[i]Z$ in the addition law, with slope $w(Z)/\rho$. In particular $B(t)^2=(s-1)/(\rho^2s)$. On the nonzero étale order-$p$ group $H$, the $t$- and $s$-nodes are the same unordered set of $(p-1)/4$ distinct elements; $\Phi$ is a permutation on it.

### The original two blocks

Put $c=2-\sqrt3$. For each R12 centered Gaussian representative, retain $u$ if $Nu\le cp$. In the remaining region write $x=\max(|\Re(u/\bar\pi)|,|\Im(u/\bar\pi)|)$. Then $\sqrt{c/2}<x<1/2$. If $u$ is divisible by $\rho$, put $v=u/\rho$, of norm less than $p/4$. Otherwise subtract $\epsilon\bar\pi$ towards the nearest side, with $\epsilon\in\{\pm1,\pm i\}$, to make $u'=u-\epsilon\bar\pi$ divisible by $\rho$. Then $v=u'/\rho$ satisfies
$$ Nv/p\le x^2-x+1/2\le c .$$
Here the rightmost equality at $x=\sqrt{c/2}$ defines $c$; the quadratic is decreasing up to $1/2$. The parity change in the Gaussian integers uses the oddness of $\bar\pi$. Thus we have genuine representatives either $u$ with $Nu\le cp$ or $\rho v$ with $Nv\le cp$. The choice can be made equivariantly on each four-unit orbit. Use this new system in R12 (5), recomputing $S$. Its $T$ changes by a common unit, and R12 (6), (7) continue to hold with its new $P$. Fixed exclusions include $p=2,3$. Each of the new indices still has norm less than $2cp<p$, guaranteeing the same tame evaluations.

For the small odd $u$ let $C_u(s)=w([u]Z)/w(Z)$. This ratio descends to $s$: translation by $T_0$ negates numerator and denominator because $[u]T_0=T_0$, and multiplication by $i$ has the same scalar on both. Thus it descends under the degree-eight map $Z\mapsto x([\rho]Z)^2$. Its total pole degree before descent is $2Nu-2$: at $O,T_0$ the poles of numerator and denominator cancel, while $u$ permutes the other two order-two points and the zeros there also cancel. Hence $\deg C_u=(Nu-1)/4$ for odd $u$, including the constants.

The fundamental identity $k_{ab}(Z)=k_a([b]Z)+\bar a\,k_b(Z)$ evaluated in both orders yields the following true rows, all on the same $s$-line:
$$
 \begin{aligned}
 R_u(t)&=(\bar u-C_u(s))/2 + B(t)R_u(s)/\bar\rho
       &&(u\ \text{odd}),\\
 R_{\rho v}(t)&=\bar v/\rho+B(t)R_v(s) &&(v\ne0).
 \end{aligned}
$$
Indeed $k_{\rho u}/w=B(t)R_u(s)+\bar u/\rho=w([u]Z)/(\rho w(Z))+\bar\rho R_u(t)$. An even small $u$ also uses the second formula with $v=u/\rho$. Consequently the entire $P$ of the new representative system is
$$ P(W)/w(W)=F(s)+e(s)G(s),\qquad e(s)=B(t).$$
Here $F,G$ are the respective sums of the two coefficients in these displayed rows, with exactly R12's weights $1/(S\omega(a_u))$. In the even row this is the weight for the actual representative $\rho v$. All their *individual* rational row functions on the same $s$-line have degree at most $\lfloor cp/4\rfloor<p/12$. The single column function $e$ is the actual root specified by $W$, with $e^2=(s-1)/(\rho^2 s)$.

### The full trace including mixed terms

Put $V=[\delta^{-1}\bmod\bar\pi]W$, $\delta=d\lambda$ in R12. Let $\theta(s)=w(W)/\tau(W)$ and
$$ H_r(s)=\frac14\sum_{\epsilon\in\mu_4}
                \frac{g_{r,d}([\epsilon]V)}{w([\epsilon]W)^r}.$$
The ratio defining $\theta$ is invariant under $\mu_4$ because $\tau([i]W)=-i\,\tau(W)$. All denominators are units: nonzero order-$p$ points reduce away from the two-torsion. In particular $w(W)^4=-4s$ and $\theta(s)^{p-1}=(-4s)^{(p-1)/4}/\bar\pi$. With $K=F+eG$, the full criterion R12 (7) becomes the vanishing modulo $\pi^2$ of exactly
$$ 4\sum_s\left[A\theta^2(K^2H_0-2KH_1+H_2)
       +\pi C\theta^3(-K^3H_0+3K^2H_1-3KH_2+H_3)\right].$$
In expanding $K^2$, the two components on the same nodes are $F^2+e^2G^2$ and $e(2FG)$. In $K^3$ they are $F^3+3e^2FG^2$ and $e(3F^2G+e^2G^3)$. No product between blocks has been dropped. The fixed marked kernels $g_r$ retain all their old $U(P),x(P),y(P)$ terms. The selected square root $e$ and the weights $\theta,H_r$ are common columns; their replacement by unrelated fixed signs or moments need not preserve the answer.

The second component is necessary for this row bound. Every sufficiently large $p$ has Gaussian points $u$ divisible by $\rho$ with $0.46<\Re(u/\bar\pi),\Im(u/\bar\pi)<0.48$; the leading area of this window in the index-two sublattice is positive. Such a row has $p/12<\deg R_u(t)<0.116p$. Another single rational function of degree at most $p/12$ agreeing at the $(p-1)/4$ nodes would coincide with it identically, since the sum of degrees is smaller than the number of distinct nodes. Taking its cross product with the genuine constant first-block row $R_\rho=1/\rho$ gives the same test. Thus the reduction above uses a genuine common quadratic component. Pole degrees of individual rows do not bound the rank of the whole original trace matrix, and this argument does not prove horizontal nonvanishing.

### The selected branch and a single short division function at every split prime

The multiplicative column is tied to the actual branch:
$$ e(s)\theta(s)=\omega(\bar\rho\bmod\pi)\theta(\Phi(s)). $$
Indeed the numerators on both sides are $w([\rho]W)$ and $\tau([\rho]W)=\omega(\bar\rho)\tau(W)$. The unweighted branch has the exact sum $\sum_s e(s)=(\bar\pi^2-1)/(4\rho)$, a unit for every sufficiently large split study prime. To see this, for $T_\pm=(\pm1,0)$ the addition rule gives $x(Z+T_\pm)=\pm1+2/(x(Z)\mp1)$, whence $B(t)=(x(Z+T_+)-x(Z+T_-))/(2\rho)$. The trace of $x$ over $E[\bar\pi]$ is $\bar\pi^2 x([\bar\pi]Z)$ plus a constant, by the principal parts. The constant cancels in the difference, and $\bar\pi$ fixes both order-two points. Evaluate at $Z=O$, omit $W=O$ and divide by four. Finally $\bar\pi\bmod\pi$ is the integer $2\Re\pi\bmod p$, which for large $p$ cannot be $\pm1$: this is an even integer of absolute value at most $2\sqrt p<p-1$. The actual branch may therefore contribute even when its sum over both sheets of the covering would vanish.

Put $\mathcal L(s)=P(W)/\tau(W)=\theta(s)F(s)+\omega(\bar\rho)\theta(\Phi(s))G(s)$ and $J_r(s)=\theta(s)^rH_r(s)$. Equivalently the original two-digit criterion is the vanishing modulo $\pi^2$ of
$$
 4\sum_s\{A(\mathcal L^2J_0-2\mathcal L J_1+J_2)
       +\pi C(-\mathcal L^3J_0+3\mathcal L^2J_1-3\mathcal L J_2+J_3)\}.
$$
Each $J_r$ retains exactly the actual old marked terms and the character frame. Write $\kappa=T(W)/\tau(W)$, a common unit congruent to one by R12 (5). More generally $\mathcal L=(\kappa-Y/\tau)/\pi$. Every common integral shift $\mathcal L-c$ is allowed for the displayed zero test. In fact replace $T$ by $T'=T-\pi c\tau$. It still obeys $T'([j]W)=\omega(j)T'(W)$ and $T'\equiv Y\bmod\pi$. In R11 (7) one may therefore use the period substitute $T'(W_1)^{-1}$. Repeating R12 (6)–(7) with $P'=(T'-Y)/\pi=P-c\tau$ gives exactly the same original bad/good decision. This uses the whole original two-digit comparison.

For a Gaussian endomorphism $b$ prime to $p$ let $\Phi_b$ denote the permutation of the $s$-nodes induced by $W\mapsto [b]W$. Thus for $b=\rho$ this is $\Phi$. Write $a_b=\omega(\bar b\bmod\pi)/\bar b$, and $h_b$ for the order of the scalar of $b$ in $\mathbf F_p^\times/\mu_4$, the common length of all $\Phi_b$ cycles. The exact identity $Y([b]W)=\bar bY(W)+\pi k_b(W)$ yields
$$
 \mathcal L(s)-a_b\mathcal L(\Phi_b s)
       =Z_b(s)+(1-a_b)\kappa/\pi,\qquad
 Z_b(s)=\frac{k_b(W)}{\bar b\tau(W)}.
$$
This source is $\mu_4$ invariant and for $b=\rho$ it is exactly $\theta(s)/2$. In the latter case there is also $(1-a_\rho)\kappa/\pi=-2S^{-1}\sum_s\theta(s)$: compute $T([\rho]W)$ from the weighted full $Y([u]W)$ projection in R12 (5), apply the identity for $k_\rho$, and use that $[u]W$ runs over the full nonzero group, with four $W$'s per $s$. This is a whole-group identity. It implies the average of $\theta(s)$ on each dyadic cycle is the same modulo $\pi$.

Whenever $a_b^{h_b}\ne1$, iteration on a cycle and subtraction at an arbitrary reference node $s_0$ give the exact formula
$$
 \mathcal L(s)-\mathcal L(s_0)=
 \frac{\sum_{j=0}^{h_b-1}a_b^j
    (Z_b(\Phi_b^j s)-Z_b(\Phi_b^j s_0))}
      {1-a_b^{h_b}}.                                             \tag{*}
$$
It works also when $s,s_0$ are on distinct cycles, since the constant in the difference equation was the same at all nodes. The numerator has the required divisibility because the left side is integral. For the dyadic $b=\rho$ the denominator has valuation $v_p(2^{p-1}-1)$: the exponents $h_b,p-1$ are units, $a_b\in1+\pi\mathcal O$, and $(\bar\rho^{p-1})^2=2^{p-1}$. The valuation is one at base-two non-Wieferich primes.

There is a uniform, unconditional way to obtain exactly one digit of loss for *every* sufficiently large split study prime. Let $b=\ell_p$ be the least positive rational integer with $b^{p-1}\not\equiv1\bmod p^2$. [Bourgain, Ford, Konyagin and Shparlinski, *On the divisibility of Fermat quotients*, Michigan Math. J. 59 (2010), 313–328, Theorem 1, author version pp. 2–3](https://ford126.web.illinois.edu/wwwpapers/FermatQuot.pdf) prove $\ell_p\le(\log p)^{463/252+o(1)}$ as $p\to\infty$. Thus $2\le b<p$. In this case $v_\pi(1-a_b^{h_b})=v_p(b^{p-1}-1)=1$, since $h_b$ and $p-1$ are both $p$-adic units and reduction on $1+p\mathbf Z_p$ preserves the valuation on raising to such a power. Its only division function is $k_b=wR_b(t)$, with $\deg R_b=\lfloor b^2/4\rfloor\le(\log p)^{463/126+o(1)}$. Formula (*) with this *one* $R_b$, evaluated along the actual node permutations, determines all anchored $\mathcal L$ modulo $\pi^2$ from $Z_b$ modulo $\pi^3$. The selected $\tau$ at any precision is obtained from its unit residue and $\tau^m=\bar\pi$. The old marked $J_r$ are still required modulo $\pi^2$. This description pays one additional digit of precision to avoid the full family of Gaussian division functions at every prime. It gives no uniform lower bound for the original nonzero trace; the number of nodes and the orders of the permutations can still grow.

There is also a common rational denominator for these source rows on a whole interval $X\le p\le2X$. The least $b$ is prime, since the product of two rational units with vanishing Fermat quotient modulo $p$ has vanishing quotient. For odd prime $b$, let
$$ G_b(t)=\prod_{T\in E[b]\setminus\{O\}\,/\,\mu_4}(t-x(T)^2),
       \qquad d_b=(b^2-1)/4 .$$
It is a monic polynomial over $\mathbf Q$, by Galois invariance of full $b$-torsion and its $\mu_4$-orbits. The integer division function $\psi_b(x)$ is proportional to $G_b(x^2)$; its simple zeros and its pole at $O$ give this immediately. Therefore
$$ R_b(t)=\frac{4tG_b'(t)}{bG_b(t)},\qquad
       R_2(t)=\frac{3t-1}{2(t-1)}. $$
The logarithmic projective height of $G_b$ is $O_E(b^2)$. Indeed fixed duplication has $x(2P)=(x(P)^2+1)^2/(4x(P)(x(P)^2-1))$, a degree-four rational map with nonzero homogeneous resultant. Homogeneous evaluation and the resultant give $|h(x(2P))-4h(x(P))|\le C_E$ uniformly. Iterating along an odd torsion orbit gives $h(x(P))\le C_E/3$. The height of the monic product is at most the sum of its root heights plus $d_b\log 2$ by the archimedean coefficient bound and the nonarchimedean Gauss norm formula, proving the assertion. If $B$ is a common upper bound from Theorem 1 on the interval, every possible selected row therefore shares the rational denominator $(t-1)\prod_{b\le B,\ b\text{ odd prime}}G_b(t)$; rational factors $2\prod b$ can clear the explicit scalar divisors. Its degree and logarithmic projective height are $O_E(B^3)=(\log X)^{463/84+o(1)}$ with the uniform asymptotic bound $B=(\log X)^{463/252+o(1)}$. This bounds the source polynomials before their evaluation on the moving étale nodes. A common fixed nonzero determinant, its evaluation denominators, and an implication from a bad original trace to its rank have not been established.



