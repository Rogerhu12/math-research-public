# R18 — Exact angular class-group order of a finite field cut out by two original points

Let $n=p^k$, $R=\mathbf Z/n$, outside a finite set of $p$ independent
of $k$. Use $a=137,b=219$, the actual strict normalized two-point
combination $x_k$ of R8, and either original $b$-point $Q_j$.
Choose ordinary integer representatives of its two coefficients
modulo $n$, giving $P_x\in E_a(\mathbf Q)$ with Kummer class $x_k$.
Fix the field
$$
 D=\mathbf Q(i,\sqrt{30003},E_a[n],E_b[n]),\qquad
 L=D(n^{-1}P_x,n^{-1}Q_j),\qquad G=\operatorname{Gal}(L/\mathbf Q).
$$
The field does not depend on the integer representatives or division
points. Let $M=T'_k$ denote the integral angular quotient of
$E_a[n]\otimes_R E_b[n]$ in R8, and let $\mathrm{Cl}_S(L)$ be the
ordinary ideal class group modulo the classes of all primes above
the finite places of $S=\{2,3,73,137,p,\infty\}$. Then
$$
 \boxed{\quad
   \#\operatorname{Hom}_{G}\bigl(\mathrm{Cl}_S(L),M\bigr)
          \ \operatorname{ord}(C_{j,k})=p^k .
       \quad}                                                     \tag{1}
$$
Homomorphisms are of additive abelian groups with the natural $G$
actions. In particular at precision one the actual compact cup is
nonzero exactly if this particular $S$-class group has no
$G$-equivariant angular quotient. The formula concerns the order
of the compact class, including its strict local marking; absolute
vanishing by itself would not give (1).

## The unique finite group cohomology line

Put $\Delta=\operatorname{Gal}(D/\mathbf Q)$ and
$P=\operatorname{Gal}(L/D)$. The two Kummer characters identify
$P=E_a[n]\oplus E_b[n]$ as a $\Delta$-module. Indeed the joint image
on the genuine original four point translations is the full fourfold
product over $D$, as in [R16](R16-canonical-mixed-commutator-and-the-original-genus-fields.md). One coefficient
of $P_x$ is a unit modulo $p$, and the $b$ point is one of the two
original basis entries. Taking these two indicated linear projections
therefore gives surjectivity. The finite Galois extensions $D,L$ are
unramified outside $S$, since $[n]$ is finite étale at good primes
away from $p$ and the points extend there by properness.

Write $b_G$ for the projected cup 2-cocycle of the two original
endpoint Kummers on $G$; its inflation is the cochain used by R8.
We claim
$$
             H^2(G,M)=R[b_G],\qquad \operatorname{ord}([b_G])=n.
             \tag{2}
$$
There is a central element of $\Delta$ acting by the same Gaussian
scalar $t$ on the two elliptic $n$-torsion modules, with $t-1$ and
$t^2-1$ units of $R$. Work over the fixed biquadratic twist and CM
field, unramified at all retained $p$. At split $p$ inertia at its
two CM places gives the independent ordinary Cartan coordinates;
at inert $p$ the full residual nonsplit Cartan contains all residue
scalars. Take a common residual scalar of order greater than two.
A lift in the CM Cartan fixing this biquadratic field, raised to a
sufficient $p$-power, is its Teichmüller scalar at level $n$:
the principal-unit kernel is a $p$-group, the lift of a residue
scalar of prime-to-$p$ order in the unramified Cartan is unique,
and raising the residue scalar to a $p$-power preserves it.
This automorphism is central since it acts as a scalar on both
torsion modules and trivially on the abelian fields explicitly
adjoined to $D$.

On $M$ it acts by $t^2$, and on
$H^1(P,M)=\operatorname{Hom}(P,M)$ by $t$. The usual central-element
cohomology lemma annihilates *all* cohomology of $\Delta$ with either
of these two coefficients: the action of a central group element on
group cohomology through its coefficient action is the identity,
while its coefficient operator minus one is invertible. This includes
degree zero. In the Hochschild–Serre spectral sequence for
$P\subset G$ the two lower rows relevant to total degree two and
to differentials out of $(0,2)$ vanish. Hence
$$
 H^2(G,M)\simeq H^2(P,M)^\Delta.
