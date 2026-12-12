# R2328 — Abelian and nonlinear covers of the four boundary curves and an exact two-prime detection of every residue

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-abelian-and-nonlinear-covers-of-the-four-boundary-curves-and-an-exact-two-prime-detection-of-every-residue.md)。以下保留全部证明正文。

# Abelian and nonlinear covers of the four boundary curves and an exact two-prime detection of every residue

Let $k=\mathbf Q$, $E=389\mathrm a1$, $P=(0,0)$, $U=E-\{O,P\}$, $A=E^2$. Take a sufficiently large study prime $p$ as in [R2324](../notes/2026-12-12-all-linear-isogeny-pullbacks-on-the-elliptic-square-have-exactly-the-order-of-their-visible-residues.md), with full $p$-adic image. Write $n=p^e$, $e\ge1$. We study geometrically connected finite covers of $A$ which are étale over $U^2$. Their geometric degree means the generic degree after base change to $\bar k$. Orders of geometric inertia are measured over the generic points of the four boundary curves on $A$. All fields in the geometric ramification calculation have residue characteristic zero.

* For geometrically abelian monodromy, inertia of order divisible by $n$ at even **one** boundary forces degree divisible by $n^3$. A single degree-$n^3$ cover over $\mathbf Q$ has inertia of order $n$ at **all four** boundaries and kills the full field class $z_A$ of R2304 for every original $\xi$ of order $n$.
* For arbitrary geometric monodromy, a cover of degree $n$ cannot be totally ramified at both a vertical and a horizontal boundary. There is nevertheless a geometrically connected cover over $\mathbf Q$ of degree $1296n$ which is unramified off the four boundaries and has index $n$ above every one of them. Its pullback of $z_A$ is horizontally unramified on every smooth proper model. Its possible unramified field value is a separate matter.
* For an abelian cover, the entire residual computation reduces to a combination of the two Abel–Jacobi maps and a single constant finite torsor. Before further pullback to that cover, a one-variable class from this torsor detects each original class of order $n$ with a Brauer residue of exact order $n$. Its rational local invariants can be supported on exactly two prescribed-Frobenius auxiliary primes, away from any given finite set, with opposite primitive values.

## The geometric abelian quotient with just one inertial constraint

Choose $q\in U(k)$ and use it to base the generalized Abel–Jacobi map $j:U\to G$ of the reduced modulus $O+P$, with $j(q)=0$. Its generalized Jacobian $G$ is an extension of $E$ by $\mathbf G_m$ with extension class $\pm P$. Indeed the missing-point torus parametrizes the ratio of the two fiber trivializations of a degree-zero line bundle, and that ratio on the Poincaré bundle gives $D_P=[P]-[O]$. The geometric abelian pro-$p$ fundamental group is the Tate module $T=T_pG$ and the inertia of either puncture generates its torus line, with opposite signs for the two punctures:
$$
         0\longrightarrow I=\mathbf Z_p(1)\longrightarrow T
                    \longrightarrow V=T_pE\longrightarrow0.          \tag{1}
$$
One can verify the identification under $j$ already on integral geometric first homology. The map on the proper two-dimensional lattice is the elliptic Abel map, of degree one. The loop about a missing point takes a generator to a generator of the extra circle of the torus by the two trivializations. These identify the two ends of the exact sequences. Comparison in characteristic zero and the geometrically defined Abel map give the identification, with Galois action, at every $p$-power level. Equivalently this is the abelian tame class-field description of the reduced-modulus generalized Jacobian in J.-P. Serre, *Groupes algébriques et corps de classes*, Chapter VI.

Over the full torsion field $k(E[p^\infty])$ the Galois action on (1) gives **all** homomorphisms $V\to I$ as shears. Via the Weil pairing the extension's shear is the Kummer cocycle of $\pm P$, as one sees from the dual finite $1$-motive $[\mathbf Z\xrightarrow{P}E]$. Its image on the torsion-field Galois group is a closed subgroup of $T_pE$, stable under $\mathrm{GL}_2(\mathbf Z_p)$. Reduction modulo $p$ is nonzero: otherwise the Kummer class of $P$ would inflate from $\mathrm{GL}_2(\mathbf Z_p)$, whose $H^1(-,E[p])$ is zero by the central element $-I$. Primitivity of $P$ excludes this. Simplicity modulo $p$ and Nakayama give all of $T_pE$.

