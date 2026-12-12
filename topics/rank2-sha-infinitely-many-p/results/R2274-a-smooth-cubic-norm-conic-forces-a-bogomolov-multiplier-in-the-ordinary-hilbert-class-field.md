# R2274 — A smooth cubic norm conic forces a Bogomolov multiplier in the ordinary Hilbert class field

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-smooth-cubic-norm-conic-forces-a-bogomolov-multiplier-in-the-ordinary-hilbert-class-field.md)。以下保留全部证明正文。

# A smooth cubic norm conic forces a Bogomolov multiplier in the ordinary Hilbert class field

Take a large split study prime of [R2256](../notes/2026-12-12-a-forced-cubic-class-above-a-vanishing-cubic-block-and-its-single-elliptic-unit.md) for $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$. Use the one-slot field $F$, tame group $\Delta$, scalar character $\beta$ and joint elementary abelian unramified extension $Y/F$ of [R2263](../notes/2026-12-12-one-simultaneous-norm-and-the-split-prime-formula-for-the-cubic-class-conic.md). Its group is $V$, scalar of weight one, and $D=V^\vee$ in the fixed coordinates. Let $P=\mathrm{Cl}(Y)[p^\infty]$, $L$ be the ordinary Hilbert $p$-class field of $Y$, and $B=\mathrm{Gal}(L/F)$. Thus $1\to P\to B\to V\to1$ is a finite metabelian extension. Write $e_j$ for the Teichmüller idempotent of $\beta^j$. Conjugation makes the homology and cohomology of $B$ into $\Delta$-modules, independently of a choice of tame complement. Put $k=\mathbf F_p$.

In dimension three with square compact pairing of rank two, let $a$ span its radical and let $h$ be the quadratic for the primitive cubic elliptic unit in R2263. If $h$ is nonsingular, then
$$
             e_{-3} B_0(B)[p]\ne0,\qquad
       \mathrm{cp}(B)\le \frac{2p^2+p-2}{p^5}.                     \tag{1}
$$
Here $B_0$ is the Bogomolov multiplier, the subgroup of $H^2(B,\mathbf Q/\mathbf Z)$ restricting trivially to every abelian subgroup, and $\mathrm{cp}$ is the probability that two uniformly chosen group elements commute. Both conclusions concern the actual finite Galois group of a single Hilbert class field.

Suppose $h\ne0$ and $e_{-3}B_0(B)[p]=0$. Then the primitive elliptic unit is a norm of an **ordinary global unit** from the cyclic field $M_a$ of the radical axis, or it is such a norm from every $M_x$ along an entire rational projective line of axes. In particular:

- If $h$ has no rational linear factor, it is a pair of conjugate lines and the primitive unit is a true unit norm from $M_a$, the unique rational point of that conic.
- If $a$ is smooth on $h$, the conic consists of two distinct rational lines and every one of the $p+1$ axes on the component missing $a$ gives a true unit norm.

The vanishing hypothesis on the cubic-dual part follows, for example, if $\mathrm{cp}(B)>(2p^2+p-2)/p^5$. The individual cyclic assertions apply to the original unit representative of R2256. The following joint test includes the full ordinary class group of $Y$.

## The complete joint norm quotient

For any $d=\dim V$, with $p$ sufficiently large to distinguish weights $1,2,3$, there are isomorphisms
$$
 \begin{split}
   e_3(U_F/N_{Y/F}U_Y)
    &\simeq
       e_3H_1(V,P)\big/\mathrm{im}\big(\textstyle\bigwedge^3V\big)\\
    &\simeq e_3\big(H_2(B,\mathbf Z_p)/
                         \mathrm{im}\,H_2(P,\mathbf Z_p)\big).
 \end{split}                                                        \tag{2}
$$
Here $U$ denotes ordinary global units and $H_2(P,\mathbf Z_p)=\bigwedge^2P$. The isomorphisms are compatible with passing from $Y$ to each cyclic subfield $M_x$ by the quotient map $B\to B_x=\mathrm{Gal}(L_x/F)$, where $L_x$ is the Hilbert $p$-class field of $M_x$. In the cyclic case the exterior cube in (2) vanishes.

For precision about representatives, $U_F/N U_Y$ is killed by $p^d$. Apply an integral group-ring lift of $e_3\bmod p^d$ to an elliptic unit whose cubic projection is primitive modulo $p$. This produces a genuine base unit $\varepsilon_3$ whose joint norm obstruction is purely cubic and which generates the cubic quotient. Indeed $e_3(U_F\otimes\mathbf Z_p)$ is free of rank one and its elliptic-unit lattice is the whole line by R2256. A representative prescribed only modulo $p$ may have other components in $p(U_F/N U_Y)$. The norm equations in a cyclic subfield and the conic are insensitive to those components because its unit norm quotient is killed by $p$. Formula (2) tests the full order of the normalized cubic obstruction.

