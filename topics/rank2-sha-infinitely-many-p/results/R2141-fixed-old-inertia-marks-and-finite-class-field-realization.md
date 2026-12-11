# R2141 — Fixed inertia at 2 and 5 measures all finite layers over the marked division fields

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-fixed-old-inertia-marks-and-finite-class-field-realization.md)。以下保留全部证明正文。

# Fixed inertia at 2 and 5 measures all finite layers over the marked division fields

Fix $K=\mathbf Q(\sqrt{-3})$, $\mathcal O=\mathbf Z[\zeta_3]$, $E:y^2=x^3+225$, $P=(-6,3)$, and $Q=(6,21)$. We use the rank and independence established for this curve in the preceding notes. The $\mathcal O$-span of $P,Q$ has finite index in the free part of $E(K)$. Indeed the rational rank is two, and multiplication by $\sqrt{-3}$ interchanges the two complex conjugation eigenspaces on $E(K)\otimes\mathbf Q$. Throughout omit $2,3,5$, primes dividing this index or the torsion order over $K$, and primes dividing the orders of the finite components and finite residue groups of $E(\mathbf Q_v)$ or $E(K_w)$ for $v=2,3,5$. These omissions are finite. Write $T_p=T_pE$, $V_m=E[p^m]$, $O_m=\mathcal O/p^m$, and $S_m(k)=\operatorname{Sel}_{p^m}(E/k)$.

## One simultaneous normalization

The curve $D_0:Y^2+Y=X^3$ has discriminant $-27$. For $b^3=30$ the substitution $x=b^2X,\ y=15(2Y+1)$ identifies $D_0$ with $E$ over $K(b)$. Both places 2 and 5 of $K$ are totally ramified in this same cyclic cubic extension. Let $U$ be the compositum of the finite Galois extensions of $K$ unramified at both places, and put $U_0=U K(b)$. The two factors are linearly disjoint over $K$. Both old inertia groups have the same image in $\operatorname{Gal}(U_0/K)$, the central cubic factor. Choose inertia lifts $\tau_2,\tau_5$, at fixed prolongations of the two places, having identical primitive image. Good reduction of $D_0$ at 2 and 5 puts its $p$-power torsion in $U$. In $T_pE$ both lifts act by one primitive CM cube root $u$, independently of $p$, under the displayed isomorphism. In particular $u-1$ is a unit at every retained prime. The whole torsion tower for every such $p$ lies in $U_0$. The central-element argument gives
$$
 H^1(\operatorname{Gal}(U_0/K),V_m)=0.                                      \tag{1}
$$
For a cocycle $z$ and a central element $\tau$ acting by $u$, compare $z(\tau h)$ and $z(h\tau)$ and divide by $u-1$.

Adjoin to $U_0$ all retained prime-power division points of $P,Q$, obtaining a single field $M$, normal also over $\mathbf Q$. The joint translation map is an isomorphism
$$
 A=\operatorname{Gal}(M/U_0)\ \simeq\ \prod_p (T_p)^2.                     \tag{2}
$$
To check this integrally, restrict the two Kummer homomorphisms modulo $p$ to $G_{U_0}$. Their joint image is $\mathcal O/p$-stable by conjugating with $\tau_2$, because $\mathbf Z_p[u]=\mathcal O\otimes\mathbf Z_p$. A proper submodule of $(E[p])^2$ over this product of finite fields would have a nonzero $\mathcal O/p$-linear relation between the two coordinate maps. By (1), that relation would already hold in $H^1(K,E[p])$. Independence modulo $p$ in $E(K)$ and the Kummer injection rule this out. Nakayama gives the full image in $(T_p)^2$. A closed subgroup of a product of abelian pro-$p$ groups for distinct primes contains all the individual components of each of its elements, by the Chinese remainder theorem and passage to finite quotients. This proves (2).

There is a useful unrestricted kernel, for every $m$:
$$
 \ker\{H^1(K,V_m)\longrightarrow H^1(M,V_m)\}
       =\operatorname{Kum}_{p^m}(E(K)/p^mE(K)).                             \tag{3}
$$
Indeed the restriction to $G_{U_0}$ of a class in the kernel is an equivariant homomorphism $A\to V_m$. It factors through the $p$-component and is $\mathcal O\otimes\mathbf Z_p$-linear by the action of $u$. Each such map is an $\mathcal O/p^m$-linear combination of the coordinate Kummer maps. Subtraction and (1) finish the proof. The reverse containment follows directly from the definition of $M$.

## A fixed pair of coordinates for the point lattice

Choose a CM basis $t_p$ of $T_p$ for every retained $p$, writing the same symbol for its finite reductions. For $g\in G_{U_0}$, $d=\tau_2\tau_5^{-1}$, and every cocycle $x$ on $G_K$ with values in $V_m$,
$$
 x({}^g\tau_2)-x(\tau_5)=x(d)+(1-u)x(g),\qquad {}^gh=ghg^{-1}.           \tag{4}