$$
The universal coefficient sequence for the trivial action of the
abelian group $P$ has the $\Delta$-equivariant form
$$
 0\to\operatorname{Ext}_{\mathbf Z}^1(P,M)\to H^2(P,M)
      \to\operatorname{Hom}_{\mathbf Z}(\wedge^2P,M)\to0.
$$
The last map sends a group-extension class to its commutator.
The scalar $t$ acts by $t$ on the Ext group: by contravariance
the inverse scalar on $P$ contributes $t^{-1}$ and on $M$ it
contributes $t^2$. Equivalently a lift in an abelian extension
maps, after multiplication by $n$, to $\operatorname{Hom}_R(P,M)$.
Both invariants and first cohomology of this Ext group vanish by
the same central-element lemma.

Finally
$\wedge^2P=\det E_a[n]\oplus(E_a[n]\otimes E_b[n])\oplus\det E_b[n]$.
The determinants and the two non-angular Rankin summands are lines;
their reductions cannot map to the absolutely irreducible angular
residual representation. Absolute irreducibility follows because
the two angular CM characters are distinct on the Cartan by the
same inertia calculation and interchanged by complex conjugation.
The actual direct sum of the angular part and its complement is
integral by the odd CM projector of R8; the commuting complement
splits further into the two lines generated by the fixed twist
isomorphism and its product with $[i]$ (the determinant twist
is understood on the tensor). In particular the composition factors
argument at every precision gives zero Hom from all these lines.
Moreover $\operatorname{End}_{\Delta}(M)=R$: reduce modulo $p$
and use absolute irreducibility; subtract a scalar, divide the
result by $p$ on the free lattice modulo $p^{k-1}$, and induct.
Thus $\operatorname{Hom}(\wedge^2P,M)^\Delta$ is exactly $R$ times
the angular projection from the mixed summand. The commutator of
$b_G$ on $P$ is precisely that projection, with the sign determined
by the order of the two factors. This proves (2).

## Local injectivity for the actual two-point division field

For each finite $v\in S$ choose $w\mid v$ in $L$. One has
$$
               H^1(\operatorname{Gal}(L_w/\mathbf Q_v),M)=0 .
               \tag{3}
$$
Write $\Delta_v$ for the torsion-field local quotient and
$P_v$ for its local translation kernel; the latter is a submodule
of $E_a[n]\oplus E_b[n]$ with the conjugation action. At a fixed bad
prime $v\ne p$ outside a further fixed finite exceptional set, both
point groups over $\mathbf Q_v$ are $p$-divisible by the formal-group
argument in R9. Hence $P_v=0$. Pass to a fixed finite local extension
where both curves have good reduction and the twists and CM are
defined. Its degree is prime to the retained $p$, so restriction
is injective on finite-image cohomology by restriction–corestriction.
The resulting torsion-field image is abelian and contains a Frobenius
whose operator minus one is invertible on $M$: the good tensor
has complex Frobenius absolute values the residue cardinality, hence
its integral characteristic polynomial at one is a fixed nonzero
integer. Exclude its prime divisors as in R8. The central-element
argument applies.

At $p$ first consider $H^1(\Delta_p,M)$. If $p$ is inert in the
CM field, local inertia contains a Teichmüller scalar $t$ as above
which is central on the local torsion field, giving the required
vanishing. If $p$ splits, the CM coordinates are defined locally
and $\Delta_p$ is abelian. Write $u$ for the unramified unit-root
character of $E_1$ and $\varepsilon$ for the cyclotomic character.
The two angular characters are
$\eta u^2,\eta(\varepsilon/u)^2$, with $\eta=\chi_{30003}$.
The first is nontrivial on Frobenius mod $p$ by the explicit
non-anomalous calculation for $T'$ in R8. Starting with that
Frobenius, multiply by an inertia element so the second character
also differs from one mod $p$; its residual squared cyclotomic
inertia is nontrivial. We again have an element whose operator
minus one on $M$ is a unit.

