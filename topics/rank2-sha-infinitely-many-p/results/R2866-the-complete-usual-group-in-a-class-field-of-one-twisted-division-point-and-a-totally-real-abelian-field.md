# R2866 — The complete usual group in a class field of one twisted division point and a totally real abelian field

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-complete-usual-group-in-a-class-field-of-one-twisted-division-point-and-a-totally-real-abelian-field.md)。以下保留全部证明正文。

# The complete usual group in a class field of one twisted division point and a totally real abelian field

Let $E:y^2=x^3+5x^2-12x$ be the fixed rank-two curve of R2826. Let $H=\mathbf Q(\sqrt{-6})$, $\chi=\chi_{-6}$ its quadratic character, and
$$
        E':y^2=x^3-30x^2-432x,\qquad P=(-6,36)\in E'(\mathbf Q).
$$
This is the quadratic twist $E^{(-6)}$. The point is nontorsion: its tangent slope is $1/2$ and $x(2P)=169/4$, contrary to Nagell–Lutz for torsion after the integral shift to the short equation. For each sufficiently large odd prime $p$, fix $Q_0=P$ and $[p]Q_{i+1}=Q_i$ on $E'$. Write $\varepsilon_b$ for the cyclotomic character modulo $p^b$, and put
$$
 K_b=\mathbf Q(Q_b),\qquad
 C_b=\overline{\mathbf Q}^{\,\ker(\varepsilon_b\chi)},\qquad
 D_b=K_b C_b.
$$
The field $C_b$ is the maximal real subfield of $H\mathbf Q(\mu_{p^b})$ and $[C_b:\mathbf Q]=\varphi(p^b)$. The single point field $K_b$ has degree $p^{2b}$ and is linearly disjoint from every abelian Galois extension of $\mathbf Q$. In particular
$$
              [D_b:\mathbf Q]=p^{2b}\varphi(p^b).                    \tag{1}
$$

Let $S$ consist of $p,\infty$ and the primes of bad reduction of $E$ or ramification of $\chi$. For every $b=m+j\ge m\ge1$ the **whole usual**
$$
                         A_m=\Sha(E/\mathbf Q)[p^m]
$$
is isomorphic to a quotient of the ordinary ideal class group of $D_b$. The primes above $S$ split in this abelian class extension, as do all the primes over every good $q\notin S$ satisfying
$$
       p^{j+1}\nmid\#E(\mathbf F_q),\qquad
                          p^{j+1}\nmid\chi(q)q-1.                    \tag{2}
$$
In particular all rational primes up to $2p^{j+1}-4p^{(j+1)/2}$ can be removed from the class group. The quotient can be taken stable under $\operatorname{Gal}(D_b/K_b)$, acting by the scalar $\varepsilon_m\chi$. The prescription includes $b=m$ without an additional point-division or torsion layer. R2826 and R2850 used a full non-CM torsion field, of size of order $p^{4b}$; (1) has size of order $p^{3b}$ and uses just one branch of one fixed point on the other curve.

Even before adjoining $C_b$ there is an injective map from a group dominating the elementary-divisor type of $A_m$ into
$$
             H^1_{\rm str}\big(K_b,\mu_{p^m}\otimes\chi\big),         \tag{3}
$$
where strict means unramified outside the primes over $S$ and locally zero at all of $S$. The determinant here comes from the ordinary Weil pairing between **two distinct** representations. This eliminates the projection kernel in the earlier same-curve constructions.

## The one anti-invariant obstruction

Write $T=T_pE$, $T'_m=E'[p^m]=T_m\otimes\chi$, $R_m=\mathbf Z/p^m$, $Z_m=R_m(1)\otimes\chi$, and $G_S=\operatorname{Gal}(\mathbf Q_S/\mathbf Q)$. The perfect pairing
$$
       \beta:T'_m\otimes T_m\longrightarrow Z_m
$$
is the Weil pairing, with its twist on the first factor. Then for every large $p$ and all $m$ one has
$$
         H_c^1(G_S,Z_m)=0,\qquad H_c^2(G_S,Z_m)\simeq R_m.          \tag{4}
