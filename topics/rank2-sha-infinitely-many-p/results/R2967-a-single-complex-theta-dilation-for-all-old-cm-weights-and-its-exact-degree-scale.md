# R2967 — A single complex theta dilation for all old CM weights and its exact degree scale

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-single-complex-theta-dilation-for-all-old-cm-weights-and-its-exact-degree-scale.md)。以下保留全部证明正文。

# A single complex theta dilation for all old CM weights and its exact degree scale

Keep the fixed old test made from the Galois and conjugation orbit of one translate at the original bad places and the actual positive degree-$90$ section of [the periodic-sign comparison](../notes/2026-12-13-periodic-signs-in-the-unsquared-comparison-of-the-fixed-old-cm-weights-with-the-original-hermite-coefficients.md). Use the base invariant differential $dx/(2y)$ on $B:y^2=x^3+2025$ and use its quotient differential at every point. Let $d$ be the common degree of these old quotient isogenies out of $B$. With the constants $a,c$ calibrated by the weights six and twelve in that comparison, one has
$$
                   M(6m)=c\,a^m u_{6m}\qquad(m\ge1).                      \tag{1}
$$
There is no remaining periodic sign. The scale satisfies
$$
         |a|=2025(d/90)^3,\qquad a\in2025\,K^{\times6},
                     \qquad K=\mathbf Q(\sqrt{-3}).                        \tag{2}
$$
In particular $d/90$ is a rational square if $a>0$, and three times a rational square if $a<0$. These conclusions use the single-degree old orbit and the specified base differential.

## The old generating function is itself an elliptic theta section

Write
$$
                \mathcal M(z)=\sum_{m\ge1}M(6m)\frac{z^{6m}}{(6m)!}.
$$
At each old CM elliptic curve choose an oriented period basis $\omega_{1,i},\omega_{1,i}\tau_i$ for its fixed differential, with $\tau_i\in K$ in the upper half plane. One can choose the basis to realize the old $\Gamma_1$ marking at the standard cusp convention, since a primitive cyclic marking is completable to a basis. Fixed old translates were already included via the list of curves and their markings. In the Tate expansion normalization the individual summands making up $\mathcal M$ are fixed constant multiples of
$$
       f_i(z)=\sum_{x\in\mathcal O_K}
                 w_i(x)\exp(-b_i |x|^2+s_i xz),\qquad
            b_i=-2\pi i\tau_i,\quad s_i=2\pi i/\omega_{1,i}.              \tag{3}
$$
Here $w_i$ is fixed, periodic modulo an old ideal, and invariant under the six units. Indeed one writes the ideal expansion of $G_n^+$ as a sum over its six generators with the weight $\Omega((x))$, extended by zero at the conductor. Algebraic modular evaluation in weight $n+1$ supplies $(2\pi i/\omega_{1,i})^{n+1}$; its factor of degree one outside the $n$-th power is fixed. The Gaussian expansion projects to the six-divisible degrees by the unit invariance. The total constant term is zero by the original old central period. The series converge locally uniformly for all $z$. If a fixed old level is presented by a finite combination of old marked points, the formula applies to each separately.

For $\lambda$ in a sufficiently small fixed finite-index sublattice of $\mathcal O_K$, put $t=-2\operatorname{Re}(b_i)\bar\lambda/s_i$. Change the summation index $x$ to $x-\lambda$. The change in the linear term in $x,\bar x$ is $b_i\lambda\bar x-\bar b_i\bar\lambda x$. Its exponential is one for all $x$: after division by $2\pi i$ it is an integral trace on taking the sublattice small enough, as $\tau_i\in K$. The periodic weight is also preserved. The remaining factor is $\exp(-s_i\lambda z+\bar b_i|\lambda|^2)$. Consequently, writing
$$
     b=\frac{|s_i|^2}{2\operatorname{Re}(b_i)}
          =\frac{\pi}{|\omega_{1,i}|^2\operatorname{Im}\tau_i},
$$
one has $f_i(z+t)=\chi_i(t)\exp(b\bar t z+b|t|^2/2)f_i(z)$, with a root-of-unity phase. On a further sublattice that phase is one: $\operatorname{Im}(b_i)/\pi$ is rational. The denominator in the expression for $b$ is the covolume of the elliptic period lattice at this old curve. It equals $\operatorname{area}(\Lambda_B)/d$ for every $i$, because the isogeny with transported differential is the inclusion of period lattices of index $d$. Moreover the translation lattices for the $f_i$ are commensurable with $\Lambda_B$. Indeed each is commensurable with $i\,\omega_{1,i}\operatorname{Im}(\tau_i)\mathcal O_K$, and $i\operatorname{Im}(\tau_i)\in K^\times$, while the old curve is isogenous to $B$ with the specified differential. Thus the nonzero sum $\mathcal M$ has the same translation rule on a single full lattice commensurable with $\Lambda_B$, with
$$
                         b_M=\pi d/\operatorname{area}(\Lambda_B).         \tag{4}
$$

