# Short correspondences for a joint full-marking type with an arbitrary Artin field

**Theorem (proved).** Use the full arithmetic marking of level $n\ge 7$, with *all* Weil-pairing components, quotienting only by simultaneous sign. Write
$$
 X=X(n),\quad A=\operatorname{Pic}^0(X),\qquad
 G=\mathrm{GL}_2(\mathbf Z/n)/\{\pm I\}.
$$
A marking $P$ of $E/\mathbf Q$ transforms by $P\mapsto Ph$. Take a subgroup $H\le G$ containing the Galois image in this marking, and let $L$ be the field cut out by this image. Take irreducible complex representations $\rho$ of $G$ and $\sigma$ of $H$, with $\sigma$ occurring in $\rho|_H$. Assume $\rho$ has no invariants under the upper unipotent group. The type may have nontrivial center. Write $e_\rho,e_\sigma$ for the corresponding central idempotents.

Use the away operators $T_m$, $(m,n)=1$, summing over all subgroups of order $m$ with the marking transported by the quotient. Group actions on differentials are by pullback and those on divisors by sending points to their translates. Let $s$ be the number of distinct complex away Hecke systems $\lambda$ on holomorphic differentials in type $\rho$. For such a system put
$$
 M_\lambda=(A(L)\otimes_{\mathbf Z}\mathbf C)[T_m=\lambda_m\ \text{for all }(m,n)=1].
$$
Write $\sigma_E$ for the pullback of $\sigma$ to $\operatorname{Gal}(L/\mathbf Q)$, possibly reducible. Suppose at least $t\ge1$ of the $s$ systems satisfy
$$
      \operatorname{Hom}_{\operatorname{Gal}(L/\mathbf Q)}
                     (\sigma_E,M_\lambda)=0 .                       \tag{1}
$$
Galois acts on points, fixing the coefficient scalars in this expression.

Choose the actual cusp chart for $P$ by a standard fundamental domain for $J=j(E)$. Write $x=\exp(2\pi i z/n)$. Suppose for each of the systems satisfying (1) there is a differential $\omega$ in the simultaneous $(\lambda,e_\rho e_\sigma)$ space whose coefficient of $dx$ at zero has absolute value at least $\kappa$, $0<\kappa\le1$, with its coefficient function bounded by $n^a$ on $|x|=1/2$ for some $a\ge0$. Then
$$
        \boxed{\displaystyle
            \log^+|J|\ll_a n\big((s/t)\log n+\log(1/\kappa)\big),
                  \qquad s\le 2\dim\rho .}                         \tag{2}
$$
As usual for small $n$ the disk hypothesis can instead be imposed on a fixed smaller circle, for example $|x|=1/4$, with the same bound. A single fixed joint pair suffices. There is no factor depending on the degree or conductor of the Artin field in (2).

This generalizes the removal of torsion in [the bounded Artin argument](R2119-short-correspondences-for-a-bounded-artin-component-and-the-original-ternary-height.md) and the joint interpolation in [the rational shifts theorem](R2119-rational-shift-operators-for-coupled-hecke-and-high-order-rotation-characters.md). In particular the Artin constituent does not need to be rational on its own. The proof also works with (1) replaced by vanishing into the $\rho$-part of $M_\lambda$, since that projector commutes with the arithmetic Galois action.

## 1. The algebra on the marking

Let $R_b$ denote the action on divisor classes by an element $b$ of the group algebra. Thus $R_{bc}=R_cR_b$ and pullback on differentials is a left representation. Away Hecke operators commute with these actions. They are simultaneously diagonalizable on holomorphic differentials. In fact reversing the quotient isogenies gives the adjoint of $T_m$ as $T_m$ followed by the scalar marking $m^{-1}$. These are normal commuting operators, also commuting with the two finite projectors. The bound for $s$ follows by lifting a two-loop spine from the complement of the three branch values, as in [the short correspondence theorem](R2119-a-short-integral-correspondence-for-many-matched-regular-types-at-a-composite-level.md). The union of the sheets there is a regular $G$-set. Holomorphic cohomology is contained in the complex first cohomology and the latter embeds on restriction to the punctured curve. The two regular representations on one-cochains therefore bound the multiplicity.

We recall why one can separate the away systems on the full marking with polynomially bounded indices and why
$$
                    |\lambda_l|\le 2\sqrt l\quad(l\nmid n\text{ prime}).       \tag{3}
$$
The usual modular-curve newform decomposition gives the systems of weight two up to twists by characters modulo $n$. Here is a way to see the level and the operators directly. Use on the standard component the frame $(1/n,z/n)$ in $\mathbf C/(\mathbf Z+z\mathbf Z)$. Decompose under $\operatorname{diag}(u,1)$ over all components, into characters $\chi(u)$. This action is simply transitive on the components, so a differential with fixed character is specified by its restriction to the standard component. With $z=n w$ the latter becomes a form on the group
$$
       c\equiv0\bmod n^2,\qquad a\equiv d\equiv1\bmod n