For the proof let $J_Y^u$ consist of the finite local units and the multiplicative archimedean factors inside the idèles, and let $C_Y$ be the idèle class group. The sequence
$$
             0\longrightarrow U_Y\longrightarrow J_Y^u
             \longrightarrow C_Y\longrightarrow\mathrm{Cl}(Y)
             \longrightarrow0
$$
is exact. The Tate groups of $J_Y^u$ vanish. Over unramified finite extensions the local decomposition groups are cyclic, norms on local units are surjective, and Hilbert 90 together with the surjection of invariant valuations gives vanishing of their first cohomology. Use cyclic periodicity, Shapiro and the product over places. The archimedean places are split. Taking the two connecting sequences and applying the global Tate–Nakayama isomorphism for $C_Y$ gives the exact sequence
$$
   H_3(V,\mathbf Z)\longrightarrow H_1(V,P)
          \longrightarrow U_F/N U_Y\longrightarrow H_2(V,\mathbf Z).
                                                                    \tag{3}
$$
Prime-to-$p$ coefficients in the class group make no contribution. The last term is $\bigwedge^2 V$, of weight two. The cubic part of $H_3(V,\mathbf Z)$ is $\bigwedge^3 V$. For example the integral Künneth sequence for a product of cyclic factors gives the exterior triple contributions from three degree-one classes. The single-factor degree-three terms and the two-factor Tor terms have scalar weight two, as is seen from the cyclic resolution (degree three on one cyclic factor scales by the square). The natural exterior triple embeds by homology products and accounts for the whole cubic part. This gives the first isomorphism.

For the second isomorphism use the homological Hochschild–Serre spectral sequence for $P\to B\to V$. In degree two its bottom filtration piece is the image of $H_2(P,\mathbf Z_p)$, the next subquotient is
$$
        H_1(V,P)/d^2 H_3(V,\mathbf Z_p),
$$
and the last subquotient embeds in $H_2(V,\mathbf Z_p)$. The differential here is cap product, up to a common sign, with the extension class in $H^2(V,P)$. This is the low-degree differential with abelian kernel. In the bar construction choose lifts of elements of $V$. Replacing a pair of successive lifts by the lift of their product inserts their factor set in the kernel. On the bar degree-three to bidegree $(1,1)$ differential this is capping the triple by that factor set. The global fundamental class is the factor-set class of the relative Weil group. The Artin map $C_Y\to P$ sends it to the class of $B$ because ordinary reciprocity restricts the relative Weil group to this unramified abelian extension of $Y$. Consequently this differential has the same image as the first map of (3), which is cap product by the fundamental class and then $C_Y\to P$. The last filtration subquotient has zero cubic part. This proves (2).

For compatibility, $L_xY/Y$ is unramified abelian of $p$-power degree, so $L_x\subset L$. On the kernels the restriction $P\to\mathrm{Cl}(M_x)[p^\infty]$ is the ideal norm by Artin reciprocity. The map on $H_1$ is induced by this norm and $V\to\mathrm{Gal}(M_x/F)$. One can check the induced map on base units explicitly. For a joint element norm $N b=\varepsilon$ write $(b)=\sum_i(v_i-1)D_i$. The coefficient classes form a one-cycle since the total is principal. Its connecting image under (3) is the class of $\varepsilon$, up to the same choice of sign. Choose idèles with divisors $D_i$, take their indicated differences, and divide by $b$ to obtain a unit idèle whose norm is $\varepsilon^{-1}$. In the cyclic field normalize $\sigma$ by $x(\sigma)=1$. Its divisor coefficients for $N_{Y/M_x}b$ combine to $\sum_i [x(v_i)]_\sigma N_{Y/M_x}D_i$, with $[n]_\sigma=1+\cdots+\sigma^{n-1}$ for representatives $0\le n<p$. This is exactly the map of degree-one cycles under the group quotient. It yields the same unit class modulo the larger norm subgroup, as required. All cubic units are joint element norms by (3), or directly by R2263.

There is a simplification in the ternary case with square pairing of rank two. For some $0\le j\le3$,
$$
              e_3H_1(V,P)\simeq k\oplus\mathbf Z/p^j,\qquad
                    |e_3(U_F/N U_Y)|=p^j.                         \tag{4}
$$
The first summand is the image of $\bigwedge^3V$. Indeed the Jacobi norm-one solution in [R2268](../notes/2026-12-12-the-exact-minimum-number-of-split-primes-in-the-joint-norm-conic.md), equations (5)–(6), gives a cycle in the kernel of (3) with nonzero moment in $V\otimes W$, $W=e_2(P_V)$. On $H_1$, this moment is induced by $P\to P_V\to W$ and $H_1(V,W)=V\otimes W$, so it is independent of boundaries. Its nonzero scalar weight is three. Since $\bigwedge^3V$ has dimension one, its image has order $p$ and a linear functional on $V\otimes W$ supplies a retraction onto it. The quotient is cyclic by the rank-one unit computation and is killed by $p^3$. This proves (4). In particular $\varepsilon_3$ is a genuine joint unit norm exactly when $e_3H_1(V,P)$ has order $p$. This test includes all depths of the ordinary $p$-class group of $Y$.

