# Uniform geometric monodromy for moving covers with boundedly many branch values

Use the balanced three signed theta ratios $R_i$ as modular functions in [the fixed-cover theorem](R2119-all-fixed-covers-admitting-lifts-of-a-raw-pair-on-the-elliptic-torsion-tower.md), with all their markings. Let $(a_1,a_2,a_3)$ be fixed integers of sum zero, not all zero, and put
$$
             t_a=\prod_i R_i^{a_i},\qquad g=\gcd_i |a_i| .
$$

**Theorem (proved).** Fix $B$. For all sufficiently large $p$ any connected finite cover of the complex projective line with at most $B$ geometric branch values admitting a lift of $t_a$ at any full elliptic torsion level is a power map of degree dividing $16g$, up to isomorphism over its target. The degree of the proposed cover is unrestricted, and its branch values can move with $p$. Conversely all these power maps work.

For the compatible sixteenth root of $t_a$ the degree bound becomes divisibility by $g$. In particular, when $g=1$, pullback by this root preserves the entire group of **every** Galois cover with at most $B$ branch values, over the union of elliptic torsion levels. This is a geometric result. The bound on the branch count does not give an arithmetic assertion about arbitrary moving covers.

## 1. A disk containing all the prescribed values

We first prove the following property along any sequence of balanced profiles with $p\to\infty$. Order the marks as in [the Poisson calculation](R2119-no-shifted-pair-power-on-any-elliptic-torsion-level-by-two-poisson-limits.md), using any one permutation. Write $X_p$ for the analytic theta quotient with $X_p^{16}=R_2/R_1$ there, and $Z_p$ for the analogous quotient with $Z_p^{16}=R_3/R_1$. For any fixed rational $c$ the local function
$$
                     U_p=X_p\exp(c\log Z_p)
$$
can be used on the charts below with $\log$ near one. Given any bounded number of moving points on the sphere, after passage to a subsequence there is a holomorphic right inverse of $U_p$ on a simply connected open disk containing them all, taking values in the upper half-plane of the marked source. Here maps to the sphere are understood in the meromorphic sense.

Pass to limits of the prescribed points, including infinity if necessary, and to the subsequence and parameters $\alpha,\Lambda,k_*,z_0$ of the Poisson calculation. By §§1–2 of that calculation and §1 of the fixed-cover theorem, for any fixed $b>0$ we can approximate
$$
           g_b(\xi)=F_b(\xi)/F_b(-\xi),\qquad
 F_b(\xi)=\sum_{x,Y}\exp\left(-\pi b(h^2+\Lambda x^2)
              +2\pi i z_0(Y+k_*x)+2\pi i\xi h\right),
 \qquad h=Y-\alpha x
$$
in spherical metric on fixed compact sets where the two functions have no common zero. Indeed first take $N$ sufficiently large through multiples of $f$, $m$ nearest to $\Lambda N b^2$, then $p$ sufficiently large. In the same charts $Z_p\to1$ holomorphically at fixed $b,N,m$ as $p\to\infty$: the half-integral vertical shift multiplies the integer Poisson frequencies by $(-1)^u$, leaving the same limit $H_0$ since only $u=0$ survives. This is also the calculation preceding (3) of [the separate collision proof](R2119-separate-simple-collisions-of-all-three-cyclic-ratios-on-the-elliptic-tower.md), before taking sixteenth powers. The $H_0$ limit is nonzero near $ib$. Thus this approximation applies to $U_p$ itself on a common neighborhood of any of the compact sets used below. The analytic source coordinate is affine in $\xi$ with nonzero derivative.

Put $\theta=2\pi z_0\in(-\pi,\pi)\setminus\{0\}$ and $\zeta=e^{-2i\theta}$. For all sufficiently large fixed $b$ the segment $i[0,b]$ is carried injectively and without ramification to the arc
$$
                   I=\{e^{-2it\theta}:0\le t\le1\}.
$$
To verify this, put $q=e^{-\pi b}$ and $v=q e^{2\pi y}$ for $0\le y\le b/2$. Uniformly on this segment, also with one $y$-derivative,
$$
             F_b(iy)=1+v e^{-i\theta}+(q^2/v)e^{i\theta}+O(q^2).
$$
Indeed the terms at $x=0$ and $Y=0,\pm1$ give the indicated sum, the other integers have the bound by $Y^2-|Y|\ge2$ and the transverse terms have the bound by $\Lambda\ge625f$ after square completion. Moreover $F_b(-iy)=\overline{F_b(iy)}$. The imaginary part of $F_b(iy)'_y\overline{F_b(iy)}$ is
$$
                -2\pi\sin\theta\,(v+q^2/v)+O(q^2),
