# R1437 — 完整CM端点核及原好Hecke系统的代数比较边界

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-complete-cm-endpoint-kernel-of-the-hamilton-derivative-and-the-hecke-eigensystem-on-the-uniformized-curve.md)。以下保留全部证明正文。

# The complete CM endpoint kernel of the Hamilton derivative and the Hecke eigensystem on the uniformized curve

Let $K=\mathbf Q(\sqrt{-3})$, let $B$ be the Hamilton algebra of discriminant $2$, and use the original Hamilton weight-two vector $f=f_0$ for $E_{225},E_{400}$ in the transfer of $E_{300}$. Take a sufficiently large inert study prime $p$ and $\alpha^2=-p$. Fix the full level away from $p$ used to record the old vector and a component of the resulting arithmetic tree quotient through the original vertex $o$. Write $\Gamma\subset\mathrm{PGL}_2(\mathbf Q_p)$ for its defining group. A further fixed congruence subgroup may be used to remove stabilizers. This keeps the original function by pullback. Projectively, $\Gamma$ is a cocompact lattice. The original class function on the tree is $\Gamma$-invariant, has adjacency eigenvalue zero, and $f(o)=0$. It is nonzero on this component, indeed $f$ has a fixed nonzero value $C$ on a positive proportion of its second sphere for every sufficiently large inert $p$. [The original Hamilton transfer](../notes/2026-12-08-the-hamilton-quaternionic-model-for-the-original-rank-two-signed-derivative-and-its-four-integral-cm-axes.md). [The second sphere with value $C$](../notes/2026-12-08-a-positive-proportion-of-the-second-hamilton-sphere-and-the-closure-of-the-neighbour-tests.md).

We describe the effect of changing base vertex on the **original** distribution, including its CM endpoint integral. There are two constraints on a possible reduction to finite data. The orbit of the complete Cauchy differential spans an infinite-dimensional space even under one hyperbolic element. On the proper algebraic curve uniformized by this lattice the system of all good Hecke eigenvalues of $f$ has zero part in ordinary characteristic-zero cohomology. The second statement also holds for the specified Hecke-compatible filtered coefficient systems below. Neither statement decides the arithmetic nature or the vanishing of the integral at one CM point pair.

## Change of vertex before taking a moment

For a vertex $v$ let $\mu_v$ be the original outgoing distribution. On the shadow of the oriented edge $y^-\to y$ at distance $n\ge1$ from $v$ its mass is
$$
 \alpha^{-n}\big(f(y)-\alpha^{-1}f(y^-)\big).
 \tag{1}
$$
Adjacency zero and $\alpha^2=-p$ give compatibility upon subdividing into $p$ children. The total mass is $-(p+1)\alpha^{-2}f(v)$. The values lie in a fixed number field up to the displayed powers of $\alpha$. At the chosen place they grow at most as a constant times $p^{n/2}$ in absolute value. Thus the cylinder definition integrates locally analytic functions: on a small analytic chart the difference of two evaluations on the same depth-$n$ disk is $O(p^{-n})$ in absolute value, and the error in the Riemann sums tends to zero. Locally constant test functions recover (1).

For a boundary point $t$ set $b_v(t)=\lim_y(d(o,y)-d(v,y))$ with $y$ tending along its ray. This is a locally constant integer-valued function. Beyond the finite segment $[o,v]$ the terminal vertex and its predecessor for the two roots coincide. Hence
$$
        \mu_v=\alpha^{b_v(t)}\mu_o,\qquad
        \mu_{\gamma v}=\gamma_*\mu_v\quad(\gamma\in\Gamma).
 \tag{2}
$$
At a depth-two vertex with $f(y)=C$ and zero odd predecessor, (1) is nonzero. The support of $\mu_o$ is therefore nonempty, and (2) makes this closed support $\Gamma$-invariant. It equals the full boundary. One proof uses the boundary action of a uniform tree lattice: its limit set is the whole boundary by cocompactness, and it is non-elementary since the regular tree has degree $p+1>2$. The attracting and repelling endpoints of hyperbolic elements are dense in the limit set. A nonempty invariant closed set contains every attracting endpoint by iterating, using a second element if necessary to avoid the repelling point. This proves the assertion. In particular on each open disk some locally constant test has nonzero integral. The same elementary argument can be applied to the torsion-free finite-index lattice using its finite graph quotient.

