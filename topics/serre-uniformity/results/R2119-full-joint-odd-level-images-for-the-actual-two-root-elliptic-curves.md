# Independent odd-level representations from two actual roots of the companion cubic

Use any good **unmodified** profile of [the companion theorem](R2119-two-independent-mordell-points-and-a-rational-third-from-the-three-odd-marks.md). Write $L=K\mathbf Q(E[2],\mu_3)$, choose two different labels $i,j$ and consider the actual elliptic curves
$$
                     A_d:\quad y^2=u(u-z_i^d)(u-z_j^d)
$$
for a fixed finite set $\mathcal D$ of distinct positive integers $d$. These are two-root curves with zero as the third root. They are not being identified with the companion having all three roots $z_1,z_2,z_3$.

**Theorem (proved).** Let $M$ be a fixed number field and $N$ a fixed odd positive integer. For all sufficiently large actual exceptional $p$ the image on the $N$-torsions of these curves over $LM(\mu_N)$ is
$$
                         \prod_{d\in\mathcal D}\mathrm{SL}_2(\mathbf Z/N).
$$
For every fixed finite set $\mathcal P$ of primes at least five the image over $LM\mathbf Q^{\rm ab}$ on the full indicated Tate modules is
$$
                    \prod_{d\in\mathcal D}\prod_{l\in\mathcal P}
                                \mathrm{SL}_2(\mathbf Z_l).
$$
All bounds here are uniform in the choice of profile and pair. In particular the $A_d$ are non-CM and pairwise geometrically nonisogenous for large $p$.

## 1. Pulling back the Legendre family

Put $x=X_{ij}$ of [the sixteenth-root theorem](R2119-equivariant-sixteenth-roots-of-the-raw-theta-quotients-give-large-cubic-values.md). Then
$$
                         z_i/z_j=x^{48}.
$$
Moreover $z_j$ is a square in $L$ by the compatible root construction of [the other triple, §1](R2119-independent-cubic-radicals-of-one-raw-profile-over-all-abelian-fields.md). Thus $A_d$ is isomorphic over $L$ to the Legendre curve with parameter $x^{48d}$. These parameters avoid $0,1,\infty$ by the uniform height growth of $x$. Enlarge $M$ by $\mu_{3N}$ without loss. The groups over $M(x)$ in the proof below are for the Legendre models.

For $N>1$ the Legendre curve over the punctured parameter line has geometric monodromy $G=\mathrm{SL}_2(\mathbf Z/N)$. Recall the topological proof. In the double cover branched at $0,t,1,\infty$ for $0<t<1$, the lifted joining arcs from $0$ to $t$ and $t$ to $1$ give a symplectic basis, since their lifts cross once at the common branch point after choosing orientations. A positive loop about either endpoint makes a full twist of the two branch points. The lift of a half twist is a Dehn twist in the lifted joining circle (locally the double cover of the disk with two branch points is an annulus, with the interchange lifting to one twist relative to its boundary). Equivalently the nodal smoothing parameter is a unit times the square of the difference of branch points. Thus, in suitable orientations, the two actions are the Picard–Lefschetz matrices
$$
            \begin{pmatrix}1&2\\0&1\end{pmatrix},\qquad
            \begin{pmatrix}1&0\\-2&1\end{pmatrix}.
$$
Reduction modulo odd $N$ gives all elementary matrices and hence $G$ by elimination over the local prime-power factors and the Chinese remainder theorem. The torsion action agrees with reduction of homology by complex uniformization. All the inertia groups at the three punctures are conjugate up to the central sign, since permuting branch labels gives the corresponding Legendre model up to quadratic twist. In particular the inertia at one alone normally generates $G$. The determinant is trivial over the stated constants. Also $G$ has no quotient of order two, by the odd orders of the elementary generators.

The pullback $t=x^{48d}$ still has full geometric monodromy. A common subcover with this cyclic pullback would be unramified at one, forcing triviality by normal generation. The simultaneous geometric group for all $d$ is $G^{\mathcal D}$. Indeed in increasing order the last factor has a point with $x^{48}$ of exact multiplicative order $d$. At that point the earlier factors are unramified and the last inertia is conjugate to the inertia at one. The new group surjects to the last factor and contains this inertia in that factor alone. It therefore contains the entire last factor by normal generation. Induction gives the result. This also gives the full group arithmetically over $M$ on the function field.

## 2. The genus test with ramified endpoints

Let $J$ be any maximal proper subgroup of the product, with coset action of degree $n$. This action is primitive. Choose the largest $d$ whose factor acts nontrivially. Its action is transitive, since its orbits form a block system by normality. The central minus identity in this factor acts trivially: a central involution acting nontrivially would itself have transitive orbits, forcing $n=2$ and a quotient of order two.

Restrict the permutation action to that one transitive factor. The resulting connected degree-$n$ quotient of the **original** Legendre cover has equal inertia indices $c$ at all three punctures, where index means $n$ minus the number of cycles. This follows from the preceding conjugacy after killing the central sign. Thus $3c\ge2(n-1)$ by Riemann–Hurwitz. In the full coset cover over $x$, at each of the $48\varphi(d)$ points where $x^{48}$ has exact order $d$, all smaller factors are unramified and all larger ones act trivially. The contribution is exactly $c$ at every such point. Consequently the genus $g$ satisfies
$$
                    g\ge1-n+24\varphi(d)c\ge15(n-1).
$$
This argument permits arbitrary ramification at zero and infinity.

Now apply §3 of [the full specialization theorem](R2119-full-specialization-of-fixed-regular-covers-at-the-raw-theta-values.md). The primitive cover has genus greater than $11(n-1)$, $[M(x):M]\le6$ and $h(x)\to\infty$ uniformly. Thus each maximal subgroup is excluded and the joint group is full over $M(x)$. Since $[LM:M(x)]\le2$ and the product has no index-two subgroup, it stays full over $LM$. The original statement at $N=1$ is tautological.

## 3. Passing to the Tate modules

Take $N=\prod_{l\in\mathcal P} l^2$. The finite product is perfect: in a single factor commute upper and lower elementary matrices with $\operatorname{diag}(2,1/2)$, using that $4-1$ is a unit. Thus the finite-level group is unchanged by adjoining the abelian extension $LM\mathbf Q^{\rm ab}$ of $LM$. Over the resulting field all determinants are trivial.

For one prime the closed joint image projects onto the full product modulo $l^2$. At depth $a\ge1$ the successive kernel quotient is a copy of the trace-zero matrices in each factor. Taking $l$th powers carries $1+l^a X$ to $1+l^{a+1} X$ modulo $l^{a+2}$, so every next layer occurs and the projection is full. For simultaneous lifting, a lift supported modulo $l^2$ at depth one of prime $l$ alone is in the product of the depth-one pro-prime kernels. The closure of its powers contains its isolated $l$-component by Chinese remaindering the exponents, since the other components are pro-$l'$ for different $l'$. Thus the preceding layer argument supplies the full depth-one kernels separately. Surjectivity at finite level completes the proof.

Finally a geometric isogeny between any two curves would identify their rational Tate modules over a finite extension, impossible since a finite-index subgroup of the displayed product contains independent open subgroups in the two factors. A geometric CM endomorphism defined over a finite extension is likewise impossible since the commutant of an open subgroup of $\mathrm{SL}_2(\mathbf Z_l)$ on $\mathbf Q_l^2$ consists of scalars, and the geometric endomorphism algebra tensored with $\mathbf Q_l$ acts faithfully. One can use just $\mathcal P=\{5\}$ for these consequences.
