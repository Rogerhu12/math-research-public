# Two nearest core points constrain the material generators at both ends of the same empty sphere

Keep the closed initial saddle core $\Omega$ and $B=.98$. At a free core point $p$, a true active outer center $b_i$ contacts the segment from $O$ to $p$ at $u_i=O+t_i(p-O)$, with $0<t_i\le1$. Set $n_i=(b_i-u_i)/B$. For any $q\in\Omega$ the point $O+t_i(q-O)$ has distance at least $B$ from $b_i$. Expanding its squared distance gives
$$2B\, n_i\cdot(q-p)\le t_i |q-p|^2.$$
For the enclosing sphere take its outward normal and $t_i=0$. Its supporting plane gives the same inequality. The star kernel provides the normal constraint qualification as in the [whole-core analysis](R940-only-the-stored-exceptional-core-feet-can-obstruct-the-left-limit-tube-of-the-actual-saddle-closing.md).

Suppose $p$ and $q$ are distinct nearest points of an exterior level point $y$ at distance $l$. Write $(y-p)/l=\sum_i\alpha_i n_i$ with $\alpha_i\ge0$. The equality $2(y-p)\cdot(q-p)=|q-p|^2$ gives
$$l\sum_i\alpha_i t_i\ge B.$$
Consequently, if $w\cdot n_i\ge c t_i$ for every allowable generator, with $c>0$, then $(y-p)\cdot w\ge Bc$. A strict upper bound below $Bc$ proves that $p$ cannot participate in a multiple nearest set at $y$. The same computation may first discard every generator for which the displayed inequality against $q$ fails. This yields a necessary mutual condition on the two true contacts without fixing the topology or the number of the remaining contacts.

## Actual directional computation

Only the 2,838 previously unpaid cubes of side $.012$ in [the seventh-region calculation](R940-seven-complete-regions-of-the-actual-saddle-closing-have-the-full-required-outer-normal-radius-through-the-left-endpoint-limit.md) were refined. The new calculation used 7,589,701 source-dependent integer cuts on the 47,141 original exceptional foot cubes. It checked 120,560 additional physical candidate core points against all 22,165 enclosures of the true exterior source and retained 26,760. Wherever a true core anchor is closer than $.97199$ throughout a cube, that cube misses every outer level under study.

The six independent catalogs visited 77,774 cubes. The local cost cut excluded 5,947,131 candidate appearances and the newly adapted ordinary cone cuts excluded 77,341,332. Direct distance excluded 4,904 cubes. Another 7,775 had no candidate multiple foot and 24,453 passed the full projection threshold $.964$. There remained 31,275 cubes of side $.003$, covering at most $31{,}275/(64\cdot2{,}838)<.173$ of the earlier unresolved volume. The lowest remaining certified projection was $.86801$. These are spatial coverings of possible level points, so their union may contain points off the actual level. [Native run 47957543383](https://github.com/Rogerhu12/math-research-public/actions/runs/47957543383)

## Pairwise compatibility

The next computation retained 3,665,400 outward-rounded material normal records and formed 80 spatial groups of source cells. For ordered source groups it used the true inequality against a possible second foot to discard incompatible primitive normals. It then applied the directional cost inequality to the remaining generators at each endpoint. For a given outer query cube every genuine nearest set is a clique of the resulting graph. A branch excluding one endpoint of any incompatible pair covers all possible cliques. Every accepted branch has its own global convex-hull projection bound, including the full source-cell widths.

The resulting six counts of remaining outer cubes, indexed from zero, were **5,149, 5,397, 5,251, 4,805, 5,251, 5,416**. Together they give 31,269. The search used the same spatial resolution as the preceding six catalogs. The six eliminated cubes sharpen the enclosure, while the remaining count indicates the limits of this particular groupwise test. The calculation gives no failure of the actual closing. [Native run 47958926937](https://github.com/Rogerhu12/math-research-public/actions/runs/47958926937)

The directional source is `e4c5fa71f77d86ff38c80442ea4446ddcad06dc7`. The two-foot source is `f988f5d2619ca74e305e01bf307abbd4da98a92a`. The larger normal bank is artifact 16121938037, SHA-256 `827668ff096b5044b4178fff6631f434a3080db8dda97509205b1a05627312d3`. The six last physical catalogs in index order have artifact identifiers 16122317553, 16122108006, 16123600148, 16123160633, 16121792917 and 16123085960. The initial diameter remains $4.82$ and the required full tube remains $.482$.
