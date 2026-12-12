# First Cartan exit, saturation of coordinate ratios and a further division of the pole ideal

Keep $p>37$, $K$, $M=K(x(E[p]\setminus0))$, $C$, $N=(p^2-1)/2$, $\mathcal O$ and the marking of [the full pole ideal theorem](R2119-one-ideal-in-the-whole-torsion-coordinate-field-and-three-integral-annihilators.md), now allowing both integral and nonintegral $j$. Use the empty pole ideal for integral $j$. Write $S$ for the rational pole set, $e_q=-v_q(j)/p$. Put
$$
        U_S=(\mathcal O_{M,S}^\times/\mu(M))\otimes\mathcal O
$$
and let $W$ be the $\mathcal O$-span there of all ratios of coordinate differences as in [the coordinate unit theorem](R2119-all-exact-order-class-numbers-on-the-actual-torsion-coordinate-field.md). Write $W_j,U_{S,j}$ here for the projections by the Teichmüller lift of $t^j$ on $C$, reserving $j(E)$ for the invariant. Let $h$ denote the maximum attained nonsplit normalizer depth for $E$ at this $p$.

**Theorem (proved).** Simultaneously for $j=2,2p$ we have
$$
              W_j\not\subset p U_{S,j}
                      \quad\Longleftrightarrow\quad h=1.             \tag{1}
$$
For integral invariants $W_j$ therefore equals the entire unit lattice at these characters if $h=1$; if $h\ge2$ both components instead have index divisible by $p$ in the sense of length at least one. In particular the full exact-order integer index $i_N^*$ of the coordinate unit theorem is then divisible by $p^2$ whenever that theorem applies.

For $h\ge2$ all $e_q$ are divisible by $p$ and, in the two displayed components, one has the stronger ideal equalities
$$
       e_j\left[\prod_q\prod_{\mathfrak r\mid q}
                         \mathfrak R^{e_q/p}\right]=0
                        \quad\text{in }\operatorname{Cl}(M)\otimes\mathcal O ,
                         \qquad j=2,2p.                            \tag{2}
$$
Here $e_j$ denotes a character idempotent, and the oriented primes are those of the full pole ideal theorem. Thus if the indicated exponents are integral and either class is nonzero, the depth is exactly one. In that case the nonzero first-exit radical has a nontrivial ideal class after dividing its divisor by $p$.

For the middle character $j=p+1$, take also the positive eigenspace for $c:v\mapsto\bar v$. Its coordinate-ratio generator is primitive at **every** depth, including with arbitrary poles. Here the sign condition removes the roots of unity. These assertions address the actual residual representation with the full normalizer image, without assuming a good quadratic twist at $p$.

## 1. An exact Miller generator modulo roots of unity

Use the augmentation lattice and difference lattice $J_0$ from the full pole ideal theorem. Products of coordinate ratios define a homomorphism
$$
                     \mathcal Y:J_0\longrightarrow
                           \mathcal O_{M,S}^\times/\mu(M).
$$
Indeed the finite divisors are given by (2) there. At all infinite places the addition formula of §3 of the coordinate unit theorem expresses log magnitudes linearly in the formal vector in $J_0$. That identity does not require the large-height estimate. Therefore a product for a zero vector has no valuations and all its archimedean absolute values are one. It is a root of unity. The resulting map is equivariant for $C$ and $c$, with $c$ acting on the formal labels by field conjugation.

For each nonzero label $v$ take a Miller function $f_v$ of divisor $p[v]-p[O]$ and put
$$
     u_v=f_v(3v)/f_v(2v),\qquad T_v=2[2v]-[v]-[3v].
$$
Constants cancel and $u_{-v}=u_v$ by inversion, so $u_v\in M$. The symmetric-square description of the lattice gives $pT_v\in J_0$. In fact
$$
                            u_v=\mathcal Y(pT_v)\pmod{\mu(M)}.        \tag{3}
$$
The archimedean logs agree by the identity $\log|f_v(z)|=p(\ell(z-v)-\ell(z))+\text{constant}$ of [the odd regulator theorem, §3](R2119-all-odd-angular-regulators-and-their-exact-order-class-number-factors.md). At a potentially good place after taking good reduction, the divisor on the smooth proper model has the indicated horizontal components and a multiple of the fibre. The vertical terms cancel. Away from $p$ the torsion sections are disjoint. At $p$ all nonzero $p$-torsion points have the same formal valuation by §1 of the coordinate unit theorem; hence the intersection contributions of the sections $2v,3v$ with $v,O$ cancel as well.

At a pole use the Tate theta function and normalization of [the first weighted calculation, §1](R2119-depth-weighted-reflected-ideal-classes-at-every-true-pole.md). If $r$ is the exponent of $v$ and $x$ that of an evaluating label, taken in $[0,p-1]$, the valuation of the Miller function up to an additive constant independent of $x$ is
$$
        e_q(-rx+p\min(0,x-r))
            =\frac{p^2 e_q}2\big(\mathcal B(x-r)-\mathcal B(x)\big)
                   +\text{constant},
        \qquad \mathcal B(x)=B_2(\{x/p\}).