$$
Indeed the Cartier dual is $R_m\chi$. Over the fixed imaginary quadratic field $H$, class field theory shows that the maximal abelian pro-$p$ quotient unramified outside $S$ is a free $\mathbf Z_p$-module of rank two for all sufficiently large $p$. Exclude divisors of the fixed class number, of the roots of unity, and of the fixed prime-to-$p$ residue-unit orders at the finite places above $S-\{p,\infty\}$. The quotient is the product of the local principal units at $p$, since the global unit group of $H$ is finite. The local logarithm identifies this product with $p(\mathcal O_H\otimes\mathbf Z_p)$ for the considered unramified $p$. Complex conjugation has one plus and one minus line, whether $p$ splits or is inert. Inflation-restriction for the quadratic extension now gives $H^1(G_S,R_m\chi)\simeq R_m$. At precision $p$ the global invariants vanish and complex conjugation acts by minus one, so the global Euler characteristic gives $H^2(G_S,\mathbf F_p\chi)=0$. Dévissage gives vanishing at every precision. Compact Poitou–Tate duality gives (4), using the modified complex at the real place. The same proof gives $H_c^2(G_S,\mathbf Z_p(1)\chi)\simeq\mathbf Z_p$ and $H_c^1=0$ integrally.

Let $B_m$ be the subgroup of the full usual $\operatorname{Sel}_{p^m}(E/\mathbf Q)$ with zero restriction at $p$. At large $p$ it is also strict at the finite old places, and equals $H_c^1(G_S,T_m)$ in ordinary cohomology. Indeed the local invariants at the finite members of $S$ vanish, including at $p$ because the rational two-torsion excludes anomalous primes and formal $p$-torsion over $\mathbf Q_p$ is zero. Outside $S$ the ordinary local condition is the unramified one. By the elementary-divisor argument of R2826 the type of $B_m$ dominates that of $R_m\oplus A_m$. In brief, the two rational basis points and lifts of the elementary generators of $A_m$ taken at their own precisions give a subgroup of type $R_m^2\oplus A_m$ in the full usual Selmer group by socle independence. Passing to the kernel of a map to the cyclic local target costs at most one cyclic factor at each exponent threshold.

Let $x_m(g)=gQ_m-Q_m$. Construct $M_m=Z_m\oplus T_m$ with action
$$
     g(z,t)=\big((\varepsilon_m\chi)(g)z+\beta(x_m(g),gt),\,gt\big).
                                                                         \tag{5}
$$
The condition of being strict belongs to the variable usual mark, not to $P$. The compact-support sequence of (5) gives
$$
     0\longrightarrow H_c^1(G_S,M_m)\longrightarrow B_m
             \xrightarrow{\partial_P} R_m.                           \tag{6}
$$
The kernel $B'_m$ therefore dominates the full type of $A_m$. A class $y\in B'_m$ lifts uniquely in compact cohomology. Over $K_b$ one has $x_m=0$ identically since $b\ge m$; the coefficient extension splits. Restrict its lift to $K_b$ and project onto $Z_m$, obtaining $\Phi_b(y)$ in (3). Restriction and projection preserve all the local coboundaries even where new invariants appear. The construction is compatible under restriction along the chosen point branches and reduction of coefficients.

## Distinct representations give a faithful projection

For large $p$, $H$ is disjoint from $\mathbf Q(E[p^b])$. Indeed the torsion image is $\operatorname{GL}_2(\mathbf Z/p^b)$, whose abelianization is its determinant for $p\ge5$, and the cyclotomic tower at $p$ cannot contain the fixed quadratic field of discriminant $-24$. Put $F_b=H\mathbf Q(E[p^b])$ and $\Delta_b=\operatorname{Gal}(F_b/\mathbf Q)$. The original and auxiliary torsion representations factor through $\Delta_b=\operatorname{GL}_2(\mathbf Z/p^b)\times\{\pm1\}$. Its second factor acts trivially on $T_m$ and by minus one on $T'_m$. Both representations are absolutely irreducible at the residual level.

