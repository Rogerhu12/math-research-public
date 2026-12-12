# From robust linear rank to bounded-degree polynomial independence

This lemma concerns affine integer coordinates of individually bounded size. It does not on its own give independence of both coordinates of each prescribed pair, or of rational slopes with independent denominators.

## 1. Statement and the prefix condition

Let $D\to\infty$ and let columns be indexed by $D^{\beta+o(1)}$ labels with a fixed $\beta>0$. Their integer scalar coordinates, called rows, have absolute value $\le D^C$ for a fixed $C$. An incidence graph may specify which entries are defined. Call a set of columns dense if its cardinality is $D^{\beta-o(1)}$. One may pass to subsequences.

Suppose one can successively select arbitrarily long finite lists of rows, after each choice restricting to a dense subset of the remaining columns on which all selected rows are defined. After any fixed prefix of length $l$, assume every subset on which these $l$ rows have rank $<l$ has size at most $D^{\beta-\epsilon_l}$ for some $\epsilon_l>0$. The same prefix and bound are retained in all later selections.

**Lemma (proved).** For any fixed $k,d\ge1$, some $k$ of the selected rows have evaluation matrix of full column rank on all monomials of total degree $\le d$, including the constant. One can arrange that this rank persists on every dense subset of a selected dense set of columns, including along further subsequences.

The prefix assumption follows from the absence of a dense subgraph of bounded linear rank. More precisely, assume a graph with $D^{\alpha+o(1)}$ rows, all retained columns of degree $D^{\alpha-o(1)}$, and no assignment of bounded-dimensional row and column vectors agreeing by scalar product on $D^{\alpha+\beta-o(1)}$ edges. Suppose a prefix has been chosen. If no additional row raises its persistent rank on any dense subset of its incidences with current columns, then every row with densely many such incidences agrees there on a dense subset with a rational combination of the prefix. Indeed choose the smallest rank realized by the augmented tuple on any dense subset along any further subsequence. The original rank persists, so without an increase this gives the claimed linear combination. The assertion is uniform over the $D^{\alpha-o(1)}$ rows with many incidences, since a fixed exponent shortfall for the size of the largest such subset along any sequence of rows would contradict that argument. The linear combinations and the prefix column vectors give a forbidden bounded-rank assignment on a dense subgraph. Thus a new row can be chosen, with persistence under every further subsequence. This persistence gives a fixed $\epsilon_l>0$ at the new prefix, since otherwise a diagonal subsequence violates it.

The same selection works when each row supplies two integer coordinates and bounded rank of all selected scalar coordinates implies bounded rank of the original matrix by combining each pair with fixed complex coefficients depending only on its row. At a step one may keep just one new independent scalar coordinate. For detail, if neither coordinate can persistently raise the prefix rank, first restrict to a dense subset with a dependence for coordinate one. Inside that subset restrict again for coordinate two. The maximum number of incidences of a row admitting both equations with common coefficients for each equation then has full exponent on every sequence of rows with densely many incidences. Otherwise the same two restrictions on a subsequence with a fixed exponent loss give a contradiction. Thus one has both equations on the same edges and may combine them. Previously used pairs may be deleted at each step, as there are only boundedly many and the row exponent is positive. This version does not compel independence of both coordinates of each pair.

## 2. Elementary charts

All arguments below take place with fixed ambient dimension $m$. Degrees and constants may depend on $m$, but the exponent in the covering count in §3 will depend only on $C$, an upper bound $r_0$ for the number of free variables, and the current linear rank. Polynomial coefficients of height $D^{O_m(1)}$ mean integer coefficients bounded by a fixed power of $D$, with fixed auxiliary parameters understood.

A chart with $r$ free variables is a set of points in the integer box of height $D^C$, with coordinates permuted into the order

$$
 X=(X_1,\ldots,X_r),\quad Y_1,\ldots,Y_{m-r}.
$$

At its points there are triangular equations

$$
 F_j(X,Y_1,\ldots,Y_j)=0,\qquad
 \partial_{Y_j}F_j(X,Y_1,\ldots,Y_j)\ne0,
$$

of bounded degree and polynomial coefficient height. The points can be a multiset.

If every $k$-tuple of coordinates satisfies a nonzero polynomial relation of degree at most $d$, the entire set is covered by a bounded number of charts with $r\le k-1$. Obtain each relation with polynomial coefficient height by a maximal minor of its integer evaluation matrix. As long as at least $k$ coordinates remain free, take a relation in $k$ of them. At any point where this polynomial vanishes there is a partial derivative, possibly of order zero, vanishing there with one nonvanishing first partial derivative. This follows by taking one less derivative along a shortest nonzero derivative at the point. Split by the finitely many choices, eliminate that coordinate, and continue, ordering the eliminated coordinates in reverse order. Exactly the same operation lowers $r$ by one whenever a nonzero polynomial in the free variables vanishes on a chart.

