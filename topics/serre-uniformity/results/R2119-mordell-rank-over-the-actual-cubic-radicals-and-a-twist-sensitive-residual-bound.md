# Mordell rank over the actual cubic radicals and a twist-sensitive residual bound

Let $Q_{0,r}$ be the rational thirds of [the Mordell companion theorem](R2119-two-independent-mordell-points-and-a-rational-third-from-the-three-odd-marks.md), on $B_r:y^2=x^3-1728\Delta_r$. Use its good profiles, one per $r$, discarding also the bounded exceptional set of the archimedean argument there if $H_\infty\ge H/2$. Write $\Delta_r=D\lambda_r^2$ for a fixed rational $D\ne0$ and $\lambda_r\in\mathbf Q^\times$. We take the positive real direction for rational cube roots, meaning the real cube root with the sign of its argument. Group the profiles by the class $\xi$ of $\lambda_r$ modulo rational cubes. For each class identify all its curves over $\mathbf Q$ with one representative $B_\xi$ by the rational coordinate scalings. Write
$$
               L=\mathbf Q(\mu_3,\sqrt[3]{\lambda_r}:r),\qquad
               B_*:y^2=x^3-1728D .
$$
Map each point to $B_*(L)$ by dividing its two coordinates by $(\sqrt[3]{\lambda_r})^2,\lambda_r$, respectively.

**Theorem (proved).** On any subfamily of size $M\ge p^\nu$ for fixed $\nu>0$, the images have rank at least $M p^{-o(1)}$ in $B_*(L)$. This rank equals their rank in the direct sum of the $B_\xi(\mathbf Q)$. In fact the points of a single class have rank at least a fixed positive multiple of their number divided by $(\log p)^2$.

The residual ranks in the ambient groups modulo $p$ also agree for the direct sum and $B_*(L)$. Write $R_\xi$ for the rational rank in one class, $d_\xi$ for the residual rank there and
$$
       \mathcal R_\xi=\sum_{6\nmid v_q(-1728\Delta_r)}\log q
                 \quad (r\text{ in class }\xi).
$$
For every nonempty class and an absolute $C$,
$$
 d_\xi\ \ge\
 R_\xi\left(1-\frac{\log(C R_\xi H/(1+\mathcal R_\xi))}{2\log p}\right).
                                                                    \tag{1}
$$
Consequently if $H\le p^{3/2-\epsilon}$ for fixed $\epsilon>0$, the full family has residual rank at least $p^{1/2-o(1)}$. The same conclusion holds at arbitrary height if $p^{1/2-o(1)}$ profiles belong to classes with $H/(1+\mathcal R_\xi)\le p^{3/2-\epsilon}$.

## 1. Cubic characters

Rational scalings between curves in one class preserve the displayed set of primes. The group $\operatorname{Gal}(L/\mathbf Q(\mu_3))$ acts on the images by the character $\sigma\mapsto \sigma(\sqrt[3]{\lambda_r})/\sqrt[3]{\lambda_r}$ via $(x,y)\mapsto(\zeta x,y)$ for $\zeta^3=1$. Distinct classes give distinct characters because restriction to the quadratic field is injective modulo cubes by the norm. The order of this group is a power of three. Over the rationals on the point module tensored with $\mathbf Q$, or modulo $p$, the character projectors separate the respective subspaces: use the sum of the inverse character values times the group elements, divided by the group order. Here values are endomorphisms of $B_*$, with $1+\zeta_3+\zeta_3^2=0$ in its endomorphism ring for a primitive cube root. Each representative embeds modulo $p$ by first base changing to $L$ and then using the isomorphism over $L$. Indeed the extension degree is prime to $p$ and the point trace composed with restriction is multiplication by that degree. This proves both rank equalities.

## 2. Height and separation in one class

All the points have canonical height $O(H)$ by the companion formulas and scaling each curve to the fixed curve $B_0:y^2=x^3-1728$ over an extension of degree at most six. We use that on a fixed curve $2\widehat h=h(x)+O(1)$, which follows by iteration of the two-sided height estimate for the fixed duplication map of degree four on the $x$-line. The canonical height is invariant under isomorphism, by this same limit formula. Every rational nontorsion point on any of the twists has canonical height bounded below by an absolute positive constant by Northcott on $B_0$.