$$
In particular the differences are independent of the cocycle representative. Apply (4) to both point Kummer homomorphisms simultaneously at all levels and primes. Since (2) is surjective and $1-u$ is a unit everywhere in this product, one can fix three conjugates $\iota_0,\iota_1,\iota_2$ of $\tau_2$ by elements of $G_{U_0}$, with the following properties. The point coordinates of $d_i=\iota_i\tau_5^{-1}$ at every retained $p$ are respectively
$$
                    (0,0),\qquad (t_p,0),\qquad(0,t_p).                  \tag{5}
$$
In particular $d_0\in G_M$. These elements of the absolute group do not depend on the level or on the prime. The evaluations $x(d_1)/t_p,\ x(d_2)/t_p$ are the coefficients of an integral retraction from $H^1(K,V_m)$ onto its point Kummer submodule in the ordered basis $P,Q$. In particular the finite usual Selmer exact sequence over $K$ splits as a sequence of $\mathcal O/p^m$-modules. The maps commute with both interlevel coefficient maps, reduction by multiplication by $p$, and inclusion in the next torsion group (coefficient multiplication by $p$ in the chosen bases). To obtain the rational retraction average the map with its complex conjugate, using that 2 is a unit. Restriction identifies rational cohomology and Selmer groups with the invariant parts over $K$, by restriction-corestriction, including the local conditions. This construction gives compatible point complements and uses no prior information about the size of Sha.

## The joint orbit measures the entire finite layer

For $g\in G_M$, ${}^g\iota_0$ and $\tau_5$ have the same restriction to $M$. In a finite tuple of cocycles $\mathbf x=(x_i)$, evaluation at the two inertia elements gives
$$
 \mathbf x({}^g\iota_0)-\mathbf x(\tau_5)
       =\mathbf x(d_0)+(1-u)\mathbf x(g).                                 \tag{6}
$$
Here $J=\mathbf x(G_M)$ is an additive subgroup stable under $\mathcal O$, again by conjugation by $\tau_5$. Since $d_0\in G_M$ and $1-u$ is a unit on $J$, the set of all differences in (6) is exactly $J$. Taking all differences to be zero for a single class is therefore equivalent to belonging to the point span (3).

Let $B\subset\Sha(E/\mathbf Q)[p^m]$ be any subgroup and let the $x_i$ be rational usual Selmer lifts of a finite generating family, restricted to $K$. Then
$$
                 |J|=|B|^2,\qquad J\simeq B\oplus B                       \tag{7}
$$
as finite abelian groups, with no assertion of a chosen isomorphism. The restrictions to $G_M$ kill all point ambiguity. By (3) they realize $B$ faithfully; a rational class mapping into the $K$-point span comes from the rational point span, by taking invariants. In the $\mathcal O$-span of the resulting homomorphisms, $B$ is fixed by complex conjugation, and $\delta B$ is anti-invariant for $\delta=\sqrt{-3}$. Since $p\nmid6$, $\delta$ is a unit and $1,\delta$ span $O_m$ over $\mathbf Z/p^m$. The span is consequently $B\oplus\delta B$. With the basis $t_p$, the map from $O_m^s$ onto this span has as its kernel the dot-product annihilator of $J\subset O_m^s$. The trace pairing followed by $a\bmod p^m\mapsto a/p^m\bmod\mathbf Z$ is perfect; trace-annihilation against the $\mathcal O$-module $J$ is equivalent to dot-product annihilation. The Pontryagin dual of $J$ is thus $B\oplus\delta B$, proving (7). Changes of generators induce the corresponding dual description. In particular (7) applies to finite, nondivisible Sha classes as well as to divisible ones.

## An ordinary class-group realization requiring only a bounded marked point field

Fix a retained $p$. At good reduction $E(\mathbf Q_p)^\wedge_p\simeq\mathbf Z_p$. Indeed $(0,15)$ is a point of order 3 and has nonzero reduction at $p>5$; the Hasse bound gives $\#E(\mathbf F_p)<2p$, so $p\nmid\#E(\mathbf F_p)$. The formal logarithm identifies the formal group with $p\mathbf Z_p$. Let $c=c_p$ be the index valuation of $P$ in this completion. It is finite since a rational nontorsion point has nonzero local logarithm. Choose $A_p\in E(\mathbf Q_p)$ with $p^c A_p=P$ and whose image generates the completion. Such a point exists since the kernel of completion is a finite group of order prime to $p$. Choose $R\in E(\overline{\mathbf Q})$ with $p^c R=P$ (for $c=0$, take $R=P$). Put
$$
 F=K(E[p^{m+c}]),\qquad L=F(R).
