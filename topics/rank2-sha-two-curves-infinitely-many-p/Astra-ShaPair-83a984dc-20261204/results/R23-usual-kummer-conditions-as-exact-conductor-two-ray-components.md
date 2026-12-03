# R23 — The original usual residual groups in the exact modulus-squared ray class group

Let $K=\mathbf Q(i)$, $a=137$, $b=219$, and $p\gg1$ split in
$K$, outside the fixed exceptional set of [R8](R8-integral-angular-kato-detector-and-original-compact-cups.md). Write
$p\mathcal O_K=\mathfrak p\bar{\mathfrak p}$ and use the CM type
for which $E_d[\mathfrak p]$ is the formal summand at $\mathfrak p$.
Denote its residual character by $\xi_d$, and put
$$
 F_d=K(E_d[\mathfrak p]),\quad L=F_aF_b,\quad
 B=K(E_1[\mathfrak p]^{\otimes2},\sqrt{30003}).
$$
Here adjoining the tensor means taking the fixed field of the
kernel of the squared character. Write $\eta$ for the character
of $K(\sqrt{30003})/K$. We use usual finite class groups throughout,
and $h_\mathfrak m$ for the order of the finite ray class group.
For norms of rational numbers the divisibility notation below
means the asserted lower bound on $v_p$.

There are exact, separately identified eigenspaces for the two curves:
$$
 s_d:=\dim_{\mathbf F_p}\mathrm{Sel}_p(E_d/\mathbf Q)
 =\dim\operatorname{Hom}_{\mathrm{Gal}(L/K)}
     (\mathrm{Cl}_{\mathfrak m}(L),E_d[\mathfrak p]),\qquad
 \mathfrak m=\prod_{\mathfrak P\mid\mathfrak p}\mathfrak P^2.
 \tag{1}
$$
The extensions and the ray class group are specified by the original
torsion and $p$. No Selmer or division classes are used to define
them. In particular, writing $h(L),h(B)$ for ordinary class numbers,
$$
 s_a+s_b\le v_p\!\left(\frac{h_{\mathfrak m}(L)}{h(B)}\right)
 = v_p\!\left(\frac{h(L)}{h(B)}\right)+2-u_p,                 \tag{2}
$$
where $0\le u_p\le2$ is the dimension of the image of global units
in the $p$-Sylow of $(\mathcal O_L/\mathfrak m)^\times$. If
$v_p(h(L)/h(B))\le5$, or more generally if the middle expression
of (2) is at most seven, at least one of the two original usual
$\Sha(E_d/\mathbf Q)[p^\infty]$ is zero.

## One chosen ordinary axis

The irreducible rational representation $E_d[p]$ is induced from
$\xi_d$ over $K$. Shapiro is projection after restriction onto the
$\mathfrak p$-axis. It identifies the usual Selmer group on $\mathbf Q$
with the corresponding finite local conditions for this axis over
$K$. Indeed restriction at an inert or ramified rational place and
the two projections recover the two conjugate axis conditions by
quadratic descent of the Kummer subgroup (the degree two is a unit).
At split places both factors are retained by the local Shapiro map.
At good places away from $p$ this is also the unramified criterion.
The old bad local elliptic $H^1$ over $\mathbf Q$ is zero as in R8.
Locally induced decomposition then gives zero for each corresponding
axis over $K$ as well.

At $\mathfrak p$ the residual formal character is
$\omega$ times a nontrivial unramified character, whereas at
$\bar{\mathfrak p}$ it is unramified, nontrivial. Here $\omega$ is
the cyclotomic character and nontriviality follows from the good
ordinary non-anomaly used in R8. At $\mathfrak p$ local duality
and the Euler characteristic give $\dim H^1(K_\mathfrak p,\xi_d)=1$.
The finite classes occupy that line: reduction has prime-to-$p$
order and the local point group has $\mathbf Z_p$-rank one, so its
residual Kummer image is one-dimensional, in the formal axis.
At $\bar{\mathfrak p}$ the finite line of the full elliptic curve
is in the conjugate formal summand, so the $\xi_d$ finite subgroup
vanishes. The unramified subgroup for $\xi_d$ there is zero because
Frobenius minus one is invertible. Thus the required $\xi_d$-classes
are all classes unramified outside the single prime $\mathfrak p$.
At bad primes requiring unramifiedness agrees with the zero local
cohomology already checked.

