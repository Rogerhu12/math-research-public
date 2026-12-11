# No division loss at any sufficiently high auxiliary level on the same fixed elliptic target

Let $E/\mathbf Q$ be non-CM and $p$ a sufficiently large actual exceptional prime. Fix $r=17$ or $19$ and use $A=X_0(r)$ with origin $\infty$. Let $L_u$ be the original projective $r^u$-division field. For each cyclic subgroup $H$ of order $r^u$ write
$$
              y_H=(E/rH,\ H/rH)\in A(L_u).
$$
For $u\ge2$ siblings are the $r$ children of the same $rH$ and
$$
                      B_H=r y_H-\sum_{rH'=rH}y_{H'} .
$$
Recall that the label group is the full projective group at each depth by [the infinite auxiliary tower](R2119-infinitely-many-simultaneous-ordinary-class-quotients-for-one-fixed-exceptional-prime-and-one-fixed-elliptic-target.md). In particular it is transitive on those labels.

**Theorem.** For every sufficiently high $u$ and **every** label on that level,
$$
                              B_H\notin pA(L_u).                     \tag{1}
$$
One can take the depth threshold to depend only on $p,r$. More precisely under a fixed embedding at $p$, for every sufficiently high $u$ some two siblings satisfy
$$
              y_H-y_{H'}\notin pA(K),\qquad
                 K=\mathbf Q_{p^2}(p^{1/12}),                       \tag{2}
$$
where $\mathbf Q_{p^2}$ denotes the unramified quadratic extension. All the original completions embed in $K$. Thus the primitive shifts $t_u$ in the infinite auxiliary tower are zero from a finite level on. No estimate for the size of a nonzero global generator is used.

## 1. The fixed local field and the truncated image of multiplication

The original $J=j(E)$ is integral at $p$ by the Tate test. In a short integral Weierstrass equation of discriminant valuation $d$, rescale by $p^{d/12}$. The two new coefficients are integral by the integrality of $J,J-1728$, and the discriminant is a unit. The reduction is over $\mathbf F_p$: a coefficient of valuation zero has undergone an integral $p$-power scaling, and the others vanish. The reduction must be supersingular. Otherwise after this extension the two ordinary inertia characters have ratio the cyclotomic character or its inverse, of order at least $(p-1)/12$. This gives a split element of projective order greater than two, impossible inside the nonsplit Cartan normalizer. Supersingularity over $\mathbf F_p$ gives trace zero, so the Frobenius over $k=\mathbf F_{p^2}$ is the scalar $-p$. All the projective prime-to-$p$ markings are consequently rational over $K$ by good reduction. The same scalar persists on the special fibers of all successive prime-to-$p$ isogenous curves.

Let $\mathfrak m$ be the maximal ideal of $\mathcal O_K$ and use
$$
                R=\mathcal O_K/\mathfrak m^{13},\qquad
                 I=pR=\mathfrak m^{12}/\mathfrak m^{13}\simeq k .
$$
At the target $A$ write $A_1(K)$ for the kernel of reduction. Then
$$
       \operatorname{im}\big(pA(K)\cap A_1(K)\longrightarrow A(R)\big)
          \ \subseteq\ \ker(A(R)\to A(R/I))
          \quad\text{and has order at most }p.                     \tag{3}
$$
Indeed $[p]A_1(K)$ is zero in $A(R)$ by the formal logarithm isometry since $12<p-1$. If $[p]Z$ is formal, the reduction of $Z$ belongs to $A(k)[p]$. Lift that reduction to the unramified quadratic base by smoothness. Its $p$-multiple is zero modulo $I$, and the image depends only on the initial residue point. Finally $|A(k)[p]|\le p$ for any elliptic curve in characteristic $p$.

## 2. The finite graph of lifts

Use elliptic curves over $R$ whose special fibers are supersingular with $k$-Frobenius $-p$, equipped with a projective basis of the three-torsion. Such bases exist as projective markings by the scalar Frobenius. They are transported by all our $r$-isogenies. The auxiliary marking removes automorphisms beyond sign: even at $j=0,1728$ a noncentral automorphism of order three or four does not act scalarly on the three-torsion. For an automorphism of order three this follows from the degree three of its difference from the identity, and an order four automorphism cannot have scalar square $-1$ over $\mathbf F_3$. Automorphisms inject into those of the special fiber by rigidity.

Take isomorphism classes of these objects as vertices. There are finitely many since the ring is finite. Every vertex has $r+1$ outgoing edges given by quotient by each line on the special fiber, lifted uniquely as a finite étale subgroup. The reverse edge is the dual isogeny, since the composite multiplies by the scalar $r$ on the projective marking. Use directed edges with this reversing involution, allowing multiple edges and loops. Every walk starting at the actual marked curve lifts successively over $\mathcal O_K$, since each prescribed line lifts uniquely. If an edge is never followed immediately by its reverse, the composite has cyclic kernel. This follows also by induction: the unique order-$r$ subgroup of the preceding cyclic kernel has an image obstruction exactly on the dual of the preceding last edge, the image of the original $r$-torsion under the composite. Thus from a path of length $u-1$ the $r$ allowed last choices are precisely siblings at level $u$.

We recall a useful graph fact. In a connected component of this graph the transition matrix on directed edges forbidding immediate reversal is irreducible and has period at most two. At each vertex the incoming and outgoing edges with these transitions form a connected bipartite incidence graph, a complete bipartite graph minus a matching on at least three letters. Hence the transition graph is weakly connected. Its in- and outdegrees are equal at every state, giving strong connectivity. In its cyclic classes all outgoing edges from a vertex have the same class since any two have a common predecessor. Adjacent vertices advance the class by one and the reverse adjacency advances by one again. This proves the period assertion. Consequently every terminal incoming edge can be reached from the initial vertex by all sufficiently large lengths in the admissible parity class, by the usual period theorem for a finite irreducible matrix. If the period is two, the required parity is determined just by the terminal vertex, even for walks allowing reversals. If it is one there is no parity restriction.

## 3. The lifts supplied by even walks

Fix a vertex in the component and denote its special curve by $C_0$. Temporarily identify its special fiber, including the projective three-marking, with this chosen one. We use two standard inputs:

* Deuring's maximal order theorem and norm-one strong approximation, in [Voight, *Quaternion Algebras*, Theorems 42.1.9 and 28.5.3](https://jvoight.github.io/quat-book.pdf). All geometric endomorphisms of $C_0$ are defined over $k$ since Frobenius is scalar. Its endomorphism ring $\mathcal O$ is maximal in the quaternion algebra ramified at $p,\infty$. This algebra is split at $r$.
* Grothendieck–Messing and Serre–Tate, as in [Chai and Oort, Theorems 2.4, 2.7 and Corollary 2.8](https://cims.nyu.edu/~tschinke/books/cmi-chai-oort/CMIPchaioort.pdf#page=14). The maximal ideal of $R$ has nilpotent divided powers given by $z^n/n!$. These descend from $\mathcal O_K$ since $12<p-1$, and are nilpotent since $n-12v_p(n!)$ tends to infinity. Thus lifts with identified special fiber correspond to lifts of the Hodge line in the rank-two crystal over $R$. The projective prime-to-$p$ marking lifts uniquely. The correspondence is functorial for isogenies of degree prime to $p$ and for reduction to $R/I$.

For details of the local coordinates use the covariant crystal and put $\mathcal O_p=\mathcal O\otimes\mathbf Z_p$. It is the maximal order in the local quaternion division algebra, with unramified quadratic subring $W(k)$ and uniformizer $\Pi$ satisfying $\Pi^2=p,\ \Pi a=a^\sigma\Pi$, where $\sigma$ denotes the nontrivial automorphism on $W(k)$. On the crystal over $W(k)$ the two idempotents of the unramified subring split the lattice into two lines: after inverting $p$ the invertible $\Pi$ interchanges them, so their ranks coincide. In suitable bases $\Pi$ acts by the matrix with columns $(0,1)$ and $(p,0)$ since its square is $p$. The unique stable line in the special fiber is the second one, necessarily the Hodge line by functoriality. With a choice of ordering of the embeddings, the lifted lines therefore have coordinates $(z,1)$ with $z\in\mathfrak m R$, and the norm-one matrices are
$$
            \begin{pmatrix} a & p b^\sigma\\ b & a^\sigma\end{pmatrix},
              \qquad aa^\sigma-pbb^\sigma=1 .                      \tag{4}
$$
In particular they move the parameter by $z\mapsto(az+p b^\sigma)/(bz+a^\sigma)$.

Every such transformed line with the same special projective marking is attained by an **even-length walk** from the vertex. Indeed strong approximation for norm one with $S=\{r,\infty\}$ approximates (4) at $p$ modulo $p^2$, takes the identity modulo three and is integral everywhere else outside $S$. This gives $\gamma\in\mathcal O[1/r]^{\,1}$. Clear its denominator by a scalar $r^a$. The resulting endomorphism of $C_0$ has degree $r^{2a}$, is scalar on the projective three-marking and gives exactly the desired action on the line over $R$ since $p^2R=0$. Factor its kernel by a flag of order-$r$ steps. This is possible over $k$ since the Frobenius is scalar on all prime-to-$p$ subgroups. Lifting this factorization from the initial vertex gives the indicated transformed line by functoriality, with special target identified by the endomorphism. This walk may backtrack; only its parity and endpoint are used.

There are now two possibilities for the chosen lift.

* If $z\notin I$, take $b=0$ and a norm-one Teichmüller unit $a$ with $a/a^\sigma\not\equiv1\bmod p$. This gives two lifted vertices distinct even over $R/I$, with the same marked special fiber.
* If $z\in I$, then for every $b\bmod p$ one can choose $a\equiv1\bmod p$ by taking the square root of $1+pbb^\sigma$ in $\mathbf Z_p$. The new parameter is $z+p b^\sigma$ in $R$. Thus all $p^2$ lifts reducing to the given one modulo $I$ occur.

Here the special marking makes the identified lifts unambiguous. Its remaining automorphisms $\pm1$ lift on every elliptic curve and act trivially on deformation classes. Neither calculation requires a preferred canonical lift.

## 4. A pair of last edges

At any chosen special vertex the $r+1$ last isogeny choices define maps from its one-dimensional deformation disc to $A$. At least one of the maps has nonzero tangent: choose a line with stabilizer just $\{\pm1\}$. Such a line exists also at an elliptic automorphism point, since the extra projective automorphism group is cyclic of order two or three and fixes at most two lines. For this choice the map to $X_0(r)$ is étale on the deformation disc, by unique lifting of the line and the trivial action of the remaining signs on deformations. The sum of all these maps as elliptic points is constant, being the entire fiber sum of $X_0(r)\to X(1)$ as in the fixed elliptic result. This identity persists on the good model, or by the same divisor calculation counting ramification in the special fiber. Hence two choices $i,j$ have distinct derivatives in the invariant differential on $A$, since $p\nmid r+1$. Their difference map $D$ has unit derivative on the disc.

It follows that in the first case of §3 the two outputs of $D$ are congruent on the special fiber but distinct over $R/I$, by the inverse function theorem on the disc. In the second case all $p^2$ outputs are distinct over $R$ and agree over $R/I$, since the map on the set of lifts across the square-zero ideal $I$ is affine with invertible linear part. By (3), in either case these outputs cannot all be reductions of members of $pA(K)$: subtract the output at one fixed lift to get formal differences.

Apply this argument first at the initial vertex and then at one neighbor, providing both parities. At each of the selected lifted vertices prescribe a terminal incoming edge whose reverse at the vertex is different from the two chosen last choices. Such an edge exists since $r+1>2$. The graph fact of §2 realizes every required terminal incoming edge by nonbacktracking walks from the actual vertex of every sufficiently large admissible length $u-1$. All chosen lifts for the given parity are accessible since they were reached by even walks from the corresponding vertex. The two final choices are now both admissible, so their difference is a sibling difference at level $u$. The contradiction to simultaneous local divisibility proves (2). The graph is finite for fixed $p,r$, so one may take a common length threshold over all possible initial vertices.

Finally $B_H-B_{H'}=r(y_H-y_{H'})$ for siblings. Since $p\ne r$, condition (2) excludes divisibility of all the $B_H$ globally. Transitivity shows that none is divisible. This proves (1).
