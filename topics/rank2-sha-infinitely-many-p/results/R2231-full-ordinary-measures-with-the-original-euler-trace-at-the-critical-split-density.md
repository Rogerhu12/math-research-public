# R2231 — Full ordinary measures with the original Euler trace at the critical split density

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-full-ordinary-measures-with-the-original-euler-trace-at-the-critical-split-density.md)。以下保留全部证明正文。

# Full ordinary measures with the original Euler trace at the critical split density

Let $C=s_{225}$ and $V=a_{5625}/a_{5625}(0)$ be the original and rank-zero sections in the rational degree-$90$ chart on $E_1$. Write $c_n=C^{(n)}(0)$ and $v_n=V^{(n)}(0)$ in the reduced additive frame. Outside a fixed finite set the split primes are $p\equiv1\bmod 3$ and the inert primes are $p\equiv2\bmod3$. The split prime $19$ is kept separately.

**Theorem.** There exist a set $\mathcal P$ of relative natural density one among the split primes and integers $d_0=0,d_6,d_{12},\ldots$, with every positive displayed entry nonzero, having the following properties. Set the remaining $d_n$ to zero and put $\widetilde C(z)=\sum d_nz^n/n!$.

1. For every $p\in\mathcal P$ the full formal series $\widetilde C(\Omega_p\log(1+X))$ is the Amice transform of a bounded integral measure on $\mathbf Z_p$ in the actual ordinary marking. Its restriction to $p\mathbf Z_p$ satisfies the exact connected trace identity of $C$, with the same scalar and oriented homothety. All its admissible tame components on the units have Iwasawa $\mu=0$. The trivial component has exactly a double zero at the center and no other zero on the open disk.
2. At every other sufficiently large prime the raw ratio on the whole native trivial-tame progression has an integral weight interpolation with exactly a double central zero. At $19$ there is an integral full measure whose restriction to $\mathbf Z_{19}^\times$ equals the original restriction of $C$ on every tame component. In particular the original nonzero central derivative there is preserved.
3. The integers satisfy the original ordinary and inert restricted-power congruences at all the retained primes. The nonzero perturbation $G=\widetilde C-C$ has $\log^+M_G(R)=o(R^2)$. Thus $\widetilde C$ has the genuine directional quadratic indicator in every direction and the prime-index density conclusions of the [preceding construction](../notes/2026-12-12-density-at-the-actual-study-primes-and-exact-local-double-zeros-in-an-order-one-perturbation.md).

For any chosen set $\mathcal P$ of good split primes of absolute natural prime density $\Delta<1/2$, the same construction gives order at most $1/(1-\Delta)$ for $G$. In the critical statement $\mathcal P$ itself is chosen. The full connected trace is required at the places in $\mathcal P$. At the separate witness $19$ the condition is equality of the unit restriction. Requiring both conditions at that witness would recover all positive raw moments of $C$.

## Actual local reference measures

Use $\delta^2=-3$, $w=x^{-1/2}=z+\cdots$, with the sign fixed by its tangent at zero. At any split prime $p\ge7$ the ordinary marking $\iota$ over the completed maximal unramified integers $W$ satisfies $z(\iota(X))=\Omega_p\log(1+X)$ with unit $\Omega_p$. The series $w$ is integral in a Néron parameter $u=-x/y$: $xu^2$ is a unit with constant one and $w=u(xu^2)^{-1/2}$. Thus for every $b>0$ the pullback of $w^b$ is an actual member of $W[[X]]$ and defines a bounded integral additive measure $\nu_b$ by its binomial moments. Its $b$th power moment is $\Omega_p^b b!$. This formal local test requires no extension of $w^b$ across the elliptic curve. At $b=0$ take the actual section $V$ and its full ordinary measure $\nu_0$. Its existence follows from the ordinary integrality of the reduced sigma frame and the rational model of $V$. Its unit-ball mass is a unit at every sufficiently large split prime by the rank-zero comparison. These are the ordinary frame of [the connected trace](../notes/2026-12-10-ordinary-euler-separation-algebraic-independence-and-full-support-of-the-physical-inert-ratio.md) and the common reference of [the convolution square](../notes/2026-12-12-the-exact-global-weight-scale-and-the-full-ordinary-angular-convolution-square.md).