Inertia at $\mathfrak p$ surjects onto the full $\mathbf F_p^\times$
of $\xi_d$, so $F_d/K$ is cyclic of degree $p-1$, totally ramified
at $\mathfrak p$. Its unique prime there will be denoted $P_d$.
Restriction to $F_d$ and taking $\mathrm{Gal}(F_d/K)$-equivariant
homomorphisms are inverse by prime-to-$p$ descent, also locally on
inertia. Thus the group in question is the group of $\xi_d$-valued
equivariant characters of the maximal abelian pro-$p$ extension of
$F_d$ unramified outside $P_d$.

## The exact conductor cutoff

Let $T$ generate $E_d[\mathfrak p]$ and take its formal parameter $z$.
This parameter is a uniformizer at $P_d$: in the ordinary height-one
formal group the first coefficient after the linear term of
$[\pi](X)$ that becomes a unit is the degree-$p$ coefficient, for a
generator $\pi$ of $\mathfrak p$; the intermediate coefficients
are divisible by $\pi$. Equivalently the Newton polygon of
$[\pi](X)/X$ gives valuation $1/(p-1)$ for every nonzero
$\mathfrak p$-division parameter. For $\sigma\in\mathrm{Gal}(F_d/K)$,
$\sigma z/z\equiv\xi_d(\sigma)\pmod{P_d}$ by the linear term of
the formal multiplication law. Hence with $U^j=1+P_d^j$ the group
$U^1/U^2$ is $E_d[\mathfrak p]$ as a Galois module. The residue
multiplicative group has order prime to $p$.

Local class field theory and prime-to-$p$ restriction identify
$\operatorname{Hom}_{\mathrm{Gal}(F_d/K)}(F_{d,P_d}^\times,E_d[\mathfrak p])$
with the one-dimensional local $H^1$ above. The unramified part
is zero. A nonzero equivariant linear functional on $U^1/U^2$
extends to a character of $F_{d,P_d}^\times/U^2$: first extend
across the residue units and a uniformizer, and average over the
prime-to-$p$ local Galois group. Consequently every possible
equivariant local character kills $U^2$. Class field theory proves
(1) first with $F_d$, its own $\mathrm{Gal}(F_d/K)$ and $P_d^2$.
This cutoff retains the ramified global usual classes when present.

The twist identity is $\xi_b=\eta\xi_a$, and $\eta$ is independent
of $\xi_a$, since $\eta$ ramifies above 73 where $\xi_a$ is
unramified. Therefore $L=F_a(\sqrt{30003})$ and
$\mathrm{Gal}(L/K)=\mathbf F_p^\times\times\{1,-1\}$ in coordinates
$(\xi_a,\eta)$. The common square $\xi_a^2=\xi_b^2=\xi_1^2$ cuts out
$F_a\cap F_b$. The involution $\tau=(-1,1)$ fixes $B$, with
$L/B$ quadratic. The extensions $L/F_d$ are unramified at the
primes over $\mathfrak p$ because their only additional character
is $\eta$, unramified there. Over either $F_d$, prime-to-$p$
descent of the two eigenspaces and unramified base change at
$P_d$ preserve the conductor-$2$ cutoff: local norms send
$1+\mathfrak P^2$ into $1+P_d^2$, and the base inclusion followed
by norm is the local degree $1$ or $2$. This proves (1).

## Relative ordinary and shallow ray class numbers

At the primes of $L$ above $\mathfrak p$ the inertia subgroup is
$\mathbf F_p^\times\times\{1\}$, containing $\tau$. The residue
fields collectively have degree two over $\mathbf F_p$. The
$p$-Sylow subgroup of the ray residue group is
$\prod_{\mathfrak P} (1+\mathfrak P)/(1+\mathfrak P^2)$, hence
has order $p^2$. The element $\tau$ acts by $-1$ on this group:
the formal uniformizer from $F_a$ is still a uniformizer in the
unramified local base change and $\tau$ acts trivially on the
residue field. The ray class exact sequence therefore gives
$$
 v_p(h_\mathfrak m(L)/h(L))=2-u_p.
