# R3154 — The exact defect at every punctured first-layer fiber on the wild tower and a uniform geometric improvement at short inert primes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-exact-defect-at-every-punctured-first-layer-fiber-on-the-wild-tower-and-a-uniform-geometric-improvement-at-short-inert-primes.md)。以下保留全部证明正文。

# The exact defect at every punctured first-layer fiber on the wild tower and a uniform geometric improvement at short inert primes

Use the fixed $E=E_{225}$, $K=\mathbf Q(\sqrt{-3})$, fine old marking of level $M$, strong split ordinary study ray, and projective ring class tower $L_b$ of the [short-prime local point theorem](../notes/2026-12-13-full-local-mordell-weil-surjectivity-and-no-relaxation-of-any-usual-primary-selmer-condition-above-one-short-prime-on-the-wild-tower.md). For a sufficiently large study prime $p$ take one of the simultaneous short inert primes $q$ of that result, with $q\equiv-1\bmod Mp$, $p\parallel q+1$, $q=o(p^2)$, and the old rational point and its CM multiple giving independent local reductions. In particular the conclusions apply on the dyadic ranges of the cited theorem, for almost every study prime on its ray. Fix a place $v$ of $L_1$ above $q$. Let
$$
 k_j=L_{1+j},\qquad G_j=\operatorname{Gal}(k_j/L_1),\qquad
 S_j=\{w\mid v\text{ in }k_j\},\qquad R_j=\mathbf F_p[G_j].
$$
These place sets are free $G_j$-orbits. Use a compatible base place and topological generator $\gamma$, and write $t=\gamma-1$, so $R_j=\mathbf F_p[t]/(t^{p^j})$. The residue field is $\mathbf F_{q^2}$ throughout. Multiplication by $(q+1)/p$ after reduction identifies every local quotient $E(k_{j,w})/p^h$, $h\ge1$, with $E[p]$.

There are integers $\nu_0=0$ and $0\le\nu_1\le\nu_2\le\cdots\le p-2$ such that the image of actual global points at these places is, for every $h$,
$$
       \operatorname{im}\left(E(k_j)/p^h\longrightarrow E[p]^{S_j}\right)
                              =(t^{\nu_j}R_j)^2.                    \tag{1}
$$
The two coordinates are the CM slots. For $j\ge1$ and any subset $D\subseteq S_j$, denote by $b(D)$ the number of distinct places of $L_2$ under members of $D$. On projecting (1) to the surviving places $S_j\setminus D$, the exact cokernel dimension over $\mathbf F_p$ is
$$
                               2\max(0,\nu_j-b(D)).                  \tag{2}
$$
In particular one can retain at least $p^j-(p-2)$ of the $p^j$ places simultaneously with full genuine point surjectivity. One omitted place from each of $\nu_j$ distinct first subfibers is optimal. Removing the usual Selmer conditions at all the retained places in any surjective case changes neither the usual finite-level $p^h$-Selmer group nor its $p^\infty$ direct limit.

The increasing exponents stabilize to an integer $\nu\le p-2$. In the norm inverse limit the image of norm-compatible actual point classes modulo $p$ equals $(t^\nu\mathbf F_p[[t]])^2$, a finite-codimension submodule of the two local completed group rings. Under restriction the direct limit of the images is the entire space of pairs of locally constant $\mathbf F_p$-valued functions on $\mathbf Z_p$. These assertions concern one full fiber over $L_1$. The earlier short-prime theorem gives surjectivity without deletions over a single place of $L_i$ for $i\ge2$.

## The two equal ideals and the norm bound

The image on the full fiber is $G_j$-stable. Integral CM endomorphisms over $K$ give each of the two residual idempotents by Chinese remaindering, so its two factors are ideals of $R_j$. Every ideal has the form $t^uR_j$, allowing also zero. A Frobenius over the rational $q$ fixing the base place acts on the wild group by inversion and on the target by interchanging the CM factors. Inversion sends $t$ to a unit times $t$. With the residue identifications obtained from the base place, this interchanges the two ideals and proves their exponents equal. For $j=0$, the two independent old reductions give the stated equality. The image is independent of $h$ since all local targets have exponent $p$.