## Detecting true norms by commuting pairs

Assume now $d=3$, the compact square pairing has rank two and $h\ne0$. Since $p>3$, some projective point is off the conic. There the cyclic true norm fails by R2256 and R2263, so the cyclic group on the left of (2) is nontrivial. Any nonzero order-$p$ character of that group, pulled back through (2), gives a class
$$
                  \gamma\in e_{-3}H^2(B,\mathbf Q/\mathbf Z)[p].
$$
Here the universal coefficient identification with the dual of $H_2(B,\mathbf Z)$ uses divisibility of $\mathbf Q/\mathbf Z$. The order-$p$ characters form a line. The class kills $\mathrm{im}\,H_2(P)$.

If the primitive unit fails to be a norm of units from $M_x$, its cubic norm quotient has order $p$. The joint norm quotient surjects onto it. Its nonzero dual character therefore spans the same line as $\gamma$. By compatibility in (2), $\gamma$ is pulled back from a class of $B_x$ killing the multiplier of the abelian kernel over $M_x$. It follows that
$$
      \gamma|_{B_H}=0,\qquad H=\ker x,\quad B_H=\{b\in B:b\bmod P\in H\}.
                                                                    \tag{5}
$$
Indeed $B_H$ maps into that abelian kernel. In particular if a pair of commuting elements of $B$ has nonzero evaluation by $\gamma$ on its exterior two-cycle, every axis annihilating its projection in $V$ gives a true unit norm.

For a commuting pair let $T\subset V$ be the span of its images. If $T=0$ the evaluation is zero by (2). If $\dim T=1$ and its evaluation is nonzero, (5) gives true norms along the whole rational projective line $\mathbf P(T^\perp)\subset\mathbf P(D)$. The quadratic $h$ vanishes everywhere on that line by R2263, including at the radical if present. Consequently it has the corresponding rational linear factor. For $\dim T=2$, the commutator surjection $\rho:\bigwedge^2V\to e_2(P_V)$ of R2268 has kernel $\bigwedge^2(\ker a)$. A commuting pair maps to zero under $\rho$, hence $T=\ker a$. A nonzero evaluation then gives a true norm on the radical axis by (5).

Every abelian subgroup has second integral homology generated by exterior products of its elements. Thus if $\gamma\notin B_0(B)$ there is a commuting pair of nonzero evaluation, with the two consequences just proved. If there is no rational linear factor, only the radical-axis conclusion is possible. Furthermore a smooth point $a$ has $dh_a\ne0$, forcing a genuine cyclic norm failure at $a$ by R2263, equation (8), and R2256, equations (4)–(5). In that event a commuting witness forces a rational line of true norms missing $a$. As $h(a)=0$, a nonzero quadratic vanishing on that line factors into two distinct rational lines, with $a$ on the other one. This proves the asserted positive norm consequences. A nonsingular conic has no line component and is smooth at $a$, excluding both possible witnesses. Its $\gamma$ lies in $B_0(B)$. The commuting probability bound in (1) follows from U. Jezernik and P. Moravec, *Universal commutator relations, Bogomolov multipliers, and commuting probability*, J. Algebra 428 (2015), 1–25. [Original paper](https://doi.org/10.1016/j.jalgebra.2014.12.034).

For an explicit expression for this probability from ordinary ideal classes put $H=\ker a$. For each line $\ell\subset V$ let $I_\ell P=(v-1)P$ for a generator of $\ell$, and set $I_HP=\sum_{v\in H}(v-1)P$. Put $\eta=1$ if a basis of $H$ admits commuting lifts to $B$ and $0$ otherwise. Then
$$
 p^6\mathrm{cp}(B)= 1+(p^2-1)\sum_{\ell\in\mathbf P(V)}
              \frac1{|I_\ell P|}
              +\eta\,\frac{(p^2-1)(p^2-p)}{|I_HP|}.                \tag{6}
$$
For fixed projected vectors $v,w$, modifying the lifts by elements of $P$ changes their commutation discrepancy by the image of a map $P^2\to P$ with image $(v-1)P+(w-1)P$. This follows by multiplying in the two orders using conjugation on the abelian kernel. The fraction of commuting lifts is zero or the reciprocal of the size of that image. A rank-one pair always has commuting lifts by using powers of a single lift. There are $p^2-1$ ordered rank-one pairs with a fixed image line. By $\rho$, rank-two commuting lifts are possible only on $H$. If one basis lifts commutatively, all do using products of powers of its lifts, and the number of ordered bases is $(p^2-1)(p^2-p)$. The zero pair always commutes in $P$. This proves (6).

The Bogomolov obstruction concerns a finite, canonically specified arithmetic group. Equations (4) and (6) leave open its cubic homology order and the incidence of the resulting true unit norms across infinitely many study primes.
