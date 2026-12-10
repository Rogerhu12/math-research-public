# Every large-order principal type is active on the original marking

**Proved.** There is an absolute $d_0$ with the following property. Let $p>37$ be an actual nonsplit-normalizer prime of a non-CM $E/\mathbf Q$, with quadratic quotient $\varepsilon$. For **every** character $\alpha$ of $\mathbf F_p^\times$ of order $d>d_0$, put $j=0,1$ according as $\alpha(-1)=+1,-1$. The following assertions hold; the eigenform in each assertion can depend on the choice of representation.

1. Some normalized weight-two eigenform $g$ of exact level $p^2$, trivial character and principal-series inertia pair $\{\alpha,\alpha^{-1}\}$ satisfies $\operatorname{rank} A_g^{\varepsilon^j}(\mathbf Q)>0$.
2. Use the actual three-dimensional representation $R_0$ on three-neighbor differences when $J=j(E)$ is not a cube, or the four-neighbor pair differences when the mod-four image is full, as in [the octahedral rank theorem](R2119-many-positive-sign-octahedral-zeros-from-original-three-or-four-isogenies.md). Put $R=R_0\varepsilon^j$ and $\chi=\det R$. For **each** applicable choice there is a $g$ of that same prescribed type with
$$
 \operatorname{Hom}_{G_{\mathbf Q}}(R,A_g(\overline{\mathbf Q})\otimes\mathbf Q)\ne0,
 \qquad L(g\otimes\chi,1)L(g\otimes R,1)=0.
$$
Both signs are positive, including when the original low marking ramifies at $p$.

There is no pole or height hypothesis. Compare [R1933 §6](R1933-original-octahedral-rank-bridge-and-forced-zero.md): in its nonintegral ranges it reaches all systems in many detected types. The result here specifies every high-order type, but initially only one system in each. It also treats the integral case. The argument is a sparse projection on the automorphic split torus of order $p-1$, not the projection on the original nonsplit rotation group of order $p+1$.

## A rational marking module on the two components

Use the full arithmetic level-$p$ modular curve modulo scalar basis changes, denoted by $Z$. The group $G=\mathrm{PGL}_2(\mathbf F_p)$ acts over $\mathbf Q$ by changes of marking (use the inverse of the right action for a left action). Over $\overline{\mathbf Q}$ there are two components, indexed by Weil pairing modulo squares. Each is $X(p)$, since on one specified pairing the remaining scalars are the two signs. An element switches components exactly when its determinant is nonsquare. Each component has complex gonality at least
$$
                (7/800)\,p(p^2-1)/2                              \tag{2}