For $j\ge1$, restrict to the descendants of just one of the $p$ places of $L_2$. The short-prime local theorem gives surjectivity there, so one can choose point readings with nonzero sum on this subfiber. Summing in each subfiber is the natural group-ring quotient $R_j\to R_1$. It annihilates $t^p$, proving $\nu_j\le p-1$. The norm from $k_{j+1}$ to $k_j$ projects local readings by the same rule. The projection of $t^{\nu_{j+1}}R_{j+1}$ is contained in $t^{\nu_j}R_j$, proving monotonicity (also in the case where the projected ideal is zero). The section on a smaller subfiber used here need not control any of the other first subfibers.

## A geometric exclusion of the largest exponent

Keep the fine level, so the marked Brandt vertex measures on a norm fiber can be taken equal. On the fixed component of the original CM root write $F(z)=[(q+1)/p]\overline{\Phi(z)}\in E[p]$ for the reduction of the actual fixed elliptic map. Each set $H_c=\{z:F(z)=c\}$ in the target norm fiber has size at most $D((q+1)/p)^2$, where $D$ is the fixed degree of $\Phi$. The fiber has cardinality $V\asymp_M q$. These facts, component preservation by $p\equiv1\bmod M$, and the Ramanujan bound on the complement of the norm characters are established in the [original two-step Brandt estimate](../notes/2026-12-13-almost-every-ordinary-study-prime-has-a-short-inert-reduction-with-many-actual-kummer-values-in-every-large-set-of-first-directions.md). In particular $\max_c\mu_c=o(1)$ for $\mu_c=|H_c|/V$.

At a source vertex $y$, put $n_{y,c}=(T_p\mathbf1_{H_c})(y)$, counting edges with multiplicity. The constant part is $(p+1)\mu_c$. The squared operator norm off the norm characters is at most $4p$. Sum the individual variance estimates over the entire partition to get
$$
 \sum_y\sum_c(n_{y,c}-(p+1)\mu_c)^2
                   \le 4p\sum_c |H_c| \ll_M pV.                     \tag{3}
$$
Let $B$ be the vertices with $n_{y,c}\ge p$ for some $c$. Each contributes $\gg p^2$ in (3), so $|B|\ll_M V/p$. From the fixed root $x$, the fraction of all $p+1$ edges entering $B$ is at most
$$
             O_M\left(\frac{|B|}{V}+\sqrt{\frac{|B|}{p}}\right)
                 \ll_M \frac1p+\frac{\sqrt q}{p}=o(1).              \tag{4}
$$
This is the one-step row estimate, obtained by pairing $T_p\mathbf1_B$ with $\delta_x$. Discarding the two horizontal starts leaves a genuine depth-one parent with at least two distinct forward colors. The previous two-step result bounded lists constant on the entire sphere, including their common returning color. Equations (3) and (4) permit the color on the forward list to depend on each parent, with arbitrary returning color.

Suppose now $\nu_j=p-1$. The quotient $R_j\to R_1$ of every actual point reading is a constant coefficient vector, because $t^{p-1}=1+\gamma+\cdots+\gamma^{p-1}$ in $R_1$. Reduce any genuine depth-$1+j$ CM descendant at the fixed place over $q$. Its $G_j$-translates list all descendants of its depth-one parent, and the quotient sums over the children of each depth-two branch, with the same fixed residue identification. For $j=1$ this asserts constancy of $F$ on the forward neighbors of each such depth-one parent. For $j\ge2$ the sums on the depth-two branches $y$ are $a^{j-2}U(y)$, where $a=a_p(E)\bmod p$ is nonzero and
$$
                 U(y)=aF(y)-F(y^-)+C .
$$
Here $y^-$ is the common parent and $C$ the fixed point-normalization term. The [forward trace recurrence](../notes/2026-12-13-one-short-inert-prime-recovers-every-wild-coefficient-above-a-true-second-level-branch-in-the-original-integer-angular-coordinate.md) follows by removing one returning edge from $T_p$ and then summing the $p$ children in characteristic $p$. The sums being constant again makes $F(y)$ constant. This reasoning applies to descendants of every true depth-one parent of $x$, as each is represented by a genuine point in $k_j$ and (1) refers to all global points. It contradicts (4) and proves $\nu_j\le p-2$ for every $j$.

