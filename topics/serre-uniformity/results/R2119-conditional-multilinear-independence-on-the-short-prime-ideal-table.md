# Affine selection and the leading directions

**Reduction (proved).** This finite argument uses [the scalar polynomial independence theorem](R2119-polynomial-independence-on-the-translated-ideal-table-at-every-short-column-scale.md) and [the interpolation theorem](R2119-the-full-column-exponent-from-high-order-interpolation-at-the-ideal-of-each-column.md). It gives the cross-support independence needed to use separate multilinear forms on row subsets.

## 1. Setup and choices

Use the graph of the interpolation lemma with $D^{a+o(1)}$ rows, $D^{\beta+o(1)}$ columns and coordinate pairs $x_{ib},y_{ib}$ of size at most $D^{A+o(1)}$. Here $b$ ranges over distinct split prime ideals with $q=Nb=D^{\beta+o(1)}$, where $\beta>0$ is fixed. Assume the residue matrix in these scalar coordinates factors in a fixed dimension modulo $P=D^{\theta+o(1)}$, and that bounded-rank assignments on dense subgraphs are impossible as in [the tensoring theorem](R2119-tensoring-the-short-columns-on-dense-edges-at-every-positive-exponent.md). Assume also

$$
                  \alpha_i x_{ib}+\gamma_i y_{ib}\in b
$$

for an integral basis $(\alpha_i,\gamma_i)$ of a row ideal $a_i$ of polynomial norm, with the basis elements of polynomial height. Discard incidences with $q\mid D\,Na_i$. This costs only a bounded number of columns per row, since $q$ grows by a fixed power. The two CM linear forms with coefficients $(\alpha_i,\gamma_i)$ and $(\bar\alpha_i,\bar\gamma_i)$ now have invertible coefficient matrix modulo $b$, by its determinant $\pm\sqrt{-D}\,Na_i$.

Fix a target number $m$ of distinct rows and a fixed degree bound $d_0$ for the final forms. A subset of columns is dense if it has size $D^{\beta-o(1)}$. A rank on a dense subset is persistent if it is unchanged on every further dense subset, also along further subsequences. A fixed finite evaluation matrix of functions can always be made persistent by minimizing rank on such subsets. In particular if a fixed finite-dimensional family of functions has persistent rank, the zero set of a member which is nonzero as an evaluation vector cannot be dense, even for a varying choice of member. Otherwise restriction to this zero set would lose rank.

One may require the final rows to avoid any fixed finite list of exceptional row patterns, each having power-small density in the entire row set. To see this, for an exceptional ordered $l$-tuple mark the partial tuples that have too many exceptional completions, working backwards. If its density is $O(D^{-\epsilon})$, choose $\delta<\epsilon/(l+1)$. At each step mark a shorter tuple if more than the proportion $D^{-\delta}$ of its one-row extensions have been marked. The empty tuple is unmarked. Require the same for all permutations and all listed patterns. From each admissible fixed prefix at most a power-small proportion of choices of the next row are forbidden, by the finite union bound over earlier subsets. This can be imposed during every scalar prefix selection. At the outer induction of the Hilbert lemma the number of prefix rows is arbitrary but fixed before taking the limit in $D$.

## 2. Maximal multiaffine pivots

First prune columns to have $D^{a-o(1)}$ incident rows by removing those below half the average degree. Work on this graph when defining the maximum below.

To a tuple of pairs associate the evaluation vectors of the products obtained by using one factor from $\{1,x_i,y_i\}$ for each row. First suppose one can take $m$ rows with these products persistently independent on dense common columns. Then all multilinear forms, one variable from each selected pair of any given support, have joint independence across distinct supports. There is no need for leading directions in this case.

Otherwise maximize $r_0<m$ such that there are $r_0$ rows with the stated persistent independence, allowing the empty tuple and passage to subsequences. Impose the same generic row conditions as in §1 throughout. Write $X_b$ for the $2r_0$ pivot coordinates on the surviving dense common column set. There are $D^{a-o(1)}$ further admissible rows with densely many incidences there, by the retained column degrees and the power-small exclusions.

On a dense subset of its incidences each such row has an identity

$$
     U_i(X_b)x_{ib}+V_i(X_b)y_{ib}+W_i(X_b)=0, \tag{1}
$$

