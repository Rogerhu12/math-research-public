# Exact transverse intersections and two fixed Eisenstein convolutions

**会话核验：2026-11-30。** 依赖[两原绝对cycle](R1082-two-absolute-cycles-and-the-old-elliptic-torsion-coordinate.md)与[完整核V](R1082-absolute-weil-pairing-of-the-original-marked-cusp-paths.md)。根逐项核flag坐标的ab、正负两交点方向、137处分歧支、ℓ共同因子的单次减项，以及全部T_(ℓ^i)壳的望远求和。本文使用proper路(137/p)=+1，不与独立D4路的−1 CRT叠用。

Work under (49)–(50) and use their two absolute cycles, all 136 paths in $w_\chi$ and all four paths in $w_-$. Put $q=137$, $\chi=(\cdot/137)$, $\epsilon=\chi_{-8}$ and $\alpha=\chi\epsilon$. Let $\ell$ be the actual good prime in (44), (46) inducing $J$ in the specified cohomology; in particular $\ell\equiv1\bmod 32q p^3$. All equalities of intersection numbers below are in $\mathbf F_p$, with the order of the two cycles chosen so that an eastward transverse crossing against an upward vertical path contributes $+1$. Reversing this convention negates all the coefficients together.

**Which part of the quadratic correspondence to use.** Put
$$
 K=\tfrac14\sum_{a,b\in\mathbf F_p}(ab)^2\tau_{a,b}.
$$
The image of this symmetric operator is in the same degree-two rectangle as (47). On the complete marked class one has $eK D_\chi=eV D_\chi$, where $e=\mathcal P(J+J^{-1})$ on that rectangle. Indeed in the logarithmic coordinates of (47), $\sum\tau_{a,b}=Z^{p-1}=N^{p-1}$ and $\sum ab\tau_{a,b}=Z^{p-2}=-N^{p-2}+N^{p-1}/2$. Each dies on the localized positive-reversal $D_\chi$: (50) places its image in $Q/p$ in $N^2Q/p$ and $N^2:Q/p\to M/p$ on a Betti line is $N$ times a unit, up to its irrelevant top term. The other reversal sign vanishes by the full Fricke relation in (46). The zero of these terms is claimed after the original projector. For $K$ alone the subsequent geometric calculation is exact before any projector.

**Transverse crossings with determinant marked.** Center the path cover at its first middle vertex, as in (43). For $i\ge0$ the entire Hecke correspondence $T_{\ell^i}$ on $w_\chi$ has upper triangular representatives with diagonal entries $a,d$, $ad=\ell^i$ and upper entry $h\bmod d$. For fixed $d$, before reduction to one period, the centered vertical paths begin at $p(a j+qh)/(qd)$, $1\le j<q$. Put $y=qd$. After subtracting an integer the starting points are exactly $x/y$ for $x\bmod y$ with weights $\chi(x)$; the weights at $q\mid x$ are zero. Here $\chi(p a)=1$. The centered lift of such a path is represented by reciprocal-slope endpoint coordinates $(-x/y,0)$ modulo $p$, since its unreduced numerator vanishes modulo $p$. The target paths begin at $t/8$, $t=1,3,5,7$, with weight $\epsilon(t)$ and endpoint coordinates $(-t/8,0)$; $\epsilon(p)=1$. This description keeps the full $d$-term even when $x/y$ is imprimitive.

Project both systems of arcs to the fixed open curve of level 32. An interior intersection of lifts after $K$ is represented by
$$
 g=\begin{pmatrix}A&B\\ C&D\end{pmatrix}\in\Gamma_0(32)/\{\pm1\}.
$$
The image under $g$ of the source arc crosses the target arc and the two middle edges must match, so $p\mid C$. No interior crossing occurs for $C=0$ because the lines are vertical and their rational starting points have respectively odd denominator and denominator 8. Otherwise choose $C>0$. Put $u=8A-tC$, $v=Cx+Dy$. The two boundary values $g\infty=A/C$ and $g(x/y)=A/C-y/(Cv)$ bracket $t/8$ strictly exactly when $0<uv<8y$. The orientation is $\mathrm{sgn}(v)$. Here $v\ne0$ at a transverse crossing, and $t/8$ cannot coincide with either endpoint since the two initial tame cusp levels and the cusp at infinity are different. Compactified curves require one check. The only shared tame cusp is $\infty$. In its centered standard middle-edge fiber its stabilizer $T$ translates the first coordinate by one and fixes the second. The paths with second coordinate zero have terminal cusp equal to that of the target; any correspondence from them returning to this same cusp has increment $b=0$, so its weight under $K$ is exactly zero. Equivalently truncate the arms near the cusp and join the degree-zero endpoints along its circle. All possible circle contributions have this zero weight. The two kinds of starting cusp already have different tame levels. This accounts for all boundary and interior contributions, including multiplicities of separate lifted arcs.

The chart change under right multiplication by $g$ on a middle-edge fiber is
$$
 (r,k)\longmapsto ((B+rD)/A,(Ak+C/p)/D).
$$
Indeed for a representative of the flag these coordinates are the first-row ratio of right entry to left modulo $p$ and the bottom-row ratio of left entry to right divided by $p$ modulo $p$. Thus the translated source must equal the target flag transported by $g$. The product of its required two increments satisfies
$$
 ab=\frac{C}{pD}\left(\frac{B-tD/8}{A}+\frac{x}{y}\right)
       =\frac{uv-8y}{8py}\pmod p .
