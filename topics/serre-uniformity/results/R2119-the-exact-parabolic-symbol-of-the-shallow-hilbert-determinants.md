# The exact modular symbol of the zero-digit determinants

Let $p>37$, $k=\mathbf F_p$, $n=p+1$ and $d=p-3$. For the determinants in [the exact Steinberg theorem](R2119-the-period-polynomial-space-of-all-three-term-coordinate-symbol-identities.md) let
$$
   P(X,Y)=\sum_{\substack{a+b=p+1\\a,b\ge4\ {\rm even}}}
          h_a X^aY^b,\qquad h_a=\bar G_b\bar D_a-\bar G_a\bar D_b .
$$
In particular $P$ is antisymmetric and even in each variable. Use
$$
   U(X,Y)=(Y,-X-Y),\quad S(X,Y)=(Y,-X),\quad
   R(X,Y)=(Y,X),\quad \epsilon(X,Y)=(-X,Y).
$$
For a polynomial we use precomposition by the indicated matrices, or the left action $g\cdot Q=Q\circ g^{-1}$ for the modular symbols. These conventions give the same relations for $1+U+U^2$, for the sign under $S$ in even degree and for the two involutions.

**Theorem (proved).** The exact Steinberg condition
$$
               (1+U+U^2)P\in k(X^pY-XY^p)                          \tag{1}
$$
is equivalent under the explicit invertible change
$$
  \boxed{\displaystyle Q(X,Y)=-\frac12
             \sum_{a+b=p+1}a(a-1)h_a X^{a-2}Y^{b-2}}               \tag{2}
$$
to $Q$ being a restricted even period polynomial of weight $p-1$ and level one over $k$. More precisely the space of lists satisfying (1) is isomorphic to the plus modular symbols of $\mathrm{SL}_2(\mathbf Z)$ with coefficients in $\operatorname{Sym}^{p-3}(k^2)$ modulo boundary symbols. Its dimension is exactly $\lfloor p/12\rfloor$. Formula (2) removes the entire Dickson ambiguity without choosing a lift of a period relation.

For actual local equations on rational supersingular residue disks, this gives a concrete parabolic cohomology class with value (2) on the normalized basic edge. By [lifting invariance](R2119-the-zero-digit-determinant-is-constant-on-every-rational-supersingular-disk.md) it is independent of the lift of the fixed differential-framed special fibre. In [the integral global case](R2119-the-complete-first-level-local-symbol-obstruction-on-rational-good-disks.md) its necessary vanishing is equivalent to vanishing of every shallow determinant. We also describe below the supersingular evaluation space of the same weight and dimension. The polynomial calculation by itself does not identify the class of a particular local equation with evaluation at that equation in a Hecke module.

## 1. The finite-field transform

Write $V_j=k[X,Y]_j$ for homogeneous polynomials of degree $j$. Use the transform
$$
 \Phi:V_n\longrightarrow V_d,\qquad
 \Phi(P)(X,Y)=\sum_{[u:v]\in\mathbf P^1(k)}
                         P(u,v)(vX-uY)^d.
$$
The summand is independent of the representative since $n+d=2(p-1)$. Changing variables in the sum shows $\mathrm{SL}_2(k)$-equivariance by invariance of the determinant pairing. The two involutions of determinant $-1$ also commute with the transform since $d$ is even. In fact under precomposition by $g\in\mathrm{GL}_2(k)$ the transform differs from precomposition of the transform by the factor $\det(g)^{-d}=\det(g)^2$.

For $a,b\ge2$ with $a+b=n$ the point at infinity does not contribute, and among terms in $\sum_{u\in k}u^a(X-uY)^d$ the only nonzero contribution comes from exponent $a+(b-2)=p-1$. Thus
$$
        \Phi(X^aY^b)
        =-(-1)^{b-2}\binom{p-3}{b-2}X^{a-2}Y^{b-2}
        =-\frac{a(a-1)}2 X^{a-2}Y^{b-2}.
$$
Here $\binom{p-3}{b-2}\equiv(-1)^{b-2}b(b-1)/2$ and $b\equiv1-a\bmod p$. This proves surjectivity and (2), including invertibility on the specified restricted even antisymmetric subspaces. The latter subspace in $V_d$ consists of even antisymmetric forms divisible by $X^2Y^2$.

For clarity the kernel on all of $V_n$ has dimension four. Evaluation of degree $n$ forms on nonzero column vectors has kernel the Dickson line: a form vanishing on every projective point is divisible by each defining linear factor and hence by their product $X^pY-XY^p$ of degree $n$. The image consists of every function homogeneous of degree two on nonzero vectors, by dimension $p+1$. Among these functions the ordinary quadratic forms are in the kernel of the transform. Indeed on the affine chart the sum against $(X-uY)^d$ for the monomials $1,u$ vanishes by degree. For $u^2$ the highest term cancels the contribution at infinity. These three independent functions account for the whole remaining kernel.

Now $\mathcal R=(1+U+U^2)P$ is fixed by $U$ and negated by $R$ since $RUR=U^{-1}$. If its transform vanishes, then the evaluated function is a quadratic form with these two symmetries. Such a form must be zero: the negative space under $R$ is spanned by $X^2-Y^2$, which is not fixed by $U$. Thus $\mathcal R$ is a multiple of the Dickson polynomial. The converse is immediate. This proves exactly the desired equivalence
$$
    (1)\quad\Longleftrightarrow\quad
       (1+U+U^2)Q=0 .