Put $r=p-1$, and let $b$ range over $0,6,\ldots,r-6$. For $n>0$, $n\equiv b\bmod r$, set
$$
 w_{p,b,n}=\Omega_p^{-n}\int_{\mathbf Z_p^\times}x^n\,d\nu_b(x).
 \tag{1}
$$
These numbers belong to $\mathbf Z_p^\times$. For $b>0$, reduction of the unit moment at $n$ is that of the full $b$th moment since $x^n\equiv x^b$ on units and $b>0$. This is nonzero because $b<p$. For $b=0$ the reduction is the unit-ball mass of $V$. For descent, residue Frobenius $\sigma$ takes $\iota$ to $\iota\circ[a_\sigma]$ where $a_\sigma=\sigma(\Omega_p)/\Omega_p\in\mathbf Z_p^\times$: the two isomorphisms differ by an automorphism of the multiplicative formal group. All input formal functions are defined over $\mathbf Q_p$, including the rational rank-zero section by [rational descent](../notes/2026-12-12-the-irreducible-projective-jet-locus-its-affine-cone-and-algebraic-independence-at-polynomial-weights.md). Thus $\sigma\nu_b=[a_\sigma]_*\nu_b$ on the additive measure variable. Restriction to units commutes with this scaling. Division by $\Omega_p^n$ gives a Frobenius-fixed element of $W$, hence an element of $\mathbf Z_p$.

Write $p=a\pi$, $\pi=\bar a$ connected, and write $\eta_C$ for the original trace eigenvalue in this orientation. Set
$$
 \beta_p=\eta_C/a,\qquad \lambda_p=\pi/a,\qquad
 E_p(n)=1-\beta_p\lambda_p^n.                                      \tag{2}
$$
Here $\beta_p,\lambda_p\in\mathbf Q_p$, $v_p(\beta_p)=0$, $v_p(\lambda_p)=1$. The trace identity for the genuine additive measure is $\mu_C|_{p\mathbf Z_p}=\beta_p[\lambda_p]_*\mu_C$. Its unit moment is $\Omega_p^nc_n E_p(n)$. In particular (2) is the Euler factor of the target at every tame class. The normalizing unit (1) already uses the unit restriction of the reference. In class zero, $w_{p,0,n}=v_n E_{V,p}(n)$; the reference Euler scalar can differ from $\beta_p$.

## Interpolation at a split prime

Use the rational nodes
$$
 g_p=(1+p\delta)/(1-p\delta),\qquad t_n=\delta(g_p^n-g_p^{-n}).
$$
At split and inert primes $p\ge7$, $v_p(t_n)=1+v_p(n)$ and $v_p(t_n-t_m)=1+v_p(n-m)$ for distinct indices: factor the difference as $\delta(g_p^n-g_p^m)(1+g_p^{-n-m})$ and use $v_p(\log g_p)=1$. At $p\in\mathcal P$ require, on each positive class,
$$
 \frac{E_p(n)d_n}{w_{p,b,n}}=F_{p,b}(t_n),\qquad
 F_{p,0}(T)=T^2U_p(T),\quad U_p\in\mathbf Z_p[[T]]^\times.          \tag{3}
$$
For $b>0$ take $F_{p,b}\in\mathbf Z_p[[T]]$. Starting at $n=b$ its first value is unrestricted. At $n=b+kr$, $k\ge1$, let $I$ be its previous Newton interpolation polynomial. Require its new value to lie in
$$
 I(t_n)+\prod_{j=0}^{k-1}(t_n-t_{b+jr})\mathbf Z_p.
$$
The product has valuation $k+v_p(k!)$. Multiplying by $w_{p,b,n}/E_p(n)$ is a rational $p$-adic unit, so this specifies one integer residue class to exactly that exponent. At $k=1$ prescribe additionally that the new divided difference be $1\bmod p$, costing one further digit. The resulting infinite Newton series converges in the $(p,T)$-adic topology, by $t_n\in p\mathbf Z_p$. Modulo $p$ its linear coefficient is one because all Newton terms of index at least two reduce to multiples of $T^2$. Thus each resulting $F_{p,b}$ has unit content, including when its initial value is divisible by $p$.

