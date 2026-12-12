# Many independent dihedral quadratic twists with the same division-field defect

**Theorem (proved).** Fix an actual exceptional pair of the [equal division-field theorem](R2119-equality-of-all-p-division-fields-in-a-plane-of-actual-points-and-an-all-height-equivalence.md), with its marked imaginary quadratic field $K$, and fix any one of its norm minus one elements and the corresponding sextic family. Put $T=K(E[p])$. For all sufficiently large $X$ there exist
$$
                         N\gg_{E,p} X^{1/3}/(\log X)^7              \tag{1}
$$
quadratic extensions $L_i=K(\sqrt{f(t_i)})$ in that family with the following simultaneous properties.

* The relative discriminant of each $L_i/K$ has absolute norm at most $X$. Each quartic field over $\mathbf Q$ has normal closure of group dihedral of order eight.
* The $2N$ square classes defining $L_i$ and $\bar L_i$ are linearly independent over $T$, where the bar denotes the other conjugate over $\mathbf Q$.
* On the original $E$ over each quartic field take the two points from the cited theorem, using their conjugates for $\bar L_i$. Over the common compositum $T'=T\prod_i L_i\bar L_i$, the $4N$ points are independent modulo $p$. Within each two-dimensional plane all nonzero combinations have the **same** division field of degree $p^2$. The $2N$ division fields of the different planes are jointly linearly disjoint over $T'$. In particular the joint degree for the $4N$ points is $p^{4N}$.

The constants and starting height need not be uniform. The proof selects a separate ramified prime for each quadratic class and controls the norm of a binary sextic over the imaginary quadratic field.

## 1. Parameter lattices at split primes

Use $f$ and the fixed congruence ball $\mathcal U$ from the cited theorem, shrinking it to a single integral residue class modulo a fixed nonzero ideal $\mathfrak b$. Multiply the homogeneous sextic by a fixed square to clear denominators and write
$$
                  G(A,B)=c^2 B^6 f(A/B)\in\mathcal O_K[A,B].
$$
There is no $K$-rational branch point. Indeed the graph quotient of odd degree gives the geometric two-torsion module $E[2]^2$ over $K$, symplectically for the product pairing since $p$ is odd. The order-three subgroup in the binary permutation image persists over $K$. A three-cycle on each copy has no fixed vector. The unique fixed quadratic refinement on the direct sum is the sum of the two invariant odd refinements and is even. The six odd refinements of the polarized genus-two Jacobian correspond to the six Weierstrass points, so none is fixed. Here transitivity at two follows from the [prime-level theorem](R2119-every-prime-level-isogeny-star-is-transitive-for-an-original-exceptional-curve.md). Thus every nonzero integral pair has nonzero $G$.

Let $Y$ be large. By Chebotarev there are $\gg Y/\log Y$ rational primes $l$ in $[Y,2Y]$ splitting completely in the normal closure of the splitting field of $f$ over $K$. Omit a fixed finite set, including the primes below $\mathfrak b$, the bad primes of the sextic and all primes ramified in $T$. For each $l$ choose one prime $\mathfrak l$ of $K$ above it and a simple finite root $\rho$ of $G(T,1)$ modulo $\mathfrak l$. In the real four-dimensional space $\mathbf C^2$ consider
$$
      \Lambda_{\mathfrak l}=\{(A,B)\in\mathcal O_K^2:
                                 A\equiv\rho B\bmod\mathfrak l\}.
$$
The covolume is a fixed constant times $l$.

Discard the primes for which the least nonzero length is less than
$R=Y^{1/4}(\log Y)^{-1/2}$. There are $O_K(R^4)$ nonzero ambient lattice vectors this short. Each has nonzero integral $|\operatorname{Norm}G(A,B)|\ll R^{12}$, hence accounts for at most a bounded number of primes in $[Y,2Y]$. We discard $O(Y/(\log Y)^2)$ primes. For each remaining prime, Minkowski's second theorem and the lattice basis bound in fixed dimension give an integral lattice basis of lengths at most
$$
              C\,Y/R^3=C\,Y^{1/4}(\log Y)^{3/2}.                   \tag{2}
$$

