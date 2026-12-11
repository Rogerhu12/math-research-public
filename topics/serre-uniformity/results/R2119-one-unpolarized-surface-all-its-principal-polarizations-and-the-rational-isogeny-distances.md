# All rational forms of the graph surface split over the actual Cartan field

**Proved.** Let $p>37$ be an actual nonsplit normalizer prime for a non-CM $E/\mathbf Q$, $K$ its quadratic field, $C=\mathbf F_{p^2}\subset\operatorname{End}(E[p])$ the actual Cartan algebra. Fix $0\ne\eta\in C$ of trace zero and $d=\eta^2\in\mathbf F_p^\times$, a nonsquare.

We use [R1863, §§1–4](R1863-original-common-Q-surface-all-polarizations-and-NS-lattice.md) for the common unpolarized surface $B$ over $K$ of the nonscalar graph quotients, its geometric principal polarizations and their real descent obstruction, and the diagonal rational family. See also [R1884](R1884-rational-forms-of-common-graph-surface-and-dihedral-polarizations.md) for rational form **types** over arbitrary splitting fields, and [the rational polarization spectrum](R2119-rational-polarization-degrees-detecting-the-original-cartan-levels.md) for the diagonal family. The contribution here is the **complete integral list with fixed splitting field**, the second family including its parity condition, and the cross-family maps. The earlier counts of geometric principal polarizations and diagonal degree formulas are inputs.

Among abelian surfaces over $\mathbf Q$ becoming isomorphic to $B$ over $K$, there are exactly $p-1$ rational isomorphism classes. Write $s\in\mathbf F_p^\times/\{\pm1\}$, using a representative in formulas. There are two families, each of cardinality $(p-1)/2$.

* $A_s$ is the quotient of $E\times E^K$ by the graph of $s\eta$ in the usual identification over $K$.
* $W_s$ is the quotient of $\operatorname{Res}_{K/\mathbf Q} E_K$ by the graph, in its two coordinates over $K$, of
  $$
                  \beta_s=(1-s\eta)/(1+s\eta).
  $$

Set $L_{s,t}=\{(a,b)\in\mathbf Z^2:bs\equiv at\bmod p\}$. In graph coordinates all rational homomorphisms from the class with parameter $s$ to the class with parameter $t$ are as follows. Use all $(a,b)\in L_{s,t}$, with the sole extra restriction shown.

| Source and target | Matrix | Square root of isogeny degree |
|---|---|---|
| $A_s\to A_t$ | $\operatorname{diag}(a,b)$ | $\lvert ab\rvert$ |
| $A_s\to W_t$ | $\left(\begin{smallmatrix}a&b\\a&-b\end{smallmatrix}\right)$ | $2\lvert ab\rvert$ |
| $W_s\to A_t$ | $\left(\begin{smallmatrix}a&a\\b&-b\end{smallmatrix}\right)$ | $2\lvert ab\rvert$ |
| $W_s\to W_t$ | $\frac12\left(\begin{smallmatrix}a+b&a-b\\a-b&a+b\end{smallmatrix}\right)$, $a\equiv b\bmod2$ | $\lvert ab\rvert$ |

Here an isogeny requires $ab\ne0$. In particular corresponding members admit degree-four isogenies in each direction composing to multiplication by two. The rational endomorphism rings have conductors $p$ and $2p$ respectively in $\mathbf Z\times\mathbf Z$. The complete rational polarizations as homomorphisms on $W_s$ are indexed by
$$
             a,b>0,\qquad a\equiv b\bmod2,\qquad
                      a\equiv ds^2b\bmod p,                         \tag{1}
$$
of degree $(ab)^2$. The identical formula without parity holds for $A_s$ by the cited spectrum. In particular if the least square root of a rational polarization degree on $A_s$ is $m$, that on $W_s$ is between $m$ and $4m$.

## 1. Integral involutions

For a nonscalar slope $\alpha\in C$ put $B_\alpha=E^2/\Gamma_\alpha$, with quotient $q_\alpha$. As in R1863 the graphs are all equivalent by $\mathrm{SL}_2(\mathbf Z)$ over $K$: the finite general linear group is transitive on nonscalar slopes and a stabilizer has surjective determinant by the finite-field norm. A change of basis carries the graph to the corresponding fractional linear transform. We will use the integral form of the homomorphism calculation there. In the coordinates $F=q_\beta^{-1}f q_\alpha$, every geometric homomorphism is an integer matrix taking $\Gamma_\alpha$ into $\Gamma_\beta$, and conversely. Indeed $pF$ is integral and $q_\beta(pF)=f q_\alpha[p]$ kills the product $p$-torsion. A column $(a,b)^t$ of $pF$ would therefore satisfy $bI=a\beta$ modulo $p$, forcing both entries to vanish there. Thus $F$ is integral and one applies the quotient property. Its isogeny degree is $(\det F)^2$.