$$
This follows by expanding the two quadratic polynomials on either side of $x=r$. Subtract the values at $3v$ and $2v$ in the indicated order. It gives exactly the divisor operator applied to $pT_v$. This proves (3) by the root-of-unity criterion.

In the three components $j=2,p+1,2p$, the projection of $J_0\otimes\mathcal O$ has index ideal $(p)$ inside the corresponding regular line. At $v=1$ the projection of $T_v$ has coefficient $2\cdot2^j-1-3^j\equiv-2\bmod p$. Therefore $pT_1$ generates on each component, and (3) realizes its image. On the middle component $c$ fixes the projection of $pT_1$, since it fixes the label $1$ and stabilizes that idempotent. It acts by $-1$ on $\mu_p$ by the determinant of field conjugation. The two outer weights are different from the weight of $\mu_p$ already on $C$. Thus on these three components, with the positive sign on the middle one, quotienting by roots of unity does not change the mod-$p$ Kummer calculation. Equivalently the middle weight here is $\omega\epsilon_K$ over $\mathbf Q$: the involution fixing $\mu_p$ and negating $K$ differs from $c$ by a Cartan element of determinant $-1$.

## 2. Three Kummer directions

Let $H=\mathbf Q(E[p])$. The full residual normalizer gives $[H:M]=2$. Over $G_H$ write $\rho(g)=1+pX(g)\bmod p^2$. By [the Miller pairing calculation](R2119-the-first-wild-field-of-an-integral-source-is-the-reflected-unit-line.md), the $p$-Kummer character of $u_v$ is
$$
                          \det(X(g)v,v)
$$
in a fixed Weil pairing basis, up to a common sign. Work after extending the residue field to $\mathbf F_{p^2}$. The equivariant map from formal labels therefore factors through $v\mapsto v\otimes v$ on the symmetric square. The three quadratic coordinates in the split Cartan basis are $v^2,v\bar v,\bar v^2$, of the three weights displayed above. For a matrix $X$ the corresponding coefficients of the determinant polynomial are, up to a common nonzero factor and signs, its two off-diagonal entries and its diagonal difference. Restriction of Kummer classes to $H$ is injective by the degree two, and an $S$-unit that is a $p$th power in $M$ has an $S$-unit root. The coefficient of $[1]$ on every symmetric-square character under the map $v\mapsto v\otimes v$ is nonzero, since all three monomials at $1$ are one. We can therefore test the projections of $u_1$ by the three matrix coordinates just described.

The diagonal difference does occur: the first wild diagonal is surjective on the norm-one principal units at $p$ by [the doubled comparison](R2118-a-doubled-character-and-the-exact-shallow-pole-conductor.md), and $[H:K]$ is prime to $p$. The two outside coordinates occur together by conjugation. They vanish exactly when the representation admits a normalizer lifting modulo $p^2$. To see the converse to the immediate implication, suppose the kernel over $H$ is contained in the first Cartan congruence linearly (that is, the two-dimensional subspace of diagonal matrices after scalar extension). Choose the standard lifted normalizer and a multiplicative section of its residue group by Teichmüller lifts and conjugation. Comparing the actual matrices against this section on the left gives a cocycle into $M_2(\mathbf F_p)$ with conjugation action: write each as $(1+pX)$ times the section. Modulo the Cartan subspace the cocycle factors through the residue image by our assumption. Its cohomology vanishes by averaging, since that image has order prime to $p$. A basis change by $1+pY$ removes this projected cocycle, putting every matrix in the lifted normalizer. Conversely the full residual normalizer determines its Cartan uniquely (its rotation subgroup is the unique cyclic subgroup of order $p+1$ projectively). A lifted normalizer thus gives the two zero entries in the kernel over $H$, independently of the lifting basis. This proves (1) and the primitivity assertion at the middle weight.

For integral invariants the $\mathcal O$-rank on each nontrivial character of the units is one by the regular complex-place action of $C$ and Dirichlet. In the index calculation at $p$, all subgroups of $C$ have order prime to $p$, so the fixed-subgroup assertion (8) of the coordinate unit theorem identifies the lower indices with lengths on the corresponding characters. Möbius inversion selects exactly the order-$N$ characters. The two outside weights have order $N$ and each contributes at least one to this length when $h\ge2$. Unramified scalar extension to $\mathcal O$ preserves the original length over the respective discrete valuation rings. This proves the assertion on $i_N^*$.

## 3. The divided ideal

In the two outside components the divisor of the projected generator (3) is a unit multiple of the projection of $\mathfrak B$. Indeed $p\Theta$ is a unit on either component by §4 of the full pole ideal theorem and $T_1$ has unit coefficient there. If $h\ge2$, the Tate depth criterion gives $p\mid e_q$ at every pole. By (1) the projected generator is a $p$-multiple of a completed $S$-unit modulo torsion. Divide its divisor by $p$ and use the unit coefficient just computed. This proves (2). When the exponents are integral and the class after division is nonzero, the identical divisor calculation shows that the projected generator cannot be a $p$-multiple. It represents an actual outside Kummer direction by §2.
