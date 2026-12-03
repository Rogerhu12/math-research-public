# R19 — A residual angular class-field bound for the two full usual Selmer ranks

Use $a=137,b=219$, a sufficiently large good prime $p$, the angular
quotient $M=T'_1$ of $V_a\otimes V_b$ with $V_d=E_d[p]$, and
$D=\mathbf Q(i,\sqrt{30003},V_a,V_b)$. Write
$\Delta=\operatorname{Gal}(D/\mathbf Q)$, and
$s_d=\dim_{\mathbf F_p}\operatorname{Sel}_p(E_d/\mathbf Q)$ for
the entire usual finite-level groups. Let $S$ be as in R8.
All exceptional primes are fixed, as in the single marked pair's
[exact class-group formula](R18-exact-angular-class-group-order-of-two-original-division-points.md).

First let $L/D$ be the finite extension cut out by the restrictions
of **all** classes in both usual groups; these become homomorphisms
over $D$. It is independent of bases and cocycles. Define
$$
 m=\dim_{\mathbf F_p}\operatorname{Hom}_{\operatorname{Gal}(L/\mathbf Q)}
                           (\mathrm{Cl}_S(L),M).
$$
Then
$$
           s_a s_b-2\ \le\ m\ \le\ s_a s_b,\qquad
           s_a s_b=4\lceil m/4\rceil .                         \tag{1}
$$
The rounding uses the proven positive-sign parity of both residual
Selmer dimensions, as in the older single-layer class group result
[Astra-2Sha R1](../../Astra-2Sha-a091f83b-20261203/results/R1-one-common-division-field-class-group.md).

There is also a field requiring no prior Selmer calculation. Take the
largest elementary abelian $p$-extension of $D$ unramified outside
$p$ and split at all primes over $2,3,73,137$. In its Galois group
over $D$ take the maximal $\Delta$-quotient all of whose simple
constituents have type $V_a$ or $V_b$, and write $R_p$ for its field.
This is canonical: $\Delta$ has order prime to $p$, since the
residual CM Cartan normalizer, together with the fixed quadratic
fields, has order prime to every retained $p$. Class field theory
computes the first extension as a quotient of a ray class group
using exponent $2e_w+2$ at $w\mid p$, where $e_w$ is the absolute
ramification index of $D_w$. Indeed $U_w^{2e_w+2}$ consists of
$p$th powers by the convergent multiplicative logarithm and
exponential on $U_w^{e_w+2}$, since $e_w+2>e_w/(p-1)$.
Impose splitting at the indicated good-to-$p$ primes by killing
their ray ideal classes, and then take the exponent-$p$ quotient.
The field depends only on the residual torsion and these explicit
local class-field data. Put
$$
 M_p=\dim_{\mathbf F_p}\operatorname{Hom}_{\operatorname{Gal}(R_p/\mathbf Q)}
                              (\mathrm{Cl}_S(R_p),M).
$$
Then
$$
 \boxed{\qquad M_p\ \ge\ s_a s_b-2.\qquad}                       \tag{2}
$$
Consequently $M_p\le13$ forces the whole usual primary group
$\Sha(E_d/\mathbf Q)[p^\infty]$ to be zero for at least one of the
two original curves. If this bound holds for infinitely many $p$, one
of the two fixed curves has zero such primary groups at infinitely
many $p$. The companion classes and elliptic Kato–Selmer conditions
do not enter the definition of $M_p$.

## The finite mixed cohomology space

First
$$
 P=\operatorname{Gal}(L/D)\simeq V_a^{s_a}\oplus V_b^{s_b}.
$$
Restriction on each $H^1(\mathbf Q,V_d)$ to $D$ is injective, by
the prime-to-$p$ finite image or the common central $-I$ argument.
The two simple absolutely irreducible residual elliptic representations
are different: the twists differ by the quadratic character of
$30003$, ramified at $3$, while $V_a$ is unramified there and
$V_b$ is its ramified twist. A proper equivariant submodule of the
displayed semisimple product is in the kernel of some projection to a
simple module. Such a projection is a scalar combination of the basis
classes of that one twist by absolute irreducibility, contrary to their
independence after restriction. This proves the full translation image.

Write $G=\mathrm{Gal}(L/\mathbf Q)$. The finite cohomology calculation
in the single-pair formula applies to this direct sum:
$$
 H^2(G,M)\simeq\operatorname{Hom}_\Delta(\wedge^2P,M)
          \simeq\mathbf F_p^{s_a s_b}.                            \tag{3}
