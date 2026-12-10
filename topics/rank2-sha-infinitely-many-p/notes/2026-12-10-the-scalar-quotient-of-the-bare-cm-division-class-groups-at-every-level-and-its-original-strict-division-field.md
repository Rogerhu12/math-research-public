# The scalar quotient of the bare CM division class groups at every level and its original strict division field

Let $E:y^2=x^3+225$ over $\mathbf Q$, let $K=\mathbf Q(\sqrt{-3})$, and use the original CM action over $K$. For a rational prime $p>37$ choose a prime $\mathfrak p$ of $K$ above $p$. Write $O=\mathcal O_{K,\mathfrak p}^{\wedge}$, $M=O[1/p]$, $O_n=O/p^n$, and let $T$ be the $\mathfrak p$-component of the Tate module. In the inert case this is the entire rank-two $\mathbf Z_p$-module; in the ordinary case this chooses just one CM component. Fix an $O$-basis, with Galois scalar $\psi_p$. Define the finite fields and quotients
$$
 F_n=K(E[\mathfrak p^n]),\quad G_n=\operatorname{Gal}(F_n/K),\qquad
 C_n=O_n\otimes_{\mathbf Z_p[G_n],\,\psi_p}
                              (\operatorname{Cl}(F_n)\otimes\mathbf Z_p).
                                                                    \tag{1}
$$
The ideal class group here is the ordinary class group, with no ray conditions and no primes inverted. The tensor in (1) imposes the scalar action even when the group order has a $p$-part. For $n=1$ the relation between the class group component, parity and the residual Selmer rank is already given in [De–Majumdar–Mondal, Theorem B, with the earlier work of Rubin](https://arxiv.org/pdf/2412.13022). We retain all division levels and the actual norm maps. In particular, these quotients are the exact truncations of one module, and for $p=89$ the original saturated strict Mordell–Weil division point gives its entire class field at every level.

More precisely let $C=\varprojlim_n C_n$ for class norms. Put $t_p$ equal to the $O$-length of the cokernel of the map from $E(K)\otimes_{\mathcal O_K}O$ to the one-dimensional local finite lattice at $\mathfrak p$. Below we verify that this index is finite. For a discrete $p$-primary $O$-module write $A^*=\operatorname{Hom}_O(A,M/O)$, with the usual compact topology for groups of cofinite type. Then
$$
 C/p^n C=C_n,\qquad
 0\longrightarrow \Sha(E/K)[\mathfrak p^\infty]^*
     \longrightarrow C\longrightarrow O\oplus O/p^{t_p}
     \longrightarrow0.                                             \tag{2}
$$
The abstract identification of the last term uses bases for the two original point directions and the local lattice. As arithmetic consequences,
$$
 \operatorname{rank}_O C
       =1+\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty],
                                                                    \tag{3}
$$
and if this usual primary group is finite, then
$$
 \operatorname{length}_O C_n
       = n+t_p+\log_p\#\Sha(E/\mathbf Q)[p^\infty]
                               \qquad(n\ \text{sufficiently large}). \tag{4}
$$
For the inert prime $89$ the original certificate gives $t_{89}=0$, $C_n=O/89^n$ for all $n$, and an explicit single division torsor realizes the whole quotient. We describe its Frobenius test and its behavior under the two independent ring class base changes.

## Exact finite-level descent, including nonsemisimple levels

The inertia at $\mathfrak p$ maps onto $O_m^\times$ on $T/p^m$. In the inert case the CM formal group is Lubin–Tate over the unramified quadratic local field: the elliptic Frobenius at the good inert prime has square $[-p]$ and this endomorphism reduces to the $p^2$-power formal Frobenius. In the split case the connected $\mathfrak p$-divisible group is height one and its character on inertia is cyclotomic, by the unramifiedness of the étale factor and the Weil pairing. These give surjectivity at every $m$, since the indicated local inertia acts through the corresponding full Lubin–Tate or cyclotomic unit group. Thus $G_m=O_m^\times$ is abelian and $\mathfrak p$ has exactly one prime above it in $F_m$, totally ramified.

