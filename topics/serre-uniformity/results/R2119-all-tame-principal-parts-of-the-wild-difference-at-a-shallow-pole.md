# The first tame layer at a shallow conductor prime

Use $Y,D=D_y,s,M',M_0$ and $h_K>1$ from [the wild torsion vanishing theorem](R2119-the-vanishing-of-the-last-wild-torsion-class-by-inertia-at-the-cusps.md) and [the division test](R2119-a-full-level-division-test-with-the-actual-shallow-euler-factors.md), at $n=1,k=2$. Let $q\mid C$ and put
$$
 c=C/q,\qquad L=q-\chi_K(q)=p\ell,\qquad
 H'=H_{cp^2},\qquad H=H_{Cp^2},\qquad r=[H':M_0]=t/\ell.
$$
Choose a compatible ascending parent $y_0$ of $y$ at conductor $c$, with the $p^2$ frame transported across the isogeny. Work over the completion $W$ of the strict unramified integers at $q$, with residue field $k=\overline{\mathbf F}_q$. Write $\mathscr Y$ for the smooth model over $W$ and $Y_k$ for its special fibre. One can use the projective component and its quotient by $U$ over this base. The interior CM curves have no extra generic units. Here $p>37$ and $q\equiv\pm1\bmod p$ imply $q\ge2p-1$ by primality. Even at a special elliptic invariant the full level-$p$ component has no residual stabilizer, since $p>3$ and any automorphism acting trivially on the projective component's frame at a fixed point is scalar. Thus the quotient by $U$ preserves the local fine deformation ring.