$$
For the last equality use $AD-BC=1$, which gives
$C(8Ax+8By-tDy)=uv-8y+tC^2x$, and $AD\equiv1\bmod p$. In particular $C\mid(8y-uv)$ and $32p\le C<8y$. The sum is finite for every $d$.

**Removing the four angular and all additive labels.** Write $C=8c$, $4p\mid c$, and $u=8U$. For $U,v>0$ put $y-Uv=cb_0$. Thus $b_0>0$. Since $y$ is odd, $A=U+t c$ and $Av\equiv y\bmod8c$, both $U$ and $v$ are odd. The conditions for a crossing become exactly
$$
 (U,8c)=1,\qquad b_0\equiv t v\bmod8 .
$$
They give an odd $b_0$ and determine the unique $t\in(\mathbf Z/8)^\times$. Conversely take $D$ inverse to $A$ modulo $8c$; then $x\equiv(v-yD)/(8c)\bmod y$ is well-defined and gives the unique original $x$. The representative $0\le x<y$ determines $D$ and then $B$ uniquely. The negative $U,v$ branch gives an equal contribution: it sends $t$ to $-t\bmod8$, flips the crossing orientation and preserves the remaining even quadratic character. More explicitly for $q\nmid c$ one has $\chi(x)=\chi(v)\chi(c)$, since $\chi(8)=1$. For $q\mid c$, $(U,c)=1$ implies $q\mid v$ and the identity $8A x\equiv tv-b_0\bmod q$ gives $\chi(x)=\chi(b_0)\chi(U)$, using $\chi(-1)=1$. These formulas also verify the claimed equality of both branches when any factor vanishes.

Write $c=4pl$, so $\chi(4p)=1$. For $q\nmid l$ the combined character factor at positive $U,v$ is $\chi(l)\epsilon(b_0)\alpha(v)$. For $q\mid l$ substitute $l=q l'$, $v=qv'$ to obtain $d-Uv'=4p l'b_0$. Its factor is $\alpha(b_0)\chi(U)\epsilon(v')$, because $\epsilon(q)=1$. The condition $(U,q)=1$ in the latter case is already enforced by $\chi(U)$, and the former case extends over all $l$ since $\chi(l)=0$ at $q\mid l$. At either branch the only remaining possibly common prime in $U,l$ (or $U,l'$) is $\ell$, since it must divide $y$. Also $p\nmid y$. The twofold orientation count and the factor $(ab)^2/4$ give respectively the positive rational weights $8(lb_0/y)^2$ and $8(l'b_0/d)^2$ to these terms. All denominators are units modulo $p$.

Put $a(n)=(\chi*\epsilon)(n)$ and $b(n)=(1*\alpha)(n)$ for positive integers. Define the two full positive-index convolutions
$$
 A_p(Y)=\sum_{m+4pn=Y}n^2a(n)b(m),\qquad
 B_p(Y)=\sum_{m+4pn=Y}n^2b(n)a(m),\qquad m,n\ge1 .
$$
For $d=\ell^j$ put
$$
 H_j=\frac{A_p(qd)}{(qd)^2}+\frac{B_p(d)}{d^2},\qquad H_{-1}=0.
$$
Dropping the $\ell$-coprimality gives exactly $8H_j$ for that denominator by elementary factorization of $n,m$. If $j>0$, the contribution to subtract has $\ell\mid U$ and $\ell\mid l$ or $l'$. Divide these two variables by $\ell$. This gives precisely $8H_{j-1}$ with no further coprimality test, as the character values at $\ell$ are all one and both numerator index and denominator lose the same factor. For $j=0$ no such correction occurs. All the divisors $d\mid\ell^i$ really occur in $T_{\ell^i}$. Consequently
$$
 (K T_{\ell^i} w_\chi,w_-)_{\rm int}=8H_i\pmod p . \tag{51}
$$

If $\mathcal P(Y)=u_0+u_1Y+u_2Y^2+u_3Y^3$ is the physical projector from (46), set $h_i=H_i$. Combining (49), (51) and the genuine weight-two trivial-character Hecke recurrence gives
$$
 B_{p-4}\ne0\bmod p
 \quad\Longleftrightarrow\quad
 (u_0+\ell u_2)h_0+(u_1+2\ell u_3)h_1+u_2h_2+u_3h_3\ne0\bmod p .
 \tag{52}
$$
For $p>137$, $h_0=0$. A fixed shell with $d\le4p/137$ has no crossings at all, by the bound on $C$ above. This vanishing concerns the full nonconstant quadratic correspondence, irrespective of any affine-origin choices. The projector in (52) is chosen in the actual finite Galois image. A fixed finite collection of good Hecke operators giving the same projector for all $p$ is not established. Locally ordinary systems in the rectangle can be globally irreducible and can be $p$-new. Specifying their local inertia exponents does not reduce them to globally reducible characters of fixed tame conductor.

The arithmetic functions $a,b$ are precisely the nonconstant coefficients of the weight-one Eisenstein series for $(\chi,\epsilon)$ and $(1,\alpha)$. The ramified branch contributes the reversed convolution $B_p$. Equations (51) and (52) use all its terms and the individual finite character zeros. They reduce the physical nonvanishing question to an explicit sum; nonvanishing for infinitely many study primes remains to be proved.
