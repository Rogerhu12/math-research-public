# R16 — The canonical mixed commutator and all the original genus-derivative fields

Set $a=137,b=219,M=\mathbf Q(\sqrt{30003})$, and write
$E=E_a$. Use the fixed quadratic-twist isomorphism over $M$ to bring
the two rational $E_b$ points to $E(M)$. Use the two genuine rational
points on $E_a$ and the two genuine rational points on $E_b$ throughout.
Write $K_\infty=M\mathbf Q(i,E_{\rm tors})$; it contains all roots of
unity by the Weil pairing, hence all quadratic fields by quadratic
Gauss sums. In particular it contains the ring-class base field
$F=\mathbf Q(\sqrt{-150015})$ and both twist-trivializing genus
quadratic fields of R3. The elliptic curves in R3 are quadratic twists
of a curve isogenous over $\mathbf Q$ to $y^2=x^3-x$. Consequently
their full geometric torsion is defined over $K_\infty$: first
trivialize the necessary quadratic twists there, then use the rational
isogeny. An isogeny surjects on geometric torsion, including at its
degree, since every preimage of a torsion point is torsion.

Fix $n=p^j$ away from a single finite set, and put
$A=E_a[n]^2,\ B=E_b[n]^2,\ Z=A\otimes_{\mathbf Z/n}B$; the indices
in each pair retain the ordering of the two points. Over $K_\infty$
these are trivial modules. Let $G=G_{K_\infty}$ and $G'$ its closed
commutator group. The joint Kummer map of the four points is
$\rho=(\rho_a,\rho_b):G\longrightarrow A\oplus B$. It is surjective.
Write $L_n$ for the field it cuts out over $K_\infty$.

## The full joint translation image

The four points are independent in $E(M)\otimes\mathbf Q$. Indeed they
belong to two opposite eigenspaces for $\mathrm{Gal}(M/\mathbf Q)$,
with the two basis points in each rational twist independent. By
Mordell–Weil and Smith normal form, outside finitely many primes they
remain independent in $E(M)/p$. We may also discard the finitely many
primes where $M/\mathbf Q$ ramifies or the curve has bad reduction.
The residual action on $E[p]$ over $M$ is absolutely irreducible with
scalar commutant. At the two ordinary CM places in $M(i)$ inertia
supplies the separate Cartan axes, and in the inert case inertia gives
the nonsplit full residual Cartan. The CM involution is still present
over the real quadratic field $M$. These are the same unramified-local
inertia calculations and normalizer argument used in R3 and R6.
They also give the central element $(-I,1)$ over $M$ in the joint
action on $(E[p^j],i)$: combine the ordinary axes where necessary and
raise a lift of the residual scalar to an odd $p$-power to kill its
congruence square.

It follows by the scalar lemma in inflation–restriction that the four
residual Kummers remain independent over $M(i,E[p^j])$. On this field
they are homomorphisms. A proper invariant subgroup of $E[p]^4$ is in
the kernel of a nonzero equivariant map to $E[p]$: the ambient module
is a finite direct sum of copies of the same simple module and therefore
semisimple. Its commutant being the prime field, such a map amounts to
a scalar linear combination, which was excluded. This proves joint
surjectivity modulo $p$. Nakayama gives it on $E[p^j]^4$ over the
finite torsion field.

Over $M(i)$ the full geometric torsion image is abelian by CM. Thus
the intersection of the finite Kummer field with $K_\infty$ over
$M(i,E[p^j])$ cuts out a quotient of the joint translation group on
which conjugation over $M(i)$ is trivial. But $-I$ acts by $-1$ on
every translation. Such a quotient of the odd group is zero. This
proves the assertion over $K_\infty$ uniformly in $j$.

## What the vanishing of the absolute symbol gives

By R9 each of the four ordinary tensor cup products of the original
Kummers vanishes already over $\mathbf Q$, without discarding the
inert good primes. After restriction the cochain
$$
 (g,h)\longmapsto \rho_a(g)\otimes\rho_b(h)
$$
is a coboundary. Choose a continuous function $u:G\to Z$ satisfying
$$
 u(gh)=u(g)+u(h)+\rho_a(g)\otimes\rho_b(h).
