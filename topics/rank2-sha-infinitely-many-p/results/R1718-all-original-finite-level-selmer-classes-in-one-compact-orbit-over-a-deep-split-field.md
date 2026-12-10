# R1718 — All original finite-level Selmer classes in one compact orbit over a deep split field

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-all-original-finite-level-selmer-classes-in-one-compact-orbit-over-a-deep-split-field.md)。以下保留全部证明正文。

# All original finite-level Selmer classes in one compact orbit over a deep split field

Use $E:y^2=x^3+225$, $F=\mathbf Q(\sqrt{-11})$, $k=\mathbf F_p$, $S=\operatorname{Sel}_p(E/\mathbf Q)$, $d=\dim S$ even, and $W=S\oplus kT_-=\operatorname{Sel}_p(E/F)$. Suppose $d\ge4$ at a sufficiently large good $p$. Write $K_D=T_p\operatorname{Sel}_{p^\infty}(E/D)$.

For every $b\ge1$ and
$$
       B\ge b+\lfloor\log_p(bd+1)\rfloor
$$
there is a split abelian extension $D/F$ with $G=\operatorname{Gal}(D/F)$ a product of groups of order $p^B$, and **one** compact class $U\in K_D$ of negative reflection sign and norm zero, such that
$$
 \boxed{\quad
   \operatorname{res}_{D/F}\operatorname{Sel}_{p^b}(E/F)
   = \big((\mathbf Z/p^b)[G]\cdot (U\bmod p^b)\big)^G
       \quad\text{in }\operatorname{Sel}_{p^b}(E/D).
       \quad}                                                       \tag{1}
$$
The auxiliary primes can avoid any fixed finite set. This statement includes the negative point line, the full positive divisible group at level $b$, and *all* the finite elementary factors at that level. The original finite quotient therefore maps to zero on passing to the quotient by the maximal divisible subgroup over $D$. There is no assumption on the order of the actual Heegner trace. A compact orbit alone need not be an orbit of points.

## A deep space with a codimension-three bound

Use the [alternating quadratic obstruction](../notes/2026-12-10-the-alternating-quadratic-obstruction-on-every-split-hyperplane-and-its-full-normal-variation.md) on the hyperplane of the row $l$, and the [deep version of the prescriptions](../notes/2026-12-10-simultaneous-primitive-split-traces-at-all-depths-with-one-common-exceptional-set-of-slopes.md). Choose a finite coordinate space $V$ of residual directions liftable to depth $B$ on distinct acyclic split primes such that $l:V\to S^\vee$ is onto. Each coordinate prime is taken with the deep scalar Frobenius prescription. Enlarge $V$ to a finite coordinate space $V'$ of the same type as follows. At each geometric point of $\mathbf P(V)$ with $l\ne0$, the derivative of the alternating form on $\ker l$ in new directions with row zero is onto after adding finitely many fresh primes. The proof with triple commutators works over a finite field of definition of the point, since the fresh primes can still be taken with the higher scalar prescription. As in the [polynomial factorization](../notes/2026-12-10-a-primitive-pfaffian-divides-the-first-actual-split-moment-and-bounds-the-original-residual-dimension.md), this is an open condition in a chart obtained by normalizing one entry of $l$. Quasi-compactness supplies finitely many primes working at all those points. Use the combined space for $V'$.

Put $r=d-1$ and $P$ the positive Pfaffian vector of degree $r$ on $V'$, formed by the row and the alternating quadratic block. We claim
$$
                   \operatorname{ht}(P_1,\ldots,P_d)\ge3 .           \tag{2}
$$
In fact around every point of $\mathbf P(V)$ with $l\ne0$ the common zero locus in $\mathbf P(V')$ has codimension at least three if present. The map to alternating forms on the hyperplane is smooth there. The target rank-drop condition requires a radical of dimension at least three in odd dimension $d-1$, of codimension at least three by choosing the three-plane and then a form on the quotient. Any projective component of codimension at most two in $\mathbf P(V')$ would meet $\mathbf P(V)$ in dimension at least $\dim\mathbf P(V)-2$ by the projective dimension theorem. This intersection cannot be contained in $l=0$ on $\mathbf P(V)$, which has codimension $d$ or is empty. This contradiction proves (2), since the affine vertex also has codimension at least four. The proof persists on enlarging by further directions, by the same intersection argument. Take $D$ to be the combined depth-$B$ field of $V'$. Independence follows from the separate tame inertia coordinates. Here $d<p$ is unnecessary. Only the linear and quadratic terms use interpolation on rational characters, and the formal Pfaffian identities apply in all degrees. The depth inequality gives $p^B>bd$, so that the graded terms used below are available.

## Two syzygies and their precision

Let $L=k[X_1,\ldots,X_m]$, $m=\dim V'$, where $X_i$ are the linear augmentation coordinates. Use the [integral alternating matrix presentation](../notes/2026-12-10-a-compact-pfaffian-class-with-the-full-residual-vector-on-every-split-abelian-p-extension.md) at coefficient precision $s\ge b$. Write $\mathcal A$ for an alternating lift to $\mathbf Z_p[[X_1,\ldots,X_m]]$, with even positive block and odd last column in the parameters $X_i=(\sigma_i-\sigma_i^{-1})/2$. Write $f$ for its signed vector of submaximal Pfaffians. Give the indices weights $w_i=1$ for the first $d$ and $w_{d+1}=0$. In the residual matrix let $A_0$ consist of the homogeneous entries of degrees $w_i+w_j$. All earlier degrees vanish, and the first $d$ entries of its signed Pfaffian vector $f_0$ give $P$ up to an invertible basis change and a common scalar. In particular the ideal of $f_0$ has height at least three. The degrees of its entries are $d-w_i$.

