# A uniform multiplicity bound at every supersingular prime of the free ratios

**Theorem (proved).** Keep the marked free ratios of the [half-power matching](R2119-a-half-power-matching-of-distinct-primes-on-the-free-theta-orbit-at-every-actual-curve.md). Let $q>7$ be a prime of potential good supersingular reduction, $q\ne p$, and suppose the geometric threefold at $q$ is a polarized product. Write $v_q(q)=1$ at any place above it. For any ordered pair of distinct nonzero binary labels,
$$
      |v_q(R_{a,b})|\le 32\left(1+2\left\lfloor\frac{\log(p/(2q))}{2\log q}\right\rfloor\right)       \tag{1}
$$
whenever the valuation is nonzero. In particular
$$
                |v_q(R_{a,b})|\log q\le 32\log(p/2).
$$
If $q^3>p/2$, the valuation belongs to $\{0,\pm16,\pm32\}$. Summing over the supersingular product primes above seven gives $O(p)$ for the absolute logarithmic mass, uniformly in the height of the original elliptic curve. The estimates use the sixteenth powers defining the free ratios.

## 1. An integral obstruction on an independent row

Assume at least one free ratio has nonzero valuation at this place. The [positive-sign exclusion](R2119-no-positive-sign-supersingular-product-supports-a-swapped-free-ratio.md) and the first part of the [corrected-row theorem](R2119-a-corrected-row-ratio-supported-on-complete-splitting-or-a-single-involution.md) show that the sign is inert and unramified here, the two-division action of Frobenius is a transposition $T$, and inertia acts trivially on $E[2]$. Thus $E$ acquires good reduction by at most a quadratic twist over $\mathbf Q_q$. Indeed the inertia action on the geometric good fibre is by automorphisms fixing zero, and such an automorphism acting trivially on the full two-torsion is $\pm1$ in characteristic greater than three. One can see this on the degree-two quotient to the projective line, where the induced automorphism fixes the four branch points and is trivial. Its action on all prime-to-$q$ torsion is therefore scalar $\pm1$ by specialization. Any nontrivial quadratic inertia character here is the restriction of the character of a ramified quadratic extension of $\mathbf Q_q$ since wild inertia has odd order and tame inertia is procyclic. After the common quadratic twist the Néron–Ogg–Shafarevich good reduction criterion applies (J.-P. Serre and J. Tate, *Good reduction of abelian varieties*, 1968, Theorem 1). The twist leaves the two-torsion labels and the theta valuations in a common primitive Hodge basis unchanged.

We can consequently use the Witt ring $W$ of an algebraic closure of $\mathbf F_q$ for the lift and all the prime-to-$q$ markings. The action on the binary labels is $G_0=ST$, with $S$ the swap. Choose a Frobenius-fixed elliptic projector indexed by $i$ and let $\nu_i$ be the valuation of the ideal of the formal chart retaining this factor separately. The generic indecomposability makes this positive and finite. Thus the special polarized projection lifts modulo $q^{\nu_i}$, possibly with a varying elliptic target. This is the marked formal product chart of [§3 of the supersingular bound](R2119-a-half-level-bound-at-every-supersingular-product-with-unequal-swapped-valuations.md).

Suppose its binary row $f_1,f_2$ after precomposition by $\pi$ is independent. Since the projector is fixed, $f_1^*f_2$ commutes with $\Pi$. The order $\mathcal O_\Pi$ is $\mathbf Z[\Pi]$ because $\Pi$ is nonscalar on two-torsion, so write
$$
           f_1^*f_2=l+k\Pi,\qquad k\ne0,\qquad \Pi^2=-q .
$$
If $S_i$ is the binary degree Gram matrix, the determinant estimate of the [supersingular product test](R2119-frobenius-fixed-projections-and-the-supersingular-product-test.md) gives
$$
                    q k^2=\det S_i<p/2.
$$
The lifted row and its adjoint lift $k\Pi=f_1^*f_2-[l]$ to an endomorphism of the original good elliptic curve over $W/(q^{\nu_i})$. By rigidity its square is $[-q k^2]$, since the same holds in the special fibre. Its differential is a scalar $t$ on a free line, so $t^2=-qk^2$ modulo $q^{\nu_i}$. The valuation of $qk^2$ is odd. Therefore
$$
         \nu_i\le 1+2v_q(k)
          \le D_q:=1+2\left\lfloor\frac{\log(p/(2q))}{2\log q}\right\rfloor .    \tag{2}