Any form split over $K$ gives an isomorphism from $B_{\alpha^p}$ to $B_\alpha$ with descent identity. It is an integral unimodular matrix $R$ carrying $\Gamma_{\alpha^p}$ to $\Gamma_\alpha$. Conjugation leaves its entries unchanged, hence $R^2=I$. It cannot be $\pm I$ since $\alpha^p\ne\alpha$. Conversely such an involution gives effective Galois descent. Two presentations are equivalent precisely by a simultaneous integral change of coordinates, conjugating the involution and carrying one graph to the other. This follows in both directions from the homomorphism calculation.

There are exactly two conjugacy classes of the possible integral involutions. Extend a primitive positive eigenvector to a basis. The matrix is then $\left(\begin{smallmatrix}1&k\\0&-1\end{smallmatrix}\right)$, and a basis shear changes $k$ by any even integer. The even case gives $D=\operatorname{diag}(1,-1)$, the odd case the exchange $S=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)$ in a different basis (for $k=1$ take the second basis vector and its image). They remain inequivalent modulo two.

For $D$ the condition is $\alpha^p=-\alpha$, giving the $s\eta$. The integral centralizer acts on these slopes only by signs. For $S$ the condition is $\alpha^p=1/\alpha$. All norm-one elements except $\pm1$ are exactly the $\beta_s$ for $s\in\mathbf F_p^\times$: the inverse parameter $(1-\alpha)/(1+\alpha)$ has trace zero and is nonzero. The integral centralizer of $S$ consists of $\pm I,\pm S$ since a matrix commuting with $S$ has determinant the difference of two integer squares. It acts by inversion, identifying precisely $s$ and $-s$. Descent of the ambient products in these two cases gives the claimed rational models. Thus no other forms split over the specified $K$.

## 2. Maps and polarizations

A matrix from the source to the target must intertwine their involutions. Write $P=\left(\begin{smallmatrix}1&1\\1&-1\end{smallmatrix}\right)$, so $P^2=2I$ and $SP=PD$. Applying $P$ to the slope $s\eta$ gives $\beta_s$, and applying it to $\beta_s$ gives $s\eta$. In the eigenbases the map is diagonal. Converting back, integrality gives precisely the displayed four matrix families, including parity in the last. As two is invertible modulo $p$, the graph condition in every case is just $bs\equiv at$. Determinants give the degrees. For endomorphisms the diagonal eigenvalues hence agree modulo $p$ or $2p$ respectively, giving the two conductors.

For a rational polarization of $W_s$ the pullback to $E^2$ is a positive symmetric integer matrix divisible by $p$, since it kills a nonscalar graph. Divide by $p$ and impose invariance under $S$. This gives the last matrix in the table with $a,b$ positive of the same parity, this time without the homomorphism graph constraint. The isotropy criterion for descent of the polarization is the vanishing of its associated form on the graph modulo $p$ as in R1863, §3. Pull that pairing back by $P$. Its matrix becomes $2\operatorname{diag}(a,b)$ on the graph of $s\eta$, so isotropy says $2a-2bds^2=0\bmod p$ by the Weil multiplier. This is necessary and sufficient; the descended polarization homomorphism is unique and so rational. The degree formula follows by pullback, proving (1). Doubling both parameters of any diagonal-family solution gives the last bound.

## 3. Distances

For $X\ge1$ the number of targets in either family accessible from any one source by an isogeny of degree at most $X^2$ is bounded by $\sum_{n\le X}\tau(n)$. Indeed if $ab$ is divisible by $p$ then $p^2\mid ab$, and for $X\ge p^2$ the count is immediate. Otherwise the ordered absolute values $|a|,|b|$ determine the target parameter up to sign. The same elementary bound for the number admitting a rational polarization of degree at most $X^2$ follows from (1) and its diagonal version. In the cross-family case the isogeny count even uses $X/2$ in place of $X$.
