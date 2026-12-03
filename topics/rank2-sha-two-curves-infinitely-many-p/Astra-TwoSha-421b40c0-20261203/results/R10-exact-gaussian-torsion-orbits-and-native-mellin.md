# R10. The native Mellin transform on exact Gaussian torsion orbits

**已证明。** 固定单一高斯湮没理想和完整原二次标记时，投影后的除子空间一维，每次加一个未分歧标记对真实原 Mellin 函数给出精确的非零升导因子。若只固定点的加法阶和原二次标记，则两个不同高斯素理想的纯阶升导分量可以合成一个真有理严格单位，在每一个允许惰素数把中央阶恰好提高一。此构造可同时迭代在原两个扭分量上。两条曲线在最小标记上的二阶或三阶非消失仍未证。

Use $I=\mathbf Q(i)$, $\mathcal O=\mathbf Z[i]$, $\lambda=(1+i)^3$, the [complete marked packet of R3](../../Astra-2Sha-a091f83b-20261203/results/R3-one-fixed-marked-function-for-two-critical-values.md) and the [rational strict units of R6](../../Astra-ShaPair-4ec5e805-20261203/results/R6-one-fixed-rational-coleman-unit-and-minimum-mellin-order.md). Put $\mathfrak c_0=d\bar\lambda$ for $d=137,219$. Write $\chi_d(\delta)=(N\delta/d)$ on primary elements prime to the conductor, and $R=R_d$ for the source on $E_1$. It has nonzero positive weight-one tame moments. For a fixed good inert $p$ let $N=p^2-1$, $P_\delta(U)=\exp(NU\log_p\langle\delta\rangle)$, where $\delta\in\mathcal O$ is prime to $p$. The native function $M_R$ uses one fixed invariant frame and one primitive Fourier period on $E_1$. For a strict rational unit $S$ and $\delta$ prime to $p$, pullback commutes with the $[-p]$ norm and
$$
 M_{[\delta]^*S}(U)=\delta P_\delta(U)M_S(U). \tag{1}
$$
Indeed $[\delta]$ permutes $E_1[p]$, multiplies the invariant differential by $\delta$, commutes with tame projection, and carries the additive Fourier distribution to $\delta[\delta]_*\mu_S$. Restriction to units gives (1). In particular $[i]^*$ has multiplier $i$ on this branch.

## The one-dimensional source at a single exact Gaussian annihilator

For $\mathfrak c=\mathfrak c_0\mathfrak b$ with $\mathfrak b$ prime to $\mathfrak c_0$, the set of points with exact $\mathcal O$-annihilator $\mathfrak c$ is a torsor under $(\mathcal O/\mathfrak c)^\times$. On this finite set consider divisor coefficients with a specified primary marking
$$
 c(uT)=\chi_d(u)c(T)\qquad(u\equiv1\bmod\bar\lambda)
$$
for all units in the residue group satisfying that congruence. On the weight-one projected divisor
$$
 \Pi_1D=\tfrac14\sum_{\epsilon\in\mu_4}\epsilon^{-1}[\epsilon]^*D
$$
the additional rule is $c(\epsilon T)=\epsilon c(T)$. The units $\mu_4$ map bijectively onto $(\mathcal O/\bar\lambda)^\times$, whose size is four. Every unit $u$ of $\mathcal O/\mathfrak c$ therefore has unique factorization $\epsilon u_0$, $\epsilon\in\mu_4$, $u_0\equiv1\bmod\bar\lambda$. Its coefficient is $\epsilon\chi_d(u_0)c(T)$. This constructs a nonzero eigendivisor for each nonzero initial coefficient and proves dimension one. We impose the actual full primary marking, a stronger condition than pure additive order. The physical $R_d$ obeys it by R3/R6, and $\Pi_1\operatorname{div}R_d\ne0$ by the nonzero positive tame moments as in [R9](R9-isogeny-differences-and-original-mellin-primitivity.md).

Here is the exact change of the entire Mellin function on this line. First adjoin a Gaussian prime $\pi$ with a primary generator $\pi$ outside $\mathfrak c$, coprime to $p$. Define the strict rational unit
$$
 Q_{\pi,d}(S)=[\pi]^*S/S^{\chi_d(\pi)} .                         \tag{2}