Take a finite étale geometrically connected cover of $U^2$ with abelian geometric monodromy. The geometric group acts regularly, since a faithful transitive abelian permutation action is regular. Its $p$-part is a Galois-stable quotient of $T^2$. Consider the restriction to either factor, with open kernel $L_1\subset T$. If its inertia has $p$-order at least $n$, then $L_1\cap I\subset nI$. For $u\in L_1$, all shear differences $s(u)-u=f(\bar u)$ lie in $L_1\cap I$, for every $f\in\operatorname{Hom}(V,I)$. Thus $\bar u\in nV$, so $[V:\bar L_1]\ge n^2$ with divisibility by $n^2$. Multiplying by $[I:L_1\cap I]$ gives $n^3\mid[T:L_1]$, hence $n^3$ divides the degree of the original cover. Prime-to-$p$ factors in the monodromy group do not affect the argument.

The inverse image of $j(x)+j(y)$ under $[n]:G\to G$ is a $D=G[n]$-torsor on $U^2$. Its geometric monodromy is onto $D$ already by restriction to one factor, and its four puncture inertia images have order exactly $n$. Its generic degree is $|D|=n^3$. Taking the normalization over $A$ gives the asserted cover over $k$.

Here is a more precise quotient statement. Let $L\subset T^2$ be the open kernel associated with the $p$-part of any such geometrically abelian cover, and assume some inertia has order at least $n$ in this quotient. Then for some $a,b\in\mathbf Z$ with at least one a $p$-adic unit,
$$
                       (a,b)L\subset nT.                              \tag{2}
$$
Indeed $I^2/(L\cap I^2)$ admits a quotient of order $n$. Fix one, taking coefficients $(a,b)$ on the two copies of the identical cyclotomic line. These define a Galois-equivariant map $I^2\to I/nI$. The **same** shear $f$ acts on the two copies of $T$, so for $u=(u_1,u_2)\in L$ the shear differences imply
$$
            f(a\bar u_1+b\bar u_2)\in nI \quad\text{for every } f.
$$
Hence $a\bar u_1+b\bar u_2\in nV$. To keep track of the integral torus coordinate, lift $-I$ from the linear image to an element of the absolute Galois group. On $T$ this lift has blocks $1,-I$ on $I,V$, because its cyclotomic action is its determinant. Its square on $T$ is the identity for any off-diagonal block. Split by its two integral idempotents $(1\pm\sigma)/2$. The positive part of $L$ is in $L\cap I^2$ and is already killed by $(a,b)$ modulo $n$. The negative part of $T$ projects isomorphically to $V$, and the negative part of $(a,b)L$ projects into $nV$. This proves (2).

Thus the cover maps above $U^2$ to a twist of the torsor of $n$-division of $a j(x)+b j(y)$. In detail the geometric quotient in (2) is $T/nT$ with its given action, since one coefficient is a unit. The pointed version with a point above $(q,q)$ is precisely that division torsor by its geometric monodromy and its marked fiber. For an unpointed cover the quotient has the same linear monodromy and differs only by a translation cocycle $\tau\in H^1(k,D)$. This also follows by writing its arithmetic fundamental group action on the sheets in $D\rtimes\operatorname{Aut}(D)$ and evaluating the translation cocycle on the section at $(q,q)$. On the source function field $F$ this gives, with the sign absorbed in the definition of $\tau$,
$$
        a\kappa(j(x))+b\kappa(j(y))=\tau|_F\quad\text{in }H^1(F,D),    \tag{3}
$$
where $\kappa$ is the Kummer map for $[n]$ on $G$.

