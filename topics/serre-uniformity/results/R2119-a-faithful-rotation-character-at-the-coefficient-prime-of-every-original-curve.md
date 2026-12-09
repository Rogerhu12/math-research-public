# A faithful rotation character from the coefficient-prime first neighborhood on every original curve

**Status: proved.** Session Astra-serre-272e3495-20261206.

Let $E/\mathbf Q$ be non-CM. Let $p>37$ be any actual nonsplit-normalizer prime, $D=\mathbf Q(\mathbf P E[p])$, $K$ its rotation field, $C=\operatorname{Gal}(D/K)$, and $n=p+1$. [Furiò–Lombardo, Theorem 1.5](https://arxiv.org/pdf/2305.17780), identifies $C$ with the full group $\mathbf F_{p^2}^{\times}/\mathbf F_p^\times$ acting regularly on the lines $U\subset E[p]$. Set $M=\mathbf Q(\sqrt{-3})$, take $\epsilon=\pm1$ congruent to $p\bmod6$, and use the actual points

$$
 B:y^2=x^3-1728\Delta^\epsilon,\qquad
 Y_U=(c_{4,U}/a_U^2,c_{6,U}/a_U^3)\in B(\mathbf Q(U)),\qquad
 a_U^6=\Delta_U/\Delta^\epsilon

$$
of the [rational marked-neighbor theorem](../notes/2026-12-08-a-rational-quadratic-mordell-twist-from-all-original-isogeny-neighbors.md). Here $\Delta$ is an original rational Weierstrass discriminant. The eta normalization gives $gY_U=Y_{gU}$. Let $V=\mathbf Q[C]Y_{U_0}\subset B(D)\otimes\mathbf Q$. For CM coefficients let $V_M$ be the $M$-span in $B(DM)\otimes\mathbf Q$, acting by rotations which fix $M$. When $K\ne M$, $M\cap D=\mathbf Q$ by the actual quadratic-field computation in [the two-value theorem, §4](R2119-two-prescribed-character-values-can-be-avoided-at-every-original-pole.md). When $K=M$, rotations already fix $M$.

**Theorem.** Every primitive character of order $n$ occurs in $V\otimes\overline{\mathbf Q}$, at every such $p$, including integral $J=j(E)$. In each fixed CM coefficient type there is an actual occurring primitive character and its entire conjugacy orbit over $M$. When $K\ne M$ all primitive characters occur in either fixed type. There is no condition on the size of $J$, its $p$-adic reduction, the number of contact primes, or $\omega(p+1)$.

The character detected in the CM type can be specified intrinsically at $p$. Fix an embedding at $p$, the residual embedding of $M$ supplied by its action on the tangent to $B_{-1728}$, and a marking of the lines by $C$ based at $U_0$. Identify $E[p]$ with a scalar multiple of $\mathbf F_{p^2}$ by the first formal parameter on a good model, as in (1) below. For $c\in C$ choose a linear Cartan lift and let $x_c\in\mathbf F_{p^2}^{\times}$ be its multiplier in this identification. Then the Teichmüller lift of $c\mapsto x_c^{p-1}$ occurs for the usual action $cY_{U}=Y_{cU}$. With the convention that a Fourier sum has coefficients $\chi(c)$, the sum detecting this character uses its inverse. One embedding at $p$ and one coefficient type are used throughout.

In particular $\dim_{\mathbf Q}V\ge\varphi(p+1)$, and the rank over the line field $\mathbf Q(U)$ is at least $\varphi(p+1)/2$ for each $U$. These bounds include isolated primes and need no other exceptional level. A primitive $M$-orbit may have size $\varphi(n)/2$ when $K=M$. Simultaneous occurrence of both such orbits in one CM type is a separate question.

[R2021, §1](R2021-first-supersingular-layer-and-all-primitive-level-81-positive-central-zeros.md) already used the coefficient-prime first layer for a good quadratic twist, when $6\mid v_p(\Delta)$. We compare all line differentials in a single supersingular special fiber. This comparison also determines the first coefficients on different inertia orbits when the actual inertia is an index-three subgroup of $C$. The [short-sum theorem](R2119-large-fields-for-short-sums-of-original-neighbors-and-simultaneous-primary-support.md) had previously forced primitive order for bounded $\omega(n)$ at sufficiently large $p$, including its further short-sum conclusions. The support of the Fourier transform at an individual prime dividing $\operatorname{den}J$ is a different quantity.

## 1. A simultaneous residue coordinate on the genuine lines

Work inside an algebraic closure of $\mathbf Q_p$, normalizing $v(p)=1$, and enlarge the unramified base as necessary. Write $W=W(\overline{\mathbf F}_p)$. The local proof in [R294, (294.24)–(294.33)](R294-cartan-scalars-hasse-vanishing-and-exact-inertia.md) supplies a good supersingular model over the tame good-reduction field (an unramified extension followed by ramification dividing twelve suffices). Every nonzero $P\in E[p]$ reduces to the origin and a formal coordinate $t$ there has $v(t(P))=1/(p^2-1)$. For a fixed element $\varpi$ of that valuation it supplies

$$
 \ell:E[p]\longrightarrow\overline{\mathbf F}_p,\qquad
 P\longmapsto\overline{t(P)/\varpi},\qquad
 \ell(E[p])=\rho\,\mathbf F_{p^2},\quad\rho\ne0.                 \tag{1}

$$
This is an $\mathbf F_p$-linear injection. In these coordinates the original inertia acts by scalars in $\mathbf F_{p^2}^{\times}$ and contains a nonrational scalar. Changing the good formal coordinate multiplies $\ell$ by one residual unit, independent of $P$. To see the relation with the coordinates of R294, its original rational parameter is the good parameter divided by the fixed source scaling $u$; replacing its denominator by our $\varpi$ of valuation $1/(p^2-1)$ changes the residues by a common factor.

The $\mathbf F_p$-linear centralizer of the nonrational scalar in (1) is exactly multiplication by $\mathbf F_{p^2}$. Therefore **every** original Cartan lift acts on (1) by multiplication, even when it has no lift in the local decomposition group. This is a linear-algebra statement about the same set $E[p]$ and the same fixed embedding, independent of any attempt to apply nonlocal Galois elements to $p$-adic coordinates. For nonzero $P_U\in U$, the value $\ell(P_U)^{p-1}$ depends only on $U$. On the full $C$-orbit it is a nonzero constant times the faithful character $\bar\vartheta(c)=x_c^{p-1}$.

## 2. One marked formal disk for every quotient

Fix a prime-to-$p$ full level-six source basis, using an unramified extension after good reduction. Transport it by each degree-$p$ quotient $f_U:E\to E_U$. The Weil pairing of every target basis is the same $p$-th power of the source value; a single change of convention may be used for all targets. Over an extension containing the kernels the morphisms extend to their good models, with finite flat degree $p$. Indeed the schematic closure of the subgroup is finite flat, and the quotient has good reduction. On the common supersingular source fiber the Frobenius kernel is the unique rank-$p$ subgroup scheme: the supersingular $p$-kernel has a unique $\alpha_p$ and no étale or multiplicative subgroup. Every reduced $f_U$ thus identifies with the same relative Frobenius to the same marked target fiber. Full level six removes automorphisms, so the common identification includes the isogeny itself, as well as its dual. Every target section specializes to one point of the fine smooth level-six curve. Choose a common local trivialization of its Hodge line and formal group parameter on the universal target disk. Fix one parameter and differential on the source. In these choices the reduced power series of $f_U$, and those of its dual $g_U$, are independent of $U$.

We verify compatibility with the eta marking, including the possible sixth-root phase. The weight-two section $s_6=\eta^4$ on full level six has $s_6^6=\Delta$ in the chosen invariant-differential convention. Its multiplier factors through level six: the cubic quotient of $\mathrm{SL}_2(\mathbf F_3)$ and the sign quotient of $\mathrm{SL}_2(\mathbf F_2)$ together give the multiplier on $T,S$, which generate $\mathrm{SL}_2(\mathbf Z)$. On the smooth elliptic locus this root of a unit extends as a unit after trivializing the differential: the smooth integral full-level model is normal, and the root and its inverse are integral there. Choose the normalization on the target pairing component once. On pairs of such source and transported target markings,

$$
                a_U\,s_6(E)^\epsilon/s_6(E_U)

$$
is a sixth root of unity, with the quotient differential pulling back to the chosen differential on $E$. The full-level-six, cyclic-$p$-subgroup modular curve on the given pairing component is geometrically connected in characteristic zero: $\Gamma(6)$ surjects modulo $p$ onto $\mathrm{SL}_2(\mathbf F_p)$ by CRT, so it is transitive on the $p$-lines. Consequently the sixth root is **constant for all $U$**. Equivalently one can use the two transported modular functions $E_4/\eta^8,E_6/\eta^{12}$ on the same component as in [R2020's marking proof, §1](../notes/2026-12-06-the-rational-level-six-cm-neighbors-and-an-all-curves-height-alternative.md). Changing the target differential multiplies $s_6,c_4,c_6$ with their respective weights $2,4,6$; it leaves the two normalized coordinates unchanged. Thus after dividing the coordinates on $B$ by the square and cube of a fixed $\Delta^{\epsilon/6}$, all the actual $Y_U$ go, up to **one common** deck automorphism, to the points of

$$
          B^0:y^2=x^3-1728,\qquad
          (x,y)=(c_4(E_U)/s_6(E_U)^2,c_6(E_U)/s_6(E_U)^3)

$$
on the same target disk. In particular they have the same reduction. Denote these points by $P_U$.

The map from the full-level disk to this $B^0$ disk has unit tangent. One verification works at $j=0,1728$ too. The elliptic family with $c_4=x,c_6=y,\Delta=1$ defines a map $B^0\to\mathcal M_{1,1}$. Over $W$ it is étale as a map to the stack: specifying a differential with discriminant one over a given good elliptic family is an étale $\mu_{12}$-torsor, and its invariants determine the short model because $2,3$ are units. Hence the Hasse invariant in this differential has simple zeros on $B^0$, by the simple zero theorem on the moduli stack with prime-to-$p$ level; equivalently use the parameter criterion in [Buzzard, *Analytic continuation of overconvergent eigenforms*, §3, Theorem 3.3 and its preceding simple-zero statement on pp. 7–8](https://www.ma.imperial.ac.uk/~buzzard/maths/research/papers/wild6.pdf). Source and target Hodge trivializations on the fine disk differ from the discriminant-one trivialization by analytic units, after an étale choice of a differential. At a supersingular zero this changes the first residue coefficient of the Hasse parameter by a common nonzero scalar. All the arguments concern a smooth disk above the stack; the coarse $j$ coordinate itself can have zero tangent.

## 3. The quotient differential and the first Hasse coefficient

Replace the source and target formal parameters by their truncated logarithms through degree $p-1$. This is an integral change with unit derivative because only $1,\ldots,p-1$ are used as denominators; the invariant differential may be normalized to have coefficient one at the origin. Every homomorphism in these coordinates is linear through degree $p-1$, by the logarithm identity in characteristic zero and comparison of coefficients. This change may be made over the universal target disk and is the same prescription for every $U$. Write

$$
 f_U(T)=A_U T+b_U T^p+O(T^{p+1}),\qquad
 g_U(T)=(p/A_U) T+b'_U T^p+O(T^{p+1}).

$$
Both $b_U,b'_U$ are units, with respective residues $b,b'$ independent of $U$. In fact the common special isogeny and its dual both have inseparable degree $p$ on this supersingular fiber, so their leading formal terms have degree exactly $p$. The dual is common because it is the dual of the common reduced isogeny under the same marked target identifications.

In a finite complete local extension containing $E[p]$, Weierstrass preparation applied to $f_U(T)$ gives the monic prepared polynomial $\prod_{P\in U}(T-t(P))$ of degree $p$. All its roots are in the maximal ideal and are distinct in characteristic zero. Its unit factor has constant coefficient reducing to $b$, by reduction of the prepared polynomial to $T^p$. Thus

$$
 v(A_U)=\frac1n,\qquad
 \overline{A_U/\varpi^{p-1}}
    =b\!\prod_{P\in U\setminus\{0\}}\ell(P)
    =-b\,\ell(P_U)^{p-1}.                                          \tag{2}

$$
The sign from differentiating the prepared polynomial is positive since $p-1$ is even. In the last equality the product of the nonzero elements of $\mathbf F_p$ is $-1$. The parameter change from §1 can be absorbed in the choice of $\ell$.

On the **target** the multiplication series is $f_U\circ g_U$, so its coefficient of $T^p$ is exactly

$$
                     H_U=A_U b'_U+b_U(p/A_U)^p.                    \tag{3}

$$
The second term has valuation $p(1-1/n)>1/n$. In the chosen parameter the $T^p$ coefficient of multiplication by $p$, reduced modulo $p$ on the whole local base, is the Hasse scalar for its tangent basis. Indeed in characteristic $p$ it is relative Frobenius followed by Verschiebung, and the first term is the linear coefficient of Verschiebung. The normalized parameter has unchanged derivative, including after reduction. Hence $H_U$ is the value of a single integral lift on the common smooth target disk. In particular the simple zero on the special disk is the one used in §2. Equation (3) independently gives $v(H_U)=1/n$, in agreement with Buzzard, Theorem 3.3(vi), on quotients of too-supersingular curves. We use the stronger simultaneous leading coefficient, which a valuation alone does not give.

Choose a $W$-lift $P_*$ of the common special point on $B^0$, and a fixed parameter $z$ at the origin of $B^0$. With the identifications of §2, $Z=z(P-P_*)$ is a parameter on the target disk. The expansion of the Hasse lift has constant in $pW$, linear term a unit, and higher integral terms. A change of Hodge trivialization multiplies the mod-$p$ class by a unit on the same disk, and has just the effect of the same nonzero residual multiplier in its linear coefficient. Since the valuation in (3) is $<1$, the parameter $Z_U=z(P_U-P_*)$ has $v(Z_U)=1/n$. Equations (1)–(3) give one nonzero $\lambda\in\overline{\mathbf F}_p^\times$ with

$$
   \overline{Z_U/\varpi^{p-1}}
       =\lambda\,\ell(P_U^{\rm ker})^{p-1}
             \quad(U\subset E[p]),                                  \tag{4}

$$
where $P_U^{\rm ker}$ denotes any nonzero generator in the source kernel. Thus on the whole regular $C$-set the first quotient function in (4) is $\lambda'\bar\vartheta(c)$ for one $\lambda'\ne0$. This compares all $n$ values, also the relative phases between distinct inertia orbits. No application of a global rotation to a $p$-adic uniformizer has been made.

## 4. Passing the first quotient to actual Mordell–Weil support

Let $\vartheta$ be the Teichmüller lift of $\bar\vartheta$. Identify the complex or algebraic coefficient orbit over $M$ using the chosen prime at $p$ and the embedding of $\mathcal O_M$ given by its differential on $B^0$. If $\mathfrak o$ is the orbit of $\vartheta$ over $M$, write $e_{\mathfrak o}$ for its character idempotent in $M[C]$, with $e_\chi=(1/n)\sum_{c\in C}\chi(c)^{-1}c$. Then $n e_{\mathfrak o}\in\mathcal O_M[C]$ and its coefficients have sum zero. Apply this integral endomorphism combination to $Y_{U_0}$, and transport to $B^0$. On each summand one may subtract $P_*$, since the coefficients have sum zero as elements of $\mathcal O_M$. Endomorphisms by $\mathcal O_M$ are integral on the good curve and act on the first formal group quotient by their differentials. The group law on that quotient is additive. Hence the first coefficient of the resulting point, divided by $\varpi^{p-1}$, is $n\lambda'\ne0$ in residue characteristic $p$: orthogonality gives $n$ for the unique character whose reduction is $\bar\vartheta$, and zero for the others. Distinct $n$-th roots have distinct reductions.

This formal point cannot be torsion. For this last assertion a uniformizer for the *source torsion generators* used in (1) is not adjoined to the field of the output. The output is a linear combination of points already defined over the line fields, then transported by a fixed sixth root and CM units. Its local ramification index divides $\operatorname{lcm}(n,6)$ over the unramified base: projective inertia at $p$ lies in $C$ and is tame, while the sixth-root twist has tame index dividing six; unramified base change is harmless here. Even keeping the good source and level-six markings only increases this to a divisor of $\operatorname{lcm}(n,12)$. At $p>37$ neither $p-1$ nor $p^2-1$ divides this least common multiple. For example $p-1\mid12(p+1)$ would imply $p-1\mid24$. In an unramified good model for a one-dimensional elliptic formal group of special height $s=1$ or $2$, a nonzero $p$-torsion parameter has valuation $1/(p^s-1)$. This follows from the Newton polygon of $[p](T)/T$, with constant $p$, all coefficients before $T^{p^s-1}$ divisible by $p$, and that coefficient a unit. Such a parameter cannot belong to the field of the output. A formal group has no nonzero prime-to-$p$ torsion. This argument works for ordinary and supersingular $B^0$. In particular it does not approximate an ordinary formal logarithm at a radius outside its isometry disk.

We have proved $e_{\mathfrak o}Y_{U_0}\ne0$. The field $M[C] e_{\mathfrak o}$ acts faithfully on its nonzero submodule, so all the members of the coefficient orbit occur. The conjugate CM type has the conjugate calculation with a faithful character too. Rational conjugacy, or just restriction of scalars and the rational cyclic module, gives every primitive character in $V\otimes\overline{\mathbf Q}$. For $K\ne M$ the rational descent $V_M=M\otimes_{\mathbf Q}V$ of the two-value theorem gives every primitive character within each type. In the line field use the actual reflection fixing $U$. On the primitive rational subspace this reflection interchanges each pair $\chi,\chi^{-1}$, with no self-inverse member, so its invariant dimension is $\varphi(n)/2$. This also proves the line-field formula for every conjugate field.

## 5. Two consumers at the original input

First take any prime $\ell\ge5$ with $\ell^a\parallel n$, put $m=n/\ell^a$, $H=C[\ell^a]$, $F=D^H$, $T=C/H$, and let $z$ be the unique order-two element of $T$. For all original $E,J,p$ above,

$$
                       \dim_{\mathbf F_\ell}
                        \operatorname{Sel}_\ell(B/F)^{z=-1}
                             \ \ge\ \varphi(m).                      \tag{5}

$$
Indeed every primitive character of the prime-to-$\ell$ cyclic complement $T$ is the restriction of a primitive $C$-character. In the full Mordell–Weil group over $D$ these components have positive characteristic-zero rank by the theorem. Over the integers of a finite unramified $\ell$-adic splitting field the $T$-idempotents are integral. On the saturated Mordell–Weil lattice modulo torsion the relevant summands have positive rank, hence nonzero reduction. The full group modulo $\ell$ surjects onto this reduction, and applying the integral $T$-idempotents preserves surjectivity. After the Kummer injection, the nonzero summands in $\operatorname{Sel}_\ell(B/D)$ each have nonzero $H$-invariants: an $\ell$-group acting on a nonzero vector space in characteristic $\ell$ has a nonzero fixed vector. Every primitive character of this even $m$ is minus on $z$. The exact minus-space restriction isomorphism of [the full two-primary Selmer theorem](R2119-the-full-two-primary-selmer-support-at-every-original-prime.md) gives (5). Scalar extension preserves dimensions and commutes with taking these invariants. Thus the earlier geometric condition on the factor count of $m$ for this particular primitive $T$-bound is removed.

Second suppose $K=M,\ \Delta=-3s^2$, and every pole of $J$ outside six has order divisible by three. Use precisely the two genuine conductor supports of [the faithful orientation theorem, §§2–4](R2119-faithful-cubic-orientations-at-every-actual-eisenstein-prime-including-a-bad-coefficient.md). In that theorem choose its faithful rotation character $\gamma=\vartheta$ with the CM type used above. In the convention that the eigenvalue of a point is $\vartheta$, the finite factor in the associated CM twist is $\vartheta^{-1}$: tensoring the $\vartheta$-eigenvector with the inverse puts it in the invariant space. Equivalently one can fix the label by requiring that its character idempotent on points be $e_{\mathfrak o}$, thereby handling simultaneous dual conventions. Denote by $r$ the resulting faithful cubic label of this odd, primitive orbit ($r=-1\bmod3$ with $\gamma=\vartheta$ and the inverse convention just specified). Write $U_r$ for the product of $q\ge5,\ q\ne p$ where the cubic part of this twist stays ramified, and take $Z_r,e_{3,r}$ as in that theorem. Its full root sign on the detected orbit is $Z_r(-1)^{1+e_{3,r}}$, and its exact prime-to-$p$ conductor scale is $\asymp U_r$. Therefore, **if this particular sign is $+1$**, for every fixed $\eta>0$

$$
                              p\ll_\eta (1+U_r)^{1+\eta}.            \tag{6}

$$
In fact the [unrestricted-factor-count primitive mean](R2119-primitive-central-values-without-a-prime-factor-count-on-the-actual-rotation-order.md) would otherwise give rank zero for this very coefficient orbit, contradicting (4). Its constants are effective. This implication does not require any lower bound on $h(J)$, any denominator, any bound on $\omega(n)$, or good reduction at the original coefficient. In particular a bounded surviving support on the forced positive orbit bounds the individual $p$ even if the opposite cubic support tends to infinity. An opposite positive orientation, or a positive sign available only on an even-exponent family, need not be the orbit selected by (4). Negative-sign multiplicity one is compatible with a single true vector. Arbitrarily large surviving conductor and general fields $K$ therefore remain in the absolute problem.