## 2. Keeping one prime and removing its conjugate

We can choose a bounded integral combination of this basis with
$$
       A/B\in\mathcal U,\qquad
       \operatorname{ord}_{\mathfrak l}G(A,B)=1,\qquad
       \operatorname{ord}_{\bar{\mathfrak l}}G(A,B)=0 .            \tag{3}
$$
First require $(A,B)\equiv(t_0,1)\bmod\mathfrak b$ with $t_0$ representing the chosen class. This is possible by the Chinese remainder theorem, and the four integral coefficients may first be taken modulo a fixed positive integer $m$ in $\mathfrak b$. Vary these coefficients by multiples of $m$.

At $\mathfrak l$ require $B\not\equiv0\bmod\mathfrak l$ and
$$
               (A-\rho' B)/l\not\equiv0\bmod\mathfrak l ,
$$
where $\rho'$ lifts the root modulo $\mathfrak l^2$ in the local ring. Both are nonzero linear tests on the parameter lattice modulo $l$ by the local defining equation of the lattice. They give the required exact valuation by the simple root. At $\bar{\mathfrak l}$ the lattice is unrestricted and the six linear factors of $G$ each give a further nonzero test. Multiplication by $m$ is invertible at $l$. In the four coefficient increments the product of these at most eight affine linear polynomials is nonzero modulo $l$. It cannot vanish on the entire grid $\{0,\ldots,8\}^4$ for $l>8$, by univariate interpolation successively in each variable. This proves (3) with bounded coefficients, also ensuring $B\ne0$.

By (2),
$$
                 |\operatorname{Norm}G(A,B)|\ll Y^3(\log Y)^{18}.
$$
The quadratic extension defined by this value is the one for $t=A/B$ since the two values differ by a square. Its discriminant ideal divides $(4G(A,B))$ by the quadratic equation of the integral square root. Take
$$
                         Y=c_0 X^{1/3}/(\log X)^6
$$
with a sufficiently small fixed $c_0>0$. All the constructed discriminant norms are at most $X$.

Each chosen value has only a bounded number of rational prime divisors of its norm in $[Y,2Y]$. Make a graph on the remaining rational primes, joining two if one divides the other's chosen norm. Every induced subgraph has at most a constant times its number of vertices in edges, by the bounded outgoing count. Repeatedly retaining a vertex of bounded degree and removing it and its neighbors gives an independent subset of size $\gg Y/\log Y$. On this subset (3) and its conjugate supply a separate odd valuation for every one of the $2N$ square classes and zero valuations of the others there. Since $T/K$ is unramified at these primes, independence persists over $T$. This proves (1). Over $K$ each pair of conjugates gives a biquadratic compositum, and complex conjugation exchanges the two generators. The normal closure over $\mathbf Q$ is therefore dihedral of order eight.

## 3. Independence of the translation groups

All parameters satisfy the one local open condition of the equal division-field theorem. Its individual degree statements over $L_i(E[p])$ persist over $T'$ since the extra degree is a power of two. The same holds after conjugation. Choose one point from each of the $2N$ ordered pairs. Restriction of the corresponding Kummer cocycles to $G_{T'}$ gives homomorphisms onto $E[p]$ with joint image in $E[p]^{2N}$.

Under $\operatorname{Gal}(T'/T)$ each coordinate transforms by the sign of its own quadratic field: the curve point is anti-invariant by the definition through $[R-\iota R]$ and the torsion is fixed over $T$. This also follows by conjugating division points, since changing the preimage adds a torsion point fixed by $G_{T'}$. The signs are all independent. The joint image is consequently stable under changing any one sign, and subtraction and division by two isolate that whole coordinate, by surjectivity. Hence it is the full product. The second point in each pair is obtained at the level of Kummer homomorphisms by applying the chosen nonscalar Cartan element, or its conjugate. Any nonzero linear combination in one pair still surjects on its isolated coordinate. This proves both independence of all $4N$ point classes and the claimed extension degrees.

The lower bound is for fixed exceptional data as $X$ grows. A single exceptional prime could in principle support this many twists, and the distinct twists must not be counted as points on a fixed Mordell–Weil group.
