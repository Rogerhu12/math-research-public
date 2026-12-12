# One exact motion of a positive disk with arbitrary finite Hermite contact at its exterior

**Proved.** The [finite completion](./R940-completing-any-finite-set-of-near-parabolic-collars-by-one-positive-metric.md) extends to all collisions of a fixed number of times. One can prescribe contact of arbitrary finite order in time. There is an exact common-metric cap **for the entire motion**, even in the intervening intervals. Boundary heights agree at every time. The normal derivatives and the remaining exterior data agree through the chosen time jets. The small neighborhood for fixed total order can be taken independently of all time spacings.

Use the disk, $s\ge3$, two mirrors, $\delta$, $\tau=\delta^2$, $h_*$ and boundary norms of the [linear and geometric construction](./R940-simultaneous-positive-disks-with-full-height-and-all-but-finitely-many-normal-data.md). Let $I\Subset(0,\infty)$ be a compact interval. Use its parameter $t$ as the anisotropy coordinate and take
$$
 a(t)=\sqrt{\kappa/t},\qquad
 B(t)=a(t)\operatorname{diag}(1,t),\qquad Q(t,x)=-x^t B(t)x/2
$$
where the superscript on $x$ denotes transpose. Fix $N\ge1$. Give $N$ times $r_1,\ldots,r_N$ in $I$, allowing repetitions. Give a single $h$ near $h_*$ and a $C^N$ family of height and normal derivative traces near those of $Q$ in $C^N$ of the boundary norms. Suppose the boundary quantity $J$ of the linked construction is zero for the data at all times, as is the case with the stated exterior collars. For sufficiently small data changes and small positive $\tau$ there are

* a single $H\in H_0^{s+2}$ giving $g=I_2+\tau(h+H)$,
* a $C^N$ family $w(t)$ close to $Q(t)$ in $H^{s+2}$ with $\Phi=0$ everywhere and the exact given Dirichlet trace, hence a family of exact embedded disks $(Y(t),\delta w(t))$,
* equality of the normal derivative with the given one through order $m-1$ in time at a node of multiplicity $m$.

The correction $H$ and the $C^N$ distance of the heights to the models can be made as small as desired by first specifying the tolerance, then taking the neighborhood and $\tau$ small enough. For actual compatible exterior collars of class $C^N$ in time one can choose the planar placements so the full spatial two-jets match through the same time orders. No size of the neighborhood independent of $N$ is asserted.

## Work at all the nodes with multiplicities

Put $P(T)=\prod_j(T-r_j)$ and $\mathcal A=\mathbb R[T]/(P)$ with $t$ denoting the class of $T$. For a smooth scalar function on $I$, evaluation in $\mathcal A$ means taking the unique polynomial of degree below $N$ with the same derivatives of orders below multiplicity at each distinct root. This is a unital algebra homomorphism by the product rule. It also works for functions with values in the indicated Sobolev spaces, respecting all continuous multilinear operations. Its norm from $C^{N-1}$ to monomial coefficients is bounded in terms of $I,N$ alone. Indeed the Newton coefficients are divided differences, given by integration of the corresponding derivative over a simplex of volume $1/j!$ for order $j$, including coincident nodes. This gives continuous dependence at collisions for given data. The symmetric product definitions and smooth scalar functions of units such as $a(t)$ work as in the direct product of the truncated Taylor algebras at the roots.

Use one real tensor $H$ and an $\mathcal A$-valued height in the previous equations. The map to $\mathcal A$-valued residuals is smooth and defined on an open neighborhood of the model. In fact the metric, inverse and curvature are independent of $t$ and all height operations in $\Phi$ are polynomial. In monomial coordinates even multiplication varies polynomially in the coefficients of $P$. The model residual at $\tau=0$ vanishes. Its derivative is
$$
              M(H,u)=\mathcal R H+a(t)D_t u,\qquad
              D_t=t\partial_{11}+\partial_{22}.
$$
Here and below real scalars in the range multiply the unit $1$ of $\mathcal A$.

## The inverse with repeated factors

Pair with polynomial functions $p(x)$ in the real dual $\mathcal A^*$. The clamped obstructions are
$$
       \partial_{22}p=-t^* \partial_{11}p,\qquad D^2 p(1)=0 ,
