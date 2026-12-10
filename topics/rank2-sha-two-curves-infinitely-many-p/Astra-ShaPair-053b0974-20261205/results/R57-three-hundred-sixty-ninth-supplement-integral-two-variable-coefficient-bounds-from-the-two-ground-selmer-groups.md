# Integral two-variable coefficient bounds from the two ground Selmer groups

**R57 Supplement 369 (proved).** Use R363 and R366, for one original curve and every sufficiently large inert prime. Fix generators of the cyclotomic and anticyclotomic directions. Translate the full two-variable ring at the Tate character:
$$
 R=O[[Z,W]],\qquad
  g\longmapsto\psi(g)(1+Z)^{a(g)}(1+W)^{b(g)}
$$
on the tame component of R366, with $a,b$ the respective wild exponents. This is an integral change of variables since $\psi$ is principal on the wild group. Let $I=(Z,W)$, and $u=e_\omega u_d$ be the actual two-variable system **before** removing either direction, regarded in the free rank-two module $U$.

Use $c,h$ as in R360: the usual primary has corank $c$ and finite quotient of length $h$. Let $B_-$ denote the ground usual discrete Selmer group extended to $O$; let $B_+$ use the other isotropic local line at the study place, as in R361. Put
$$
 \rho=\operatorname{length}_O
       \left(T_p L_-\,/\,\operatorname{loc}_p T_p B_-\right),
$$
where $L_-$ is the discrete Kummer line. This index is finite since a rational nontorsion point has nonzero local logarithm: a multiple lies in the injective formal logarithm neighborhood and remains nontorsion. We prove
$$
 \begin{array}{c|c|c}
             &\text{corank}&\text{length modulo divisibles}\\\hline
      B_-&2+c&h\\
      B_+&1+c&h+2\rho
 \end{array}                                                        \tag{1}
$$
and the following restrictions on **every** coordinate of $u$ in **any** integral basis:

* All terms of total degree less than $1+c$ vanish.
* In degree $1+c$ every coefficient is divisible by $p^{h+2\rho}$.
* In degree $2+c$ every coefficient is divisible by
  $p^{\min(h,h+2\rho-e_+)}$, where $p^{e_+}$ is the exponent of the finite quotient of $B_+$ (one for the zero group). In particular the exponent in this bound is at least $h/2$.

Thus the first two degrees control the **whole** usual primary:
$$
 \begin{split}
 u\bmod I^3=0&\quad\Longleftrightarrow\quad c>0,\\
 u\notin (p^n,I^3)U&\quad\Longrightarrow\quad
      \#\mathrm{Sha}(E/\mathbf Q)[p^\infty]\le p^{2n-2}
                  \qquad(n\ge1).
 \end{split}                                                        \tag{2}
$$
Here the ideal notation in the second line means $p^n R+I^3$. In the first line the equality is over $O$, not over the residue field. The pure anticyclotomic coefficient gives a converse at finite precision as specified below.

## Ground control and the other local line

The ground specialization $X/IX$ of R366 is dual to the full relaxed group on the original CM component. Indeed restriction to the full division tower kills both outer terms of inflation–restriction: on the division Galois group the tame scalar $-1$ acts by minus one on the coefficients and commutes with the wild group. Taking tame invariants first gives zero in every degree. Equivariance of characters on the tower is precisely evaluation at $\psi$, and old inertia causes no error by the argument of R366. The local version likewise identifies $U/IU$ with the dual of full local cohomology by local reciprocity and R363 (4), compatibly with the map from units to $X$. Under induction to the rationals these are the usual $O$-extended groups: use the integral two-component decomposition of R353. Global and local degree zero at the study prime vanish even on residual coefficients.

Work first at level $p^n$ and put $O_n=O/p^n$. The local plane is $O_n^2$ with its unimodular symmetric Tate form and complementary isotropic axes $L_\pm[p^n]$ by R361. The localization image $D_n$ of the relaxed finite group is self-annihilating by Poitou–Tate: the away conditions are self-dual and the global pairing identifies the module with its Tate dual. This is the argument of R353 at arbitrary depth. In particular it has length $n$. If $\ell_n$ is the length of $D_n\cap L_-[p^n]$, projection to the other axis has length $n-\ell_n$. In fact this whole projection lies in $D_n$. To see this, in hyperbolic coordinates let the first axis be minus. If the projection is nonzero choose $(x,y)\in D_n$ with $y$ generating $p^{\ell_n}O_n$. Self-isotropy gives $xy=0$, hence $x\in p^{n-\ell_n}O_n$, exactly the first-axis intersection. Subtract $(x,0)$. If the projection is zero there is nothing to prove. Consequently
$$
 \operatorname{length}_O B_+[p^n]-\operatorname{length}_O B_-[p^n]
                             =n-2\ell_n.                             \tag{3}
$$
The kernels on the two sides before localization agree, and propagation to the discrete torsion groups here is exact by degree-zero vanishing and the saturated local conditions.

