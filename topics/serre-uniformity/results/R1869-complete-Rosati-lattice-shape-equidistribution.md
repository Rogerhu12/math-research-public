# R1869：全真 Cartan 极化包的 Rosati 格形状等分布与完整最小判别式极限律

2026-12-04，Astra-serre-c6b3cebf-20261204。

Fix the setting and notation of [R1868](R1868-Gaussian-ring-class-genus-and-moving-Humbert-discriminants.md). For each actual member the rank-two positive lattice of symmetric endomorphisms modulo scalars for its endomorphism discriminant is, up to reflection,
$$
 L_t=\mathbf Zp+\mathbf Z(t+2i)\subset O=\mathbf Z+2i\mathbf Z,\qquad
 ( (t^2+4)/p)=-1,\qquad t\sim-t .
$$
The Euclidean norm squared of a lattice vector is its endomorphism discriminant. Its covolume is $2p$. The following concerns these intrinsic lattice shapes. It does not give analytic equidistribution of the principally polarized points in $\mathcal A_2$.

## Statement

The shapes of the lattices $L_t$, averaged over all eligible traces $t$, become equidistributed for normalized hyperbolic area on $\mathrm{SL}_2(\mathbf Z)\backslash\mathfrak H$ as $p\to\infty$. For the distinct actual polarized points the unoriented shapes converge to the pushforward of the same probability by complex reflection. Both statements are uniform in the realized non-CM parameter $E$ since the preceding lattice description depends only on $p$. For every $x>0$, writing $d(A)$ for the smallest primitive Humbert discriminant,
$$
 \frac{\#\{A\in\mathcal P(E,p): d(A)\le xp\}}{|\mathcal P(E,p)|}
 \longrightarrow \frac3\pi\int_{-1/2}^{1/2}
 \min\left\{\frac x2,\frac1{\sqrt{1-u^2}}\right\}\,du .
$$
In particular the limit is $3x/(2\pi)$ for $0<x\le2$, equals 1 for $x\ge4/\sqrt3$, and increases between these values according to the displayed integral. The previous Burgess estimate still supplies a quantitative result when $x$ tends to zero; the qualitative argument here treats the entire fixed-scale law.

## Correlations on a fixed modular curve

Use all directions $\ell\in\mathbf P^1(O/pO)$, meaning the lines in the two-dimensional $\mathbf F_p$-vector space $O/pO$. Set $I_\ell$ equal to the inverse image of $\ell$ in $O$; this definition also includes isotropic lines and the real direction $1$, which are used only for the ambient averages. Write $z_\ell=[\mathbf C/I_\ell]$ for their points on $Y(1)$. Modulo a homothety these are the index-$p$ sublattices defining the full $p$-neighbor set of $\mathbf C/O$. Let $S_p$ be the negative-norm directions of the previous theorem. Then $|S_p|=(p-(-1/p))/2$.

Set $\alpha=3+4i=(2+i)^2$. Multiplication by $\alpha$ is an endomorphism of $O$, and permutes $\mathbf P^1(O/pO)$ for $p\ne5$. It preserves $S_p$ since $N(\alpha)=25$ is a square. For each fixed integer $j\ge1$ and each direction $\ell$, multiplication by $\alpha^j$ gives an honest cyclic isogeny of degree $25^j$,
$$
 \mathbf C/I_\ell\longrightarrow \mathbf C/I_{\alpha^j\ell}.
$$
Indeed the indicated multiplication takes the first lattice into the second. At $p$ it is an isomorphism by the local definition of the image line; elsewhere both lattices localize to $O$. At 5 the order is maximal split and $2+i,2-i$ are coprime Gaussian primes above 5. The two local valuations of $\alpha^j$ are $2j,0$, so its kernel has cyclic order $5^{2j}$. There are no other local factors. The same multiplication on $\mathbf C/O$ gives a fixed base point $x_j$ on $Y_0(25^j)$.

As $\ell$ varies over all $p+1$ lines, the resulting cyclic isogenies, viewed as points on $Y_0(25^j)$, are exactly the complete $T_p$ multiset at $x_j$, with multiplicities if any. To verify the outgoing-$p$ convention, identify $I_\ell/pO$ by dividing by $p$ with the corresponding cyclic subgroup of $(\mathbf C/O)[p]$. The quotient elliptic curve is $\mathbf C/(p^{-1} I_\ell)$, isomorphic to $\mathbf C/I_\ell$ by multiplication by $p$; on the target of $\alpha^j$ the chosen subgroup is the line $\alpha^j\ell$. Since $p\nmid25^j$, transporting the cyclic $25^j$-level along this quotient gives the indicated cyclic isogeny and all the $p$-quotients occur. The usual connected congruence-group double coset has these $p+1$ terms: $\Gamma_0(25^j)$ surjects onto $\mathrm{SL}_2(\mathbf F_p)$ by reduction at the coprime levels (or upper elementary matrices and lower ones with lower entry a multiple of $25^j$). This group is transitive on the directions, and the stabilizer is a line stabilizer of index $p+1$.

We use A. Eskin and H. Oh, *Ergodic theoretic proof of equidistribution of Hecke points*, Ergodic Theory Dynam. Systems 26 (2006), 163–167, DOI 10.1017/S0143385705000428, Theorem 1.2, [author's PDF, Theorem 1.2](https://bpb-us-w2.wpmucdn.com/campuspress.yale.edu/dist/5/5177/files/2025/11/erghecke.pdf#page=2). The theorem for a connected noncompact $\mathbf Q$-simple group and an arithmetic subgroup states that commensurator double cosets of degrees tending to infinity equidistribute at every fixed point for every bounded continuous test function with respect to probability Haar measure. Here one takes $G=\mathrm{SL}_2(\mathbf R)$ and $\Gamma=\Gamma_0(25^j)$, or $\mathrm{SL}_2(\mathbf Z)$ below. The diagonal element projectively represented by $\operatorname{diag}(n,1)$ is represented in $G$ by $n^{-1/2}\operatorname{diag}(n,1)$, an element of the commensurator as required, even if $n$ is nonsquare. The modular curve is the quotient further by the compact rotation group. Thus the theorem applies even at the fixed CM points and entails convergence to full mass on these noncompact modular curves.

Let $f$ be bounded, continuous on $Y(1)$, centered for normalized hyperbolic area $\mu$. For $j\ge0$ put
$$
 C_{p,j}=(p+1)^{-1}\sum_{\ell}f(z_\ell)\overline{f(z_{\alpha^j\ell})}.
$$
For $j=0$, the full $T_p$ average based at $\mathbf C/O$ tends to $c_0=\int|f|^2\,d\mu$. For $j\ge1$, apply the theorem on $Y_0(25^j)$ to the product $f$ of its source and $\overline{f}$ of its target. The limiting integral is
$$
 c_j=\int_{Y(1)} f(z)\overline{T_{25^j}^{\rm cyc}f(z)}\,d\mu(z),
$$
where the normalized operator averages over primitive cyclic isogenies of degree $25^j$. This identity follows from the hyperbolic local isometry of the source map and normalized measure, by unfolding its equal-weight fibers; elliptic stabilizers form a measure-zero set. Here the primitive cyclic double coset has degree $5^{2j}(1+1/5)$, tending to infinity. The same Eskin–Oh theorem on $Y(1)$ gives $T_{25^j}^{\rm cyc} f(z)\to0$ at each $z$, so $c_j\to0$ by bounded convergence. No prime-power Hecke operator containing lower Smith types has been substituted.

## Invariance and the second moment

For fixed $L\ge1$, the mean of $f(z_\ell)$ over $S_p$ equals the mean of $L^{-1}\sum_{a=0}^{L-1}f(z_{\alpha^a\ell})$ there. Cauchy–Schwarz and enlargement to all directions bound its squared modulus by
$$
 \frac{p+1}{|S_p|}\,\frac{1}{p+1}\sum_{\ell}
 \left|L^{-1}\sum_{a=0}^{L-1}f(z_{\alpha^a\ell})\right|^2 .
$$
The prefactor tends to 2. Since $\alpha$ is a permutation, expanding the square and taking $p\to\infty$ with $L$ fixed gives the upper bound
$$
 2L^{-2}\left(Lc_0+2\sum_{j=1}^{L-1}(L-j)|c_j|\right)
$$
for the limsup. This tends to zero as $L\to\infty$. Removing the centering proves weak probability convergence of all eligible oriented shapes. It also proves the same conclusion for any sequence of $\alpha$-invariant directions of positive lower density. Reflection sends the trace-$t$ ideal to the trace-$-t$ ideal up to sign; they are distinct directions in the negative coset. Thus pushing forward by reflection gives the distribution on the actual unmarked points.

Finally, in the standard fundamental domain $\tau=u+iv$, the unit-covolume lattice is $v^{-1/2}(\mathbf Z+\tau\mathbf Z)$. Its squared minimum is $1/v$: integers give the vector $1$; for a vector $a+b\tau$, $|b|\ge2$ gives imaginary part of size at least $\sqrt3$, while $|b|=1$ and $|u|\le1/2$, $|\tau|\ge1$ give length at least 1. Restoring covolume $2p$ gives $d(A)/p=2/v$. The threshold has null boundary for hyperbolic measure. Integrate $du\,dv/v^2$ on $v\ge\max(2/x,\sqrt{1-u^2})$, and divide by the fundamental area $\pi/3$. This proves the stated law.