$$
On $\mathcal H=A\oplus B\oplus Z$ use multiplication
$(a,b,z)(a',b',z')=(a+a',b+b',z+z'+a\otimes b')$. We obtain a
homomorphism $G\to\mathcal H$. Its commutators are
$$
       u([g,h])=\rho_a(g)\otimes\rho_b(h)-\rho_a(h)\otimes\rho_b(g).
       \tag{1}
$$
Surjectivity to $A\oplus B$ makes every pure tensor in $Z$ such a
commutator and pure tensors generate $Z$. Hence the map is onto
$\mathcal H$, of order $n^{24}$, with derived group the full $Z$ of
order $n^{16}$. No primitive can factor through $A\oplus B$: the
coboundary of a function on an abelian group is symmetric in the two
arguments, while the displayed two-cocycle has the nonzero alternating
part (1). This argument works even after applying any nonzero coefficient
quotient on which the pure mixed tensors span.

Two choices of $u$ differ on $G$ by an additive character to $Z$. They
therefore agree on the whole closed $G'$, where $u$ is a homomorphism.
If $N_u/K_\infty$ is the finite solution field, then
$$
        N_u\cap K_\infty^{\rm ab}=L_n,\qquad
        \operatorname{Gal}(N_uK_\infty^{\rm ab}/K_\infty^{\rm ab})
                  \simeq Z .
$$
The compositum in the second assertion is fixed by the kernel of the
canonical homomorphism on $G'$, hence is independent of the solution.
The finite field $N_u$ need not be singled out. The Kummer characters
on $G$ themselves are canonical, since any two division points differ
by torsion rational there. The canonical commutator homomorphisms at
all $j$ are compatible under reduction: the right hand side of (1)
is compatible on the generating commutators. This assertion does not
require choosing compatible global primitives at finite levels.

Existence of some solution merely over $K_\infty$ can in fact also be
seen without R9. Every Brauer class descends to a finite number field
$D$ in $K_\infty$ and has finitely many local invariants there. For
a finite place over $\ell$ one can adjoin $\mu_{\ell^k-1}$ with $k$
chosen divisible by the denominator of the invariant times
$[D_v:\mathbf Q_\ell]$. Over $\mathbf Q_\ell$ this root-of-unity field
is unramified of degree $k$; over $D_v$ its degree is divisible by
the denominator. Take the compositum of these choices and kill real
invariants by adjoining $i$. The resulting Brauer class has zero
invariants everywhere and hence is zero. This proves
$\operatorname{Br}(K_\infty)=0$, and therefore $H^2(K_\infty,Z)=0$
by Kummer theory since all the roots of unity are present. R9
additionally retains the original absolute rational base.

## The actual R3 fields are already abelian over the same base

Let $H_q/F$ be the ring class field in R3. Then $H_qK_\infty/K_\infty$
is abelian. For either of the original signed classes take a precision
$p^j\Vert q+1$ permitted by R3, a $p^j$-division point $R_i$ of the
R3 derivative $W_i$, and the actual descended class
$c_{q,j,i}\in H^1(F,V_{j,i})$. Its restriction to $H_q$ is the
Kummer of $W_i$ using the twist isomorphism in R3. On $G$ it is a
homomorphism $t_i$ to $V_{j,i}$ because all torsion is rational.
Let $J_i/K_\infty$ be its fixed-kernel field. Then
$$
              K_\infty H_q(R_i)=K_\infty H_q J_i.
              \tag{2}
$$
Indeed on the absolute group of $H_qK_\infty$ the Kummer character of
$R_i$ and the restriction of $t_i$ represent the same class and so are
equal as homomorphisms. Both sides of (2) cut out the kernel of this
homomorphism over $H_qK_\infty$. Both factors in the right hand side
are abelian over $K_\infty$. Their compositum, simultaneously for all
primes, precisions, auxiliary conductors and both signed primitive
points of R3 under discussion, is thus contained in $K_\infty^{\rm ab}$.
This uses the actual descent retaining the entire flag and orbit,
rather than invariance of a Kummer class by itself.

It follows that adjoining the entire preceding collection of genuine
derivative fields to $L_n$ leaves the full $n^{16}$ relative
commutator degree of the chosen $N_u/L_n$ unchanged. The generic
nonabelian extension supplies no forced nonzero evaluation of a
descended $c_{q,j,i}$ on its canonical commutators: every such
evaluation is identically zero by (2).

## The strict local marking

For the rational representation version choose an actual strict class
$x=\ell_2\kappa(P_1)-\ell_1\kappa(P_2)$ and any original Kummer $y$ on
the other curve. Let $D_w$ be the intersection of $G$ with a chosen
decomposition group at $p$. The restrictions of both coefficient
representations to $D_w$ are trivial. Since $\operatorname{loc}_p(x)$
is a coboundary on $G_{\mathbf Q_p}$, its restriction to $D_w$ is
identically zero as a cocycle. The angular absolute cup of $x,y$ in
this rational-coefficient setting vanishes by R4(5),(6), as its compact
lift is a boundary. For any angular primitive the alternating
commutator formula over $G$ is the angular projection of (1) with
these two rational inputs. Its restriction to $[D_w,D_w]$ vanishes.
The restricted primitive on $D_w$ is therefore an additive character,
the part not prescribed by (1). On the original base the permissible
change of a global primitive comes from a global one-cocycle, so
one may not prescribe the relative local character arbitrarily there.
In particular, identifying that relative character or its dual local
invariant with the original genus trace remains an extra arithmetic
input. The finite-coefficient calculation by itself does not choose the
$p$-adic strict combination modulo $p^j$ or its local trivialization.
The actual compatible integral strict lifts are supplied separately by
[R8](R8-integral-angular-kato-detector-and-original-compact-cups.md);
they do not fix the relative primitive through its commutator alone.

## Registered inputs

The original genus descent is [R3](R3-two-original-integral-genus-classes-in-one-ring-class-tower.md), with its full torsion-field independence in [R6](R6-two-original-derivative-fields-over-the-full-cm-torsion-field.md). Absolute cup vanishing is [R9](R9-absolute-usual-selmer-cup-vanishes-at-all-depths.md), and the marked compact boundary is [R4](R4-kummer-preserving-angular-extension-and-original-strict-cup.md). The canonical commutator calculations above are independent of any nonvanishing assertion for the genus classes.