$$
The remaining relations are $Q\circ S=-Q$, $Q\circ\epsilon=Q$ and $Q(1,0)=0$, which say precisely that the period polynomial is even and restricted. Conversely these remaining relations give evenness in both variables, antisymmetry and the stated divisibility, so the transform is onto the full restricted space.

## 2. The normalized modular symbol

Define a modular symbol to be an additive map on degree-zero divisors of $\mathbf P^1(\mathbf Q)$ to $V_d$ which is equivariant under $\mathrm{SL}_2(\mathbf Z)$ via reduction modulo $p$. Write $[r,s]$ for the divisor $(s)-(r)$. Its plus condition is equivariance also for $\epsilon$. The polynomial $Q$ gives the symbol whose values on unimodular edges are
$$
                [g\infty,g0]\longmapsto g\cdot Q .
$$
Indeed the central sign acts trivially, reversal of an edge gives the relation for $S$, and the oriented triangle with vertices $\infty,0,-1$ gives the sum of the three translates by $U$. These relations suffice: unimodular edges connect all the cusps by the Euclidean algorithm, and closed finite paths split into boundaries of unimodular triangles by the Farey triangulation. More explicitly a simple closed path of such edges bounds an ideal polygon; each internal edge of the triangulation within it has endpoints among the polygon vertices, since no other point of the boundary circle is in the polygon. This gives a finite subdivision. General closed paths split at repeated vertices. Thus path summation is well-defined. Equivariance for $\epsilon$ follows since $\epsilon$ fixes both endpoints of the basic edge and $Q\circ\epsilon=Q$. Conversely evaluation on the basic edge recovers the polynomial and all its relations apart from normalization.

A boundary symbol has the form $[r,s]\mapsto f(s)-f(r)$ for an equivariant function $f$ on the cusps. There is just one cusp orbit and $f(\infty)$ must be invariant under $X\mapsto X+Y$. Since $d<p$, the invariant space is $kY^d$. For example on setting $Y=1$ a nonconstant polynomial of degree below $p$ cannot have period one. The resulting boundary symbols are plus and their basic-edge values are the multiples of $X^d-Y^d$. Thus the restriction $Q(1,0)=0$ gives a unique representative modulo the boundary line.

Equivalently the map from symbols to parabolic cohomology sends a symbol $M$ to the cocycle $\gamma\mapsto M([\infty,\gamma\infty])$. The cocycle vanishes on the stabilizer of $\infty$. Conversely any class trivial there admits such a representative, and the values of this cocycle at $\gamma$ define a potential on $\gamma\infty$ independent of the choice of $\gamma$. Taking differences recovers the symbol. Changing a cocycle by a coboundary while preserving vanishing on this stabilizer changes the symbol precisely by a boundary. These descriptions commute with the involution. The dimension in the exact Steinberg theorem simplifies to $\lfloor p/12\rfloor$ by taking $p$ modulo $12$.

## 3. The supersingular evaluation space

For comparison, the weight-$p-1$ level-one cusp forms modulo $p$ identify by evaluation with the functions on supersingular short equations over $\bar k$ satisfying the weight rule
$$
                       f(u^4A,u^6B)=u^{p-1}f(A,B).
$$
Over $k$ one imposes the additional condition of Frobenius equivariance. Here a cusp form is represented in the usual level-one presentation by the discriminant times a polynomial in the invariants of weights $4,6$. These generators differ from $A,B$ by fixed units. Evaluation at supersingular equations is compatible with the prime-to-$p$ Hecke action given by the same sum over cyclic isogenies with transported differential, since their quotients remain supersingular.

To see the dimension and bijectivity directly, put $r=\lfloor p/12\rfloor$, write $p-1=12r+4i+6j$ with $i,j\in\{0,1\}$, and let $\Delta$ denote the discriminant. Every such cusp form is uniquely
$$
                  \Delta A^i B^j P_0(A^3,B^2)
$$
with $P_0$ homogeneous of degree $r-1$. At supersingular invariant $0$ or $1728$ the weight rule forces zero because then respectively $i=1$ or $j=1$. There are exactly $r$ other supersingular invariants. For example the Legendre Hasse polynomial of degree $(p-1)/2$ has distinct roots away from $0,1$ as in [the odd angular calculation](R2119-the-local-odd-angular-index-test-and-its-variation-on-supersingular-lifts.md). The Legendre map to the invariant has fibres of size six, except at $0,1728$ with fibre sizes two and three. These two special invariants are supersingular exactly when $i=1$ and $j=1$, respectively, by their short Hasse coefficients. Thus removing their fibres leaves $6r$ roots. At the remaining invariants the projective coordinate $(A^3:B^2)$ takes $r$ distinct values and the prefactor is nonzero. Interpolation gives the claimed evaluation isomorphism, which descends by Frobenius.

The correspondence proved in §§1–2 is with the modular symbol space, and §3 gives a separate realization of the weight-$p-1$ cusp forms on the supersingular set. Equality of dimensions alone imposes no nonvanishing or spanning assertion on the particular determinants $h_a$ from any source.