## A nonlinear cover requiring no change of constants

Suppose a geometrically connected degree-$n$ cover, étale on $U^2$, were totally ramified at a vertical and a horizontal boundary. Over $\bar k$, the fundamental group of the product is the product of the two geometric fundamental groups, by characteristic-zero comparison. Each factor therefore contains an $n$-cycle in its permutation image, and the two images commute. The centralizer of an $n$-cycle in $S_n$ is its own cyclic group, so each image is that same regular cyclic group. The entire geometric monodromy is abelian. One inertial constraint already requires $n^3$ sheets, a contradiction. In particular if one prescribes that all geometric ramification indices at both boundaries be divisible by $n$, the degree must be a multiple of $n$ and is at least $2n$.

For $m=2,3$ choose a $k$-function $d_m$ on $E$ with divisor $[m]^*[O]-m^2[O]$. Its divisor is rational and has sum zero in $E$: the whole $m$-torsion subgroup sums to zero, also for $m=2$. Hence it is principal over $k$. Set
$$
         \pi(t)=6t+4P=2(3t+2P)=P+3(2t+P),\qquad
         \phi(t)=d_2(3t+2P)d_3(2t+P).
$$
The orders of $\phi$ on $\pi^{-1}(O)$ are $-3$ and $1$, and on $\pi^{-1}(P)$ they are $-8$ and $1$. All are prime to $p$, and the two disjoint fibers exhaust its divisor support. All intermediate translations and the two auxiliary isogenies are defined over $\mathbf Q$. After $\pi\times\pi$, adjoin an $n$-th root of $\phi(x)\phi(y)$. A valuation with value one proves that the extension has degree $n$ even over $\bar k$. It is étale away from the inverse images of the original four boundary curves, and at **every** geometric component above them its ramification index is $n$, by the displayed orders. This gives total degree $36^2 n$ over $A$, with geometrically connected source. For $n>36$ the preceding abelian degree bound also forces its geometric monodromy to be nonabelian (in fact divisibility already rules it out for the study primes).

All four horizontal field residues of $z_A$ are killed by these ramification indices. Divisorial valuations centered at other horizontal divisors were already unramified. Nor do exceptional divisors above closed points produce further residues: in the henselization of a closed point of the square the class already vanishes. The proof of [R2308](../notes/2026-12-12-minimal-simultaneous-removal-of-the-k3-residue-and-two-dimensional-coefficients-in-the-top-hasse-principle.md) applies directly. The normalized $\beta_\xi$ evaluates to zero over the number field of each closed point on each branch, so its pullback to the corresponding one-dimensional henselization vanishes. Equicharacteristic Gersten and henselian invariance then reduce the unramified degree-three group in the surface henselization to the zero group over the number field. This handles horizontal valuations on any proper smooth model of the cover.

## Kummer formula on the optimal cover and on its twists

Put $R=\mathbf Z/n$ and $D=G[n]$. Write $D^*=\operatorname{Hom}(D,\mu_n)$. The universal Kummer class $\kappa(j)$ on $U$ is the pullback of $[n]:G\to G$ and its geometric map on $H_1$ is the isomorphism with $D$ modulo $n$ already described. Take the anti-switch open étale lift of $z_A$ on $U^2$, i.e. the rotation average from [R2304](../notes/2026-12-12-every-usual-primary-class-is-the-sole-residue-of-a-degree-three-class-on-one-explicit-k3-double-plane.md). There is a class
$$
 c\in H^1(k,D^*\otimes_R D^*)
$$
such that the following equality holds in the function field and after every dominant pullback:
$$
                z_A = c\cup\kappa(j(x))\cup\kappa(j(y)).              \tag{4}