We use the two identities over $L$
$$
                 \ker A_0=L f_0,\qquad
                 \ker(f_0^{\rm t})=\operatorname{im} A_0.            \tag{3}
$$
For the first, the kernel over the fraction field is the Pfaffian line and the entries have no common prime divisor, so unique factorization gives the assertion. For the second, the quotient of the left kernel by the right image is supported on the Pfaffian zero set, since where one submaximal Pfaffian is a unit its even submatrix is invertible and solves the equations. If this quotient is nonzero, localize at a minimal prime of its support. It then gives a nonzero finite-length submodule of the localized cokernel of $A_0$. But the cokernel has a free resolution of length at most two by the first identity. Over this regular local ring of dimension at least three it has no nonzero socle. Indeed the Koszul resolution on a regular system of parameters shows that the Ext groups from the residue field into a free module vanish below the dimension. Shifting twice with the free resolution gives the assertion for Hom into the cokernel. This proves (3).

Let $\mathfrak m=(X_1,\ldots,X_m)$ and $K>bd$. For any row relation to precision $K$ we have
$$
  f^{\rm t}\lambda=0\bmod(p^b,\mathfrak m^K)
   \quad\Longrightarrow\quad
   \lambda\in\operatorname{im}\mathcal A+
              (p^b,\mathfrak m^{K-bd})^{d+1},                       \tag{4}
$$
where the last term denotes vectors with entries in the indicated ideal. First reduce modulo $p$. Give $\lambda$ order $\min_i(\operatorname{ord}\lambda_i-w_i)$ in total degree. At order $j<K-d$ its homogeneous vector, with entries of degrees $j+w_i$, is a relation on $f_0$ by comparison in degree $d+j$. By (3) this vector is $A_0 t$ with entries of $t$ in degrees $j-w_i$, by taking homogeneous parts. Negative degrees mean zero. Subtract $\mathcal A t$ to raise the order. Repeating gives a remainder in $\mathfrak m^{K-d}$ modulo $p$. Lift the multiplier integrally and write the remainder as $p\lambda'+h$, $h\in\mathfrak m^{K-d}$. The identity $f^{\rm t}\mathcal A=0$ and coefficient comparison give a relation for $\lambda'$ at precision $(p^{b-1},\mathfrak m^{K-d})$. This proves (4) by induction.

For later use the other direction has the estimate, for $K>2b$,
$$
  \mathcal A x=0\bmod(p^b,\mathfrak m^K)
  \quad\Longrightarrow\quad
  x\in f\,\mathbf Z_p[[X_1,\ldots,X_m]]
                 +(p^b,\mathfrak m^{K-2b})^{d+1}.                   \tag{5}
$$
Use order $\min_i(\operatorname{ord}x_i+w_i)$, so at order $j<K-1$ comparison in degrees $j+w_i$ gives the first kernel of (3). The homogeneous multiplier has degree $j-d$. In order at least $K-1$ all coordinates lie in $\mathfrak m^{K-2}$. The same induction using $\mathcal A f=0$ proves (5).

## From syzygies to the full fixed module

Put $K=bd+1$. As in the [integral moment proof](../notes/2026-12-10-the-first-integral-split-moment-and-the-divisible-original-selmer-module-at-arbitrary-precision.md), the depth hypothesis makes all finite group relations vanish modulo $(p^b,\mathfrak m^K)$ by the binomial valuation bound. In $R=(\mathbf Z/p^b)[G]$ the image of $f$ is the parameter of an ordinary Selmer class. If $\lambda\in R^{d+1}$ satisfies $\lambda^{\rm t} f=0$ in $R$, then (4) gives
$$
                     \lambda(0)\in\operatorname{im}\mathcal A(0)
                             \quad\bmod p^b .                       \tag{6}
$$
Here evaluation at zero means augmentation. No lift of a relation to an exact relation over the formal ring is assumed.

Write $N=\sum_{g\in G}g$. For any $y\in\ker\mathcal A(0)$ over $\mathbf Z/p^b$, (6) gives $\lambda^{\rm t} N y=0$ by alternation. The pairing on $R^{d+1}$ obtained by taking the identity coefficient of the ordinary dot product and dividing by $p^b$ in $\mathbf Q/\mathbf Z$ is perfect. The annihilator of $Rf$ for this pairing is exactly the set of all such $\lambda$, by testing every group translate. Double annihilation gives $N y\in Rf$. Conversely the fixed space of $R^{d+1}$ is exactly $N(\mathbf Z/p^b)^{d+1}$, and $Ny$ lies in the matrix kernel exactly for $y\in\ker\mathcal A(0)$. In the induced graph this vector is the restriction of the original Selmer class of parameter $y$. Indeed the map of coefficients for restriction inserts the group norm, and at the split auxiliary localizations it repeats the same finite coordinates at every prime. This proves (1) at every precision $s\ge b$ for the reduction of the Pfaffian class of precision $s$.

Finally the norm-zero and sign properties hold integrally at each precision in the finite presentation. The orbit property (1) is a property of the reduction to precision $b$ in actual cohomology, independent of the auxiliary set. There are compatible reductions along arbitrarily long finite towers of precisions by the construction for each $s$. Finiteness at each level gives an infinite path and hence one compact $U$ satisfying (1). Every element of this orbit is in the $p^b$-torsion of the divisible Selmer subgroup over $D$. Projection to the usual primary and passage to the reduced quotient proves the assertion on finite factors.