Put $\beta_r=b_r+g_r/6\asymp\sqrt p$ with the notation of the companion theorem. On $B_0$, using the formal parameter $z=-x/y$, the point $Q_{0,r}$ has
$$
 \begin{array}{ll}
 v_q(z)=\beta_r(-v_q(j(E)))/p &\text{at every true pole},\\[2mm]
 \log|z|=-\beta_r L_\infty+O(\log p),\quad
 L_\infty=(H_\infty+O(1))/p &\text{if } H_\infty\ge H/2 .
 \end{array}                                                       \tag{2}
$$
At finite poles this follows from §3 of the companion theorem since the raw coordinates of $Q_{0,r}$ have unit leading terms. At infinity those coordinates tend to $(1296,-46656)$. To see the precise size of the discriminant, the three differences $R_i-R_j$ have logarithmic absolute values $-(b_r+g_r/2)L_\infty+O(\log p)$ for the pair $1,2$ and $-b_r L_\infty+O(\log p)$ for the other two pairs by §2 of [the anharmonic rank theorem](R2119-half-power-anharmonic-rank-on-completely-split-good-primes-at-every-height.md). Their counterparts $z_i-z_j$ differ by factors tending to three in the notation of the companion theorem. This gives $\log|\Delta_r|=-(6b_r+g_r)L_\infty+O(\log p)$ and proves (2). Choices of scaling to $B_0$ differ only by automorphisms multiplying the formal parameter by a sixth root of unity. In each class use a common scaling after the rational identifications.

Among $m$ members of one class retain one per distinct $\beta_r$ and then the largest residue class of $6\beta_r$ modulo $6G$ where $G=\lceil(\log p)^2\rceil$. Multiplicities are bounded as $f,\mu$ have boundedly many choices and then $\beta_r$ determines $r$. We have $m'\gg m/G$ points left with depth spacing at least $G$. For small absolute $c>0$ let $B=\lfloor\exp(c G H/p)\rfloor$. Sums of these points with integer digits $0$ through $B-1$ are distinct modulo torsion.

Indeed if $H_\infty\ge H/2$, the local logarithms on $B_0$ from (2) have magnitudes starting below $B^{-3}$ and separated by factors at least $B^3$, since the local logarithm has derivative one in the chosen parameter up to sign. A first nonzero digit difference dominates and the total is too small to be nonzero torsion, using finiteness of the bounded-degree torsion on $B_0$ (all sums in a class use a common field of degree at most six). Otherwise use the formal logarithm at every true pole, which preserves these orders since they exceed $1/(q-1)$. A torsion sum would have zero logarithm. Its first active coefficient $a$ would have to satisfy
$$
                      v_q(a)\ge G(-v_q(j(E)))/p
$$
simultaneously there. This implies $|a|\ge\exp(GH/(2p))>B$, impossible.

In the Euclidean canonical norm $\sqrt{\widehat h}$ the digit sums have norm $O(m' B\sqrt H)$ and their separation is bounded below absolutely. Consequently $B^{m'}\le(1+C m' B\sqrt H)^{R_\xi}$, so $R_\xi\ge(1-o(1))m'$ by $H\gg p$. Summing over classes proves the rank assertion.

## 3. The minimum on the twist and saturation

Put $b=-1728\Delta_r$. For a rational nontorsion point $(x,y)$ on $y^2=x^3+b$, both coordinates are nonzero since points with $x=0$ or $y=0$ are torsion. Put $t=x^3/b$. Every prime with $6\nmid v_q(b)$ is detected by a nonzero valuation of $t$ or $t+1=y^2/b$. Thus
$$
           \mathcal R_\xi\le 2h(t)+2h(t+1)\le C_1\widehat h(x,y)+C_2 .
$$
For the last inequality scale to $B_0$, where $t$ is the cube of the scaled $x$ divided by $-1728$. With the absolute minimum of §2 this gives $\widehat h\gg1+\mathcal R_\xi$.

In the free rational Mordell–Weil lattice of the class choose $R_\xi$ independent family members. Their parallelepiped volume is at most $(C_3\sqrt H)^{R_\xi}$. Its saturated span has covolume at least $(c_3\sqrt{(1+\mathcal R_\xi)/R_\xi})^{R_\xi}$ by packing balls of radius half the minimum norm (or inscribed cubes). The index is divisible by $p^{R_\xi-d_\xi}$ by Smith normal form, since the chosen subset has residual rank at most $d_\xi$ even after projection off torsion. This proves (1). Finally $R_\xi\le O(\sqrt p)$ by the parameter range, so the stated hypotheses give $d_\xi\gg_\epsilon R_\xi$ on the indicated classes.