$$
The mixed basis cups give the $s_as_b$ coordinate angular projections
of commutators. There are no further contributions from tensors of
two *different copies of the same* twist. Their whole tensor is
unramified at $3$ because the square of its quadratic twist is
trivial and $E_1$ has good reduction at $3$. On $M$ the scalar
quadratic twist $\chi_{30003}$ is ramified at $3$, so inertia
excludes such a map. Determinants and abelian extensions in the
universal coefficient sequence are excluded exactly as before.

The single-pair local injectivity proof applies unchanged: local
translation groups are subquotients of direct sums of the same
elliptic representations. At the fixed bad places the usual Selmer
classes are zero locally for all retained $p$; in particular $L/D$
is split there, since $D$ trivializes the coefficients. At $p$ the
same disjointness of residual composition factors proves (3) of the
single-pair note. Thus the transgression from the $G$-equivariant
$S$-class group characters of $L$ is injective. Equation (3) proves
the upper bound in (1).

The local finite line at $p$ has dimension one on each endpoint;
the other old local restrictions vanish. On each usual group choose
a basis starting with a basis of the everywhere-strict subspace.
At most one index on each side remains. All coordinate basis cups
of (3), with the possible exception of one, therefore have a strict
factor and a genuine compact lift. When the second input is strict
one uses the transposed compact construction and the canonical tensor
swap with the cup sign; it represents the specified absolute mixed
class up to a global coboundary. The ordinary cup swap homotopy
uses the endpoint cocycles, hence vanishes on the splitting group
$G_{L,S_L}$. One may equivalently perform the transposed single-pair
argument throughout on those basis elements, retaining the sign.
The compact target has dimension one by R8. Linear combinations
of dimension at least $s_a s_b-2$ of the basis elements therefore
give zero compact lift. For each such combination its compact
trivialization restricts to an $S$-split unramified character on
$L$, and its transgression is the original combination in (3),
by exactly the cochain argument of the single-pair formula. This
gives the lower bound. The positive root signs and residual parity
give $4\mid s_a s_b$; the interval in (1) contains at most one such
multiple, establishing the final formula there.

## Passage to one field defined by torsion and ray classes alone

We have $L\subseteq R_p$ by the full translation image above, good
unramified conditions away from $S$, and splitting at the fixed bad
places. Restriction of $G$-equivariant $S$-class group characters on
$L$ defines characters of $\mathrm{Cl}_S(R_p)$ by functoriality
of unramified and split extensions. They are equivariant under
$\mathrm{Gal}(R_p/\mathbf Q)$. This restriction is injective here,
even though $[R_p:L]$ is a $p$-power.

To check this, let $\xi$ be a nonzero character. Its transgression
in (3) is nonzero by the established injectivity. It takes a nonzero
commutator value on $P$ because the isomorphism in (3) is specifically
the commutator map. If its restriction to $G_{R_p}$ vanished, the
extension $N/L$ cut out by $\xi$ would be contained in $R_p/D$ and
would be abelian even over $D$. But $N/D$ is the central extension
of $P$ by the image of $\xi$ obtained from the extension
$1\to G_{L,S_L}\to G_{D,S_D}\to P\to1$ by $\xi$. It is Galois
over $D$ because $\xi$ is equivariant and $P$ acts trivially on
$M$. Its commutator map is the restriction of the transgression,
up to the sign convention, and is nonzero. This contradiction proves
injectivity and hence (2).

Finally $s_a,s_b$ are even and at least two by the genuine rational
ranks. If both usual primary groups were nonzero then both contain
a point of order $p$, whence $s_a,s_b\ge4$ by the finite-level
elliptic Kummer sequence. In that case (2) gives $M_p\ge14$.
Conversely $s_d=2$ forces $\Sha(E_d/\mathbf Q)[p]=0$ and therefore
the entire $p$-primary group is zero. These implications establish
the claimed sufficient bound. This argument gives no unconditional
infinitude of primes satisfying it. The missing arithmetic estimate
is an upper bound on the **second**, angular class-group multiplicity
for infinitely many of the explicitly specified ray fields.

## Two-sided estimate on the independently specified ray field

Use the independent, type-filtered ray field $R_p/D$ and angular
multiplicity $M_p$ defined in the preceding two-layer construction.
Write $t_d$ for the multiplicity of $V_d=E_d[p]$ in
$\mathrm{Gal}(R_p/D)$, and $e_d$ for the dimension of the $p$-local
image of the usual $\mathrm{Sel}_p(E_d/\mathbf Q)$.
Then
$$
 t_d=s_d+1-e_d,\qquad s_d=2\lfloor t_d/2\rfloor,\qquad
              t_a t_b-2\le M_p\le t_a t_b.                    \tag{1}