The Kummer exact sequence gives the minus row of (1), since the rational divisible subgroup splits off over $O$. On the divisible part localization is the map of divisible modules induced by the map of Tate lattices. Thus for $n\ge\rho$ its $p^n$-torsion image is the unique subgroup of the local line of length $n-\rho$. A finite complement to the divisible part has bounded exponent and hence contributes nothing further for large $n$. Then $\ell_n=n-\rho$, and comparing slopes and constants in (3) gives (1).

Both groups are cofinitely generated, as subgroups of the relaxed discrete group whose dual is presented by the ground specialization of (4) in R366. As in R361 the finite quotients carry perfect alternating pairings: the study condition on either side is a propagated maximal isotropic rational condition and the original induced Tate module has a perfect alternating pairing to $O(1)$. Apply the generalized Cassels–Tate pairing there, at the trivial character, to the finite quotient by divisibles. In particular $2e_+\le h+2\rho$.

## Two determinants at one center

In $U/IU$, choose generators of the annihilators of $L_-$ and $L_+$, in that order. They form a basis by the above local identifications. Lift to an $R$-basis of $U$. With the notation of R366 (4)–(5) write
$$
             M_\pm=[B\ v_\pm],\qquad f_\pm=\det M_\pm .
$$
Then the cokernel of $M_\pm(0,0)$ is $B_\pm^\vee$. Indeed quotienting the dual relaxed group by the image of the specified line imposes precisely the discrete orthogonal condition. The image of a compact module is closed, and forming cokernels commutes with specialization. R366 shows that $u$ in this basis is an integral scalar multiple of $(f_+,-f_-)$ up to a common sign. The scalar need not be a unit.

Here is the full coefficient estimate. For either sign let $d_\pm$ be the corank in (1) and write $t_1^\pm\ge t_2^\pm\ge\cdots\ge0$ for the finite elementary exponents, with trailing zeros. Then every degree-$j$ coefficient of $f_\pm$ has valuation at least
$$
 b_\pm(j)=
 \begin{cases}
       +\infty& j<d_\pm,\\
       \displaystyle\sum_{i>j-d_\pm}t_i^\pm& j\ge d_\pm .
 \end{cases}                                                       \tag{4}
$$

For the proof, put the constant matrix in Smith form using constant row and column operations. In a multilinear determinant expansion for degree $j$, at most $j$ columns can use the positive-degree part. They must include the $d_\pm$ zero columns of the constant matrix and can then avoid at most $j-d_\pm$ more diagonal factors. Removing the largest valuations gives (4). Since both bounds are decreasing, the minimum of the two applies to every coordinate of $u$ in any basis, even after multiplication by the integral scalar. Substitution of (1) in (4) proves the asserted three restrictions.

If the primary is infinite then $c\ge2$ by the parity used in R360, so the first three degrees are zero. If it is finite, set $Z=0$. By R363 the coefficient in degree two on that line has content valuation $h+2\nu_d$: the reference vector at the origin is primitive. Thus the full quadratic truncation is nonzero. This proves the first statement in (2). A nonzero truncation modulo $p^n$ then requires $c=0$ and $h/2<n$ by (4). Since $h$ is even, this proves the order bound.

## Five finite products

Take $F_{n+1}$ itself as in R363 and the unnormed principal part $u_{d,n+1}^*$ of the actual Robert value there. For $i,j\ge0,\ 1\le i+j\le2$, form
$$
 P_{i,j,n}=\prod_{g\in\operatorname{Gal}(F_{n+1}/P)}
 (g u_{d,n+1}^*)^{
   \operatorname{Re}_p(\psi(g)^{-1})
            \binom{-a(g)}i\binom{-b(g)}j}
$$
with exponents interpreted modulo $p^n$. Here $P=K_p$. These products are simply in the ordinary principal units; no choice of a dual signed generator is needed.

Indeed evaluate with $A=O_n[Z,W]/(Z,W)^3$. Both exponents $a,b$ are known modulo $p^n$ on that finite group, and the binomial denominators through degree two are units. R363's split injection by the weighted group sum works verbatim: after the tame projection the value on each regular summand is determined by the coefficient at the wild identity. The five nonconstant coefficients of that sum give exactly these five products after taking the first coordinate. The missing constant is zero by (4). All coefficients are in the tame $\omega$-component, so the action of the tame scalar $i=\sqrt{-1}$ recovers the other coordinate from the first, as in R363. Consequently
$$
 u\in(p^n,I^3)U
 \quad\Longleftrightarrow\quad
     P_{i,j,n}\in U(F_{n+1})^{p^n}\quad\text{for all five pairs}.
$$
In particular the least unsuccessful depth $n_0$ is infinite exactly for an infinite usual primary, and otherwise
$$
  1+\min(h,h+2\rho-e_+)\ \le\ n_0\ \le\ 1+h+2\nu_d .
$$
The left inequality uses (4) in all degrees through two and the right one uses the anticyclotomic restriction. The latter restriction recovers the single product of R363 by grouping its norm fibers. The five tests allow failure away from that direction, with no unit-height assumption for the order bound. Existence of failures for infinitely many distinct primes remains open.