Let $\mathcal U(z)=\sum_{m\ge1}u_{6m}z^{6m}/(6m)!$. This is the actual entire degree-$90$ section. Its [six-sigma formula](../notes/2026-12-08-the-six-sigma-factors-of-the-degree-ninety-section-and-the-fixed-ratio-of-the-two-physical-axes.md) shows that it has the same reduced translation law on the equianharmonic period lattice $\Lambda_1$ with $b_U=90\pi/\operatorname{area}(\Lambda_1)$. In detail, the quasi-period map for Weierstrass sigma is proportional to $\bar t$ on this lattice by its unit symmetry, and Legendre's relation gives the coefficient $\pi/\operatorname{area}(\Lambda_1)$. Its six multipliers have squared absolute values summing to $90$. Any finite semicharacter does not affect the argument below.

## Orthogonality of reduced theta sections on incommensurable lattices

For a common $b>0$ consider entire functions for which $e^{-b|z|^2/2}|f(z)|$ is bounded and the magnetic translations
$$
          W_t f(z)=e^{-b\bar t z-b|t|^2/2}f(z+t).
$$
A nonzero section with the reduced translation law on a lattice $L$ is an eigenvector of $W_t$ for each $t\in L$, with unitary eigenvalues; its weighted absolute value is periodic. There is a translation-invariant positive semidefinite inner product on finite sums of such functions and their translates. Take normalized area integrals of $e^{-b|z|^2}f(z)\overline{g(z)}$ on disks tending to infinity and use a single subnet limit on bounded functions (equivalently take a translation-invariant disk mean). A boundary strip of fixed width has vanishing relative area, giving unitarity of all $W_t$. The squared norm of any nonzero individual lattice section is strictly positive, its ordinary period-cell mean. Quotient out zero norm when applying the Hilbert space inequality.

Two such sections for incommensurable full lattices $L,L'$ are orthogonal. The commutator of $W_t,W_s$ is the scalar $\exp(\pm2ib\operatorname{Im}(\bar s t))$. On $L'$ this scalar is always one for pairs in $L'$, since there is a common nonzero eigenvector. Hence $L'$ is of finite index in its symplectic dual for this pairing. If the pairing of every $t\in L$ with every $s\in L'$ were rational after division by $2\pi$, clearing denominators on lattice bases would make $L$ commensurable with $L'$. Choose a pair with irrational pairing. For a section $g$ of $L'$, the functions $W_{kt}g$, $k\ge0$, have distinct eigenvalues under $W_s$ and are mutually orthogonal. For a section $f$ of $L$, the absolute values of $\langle f,W_{kt}g\rangle$ are all equal, because $W_t f$ is a scalar multiple of $f$. Bessel's inequality forces them all to vanish. This proves the assertion.

## Elimination of every extra rotation

The periodic-sign result expresses $\mathcal M$ as a finite combination of $\mathcal U(\rho_i z)$, with each $\rho_i^6=a\xi_i$ and distinct roots of unity $\xi_i$. Remove terms with zero coefficients. All these translates in the argument have the same curvature $b'=|a|^{1/3}b_U$. Their period lattices are $\rho_i^{-1}\Lambda_1$. No two are commensurable: the ratio of the multipliers is a root of unity, and the only roots of unity in the commensurator $K^\times$ are the six units. A ratio in $\mu_6$ would give identical $\xi_i$. Thus they are pairwise orthogonal for the disk mean at $b'$.

First $b_M=b'$. If $b_M>b'$, a nonzero periodic weighted value of $\mathcal M$ along its lattice gives growth larger than the bound for the entire sum on the right. If $b_M<b'$, its squared disk mean at $b'$ is zero by Gaussian decay, while the sum has positive squared norm by the orthogonality and the nonzero summands. With common curvature, every summand whose lattice is incommensurable with the lattice of $\mathcal M$ is also orthogonal to $\mathcal M$ itself; its coefficient must then vanish by the pairwise orthogonality. At most one summand remains. The periodic sign is a single cyclic character times a constant. Since the signs at $m=1,2$ were calibrated to be $+1$, both the character and the constant are trivial. This proves (1).

The equality of curvatures and $\operatorname{area}(\Lambda_B)=\operatorname{area}(\Lambda_1)/2025^{1/3}$ give the first formula in (2). Commensurability of the surviving lattice gives $a^{1/6}\Lambda_B$ commensurable with $\Lambda_1$. Since $\Lambda_B=2025^{-1/6}\Lambda_1$ for the real base isomorphism, this gives $a/2025\in K^{\times6}$. The number $a$ is real as it is the ratio of two quantities with the same fixed phase. If $z\in K^\times$ and $z^6$ is positive real, its phase belongs to $\mu_6$ and $z$ is a unit times a rational number. If $z^6$ is negative real, its phase is an odd multiple of $\pi/6$, so $z$ is a unit times $\sqrt{-3}$ times a rational number. Taking $|z|^2=d/90$ proves the last assertion. The exact dilation identifies the two analytic sources; deciding which infinitely many primes see a simple center still requires information on their ordinary reductions.