There is no equivariant $\operatorname{Hom}(P_p,M)^{\Delta_p}$
at any precision. At inert $p$, the residual endpoint inertia
characters are $\omega_2,\omega_2^p$ and the two residual angular
tensor characters are $\omega_2^2,\omega_2^{2p}$, disjoint for
the retained $p$. At split $p$ the residual endpoint characters
are $\chi_d u,\chi_d\varepsilon/u$ for $d=a,b$. The angular
characters just listed have inertia exponents zero and two, whereas
the endpoints have exponents zero and one. The only possible
coincidence is $\eta u^2=\chi_d u$ on the unramified lines.
It would give $\chi_{d'}u=1$ for the *other* endpoint. R8 excludes
both congruences by the elementary ordinary Gaussian trace bound
(applied also with $d=b$; the same proof uses only the sign of
the unramified quadratic twist). The composition factors of $P_p$
are among those of the residual endpoints, by its finite filtration
inside $P$; those of $M$ are on the angular residual representation.
This proves the Hom vanishing. Inflation–restriction for $P_p$
and $\Delta_p$ proves (3) also at $p$. At the real place the modified
cohomology is zero at odd $p$.

## The transgression and the compact marking

In the extension of restricted-ramification Galois groups
$$
 1\to G_{L,S_L}\to G_{\mathbf Q,S}\to G\to1
$$
use the Hochschild–Serre transgression. By global class field theory
a $G$-equivariant homomorphism $\xi:\mathrm{Cl}_S(L)\to M$
is a $G$-invariant character of $G_{L,S_L}$ unramified at all finite
places and zero on the decomposition groups over $S$. Conversely
a character of $G_{L,S_L}$ zero on those decomposition groups has
exactly these properties. This identification respects the indicated
Galois actions. The transgression
$$
   \operatorname{tg}:\operatorname{Hom}_G(\mathrm{Cl}_S(L),M)
                     \longrightarrow H^2(G,M)
$$
is injective. In fact a kernel character is the restriction of a
global class in $H^1(G_{\mathbf Q,S},M)$ by the five-term sequence.
Its local restrictions at $S$ vanish on $G_{L_w}$ and consequently
on the original local groups by (3) and inflation–restriction.
The global class is thus in the zero finite Selmer group of R8.

For each scalar $m\in R$, the following equivalence retains the
entire compact-support condition:
$$
       m C_{j,k}=0\quad\Longleftrightarrow\quad
           m[b_G]\ \in\ \operatorname{im}(\operatorname{tg}).       \tag{4}
$$
Let $h_v$ be the local cup one-cochain from the strict trivialization
of the first endpoint and the second endpoint cocycle. On
$G_{L_w}$ it is zero since the second endpoint cocycle is zero there.
If the compact class on the left vanishes, there is a global
one-cochain $U$ with $dU=m b_G$ inflated globally and with
$U_v-mh_v$ a local coboundary at all $v\in S$. This is precisely
the compact-cone coboundary condition. Its restriction to $G_{L,S_L}$
is a character, and is zero at all the old local places because $M$
is trivial on $G_{L_w}$. It is $G$-equivariant: this follows directly
from $dU$ being inflated from $G$, using normalized cochains.
It thus belongs to the source of transgression and its transgression
is $\pm m[b_G]$.

Conversely suppose $\operatorname{tg}(\xi)=\pm m[b_G]$. The defining
transgression cochain extends $\xi$ to a global one-cochain with
differential inflated from a representative of this class. Adjust
by the inflation of a one-cochain on $G$ and choose the uniform
sign so that $dU=m b_G$ exactly. At each $v\in S$ the difference
$U_v-m h_v$ is a cocycle whose restriction to $G_{L_w}$ is zero
because $\xi$ is split there. By (3) it is a local coboundary.
This is the sought compact trivialization. The group extension in
use surjects onto the finite group $G$, so the defining cochain
can be formed using any finite set of continuous coset representatives;
no infinite-level class field approximation is required.

By (2) and (4), the order of the compact cup is the index of the
transgression image in the cyclic group $R[b_G]$. Its injectivity
gives (1). In particular the group of equivariant homomorphisms
is itself cyclic, of order $p^{k-d}$ if $p^d$ is the compact order.
The equality supplies a concrete arithmetic quantity requiring no
value of an unmarked absolute symbol. Determining this angular
class-group quotient for a study prime, or across infinitely many
study primes, and bounding the original usual Selmer dimensions
from such values remain additional tasks.

## Inputs

[R8](R8-integral-angular-kato-detector-and-original-compact-cups.md) fixes the actual integral strict point, the angular quotient, every local condition and the finite duality target. [R16](R16-canonical-mixed-commutator-and-the-original-genus-fields.md) proves the simultaneous original point Kummer image. The finite group and local injectivity arguments needed to preserve the compact marking are proved here; absolute cup vanishing alone is not substituted for them.