$$
The right side uses contraction of the two tensor factors. We give the precise comparison. The geometric group $H^1(\bar U,\mu_n)$ is $D^*$ by $j$. Take for $c$ the mixed-degree Hochschild–Serre edge of the open class in $H^1(k,H^1(\bar U,\mu_n)^{\otimes2})$, with the standard cup-order sign. The mixed geometric class of the two universal Kummer torsors is the product of the two identities on the geometric first homology. Thus (4) has exactly the required edge. Because the switch acts on the mixed geometric degree as the negative of the tensor switch, $c$ is symmetric under the tensor switch. The trilinear formula defines, for points $g,h$ of $G$ over any field extension of $k$,
$$
                    B_c(g,h)=c\cup\kappa(g)\cup\kappa(h).
$$
It is additive in each argument, alternating by the symmetry just shown and the Koszul sign (as $2$ is invertible), and kills $nG$ in each slot.

For precision about the lower arithmetic filtration, the complex of the geometric affine curve with constant coefficient $R$ splits as $R\oplus H^1(\bar U,R)[-1]$ in the Galois derived category. Indeed the rational point $q$ splits its constants, and the remaining summand has the single degree-one cohomology. Künneth with free geometric cohomology splits the product accordingly. This shows that the difference between the open representative and (4) consists of two one-factor restrictions and a possible ground-field term. The latter vanishes by cohomological dimension. At $(x,q)$ and $(q,x)$ the Kummer formula is zero since $j(q)=0$. The two one-factor classes therefore have zero field value by the affine graph lemma of R2324. This proves (4) as a field identity, with no dependence on a choice of splitting of the base-field filtration.

For the degree-$n^3$ cover constructed above, $\kappa(j(y))=-\kappa(j(x))$. Formula (4) vanishes. More generally if $\tau=0$ in (3), multiplying (4) by whichever of $a,b$ is a unit expresses it as an alternating diagonal term, thus it vanishes. If $b$ is a unit and $\tau$ is arbitrary, the full pullback equals
$$
          b^{-1}\Lambda_\tau(x)|_F,\qquad
          \Lambda_\tau(x)=c\cup\kappa(j(x))\cup\tau
                    \in H^3(k(E),\mu_n^{\otimes2}).                   \tag{5}
$$
If $a$ is a unit, interchange the factors with the sign of the switch. The same calculations use alternating contractions on two possibly constant $H^1(-,D)$ classes, via the symmetric coefficients and cup-product sign.

## Realization of a primitive one-variable residue at exactly two primes

Write $y\in H^1(k,E[n])$ for the usual Selmer lift in R2304. At the puncture $P$ the residue of $\Lambda_\tau$ is the Brauer class
$$
                      b_\tau=\pm y\cup_{\mathrm{Weil}}\tau_E
                          \in \operatorname{Br}(k)[n],               \tag{6}
$$
where $\tau_E$ is the image of $\tau$ under $D\to E[n]$. At $O$ it has the opposite residue. Indeed (4) contracts the first geometric Tate module with the torus inertia line. The residue of the original mixed edge under that contraction is the image of $y$ in $H^1(k,D^*)$ by R2304. More explicitly, the involution $x\mapsto P-x$ acts as minus the identity on $H^1(\bar U,\mu_n)$: it is $-1$ on the proper subgroup $E[n]$ and on the puncture quotient, and squaring the involution eliminates the possible off-diagonal term since $2$ is invertible. Thus the rotation average preserves the mixed edge constructed there (the tensor switch sign and inversion sign cancel, and the tensor is symmetric). The embedding $E[n]\to D^*$ is dual to $D\to E[n]$ under the Weil pairing. These identifications give (6) including for a ramified $\tau$, with just the common orientation sign.

Suppose $\operatorname{ord}(\xi)=n$. For any fixed finite set $S$ enlarged to contain infinity, $p$, the primes of bad reduction of all the data and the primes of ramification of $y$, there exists a $\tau$ which is locally zero on $S$, unramified at every finite place except two primes $v_+,v_-$ outside $S$, and has
$$
                  \operatorname{inv}_{v_\pm}(b_\tau)=\pm 1/n,
                 \qquad \operatorname{inv}_v(b_\tau)=0
                        \quad(v\notin\{v_+,v_-\}).                    \tag{7}
