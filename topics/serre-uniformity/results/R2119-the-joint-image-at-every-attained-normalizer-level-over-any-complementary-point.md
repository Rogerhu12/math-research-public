# The joint image at every attained normalizer level over a complementary point

**Proved.** Suppose $E/\mathbf Q$ is non-CM and has one sufficiently large nonsurjective prime, as in [the simultaneous transitivity theorem](R2119-simultaneous-transitivity-on-all-primitive-torsion-with-one-large-exceptional-prime.md). Put $A=\mathbf Q^{\rm ab}$. The following statements do not assume integrality.

Choose distinct primes $s$ and exponents $a_s\ge1$ at which the actual image is contained in the normalizer
$$
           N_s=C_s\rtimes\langle\sigma_s\rangle,\qquad
           C_s=(\mathcal O_{s^2}/s^{a_s})^\times ,
$$
where $\mathcal O_{s^2}$ is the ring of integers of the unramified quadratic extension of $\mathbf Q_s$ and $\sigma_s$ is its conjugation. Use any such choice of containing groups. Include small odd primes and even $2^{a_2}$ with $a_2\ge2$ if attained. At modulus two alone require complex conjugation to act nontrivially. Write $U_s=\ker(\operatorname{Norm}:C_s\to(\mathbf Z/s^{a_s})^\times)$, $\varepsilon_s$ for the outer sign and $\delta_s$ for the determinant.

For a point $R$ of any order coprime to the chosen primes,
$$
 \operatorname{Gal}\big(A(R,E[s^{a_s}]:s)/A(R)\big)=\prod_s U_s.   \tag{1}
$$
Over $\mathbf Q(R)$ the image is the full inverse image of the joint values of $(\delta_s,\varepsilon_s)_s$ on $G_{\mathbf Q(R)}$. In particular the rational image on a single indicated level is the entire $N_s$, and *all* joint restrictions at these levels over $\mathbf Q$ come from the indicated abelian characters.

For arbitrary points $P_s$ of exact orders $s^{a_s}$, the maximal abelian subfield over $\mathbf Q$ of their joint point field is the compositum of the fields cut out by the individual characters
$$
                         \nu_s=\delta_s\varepsilon_s
                            \pmod {s^{a_s}}.                         \tag{2}
$$
These are real fields of degrees $\varphi(s^{a_s})$, jointly linearly disjoint with one another and with the complementary point field $\mathbf Q(R)$. Their compositum has Galois group the full product of the indicated unit groups.

## Proof

First take a finite set. Fix complex conjugation $c$. The positive eigenspace on the period lattice contains a primitive integral vector, hence gives a point of each order fixed by $c$. Use such a $P_s$ as a generator of the free rank-one module over the unramified quadratic ring modulo $s^{a_s}$. This is possible because a primitive element is a unit. A Cartan element fixing it would be the identity, whereas $c$ is nonidentity by determinant or the hypothesis at modulus two. Thus $c$ acts as $\sigma_s$ in this basis. Take $R$ also fixed by $c$ initially.

Given any tuple $u_s\in C_s$, simultaneous transitivity supplies $g\in G_\mathbf Q$ fixing $R$ and sending all $P_s$ to $u_s P_s$. This follows by taking the sum of the coprime-order points and recovering its components by CRT. At each place $g$ acts as $u_s$ followed on the right by either the identity or $\sigma_s$. Therefore
$$
       cgc^{-1}g^{-1}\bigm|_{E[s^{a_s}]}
                       =\sigma_s(u_s)/u_s .
$$
This commutator fixes $A(R)$. The map on the right has image $U_s$, since its kernel is the base units and the norm is onto. The latter follows from the finite-field norm and lifting successively by the surjectivity of residue trace, also in characteristic two. Conversely the determinant and outer sign are abelian characters and their simultaneous kernel in $N_s$ is $U_s$. This proves (1). Any other complementary point is a conjugate by transitivity, and the product of the $U_s$ is normal. The inverse-image assertion follows by the same kernel calculation. At a single level transitivity together with the stabilizing reflection shows that the image has order at least $2|C_s|$, as required.

For (2), take the chosen reference vectors first. The norm of the multiplier of each such vector is $\nu_s(g)$ since conjugation has determinant $-1$. The $U_s$ act regularly on the fibres of this norm map, and by (1) the orbits over $A$ are exactly its joint fibres. Equivalently the image of the joint point stabilizer in the abelianized Galois group is precisely the kernel of the tuple $(\nu_s)_s$, since a tuple of norm-one displacements can be corrected by an element fixing $A$. This identifies the abelian intersection. The characters kill $c$, take all joint values even when $R$ is fixed, and the full point degrees multiply by simultaneous transitivity. Thus the disjointness assertions follow. Changing the vectors by conjugation changes none of these abelian fields. Compactness or passage to unions gives the corresponding infinite assertions for compatible choices.

## Full large towers

For any set $S$ of primes $s>37$, put $P_s^\infty=\operatorname{Gal}(A(E[s^\infty])/A)$. Under the very same single-large-exception hypothesis one also has
$$
       \operatorname{Gal}\big(A(R,E[s^\infty]:s\in S)/A(R)\big)
                              =\prod_{s\in S}P_s^\infty             \tag{3}
$$
for every complementary point, or one compatible point direction at every complementary prime. Indeed §§2–3 of [the integral large-tower theorem](R2119-joint-independence-above-any-complementary-primitive-point-and-the-abelian-closure.md) use the integral-height assumption only to supply simultaneous transitivity in §1. That input is now available at every denominator. More explicitly, after the independent inertia commutators at exceptional $s>37$, any quotient left on that factor has only primes $2,3,s$ with pro-$s$ residual kernel. The Sylow argument there kills that kernel and (1) supplies the whole residual product. Full-image factors are independently special linear. Fixing a point supported at primes at most 37 cannot remove a pro-$s$ kernel since $s$ does not divide any of their finite group orders, and (1) again supplies the residual rotations. The other large complementary primes can be treated by adjoining their entire towers first, as in that theorem.

Equation (3) does not replace a point direction at a small prime by its entire two-dimensional Tate module.
