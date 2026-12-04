# Where the 219 marked product sits relative to Shimura curves

**Proved for the original 219 formula.** The natural octahedral fixed modular curve sends all the roots of the 48 quadratics to non-CM elliptic curves. At a good auxiliary prime the generic reduction of the marked quaternionic product also differs from the usual unramified Hecke norm. There is a degree-zero divisor evaluation on the special-fibre projective lines which recovers the exact residue class. No nonvanishing across auxiliary primes is asserted.

Use the four-colour 219 formula in this session, with its actual quadratics $F_J$, functions $R_h$, normalized norm-$Q$ generators $\beta$, labels $x_\beta,h(\beta)$ and cardinalities $n_h$. The graph calculation below also uses the places of the quadratic factors, not just their divisor classes.

## Fixed octahedral $X(4)$

The actual projective Hurwitz group $\Gamma$ of order 24 is the rotation group of the coordinate octahedron. In the row coordinate $t=X/Y$ the eigenflags of the three quaternionic coordinate axes form the set
$$
 \{0,\infty,1,-1,i,-i\}.
$$
The projective classes of $i,j,k$ act by $-t,-1/t,1/t$ up to permutation. Their Klein four-group has quotient coordinate $\lambda=4t^2/(1+t^2)^2$. The remaining $S_3$ permutes the branch values $0,1,\infty$. This is the full-level-four octahedral cover: over $\mathbf Q(i)$ the Legendre parameter with choices of $\sqrt\lambda,\sqrt{1-\lambda}$ gives the conic parametrized by $2t/(1+t^2),(1-t^2)/(1+t^2)$, respectively. Equivalently the degree-24 quotient by the octahedral group is normalized by its branch values of orders $2,3,4$ going to $1728,0,\infty$. In this coordinate substitution in the Legendre formula gives
$$
 j_{\rm oct}(t)=\frac{16(t^8+14t^4+1)^3}{t^4(t^4-1)^4}.
$$
Thus all six displayed points are cusps. A change of the simultaneous matrix splitting or labelled octahedral coordinates carries the points, the quotient and its branch data together.

At every place above 5 the field $\mathbf Q(i)$ has residue field $\mathbf F_5$. The forms $F_J$ are primitive there: if all three coefficients vanished, $A,B,C$ would all be divisible by 5, incompatible with squared sum 219. Their common discriminant $-876$ is $4\bmod5$, so each homogeneous quadratic has two distinct roots in $\mathbf P^1(\mathbf F_5)$ and its two characteristic-zero roots reduce to those flags. But the whole projective line over $\mathbf F_5$ is precisely the reduction of the six cusps, since $i=\pm2\bmod5$. The homogenized numerator of $j_{\rm oct}$ is nonzero at every cusp in characteristic 5 (at a fourth root of 1 its degree-eight inner factor is 16). Thus every one of the 96 roots satisfies
$$
 v_5(j_{\rm oct}(r))<0
$$
at every indicated place. CM elliptic $j$-invariants are algebraic integers. In particular these marked roots are not CM points of any discriminant in the octahedral $X(4)$ model, though they arise as eigenlines of optimal quadratic embeddings in the definite algebra. Since each occurs with nonzero order in every $R_h$, none of those divisors is a Heegner divisor there. Their support is also disjoint from the characteristic-zero cusps, so the $R_h$ are not modular units on this open modular curve.

## Generic reduction of the two norm constructions

Regard the characteristic-zero function
$$
 U_Q(T)=\prod_\beta R_{h(\beta)}(T\bar\beta)
$$
as a rational function of a projective row $T$. Modulo the designated prime above $Q$, $\bar\beta$ is a nonzero rank-one matrix, and its row space is the left kernel $x_\beta$ of $\beta$. At the generic row, $T\bar\beta$ is therefore a nonzero multiple of $x_\beta$. The functions $R_h$ have degree zero and have neither zero nor pole at any rational row, by the nonsplit condition. On the generic point of the special fibre it follows that
$$
 \overline{U_Q}=\prod_\beta R_{h(\beta)}(x_\beta)=\mathcal B_Q\in\mathbf F_Q^\times.
$$
This statement is about reduction as a rational function; at a residue direction where an individual lifted row is zero one must first cancel its common factor to evaluate the characteristic-zero expression.

For comparison, let $f$ be a nonconstant function on a fixed good modular curve whose reduction is defined over $\mathbf F_Q$, for instance the octahedral curve for $Q=1\bmod4$. On the ordinary locus the usual $T_Q$ correspondence reduces to the Frobenius graph and its transpose, with the full-level diamond trivial here. The norm of $f$ on the graph is $f^Q$. On the transpose the second projection is the identity and the first is the purely inseparable degree-$Q$ map, so the norm contributes $f$ in the base function field. The resulting reduction is $f^{Q+1}$, still nonconstant outside the finite set of reductions where $f$ becomes constant. The same computation applies whenever a fixed good Shimura-curve correspondence has this graph reduction with trivial diamond. It rules out a literal identification of these two generic norm functions; a separately proved equality at isolated points would require additional input.

