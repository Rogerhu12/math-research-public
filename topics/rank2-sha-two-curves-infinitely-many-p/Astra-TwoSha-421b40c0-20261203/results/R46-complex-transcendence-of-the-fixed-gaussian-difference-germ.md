# R46. Complex transcendence of the original fixed Gaussian difference germ

**已证明（中间结论）。** Take either fixed theta section of [R23](R23-fixed-weight-one-theta-section-and-original-signed-central-roots.md) and a common principal level $N\ge3$ containing both its marking and the reference marking. Let $\alpha\in\mathbf Z[i]$ have split rational prime norm $Q\nmid N$ with $\alpha\equiv1\bmod N\mathbf Z[i]$. Use the R44 Gaussian branch and its multiplier $\gamma$ on $X$, either $\alpha/\bar\alpha$ or its inverse according to orientation. The fixed germ in the marked Weierstrass chart is
$$
 H_\alpha(t)=\frac1{B(t)}\sum_{m>0}\frac{\kappa_{\theta,m}}{\gamma^m-1}X(t)^m.
 \tag{1}
$$
For every $c\in\mathbf C$, the germ $H_\alpha+c/B$ is transcendental over $\mathbf C(t)$ in the complex realization of this section. Every split prime $Q$ satisfying the marking hypotheses suffices.

## Complex frame and growth