At $b=0$ use the positive nodes $r,2r,\ldots$ to interpolate $E_p(n)d_n/(w_{p,0,n}t_n^2)$. Prescribe first value $1\bmod p$ and thereafter just integrality of the next divided difference. At $n=kr$ the modulus exponent is
$$
 2(1+v_p n)+(k-1)+v_p((k-1)!)+\mathbf1_{k=1}.                       \tag{4}
$$
The constant of the limiting interpolant is a unit since it agrees modulo $p$ with the first value. Equations (3) follow at every node by exact Newton interpolation. They concern the ratio of the two *depleted* moments. Replacing both Euler factors by one changes individual raw ratios in general.

## From branches to a single additive measure

In the split completion put $\gamma=\log g_p/\log(1+p)\in\mathbf Z_p^\times$. The change of parameter
$$
 H(X)=\delta((1+X)^\gamma-(1+X)^{-\gamma})
$$
is integral with unit linear coefficient and $H((1+p)^n-1)=t_n$. The series $F_{p,b}(H(X))$ is a Mellin transform on the principal units: transfer its additive Amice measure by $s\mapsto(1+p)^s$. Its $n$th moment is $F_{p,b}(t_n)$. Convolve this multiplicatively with the $b$-component of $\nu_b|_{\mathbf Z_p^\times}$, using the tame projector $(p-1)^{-1}\sum_{\zeta\in\mu_{p-1}}\zeta^{-b}[\zeta]_*$. Sum these measures over all admissible $b$. The resulting integral measure $\mathscr U$ on $\mathbf Z_p^\times$ has positive moments $\Omega_p^n E_p(n)d_n$ at every $n$, with zero in the omitted classes. Its mass is zero by $F_{p,0}(0)=0$. The reference Mellin series on the $b$ component is a unit: its constant is the integral of $\omega(x)^b$ on the units, congruent to the unit moment in (1) before stripping the period. Multiplication by this series retains unit content, and on the trivial component gives exactly the asserted double zero.

Regard $\mathscr U$ as an additive measure supported on the units and form
$$
 \mu=\sum_{j\ge0}\beta_p^j[\lambda_p^j]_*\mathscr U.                \tag{5}
$$
On each continuous test $f$, the $j$th integral tends to zero by uniform continuity after subtracting $f(0)$, using the zero mass of $\mathscr U$. The nonarchimedean sum defines a bounded integral measure. Its restrictions are $\mu|_{\mathbf Z_p^\times}=\mathscr U$ and $\mu|_{p\mathbf Z_p}=\beta_p[\lambda_p]_*\mu$. Its mass is zero and the geometric series in $\beta_p\lambda_p^n$ makes its positive moments exactly $\Omega_p^n d_n$. Comparison of formal derivatives gives its claimed full Amice transform. This is the all-degrees application of the shell reconstruction in the [two local jet lattices](../notes/2026-12-10-one-rational-polynomial-and-the-two-local-jet-lattices-with-an-exact-factorial-quotient.md).

For the original Hasse scalar $A_p$, in the convention $h_{n+r}\equiv A_p h_n\bmod p$ at positive $n$, one has $\Omega_p^{-r}\equiv A_p\bmod pW$. Indeed apply the recurrence to $v_{2r},v_r$ and compare the two original unit moments of $V$ modulo $p$; both have nonzero common reduction. The unit moment construction for $\mathscr U$ now gives the same recurrence for $d_n$ since $E_p(n)\equiv1\bmod p$ at every positive weight.

## The witness and the remaining primes

