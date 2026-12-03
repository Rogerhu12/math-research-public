# R22 — The exact local contribution to the angular class-group multiplicity defect

Use the type-filtered ray field $R_p/D$ from the [two-layer estimate](R19-two-layer-ray-class-bounds-for-both-original-usual-selmer-dimensions.md),
$G=\mathrm{Gal}(R_p/\mathbf Q)$ and $M=T'_1$. Let $e_d\in\{0,1\}$
be the dimension of the local image at $p$ of the whole usual
$\mathrm{Sel}_p(E_d)$ and $t_d=s_d+1-e_d$. At a good prime
outside the fixed exceptional set, put
$$
 \delta_p=\begin{cases}
 1 & p\equiv1\bmod4,\ (\frac{30003}{p})=-1,\ e_a=e_b,\\
 1 & p\equiv3\bmod4,\ e_a\ne e_b,\\
 0 & \text{otherwise}.
 \end{cases}
$$
Then there is a canonical compact-support map from the kernel of the
finite old-place localization on $H^2(G,M)$, with image dimension
$\epsilon_p\in\{0,1\}$, and
$$
                  M_p=t_at_b-\delta_p-\epsilon_p .                 \tag{1}
$$
The locally computed term is the rank of the *finite-group* localization
map. The compact image in (1) still requires global arithmetic.

## The one potentially nonzero local matrix entry

Write $P=\mathrm{Gal}(R_p/D)\simeq V_a^{t_a}\oplus V_b^{t_b}$.
The global $H^2(G,M)$ has the basis of mixed angular cups of the two
relaxed spaces as in the class-group proof. Choose bases with the
strict kernel first, leaving one index on each side. Locally at each
bad prime other than $p$, $R_p/D$ is split and the decomposition
quotient has order prime to $p$. The real place is harmless. At $p$,
restriction on $H^2$ from the finite decomposition group $G_w$ to the
local translation kernel $P_w$ is injective, since the residual
torsion quotient $\Delta_w$ has order prime to $p$.

The restriction of each coordinate cup to $P_w$ is bilinear in its
two Kummer characters. Its class vanishes exactly when its alternating
part vanishes: for a symmetric bilinear function $b$ on this
elementary abelian group, $-b(v,v)/2$ has coboundary $b$. A
coboundary on an abelian group with trivial coefficients is symmetric.
A strict endpoint has identically zero character on $P_w$.
Consequently only the one pair of non-strict relaxed local lines
can contribute, and its rank is either zero or one.

For either elliptic curve the local Weil cup on $H^1(\mathbf Q_p,V_d)$
is a perfect **symmetric** bilinear form: the Weil skew sign and
the degree-one interchange sign cancel. It has dimension two and
a self-orthogonal finite line, so over odd $\mathbf F_p$ its
isotropic cone comprises exactly two distinct lines. The relaxed
global local image is a line as proved in the two-layer estimate.
It is isotropic by global reciprocity, because the old bad classes
are zero and the cup of two unramified classes is zero at all other
finite places away from $p$. It equals the finite line if $e_d=1$.
If $e_d=0$ it is the other line: a nonzero relaxed localization
lying in the finite subgroup would itself come from a usual class.

For $p$ split in the Gaussian field let $u$ denote the unramified
unit-root character of $E_1[p]$ and write $\omega$ for the residual
cyclotomic character. The two CM axes have characters
$\chi_d\omega/u$ (formal) and $\chi_d u$ (étale). Neither residual
unramified endpoint character is trivial by [R8](R8-integral-angular-kato-detector-and-original-compact-cups.md). Both axes have
one-dimensional local $H^1$ by local duality and Euler characteristic.
Each of these lines is isotropic, since the Weil pairing on one
axis vanishes. The usual finite line is the formal one: good ordinary
reduction is non-anomalous, so points modulo $p$ come from the
formal group, whose division cocycles take values on the connected
CM torsion axis. It follows that $e_d$ selects the formal or étale
axis according as it is one or zero.

The angular projection keeps the two equal-axis tensors and kills
the two opposite-axis tensors. Thus unequal choices give zero.
For equal choices and $(30003/p)=+1$, the two local curves are
isomorphic over $\mathbf Q_p$ by a CM-linear scaling; the local
lines become the same one-dimensional class space. The two characters
are proportional under that isomorphism, and their equal-axis
alternating projection is zero. For equal choices and $(30003/p)=-1$,
the chosen one-dimensional characters differ by the nontrivial
unramified quadratic character. Each local class remains nonzero
on the torsion kernel (the torsion quotient has order prime to $p$).
Their joint image is a subdirect product of two nonisomorphic
one-dimensional modules, hence is the whole product. Its angular
alternating projection is nonzero. This proves the split-prime rule.

For a Gaussian inert $p$ the two curves are always locally
isomorphic: if $b/a$ is nonsquare then $-b/a$ is square, and either
choice supplies $v\in\mathbf Q_p^\times$ with $v^4=(b/a)^2$.
The scaling by $v$ intertwines Gaussian multiplication over the
unramified quadratic extension, preserves Weil duality, and takes
the Kummer line to the Kummer line. If $e_a=e_b$, the local
classes are proportional after this isomorphism by the two-line
description. On the local translation group the resulting
alternating tensor has zero angular projection: after scalar
extension the CM isomorphism is diagonal, and the alternating
part has no equal-axis components. If $e_a\ne e_b$, the two
local classes on the common elliptic representation are linearly
independent. Its local residual action is absolutely irreducible
with scalar commutant, since niveau-two inertia supplies distinct
Cartan eigencharacters which Frobenius interchanges. Restriction
to the finite torsion kernel is injective on the two classes.
The joint translation image is the full direct sum of two copies
by irreducibility and scalar commutant. Its alternating mixed
tensor projects onto the angular module. This proves the inert rule.

## The remaining global bit

Let $U=\ker(H^2(G,M)\to\oplus_{v\in S} H^2(G_w,M))$, of dimension
$t_at_b-\delta_p$ by the local calculation. For a representative
of a class in $U$, choose local finite-group one-cochains at each
old place whose differential is its local restriction. They are
unique up to a local coboundary because $H^1(G_w,M)=0$ by the
local lemma in the exact single-pair class group proof, also valid
for the relaxed translation field. Inflating the global cochain
and these local one-cochains defines a compact-support class on
$G_{\mathbf Q,S}$. Changing representatives changes this tuple by
a compact coboundary, giving a canonical linear map. Its target
has dimension one by [R8](R8-integral-angular-kato-detector-and-original-compact-cups.md).

Its kernel equals the image of the injective $S$-split class-group
transgression. Indeed an equivariant $S$-split character produces
a global primitive whose restriction to the absolute local group
of $R_{p,w}$ is zero, so its restriction on the original local group
descends to a finite-group primitive (the differential is inflated
from the finite group). Conversely a compact trivialization gives
a global primitive whose restriction to the splitting group is
unramified and locally zero at $S$, since the chosen local
primitives are inflated finite-group cochains. This is the same
transgression computation as in R18, with the actual finite local primitives retained. Dimension
counting proves (1). The local term does not give the global
$\epsilon_p$ or an upper bound on $t_at_b$ for infinitely many $p$.