$$
In particular $D_q\log q\le\log(p/2)$. The argument only bounds the orders attached to independent rows.

## 2. Orders of the theta-nulls

Until the last step take valuations before raising the theta sections to the sixteenth power. In the case $1+2$ the unique elliptic projector is independent by the [positive-sign exclusion](R2119-no-positive-sign-supersingular-product-supports-a-swapped-free-ratio.md). All six vanishing even theta-nulls have order $\nu_1$ except possibly one of higher order by the [mixed normal derivative argument, §3](R2119-unequal-swapped-theta-valuations-on-ordinary-products.md). Such an exception would be fixed by $G_0$, impossible for a free mark since $G_0$ has nontrivial swap. Thus the absolute difference for the free pair is at most $D_q$.

For a triple take simultaneous normal coordinates $s_{ij}$ from the [two-theta-null ideal theorem](R2119-two-theta-nulls-generate-the-mixed-product-ideal-at-a-triple.md). Write $a_{ij}=v_q(s_{ij})$, allowing infinity, so
$$
    \nu_i=\min(a_{ij},a_{ik}) .
$$
Let $W_{ij}$ denote the block of three vanishing marks odd on elliptic planes $i,j$. Whenever Frobenius preserves this block, a free mark in it has the same order as its distinct Frobenius conjugate in the block. Frobenius cannot fix a free mark since it moves the position of the repeated label. Therefore the two-theta-null ideal gives its exact order
$$
       t_{ij}=\min(a_{ij},a_{ik}+a_{jk}),\qquad
       \max(\nu_i,\nu_j)\le t_{ij}\le\nu_i+\nu_j .               \tag{3}
$$
These elementary inequalities continue to hold if one $a_{ij}$ is infinite.

If Frobenius exchanges factors 2 and 3, the independent fixed row is 1. The two normal lines for its isolation are exchanged. Both blocks $W_{12},W_{13}$ have theta-null orders $\nu_1$ by the Frobenius normal-direction calculation. Equivalently $a_{12}=a_{13}=\nu_1$, since each coordinate represents its respective conormal line. Thus (3) bounds the free contribution in $W_{23}$ by $2\nu_1$. This proves the bound in this case.

If all three factors are fixed, at least two rows are independent. Indeed at least one is independent, and the three mixed elements $f_{i1}^*f_{i2}$ sum to the integer off-diagonal entry of $M$. Exactly one nonzero $\Pi$ coefficient is impossible. When all rows are independent (3) proves the assertion. Otherwise label the dependent one by 1. The free marks odd on the first plane are stable under swap by §1 of the supersingular bound, applied to the quadratic order of its dependent row. Thus either both compared marks belong to $W_{12}\cup W_{13}$ or neither does. In the former case their orders both lie in $[\nu_1,\nu_1+D_q]$ by (3), even if $\nu_1$ itself is very large. In the latter case only $W_{23}$ can contribute and the order is at most $2D_q$ by (3). This proves the absolute bound $2D_q$ before powering in all cases.

Multiplying by sixteen yields (1). For the sum only $q<p/2$ can occur, so the absolute mass is at most $32\pi(p/2)\log(p/2)=O(p)$ by the elementary prime count. Averaging over the places above a rational prime leaves the same bound, since the estimates hold at each place.


## 3. All places without complete splitting

For a rational prime $q$ write $d_v=[F_v:\mathbf Q_q]/[F:\mathbf Q]$ and normalize $v(q)=1$. At the remaining nonsplit ordinary product fibres the [ordinary formula](R2119-exact-ordinary-swapped-valuation-away-from-complete-splitting.md) gives $q<p$ and $|v(R_{a,b})|\log q\le16\log p$. Here and below nonsplit means not splitting completely in the entire bitangent field $F$. All indecomposable potential good fibres contributing to these free ratios split completely there, and all true poles contribute zero. It follows, uniformly in the original point and the profile, that
$$
   \sum_{\substack{q>7,\ q\ne p\\q\ {\rm nonsplit}}}
           \sum_{v\mid q}d_v\,|v(R_{a,b})|\log q\ll p .
$$
In fact each individual term before applying $d_v$ is at most $32\log p$ and is zero for $q>p$.