$$
The field $L$ is Galois over $\mathbf Q$, lies in $M$, and $[L:F]\le p^{2c}$, a bound independent of $m$. Let $\mathrm{Cl}_{S}(L)$ denote the ordinary ideal class group modulo the classes of the primes over $2,3,5,p$. Then there is a quotient
$$
                    \mathrm{Cl}_{S}(L)\twoheadrightarrow J_L,\qquad
                    J_L\simeq B\oplus B .                                     \tag{8}
$$
The quotient has the CM Galois action on its coordinates over $K$. In particular the point translations in $\operatorname{Gal}(L/F)$ act trivially. When $c_p=0$, $L$ is exactly the finite torsion field $K(E[p^m])$.

To prove (8), use the conjugation-averaged retraction above and the resulting homomorphic section $s:B\to S_m(\mathbf Q)$. In local Kummer coordinates write
$$
 \operatorname{loc}_p s(b)=\operatorname{Kum}_{p^m}(\alpha(b) A_p),
       \qquad \alpha:B\longrightarrow\mathbf Z/p^m.
$$
Over $L$ form the homomorphisms
$$
 y(b)=s(b)|_{G_L}-\alpha(b)\operatorname{Kum}_{p^m}(R)|_{G_L}
          \quad\in\operatorname{Hom}(G_L,V_m).
$$
The notation for the last Kummer class uses the $L$-rational point $R$. At every prime over $p$, the embedded $R$ differs from $A_p$ by $p^c$-torsion, divisible by $p^m$ in $E(L_w)$ because $F$ contains $E[p^{m+c}]$. Thus $y(b)$ is zero there. At each of $2,3,5$, every point of $E(\mathbf Q_v)$ is divisible by $p^{m+c}$ by our finite exclusions. A local $p^{m+c}$-division point of $P$, together with $E[p^{m+c}]$, gives a local $p^m$-division point of $R$. Thus $y(b)$ is zero there too. At every remaining finite place the rational local Kummer class is unramified by good reduction, as is the Kummer class of $R$ after base change: multiplication by $p^m$ is finite étale on the abelian scheme and sections extend by properness. These checks include all possible ramification.

Each $\sigma\in G_{\mathbf Q}$ sends $R$ to a point differing from $R$ by $p^c$-torsion, which is globally $p^m$-divisible over $L$. Hence $y(b)$ is fixed under the natural conjugation action on the group of homomorphisms with coefficients. On $G_M$, the correction vanishes, since $M$ contains all the requisite divisions of $P$. Thus $y$ injects $B$. The same invariant/anti-invariant argument and trace pairing used in (7) show that the joint image on $G_L$ is dual to $B\oplus\delta B$ and already equals its image on $G_M$. The Galois extension of $L$ defined by this image is abelian and everywhere unramified, with all the places above $S$ split. Global class field theory gives (8).

There is also a version free of the choice of section, using $L'=K(E[p^{m+c}],p^{-(m+c)}P,p^{-(m+c)}Q)$. Both point classes at level $m$ already vanish globally over $L'$. The same local argument at $p$ kills all rational Selmer lifts there; elsewhere the checks above apply. The rational lifts then directly define the same size of class-group quotient. Formula (8) removes the growing point division degrees from this construction by choosing the integral section before localization.

## One-step growth and the two inertia orbits

Take $B=\Sha(E/\mathbf Q)[p^m]$ and write $j_m$ for the cardinality in (7) or (8), $j_0=1$. If $r$ is the $\mathbf Z_p$-corank of the usual primary group and its finite summand has elementary divisors $p^{a_i}$, then
$$
 \log_p j_m-\log_p j_{m-1}
       =2r+2\,\#\{i:a_i\ge m\}.
$$
This follows from cofiniteness of the usual Selmer group and (7). The parity conclusion for this fixed curve and the retained primes used in R2110 implies that a single step of size strictly below four forces $r=0$. In particular an upper estimate on this specific quotient at one pair of adjacent levels would suffice; a quotient bound on a larger group at one level alone need not bound the increment.

There is an exact limitation on using the old places as independent orbit constraints. In any finite affine quotient obtained from a tuple of the above cocycles, mark the inertia lifts $\iota_0,\tau_5$, which agree on the field $M$. In the additional translation quotient $J$ their lifts are conjugate by an element whose image is in $J$, by (6) and the invertibility of $1-u$. The differences obtained by conjugating the first lift by this subgroup run over **all** of $J$. Each element of $J$ is also a single commutator with the second lift, since that commutator acts as $1-u$ on the translation coordinate. Thus these two inertia conjugacy classes already have the same orbit in this quotient, independently of $|J|$. Counting them as two independent restrictions would not give an upper estimate. No uniform upper estimate for (8), or for its one-step growth at infinitely many primes, follows here.