where the three polynomials belong to the integer span of the $3^{r_0}$ pivot products and have coefficients of fixed polynomial size. Indeed otherwise one could extend the persistent tuple. On a dense subset giving dependence, take a nonzero kernel vector by minors. The coefficients of $U_i,V_i$ cannot both be zero, since the pivot products remain independent. After further thinning one may require the two evaluated coefficients not both zero at every retained incidence, by that same persistence. The density statements are uniform over the selected rows. If a fixed exponent loss occurred for a sequence of rows, one could pass to that subsequence and repeat the argument, contradicting the loss. Retain these incidences and one relation per row. The resulting graph is dense.

## 3. Saturating at the column prime

One cannot assume that $U_i,V_i$ are initially primitive at the column prime. Color the incidences by

$$
 j=\min\{v_q(U_i(X_b)),v_q(V_i(X_b))\}.
$$

There are boundedly many colors, since at least one entry is nonzero, the heights are polynomial, and $q=D^{\beta+o(1)}$. Fix one color on a dense graph. The value of $W_i$ is also divisible by $q^j$ on this graph, by (1). Again prune columns to high degree.

Take a maximal tuple of rows with linearly independent concatenated coefficient vectors $(U_i,V_i,W_i)$ over $\mathbf Q$ having dense common columns. This ordinary rank is at most $3^{r_0+1}$. On those common columns every further row with densely many incidences has its coefficient vector in the span, or it would extend the tuple. There are densely many such rows, by column degree. Denote the new tuple by $J$. A nonzero maximal minor of the coefficient matrix gives a common nonzero integer denominator $\Delta$ for the expansions, of polynomial size. Discard the bounded number of columns with $q\mid\Delta$.

Use the new integer parameter vector

$$
 Z_b=\big(q^{-j}U_l(X_b),q^{-j}V_l(X_b),q^{-j}W_l(X_b)\big)_{l\in J}.
$$

It has fixed length $r\le3^{r_0+2}$ and polynomial size. Express the remaining rows by the expansions just obtained, multiplying by $\Delta$. Thus (1) holds with three new integral linear forms $U_i,V_i,W_i$ in $Z_b$ and

$$
                   \min(v_q U_i(Z_b),v_q V_i(Z_b))=0 \tag{2}
$$

on the retained incidences. The new coefficients have polynomial size, and the graph is dense.

Put $H_i=\gamma_i U_i-\alpha_i V_i$. If $H_i(Z_b)\not\equiv0\bmod b$ on a dense set of incidences, the interpolation lemma applies with $\sigma=\beta$. In particular

$$
                   \theta\le A-\beta. \tag{3}
$$

Otherwise retain dense incidences on which $H_i(Z_b)\equiv0\bmod b$. Equation (2) and the two invertible CM forms imply

$$
 \alpha_i V_i(Z_b)-\gamma_i U_i(Z_b)\equiv0\bmod b,\qquad
 \bar\alpha_i V_i(Z_b)-\bar\gamma_i U_i(Z_b)\not\equiv0\bmod b.
 \tag{4}
$$

These are congruences of the leading directions. No division by an element vanishing modulo $b$ is used.

## 4. Independence over functions of the fixed parameters

Here is a finite form of conditional independence. Fix a positive integer $B\ge m$, which bounds the degrees of parameter coefficients to be used later. One can choose $m$ distinct rows and dense common columns, taking a scalar coordinate $t_{ib}$ from each pair, with the following property. No relation

$$
       \sum_{S\subseteq\{1,\ldots,m\}}
            P_S(Z_b)\prod_{i\in S}t_{ib}=0 \tag{5}
$$

holds on a dense subset with some coefficient nonzero on a dense subset there, where the $P_S$ are arbitrary complex polynomials of degree at most $B$. The statement is persistent under further dense restriction and passage to subsequences. No height bound on the $P_S$ is needed.

For the proof set $N=(r+1)m$ and take $N$ scalar coordinates from distinct rows with persistent absolute independence up to degree $L$ by [the scalar polynomial independence theorem](R2119-polynomial-independence-on-the-translated-ideal-table-at-every-short-column-scale.md). Here $L$ is a sufficiently large constant depending only on $m,r,B$. The scalar prefix construction there can omit the previously chosen row indices, and the pattern exclusions of §1 cost only a power-small number of choices at every fixed step. Divide the $N$ scalar coordinates into $r+1$ disjoint blocks of length $m$.