For $m\ge n$ let $V_n=T/p^n$. The element $-1\in G_m$ acts as $-1$ on $V_n$. It is central, and the standard central-element homotopy on group cohomology says its action is the identity on cohomology. Thus $H^i(G_m,V_n)=0$ for $i>0$, as $2$ is a unit. Inflation-restriction gives an isomorphism
$$
 H^1(K,V_n)\ \simeq\
        \operatorname{Hom}_{G_m}(G_{F_m}^{\mathrm{ab}},V_n).       \tag{5}
$$
All characters of profinite groups are continuous. The same assertion holds at $\mathfrak p$ because its local decomposition group is the full $G_m$.

Impose on the left the usual Kummer conditions and *zero* localization at $\mathfrak p$. On the right the condition is exactly to factor through $\operatorname{Cl}(F_m)$. At a good place away from $p$, the local finite condition is the unramified one; here $F_m/K$ is unramified. The equivalence follows either from smooth reduction and the finite-field Kummer sequence, or directly by restriction to the unchanged inertia. At $2,3,5$ both $E(K_v)[p]$ and the $p$-torsion of the local dual vanish. In fact $E$ has potentially good reduction, the additive component group has order at most four and the additive smooth part has residual characteristic $2,3$ or $5$. If it has good reduction over $K_v$ the reduction has order at most $(1+\sqrt{\#k_v})^2\le36$. The local Euler characteristic and Tate duality away from $p$ thus give $H^1(K_v,V_1)=0$ and then $H^1(K_v,V_n)=0$ by induction. These places need no class group quotient when descending a global character by (5). This remains true when $F_m/K$ ramifies at such a place: the descended class vanishes on the entire local Galois group, and the restriction of a strict class is consequently unramified over $F_m$.

At $\mathfrak p$ the unique prime ideal above it in $F_m$ is fixed by $G_m$. Its class is consequently annihilated by every equivariant map to $V_n$, on which $-1$ acts by negation. Hence an unramified character has zero local Frobenius there as well. The local version of (5) makes its descent zero at $\mathfrak p$. In the ordinary case one must also check the other prime $\bar{\mathfrak p}$ above $p$. The chosen CM representation and $F_m$ are unramified at that place. Its residual scalar Frobenius differs from $1$: the rational point $(0,15)$ has order three, so for split $p$ one has $a_p\equiv2\bmod3$. If $p$ divided $\#E(\mathbf F_p)$, the Hasse bound for $p>37$ would force $a_p=1$. Thus the residual étale eigenvalue, congruent to $a_p$ modulo $p$, is different from $1$. The unramified subgroup $V_n/(\operatorname{Fr}-1)V_n$ vanishes. The finite local Kummer condition for this étale $\mathfrak p$-component is also zero: the formal group is in the opposite component and the reduction has no $p$-torsion. This accounts for both places in the ordinary case. The complex places contribute nothing. By class field theory (5) therefore restricts to
$$
 \operatorname{Sel}^{\mathrm{str}}_{\mathfrak p^n}(E/K)
       \simeq \operatorname{Hom}_{G_m}(\operatorname{Cl}(F_m),V_n)
                               \qquad(m\ge n).                     \tag{6}
$$

Restriction from $F_n$ to $F_m$ on class field characters corresponds to the ideal norm. The two sides of (6) are the same global cohomology classes for every $m\ge n$. With the fixed CM basis, finite duality over $O_n$ therefore identifies the map
$$
      C_m/p^n C_m\ \xrightarrow{\ \mathrm{Norm}\ }\ C_n
                                                                    \tag{7}
$$
as an isomorphism. To see this without an assumption on a class group eigenspace, identify its dual with $\operatorname{Hom}_{O_n}(-,O_n)$ by tensor adjunction in (1). This dual detects isomorphisms of finite $O_n$-modules by their cyclic decompositions, and (6) identifies the dual of (7) with the identity. The finite system is surjective; taking inverse limits gives $C/p^nC=C_n$. Equivalently the finite duals in (6), embedded in $M/O$ using $p^{-n}$, give the direct limit, and its dual is $C$. The map from the class group to (1) itself is surjective on the underlying groups since the scalar units, all in the image of $G_n$, generate $O_n$ additively.

## The global strict group and its original point lattice

Let $A=T\otimes_O M/O$. There is no $\mathfrak p$-primary torsion over $K$ or $K_{\mathfrak p}$ by full local inertia. The Kummer sequences hence identify $\operatorname{Sel}^{\mathrm{str}}_{\mathfrak p^n}(E/K)$ with the subgroup killed by $p^n$ in the discrete strict Selmer group. In detail, each finite Kummer condition is the inverse image of the corresponding discrete finite condition. This follows from the local Kummer diagram, including possible finite local torsion. At the strict place the comparison of global and local $H^1$ is injective, by the preceding vanishing of local torsion. Thus (6)–(7) identify $C$ with the $O$-linear compact dual of the discrete strict group.

In the global finite Selmer group the point contribution is $(M/O)^2$ because the original points have $O$-rank two. The finite local contribution at $\mathfrak p$ is $M/O$, coming from a torsion-free rank-one $O$-lattice. In the inert case the good reduction has order $(p+1)^2$; in the ordinary case nonanomalous reduction was checked above. The formal logarithm on the maximal ideal of the unramified field identifies the local lattice with $pO$, up to the fixed integral differential. Every non-torsion global point has nonzero local logarithm after taking a multiple into the formal group: a zero logarithm here would make the point torsion. It follows that the image on lattices is $p^{t_p}$ times the local lattice (its group index is $(\#(O/p))^{t_p}$). On tensoring with $M/O$ the local map is onto. Smith reduction of the map of two lattices to one gives its discrete kernel $(M/O)\oplus O/p^{t_p}$. In particular the exact sequence for the full Selmer group restricts to
$$
 0\longrightarrow (M/O)\oplus O/p^{t_p}
 \longrightarrow\operatorname{Sel}^{\mathrm{str}}_{\mathfrak p^\infty}(E/K)
 \longrightarrow\Sha(E/K)[\mathfrak p^\infty]\longrightarrow0,     \tag{8}
$$
since every finite-localization image of a lift of a Tate–Shafarevich class can be subtracted using a global point in the divisible point contribution. Duality gives (2). All modules in (2) are finitely generated over $O$ because the usual Selmer groups are of cofinite type.

Over inert $p$ the two conjugation eigenspaces over $\mathbf Z_p$ correspond to the original rational curve and its $-3$ quadratic twist. The CM endomorphism $[\sqrt{-3}]$ identifies the two with unit degree at $p$. Thus the $O$-length of the killed-by-$p^n$ part of the usual group over $K$ is $\log_p\#\Sha(E/\mathbf Q)[p^n]$. At split $p$, conjugation interchanges the two CM components, and the plus part is the rational group by restriction and trace. Either one CM component then has the same $\mathbf Z_p$-structure as that rational group. These comparisons give (3). When the group is finite, split off the free $O$ in (2); the remaining extension has finite cardinality the product of the two finite cardinalities in the sequence. This proves (4).

At every $n$, writing $c_n=\operatorname{length}_O C_n$, one also has
$$
 n+\log_p\#\Sha(E/\mathbf Q)[p^n]\ \le c_n\
 \le n+\log_p\#\Sha(E/\mathbf Q)[p^n]+\min(n,t_p).                 \tag{9}
$$
Indeed the $O$-length of the full finite Selmer group is $2n+\log_p\#\Sha(E/\mathbf Q)[p^n]$. Its localization has length at most $n$, and at least $n-\min(n,t_p)$ from the actual points. Subtracting that length gives (9). In the first layer the full residual Selmer rank is even, by the usual $p$-parity theorem for elliptic curves over $\mathbf Q$ and the original sign $+1$, together with the alternating Cassels pairing on the finite quotient. Its difference from $c_1$ is zero or one. Thus $c_1\le2$ already gives $\Sha(E/\mathbf Q)[p^\infty]=0$, irrespective of the local point index. This first-level parity test is consistent with the previously cited relative class group theorem. At all levels the criterion for finiteness is the boundedness of $c_n-n$, and (4) determines the eventual constant including the integral point index.

## The entire detected class field at 89

Set $p=89$ and choose saturated rational generators $P_1,P_2$ as above. Let $u_i=\log_E(P_i)$ in the rational local line, with the extension of the formal logarithm by multiplication by the reduction order. Both lie in $89\mathbf Z_{89}$. The calculation with $3(-6,3)+(6,21)$ in the [prime-89 division-field theorem](2026-12-10-the-prime-89-division-field-and-both-signs-of-all-its-tame-ring-class-characters.md) gives $\min_i v_{89}(u_i)=1$. Thus $t_{89}=0$. The exact [two original traces at 89](2026-12-09-two-original-conductor-ninety-traces-at-eighty-nine-and-the-vanishing-usual-primary-group.md) give $\Sha(E/\mathbf Q)[89^\infty]=0$. By (2), $C=O$ and $C_n=O_n$. A primitive generator of the strict point line is
$$
                         e=(u_2 P_1-u_1 P_2)/89 .                    \tag{10}
$$
This is a point of the completed global lattice, given modulo $89^n$ by taking integral lifts of both rational coefficients. Choose any such lift $e_n\in E(\mathbf Q)$. Inside the chosen algebraic closure let
$$
                       U_n=F_n([89^n]^{-1}e_n).
$$
One division point suffices, since $F_n$ contains the torsion; changing $e_n$ by an $89^n$-multiple leaves the field unchanged. Its Kummer character is strict at $89$ by (10), and is unramified elsewhere by (6). Its order as an element of the $O_n$-dual is $89^n$: the strict Selmer module here is the reduction of the saturated strict point line and the global rational $89$-primary torsion vanishes. Its image is an $O_n$-submodule of the free rank-one $V_n$ by scalar equivariance, so the exact order gives the entire $V_n$. Thus $U_n/F_n$ has degree $89^{2n}$ and realizes the *full* scalar class group quotient (1).

At any inert $q\equiv-1\bmod6\cdot89^n$, the $K$-prime at $q$ splits in $F_n$ since $\operatorname{Fr}_q^2=[-q]$. The marking of a prime over it determines the unramified Kummer row $h^{(n)}$ on $P_1,P_2$. The translation on a division of (10) is exactly the evaluation of this row at $(u_2/89,-u_1/89)$, taken modulo $89^n$. Its order in $U_n/F_n$ is $89^n$ if and only if its reduction modulo $89$ is nonzero. This is precisely
$$
                      h_{q,1}w_2-h_{q,2}w_1\ne0,                    \tag{11}
$$
where the residual row at $q$ is represented by coordinates and $w_i=\overline{u_i/89}$. In particular the one-prime ring class fields where (11) gives simple zeros for every nontrivial character and vanishing of the entire usual $89$-primary group are detected by maximal Frobenius order in the *same* unramified scalar class field. There is no additional independent random coordinate in this test.

The comparison with the [first global Robert derivative](2026-12-09-the-first-global-derivative-of-the-twisted-elliptic-unit-and-the-two-mordell-weil-division-fields.md) uses different base fields and different classes. At its permitted inert primes that construction works over the ray field $K(\mathfrak f p^{n+1})$ and evaluates two explicit smoothed-unit radicals for the selected class $Z_0=d e^*$, with $e^*$ the primitive strict point. Their joint field has degree $p^{2\max(n-v_p(d),0)}$ there. Equations (6) and (7) identify all unramified scalar characters over the bare division field $K(E[\mathfrak p^n])$ for either splitting type and every $p>37$. At $89$, (10) constructs that entire quotient from its primitive generator without choosing a smoothing or dividing a derivative. The Kummer restriction of a multiple of that generator can be compared after base change by multiplying its character by the same scalar.

## Integral base change to the two-conductor fields

Let $B$ be one of the inert ring class extensions in the [integral trace theorem](2026-12-10-integral-traces-of-the-original-mordell-weil-points-in-the-prime-89-ring-class-fields.md), or a compositum of two of them as in the [mixed central values theorem](2026-12-10-two-inert-conductors-with-independent-mordell-weil-reductions-and-the-mixed-central-values-of-the-original-cm-character.md). In the latter case write $G_i=\operatorname{Gal}(D_i/K)$, $B=D_1D_2$, and $R_i=\operatorname{Tr}_{D_i/K}X_i$. The integral calculation gives $E(B)\otimes\mathbf Z_{89}=O[G_1]X_1\oplus O[G_2]X_2$ and $\Sha(E/B)[89^\infty]=0$. Both $R_i$ have nonzero normalized local logarithm modulo 89: their nonzero reductions belong to $\ker h_{q_i}$, which differs from $\ker w$. The analogous one-conductor calculation gives $O[G_1]X_1$ and one further trivial $O$-line.

Each prime over 89 in $K$ splits completely in $B$. In the normalized local lattices, identified with one $O$ per place using the local logarithm divided by $89$, the localization of $O[G_i]X_i$ is exactly the space of all functions of the $G_i$-coordinate. Indeed it is convolution on that coordinate by the vector of normalized local logarithms of the conjugates of $X_i$. Its augmentation is the normalized logarithm of $R_i$, a unit. An element of $O[G_i]$ with unit augmentation is invertible: this holds over $k[G_i]$ by its cyclic nilpotent augmentation ideal and lifts to the finite $O$-algebra by Nakayama. Over the compositum the orbit functions are pulled back along the coordinate projections. The sum of the two coordinate spaces is saturated in the full space of integral functions on $G_1\times G_2$. Concretely it is cut out by the equations
$$
       f(g,h)-f(g,1)-f(1,h)+f(1,1)=0.
$$
It has rank $|G_1|+|G_2|-1$. Thus the kernel of the simultaneous localization of the actual Mordell–Weil lattice is a single saturated $O$-line. It is generated by (10): it lies in the kernel and remains primitive since $E(B)[89]=0$ implies $E(K)/89\to E(B)/89$ injective. Over the single conductor the regular orbit fills the entire local space and the same conclusion holds. On tensoring with $M/O$ there is no extra finite term from the image, by saturation. Consequently the strict group over $B$ is exactly $(M/O)e$.

Finally the finite-level class field descent (5)–(7) applies with $BF_m/B$ in place of $F_m/K$. The $\mathfrak p$-adic completions of $B$ at the split places are the original $K_{\mathfrak p}$, the old bad places split as well, and $E$ keeps good reduction over the conductor primes. At each $89$-adic prime of $B$ the local inertia is again all of $O_m^\times$. Its unique prime above it is fixed by this group, so all unramified scalar characters there are locally zero. Thus the full scalar quotient of $\operatorname{Cl}(BF_n)$ is again $O_n$, and its field is exactly $BU_n$. Indeed restriction of the Kummer class of (10) still has full order $89^n$ by its primitive strict lattice generator. In particular this class field is the base change of the one over $F_n$ even though the Mordell–Weil ranks in the two-conductor fields have grown and the research-curve character has been retained. No assertion about the other character quotients of these class groups is needed.

The class group in (1) varies with the study prime. Neither the fixed-89 calculation nor (2)–(9) proves that the rank in (3) is one for infinitely many distinct $p$.
