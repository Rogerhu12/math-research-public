# From short ideal columns to the full class multiplication table

**Theorem (proved).** Use the field, group $G$, class representatives $I_x$ and complex values $f(x)=\lambda(I_x)$ of [the full multiplication table theorem](R2119-bounded-rank-blocks-on-the-whole-ordinary-class-group-are-impossible.md). Let $\mathcal B$ consist of $M=D^{\beta+o(1)}$ distinct integral ideals of norm at most $D^\beta$, for any fixed $\beta>1/4$. Suppose a graph on $G\times\mathcal B$ has $hM D^{-o(1)}$ edges, each with $c/[b]\in S$. Then the ranks over $\mathbf C$ on complete rectangles of the graph of
$$
                            f(c/[b])                               \tag{1}
$$
cannot be bounded by a fixed integer. Thus for each fixed size there is a complete square of that size with nonzero determinant for all sufficiently large members of the sequence. More generally the same conclusion holds for a labelled list $b\mapsto[b]\in G$ of polynomial size $M$ if the ratio multiplicities satisfy (2) below and $h=D^{1/2+o(1)}$. Distinctness of the classes of the columns is unnecessary.

## 1. Ratio multiplicities and pivots

Put $r(d)=\#\{(b,b')\in\mathcal B^2:[b']/[b]=d\}$. We have
$$
                          \sum_d r(d)^2\le D^{o(1)} M^4/h.           \tag{2}
$$
Indeed a coincidence gives a principal integral ideal
$$
                       b'_1\bar b_1\bar b'_2 b_2
$$
of norm at most $D^{4\beta}$. For any such ideal the number of ordered factorizations is $D^{o(1)}$ by the divisor bound, also with the indicated conjugations. The number of generators up to this norm is $O(1+D^{2\beta}+D^{4\beta}/\sqrt D)$ by the integral basis $1,\omega$ with imaginary part $\sqrt D/2$. This gives (2) because $\beta>1/4$.

Suppose all complete rectangles have bounded rank. Pass to a subsequence. Use the pivot argument of §1 of the full multiplication table theorem on the two different index sets, choosing the maximal $s$ for which invertible complete $s$-squares have density $D^{-o(1)}$. The argument uses only complete rectangles and the values on them, so it applies before any global rank decomposition is known. It gives a subgraph with a representation
$$
                    f(c/[b])=R_c L_b
$$
in dimension $s$ and still a density $D^{-o(1)}$ of invertible complete $s$-squares. In particular there are $h M^s D^{-o(1)}$ stars $(c,b_1,\ldots,b_s)$ on which the columns $L_{b_i}$ are independent, by taking the first row of each square.

## 2. Repeating labels and reducing to one pair per shift

We give the density bookkeeping explicitly. Write $\rho=D^{-o(1)}$ for the star proportion, choosing $\rho\le1$. Delete edges whose label $x=c/[b]$ occurs fewer than $\rho M/(4s)$ times. There are at most $h$ labels, so the loss is at most $\rho hM^s/4$ stars. The multiplicity of each retained label is unchanged by this deletion. Restrict the stars to centers having at least $\rho M/4$ retained incident edges, losing at most another $\rho hM^s/4$ stars since each row contributes at most its degree times $M^{s-1}$. By counting one additional incident column and averaging, fix $b_0$ so that at least $h M^s D^{-o(1)}$ of these stars also have $(c,b_0)$ retained.

For each $i$ choose a second occurrence of the label $c/[b_i]$, say $(cd_i,b_i')$ with $d_i=[b_i']/[b_i]$. These choices give at least $\sigma h M^{2s}$ configurations for some $\sigma=D^{-o(1)}$. Remove tuples with two equal $d_i$. For each pair of positions the loss is at most $h M^{2s-4}\sum r(d)^2$ when $s\ge2$, negligible by (2). Also discard shifts with $r(d)>A M^2/h$, choosing $A=D^{o(1)}$ large enough. Indeed if (2) has factor $F=D^{o(1)}$ then these large shifts account for at most $F M^2/A$ column pairs, so $A=10s(F+1)/\sigma$ suffices.

Independently for each occurring shift choose one uniformly random representing pair $(b_d,b'_d)$. For a retained configuration the probability that every one of its pairs is selected is at least $(h/(AM^2))^s$, by distinctness of the shifts. Thus some choice has $h^{s+1}D^{-o(1)}$ distinct tuples $(c,d_1,\ldots,d_s)$ retaining all their required edges and column independence. The equality of the two readings of a label gives
$$
                 R_c L_{b_{d_i}}= R_{c d_i}L_{b'_{d_i}}.             \tag{3}
$$

## 3. Recovering the missing side of the table

Write $c=gy$, $d_i=u_i/y$. For uniform $g,y,u_1,\ldots,u_s$ the parameters $(c,d_1,\ldots,d_s)$ are uniform. Fix the $u_i$ so that the valid set of $(g,y)$ has size at least $h^2 D^{-o(1)}$. The $L_{b_{u_i/y}}$ are a basis there, depending only on $y$. Express $L_{b_0}$ in it with coefficients $a_i(y)$. Then (3) gives
$$
           f(gy/[b_0])=R_{gy}L_{b_0}
                =\sum_{i=1}^s a_i(y) R_{g u_i}L_{b'_{u_i/y}} .
$$
This is a factorization of dimension at most $s^2$ on a dense graph of **two whole class-group indices**: the stacked rows depend only on $g$ and the stacked columns only on $y$. All required products belong to the domain since $(gy,b_0)$ was retained. Reindex $y$ by division by $[b_0]$. The full multiplication table theorem contradicts this factorization and proves the assertion.