$$
All conclusions exclude the same sort of fixed finite set as the
two-layer result. These formulas do not bound $t_a,t_b$ independently
of the prime.

### Relaxed and strict local conditions

The extension $D/\mathbf Q$ has degree prime to $p$. Thus
inflation–restriction identifies the space of $V_d$-equivariant
questions precisely: $H^1(\mathbf Q,V_d)$ identifies with
$\operatorname{Hom}_{\Delta}(G_D,V_d)$. Local inflation–restriction
has the same property over $D_w/\mathbf Q_v$. The ray characters
defining $t_d$ consequently correspond to global classes unramified
outside $S$, zero at the old bad places and unrestricted at $p$.
At a good place away from $p$, $D_w/\mathbf Q_v$ is unramified,
so the local unramified conditions correspond on inertia. At the
old bad places the usual point subgroup is zero outside the fixed
exceptions. This proves that $t_d$ is the dimension of the group
obtained by relaxing the usual Selmer condition at $p$ alone.

Let $H_{\rm rel}$ be this precise relaxed group, and $H_0$ the
group with zero condition at $p$ and usual conditions elsewhere.
Define $e_d$ as the $\mathbf F_p$ dimension of the image of the
*entire residual usual group* in $F_p^{\rm loc}=H_f^1(\mathbf Q_p,V_d)$.
This group $F_p^{\rm loc}$ is a line: the integral local point
group modulo $p$ has dimension one since the residual local
$p$-torsion vanishes for sufficiently large common good $p$.
It is self-orthogonal under local Tate duality, and local Euler
characteristic gives $\dim H^1(\mathbf Q_p,V_d)=2$. Put
$S_p^{\rm loc}=H^1(\mathbf Q_p,V_d)/F_p^{\rm loc}$. The exact
finite change-of-local-condition Poitou–Tate sequence, using the
Weil pairing to identify the dual coefficient and the usual local
conditions at every place, is
$$
 0\longrightarrow \operatorname{Sel}_p(E_d)
  \longrightarrow H_{\rm rel}\longrightarrow S_p^{\rm loc}
  \longrightarrow \operatorname{Sel}_p(E_d)^*
  \longrightarrow H_0^*\longrightarrow0 .
$$
The map from $S_p^{\rm loc}$ is the transpose of usual localization
into $F_p^{\rm loc}$, via perfect local duality between these two
lines. Its rank is $e_d$, allowing $e_d=0$ even for the actual
rational points. Thus $\dim H_{\rm rel}=s_d+1-e_d$ and
$\dim H_0=s_d-e_d$. Their difference proves the relaxed $p$-local
image has dimension one, without asserting that a rational nontorsion
point has nonzero localization modulo $p$. Using the proven parity
$s_d\equiv0\bmod2$ gives $s_d=2\lfloor t_d/2\rfloor$.

The finite group cohomology calculation and the old-place local
injectivity in the two-layer proof apply also to $R_p$ itself.
Its translations form $V_a^{t_a}\oplus V_b^{t_b}$; at $p$ the proof
used only the residual representation composition factors, with no
condition of finite localization on individual classes. At the other
old places the translations are split by definition. Hence
transgression injects the indicated class-group characters into a
space of dimension $t_at_b$.

For the lower bound choose bases of the two relaxed spaces beginning
with their strict subspaces. There is only one non-strict basis
index in each, since the relaxed local images have dimension one.
The remaining $t_at_b-1$ basis tensors admit genuine compact lifts
by taking the strict factor first. The unrestricted other factor
suffices for the compact cup. The compact target is still the
one-dimensional module of R8, and the argument giving unramified
characters from its kernel works exactly as for the full usual
Selmer field. This proves (1). In particular $t_at_b\le13$ is a
sufficient upper bound on $M_p$; if $M_p\le13$ then $t_at_b\le15$.
There is no growth estimate for these first-layer elliptic
multiplicities here.


## Arithmetic scope of the two layers

The last two-sided inequality shows that the second angular multiplicity differs from the product of the first two elliptic multiplicities by at most two. It does not provide a new upper bound on those first multiplicities. In particular R8 controls the transgression kernel and the compact target; it cannot be reused as an upper bound on the transgressive class-group characters just constructed. Infinitude of study primes still requires a separate arithmetic estimate.
