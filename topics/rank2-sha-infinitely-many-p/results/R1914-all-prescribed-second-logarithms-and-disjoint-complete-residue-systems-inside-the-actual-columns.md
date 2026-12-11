# R1914 — All prescribed second logarithms and disjoint complete residue systems inside the actual columns

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-all-prescribed-second-logarithms-and-disjoint-complete-residue-systems-inside-the-actual-columns.md)。以下保留全部证明正文。

# All prescribed second logarithms and disjoint complete residue systems inside the actual columns

Keep $b=b_{EE}$, $B_v$, $L(v)$, $P$, $G$, $\mathcal Y$, $\mathcal Y_J$ and $\mu_J$ from [the grouped rank theorem](../notes/2026-12-11-full-integral-rank-after-grouping-by-the-actual-first-logarithm-and-uniform-column-deletions.md). Use large distinct inert primes $q,r$, an odd common divisor $n>1$ of $q+1,r+1$ with sufficiently large least prime factor and surjections $i_t:C_t\to\mathbf Z/n$ at both primes. Take $J=\ker i_q$ and $I=q(q-1)n$. Put $R=\mathbf Z/n$. Thus $B_v$ is the integral column grouped by the first logarithm and $L(v)=\sum_j j B_v(j)\bmod n$.

For $r>q^{27}$ the following holds inside **every prescribed second fiber** $i_r(v)=h$, simultaneously for all $h$. There are disjoint sets $D_s$ of exactly $q-1$ actual columns each, one for every $s\in R$, such that with a common unit $u\in R^\times$
$$
 \begin{split}
           \sum_{v\in D_s}L(v)&=us,\\
     \sum_{v\in D_s} B_v-\sum_{v\in D_t}B_v&=u(e_s-e_t)
                          \quad\text{in }R^n.                       \tag{1}
 \end{split}
$$
Here $e_s$ is the coordinate vector. Thus, for example, in the fiber $h=1$ the sums of the **actual mixed weights** over these disjoint sets give a complete residue system. Neither logarithm has to be changed. There are $\gg r/(nI)$ mutually disjoint copies per fiber with the same $u$. With sets of size $2(q-1)$ and unit $2u$ the number of disjoint copies rises to $\gg r/I$.

We also separate the entire contraction exactly. In each second fiber one can delete complete systems of frames having **zero integral grouped sum**, until only
$$
               O\left(\frac{r+1}{n}\, n\sqrt{\log r}
                              \left(\frac{I^6}{r}\right)^{1/8}\right)       \tag{2}
$$
columns remain. The implied constant is absolute for this fixed old quotient. The mixed moment modulo $n$ of these remaining columns over all fibers is the original one. As $q\to\infty$ in this range the retained proportion tends to zero. This last assertion concerns deletion with no change in the contraction. The selected sets in (1) need not survive that deletion.

## 1. A split-prime average with the second logarithm held fixed

Represent the $r$-neighbors of the identity by adeles $x_v$, with the given $q$-frame unchanged. For a function $H$ on $\mathcal Y_J$ put
$$
     M_h(H)=\frac n{r+1}\sum_{i_r(v)=h} H(x_v),\qquad
     M(H)=\frac1n\sum_h M_h(H).
$$
Write $\mu=\mu_J$. For a nonempty subset $D$ of the negative part of $\mathcal Y_J$, $m=\mu(D)$, we show
$$
        |M_h(1_D)-2m|
               \ll n\sqrt{\log r}\,(I/r)^{1/8} m^{3/8}.           \tag{3}
$$
For the proof take $H=1_D-2m1_-$, orthogonal to both norm characters. Its supremum is at most one and its squared probability norm is at most $m$. The same two-character statement holds on the further covers below, since the added Iwahori subgroups have all unit determinants.

Take split primes $l\in[X,2X]$ outside $30qr$, with $X=n(rm/I)^{1/4}$. Since $m\gg1/I$, the range in the assertion ensures $X$ tends to infinity and $X<r/3$. There are $\gg X/\log X$ such primes by the prime number theorem in progressions. Pick one Eisenstein generator $\alpha_l$ of norm $l$ and let $t_l$ be the adele equal to $\alpha_l$ at $l$ only. There are at most $n^2$ possibilities for the classes of $\alpha_l^{-1}$ at $q$ modulo $J$ and at $r$ modulo $\ker i_r$. Keep a common pair for a set $\mathcal L$ of size
$$
                          B\gg X/(n^2\log X).
$$
Use $k$ supported at $q$ in the compact torus representing the common first class, and let $c$ be the common second logarithm. Set $H_l(x)=H(x t_l k^{-1})$. Then
$$
                         M_{h-c}(H_l)=M_h(H).
$$
In fact left multiplication by the rational $\alpha_l^{-1}$ cancels the $l$ component, is absorbed at all old places by full torus invariance of the level, and at $q$ leaves a right multiplier in the preimage of $J$. At $r$ it moves the image line by the prescribed torus translation, permuting the indicated fibers bijectively. The archimedean quotient is trivial. This argument works for a general function on the stated cover and uses neither a toric character expansion nor a uniform subconvexity estimate.

Write $A=B^{-1}\sum_{\mathcal L} H_l$. Cauchy and positivity give
$$
                       |M_h(H)|^2\le n M(|A|^2).