The translation image $x_b(G_{F_b})$ is all of $T'_b$. For large $p$ the fixed nontorsion point $P$ is nonzero globally modulo $p$. A central scalar in $\Delta_b$ acting nontrivially on $T'_1$ forces $H^1(\Delta_b,T'_1)=0$, so the point's residual class remains nonzero upon restriction. Its stable image is all of $T'_1$ and Nakayama gives the claim. The same argument gives the full affine group $T'_b\rtimes\operatorname{GL}_2(\mathbf Z/p^b)$ for the normal closure of $K_b$ itself, since the torsion image on $T'_b$ is full. In that affine group the translation subgroup acts simply transitively on the branches. The common quotient of an abelian Galois group and this affine group factors through its linear determinant, since $[-1]$ kills translations in the abelianization. The branch stabilizer already contains the full linear complement. Therefore $K_b$ has no nontrivial abelian Galois subfield; intersections with abelian Galois extensions are themselves Galois and hence trivial. This proves the disjointness and (1). For the assertion about $C_b$, the product character is onto, and its kernel inside $\operatorname{Gal}(H\mathbf Q(\mu_{p^b})/\mathbf Q)$ consists of the identity and simultaneous complex conjugation.

Suppose $\Phi_b(y)=0$. On $G_{F_b}$ the entries $(x_m,y,z)$ have central cross term $\beta(x_m(g),y(h))$. A commutator of $g,h\in G_{F_b}$ fixes $Q_b$, since $x_b$ is additive there. It also fixes the coefficients, so the vanishing of the projected cohomology class implies
$$
             \beta(x_m(g),y(h))-\beta(x_m(h),y(g))=0.               \tag{7}
$$
Take $h\in\ker(x_m|_{G_{F_b}})$ and use the full first translation and perfectness of $\beta$. This shows $y(h)=0$. It follows that $y|_{G_{F_b}}=f\circ x_m|_{G_{F_b}}$ for a $\Delta_b$-equivariant additive map $f:T'_m\to T_m$. The element $(1,-1)$ implies $f=-f$, so $f=0$. Finally $H^1(\Delta_b,T_m)=0$ by the central scalar $(-I,1)$, giving $y=0$ over $\mathbf Q$. Thus $\Phi_b$ is injective even for $b>m$. This argument avoids any divisibility loss from the local point and makes no assumption about its elliptic logarithm.

## Passing to the ordinary ideal class group

Let $\Gamma_b=\operatorname{Gal}(D_b/K_b)\simeq(\mathbf Z/p^b)^\times$. It acts on $Z_m$ by the reduction of the defining character of $C_b$. A central element of $\Gamma_b$ acts by $-1$ on $Z_m$, and hence $H^1(\Gamma_b,Z_m)=0$. Therefore restriction from (3) to $D_b$ stays injective. Over $D_b$ the coefficients are constant. An everywhere unramified character trivial at the primes over $S$ is a homomorphism from the ordinary ideal class group divided by those primes. The image of $B'_m$ consists of equivariant homomorphisms into $Z_m$. Pontryagin evaluation therefore gives a surjection of this class group onto $\operatorname{Hom}(B'_m,Z_m)$ with scalar action of $\Gamma_b$. For detail, a proper image in this finite group of exponent $p^m$ would be annihilated by a nonzero element of its finite dual, contradicting injectivity of $B'_m$ as a group of characters. The elementary-divisor domination in (6) now yields the advertised quotient of type $A_m$, noncanonical as an abstract group; any subgroup of the scalar-action target is stable. This is an ordinary ideal class quotient, including at the archimedean places since its order is odd.

## The small-prime splitting interval