Write $Z=(\tau-i)/(\tau+i)$, $\tau(Z)=i(1+Z)/(1-Z)$, and $F=F_\theta^{\rm per}$ in the period-one frame on the identity component. Set $A_m(F)=[Z^m]F(\tau(Z))/(1-Z)$. The [order-four theorem](R25-order-four-theta-germs-and-full-hadamard-squares.md) gives $A_0=0$ and $A_4\ne0$. For $c'\in\mathbf C$ put
$$
 h(\tau)=(1-Z)\left(c'+\sum_{m>0}\frac{A_m(F)}{\gamma^m-1}Z^m\right).
 \tag{2}
$$
Cuspidality at all cusps and the finite level give $\sup_{\tau\in\mathfrak H}|F(\tau)|(\Im\tau)^{1/2}<\infty$. As $\Im\tau=(1-|Z|^2)/|1-Z|^2$, the disk function $F/(1-Z)$ is bounded in absolute value by $C(1-|Z|^2)^{-1/2}$. Cauchy's bound on radius $1-1/(m+1)$ gives $|A_m(F)|\ll(1+m)^{1/2}$.

The generators $\alpha,\bar\alpha$ have distinct prime ideals, so $\gamma$ has infinite order. Fix $\log\gamma=i\arg\gamma$ and $\log(-1)=i\pi$. Choose $n$ nearest to $m\arg\gamma/(2\pi)$. Then $0<|m\log\gamma-2n\log(-1)|\le\pi$ and $|n|\ll m+1$. The Baker–Wüstholz lower bound gives $\gg(1+m)^{-C}$ for this nonzero linear form in fixed complex logarithms. Since $|e^{ix}-1|\ge2|x|/\pi$ for $|x|\le\pi$, the inverse small divisors in (2) grow at most polynomially. Thus $h$ is holomorphic throughout $\mathfrak H$ with at most polynomial growth in $(1-|Z|)^{-1}$. [Baker and Wüstholz, J. reine angew. Math. 442 (1993), 19–62](https://doi.org/10.1515/crll.1993.442.19), [Wüstholz, §5, pp. 5–6](https://assets.cambridge.org/97805218/07999/excerpt/9780521807999_excerpt.pdf).

Let $F_b$ be the R23 algebraic weight-one reference, nonzero at the central point. The precise frame conversion of R23 §4 is $\kappa_{G,m}=c_Z^m A_m(G)/k_0$, with $c_Z=Z_{\rm per}'(0)\ne0$ in that coordinate and $k_0\ne0$. It comes from $Z=c_Z X(t)$ and $G^{\rm per}(\tau(Z))/(1-Z)=k_0 B(t)G^{\rm raw}(t)$. In particular one can eliminate the nonalgebraic line-frame factors by dividing the two full series. For $c'=k_0 c$ this gives
$$
 \frac{h}{F_b^{\rm per}}=
 \frac{c'+\sum_{m>0}A_m(F)Z^m/(\gamma^m-1)}
      {\sum_{m\ge0}A_m(F_b)Z^m}
 =\frac{H_\alpha+c/B}{F_b^{\rm raw}}
 \tag{3}
$$
as germs at the marked point. The reference scalar $F_b^{\rm raw}$ is algebraic over $\mathbf C(t)$ since the tame marking is finite algebraic over $y^2=x^3+A x+t$, the differential is algebraic there, and $F_b$ is an algebraic section. The nonconstant identity $j=1728\cdot4A^3/(4A^3+27t^2)$ makes $t$ algebraic over $\mathbf C(j)$.

Algebraicity of the raw germ in (3) would give a fixed nonzero polynomial over $\mathbf C(j)$ satisfied by the global meromorphic $h/F_b^{\rm per}$, by the identity theorem from the germ. All its translates by $\Gamma(N)$ would be roots of that polynomial in the field of meromorphic functions on the connected upper half-plane. Since the polynomial has finitely many roots, the stabilizer has finite index in $\Gamma(N)$, and $h$ transforms in weight one there. This allows noncongruence stabilizers.

For a rational cusp choose $\sigma=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)\in{\rm SL}_2(\mathbf Z)$. For $w=x+iy$ in a bounded horizontal strip $|x|\le C$ with $y\ge1$,
$$
 (1-|Z(\sigma w)|^2)^{-1}=|(a+ic)w+b+id|^2/(4y)\ll_{\sigma,C}1+y.
$$
The slash factor $(cw+d)^{-1}$ adds at most polynomial growth. If $h$ transforms in weight one on a finite-index subgroup, $h|_1\sigma$ has a positive translation period and the polynomial bound excludes all negative Fourier powers. Thus $h$ is holomorphic at every cusp of the cover.

## Rotation and normalized cuspidal projection

Choose $\beta\in\{\alpha,\bar\alpha\}$ with $\gamma=\bar\beta/\beta$. Set $g=\left(\begin{smallmatrix}\Re\beta&-\Im\beta\\\Im\beta&\Re\beta\end{smallmatrix}\right)$ and use the determinant-normalized weight-one slash $f|g=Q^{1/2}(c\tau+d)^{-1}f(g\tau)$. Put $U f=(\beta/\sqrt Q)(f|g)$. Since $Z(g\tau)=\gamma Z(\tau)$ and $c\tau+d=\beta(1-\gamma Z)/(1-Z)$, the operator on the series $h/(1-Z)$ is rotation by $\gamma$. Thus
$$
                         (U-1)h=F .                         \tag{4}
$$
The archimedean phase $\beta/\sqrt Q$ has modulus one.

For a torsion-free group $\Lambda$ commensurable with $\Gamma(N)$ on which $h$ is modular, pair it with a weight-one cusp form $v$ by
$$
 \langle h,v\rangle_\Lambda =
 {\rm vol}(\Lambda\backslash\mathfrak H)^{-1}
 \int_{\Lambda\backslash\mathfrak H}h(\tau)\overline{v(\tau)}\,y\,dx\,dy/y^2 .
$$
This converges by exponential decay of $v$. Use fine subgroups and their intersections throughout. The finite-dimensional cusp space contains a unique $h^c_\Lambda$ representing this functional. For $\Lambda'\subset\Lambda$ of finite index the normalized coset trace of $v$ cuspidal on $\Lambda'$ is cuspidal on $\Lambda$. Unfolding over cosets gives $\langle h,v\rangle_{\Lambda'}=\langle h,{\rm tr}\,v\rangle_\Lambda$, and the same equality with $h_\Lambda^c$ in place of $h$. Uniqueness gives $h_{\Lambda'}^c=h_\Lambda^c$ as functions on raising level. Conjugation of a group by a positive rational matrix preserves its hyperbolic covolume. Changing variables in the integral shows that the determinant-normalized slash intertwines these projections, as does multiplication by a unit phase.

In the pre-Hilbert union of these finite-level cusp spaces with their compatible normalized norms, (4) would imply $(U-1)h^c=F$. The operator $U$ is unitary and therefore
$$
 \left\|\sum_{j=0}^{J-1}U^j F\right\|=\|U^Jh^c-h^c\|\le2\|h^c\| .
 \tag{5}
$$
Only pairings of the possibly noncuspidal $h$ against cusp forms entered the projection.

## Spherical correlations on the given determinant component

Set $c_j=\langle F|g^j,F\rangle/\|F\|^2$, using a common level. Because $F$ is fixed by $\Gamma(N)$, the first vector in this pairing may be replaced by the normalized coset average of $F|g^j$ under $\Gamma(N)$. The matrix $g^j$ is $I$ modulo $N$ and has primitive Smith type $(1,Q^j)$. Indeed its eigenvalues in an integral split basis at $Q$ have valuations $0,j$, and it is invertible away from $Q$. Its coset average runs through all cyclic quotients of order $Q^j$ on this same marked determinant component. Their kernels are the free rank-one direct summands modulo $Q^j$. The group $\Gamma(N)$ acts transitively on them by surjectivity onto $\mathrm{SL}_2(\mathbf Z/Q^j)$ (lift elementary matrices by Chinese remaindering). Two matrices in the right orbit with the same such kernel give the same left coset: the two maps have the same integral row lattice, as may be checked by the annihilator of the kernel modulo $Q^j$ and the occurrence of $Q^j\mathbf Z^2$ in the row lattice. Their integral basis change has determinant one and reduces to $I$ modulo $N$. Thus there are $(Q+1)Q^{j-1}$ cosets for $j\ge1$. No average over other determinant components is used.

The unnormalized neighbor sum in the determinant-normalized weight-one slash is $\sqrt Q\,T_Q$. The R23 vector is spherical at $Q$ in the dihedral packet, so the sum acts by $\sqrt Q\,a_Q$, where $a_Q=\theta(\mathfrak q)+\theta(\bar{\mathfrak q})\in[-2,2]$ is real. The central character is $\eta=\chi_{-4}$ and $\eta(Q)=1$ because $Q$ splits. Backtracking contributes the diamond $[Q]$, trivial on the actual tame marking since $Q\equiv1\bmod N$, and the positive central matrix has unit slash. From distance $j\ge1$ in the homothety tree of local lattices there is one inward edge and $Q$ outward edges. Averaging the directed endpoints on each resulting sphere is uniform by transitivity. Since the averaged neighbor operator acts on $F$ by $\sqrt Q\,a_Q/(Q+1)$, this gives
$$
 c_0=1,\quad (Q+1)c_1=\sqrt Q\,a_Q,\qquad
 Qc_{j+1}+c_{j-1}=\sqrt Q\,a_Qc_j\quad (j\ge1).
 \tag{6}
$$
Writing $x=a_Q/2$ and $U_n(x)$ for the Chebyshev polynomial of the second kind, with $U_{-1}=0$, (6) gives
$$
 c_j=Q^{-j/2}\frac{Q U_j(x)-U_{j-2}(x)}{Q+1}\quad(j\ge1),\qquad
 |c_j|\le (j+1)Q^{-j/2}.
$$
The full correlation $\langle U^jF,F\rangle/\|F\|^2$ includes the factor $(\beta/\sqrt Q)^j$. For $Q\ge101$ even the phase-independent rough bound suffices:
$$
 \frac{\|\sum_{j<J}U^jF\|^2}{J\|F\|^2}
 \ \ge\ 1-2\sum_{j\ge1}(j+1)Q^{-j/2}\ \ge\ 1-38/81>0.
$$

All remaining split $Q$ are covered by the exact expression. Put $D=1/Q$, $b=a_Q/\sqrt Q$. The recurrence (6) gives
$$
 f(z)=\sum_{j\ge0}c_jz^j=\frac{1-bDz/(1+D)}{1-bz+Dz^2}.
$$
The denominator is nonzero on $|z|\le1$: its factors are $1-Q^{-1/2}e^{\pm i\varphi}z$ with $\cos\varphi=a_Q/2$. Multiplying out on $|z|=1$ gives
$$
 2\Re f(z)-1
 =\frac{(1-D)((1+D)^2-b^2)}
 {(1+D)|1-bz+Dz^2|^2}>0
$$
because $(1+D)^2-b^2\ge(1-D)^2>0$. By absolute summability, expanding the norm square and taking its Cesàro limit yields
$$
 \lim_{J\to\infty}
 \frac{\|\sum_{j<J}U^jF\|^2}{J\|F\|^2}
 =1+2\Re\sum_{j\ge1}c_j(\beta/\sqrt Q)^j=2\Re f(\beta/\sqrt Q)-1>0 .
$$
This contradicts (5). Hence none of the functions (2) can be modular on a finite-index subgroup, and (3) proves the raw transcendence. This establishes the complex obstruction for the same fixed series as R44. No arithmetic inference from the local moving traces to algebraicity, or to the required infinitude for the two usual Tate–Shafarevich groups, has been made.