At each point of a chart the equations determine formal power series for the dependent variables in the free variables centered at the point, with rational coefficients and prescribed constant terms. Solve one equation at a time and one homogeneous degree at a time, dividing by the nonzero derivative. Regard the series as elements of the fraction field of the power series ring, which contains $\mathbf Q(X)$ after translation. The tuple of series is algebraic over $\mathbf Q(X)$, since at each step the polynomial in the next variable has a nonzero derivative. Upon embedding into an algebraic closure of $\mathbf Q(X)$, the tuple has only a bounded number of possibilities, at most the product of the degrees of the triangular equations. Thus we can group the points by a bounded number of choices so that the rational linear forms in the $m$ coordinates which vanish identically as formal series are the same throughout each group. A form vanishing identically also vanishes at the point itself.

Here is a useful elimination fact. Suppose an integral linear form $\ell$ of polynomial coefficient height vanishes at all points under consideration, but is nonzero as a formal series at each. Then the points are covered by a bounded number of charts with one fewer free variable. To prove this begin with $G=Z-\ell$. It is a nonzero polynomial in $Z$ upon substituting the formal coordinates and has $Z=\ell$ as a root. Eliminate $Y_j$ in descending order. Over the field of the preceding coordinates the polynomial $F_j$ is nonzero in $Y_j$. Discard leading coefficients which specialize to zero in this field. Form the univariate resultant in $Y_j$

$$
 \operatorname{Res}_{Y_j}\big(F_j,\ U+G\big).
$$

Take the lowest coefficient in $U$ that is nonzero as a polynomial in $Z$ over the preceding field. Up to a nonzero factor this is the product of the nonzero polynomials $G(\eta,Z)$ over the roots $\eta$ of $F_j$, counted with multiplicity. One of them is the polynomial at the chosen formal root, so this coefficient is nonzero and still vanishes at $Z=\ell$. These resultant properties follow directly from the determinant of multiplication by $U+G$ on the univariate quotient algebra after making $F_j$ monic and clearing leading coefficients. There are only boundedly many possible truncations and coefficient selections, with degrees bounded and coefficients of polynomial height by fixed-size determinants. At the end one has a nonzero polynomial $G(X,Z)$ with $G(X,\ell)=0$ as formal series. Divide by its largest power of $Z$, which is allowed since $\ell$ is a nonzero series. Evaluating at the point where $\ell=0$ gives a nonzero polynomial in $X$ vanishing there. Split by the finitely many choices and apply the preceding derivative construction.

## 3. A rank-sensitive covering count

Fix $1\le r\le r_0$. For an integer $M$ sufficiently large in terms of $r_0$, partition a chart into the formal groups of §2. A group whose formal coordinate span has dimension $<M$ is already contained in a linear space of dimension $<M$. Otherwise select $M$ coordinate functions independent as formal series. We show that this group is covered by

$$
 D^{O_{C,r_0}(M^{-1/r_0})+o(1)}
$$

charts with at most $r-1$ free variables. The implicit constant in the exponent is independent of degrees, the number of coordinates and the polynomial height constants.

Put $\rho=32(C+1)M^{-1/r_0}$ and select a sufficiently large fixed number of distinct rational primes between $D^\rho$ and $D^{2\rho}$. Such primes exist, for example by the elementary lower bound $\pi(Y)\gg Y/\log Y$ obtained from the central binomial coefficient, in which each prime contributes a power at most $Y$ when $Y=2n$. Since the product of all the nonzero derivatives at any point is a nonzero integer of polynomial size, one of the selected primes avoids that product. Partition points by such a choice and their coordinate residues at that prime $p$. There are $O_m(p^r)$ residue choices, because for each choice of free coordinates every next equation has boundedly many simple roots modulo $p$.

For each residue choice take one point as center. The formal solutions have coefficients integral at $p$ by the recursive construction. At any other point of the same residue class, the series truncated to total degree $<s$ give the dependent coordinates modulo $p^s$. Indeed the free differences are multiples of $p$, so the truncations solve the equations modulo $p^s$, and at each triangular step two roots with the same simple residue must agree modulo $p^s$ by subtracting their equations.