$$
by [Abramovich (1996), Theorem 0.1](https://arxiv.org/pdf/alg-geom/9609012). Use the degree-zero Picard variety component by component, with its rational descent. Full prime-to-level Hecke correspondences transport the marking and commute with $G$. Duality in the Hecke correspondence has trivial scalar correction on $Z$.

Let $C\subset G$ be the actual projective nonsplit Cartan, $N$ its normalizer, and $\epsilon_N:N\to\{\pm1\}$ its sign. For the first assertion use a lift $P$ of the original point with this marking. For the second use a basic difference of the two degree-$a$ neighbors from the octahedral rank theorem ($a=3,4$), both transported from that same $P$. Denote either of these input divisors by $D$, and define
$$
                 v_j=\sum_{n\in N}\epsilon_N(n)^j\, n D .
$$

The first signed sum has arithmetic character $\varepsilon^j$; in the second case the construction on all differences gives an equivariant map from $R_0\varepsilon^j$. Indeed a Galois element acts on the original full marking by some member of $N$ with the indicated sign and transports each kernel to its conjugate. Changes of marking commute with the transport. In particular arbitrary rational group-ring operators on the left preserve this Galois equivariance; they need not commute with $N$.

Take the affine Borel $B=U\rtimes\langle t\rangle$ with $U$ the translations and $t$ a dilation by a primitive element of $\mathbf F_p^\times$. Write $M=p-1$, $m=M/2$, $e_U=\sum_{u\in U}u$ and $v=e_Uv_j$. The intersection $B\cap N$ is of order two: $C$ acts simply transitively on the projective line, so the stabilizer of infinity in $N$ consists of identity and an outer involution. The latter has slope $-1$ since a nonidentity translation has order $p$. Thus
$$
                    t^m v=(-1)^j v,
$$
and $v,tv,\ldots,t^{m-1}v$ have pairwise disjoint support. Indeed the sets $t^i U N$ can meet only when the slopes differ by sign; within each the product $U\times N$ is injective. These group calculations apply to the actual marked divisors: the geometric automorphism group at each target is scalar and distinct cyclic isogeny kernels give distinct invariants, by non-CM primitivity. In particular $v$ has all the cyclic eigenvalues satisfying $\lambda^m=(-1)^j$ on the divisor level.

## Removing torsion without choosing a prime of the denominator

Apply the integral operator
$$
 A_d=\prod_{\substack{s\mid d\\s\ \mathrm{prime}}}
       (1-t^{d/s})\sum_{i=0}^{M/d-1}t^{di},\qquad Z_d=A_d v .
$$
On a cyclic eigenvector the sum requires order dividing $d$, and the product removes precisely the proper divisors. The order $d$ occurs on $v$ by the choice of $j$. In particular $Z_d\ne0$ as a divisor. The component degree vector of $Z_d$ is zero since $t$ acts on the two degrees through order two and $d>2$. Counting absolute multiplicities gives
$$
               \|Z_d\|_1\le 4(p+1)p M\,2^{\omega(d)}/d .
$$

The divisors in question are defined over the compositum of the original quadratic field, the field of the small kernels (degree at most 48), and the quadratic component field. Its degree is at most 192, even though the full marking itself may have much larger degree. Fix $r=211$ and require $d_0>211$. The compactified prime-level moduli curve has good reduction at $r$; we work on the two smooth components over their field of definition. For a place of the compositum above $r$ let $h\le192$ be its residue degree. Torsion injects under reduction since $e\le192<r-1$. Write
$$
 B_0=2,\quad B_1=X,\quad B_i=XB_{i-1}-r B_{i-2},
 \qquad F_h=B_h-1-r^h .
$$
The Eichler–Shimura congruence for the full prime-to-level correspondence on the special fibre gives Frobenius plus its dual, as in the [cyclic Hecke argument](R2119-nearly-linear-hecke-rank-in-every-actual-quadratic-orientation-at-once.md). Here even if Frobenius switches the components the formula holds on their product: the two ordinary branches are quotient by the connected subgroup and the transpose branch with scalar correction $r$, trivial on scalar orbits. Closure gives the correspondence on the smooth compactification, and on the Picard varieties the product of the two endomorphisms is multiplication by $r$. Thus $B_h(T_r)$ acts as $1+r^h$ on the reduced rational points over the residue field. If $[Z_d]$ were torsion, $F_h(T_r)Z_d$ would be principal on each component.

This last divisor is nonzero. Its terms at maximal $r$-distance come only from $T_r^h$, with leading coefficient one. They are the cyclic targets of degree $a r^h$ from $E$ (use $a=1$ in the first case), each reached once for its initial kernel. Different paths to the same cyclic kernel would give different order filtrations of its $r$-primary part. Noncyclic paths reduce to lower primitive degree, and the uniqueness up to sign of a primitive homomorphism to a given target excludes collisions between different primitive kernels. Markings over the same initial kernel stay distinct since transport is invertible on $p$-torsion. On the other hand its total absolute multiplicity is bounded by
$$
 C\,4p(p^2-1)\frac{2^{\omega(d)}}d,\qquad
 C=\max_{1\le h\le192}\sum_i|[X^i]F_h|(r+1)^i .
$$
This is below (2) for all sufficiently large $d$, since $2^{\omega(d)}\ll\sqrt d$ by separating 2 and 3. A nonzero principal component would contradict (2). Hence $[Z_d]$ is nontorsion.

## From rational nonvanishing to the specified individual character

The cyclic span of $[Z_d]$ over $\mathbf Q$ modulo torsion is nonzero and annihilated by the irreducible polynomial $\Phi_d$. It has every primitive $d$-th eigenvalue over $\mathbf C$. Also $U$ fixes it since $t$ normalizes $U$. On the corresponding complex eigenspace we have the character $\alpha(a/b)$ of upper triangular matrices with diagonal $(a,b)$, choosing its inverse instead if the marking convention is reversed. The induced representation from this character is irreducible: the two Bruhat cells give just the identity intertwiner, since inversion does not fix $\alpha$. All operations commute with arithmetic Galois action. For the neighbor assertion apply this calculation to the map on $R$, evaluating it on the chosen difference; the resulting map on $R$ is nonzero.

To spell out why the resulting factor is an **arithmetic** $A_g$, let $T=\langle t\rangle$. The induced representation has a $T$-fixed line: on the projective line there is one free $T$-orbit and two fixed letters with nontrivial stabilizer characters. Consequently some translate followed by $T$-averaging preserves a nonzero image. On the modular curve this operation is push to the curve of ordered pairs of distinct lines followed by pullback (with a rational normalization). The quotient is $X_0(p^2)$ over $\mathbf Q$: an ordered pair gives a chain from the first quotient, by the dual isogeny back to the marked curve, then forward to the second quotient. The composition is cyclic because the lines are distinct. Conversely take the middle curve of the cyclic chain with the two indicated lines. This realizes prime-to-$p$ Hecke equivariance, and is valid on the arithmetic curve since the determinant of the split torus covers both square classes.

Here are details on identifying the Hecke type of this push. Restrict to a simultaneous eigenvalue of the away-from-$p$ Hecke algebra on the projected module. This spectrum can be read on holomorphic differentials: rational endomorphisms of abelian varieties in characteristic zero act faithfully on rational homology, the prime-to-level operators here are self-adjoint, and the finite group acts by a semisimple algebra commuting with them. More explicitly the central idempotent of the indicated finite-group representation and the simultaneous Hecke projector may be formed over a number field and multiplied. If this product acts nontrivially on the point module it is nonzero as an endomorphism with those coefficients. In the complexified rational homology it therefore occurs on the holomorphic or antiholomorphic part, by faithfulness on rational homology. These alternatives agree for our purpose since the Hecke eigenvalues are real and the induced representation is self-dual.

On the adelic weight-two space this is a vector transforming at $p$ by $\alpha(a/b)$ under $K_0(p)$, with spherical vectors at all other finite primes. The central character is trivial by the scalar quotient. Twist by the character with local restriction $\alpha^{-1}$ on the determinant; the new vector transforms by $\alpha^{-2}(b)$, so is $K_1(p)$-fixed with central character of exact conductor $p$. The conductor exponent is one. It follows that the local representation is a principal series with one unramified character and one restricting to $\alpha^{-2}$: supercuspidals have exponent at least two, and a twist of Steinberg of exponent one has unramified central character. Undoing the twist gives precisely the required type and conductor exponent two. Equivalently one can reverse all characters if passing to the dual. The complete arithmetic space enters this argument: restricting changes of basis in advance to determinant squares could lose the distinction between two twists.
For the local facts see R. Schmidt, [*Some remarks on local newforms for GL(2)* (2002), Theorem 1.1.2 and the conductor table in §1](https://math.ou.edu/~rschmidt/papers/gl2.pdf). The adelic description here is just the double quotient for modular curves: functions of weight two on the upper half-plane times the finite adeles with right scalar-level invariance give differentials on the components indexed by determinant classes, and right translation gives the finite marking action. In particular the away Hecke eigenvalues used on the arithmetic quotient have no additional determinant twist.

By the newform decomposition of $J_0(p^2)$ over $\mathbf Q$ and multiplicity one, this eigenvalue belongs to the rational isogeny factor of such a $g$. Its rational isotypic projection on the point map is nonzero: otherwise its projection at the chosen complex eigenvalue would vanish as well. Thus a nonzero rational Galois map into $A_g(\overline{\mathbf Q})\otimes\mathbf Q$ exists, without requiring an individual complex projector to be defined integrally. In the first case this means positive rank on the indicated twist.

## The product implication

We give the specialization of [R1933 §6.4](R1933-original-octahedral-rank-bridge-and-forced-zero.md). The two representations $R_0$ have determinant $\chi_{-3}$ or $\chi_{-4}$, respectively, and $R_0\det R_0$ is the determinant-one octahedral representation with nonidentity complex conjugation, by the octahedral rank theorem. Thus $R\chi=R_0\det R_0$, and $\chi(c)=-\alpha(-1)$ because $\varepsilon(c)=-1$. For an orthogonal Artin representation $V$ the local parameters of $g$ are reciprocal principal series at every finite place, so its global twist sign is
$$
             [-\alpha(-1)]^{\dim V}\det V(c).
$$
This gives $+1$ for both $V=\chi,R$. For the sum the finite local signs are all positive, by the local dual-pair formula and the determinant-one condition in rank four.

Take the odd solvable weight-one spin $\vartheta$ of $R\chi$ and the same twist $\xi$ of $g$ down to conductor $p$. The triple
$$
          (g\xi,\ \vartheta\xi^{-1},\ \vartheta^\vee\chi)
$$
has trivial product of central characters and squarefree common conductor dividing $p$, and its tensor is the original representation of $g$ tensored with $\chi\oplus R$. The form $g$ is non-CM: a CM quadratic field for this level would be ramified at $p$, and a reducible induction there would have ratio of order at most two, whereas $d>211$. Thus all the hypotheses used in R1933 §6.4 for the Bertolini–Seveso–Venerucci strict localization implication hold here too: the projective spin group is $S_4$ without quadratic self-twist, and projective order three Frobenius at a good auxiliary prime with nonzero weight-two trace gives the same distinguished weight-one stabilizations and a weight-two ordinary coefficient place. The implication in that section, using [R2113 §4 and its strict Selmer supplement](R2113-unconditional-real-toral-spanning-and-every-original-two-neighbor-central-zero.md), excludes a nonzero $R$-map if both central values are nonzero. This completes assertion 2.

One does not get to prescribe $g$ within its inertia type by this argument. A nonvanishing result on an unspecified different $g$ of that type does not contradict the conclusion, and the two neighbor spaces were never assumed to have a common active Hecke factor.
