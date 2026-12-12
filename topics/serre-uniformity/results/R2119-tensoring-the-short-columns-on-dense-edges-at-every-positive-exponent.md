# Tensoring the short columns on dense edges at every positive exponent

**Theorem (proved).** Let $K,G,h,D,S,f$ be as in [the full table theorem](R2119-bounded-rank-blocks-on-the-whole-ordinary-class-group-are-impossible.md), with $D\to\infty$. Let $\beta>0$ be **any** fixed exponent. Suppose there is a set $\mathcal B$ of $M=D^{\beta+o(1)}$ distinct integral ideals of norm $\le D^\beta$. Let a graph of density $D^{-o(1)}$ on $G\times\mathcal B$ have $c/[b]\in S$ on its edges. For each fixed $n$, for all sufficiently large indices there is a complete $n$-square on which
$$
                              f(c/[b])
$$
has nonzero determinant. No lower bound such as $\beta\ge1/4$ is needed in this implication. The supply hypothesis for very short ideals is separate.

More generally take an arbitrary list of labels in $G$ of polynomial size, with repetitions allowed. It suffices that for some fixed power of two $k$ the list of all ordered $k$-fold products has ratio energy at most $D^{o(1)} M^{4k}/h$. Here the ratio energy is the sum of the squared multiplicities of each ratio of two list entries.

## 1. A dense factorization squares to a dense factorization

Write $B$ for any finite index set with labels $b_x\in G$. Suppose on an edge set $E\subseteq G\times B$ of density $\rho$ we have
$$
                 f(u/b_x)=R_u L_x
$$
with complex rows and columns of length $s\ge1$. The function need only be defined on the labels of edges. We will factor $f(c/(b_x b_y))$ in dimension $s^2$ on a subset of $G\times (B\times B)$ of density at least $\rho^{2(s+1)}/(s+1)$.

For fixed $c,x$ put
$$
          Y_{cx}=\{y:(c/b_x,y)\in E,\ (c/b_y,x)\in E\}.
$$
Averaging $|Y_{cx}|/|B|$ over $c,x$ gives at least $\rho^2$. Indeed put $z=c/(b_x b_y)$, so for uniform $c,x,y$ the variables $z,x,y$ are independent uniform. The two conditions become $(zb_y,y),(zb_x,x)\in E$ and we average a square over $z$.

For $s+1$ independent uniform samples $y_1,\ldots,y_s,y$ from a nonempty $Y_{cx}$ the last column $L_y$ belongs to the span of the first $s$ with probability at least $1/(s+1)$. At least one sample is redundant in every tuple by the dimension bound, and the distribution is exchangeable. Thus for independent uniform samples from all of $B$ the probability of simultaneous membership in $Y_{cx}$ and this span condition is at least
$$
                      \frac1{s+1}(|Y_{cx}|/|B|)^{s+1}.
$$
By Jensen and averaging fix $y_1,\ldots,y_s$ leaving at least the claimed proportion of triples $(c,x,y)$. On these triples choose coefficients $a_i(y)$ depending only on $y$ with $L_y=\sum_i a_i(y)L_{y_i}$. We have
$$
\begin{aligned}
 f(c/(b_x b_y))
    &=R_{c/b_x}L_y\\
    &=\sum_i a_i(y) R_{c/b_x} L_{y_i}\\
    &=\sum_i a_i(y) R_{c/b_{y_i}} L_x .
\end{aligned}
$$
The last equality uses both incidences for each fixed witness, with the same label. The stacked rows on the last line depend only on $c$ and the stacked columns only on $(x,y)$. This is the required factorization. No independence of the witness columns is assumed.

## 2. Iteration and energy

If the asserted nonzero square fails on a subsequence, every complete rectangle there has rank at most $n-1$ by the minor criterion. The case $n=1$ is immediate since $f$ is nonzero. The pivot argument of [§1 of the full table theorem](R2119-bounded-rank-blocks-on-the-whole-ordinary-class-group-are-impossible.md) gives a factorization of fixed dimension on a subgraph of density $D^{-o(1)}$. Iterate §1 a fixed number of times to reach the ordered $k$-fold list. The dimension remains bounded and the density remains $D^{-o(1)}$. With the assumed ratio energy the [labelled-list version of the short columns theorem](R2119-from-short-ideal-columns-to-the-full-class-multiplication-table.md) gives a contradiction.

For the ideals of the theorem choose $k$ a fixed power of two with $k\beta\ge1/4$. Each coincidence of ratios gives a principal integral ideal of norm $\le D^{4k\beta}$ by multiplying the $4k$ ideals with the appropriate conjugations. The number of such principal ideals is
$$
             O(1+D^{2k\beta}+D^{4k\beta}/\sqrt D)
                                 \ll D^{4k\beta-1/2}
$$
by counting generators in the integral basis. For each ideal the number of ordered factorizations into $4k$ ideals is $D^{o(1)}$ by the divisor bound for a fixed number of factors in degree two. Conjugation is bijective and the original list has no repetitions. This proves the required energy bound including all repetitions on the product list.

## 3. Consequence for the common ideal value

In §1 of [the three-eighths theorem](R2119-three-eighths-for-every-enhanced-product-by-excluding-the-entire-common-ideal-fibre.md) one may replace the assumption $\theta>3/8$ by
$$
                        \theta>1/4+\beta/2
$$
whenever $D^{\beta+o(1)}$ **primitive** ideals of norms $\le D^\beta$ are available, with $0<\beta<1/2$. Indeed these columns are prime to the inert factors of $P$, and the only size test in the short relation there is $D^{1/4+\beta/2+o(1)}<P$ by a fixed power. Apply the present theorem instead of the earlier short columns theorem. This concerns the common value obstruction, without assuming that the trace sample producing that value is available at a shorter scale.