If no block has the desired property, choose successively on each block a relation (5) persisting on a dense subset with a coefficient nonzero on densely many columns. More explicitly, if at any stage there is no violating relation after further subsequences and dense restrictions, keep that block and finish. Otherwise restrict to a dense violating subset. Give the $m$ variables of each block weights $1,2,\ldots,2^{m-1}$ in powers of two. Each squarefree monomial in a block has a distinct weight. By splitting into finitely many cases one can keep a dense subset on which the highest-weight coefficient nonzero at a point always has the same index. Omit higher terms and denote this nowhere-zero leading coefficient by $Q_j(Z)$ for block $j$. Its leading monomial involves some scalar variable, since a nonzero constant term alone cannot give a relation. This choice remains valid on subsequent subsets.

Reduce every monomial in the $N$ scalar variables of degree at most $L$ by these relations, replacing a divisible leading monomial by lower-weight terms with coefficients divided by $Q_j$. At each replacement the weight falls by at least one, so every branch takes at most $2^{m-1}L$ steps. After multiplying all evaluations by the same nowhere-zero factor
$\prod_j Q_j(Z_b)^{2^{m-1}L}$,
the resulting expressions are linear combinations of parameter monomials of degree $O_{m,r,B}(L)$ times scalar monomials of degree $O_m(L)$ avoiding the $r+1$ disjoint leading monomials. There are $O_{m,r}(L^{N-r-1})$ such scalar monomials, since avoiding each squarefree leading monomial requires omitting at least one variable from its block. There are $O_{m,r,B}(L^r)$ parameter monomials. The combined dimension is $O_{m,r,B}(L^{N-1})$, smaller than $\binom{N+L}{N}$ for sufficiently large fixed $L$. This contradicts persistent absolute independence on the surviving dense subset and proves the claim.

## 5. Passing to the leading directions

Swap the two scalar coordinates in a row when needed to have $t_i=x_i$, swapping the corresponding basis vectors and coefficients as well. By (5), $V_i(Z_b)\ne0$ outside a nondense set. Indeed on a dense set where it vanished one would have a nontrivial relation $U_i(Z_b)t_{ib}+W_i(Z_b)=0$ by (2). Remove all such exceptions.

Consequently

$$
       (x_i,y_i)=(1,-U_i/V_i)t_i+(0,-W_i/V_i),
 \qquad
       g_i=\frac{\alpha_i V_i-\gamma_i U_i}
                  {\bar\alpha_i V_i-\bar\gamma_i U_i}. \tag{6}
$$

The rational functions are evaluated at $Z_b$. In particular $g_i$ has absolute value one, vanishes modulo $b$, and has nonvanishing denominator modulo $b$, by (4). The conjugate description gives a common pole modulo $\bar b$.

For each support $S$ of cardinality $d_0\le m$, take any integral multilinear form $F_S$ on the pairs in that support. Its coefficient of $\prod_{i\in S}t_i$ after (6) is

$$
            \frac{F_S((V_i,-U_i)_{i\in S})}{\prod_{i\in S}V_i}.
$$

If this coefficient is nonzero on a dense set for every chosen support of the same size, the evaluated forms are independent across distinct supports. Indeed multiply a putative dependence by $\prod_{i=1}^m V_i(Z_b)$. All parameter coefficients have degree at most $m$; the monomial of support $S$ can only come from its own form. This contradicts (5). More generally, on each support an independent collection of leading coefficient vectors gives joint independence across all the supports by the same argument, after making the finite-dimensional coefficient evaluation space persistent.

For the leading coefficient rank within a support one may replace each vector $(V_i,-U_i)$ by its image under the pair of CM linear forms. These changes of coordinates are invertible over $K$, and the second component at each column is nonzero. After dividing by those second components, the $2^{d_0}$ products become the squarefree products of the $g_i$. This is the only angular rank question needed here. In particular (6) concerns leading directions, not necessarily the original angular quotients if $W_i\ne0$.

Finally, one can make any fixed finite list of polynomial evaluation spaces in the leading directions persistent by further dense thinning. For every fixed-degree relation among their products a basis of relations of polynomial height is obtained by clearing the displayed denominators and taking minors over $K$. Evaluating any such homogeneous-in-pairs relation at the simultaneous zero in (4) gives zero exactly. Indeed after clearing fixed denominators, the surviving coefficient is divisible by the distinct prime ideals $b$ of a dense column set, whereas its norm has polynomial size. The same applies at the simultaneous pole using $\bar b$. All these operations preserve the conditional independence of §4.

Thus for each fixed target $m$, either there is full independence as in §2, or $\theta\le A-\beta$, or the leading directions in (6) satisfy the simultaneous reductions and their multilinear ranks supply the stated cross-support lower bounds. This trichotomy does not require a bound uniform in $m$ on the number of parameters.