At $19$ use the actual additive measure of $e_b=w^b$ for positive $b<18$, $6\mid b$, and $e_0=w^{18}$. All of these measures have total mass zero. Their positive full moments divided by $\Omega_{19}^n$ are the rational numbers $h_n(e_b)$ and are $19$-adic units for $n\equiv b\bmod18$, by reduction to the full $b$th moment for $b>0$ and the full $18$th moment for $b=0$. Require
$$
 d_n-c_n=19^n h_n(e_b)J_b(t_n),\qquad J_b\in\mathbf Z_{19}[[T]].
 \tag{6}
$$
At $b>0$ the enumeration starts at $b$, and at $b=0$ it starts at $18$. If there are $k$ preceding nodes, integrality of the next Newton coefficient costs $n+k+v_{19}(k!)$ digits in $d_n$. At the first node this just specifies $d_n\equiv c_n\bmod19^n$. The center $c_n$ is integral in this marking. To realize the interpolations simultaneously, use the same principal-unit Mellin measure with series $J_b(H(X))$ and the same tame projector as above, this time acting on the **full** additive measure of $e_b$ by the multiplicative action of units on $\mathbf Z_{19}$. Integrating the pushforwards against the Mellin measure multiplies moments. Every resulting measure has mass zero. Their sum, pushed forward by $x\mapsto19x$, is supported on $19\mathbf Z_{19}$ and has all moments $\Omega_{19}^n(d_n-c_n)$, including mass zero. Adding the actual full measure of $C$ proves the assertion at $19$ including equality on every unit residue disk.

For each other good prime outside $\mathcal P$ use the [zero-tame construction](../notes/2026-12-12-density-at-the-actual-study-primes-and-exact-local-double-zeros-in-an-order-one-perturbation.md). Explicitly let $e=p-1$ at split $p$, $e=p+1$ at inert $p$. At $n=ek$ interpolate $d_n/(v_n t_n^2)$ with unit first residue. The exponent is (4) with this $k$ plus $v_p(v_n)$. At other positive indices with a preceding node impose the one-digit physical recurrence: $d_n\equiv A_p d_{n-e}$ at ordinary $p$ when $n-e>0$, and $d_n\equiv(n-e+1)\gamma_p d_{n-e}$ at inert $p$ when $n-e\ge0$, all modulo $p$, with the original inert scalar $\gamma_p$. On the zero-tame nodes these congruences already follow from the two factors of $t_n$ and integrality of $v_n$. The reference is a unit on the split zero-tame nodes. For the inert ones the actual reference Newton formula gives
$$
 0\le v_p(v_n)=v_p(k!)+v_p\binom{(p+1)k}{k}
        \le n/(p^2-1)+O(1+\log_p(n+1)).
 \tag{7}
$$
Thus every congruence has integral rational $p$-adic residue. At $p\in\mathcal P$ with $p>n+1$, the first node $b=n$ gives no condition on $d_n$. Only finitely many moduli are nontrivial at each stage, so integer CRT constructs the sequence inductively.

## The archimedean cost

Write $L_n$ for the product of the prescribed prime-power moduli at degree $n$. Uniformly in the choice of the good split set,
$$
 \log L_n\le n\sum_{\substack{p\in\mathcal P\\p\le n+1}}
                    \frac{\log p}{p-1}
       +O\big(n(\log\log(3n))^2\big).                               \tag{8}
$$
Indeed each full ordinary place contributes at most the leading $k=\lfloor n/(p-1)\rfloor$ digits plus $v_p(k!)$, the first-step digit, and the central factors in (4) when applicable. All factorial excesses together cost $O(n)$ by $\sum_p\log p/(p-1)^2<\infty$. The first-step digits, the one-digit recurrences and constant terms in (4) cost $O(n)$ by Chebyshev's bound. The $v_p(n)$ terms cost $O(\log n)$, the entire witness (6) costs $O(n)$, and (7) costs $O(n)$ summed over all relevant primes, using $\pi(n+1)\log(n+1)=O(n)$. At the remaining zero-tame places the Newton lengths cost at most
$$
 O\left(n\sum_{p:\,p-1\mid n\ {\rm or}\ p+1\mid n}\frac{\log p}p\right)
 \ll n\sum_{d\mid n}\frac{\log(2d)}d
 \ll n(\log\log(3n))^2 .