For the graph congruence see J.-I. Igusa, *Kroneckerian model of fields of elliptic modular functions*, Amer. J. Math. 81 (1959), and N. Katz and B. Mazur, *Arithmetic moduli of elliptic curves* (1985). For the scope of the CM value formulas see [J. Schofer, *Borcherds forms and generalizations of singular moduli*, 2009](https://doi.org/10.1515/CRELLE.2009.025), and [R. Borcherds, *Automorphic forms with singularities on Grassmannians*, 1998](https://math.berkeley.edu/~reb/papers/aut/aut.pdf).

## Degree-zero normalization on the moving graph

The positive definite norm form on the three pure coordinates has real signature $(3,0)$. Its complex eigenflag conic is not the indefinite complex period domain. In contrast, in the $Q$-adic Drinfeld half-plane it makes sense to take the fixed points of the nonsplit torus from each $J$. Switching infinity and $Q$ takes the definite algebra of discriminant 2 to an indefinite algebra of discriminant $2Q$. This interpretation varies the Shimura curve with $Q$. See [L. Beneish, H. Darmon, L. Gehrmann and M. Roset, *The Gross–Kohnen–Zagier theorem via p-adic uniformization*, §§2.1–2.2](https://doi.org/10.1007/s00208-024-03061-x). Their weight-family assertion, which imposes an odd squarefree-level condition, is not applied here.

The following finite calculation needs only the actual star of norm-$Q$ ideals. Its target labels at the identity star are $h(\beta)$. Reversing an oriented edge replaces $\beta$ by $\bar\beta$, a normalized generator with the same dyadic label and reverse direction $x_{\bar\beta}$. One has $\prod_{x\in\mathbf P^1(\mathbf F_Q)}R_h(x)=1$ for every $h$: the projective product for every $F_J$ is the same discriminant factor and the exponents in $R_h$ add to zero. Consequently the full product of the target/source node values
$$
 \prod_\beta\frac{R_{h(\beta)}(x_{\bar\beta})}{R_0(x_\beta)}
$$
is exactly $\mathcal B_Q$. Passing only to a gluing class, up to multiplication of component primitives by constants, would discard a genuine coordinate. Even the $\Gamma$-invariant four constants $c_0=t^3$ and $c_i=c_j=c_k=t^{-1}$ have product 1; replacing $R_h$ by $c_hR_h$ scales this star product by
$$
 t^{3(a_Q-Q-1)}.
$$
This follows from $n_0-n_i=a_Q$. At a study prime $p>3$, $Q=1\bmod p$ and $a_Q=z+z^{-1}\bmod p$ with $z\ne\pm1$, so the exponent is a unit modulo $p$. These coboundaries give every value in $\mathbf F_Q^\times/\mathbf F_Q^{\times p}$, while representing the same gluing class.

The exact discarded normalization can be restored using the actual divisors. Let $S_h=\{x_\beta:h(\beta)=h\}$ and
$$
 Z_{h,Q}=(Q+1)\sum_{x\in S_h}(x)-n_h\sum_{x\in\mathbf P^1(\mathbf F_Q)}(x).
$$
These are degree-zero divisors disjoint from $\operatorname{div}R_h$. For *any* choice of primitives $A_h$ with $\operatorname{div}A_h=\operatorname{div}R_h$,
$$
 \mathcal B_Q^{Q+1}
  =\prod_h A_h(Z_{h,Q})
  =\prod_h g_{h,Q}(\operatorname{div}R_h),\qquad
 g_{h,Q}(X,Y)=
 \frac{(\prod_{x\in S_h}\ell_x(X,Y))^{Q+1}}{(X^QY-XY^Q)^{n_h}},
$$
where $\ell_x$ is a nonzero linear polynomial vanishing at $x$. The first equality follows from the full-node product normalization of the genuine primitives and the degree-zero property of $Z_{h,Q}$. The second is Weil reciprocity with disjoint divisors; evaluation at a nonrational closed point uses its residue norm. The linear-polynomial scales do not affect the formula. As $Q+1=2\bmod p$, this evaluates the original power-residue class, without choosing a branch or a global CM-unit representative. It still includes the entire moving labelled node divisors. No factorization for their evaluations for unbounded study characteristics has been proved.

The earlier mother-topic R1079 integral Heegner trace uses the Cartan curve with discriminant module of order $2\cdot389q^2$. Its Borcherds modularity concerns that Heegner-divisor series. The R1082 conductor-four CM markings concern classical discriminant $-112$ and related genus labels. Neither identifies the four-colour node evaluation above.