Take a good $q\notin S$ and denote by $F$ its action on $T$, by $N_q=\det(1-F)$, and by $\alpha=\chi(q)q$ its action on the integral central line. All local data are unramified at $q$. Work with a chosen prime of $D_b$ and its Frobenius: use the embedding into the algebraic closure giving this place, so that the residue-degree power fixes the chosen point $Q_b$. Take an integral lift of $x_b$ from the compatible tower and lift the value of the compact $M_m$-cocycle at arithmetic Frobenius to an integral column $(z,y)$. Local unramified powers are computed by the geometric sum for
$$
      M(F)=
       \begin{pmatrix}\alpha&\beta(x(F),F\cdot)\\0&F\end{pmatrix}.
$$
Here $x$ belongs to $T_pE'$ and the integral perfect pairing takes values in the twisted cyclotomic line. If $f$ is the residue degree, then $M(F)^f$ has top row $(\alpha^f,\beta(x(F^f),F^f\cdot))$. The top row of $M(F)^f-I$ is divisible by $p^b$: the root-of-unity character is trivial at this power on $C_b$, and the translation vanishes modulo $p^b$ because the power fixes $Q_b$. This holds separately for every place of the nonnormal point field.

If $\alpha-1$ is a unit, the full inverse of $M(F)-I$ has denominator dividing the $p$-part of $N_q$, by its block triangular shape. Thus the **top entry** of
$$
              (M(F)^f-I)(M(F)-I)^{-1}(z,y)^{\rm t}
$$
vanishes modulo $p^m$ as soon as $v_p(N_q)\le j$. This entry is exactly the Frobenius evaluation of the restricted projected class. The argument imposes no congruence $F^f=I$ on the old torsion representation.

If $\alpha\equiv1\bmod p$ and $s=v_p(\alpha-1)\le j$, the order of $\alpha\bmod p^b$ is $p^{b-s}$ and divides $f$. In particular $p^m\mid f$. To see that this suffices even if $F^f$ is nontrivial, augment $M(F)$ by the column $(z,y)$ and a last diagonal $1$, obtaining a four-dimensional integral matrix $J$. Choose an integer $d$ prime to $p$ killing the prime-to-$p$ parts of all the residual eigenvalues. The reduction of $J^d$ is unipotent, so $(J^d-I)^k$ is divisible by $p^{\lfloor k/4\rfloor}$. For $p\ge5$ this exponent is at least $v_p(k)$; the binomial coefficients for a $p^m$th power then show $J^{dp^m}=I\bmod p^m$. Hence $J^{fd}=I\bmod p^m$. On the other hand, the top row of the first three columns of $J^f$ is already $(1,0,0)\bmod p^m$ by the point and character fields. Its top-right entry in $J^{fd}$ is therefore $d$ times that in $J^f$. Since $d$ is a unit the latter vanishes. These cases prove (2).

For large $p$, $q$ odd and $q\le2p^{j+1}-4p^{(j+1)/2}$, $N_q$ and $|\chi(q)q-1|$ are positive even integers strictly below $2p^{j+1}$ by the Hasse bound and rational two-torsion. Neither is divisible by $p^{j+1}$. The fixed excluded primes are already split by strictness. Splitting is inherited by the quotient of type $A_m$.

The output uses external arithmetic of the fixed field $\mathbf Q(\sqrt{-6})$ to bound the obstruction by one free label at all precisions. The resulting necessary class-group condition for an infinite usual primary group is over fields of degree (1), not over this fixed quadratic field. No upper bound for these point-field class groups sufficient to exclude an infinite primary group follows from the fixed-field class number.

- [R2826, strict elementary divisors for the full usual group](../notes/2026-12-13-arbitrary-splitting-intervals-for-the-complete-usual-group-in-a-pure-torsion-field-at-additive-extra-depth.md).
- [R2850, local unipotent power estimate in the full torsion construction](../notes/2026-12-13-exact-local-splitting-in-the-full-two-step-class-extension-at-the-same-division-depth-as-the-linear-quotient.md).
- [R2858, projection of compact lifts over actual point fields](../notes/2026-12-13-strict-symmetric-square-classes-in-one-point-division-fields-and-a-height-bound-for-the-first-layer.md).
