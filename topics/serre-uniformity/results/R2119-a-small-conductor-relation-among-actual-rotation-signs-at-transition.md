# A small-conductor quadratic relation among the actual rotation fields at transition

Take a noncube $J$ and the attained levels, $P,V,T$ and $H=10+VT$ of [the moving field theorem](R2119-a-positive-proportion-at-one-moving-field-at-the-octahedral-transition.md). Let $G$ be the Galois group of the compositum of the selected rotation fields. A character of $G$ is viewed as a quadratic Dirichlet character with its primitive conductor. Write $D_{\min}$ for the least conductor of a **nonidentity** character of $G$. This concerns nontrivial fields, so a dependence whose product is the identity does not count.

**Theorem (proved).** For each fixed $\kappa>0$ there exists $b=b(\kappa)>0$ with
$$
             D_{\min}\ge P^\kappa\qquad\Longrightarrow\qquad
                            VT\gg_\kappa P^{2+b}.                   \tag{1}
$$
Equivalently on any sequence tending to the quadratic transition $H=P^{2+o(1)}$, $P\to\infty$, one has $D_{\min}=P^{o(1)}$. The number and rank of the fields are arbitrary. The witnessing small conductor may belong to a product of several actual signs.

## 1. Cancellation above the threshold of each sign

Suppose $H=P^{2+o(1)}$. Use the coefficients $a(n)$ of $A=1\oplus\rho$ of [the octahedral sign theorem](R2119-an-octahedral-positive-series-charges-all-actual-quotients-at-once-for-every-noncube.md), deleting the Euler factors at all primes dividing $R=6VTP$. At each odd exponent in their support the genuine projective action on the four three-torsion lines is different from an involution. At an undeleted prime acting as a three-cycle we have $a(q)=1$.

Let $\psi$ be a nontrivial character of $G$ of conductor $D$. The two factors of the twist are the deleted Dirichlet series of $\psi$ and the deleted degree-three Hecke series of $\rho\psi$, induced from a nonprincipal character of the cubic resolvent field. The second finite conductor including the field discriminant is $\ll H^2/D$ by [the cubic resolvent calculation, (2)](R2119-octahedral-power-saving-with-a-small-cubic-resolvent-conductor.md). Fix $0<\delta<1/20$. Uniformly at
$$
                 H D^{-1/4}P^\delta\le X\le H^2
$$
one has, for any fixed smooth $w$ supported in $(1/2,2)$,
$$
                    \sum_n a(n)\psi(n)w(n/X)\ll_\delta X P^{-c_\delta}     \tag{2}
$$
for some $c_\delta>0$, also for bounded families of these weights.

Indeed take the cutoffs $Y_1=D^{1/4}P^{\delta/4}$ and $Y_3=H D^{-1/2}P^{\delta/4}$. For a smooth block of length and location $Y\ge Y_1/2$ the deleted rational sum saves a power of $P$ by Burgess with deletion as in [the dihedral hyperbola, §2](R2119-dihedral-positive-series-for-all-signs-over-a-three-mod-four-field.md). For a smooth block at $Y\ge Y_3/2$ the second factor saves a power by convexity alone. Mellin inversion on the central line bounds this block by
$$
                    \ll_\epsilon Y^{1/2}(H^2/D)^{1/4+\epsilon}P^{o(1)}.
$$
The degree is fixed, the archimedean factors have bounded types and the deleted Euler inverse costs at most $P^{o(1)}$ by the divisor bound. Insert smooth short cutoffs through $Y_i$ vanishing above $2Y_i$, and expand against their complements. The short box is empty in the support of $w$ since $Y_1Y_3\le XP^{-\delta/2}$. Sum a long variable last with a smooth dyadic partition, bounding the other variable by its divisor majorant in harmonic sum. This proves (2).

## 2. A positive interval before the simultaneous Hasse threshold

Assume $D_{\min}\ge P^\kappa$, reducing $\kappa$ to at most $1$ if necessary. By [strict separation of the radicals](R2119-strict-separation-of-the-ternary-and-quartic-radicals-at-transition.md), $T\le P^{1-c_0}$ for some absolute $c_0>0$. Choose fixed $0<e<\min(c_0/4,\kappa/40,1/100)$, and a smooth function $0\le f\le1$ supported in $(2-4e,2-e)$ and equal to one on $[2-3e,2-2e]$.

Apply [the three-cycle product theorem](R2119-products-of-three-cycle-primes-in-every-logarithmic-interval-above-the-cubic-threshold.md) with scale $P$, interval exponents $2-3e,2-2e$ and deletion $R\le P^4$. All its squarefree products have $a(n)=1$ by the actual ternary partition character and splitting in $\mathbf Q(\sqrt{-3})$. Thus
$$
                       \sum_n a(n) f(\log_P n)/n\gg_e1 .             \tag{3}
$$
For each nonidentity twist the corresponding sum is $O_e(P^{-c'})$ for some fixed $c'>0$, by (2) with $\delta=e$ and a smooth dyadic partition. Indeed every contributing scale exceeds $H D^{-1/4}P^e$ for large $P$ and after extracting $1/X$ the remaining weights form a bounded family.

Project onto complex conjugation by orthogonality, using $|G|\le 2^{\omega(6V)+2}=P^{o(1)}$. This leaves harmonic mass $\gg_e1/|G|$. All true poles may be removed at cost $P^{-1/2+o(1)}$: their reciprocal sum through $P^2$ is $\ll 2^{\omega(P)}(P^{-1/2}+P^{-1}\log P)$ from $P\mid q^2-1$, and $a(n)\le\tau_4(n)$ costs at most a logarithmic power in the cofactor sum. Choose a remaining $n$ of positive weight. The genuine trace argument of §3 of the octahedral sign theorem charges every level at an odd-multiplicity prime factor, since all fields are imaginary. Consequently
$$
               P\le 2^{\omega(n)}\sqrt n\le P^{1-e/2+o(1)},
$$
a contradiction. This rules out the asserted sequences and gives (1) by the unconditional bound $VT\gg_\epsilon P^{2-\epsilon}$ of the same theorem and a diagonal choice of exponents.