$$
For $l,l'\in\mathcal L$, the product $H_l\overline{H_{l'}}$ lives at additional index at most $(l+1)(l'+1)$, using one Iwahori at each distinct prime. The common torus component normalizes the compact at $q$. The identity lift on this cover has probability mass $\gg1/(IX^2)$ and the product has norm at most $\sqrt m$. The two-character projection and Deligne bound from the grouped rank theorem give
$$
 M(H_l\overline{H_{l'}})=
       2\langle H_l,H_{l'}\rangle+O(X\sqrt{Im/r}).                 \tag{4}
$$
The inner product is the full probability inner product because both translates are supported on the negative part. Indeed the translating elements have positive norm sign. All functions in (4) can equivalently be integrated on the compact adelic quotient modulo center.

The diagonal inner product is at most $m$. Off the diagonal it is $\ll m/X$. To see this, cancel the common $q$ translate, which commutes with the two single-prime translations. Sandwich the remaining translations by the two local maximal compact averages since $H$ is spherical at both primes. The resulting operator is the product of the two adjacency operators divided by $(l+1)(l'+1)$, since inverse neighbors are also neighbors modulo center. On the complement of the two characters its norm is at most $4/\sqrt{ll'}$. Therefore
$$
        |M_h(H)|^2\ll n m\left(\frac{n^2\log X}{X}
                           +X\sqrt{\frac{I}{rm}}\right).
$$
Substitution proves (3).

## 2. Full sets of frames and the exact residual sum

For every negative point of the cover the relative error in (3) is at most a constant times
$$
                      \epsilon=n\sqrt{\log r}(I^6/r)^{1/8}.
$$
It tends to zero uniformly for $r>q^{27}$ since $n\le q+1$. Fix a negative old point $y$. Its frames are the orbits of its finite projective stabilizer $\Gamma_y$ on $G/J$. An orbit of size $b_0$ has mass $\mu_{\rm old}(y)b_0/I$. Every frame in that orbit gives the same grouped column by the stabilizer invariance. In each second fiber the multiplicity of this column counted at this particular orbit is
$$
       \frac{r+1}{n}\frac{2\mu_{\rm old}(y)b_0}{I}
                                     (1+O(\epsilon)).
$$
We can thus take as many disjoint copies of the full multiset indexed by $G/J$ as the minimum over these orbits of the integer part of the multiplicity divided by $b_0$. This is $\gg r/(nI)$. Summed over the fixed old quotient, the leftover count is $O(\epsilon(r+1)/n+I)$, giving (2) since the second term is absorbed. For each first line the average of its values over $G$ vanishes by transitivity and $T_q f=0$. The grouped sum over one full multiset is therefore zero over the integers, since grouping is invariant under $J$. This proves the exact deletion assertion.

## 3. Projecting the second-coordinate frames along lines

Fix one $y$ as above. Its $q$-neighbor list $F(U)$ has both signs and sums to zero. Choose coordinates on $P$ with $F(\infty)\ne F(x)$ for some finite $x$. The difference is a unit in $R$ by the bounded alphabet. Use an element $\delta$ generating the quadratic residue field over $\mathbf F_q$. Frames modulo the full torus correspond bijectively to
$$
        (z,y')\in\mathbf F_q\times\mathbf F_q^\times .
$$
In fact, the projective isomorphism from the lines of this old list to the first labels is represented by the invertible linear map sending a finite representative $(U,1)$ to $z-U+\delta y'$ and $(1,0)$ to $-1$. Every isomorphism has exactly one such normalization by target multiplication in the quadratic field.

Fix the origin in the first circle so that a representative $a$ has label $i_q([a])$ and infinity has label zero for this normalized map. For each torus frame take its corresponding lift modulo $J$ with this normalization, adjusting a fixed origin by a common translation if needed. For $d\in\mathbf F_q$ take the $q-1$ frames
$$
                           (z,y')=(x+d y',y') .
$$
These lists are disjoint for distinct $d$. Let $s=i_q([d+\delta])$. The grouped contribution of $U=x$ is $(q-1)F(x)e_s$ and that of infinity is $(q-1)F(\infty)e_0$. For each other finite $U$, the labels are those of $d+\delta+(x-U)/y'$, since multiplication by $y'$ does not matter. They traverse all finite directions except $d+\delta$. Thus the full grouped sum equals
$$
        (q-1)(F(x)e_s+F(\infty)e_0)
        -(F(x)+F(\infty))\left(\frac{q+1}n{\bf1}-e_0-e_s\right).   \tag{5}
$$
Every $s$ occurs for a finite $d$, since $(q+1)/n\ge2$. Choose one such $d$ for each $s$. Taking the difference in (5) gives the second formula in (1) with $u=F(\infty)-F(x)$ because $q=-1$ in $R$. Taking first moments gives the first formula since $\sum_{j\in R} j=0$.

For the last count, inside one full multiset take the $n$ lifts obtained by translating the first labels by $a\in R$. They are pairwise disjoint as frames modulo $J$. For a given $a$ use direction index $s-a$ in the list for $s$. The grouped differences then have indices $s,t$ but the first moment is $u(s-a)$, since every column has sum zero. Pair $a$ with $-a$ for all nonzero $a$, using oddness of $n$. The unions give both assertions of (1) with $2u$, at $2(q-1)$ columns each. There are $(n-1)/2$ such pairs per full multiset, giving the asserted count. Multiplicities throughout are realized by distinct original second lines, as guaranteed in Section 2.

The full scalar is still $\sum_h h\sum_{i_r(v)=h}L(v)$. The simultaneous residue systems prove strong variation even with the second logarithm prescribed. A nonzero full residual sum in (2) at unbounded rough moduli remains to be proved.