$$
in the usual matrix notation. Decompose further under the scalar markings and hence under the determinant-one diagonals. This gives forms on $\Gamma_0(n^2)$ with character modulo $n$.

For a prime $l\nmid n$ the quotient by the subgroup generated by $1/l$ has parameter $lz$ and transported frame differing by $\operatorname{diag}(l,1)$. The other parameters are $(z+nb)/l$, $0\le b<l$, with transported frame differing by $\operatorname{diag}(1,l)$ since $nb$ is divisible by $n$. Write $\chi_1,\chi_2$ for the two diagonal characters. On passing to $w$, the differential action therefore has coefficients
$$
   a_m\longmapsto \chi_2(l)a_{lm}+l\chi_1(l)a_{m/l}.
$$
Indeed the nebentypus at $d$ is $\chi_1(d)/\chi_2(d)$, by the transformed frame for $w\mapsto(aw+b)/(cw+d)$, and the formula is the classical operator times $\chi_2(l)$. Thus the away systems are those of normalized newforms twisted by $\chi_2$ away from $n$. The formula for every $m$ follows by the Hecke relations, whose factor at a common divisor $d$ is $d$ times scalar marking by $d$. This is also a direct subgroup count. This proves (3) by the weight-two Ramanujan bound.

For a separation bound take a normalized newform supplying the system before twisting. Remove all coefficients with indices not prime to $n$, multiplying the remaining ones by $\chi_2$ of the index. This series is a linear combination of translations by $a/n$ by finite Fourier inversion. All are cuspidal on $\Gamma_1(n^4)$, since conjugating such a matrix by the translation keeps it integral with lower left divisible by $n^2$ and lower right one modulo $n$. The new coefficients at prime-to-$n$ indices are precisely $\lambda_m$. The series of distinct systems are independent by the away Hecke eigenrelations on this common level. Here one uses the common diamond eigencharacter of the translates after the indicated sum, which is the old character times $\chi_2^2$. Indeed conjugating an upper translation by an upper triangular matrix modulo $n$ scales the translation by the diagonal ratio. Equivalently for a matrix of $\Gamma_0(n^4)$ with lower right $d$, the translation by $a/n$ on the left becomes the translation by $ad^2/n$ on the right, and the intervening matrix still has lower right $d$ modulo $n$ and lower left divisible by $n^2$. This gives the asserted transformation directly. The valence bound on $\Gamma_1(n^4)$ now gives separation by indices $m\le n^{O(1)}$. Also $\|T_m\|\le\sum_{b\mid m}b$ on the Hodge space by pullback and trace, and eigenvalues are algebraic integers by integral homology. For the classical inputs here see A. O. L. Atkin and W. C. W. Li, *Twists of newforms and pseudo-eigenvalues of W-operators* (1978), and P. Deligne, *La conjecture de Weil. I* (1974).

## 2. Interpolating the joint orbit

Let $\mathcal O$ be the simultaneous coefficient orbit of $(\rho,\sigma)$, of size $d$. Set
$$
                 B=|G||H|\sum_{(\rho',\sigma')\in\mathcal O}
                                   e_{\rho'}e_{\sigma'}.
$$
It is integral by the character formula, and its norm is polynomial in $n$. The idempotents commute since $e_{\rho'}$ is central in the larger algebra. They project onto nonzero spaces in each of the $s$ systems of the corresponding type by restriction. Also $R_B$ kills every cusp as a divisor since every cusp is fixed by a conjugate of the upper unipotent group and $e_{\rho'}$ annihilates its sum.

Use the $sd$ coordinates $(\rho',\sigma',\lambda)$ selected by $B$. The number of systems at each conjugate pair is the same since all correspondences are rational and holomorphic differentials have the rational algebraic model. The goodness condition (1) is preserved by simultaneous conjugation, by applying it to the rational Mordell–Weil space with the commuting Hecke and Galois actions. In particular there are at most $(s-t)d$ bad coordinates. The products of $R_B$, one $T_m$ from §1, and class sums of $G$ and $H$ span the full coordinate algebra over $\mathbf C$. Indeed both centers separate their irreducibles, and the away rows separate the systems within each pair. Choose $sd$ independent products. They are integral and have polynomial norms.

Use the integer box argument on these products. With coefficients from $0$ to $M$ the bad restrictions have sup norm $\le n^{O(1)}M$ and any two distinct restrictions have sup distance at least one by the nonzero algebraic integer norm, since all conjugates occur. Pairing conjugate coordinates gives real dimension at most $(s-t)d$. Thus the number of bad restrictions is at most $(n^{C}M)^{(s-t)d}$ for an absolute $C$. Taking $\log M\ll(s/t)\log n$ sufficiently large gives two combinations agreeing there. Their difference $V$ kills all bad coordinates, is nonzero on some good coordinate of the original joint pair by conjugation, and satisfies
$$
                   \log(2+\|V\|)\ll (s/t)\log n .                  \tag{4}