Let $\tau,\bar\tau\in\mathbf P^1(K_p)\setminus\mathbf P^1(\mathbf Q_p)$ be the two eigenlines of the actual unramified CM torus. Choose a rational projective coordinate in which they are finite. The original norm conic is a torus torsor. Its coordinate is $t_*(x-\tau)/(x-\bar\tau)$ up to orientation, with $t_*$ the fixed norm origin. Consequently the original $\log_p(t/\bar t)$ is a constant plus twice the logarithm of this cross ratio, up to the orientation sign. The constant is harmless here precisely because $\mu_o(1)=0$. Write
$$
 P_o(z,z')=\int_{\mathbf P^1(\mathbf Q_p)}
            \log_p\!\left(\frac{x-z}{x-z'}\right)d\mu_o(x).
 \tag{3}
$$
In particular the vanishing of the original first derivative is equivalent to $P_o(\tau,\bar\tau)=0$ by the Hamilton comparison; the generator factor in that comparison is nonzero. The logarithm in (3) uses the original fixed branch, and its integrand extends across $x=\infty$. For every $\gamma\in\Gamma$ the equivalent marked identity is
$$
 \int \alpha^{b_{\gamma o}(x)}
      \log_p\!\left(\frac{x-\gamma\tau}{x-\gamma\bar\tau}\right)d\mu_o(x)
        =P_o(\tau,\bar\tau).
 \tag{4}
$$
Indeed (2) gives the pushforward. Transforming both arguments of the ratio introduces one constant depending on $\gamma,\tau,\bar\tau$ and the mass at $o$ is zero. Formula (4) does not replace all these marked pairs by values of one fixed unweighted function of two variables.

## Infinitely many independent translates with the original good Hecke characters

Choose one hyperbolic $g\in\Gamma$ of translation length $L$. For $n\ge0$ put $v_n=g^n o$. Number the vertices of its axis so that the foot of $o$ has index zero and $g$ translates by $L$. For each $j\ge0$ choose an open side disk based at index $j$ and pointing off this axis; when $j=nL$ choose a side direction avoiding the segment towards $v_n$ and, at index zero, towards $o$. There is such a direction since $p$ is sufficiently large. On this disk the value of $b_{v_n}$ is
$$
             d(o,y)-d(v_n,y)=2\min(j,nL)-nL.
 \tag{5}
$$
Both distances from $o,v_n$ to the axis are the same, even if $o$ is off the axis. Formula (5) follows by projection on it. If a finite linear combination of $\mu_{v_n}$ vanishes, restrict it to each selected disk. By full support, the corresponding linear combination of the scalars $\alpha^{2\min(j,nL)-nL}$ vanishes. For highest index $n>0$, subtract its values at $j=nL$ and $j=nL-1$. Only this highest term changes, by the nonzero scalar $\alpha^{nL-2}(\alpha^2-1)$. Descending gives zero for all coefficients, including $n=0$. This proves linear independence over the coefficient field and over its complete algebraic closure. It is unchanged by shrinking $\Gamma$ to a finite-index subgroup, since one can take a positive power of $g$.

Define the Cauchy differential on the rigid upper half-plane by
$$
                 \omega_v(z)=\int \frac{dz}{z-x}\,d\mu_v(x).
 \tag{6}
$$
At $x=\infty$ the kernel in this chart is zero. On rational affinoids the kernel is locally analytic in the boundary variable and rigid in $z$, uniformly on smaller affinoids, so (1) gives the integral there. Its annular residue on a compact rational disk $D$ with the positive orientation around its contents is $\mu_v(D)$. In fact, for $x$ inside $D$ the outer Laurent expansion in the annulus has residue one, and for $x$ outside it has residue zero. One can first use finite Riemann sums for (6), then pass to the limit on each closed subannulus by uniform convergence; residue is continuous there. Thus a linear relation among the differentials implies the same local vanishing on all compact rational disks. These suffice for (5) because the chosen open side sets contain compact affine disks. For $v_n$ all total masses are zero. The transformation identity for the Cauchy differential, obtained by differentiating the cross ratio, therefore says $(g^{-n})^*\omega_o=\omega_{v_n}$. In particular the orbit of this one original differential is infinite-dimensional. Applying a linear representation of $\Gamma$ on a fixed finite-dimensional space and then taking fixed coordinate functions cannot produce this entire orbit. This applies even when the good Hecke eigensystem of $f$ is held fixed throughout.

For comparison, the two outgoing edge masses at adjacent bases $v,w$ give
$$
 \mu_v(D_{v\to w})-\mu_w(D_{w\to v})
       =\alpha^{-1}(1+\alpha^{-1})\big(f(w)-f(v)\big).
 \tag{7}
$$
The resulting antisymmetric edge cochain is an exact graph coboundary, with potential $\alpha^{-1}(1+\alpha^{-1})f$. It integrates to zero around every graph cycle. Thus taking this antisymmetric part before the analytic integration loses the original endpoint distribution.

## Testing an algebraic logarithm in the endpoint variable

There is also an obstruction which does not assume a finite-dimensional action of $\Gamma$. As a differential in the rational coordinate $z$, (6) for $v=o$ is not even algebraic over $\mathbf C_p(z)$. If it were a branch of an algebraic differential, normalize its finite algebraic function field over $\mathbf P^1$. The covering is separable in characteristic zero. Outside finitely many branch values and the images of its poles, choose a rational point $a\in\mathbf Q_p$. On a sufficiently small analytic disk about $a$ the cover splits into finitely many disks and each differential branch extends analytically across the center. This follows from the analytic inverse function theorem separately at the finitely many points above $a$, shrinking once using finiteness of the cover. On any smaller rational subdisk take a closed annulus of the upper half-plane surrounding its contents. Such an annulus can be taken with inner and outer radii strictly between consecutive rational value-group radii. On that annulus the algebraic equation for the coefficient of (6) splits into the linear factors supplied by the analytic branches. The ring of analytic functions on the connected annulus has no zero divisors, so (6) would agree there with one of those branches. Each branch extends over the subdisk and has zero residue on this annulus. Hence $\mu_o$ would vanish on every smaller compact rational disk by (6). This contradicts full support and the uniqueness on locally constant tests proved from (1).

In particular, with $z'$ fixed, (3) cannot on its full rigid domain be a finite linear combination of logarithms of algebraic functions of $z$. Differentiating such a formula would give an algebraic differential, whereas differentiating (3) gives (6). The same argument applies to algebraic changes of variable on finite covers and to a finite sum of primitives of algebraic first- or second-kind differentials on those covers, when the asserted formula holds throughout the domain. It is compatible with a separate identity for the value at the two marked CM arguments alone.

## The proper de Rham and Jacobian comparison

Apply Cerednik--Drinfeld to the full finite union of components at the given level so that all good Hecke operators are defined, with a sufficiently small tame level if needed for a curve rather than a stack. Interchanging the local quaternion invariants at $p$ and $\infty$ gives the indefinite algebra of discriminant $2p$. The original tree quotient uniformizes the corresponding component over the usual unramified field of definition. The two CM endpoints are interior points of the upper half-plane. They project to CM points of this proper Shimura curve $X$, giving an ordinary algebraic divisor of degree zero. [Bertolini--Darmon, section 4 and Theorem 4.1](https://www.math.mcgill.ca/darmon/pub/Articles/Research/42.Hida-families/paper.pdf).

In $H^1$ of $X$ with characteristic-zero constant coefficients, the cuspidal good Hecke systems are the weight-two transfers from the indefinite algebra. At $p$ every such transfer has essentially square-integrable local component. The original system comes from the good, unramified principal series of $E_{300}$ at $p$. Strong multiplicity one gives a contradiction if their good Hecke characters agree off any finite set. The same conclusion holds in de Rham cohomology by comparison or in the algebraic Jacobian up to isogeny. In particular the ordinary Hecke-equivariant Abel--Jacobi map of this CM divisor has zero projection to the original characteristic-zero system. This concerns the system of all good Hecke operators and gives no assertion about congruences modulo other primes. [Jacquet--Langlands, *Automorphic Forms on GL(2)*, the local and global correspondence](https://publications.ias.edu/rpl/paper/60).

Here is the precise finite-filtration extension. Suppose a coefficient system on these curves, with all good Hecke correspondences acting compatibly, has a finite filtration preserved by those correspondences. Suppose every graded piece is a finite direct sum of constant systems with the stated Hecke action or Tate normalizations of that action. In characteristic zero the generalized $E_{300}$-system in its first cohomology is zero. For a trivial Hecke normalization this is the preceding argument. If the good Frobenius eigenvalues are multiplied by $q^j$ for a nonzero integral Tate exponent $j$, the good degree-two characteristic polynomials have a different purity weight and determinant from those of $E_{300}$. Equivalently the associated cuspidal transfer is a norm twist and still has discrete-series component at $p$, so cannot equal the original one. If the coefficient convention leaves the good Hecke action unchanged under Tate twists, use instead the trivial-normalization argument. The Hecke-equivariant long exact cohomology sequence of the filtration, localized at the characteristic-zero eigensystem, proves the claim inductively. In each short exact step the first cohomology of the middle is an extension of subquotients of the outer first cohomology. No assumption that an arbitrary extension or its Hecke maps admit such a filtration is used.

Formula (4) imposes exact simultaneous vanishing on the marked lattice orbit when the original derivative is zero. Formulae (5)--(7) explain why the usual finite graph harmonic projection does not retain this endpoint kernel. The characteristic-zero comparison further excludes extracting a nonzero original Hecke component from that proper Jacobian or from the filtered systems just specified. These results allow a non-Hecke-equivariant comparison, other coefficient objects, a comparison on a different curve, and a separate arithmetic evaluation of the single value in (3). They give no vanishing or nonvanishing conclusion for that value.