$$
Assume the divisor of $S$ is supported on the exact $\mathfrak c$ orbit and obeys the primary marking there, as for $R_d$ and its successive lifts. A $[\pi]$-preimage of a point of exact annihilator $\mathfrak c$ has annihilator $\mathfrak c$ or $\pi\mathfrak c$. On the old orbit its pulled-back coefficient is $c(\pi T)=\chi_d(\pi)c(T)$, exactly canceled in (2). On the other orbit every coefficient comes from the old point and is supported at exact $\pi\mathfrak c$. This construction preserves the primary transformation rule: multiplication by each primary unit on the new orbit induces the same action on its $[\pi]$-image. Normalization at $O$, integrality on the formal disk for all admissible $p$, and the literal strict norm follow by pullback and quotient. Its native function is
$$
 M_{Q_{\pi,d}(S)}=(\pi P_\pi-\chi_d(\pi))M_S .                  \tag{3}
$$
The multiplier is nonzero at zero because the nonunit prime $\pi$ cannot equal $\pm1$. If $\pi$ already divides $\mathfrak c$, *every* $[\pi]$-preimage of a point of exact annihilator $\mathfrak c$ has annihilator $\pi\mathfrak c$. Plain pullback now supplies the next lift, with multiplier $\pi P_\pi$. These steps construct at each $\mathfrak c_0\mathfrak b$ a strict rational source with nonzero projected divisor and give its exact native order $e_{d,p}^{\rm raw}=\operatorname{ord}_0 M_{R_d}$. In fact (3) at $U=1$ gives nonzero positive moments as $\pi^{1+N}\ne\pm1$.

For any other rational strict unit on that same exact orbit with the specified primary marking and nonzero projected divisor, the projected divisor is $C$ times the constructed one. Compare the two four-term averaged logarithmic differentials. Their difference after scaling has at most simple poles and zero residues, hence is a holomorphic multiple of the invariant differential. The positive coefficients of index $1+Nm$ in their scalar functions therefore agree after scaling. The native moment identity then gives the same proportionality at $U=p^a$, $a\ge0$, and by analytic identity on the full weight disk. Consequently this entire single-ideal marked line has exactly the same central order as its primitive input, for every admissible $p$. This is an equality of genuine Mellin functions up to explicit factors and a scalar. It does not bound the unknown order of the minimal-conductor line.

## Same additive order and original labels, with simultaneous exact increases

Use a split rational prime $\ell=\pi\bar\pi$ prime to the markings, with both conjugate generators primary. For example $\pi=-1+2i$, $\ell=5$, has $\chi_{137}(\pi)=-1$ and $\chi_{219}(\pi)=1$. Write $\chi=\chi_d(\pi)=\chi_d(\bar\pi)$. The two individual factors $\pi P_\pi-\chi$, $\bar\pi P_{\bar\pi}-\chi$ preserve the native central order; for $\ell=5$ their values at zero even have norms $4$ or $8$ and are units at all admissible inert $p$.

For $c=u+iv\in\mathbf Z[i]$ realize multiplication by $c$ on the native Mellin function using the actual rational unit
$$
 A_c(H)=H^u([i]^*H)^v .
$$
This follows from (1), and preserves the exact additive as well as Gaussian orders of any support. Define
$$
 T_{\ell,d}(S)=
 \frac{A_{\bar\pi-\chi}(Q_{\pi,d}(S))}
      {A_{\pi-\chi}(Q_{\bar\pi,d}(S))}.                         \tag{4}
$$
Both numerator and denominator are normalized strict rational units, and if the old exact additive order was $M$ prime to $\ell$, the retained support of (4) is entirely at exact additive order $M\ell$. More generally one may start with a union of exact Gaussian orbits of common additive order $M$ carrying the same primary marking on each orbit. Formula (2) then cancels the old points orbit by orbit, and all new orbits keep the primary marking and have additive order $M\ell$. The Galois character over $I$ of the original unit is retained because the endomorphisms and exponents in (4) are defined over $I$.

Equations (1)–(4) give the precise multiplier
$$
 M_{T_{\ell,d}(S)}=B_{\ell,d}(U)M_S,\qquad
 B_{\ell,d}(U)=(\bar\pi-\chi)(\pi P_\pi-\chi)
                     -(\pi-\chi)(\bar\pi P_{\bar\pi}-\chi).