More quantitatively, for any integer $d\ge1$ with $d\max_c\mu_c=o(1)$, the proportion of true first parents with at most $d$ different forward colors is
$$
                    O_M\left(\frac d p+\frac{\sqrt{dq}}p\right).      \tag{5}
$$
For a bad parent choose the at most $d$ colors containing its $p$ forward edges. On these cells the sum of the deviations in (3) is at least $p-(p+1)d\max_c\mu_c$, hence the sum of their squares is $\gg p^2/d$. Apply (3) and then the row estimate used in (4). In particular for $d=o(p^2/q)$ almost every individual direction has more than $d$ forward colors. This gives a statement on individual lists in the original frame, in addition to the older bound on the union of the lists of any sufficiently large set of first directions.

## Puncturing and passage to the tower

Write a scalar reading as $\sum_{a=0}^{p^j-1}c_a(1+t)^a$. Membership in $t^uR_j$ amounts to the $u$ linear checks with columns $(\binom ah)_{0\le h<u}$. For $u=\nu_j<p$, these columns depend only on $a\bmod p$. Distinct residue classes give distinct polynomial evaluation columns; any $m\le u$ have rank $m$ by the Vandermonde determinant, since every $h!$ in the required rows is a unit. The original full check matrix has rank $u$. Its columns on $D$ therefore span dimension $\min(u,b(D))$. Arbitrary prescribed values on the complement extend precisely when their check vector belongs to this span, giving (2) on taking both CM slots. The absence of any relaxed Selmer increment in the surjective cases follows from the perfect local finite/singular pairings and the global sum of local invariants applied to the point classes, as in the earlier local theorem. At $p^\infty$ take the direct limit of the compatible finite conditions.

After stabilization the norm-transition maps project $t^\nu R_{j+1}$ onto $t^\nu R_j$. This gives the claimed inverse limit, including its projections to the earlier levels. Every compatible local vector in that limit has compatible point lifts: the fibers in the finite groups $E(k_j)/p$ are nonempty and finite, and the lift of a point at the largest of any finite list of levels gives compatible lifts at all earlier levels by trace. Compactness supplies the infinite compatible choice. Restriction, in contrast, repeats each local entry on all its children. Its group-ring expression is multiplication by $\sum_{h=0}^{p-1}\gamma^{h p^j}=t^{p^{j+1}-p^j}$ after lifting the coefficients. Thus every local vector becomes an actual point reading after restriction to a sufficiently high level. This proves the direct-limit assertion.

## A shorter conductor criterion for zero defect

There is a deterministic improvement if $q$ is even shorter. Suppose that $q\equiv-1\bmod Mp$, $p^{1+\delta}<q=o(p^{3/2})$ for a fixed $\delta>0$, under the same old graph and good-reduction hypotheses. At the fixed root the number of ordered first-step collisions of different directions is $O_{\eta,M}((1+p^2/q)p^\eta)$ by the explicit norm count in the two-step Brandt estimate. Choosing $\eta<\delta$ gives $o(p)$ collisions. Hence the nonhorizontal first sphere contains $(1-o(1))p$ different vertices, whereas a single $F$-fiber has size at most $D((q+1)/p)^2=o(p)$. Two first parents have different $F$-values. Their forward sums are $aF(y)-F(x)+C$, so at least one such sum is nonzero. On its descendants at every depth the group-ring augmentation of the actual readings is nonzero in one CM slot by the forward trace formula, and a Frobenius over $q$ supplies the conjugate slot. Both ideals are then the entire $R_j$ for $j\ge1$; at $j=0$ one uses the actual trace of the depth-two point with nonzero reading and its projected Frobenius conjugate. This criterion requires no separate nonvanishing of a rational point at that $q$. The dyadic supply in the earlier strong-ray theorem does not establish the shorter inequality. The complete collection of local directions here is attached to the full point group. The designated tame character governing the original usual primary group still requires a separate noncancellation.