$$
of strict constant sign. The path is a uniformly small perturbation of the nonzero segment $1+v e^{-i\theta}$, so its continuous argument starts at zero and ends at $-\theta/2+o(1)$. The exact identity $g_b(i(b-y))=\zeta/g_b(iy)$ by the translation law forces the midpoint value to be $e^{-i\theta}$, and gives the other half with the same strict orientation. The total change of argument of $g_b$ is $-2\theta$ of absolute size below $2\pi$. This proves the arc assertion including its endpoints.

Connect all limiting points outside $I$ to the midpoint $e^{-i\theta}$ by an embedded finite tree meeting $I$ only at that midpoint. Such a tree can be drawn in the complement of the arc with one short transverse segment to the midpoint. It avoids the two endpoints $1,\zeta$. The exponential limit
$$
                  G(u)=\frac{1+e^{-2\pi i(z_0+u)}}{1+e^{2\pi i(z_0-u)}}
$$
has a univalent inverse on a simply connected neighborhood of this tree avoiding the endpoints, taking the midpoint to $0$, by a logarithm of the inverse Möbius transformation. The convergence of $g_b(ib/2+u)$ to $G(u)$ as $b\to\infty$ from the fixed-cover theorem supplies an inverse on a slightly smaller neighborhood for sufficiently large fixed $b$. It takes the midpoint to $ib/2$ in the $\xi$-coordinate by the exact midpoint identity. This branch and the inverse along the arc agree near their meeting point by local uniqueness. Thus there is an inverse over a neighborhood of the union, choosing the two neighborhoods narrow enough that their intersection lies in the common branch chart and is connected.

For precision, an injective holomorphic map on a compact arc with nonzero derivative there is injective on a neighborhood by compactness and the local inverse theorem. Inverses over neighborhoods of compact trees persist on smaller neighborhoods under locally uniform spherical approximation: use finitely many local coordinate disks about the inverse image with nonzero derivative, apply Rouché for the nearby values and join the unique nearby inverses on overlaps. Equivalently shrink the original univalent chart to a relatively compact neighborhood of the inverse image, on whose closure injectivity and nonzero derivative persist by compactness and derivative convergence in local charts. In the central limit the approximating numerator and denominator have no common zero on the chart since the two limiting exponential expressions have none. Along the arc the expansion and translation law give the same property. These arguments apply also to a chart about infinity in the target.

The union is still a finite tree. A small disk neighborhood contains all limiting points and eventually all moving points. Now fix $b$ and apply the preceding inverse stability to the approximations by $U_p$, first choosing $N,m$ and then $p$. This proves the right-inverse assertion.

## 2. Pulling back through a power

Suppose the theorem fails along an unbounded sequence, with covers $\pi_p:C_p\to\mathbf P^1$. Choose any nonzero exponent as $a_2$ by permuting the markings, possible by the independent frame choice of §1 of the Poisson calculation. On the local charts take $c=a_3/a_2$. We have
$$
                            t_a=U_p^{16a_2}.
$$
Pull back $\pi_p$ by $s\mapsto s^{16a_2}$, normalizing all components, and include in the prescribed set all inverse images of its original branch values together with $0,\infty$. There are at most $16|a_2|B+2$ points. A purported lift on a full torsion level pulls back to the upper half-plane. Composing with the disk section of §1 supplies a lift of $s^{16a_2}$ on a disk containing the entire prescribed set. Away from those points it gives a section of the unramified pullback.

The fundamental group of the punctured disk surjects onto that of the punctured sphere, by the usual loops about the punctures. Therefore the monodromy of the whole pullback has a fixed sheet, hence a degree-one component after normalization. It follows that $\pi_p$ is an intermediate cover of the cyclic power map of degree $16|a_2|$. The test applies to every nonzero exponent, so its degree divides $16g$. To see simultaneity, pass first to a subsequence with one fixed index violating the required divisibility or power condition.

For the compatible sixteenth root use $U_p^{a_2}$ in the same proof. A constant sixteenth-root phase can be handled by including all rotations of the branch set by $\mu_{16}$ in the test before taking inverse images, so the chart choice has no effect. Conversely $t_a$ is the $(16g)$-th power of $\prod_{i\ne j}X_{ij}^{a_i/g}$ for any fixed reference label $j$, by the compatible quotient identity. Its compatible sixteenth root is likewise a $g$-th power over complex constants. Finally a proper image in the pullback of a Galois cover gives a lift through a nontrivial subgroup quotient, with no extra branch values, already at some finite level. This proves the group assertion.