$$
where $t^*$ is the transpose of multiplication by $t$, and $p(1)$ is evaluation on the unit. The factor $a(t)$ is invertible and commutes with $D_t$. In degree $2k$ the solutions of the first equation are
$$
       \sum_{j=0}^k(-1)^j {2k\choose 2j}
              x_1^{2k-2j}x_2^{2j}(t^*)^j v,\qquad v\in\mathcal A^* .
$$
This follows by the coefficient recursion and separate parity. For $k>0$ the second equation imposes $v(1)=v(t)=\cdots=v(t^k)=0$. Since $1,\ldots,t^{N-1}$ are a basis, the total obstruction dimension is still $N+(N-1)(N-2)/2$. No separation of roots was used.

There is again a bounded linear inverse on the annihilator of these tests. For clarity, the three ingredients from the linked linear construction work as follows.

1. Remove boundary jets up to order $s-1$ of the source by clamped heights. Multiplication by $a(t)(t\nu_1^2+\nu_2^2)$ is invertible since it is nonzero at all roots. Remove polynomial moments below degree $m=2N+1$ by compactly supported test inputs. The transpose equations are exactly the two displayed equations. Use the supported iterated divergence inverse componentwise on the resulting remainder.
2. To recover a source monomial of degree $m$ with any $\mathcal A$ coefficient, reduce it modulo $t\xi_1^2+\xi_2^2$. The remainder is $b(t)\xi_1^m+c(t)\xi_1^{m-1}\xi_2$. Both coefficients can be realized by a single **real** homogeneous polynomial of degree $m$, using $\xi_1^{m-2j}\xi_2^{2j}$ and $\xi_1^{m-1-2j}\xi_2^{2j+1}$ for $0\le j<N$. The real polynomial is realized by the symbol of $\mathcal R$. The difference is divisible by the monic polynomial in $\xi_2$, and division by $a(t)$ is allowed. This gives the required order $m-2$ operators even when $\mathcal A$ has nilpotents.
3. Identify duals with columns via the fixed coefficient Euclidean inner product. Use for each polynomial test $p$ the boundary normal correction
$$
             E_p=[a(t)(t\nu_1^2+\nu_2^2)]^*p\big|_{\partial D}
$$
where brackets mean the multiplication matrix. Green pairing gives the boundary Gram matrix. Injectivity follows since $p$ with zero boundary solves the homogeneous adjoint Dirichlet problem. In a triangular basis for $t^*$ this follows successively by scalar elliptic uniqueness. Thus these corrections give a split surjection.

## The quadratic directions at every collision

Work as in the [disjoint packet proof](./R940-completing-any-finite-set-of-near-parabolic-collars-by-one-positive-metric.md), with $V$ the orthogonal complement of constant tests in the boundary Gram inner product. For a reflected compactly supported scalar $\psi$ use a real tensor with
$$
 \mathcal R H=-\prod_{j=1}^N D_{r_j}\psi,\qquad
 u=a(t)^{-1} \left(\prod_j D_{r_j}\bigg/D_t\right)\psi .
$$
For example take $H=2\operatorname{diag}(1,r_1)\prod_{j>1}D_{r_j}\psi$. The quotient is a polynomial differential operator over $\mathcal A$. Division by $\xi_2^2+t\xi_1^2$ leaves the remainder $\xi_1^{2N}\prod_j(r_j-t)=0$. Thus these are exact clamped null directions at the model.

Exactly the same Taylor calculation gives quadratic output against $p$ equal to $\int_D p(\det D^2u)$ using algebra multiplication inside the determinant. Let the packet direction be $(1,z)$ for $z\in\mathbb R$. At a selected interior point $x$, after removing the common signed factor $-\prod_j(r_j+z^2)^2$, the tested leading quadratic output is
$$
 f(z)=\beta\!\left(\frac{z^2-t}{(z^2+t)^2}\right)
       -2z\,\gamma\!\left(\frac{1}{(z^2+t)^2}\right),
\quad
 \beta=(a^{-2})^* \partial_{11}p(x),\qquad
 \gamma=(a^{-2})^* \partial_{12}p(x).
$$
The two terms integrate to zero on $\mathbb R$. For the first use the derivative of $z/(z^2+t)$ in the algebra. For the second use oddness. They are integrable since $t$ is a unit with strictly positive spectrum and the decay at infinity holds in every coefficient.