$$
The operator commutes with $H$.

Let $C$ be the cusp of the chart. The class $Z=V[P-C]$ belongs to $A(L)$, and
$$
                 \gamma Z= R_{h_\gamma} Z
$$
for the actual marking matrix $h_\gamma$. Indeed the formula holds before rationalizing the points since the cusp terms are annihilated as divisors by $R_B$. To check torsion, apply the good coordinates separately over $\mathbf C$. For a surviving triple the evaluated point is obtained by a Galois-equivariant map from the left module $\mathbf C[H]e_{\sigma'}$ into $M_\lambda$. Explicitly send $b$ to the evaluation on $[P-C]$ with marking operator $R_b$, the $G$-type projector and the away Hecke projector. These last two commute with $H$ and the first annihilates cusps. An element $\gamma$ acts by left multiplication by $h_\gamma$ on $b$. The source is a sum of copies of $\sigma'_E$, so the map is zero by (1). These projectors are legitimate on rationalized points since the endomorphism algebra they generate acts faithfully on differentials before scalar extension in the sense of rational algebraic maps, and the rational algebra of commuting operators is semisimple. More explicitly one can take the rational action on algebraic differentials over $\mathbf Q$, which is faithful in characteristic zero and stays faithful after tensoring with $\mathbf C$. Thus $Z$ is torsion.

## 3. Removing torsion without taking any high power of Frobenius

Choose by Bertrand a prime $l>n^4+2$ with $l\ll n^4$. At a place above it the ramification index in $L$ is at most $|G|\le n^4<l-1$. Hence reduction on torsion is injective by the formal group logarithm and $A$ has good reduction. Let $\gamma$ be any arithmetic Frobenius lift there, $h=h_\gamma$ and $F$ the Frobenius on the special fibre. On the special Jacobian one has
$$
                   T_l=F+R_{lI}\operatorname{Ver}_l,\qquad
                   F\operatorname{Ver}_l=[l].
$$
This is the Eichler–Shimura relation with the transported marking. To see the scalar, over the ordinary locus the connected kernel gives the Frobenius graph. Reversing this isogeny gives the transposed graph with the marking multiplied by $l$ since the composite is multiplication by $l$. These components exhaust the correspondence, with multiplicity one by their degrees $1,l$ on the first projection. The relation on Jacobians follows, equivalently by testing differences of ordinary points, which generate. Thus
$$
             U=T_l-R_h-l R_{lI}R_{h^{-1}},\qquad UZ=0,
$$
since $F$ on the reduction of $Z$ acts by $R_h$, and reduction is injective on the resulting torsion. No unramifiedness of $E$ at this particular prime was used.

On differentials $U$ is invertible. In fact the two marking operators in the subtraction are unitary, so the norm of their weighted sum on a unit vector is at least $l-1$, while $\|T_l\|\le2\sqrt l$ by (3) and normality. Also $U$ commutes with $V$, preserves each joint summand, and has polynomial norm. This argument uses the marking matrix itself in place of a power annihilating the entire finite Galois group.

## 4. The integral period

For $|x(P)|$ sufficiently small use the logarithm $z_P$ integrating from $C$ to $P$ in the cusp disk. The disk $|x|\le 1/3$ embeds for $n\ge7$, by the upper half-plane region of height greater than one. The mean-value estimate gives $\|z_P\|\ll |x(P)|$ when $|x(P)|\le1/8$. The components are three-branch-value covers of degree at most $n^4$. By [R1928 §5](R1928-one-torsion-projection-full-j-height.md) any nonzero integral period in the full product has dual Hodge norm at least $c n^{-4}$. But $UVz_P$ is an integral period by §3. By (4) it must be zero if $-\log|x(P)|$ exceeds a large enough absolute multiple of $(s/t)\log n$. In that event the integral along the path is zero for every differential of each surviving joint coordinate, by invertibility of $U$ and the nonzero scalar of $V$ there. Use a surviving coordinate of the original pair. The differential in the hypothesis gives
$$
              0=a_1x(P)+O(n^a |x(P)|^2),\qquad |a_1|\ge\kappa
$$
by Cauchy's estimate. This bounds $-\log|x(P)|$ by $O_a(\log n+\log(1/\kappa))$. Combining the alternatives gives (2), since on the standard fundamental domain $\log^+|J|\le -n\log|x(P)|+O(1)$.

For example when the unipotent first-frequency line in $\rho$ is one dimensional, the last hypothesis follows from a normalized differential with polynomially bounded translates and squared overlap at least $\kappa$ between that line and the $\sigma$-space. Indeed project first to the frequency line and then by $e_\sigma$. The first coefficient functional factors through that line, and the translated bounds survive with polynomial loss. This is the same first-frequency mechanism as in [the projective case](R2119-a-short-integral-correspondence-for-many-matched-regular-types-at-a-composite-level.md).