Take $s=\lfloor M^{1/r_0}/4\rfloor$. For all sufficiently large $M$, the number of free monomials of degree $<s$ is at most $M/2$. Thus any square matrix of the $M$ selected coordinates at $M$ points of the same residue class is a rank-$\le M/2$ matrix over the rationals integral at $p$, plus a matrix divisible by $p^s$. By expansion its integer determinant is divisible by $p^{sM/2}$ with the exponent rounded down. This exceeds $M!D^{CM}$ for large $D$. The selected coordinates are therefore linearly dependent on all such points. Choose a nonzero integral relation by minors, with polynomial coefficient height. It is not a formal identity by the choice of independent coordinates. The elimination fact now lowers $r$ by at least one. The number of pieces is bounded by a constant depending on the fixed chart parameters times $D^{2r\rho}$, as asserted. A chart with $r=0$ has only boundedly many distinct points by triangularity.

## 4. Passing through boundedly many dimension drops

Suppose the conclusion of the lemma fails. For each fixed, arbitrarily large $m$, take the first $m$ rows and the surviving dense set of columns. We may thin to a dense subset on which every $k$-tuple has a nonzero polynomial relation of degree $\le d$. Indeed handle the finitely many tuples successively. If no dense subset along any further subsequence loses full rank for a tuple, that tuple gives the asserted persistent conclusion. Otherwise take such a subset and continue.

Use §2 to obtain a chart with a dense subset and at most $r_0=k-1$ free coordinates. When $r_0=0$, its boundedly many possible vectors contradict the prefix bound with $l=2$. In general let $m$ tend to infinity as an outer index, always taking the limit in $D$ first for each fixed $m$. We start with a chart of size at least $D^{\beta-\eta_m-o(1)}$, $\eta_m\to0$, with $\eta_m=0$ initially. Among its boundedly many formal groups take one of largest size. If the linear span of that group's points is bounded by $L$ on an infinite subsequence of the outer index, the first $L+1$ rows violate the fixed prefix bound for large enough $m$. Pass to a further subsequence in $D$ to fix the dimension at each $m$, if necessary. Hence those linear ranks tend to infinity with $m$.

Take $M$ equal to this linear rank, which is no larger than the formal rank. Section 3 gives a piece with at least $D^{\beta-\eta'_m-o(1)}$ points for $\eta'_m=\eta_m+O_{C,r_0}(M^{-1/r_0})\to0$, and strictly fewer free variables. Repeat. In at most $r_0$ steps the remaining chart has no free variables. Its boundedly many distinct points permit selection of one vector with the same exponent, contradicting the first two rows' prefix bound. This proves the lemma.

## 5. Application to the translated ideals

Use the notation and hypotheses of [the short-column tensoring theorem](R2119-tensoring-the-short-columns-on-dense-edges-at-every-positive-exponent.md), with distinct integral ideal columns $b$ of norm $\le D^{\beta+o(1)}$, $\beta>0$ fixed. On each edge choose **any** generator $\alpha_{cb}$ of
$$
                         a_c b I_{c/[b]},
$$
where $a_c$ represents $c^{-1}$ with minimal integral norm. Write its two integer coordinates in a fixed reduced basis of $a_c$ for that row. Here the ideals $I_x$ in the classes $x$ have norm $\le D^{C_0}$ for some fixed $C_0$. The graph has $D^{1/2+\beta-o(1)}$ edges.

**Corollary (proved).** For each fixed $k,d$, there are $k$ distinct rows, one of the two integral coordinates in each, and $D^{\beta-o(1)}$ common columns on which the $\binom{k+d}d$ monomials of degree at most $d$ in these $k$ entries are linearly independent. The columns can be chosen so that no dense subset loses this independence, in the sequence sense of §1.

Indeed delete columns of degree below half the average. The reduced basis has angle bounded away from zero and $\pi$, and both basis lengths are at least one. Since $Na_c\ll\sqrt D$, the absolute sizes of the two coordinates are bounded by a fixed power of $D$. Use the complex ideal homomorphism $\lambda$ of [the full table theorem](R2119-bounded-rank-blocks-on-the-whole-ordinary-class-group-are-impossible.md). A common bounded-rank assignment for both coordinates on densely many edges, after combining with the two basis vectors in each row, would give a bounded-rank assignment there for
$$
       \alpha_{cb}=\pm\lambda(a_c)\lambda(b)f(c/[b]).
$$
Keep one sign on a dense subgraph, and divide by the row and column factors. The tensoring argument in §§1–2 of the short-column theorem rules this out, with any $D^{o(1)}$ loss in the norm cutoff absorbed in its fixed product energy estimate. Apply the two-coordinate selection of §1 and the proved lemma. This controls affine coordinate rank at all fixed degrees. The extra gain from divisibility by $Nb$ in determinants involving **both** conjugate directions requires further input.