$$
In particular $\Lambda_\tau$ has exact order $n$ in the actual one-variable function field. The two special primes may be taken split in $k(E[n],p^{-e}P,p^{-e}Q)$, where $Q=(1,0)$ is the second Mordell–Weil generator.

Here is the construction. Over $k(E[n])$ the three cocycles for $P,Q,y$ give a full joint translation group $E[n]^3$. The reduction of $y$ modulo $p$ has nonzero image in $H^1(k,E)$, namely $p^{e-1}\xi$, whereas the two rational-point Kummer classes are independent modulo $p$. The restriction injection by $-I$, simplicity and the scalar commutant of $E[p]$, followed by Nakayama, prove the assertion as in R2324. Choose a Frobenius condition which fixes $E[n]$, all $n$-divisions of both marks, and has a primitive value of $y$. At a good prime under this condition the module $D$ is trivial, by the Kummer description of (1) at level $n$, and so is $D^*$. The image $\bar y$ of $y$ in $H^1(k,D^*)$ has primitive unramified Frobenius value, since $E[n]\hookrightarrow D^*$ is split as an underlying $R$-module.

To arrange the global ramification exactly, give $D$ the local condition $\mathcal F$ equal to zero on $S$ and unramified elsewhere. Its finite dual Selmer group $H^1_{\mathcal F^*}(k,D^*)$ has full conditions on $S$ and unramified ones elsewhere. The class $\bar y$ belongs to it. Choose cocycle representatives for the finite group and take the finite Galois extension cut out by their affine actions, the modules, and the preceding three marked cocycles. Lift the chosen Galois element to this extension, and choose $v_+,v_-$ with that same Frobenius conjugacy class. One may specify Frobenius lifts equal to the chosen representative at primes above them, so evaluations of all the dual classes match under the resulting identifications. There are infinitely many choices for each prime.

Relax $\mathcal F$ to the full local group at these two places. At each, its new quotient is the singular quotient $H^1(k_v,D)/H^1_{\rm ur}(k_v,D)$. By local Tate duality it is the full character group of $H^1_{\rm ur}(k_v,D^*)$, identified by Frobenius with $D^*$. Fix a character taking the common primitive value of $\bar y$ to $1/n$, and put it at one prime and its negative at the other. Every old dual Selmer class pairs trivially with this pair, by equality of its two Frobenius values. The finite-module Poitou–Tate change-of-conditions sequence therefore realizes this pair by a global class in the relaxed Selmer group. Explicitly its relevant exact segment is the relaxed global group mapping to the two local quotients, followed by the dual of the old dual Selmer group, with the latter arrow the sum of the local invariant pairings. See [J. S. Milne, *Arithmetic Duality Theorems*, 2nd ed., I, §§4–5](https://math.stanford.edu/~conrad/BSDseminar/refs/MilneADT.pdf). This gives $\tau$ and (7); orientations may be interchanged. Outside the two primes unramified classes pair trivially at good places away from $p$, and on $S$ the twist is zero.

Two nonzero rational local invariants are necessary by Brauer reciprocity. In this construction $E[n]$ is rational over both residue fields, so $n^2\mid\#E(\mathbf F_v)$ and Hasse's bound gives $v\ge(n-1)^2$ for the underlying rational primes. More generally, even without this splitting requirement, a family of twists unramified outside $p$ and one **fixed** finite set cannot give any nonzero class (6) for all sufficiently large $p$. At every fixed place $v\nmid p$ the image of a usual Selmer class in $H^1(k_v,E[n])$ is zero once $E(k_v)/p=0$, which holds outside a fixed finite list of $p$ for each fixed $v$. Elsewhere away from $p$ use the good unramified local conditions for both factors in (6). The only remaining rational invariant could occur at $p$, and is zero by reciprocity. Thus the exact realization in (7) intrinsically uses a varying tame support. Its order in (5) is proved on $k(E)$; transfer to the twisted covering field can still change that order. Neither the moving detection nor the degree bounds presently control the ordinary corank for infinitely many $p$.