$$
It has a zero at $U=0$. Its derivative is
$$
 N\left((\bar\pi-\chi)\pi\log_p\langle\pi\rangle
              -(\pi-\chi)\bar\pi\log_p\langle\bar\pi\rangle\right)\ne0. \tag{5}
$$
Indeed $\pi,\bar\pi$ generate two distinct prime ideals. If an integer linear combination of their local logarithms vanished, the corresponding multiplicative product, a $p$-adic unit, would be a root of unity. Comparing the two Gaussian prime-ideal valuations proves that both exponents vanish. Their two $p$-adic logarithms are therefore linearly independent over $\mathbf Q$. The published $p$-adic linear independence theorem for logarithms of algebraic numbers gives independence over $\overline{\mathbf Q}$, after any common powering into the logarithm domain. Both coefficients in (5) are nonzero algebraic numbers. [Fuchs and Pham, Glasnik Mat. 51 (2016), Theorem 2.1, multiplicative case](https://doi.org/10.3336/gm.51.2.04).

It follows that (4) is nonconstant if $M_S\not\equiv0$ and raises its native order by exactly one at every admissible $p$. For any $r$ choose $r$ different fixed split rational primes away from both original markings, and apply (4) successively to each original $R_d$. This gives two fixed nonconstant strict rational functions with the original distinct Galois labels and disjoint pure additive orders
$$
 548\prod_{j=1}^r\ell_j,\qquad 876\prod_{j=1}^r\ell_j .
$$
Their genuine weight-one Mellin orders are $e_{137,p}^{\rm raw}+r$ and $e_{219,p}^{\rm raw}+r$ at every sufficiently large inert $p$. Each is geometrically primitive against every single integral isogeny difference of R9 by its nonzero pure-additive-order divisor. The increase comes from the two distinct Gaussian annihilators $\pi\mathfrak c$ and $\bar\pi\mathfrak c$ at each step, and uses imprimitive levels for the fixed quadratic character. The unique original minimal Gaussian orbit for each $d$ supplies no such freedom.

## Independence of the complete native functions under integer dilations

Fix an admissible $p$ and let $\mathcal A$ be the multiplicative monoid of positive integers prime to $p\cdot2\cdot3\cdot73\cdot137$. The two original functions $M_{R_{137}}$ and $M_{R_{219}}$ are linearly independent over the fraction field generated over $\mathbf C_p$ by the functions $P_a(U)$, $a\in\mathcal A$. To see this, clear denominators in a relation. Since $P_aP_b=P_{ab}$, each coefficient is a finite sum $\sum_a c_{d,a}P_a$. These characters for distinct positive integers are linearly independent: their evaluations at $U=m\ge1$ are $(a^N)^m$, so Vandermonde gives independence.

By (1), $P_a M_{R_d}$ is the transform of $a^{-1}d\log([a]^*R_d)$. A relation gives vanishing of all positive scalar coefficients of degrees $Nm$ of the associated finite sum of rational differentials. To work over $\mathbf C$ embed the finitely generated field of coefficients, including the finitely many $c_{d,a}$, with the prescribed algebraic marking. With $f(z)$ the scalar elliptic function obtained from the differential, $\sum_{\zeta\in\mu_N}f(\zeta z)$ is constant. As in R9, $\sum_{\epsilon\in\mu_4}f(\epsilon z)$ is constant: each nonconstant component would have infinitely many poles along one translated lattice; distinct rotations by $\mu_N/\mu_4$ have lattices with zero intersection, so only finitely many of that coset's poles can meet all other pole cosets. Now the 137 and 219 contributions to the four-term sum have disjoint supports. Indeed $[a]$ is prime to each original marking so its preimages preserve the 137-, 3- and 73-primary orders of the original points. Multiplication by a fourth root of unity does also. Consequently each of those two elliptic functions is holomorphic, hence constant. On every positive coefficient this gives separately
$$
 h_{1+Nm}(R_d)\sum_a c_{d,a}a^{Nm}=0 .
$$
The first factor is nonzero at all positive $m$ by the original absolute-convergence formula (R6, equations (8)–(12) on the respective component). Each sum vanishes identically, and Vandermonde forces every coefficient to be zero. This proves the claimed independent-function statement. It does not assert independence of their first two non-forced individual Taylor coefficients at the same arithmetic point.