$$
Its $\tau$-invariant $p$-primary part is the ordinary
$\mathrm{Cl}(L)[p^\infty]^+$. Extension of ideals and norm
identify the latter with $\mathrm{Cl}(B)[p^\infty]$, since their
compositions are $2$ and $1+\tau$ and $p$ is odd. Thus the whole
$p$-part of $h_\mathfrak m(L)/h(B)$ is the order of the minus ray
class group. The two distinct characters in (1) both take $\tau$
to $-1$. By semisimplicity modulo $p$ their dimensions add in
this quotient. This proves (2).

Each $s_d$ is even by the parity theorem already applied to the
two original root signs, and $s_d\ge2$ by the original rank. If
$s_a+s_b\le7$, at least one $s_d=2$, and the usual Kummer sequence
gives $\Sha(E_d)[p]=0$, hence $\Sha(E_d)[p^\infty]=0$.
The ordinary class-number consequence with bound five already follows
directly from the earlier [common-field R1](../../Astra-2Sha-a091f83b-20261203/results/R1-one-common-division-field-class-group.md): a nonzero primary
group for both curves forces three copies of each distinct character
in the ordinary minus part. The additional identification here is the
exact modulus-squared eigenspace and the global-unit correction in (2).

In particular the ordinary-class comparison in De–Majumdar–Mondal,
Theorem 2.4, loses precisely the image at $P_d$ of (1).
Equivariant unramified characters vanish locally at $P_d$ because the
residue quotient has trivial action and the target has nontrivial
tame inertia. Thus in their notation $r_d=s_d-e_d$, where $e_d$ is
the dimension of the original residual global localization, either
zero or one. The ordinary subgroup and the complementary conductor-two
possibility reproduce their $r_d\le s_d\le r_d+1$.
[De–Majumdar–Mondal, Theorem 2.4 and its proof](https://arxiv.org/html/2412.13022v1#S2)

The arithmetic remaining for the class-number route is a bound along
infinitely many split rational primes. The paper of Yager tests the
existence of extra one-prime-ramified quotients in each $F_d$;
here each such field already has at least two independent quotients
of its specified nontrivial character. His regularity criterion
alone supplies no such quantitative upper bound.
[Yager, original Theorem 3 and Corollary 8](https://www.numdam.org/article/CM_1982__47_1_31_0.pdf)

## The supersingular local line and the same conductor

Now let $p\gg1$ be inert in $K$. Set $\mathfrak p=p\mathcal O_K$,
$k=\mathbf F_{p^2}$, $q=p^2$, $K_v=K_\mathfrak p$. Let
$\xi_d$ be the actual $k^\times$-character on $E_d[p]$ over $K$.
Keep $F_d,L,B$ and $\mathfrak m$ as before with this character.
Then
$$
 \mathrm{Sel}_p(E_d/\mathbf Q)\otimes_{\mathbf F_p} k
 \simeq \operatorname{Hom}_{\mathrm{Gal}(L/K)}
              (\mathrm{Cl}_\mathfrak m(L),E_d[p]).                 \tag{3}
$$
Here the right side consists of homomorphisms of abelian groups and
is a $k$-space through the target. The modulus is again exponent
two, now at both primes of $L$ above $p$.

To prove the local assertion, write $H=K_v(E_d[p])$ and use its
actual good supersingular formal group. For nonzero $T\in E_d[p]$,
all the torsion reduces to the origin, and the height-two Newton
polygon gives $v_{K_v}(z(T))=1/(q-1)$ in the formal parameter $z$.
Indeed $[p](X)$ has linear coefficient $p$, coefficients of degrees
from $2$ through $q-1$ divisible by $p$, and a unit coefficient at
degree $q$. The extension generated by $T$ is of degree at most
$q-1$ because of the CM Galois action. It is therefore totally
ramified of that exact degree and is $H$: $T$ generates all $E_d[p]$
as a $k$-module. Thus $\mathrm{Gal}(H/K_v)=k^\times$ and $z(T)$
is a uniformizer. On $U^1/U^2\simeq k$ the action is precisely
$\xi_d$, by the linear term of the formal endomorphism multiplying
$T$ by a given $k^\times$ scalar. The endomorphism ring of this
$\mathbf F_p[k^\times]$-module is $k$. Consequently the
$k$-dimension of local equivariant characters of conductor at most
two is exactly one. Indeed the residue units have prime-to-$p$
order, there is no unramified equivariant character, and a
functional on the units modulo $U^2$ extends after averaging.

It remains to identify which one-dimensional subspace this is in
the two-dimensional local cohomology. Take $P$ in the formal group
over $K_v$ with $v_{K_v}(z(P))=1$, and choose $Y$ with $pY=P$.
It reduces to the origin as well. The same Newton polygon, with
constant coefficient $-z(P)$, gives $v_{K_v}(z(Y))=1/q$ (one may
equally use Weierstrass preparation). Thus $K_v(Y)/K_v$ is totally
ramified of degree $q$, the upper bound being the number of divisions
of $P$. In $N=H(Y)$ the denominator valuations $q$ and $q-1$
force the ramification degree to be at least $q(q-1)$, the upper
bound for the entire degree. In particular $N/H$ is totally
ramified Galois of degree $q$, acting on $Y$ by all translations
by $E_d[p]$. Normalize $v_N$ to be integral. Then
$v_N(z(T))=q,\ v_N(z(Y))=q-1$ and
$\varpi=z(T)/z(Y)$ is a uniformizer. For $\sigma\ne1$ over $H$,
$z(\sigma Y)-z(Y)$ has valuation $q$: in the integral formal group
law $F(X,Z)-X=Z(1+X\cdot A(X,Z))$, with $A$ integral, and
$\sigma Y=Y+T_\sigma$ for nonzero $T_\sigma$. Hence
$$
 v_N(\sigma\varpi-\varpi)=q+q-2(q-1)=2 .
$$
Every nontrivial element therefore has the same ramification
break one. Upper and lower breaks are equal here, so the
nontrivial Kummer extension has conductor exactly two, in the
abelian local class field convention. The local finite Kummer
subgroup has $k$-dimension one: the reduction over $k$ has order
$(p+1)^2$, and the formal logarithm identifies the local principal
point group with $p\mathcal O_{K_v}$. Our $P$ is primitive in it.
This proves that the finite Kummer subgroup is exactly the local
equivariant conductor-at-most-two line, including its marking as
the original finite subgroup.

Finally $E_d[p]\otimes_{\mathbf F_p} k$ over $\mathbf Q$ is induced
from $\xi_d$ over $K$, since the two embeddings of $k$ give
$\xi_d,\xi_d^p$, exchanged by complex conjugation. Shapiro
restricted to finite local Kummer images follows by the same
prime-to-$p$ quadratic base change and coefficient projections as
in the split case. Explicitly at the inert place the original
$\mathbf Q_p$ point line spans the full finite $k$-line over
$K_v$: a formal parameter of valuation one over $\mathbf Q_p$ is
still primitive over the unramified quadratic extension. Away from
$p$ the bad groups vanish and the good local conditions are
unramified. This proves (3) first over $F_d$. The independent
quadratic extension from $\eta$ is split at $v$, since every
rational $p$-adic unit has square residue over $k$ and $p$ is odd.
Thus the same local condition and conductor at both primes
survive descent to the common field $L$.

The group $\mathrm{Gal}(L/K)=k^\times\times\{1,-1\}$, with
$\tau=(-1,1)$ as before. The two $\mathbf F_p$-irreducible
representations $E_a[p],E_b[p]$ over $K$ are distinct since $\eta$
is independent of $\xi_a$. They have dimension two over $\mathbf
F_p$ and endomorphism ring $k$. The same ray sequence now gives
$$
 2(s_a+s_b)\le v_p(h_\mathfrak m(L)/h(B))
             =v_p(h(L)/h(B))+4-u_p ,
$$
where the two residue fields of $L$ at $p$ both have order $p^2$
and $u_p$ is again the $\mathbf F_p$-dimension of the global-unit
image in the $p$-part of the ray residues. The ordinary class
number threshold from this inequality is also implicit in the
earlier common-field R1. The conductor calculation in (3) retains
the original supersingular finite line. The supersingular case of
De–Majumdar–Mondal, Theorem 2.3, cites Rubin's same ordinary
class-group inequality; the one-dimensional difference is its
possible conductor-two contribution here.


**Scope.** Both local identifications concern the usual original Kummer images. The ordinary class-number thresholds are credited above to the earlier common-field result. No estimate for these specified ray components along infinitely many varying primes is proved here.