If $f$ vanishes, the even and odd parts vanish separately. The derivative identity and decay give $\beta((z^2+t)^{-1})=0$. Differentiating the corresponding resolvent in $z^2$ and using decay gives $\gamma((z^2+t)^{-1})=0$ as well. Expansion at infinity annihilates the entire monomial basis under both functionals. Hence the Hessian of $p$ vanishes at $x$. For any nonzero $p\in V$ we can choose $x$ in an arbitrary first-quadrant subdisk with nonzero Hessian, so both signs occur.

Now select finitely many such directions by compactness of the test unit sphere, move the centers slightly apart, and use disjoint reflected packets with the same normalization $n^{-(2N-1)}$ as before. All products and limits are in a fixed finite-dimensional algebra. The actual quadratic outputs have zero in the interior of their convex hull. Positive square-root weights give a regular zero, since disjoint supports make the quadratic output exactly diagonal in the packet amplitudes. Applying the rescaled and then the ordinary implicit function theorem as in the linked proof removes the nonconstant correction coordinates.

## Uniformity and the full interval

For completeness, the constants can be eliminated without diagonalizing the boundary corrections. Use $J$ as an $\mathcal A$-valued integral with the power $-3/2$ defined near the unit by its convergent series. It is zero for a solved disk and zero for the prescribed data by evaluating the original identity at the nodes with their jets. It is independent of the chosen lift and interior metric change for fixed traces and metric boundary jets. This follows by using actual smooth time lifts of the algebra entries, for example their representative polynomials, and evaluating the real boundary identity with its time derivatives. It suffices that the lifts are in the required neighborhood near the nodes. At the model the derivative of $J$ in a constant correction $E_p$ paired with any constant test $q$ is precisely the boundary Gram pairing of $p,q$, by Green's identity. This is invertible, so the small remaining constant correction is zero by local uniqueness.

Every step just made at a given $P$ persists on a neighborhood of its roots, including splitting any multiple roots. Indeed monomial multiplication is continuous and the functions $a^{\pm1}$ are smooth there by the divided difference formula for these analytic functions. The test bases can be chosen smoothly from the explicit recursion and coordinate annihilators above. The Gram projections then vary smoothly. Use the fixed complement given by the split inverse at the chosen $P$ for the first implicit solve, and the same packet directions at that $P$ as free variables. The final surjectivity in packet amplitudes at the fixed nonzero small scale persists, which suffices even if these directions cease to be null directions for the perturbed derivative. For $V=0$ only the first implicit solve is needed. Compactness of the ordered root tuples in $I^N$ gives a finite cover and a common positive data radius. We require existence at each list, without any continuous selection among different lists.

Finally, with this one adjusted metric solve the **ordinary** height equation at each real $t$ using its given Dirichlet trace. The homogeneous Dirichlet derivative $a(t)D_t$ at the model has uniformly bounded inverse $H^s\to H^{s+2}$ by elliptic regularity on the disk and compactness. The implicit function theorem near the compact family of quadratics gives a unique nearby solution, $C^N$ in $t$. Evaluating this solution in $\mathcal A$ gives exactly the preceding algebra solution. Indeed the Dirichlet equation there also has an invertible derivative at the model, by the same triangular argument, and both solutions are in its uniqueness neighborhood. The sizes can be chosen uniformly using the finite cover and the divided difference bound. Therefore the actual Neumann discrepancy $e(t)$ has all the required zero jets. In particular
$$
        \|e(t)\|_{H^{s+1/2}}
          \le \frac{\sup_I\|e^{(N)}\|_{H^{s+1/2}}}{N!}
                        \left|\prod_{j=1}^N(t-r_j)\right|.
$$
This is the divided difference formula with $t$ added as one more argument.

As before, the height Hessian matching at the nodes follows from the determinant equation with nonzero tangential entry. The operations preserve all indicated jets. Normalize the planar placements by matching one point and the orthogonal factors of the projected differentials there for all times, using the same orientation. The positive factors at this point agree through the same jets by the metric and height traces. Parallel transport of the planar differentials and integration around the circle then imply the full contact statement. Smallness gives embedded disks and preserves any strict focal margin of the model family.

On a length-$L$ interval the time product is bounded by $2(L/4)^N$ if the nodes are rescaled Chebyshev roots. This controls the boundary discrepancy only with the indicated derivative norm. Nothing proves a fixed admissible data radius or a uniform derivative bound as $N$ increases. Between the chosen nodes the disk itself is exactly isometric, while matching the rest of a closed surface there remains a separate requirement.