$$
For the last inequality the sum of $1/d$ is $\ll\log\log(3n)$ by the elementary Euler product bound for $\sigma_{-1}$. Under these weights the mean of $\log d$ is at most $\sum_{\ell\mid n}\log\ell/(\ell-1)$ since the truncated geometric mean of $v_\ell(d)$ is at most $1/(\ell-1)$. Primes $\ell\le\log n$ contribute $O(\log\log(3n))$ by the usual Mertens estimate and the larger primes contribute $O(1)$ since $\sum_{\ell\mid n}\log\ell\le\log n$.

There is also a lower bound for this precise residue construction: at full ordinary places the prescribed exponent is at least $\lfloor n/(p-1)\rfloor$ by the positive-class formula and (4). Hence the leading term on the right of (8), less $O(n)$ for floors, is already required. This measures the cost of these independent interpolation conditions at one new degree.

For absolute prime density $\Delta$, partial summation gives
$$
 \sum_{p\in\mathcal P,\ p\le x}\log p/(p-1)=(\Delta+o(1))\log x.
$$
For the stronger critical conclusion take all good split primes except those with
$$
                 j^2\le\log p\le j^2+j^{-1/2}
$$
for some sufficiently large integer $j$, and except $19$. The omitted set has relative natural density zero. In fact at $x=e^{j^2}$ the counts in all earlier intervals are at most $\pi(e^{(j-1)^2+(j-1)^{-1/2}})=o(\pi(x))$. Within the interval the additional count is $O(j^{-1/2}e^{j^2}/j^2)$ by the prime number theorem in the fixed progression $1\bmod3$, with error $O(x\exp(-c\sqrt{\log x}))$ for the Chebyshev function. Through the following gap the denominator only increases. Each complete omitted interval contributes $(1/2+o(1))j^{-1/2}$ to the weighted prime sum: this follows by partial summation of the same Chebyshev estimate on the two endpoints and between them. The full split weighted prime sum is $\tfrac12\log x+O(1)$. Thus for all large $x$
$$
 \sum_{p\in\mathcal P,\ p\le x}\frac{\log p}{p-1}
        \le\tfrac12\log x-c_1(\log x)^{1/4}
$$
with $c_1>0$. The classical fixed-modulus prime number theorem suffices here; see [Vaughan, Chapter 3, Siegel–Walfisz estimate](https://personal.science.psu.edu/rcv4/571s25/Class571-03.pdf). By (8) there is $c_2>0$ with
$$
 \log L_n\le\tfrac12 n\log n-c_2 n(\log n)^{1/4}                  \tag{9}
$$
at all large six-divisible degrees.

Choose an integer in each CRT class within $3L_n$ of $c_n$, avoiding both $0$ and $c_n$. In the subcritical case Stirling's formula and (8) give the claimed bound on the order of $G$. In (9) they give $n|[z^n]G|^{2/n}\to0$, equivalent to $\log^+M_G(R)=o(R^2)$: for every $\epsilon>0$ the sufficiently late coefficients are bounded by $(\epsilon/n)^{n/2}$, whose majorant has quadratic type $O(\epsilon)$. This also covers the zero coefficients in other degrees. The original nonzero theta section has strictly positive quadratic indicator on every ray, by boundedness of the Gaussian norm on the period torus and recurrence to a neighborhood of a nonzero value along that ray. Along such a sequence the minimal-type error is negligible, proving equality of indicators. If $\widetilde C$ belonged to the same global theta line, its nonzero difference from $C$ would also have positive type, a contradiction.

Finally the ordinary congruences proved above hold at every sufficiently large split auxiliary prime, and every $d_{6j}$ is nonzero. The positive raw pair $(d_n,v_n)$ cannot be projectively constant: otherwise a nonzero section $C-\alpha V$ would differ from $-G$ by a constant, contradicting the quadratic type. The projective irreducibility, affine scaling and prime-progression arguments of the preceding construction therefore apply. The construction proves compatibility of the stated density, measure and growth conditions with almost-everywhere double zeros. The central derivative for the fixed theta section of $E_{225}$ at infinitely many places remains open.