For each of the $r$ parents indexed by $\operatorname{Gal}(H'/M_0)$, let $P_i$ be the common reduction on $Y_k$ of all its descending $q$-children. There are integral local parameters $z_i$ centered on the corresponding residue disks and numbers $b_i\in\mu_L(W)$ with the following property. Set $\varpi^L=q$. Within this parent, the descendants selected by $D$ have parameters
$$
                        z_i=\varpi b_i\mu_\ell .
$$
One common change of the $p$-coset gives the descendants selected by $sD$. The choices below include an embedding at $q$ and a labeling by $\varpi$. Each parameter and its accompanying coset may be multiplied by the same $L$th root of unity.

**Theorem (proved).** If $(s-1)D$ is principal in characteristic zero, then for every $1\le j<p$ there is a rational function on $Y_k$ with precisely the following prescribed polar parts and no others, with terms at any coinciding reductions added as principal parts:
$$
                     \sum_i b_i^{j\ell} z_i^{-j\ell}\quad
                    \text{at the respective }P_i.                   \tag{1}
$$
Here the parameters and roots in (1) are reduced modulo $q$. Equivalently for every regular differential $\omega$ on $Y_k$,
$$
            \sum_i b_i^{j\ell}
                  [z_i^{j\ell-1}](\omega/dz_i)=0 .                  \tag{2}
$$
The $P_i$ are distinct in the split case, and also in the inert case if $q>D_K c^2$, where $-D_K$ is the field discriminant. In either distinct case (1) at $j=1$ gives a nonconstant function of degree $r\ell=t$ on the special fibre. These are simultaneous finite characteristic tests on the upper curve. They retain the local order-$p$ direction lost on passing to the lower Jacobian. In particular the construction in [the arbitrary division theorem](R2119-arbitrary-division-at-one-shallow-prime-with-the-required-wild-field.md) does not by itself establish (1). They need not be sufficient for principality.

## 1. Parents and the local parameter

The ring class exact sequence identifies $\operatorname{Gal}(H/H')$ with the cyclic local unit quotient of order $L$ at $q$. It acts simply transitively on the descending lines from any of the parents, since their conductor-$q$ children have a unique ascending parent, including the transported frame. The extension $H'/K$ is unramified at $q$, whereas inertia there maps in $M'/K$ to the full group of order $p$. Hence $H'\cap M'=M_0$. Restriction from $\operatorname{Gal}(H/M')$ to $\operatorname{Gal}(H'/M_0)$ is surjective with kernel the subgroup of order $\ell$ of this local unit group. The extension over the strict unramified base is totally tamely ramified of degree $L$. Thus we may use the same $W[\varpi]$ and the same generator $\varpi\mapsto\xi\varpi$, $\xi\in\mu_L$ primitive, for all parents. A power inducing $\sigma$ changes the chosen coset by a fixed element of $\mu_L/\mu_\ell$ of order $p$.

For split $q$ the CM parent has ordinary good reduction and is its canonical lift, since its local CM order at $q$ is maximal. Choose multiplicative Serre–Tate coordinates (N. Katz, *Serre–Tate local moduli*, 1981, §2, including the lifting criterion for homomorphisms). The $q-1$ descending lines are the graphs with both coordinates nonzero for the two canonical factors of $q$-torsion. Their reductions as subgroup schemes give the same étale quotient. The target deformation parameters on the quotient are the primitive $q$th roots of unity. More explicitly, the map on the étale Tate module is multiplication by $q$ up to a unit, while the dual map on the dual étale Tate module is a unit. The Serre–Tate lifting criterion makes the $q$th power of the target parameter one. The canonical target corresponds to the horizontal line, with the other $q-1$ values distinct by the classification of the extensions of the étale group by the connected group, or by the unique ascending isogeny. Thus $T-1$ is a uniformizer on this totally ramified tube.

For inert $q$ the reduction is supersingular, so the common quotient is the relative Frobenius quotient. Use the Deligne–Rapoport semistable chart (P. Deligne and M. Rapoport, *Les schémas de modules de courbes elliptiques*, 1973, Chapter VI, structure in characteristic $q$) at the supersingular $q$-isogeny with auxiliary fine prime-to-$q$ frame. Its ring is $W[[x,y]]/(xy-q)$, and its two degeneracy maps on the respective special branches are the Frobenius graph and the reverse graph. If $t,t'$ are parameters on the source and target with $t=0$ the chosen unramified CM parent, their images are independent tangent parameters, one separable on each component. Consequently after setting $t=0$ the ring is a regular local ring with uniformizer $t'$. Its length modulo $q$ is $1+q$ by the two branch orders. Thus $t'$ is a uniformizer on the target tube of degree $q+1$. This calculation is unchanged by the étale choice of the prime-to-$q$ marking and passage to the indicated component.

In either case let $z'$ denote the target uniformizer. It generates the relative integer ring, so write $q=(z')^L U(z')$ there for some unit power series over $W$. Take an $L$th root of the unit power series and put $z=z'U(z')^{1/L}$ in the target disk. This gives exactly the asserted coordinates. In the split case through degree $<q-1$ one may equivalently use a scaled truncated logarithmic Serre–Tate coordinate. Indeed $\zeta_q^a-1$ under the formal truncated logarithm becomes $a$ times the logarithmic parameter modulo degree $q-1$ under the tame action. In $W[\varpi]/q$ the eigenspace for a faithful linear character matching the tangent action is the span of $\varpi$. This determines the two coordinates up to the same scaling through those degrees.

## 2. The exact obstruction in the truncated local ring

The divisors are defined over the degree-$p$ field with integer ring $W[\varpi_0]$, $\varpi_0=\varpi^\ell$, since they are fixed by the order-$\ell$ subgroup of local inertia. The principal divisor admits a defining function over this local field, for instance by Hilbert 90. Multiply by a constant to give it no vertical divisor and value 1 on the special fibre. This is possible because the special fibre is smooth and geometrically connected, and the divisors of zeros and poles reduce to the same divisor. Equivalently normalize at any disjoint unramified section. Work modulo $q=\varpi_0^p$ on the open complement of the centers. The integral model there is now the constant thickening over $k[\varpi_0]/(\varpi_0^p)$, and the function is $1\bmod\varpi_0$. Take its logarithm through degree $p-1$ in $\varpi_0$. Both this and the inverse exponential are valid since $p<q$. Each coefficient is a regular function off the centers.

At each center factor out the target zero and pole factors. Their local quotient for parent $i$ is
$$
          \frac{z_i^\ell-\varpi^\ell b_i^\ell\xi^{a\ell}}
               {z_i^\ell-\varpi^\ell b_i^\ell},
$$
where $\xi^a$ is the common inertia multiplier for $sD$. The residual factor after multiplying over the parents at this center is an integral formal unit reducing to one. In the punctured local ring the coefficient of $\varpi_0^j$ in the logarithm of the displayed quotient is
$$
                   \frac{1-\xi^{aj\ell}}{j}\,
                        b_i^{j\ell} z_i^{-j\ell}.
$$
The common scalar is nonzero for all the stated indices. Taking these coefficients proves (1). The residue pairing for the principal parts sequence is perfect by Serre duality, which proves equivalence to (2).

Conversely (1) for every $j$ is exactly the vanishing of the divisor class on the entire constant thickening modulo $q$ of this degree-$p$ field. To see this, subtract the global rational functions just specified, times their common scalars and powers of $\varpi_0$, from the local logarithms. The remaining terms are regular on each disk. The truncated exponential then trivializes the line bundle by gluing the complement and the disks. This is equivalently the principal-parts description of $H^1(Y_k,\mathcal O)$ for the logarithm of the group of units congruent to one on this thickening.

## 3. Distinct centers

In the ordinary case the quotient by the common étale subgroup is inverse Frobenius on geometric marked curves, up to a central scalar on the frame. Equal centers therefore give the same marked parent reduction. The canonical lift and the prime-to-$q$ markings are unique on that reduction, so the parents coincide.

In the supersingular case Frobenius likewise gives a bijection on geometric marked curves. Two parent reductions identified on the underlying elliptic curve give embeddings of the order of discriminant $-\Delta=-D_K c^2$ in the same supersingular endomorphism ring. Write $\alpha,\beta$ for the two images of $\sqrt{-\Delta}$. The scalar $a=\operatorname{tr}(\alpha\beta)/2$ is integral and $a\equiv\Delta\pmod2$, by writing $\alpha,\beta$ as the same scalar modulo twice the order and using trace zero. If they do not commute, definiteness gives $|a|<\Delta$. The discriminant of the quaternion lattice on $1,\alpha,\beta,\alpha\beta$ is divisible by $q^2$, so $q\mid\Delta^2-a^2$ by its trace determinant. Equivalently reduce the trace pairing modulo $q$ on the maximal order using its quadratic residue field. Since $q$ is odd, a nonzero integer $\Delta\pm a$ of size less than $2\Delta$ must then be divisible by $2q$. This is impossible for $q>\Delta$.

If they commute the embeddings agree up to field conjugation. The local maximal unramified quadratic action on the height-two group has a unique deformation to characteristic zero with its given special action. Indeed it makes the formal group a height-one formal module over the unramified quadratic ring, with zero-dimensional Lubin–Tate deformation space, and the embedding on the tangent space lifts uniquely by étaleness. Conjugating the abstract labels does not change the order acting. By Serre–Tate and étaleness of the prime-to-$q$ frame the two marked parent lifts now coincide.

## 4. Exact series in characteristic zero

For a regular integral differential $\omega$ over $W$ set
$$
 L_m(\omega)=\sum_i b_i^{m\ell}
                   [z_i^{m\ell-1}](\omega/dz_i),\qquad m\ge1.
$$
There is also an exact criterion without truncation. The divisor $(s-1)D$ is principal if and only if for each $1\le j<p$ and all such $\omega$ one has
$$
                   \sum_{d\ge0}\frac{q^d}{j+pd}\, L_{j+pd}(\omega)=0.       \tag{3}
$$
In fact the divisor class is in the formal kernel over $W[\varpi_0]$, and the formal logarithm is injective since the absolute ramification index $p$ is less than $q-1$. Its pairing with $\omega$ is obtained by integrating from the parameter centers to the children in the two packets and subtracting, using the Abel map on each disk. Summing the $\ell$th roots kills every exponent except multiples $m\ell$ and replaces the integration denominator by $m$. The logarithm therefore pairs as
$$
 \sum_{j=1}^{p-1}(\xi^{aj\ell}-1)\varpi_0^j
       \sum_{d\ge0}\frac{q^d}{j+pd}L_{j+pd}(\omega).
$$
The series converge by integrality. The powers $\varpi_0^j$ are independent over the unramified field and all their prefactors are nonzero. This proves (3). In directly reducing (3) modulo $q$ one must take care when $q=2p-1$, $j=p-1$ and $d=1$, because then $j+pd=q$. The principal-parts proof of (2) is valid even then. In this case $\ell=2$ and the additional reduction $L_q(\omega)$ equals $L_1(\operatorname{Cartier}\omega)^q$ on the special fibre, by the coordinate formula for Cartier. Thus it is already controlled by (2) at $j=1$.

The cohomology classes in (1) are angular. If $sD=\sigma D$ and $\sigma(\varpi_0)=\alpha\varpi_0$ for $\alpha\in\mu_p$, the $j$th obstruction in $H^1(Y_k,\mathcal O)$ transforms under the pushforward action of $s$ by $\alpha^j$. Indeed $s$ is defined over the chosen unramified base and commutes with the action of inertia. The class of $sD-D$ on the truncated thickening is carried by $s$ to its $\sigma$-translate. The logarithmic coefficient of $\varpi_0^j$ is precisely (1) times a common nonzero scalar. By duality it consequently suffices in (2) to pair with the matching character of the pullback action of $s$ on differentials.
