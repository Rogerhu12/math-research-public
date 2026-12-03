# R17 — Moving the marked compact cup to one original double-inert prime

Use the actual R8 angular lattices $T_k,T'_k$, where $k$ denotes
the coefficient precision and $R=\mathbf Z/p^k$. Write
$z=z_{p,k}\in H^1(G_{\mathbf Q,S},T_k)$ for the R8 integral Kato
generator, and $S=\{2,3,73,137,p,\infty\}$. Fix one of the two
R8 strict compact classes $C=C_{j,k}$ formed from the original strict
point combination $x=x_k$ and an original point class $y=\kappa(Q_j)_k$.
All assertions below have a single finite exceptional set independent
of $k$.

There is a positive density of good auxiliary primes $q$ inert both
in $F=\mathbf Q(\sqrt{-150015})$ and in $\mathbf Q(i)$ such that
$p^k\mid q+1$ and the unramified localization $z_q$ generates
$H^1_{\rm ur}(\mathbf Q_q,T_k)\simeq R$. For each such $q$ the original
absolute angular cup cocycle has a primitive on $G_{\mathbf Q,S\cup\{q\}}$
matching the original strict local trivializations at every place of
$S$, up to local coboundaries. Its value on tame inertia at $q$, as
an element of $H^1_s(\mathbf Q_q,T'_k)$, is independent of all such
choices and satisfies
$$
 \big\langle z_q,\operatorname{res}^{\rm tame}_q\,u^{(q)}\big\rangle_q
      =\pm\langle z,C\rangle_{\rm PT}.                    \tag{1}
$$
Here $u^{(q)}$ is generally a one-cochain, not a global cocycle. Its
inertia value is the singular component of a cocycle as specified
below. The sign is the one used in the compact cone and the two local
pairings. This tame residue has exactly the same additive order as the
original compact cup. Formula (1) puts both the genuine local
trivialization and its testing prime in the original Heegner setting.
The residue itself remains uncomputed.

## Prescribing the two original and two companion point groups

Let $E=E_{137}$, $M^+=\mathbf Q(\sqrt5,\sqrt{30003})$. Transport the
two independent rational points on each of $E_{137},E_{219}$ and a
rational nontorsion generator up to fixed finite index on each of
$E_{1095},E_{685}$ to $E(M^+)$. The four summands belong to the four
characters $1,\chi_{30003},\chi_{150015},\chi_5$ of its biquadratic
Galois group. They are therefore independent over $\mathbf Q$.
The actual companions used in R7 differ from these twists by the
fixed sign transport and fixed isogeny; these identify the local
point modules at the good odd precisions at issue.

Put $D=M^+ F(i,E[p^k])$. The joint image on the six point translations
over $D$ is $E[p^k]^6$. Indeed the proof in [R16](R16-canonical-mixed-commutator-and-the-original-genus-fields.md) works over the totally real $M^+$, since its local extensions are
unramified at the retained $p$, it does not contain $i$, and the six
points are independent in the finitely generated $E(M^+)$. That proof
gives the full image already over the entire CM torsion field containing
all rational quadratic fields, hence also over $D$.

The Kato cocycle on $G_D$ is a homomorphism with image the whole
$T_k$. For the residual assertion, restriction from $H^1(\mathbf Q,T_1)$
to $H^1(D,T_1)$ is injective. To see this, set $D_0=M^+F(i)$ and
$H=\operatorname{Gal}(D/D_0)$. This is an abelian CM Cartan subgroup.
It has an element acting with both eigenvalues different from one on
$T_1$. Over $D_0$ the two angular characters are the ratio of the CM
coordinates and its inverse. At a split $p$ one can take an ordinary
inertia element $(t,1)$ with $t\ne1$, and at an inert $p$ inertia
contains an element with nontrivial $t/\bar t$. This gives
$H^0(H,T_1)=H^1(H,T_1)=0$ by the central scalar argument (an invertible
$h-1$ on coefficients suffices). Inflation–restriction for the finite
image over $\mathbf Q$ gives the injectivity claimed. The reduction
of the R8 class is nonzero. The residual angular module is absolutely
irreducible over $G_{\mathbf Q}$ for all these sufficiently large $p$:
the ratio and inverse ratio characters of the Cartan are distinct,
by full ordinary inertia on one axis or the order $p+1$ inert ratio
image, and complex conjugation interchanges them. The restricted
image is a nonzero invariant submodule, hence full. Reduction and
Nakayama give surjectivity over $D$ at level $k$.

These two homomorphisms over $D$ have joint image the full product.
The common-quotient argument uses a torsion automorphism over $D_0$
acting as $-I$ on $E[p^k]$. It is obtained from the local inertia
Cartan axes at both split places or the inert Cartan, as above,
then taking an odd $p$-power of a lift of the residual scalar to kill
its congruence square. It acts by $-1$ on every point translation
and $+1$ on the angular translations in $T_k$, since these are in
a Hom between simultaneous scalar elliptic representations. Actions
on the two translation images by conjugation are precisely these
linear actions, also for a cocycle restricted from the global group.
A common quotient would thus be simultaneously fixed and negated and
is zero, since $p$ is odd.

Take an actual complex conjugation $c$ and, over $D$, select an element
with prescribed translations in this full product. For its product
with $c$, the coinvariant of the Kato cocycle modulo $c-1$ can be
any desired element of the plus line of $T_k$; indeed $z(c)$ has zero
plus component and the chosen translation sweeps this line. On each
of the six original *rational twist* Kummer classes exactly the same
calculation gives arbitrary evaluations in their respective plus
coinvariant lines, independently. All identifications here transport
the twists along with the evaluation; in particular the complementary
point on the quadratic Heegner field has the R7 negative sign after
the prescribed twist change. Chebotarev in the finite field cut out
by these translations and by $D$ gives the asserted positive density.
Conjugating the chosen Frobenius preserves the generator conditions.
The restriction of $c$ makes $q$ inert in both quadratic fields and
makes its determinant $-1\bmod p^k$, so $p^k\mid q+1$. Thus one can,
for example, simultaneously require primitive reduction at this
precision of both R7 companions and of one designated point in each
original rational group. One can instead require all six Kummer
values to vanish. No passage to a density over an infinite field
enters the argument.

## Derivation of the relative reciprocity identity

Use normalized cochains on $G_{\mathbf Q,S}$. Write $b$ for the
projected cup cocycle $\operatorname{pr}_{T'_k}(x\smile y)$. At
each $v\in S$ let $h_v$ be the local one-cochain trivializing $b$
from the true compact lift of $x$ and the local $y$, so
$d h_v=b_v$. R8(2) identifies the whole $H_c^2$ with a boundary
from the $p$-local finite group. Hence the image of $C$ in
$H^2(G_{\mathbf Q,S},T'_k)$ is zero and a normalized primitive
$u$ with $du=b$ exists already on this restricted-ramification
group. This use of R8 is necessary; absolute vanishing in R9 alone
would not prove restricted-ramification vanishing. The classes
$d_v=[h_v-u_v]\in H^1(\mathbf Q_v,T'_k)$ map by the compact boundary
to $C$, up to the fixed sign. The duality formula is consequently
$\langle z,C\rangle_{\rm PT}=\pm\sum_{v\in S}\langle z_v,d_v\rangle_v$.

For the auxiliary place, $T_k$ is unramified with Frobenius conjugate
to the reflection $c$; the plus and minus modules are free lines.
The unramified group is $T_k/(\mathrm{Fr}_q-1)=R$. Local Tate
duality identifies $H_s^1(\mathbf Q_q,T'_k)=H^1/H^1_{\rm ur}$
with its exact dual (here both coefficients are unramified at $q$
and $q\ne p$). This singular group is equivalently the compatible
tame inertia homomorphisms, as the residue group's $p$-cohomological
dimension is one. Thus there is a unique $d_q$ in the singular
group which makes
$$
        \sum_{v\in S}\langle z_v,d_v\rangle_v
                   +\langle z_q,d_q\rangle_q=0 .
$$

Use localization in Poitou–Tate for the finite dual pair $T'_k,T_k$.
On $T'_k$ take zero local conditions at the places of $S$, unramified
at $q$ and unramified outside $S\cup\{q\}$. The dual Selmer group
is unrestricted at $S$ and unramified everywhere else. In particular
it is $H^1(G_{\mathbf Q,S},T_k)=Rz$ by R8, even though the primes
allowed for the global source include $q$. The local obstruction to
lifting the tuple $(d_v,d_q)$ is its pairing against precisely this
group, which was killed by the displayed choice. Hence there exists
$H\in H^1(G_{\mathbf Q,S\cup\{q\}},T'_k)$ with these local values,
taken modulo the unramified subgroup at $q$. Set $u^{(q)}=u+H$
using a cocycle representative. At the old places it equals $h_v$
up to a local coboundary; at $q$ the inflation of the original
normalized $u$ vanishes on inertia, so its corrected inertia character
is precisely $d_q$. The pairing with the primitive $z_q$ proves
uniqueness, exact order, and (1). Since both the original compact
class and $z$ are compatible with coefficient reduction, the residue
so characterized is also compatible under coefficient reduction at
any single $q$ testing the deeper precision.

There is also a full uniqueness statement. With $S'=S\cup\{q\}$,
$$
       H^1(G_{\mathbf Q,S'},T_k)\ \xrightarrow{\mathrm{loc}_q}\
       H^1(\mathbf Q_q,T_k)
$$
is an isomorphism of free rank-two $R$-modules. In fact loosening the
unramified condition at $q$ yields the whole singular group on the
right: its Poitou–Tate obstruction belongs to the dual of the old
dual Selmer group, strict at $S$ and unramified elsewhere. This is
contained in the finite Selmer group of $T'_k$, zero by R8.
The kernel of the resulting *singular* localization is the old
$Rz$, and its ordinary localization maps isomorphically onto the
unramified line. The local singular group of $T_k$ is itself free
of rank one, being dual to the unramified line of $T'_k$. This
proves the stated isomorphism including freeness.

For given old local differences $d_v$ define the unique whole
$d'_q\in H^1(\mathbf Q_q,T'_k)$ by requiring
$$
 \langle h_q,d'_q\rangle_q=-\sum_{v\in S}\langle h_v,d_v\rangle_v
        \qquad\text{for every }h\in H^1(G_{\mathbf Q,S'},T_k).
$$
Existence and uniqueness follow from the isomorphism just proved
and perfect local duality. Its singular image is $d_q$, by taking
$h=z$. Poitou–Tate for fully specified localizations at $S'$ supplies
a global correcting cocycle class on $T'_k$. The kernel of full
localization there is zero: such a class is unramified at $q$, strict
at $S$, and lies in the zero finite Selmer group. The correction is
therefore unique for a fixed initial $u$. Even the final primitive
modulo one global coboundary is determined by the old local marking
with ramification allowed at $q$. The difference of two possible
primitives would be a cocycle class $h'$ zero at $S$. Reciprocity
applied to every $h$ above forces $h'_q=0$ and then $h'=0$. The
unramified part of the *correction* $d'_q$ can change with the
initial primitive; the sum giving the actual marked primitive does
not. For fixed original endpoint cocycles this supplies a unique
Heisenberg lift at the angular quotient, up to conjugation by a
central coefficient element in the semidirect product with the
torsion action. Such conjugation does not change its kernel.
Its inertia at $q$ is central with order given by (1), since both
endpoint Kummer cocycles are inflated from $G_{\mathbf Q,S}$.

The R3 one-prime class $c_{q,k}$ itself has zero local value at this
prime. Its transverse evaluation is the finite–singular transfer of
the conductor-one signed class, which vanishes, and its transverse
restriction to the totally ramified upper field is zero. Consequently
the tame residue in (1) cannot be replaced by the local evaluation
of $c_{q,k}$. A comparison with a genuinely derived off-diagonal
evaluation, or an independent way to compute the marked primitive,
has not been established. Neither the selection of the testing primes
nor (1) gives an upper bound on either usual elliptic Selmer group.

## The two-prime difference

For two different testing primes $q,r$, normalize generators of their
singular $T'_k$ lines by pairing to $1\in R$ with the same $z$. There
is a unique class $h_{qr}\in H^1(G_{\mathbf Q,S\cup\{q,r\}},T'_k)$
which is zero at the old places $S$ and has singular evaluations
$(1,-1)$ in these normalizations. Existence is Poitou–Tate with
strict conditions at the old places and unramified conditions at
$q,r$: the dual Selmer group is the old $Rz$ and the two prescribed
invariants add to zero. Its kernel has strict old and unramified new
conditions, so is contained in the zero finite global Selmer group
for $T'_k$. Thus the class, including its unrestricted local finite
components, is unique. On the common enlarged global group, the
difference of the two unique marked primitives is, up to the same
cone sign,
$$
       [u^{(q)}-u^{(r)}]=\langle z,C\rangle_{\mathrm{PT}}\,h_{qr}.
$$
Indeed it is an honest cocycle, has zero old local classes, and has
the two singular values specified by (1). The coefficient remains
the angular tensor quotient $T'_k\subseteq (T_a/p^k)\otimes(T_b/p^k)$
using the odd CM projector. Cupping with a further $b$-point and
applying its Weil pairing therefore has cohomological degree two and
coefficient $(T_a/p^k)(1)$. This does not yield the degree-one
elliptic coefficient of the R3 class with conductor $qr$.

## Evaluation on the original ring-class inertia generator

At the unique place $\lambda$ of $F$ over this inert $q$, the
completion is $\mathbf Q_{q^2}$. The principal ideal $(q)$ splits
completely in $H/F$, and the conductor-$q$ relative ring-class
extension is entirely and tamely ramified there of degree $q+1$.
Indeed the ring-class inertia quotient is the full group
$C=\mathbf F_{q^2}^{\times}/\mathbf F_q^\times$ of R3.
Wild inertia maps trivially to the $p$-group $T'_k$. The pro-$p$
tame inertia group is procyclic, and the kernel of its quotient
onto the $p$-part of $C$ is its $p^{v_p(q+1)}$ multiple. Since
$k\le v_p(q+1)$, the canonical inertia map in (1) factors uniquely
through precisely this original local $C$, trivially on its
prime-to-$p$ part. Taking the same generator $\sigma$ as R3 gives
a value in the minus Frobenius line of $T'_k$ whose exact order is
the order of $C_{j,k}$. Frobenius sends the tame generator to its
$q$th power and $q=-1\bmod p^k$, explaining that sign.

Restriction to the full CM torsion field at $q$ kills this character.
The Gaussian CM curve has good supersingular reduction at $q$, and its
level-two fundamental residual inertia character on $E[q]$ has image
$\mathbf F_{q^2}^{\times}$ already over the unramified quadratic local
field. Thus the $p$-part of its tame inertia quotient has order
$p^{v_p(q+1)}$ for $p$ odd dividing $q+1$. In a procyclic pro-$p$
tame group this is the same quotient, so every inertia element over
the full torsion field has zero image under (1). This distinguishes
the finite-level character on the original circle from the canonical
commutator field constructed over the full torsion base.

## Inputs and scope

The finite integral duality, Kato primitivity and compact marking used throughout are those of [R8](R8-integral-angular-kato-detector-and-original-compact-cups.md). The actual ring-class circle and its zero conductor-one parent are [R3](R3-two-original-integral-genus-classes-in-one-ring-class-tower.md), with the companion point conventions of [R7](R7-companion-point-bounds-the-original-sha-exponent-defect.md). This is an exact realization of an uncomputed original compact value, not a proof that it is nonzero or a bound on either original Sha.
