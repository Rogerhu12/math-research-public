# No nonconstant circular pencil on a smooth sphere, even with an arbitrary flat set

**Proved.** Let $(M,g)$ be a smooth Riemannian two-sphere. Suppose
$$
                    B(t)=A+P\cos t+Q\sin t
$$
with smooth real symmetric two-tensors satisfies the Euclidean Gauss and Codazzi equations on any open interval of $t$. If one of these forms is the second form of a smooth isometric immersion $X$ into three-space, then $P=Q=0$. There is no hypothesis at all on the zeros of the full second form. In particular inserting flat regions or a singular boundary of curvature support cannot yield a smooth isometric motion of a sphere by this prescription.

The argument uses the [real-kernel propagation and constant mean curvature reduction](R940-a-complex-kernel-and-a-bounded-constant-mean-curvature-surface-for-the-spherical-pencil.md), which in turn uses the [definite component calculation](R940-no-circular-pencil-of-second-forms-on-a-sphere-with-no-flat-points.md). The additional step is to handle the possibly very degenerate boundary of a moving region. We construct a sphere for its conformal structure. Only the Hopf differential of the auxiliary surface needs to extend on that sphere. We will not assume a bounded distortion estimate in the original material charts.

## 1. The regular component and its boundary values

Start the time parameter at the given immersion by rotating $P,Q$. Let $\Omega$ be any connected component of the nonempty variation set, seeking a contradiction. By the real-kernel result
$$
              A=0,\qquad B(0)=P,\qquad K=\det_g P<0
                  \quad\text{on }\Omega .
$$
The normal $N$ of $X$ is regular there. With $J$ the quarter-turn for $g$ we have a smooth map $W$ on $M$ with $dW=dX\circ JQ$ and a sign $\epsilon=\pm1$ on this component giving a smooth map
$$
                    Z=N+\epsilon W
$$
on $M$ and an immersion on $\Omega$. On $\Omega$ its normal is $N$ and $(dN)(dZ)^{-1}$ is symmetric positive with trace one. In particular
$$
                |dN(v)|\le |dZ(v)|\quad\text{for every }v.        \tag{1}
$$
The maps $N,Z$ have zero differential on $\partial\Omega$. This gives no lower bound on either derivative approaching that boundary.

We record an elementary null-set fact. For any smooth map $F$ from a surface into Euclidean space the image of $\{dF=0\}$ has zero one-dimensional Hausdorff measure. Indeed in compact coordinate boxes the subset where also $D^2 F=0$ has image covered by $O(r^{-2})$ sets of diameter $O(r^3)$ by Taylor expansion. At each of the remaining points the zero set of a scalar first derivative with nonzero gradient gives a smooth curve containing the nearby critical points of rank zero. On compact parameter intervals of that curve the images of the indicated points are covered by $O(r^{-1})$ sets of diameter $O(r^2)$. A countable cover proves the assertion.

The maps $Z,N$ on $\Omega$ can be continued continuously, each constant on each connected component of $M\setminus\Omega$. For either map $F$ restrict $dF$ to $\Omega$ and put the form zero elsewhere. This form is Lipschitz in compact coordinate boxes since $dF$ is smooth and zero on the boundary. It is weakly closed. Indeed it is closed in the open set and its derivative is zero almost everywhere on the set where the form vanishes, by differentiability and the density theorem. It has a global primitive on the simply connected sphere. For example local primitives follow by mollifying in smaller balls and passing to the limit in the segment integrals, and they continue by path independence. The primitive agrees with $F$ on the connected set $\Omega$ after one constant adjustment, hence also on its boundary.

On $M\setminus\Omega$ all values of this primitive are in $F(\partial\Omega)$. For an interior point take the connected open component of the interior containing it, on which the primitive is constant. Its boundary is in $\partial\Omega$. The assertion now follows by continuity and is immediate for the other points. Thus on each connected component of $M\setminus\Omega$ the image is connected and has zero one-dimensional Hausdorff measure by the preceding fact. It consists of one point. In particular the continuation of $N$ still has unit length. We use $Z,N$ also for these continuations.

## 2. The quotient is a sphere and the local plane projections are branched coverings

Collapse each connected component of $M\setminus\Omega$ to a point, leaving $\Omega$ unchanged. The equivalence relation is closed. Indeed a sequence of the compact connected components has a subsequence converging in Hausdorff distance to a compact connected subset of $M\setminus\Omega$, necessarily in one component. This gives the closed-graph assertion for any limiting pair not already on the diagonal. Each component is nonseparating. If deleting one left an open component disjoint from the connected set $\Omega$, its closure would be a connected subset of $M\setminus\Omega$ meeting the deleted component, a contradiction. By Moore's theorem the quotient $\Sigma$ is a topological sphere. See V. Timorin, [*Moore's theorem*](https://arxiv.org/abs/1001.5140), 2010, Theorem 1.1.

The complement $E$ of the copy of $\Omega$ in $\Sigma$ is compact and totally disconnected. A connected compact subset of it has connected preimage by the compact connected fibers of the quotient map. Indeed a disconnection into two compact sets would give a disconnection by their images since no fiber meets both. Such a subset therefore consists of one point. This proves the assertion by taking closures of connected subsets. In particular $\Omega$ is dense in $\Sigma$. The continuations of $Z,N$ descend to continuous maps on $\Sigma$, with $Z(E)$ and $N(E)$ of zero one-dimensional Hausdorff measure. For $\Omega=M$ these statements just use $E=\varnothing$.

Fix any point $q\in\Sigma$. In a neighborhood use the orthogonal plane projection
$$
                 f=\pi Z,\qquad \pi:\mathbb R^3\to N(q)^\perp .
$$
Take the neighborhood small enough that $N\cdot N(q)>1/2$. On its intersection with $\Omega$, $f$ is a local diffeomorphism with one orientation sign. Indeed $dZ=(I+D)dN$ with $D$ positive definite on the tangent plane, and $N$ is the Gauss map of negative curvature on the connected $\Omega$. Orient the target plane to have positive sign, choosing an orientation of $\Sigma$ once and for all.

The map $f$ is light, meaning its fibers are totally disconnected. Every point of a fiber outside $E$ is isolated in the fiber, and the rest is in the totally disconnected set $E$. It is also open. Here are details since the set $E$ need have no regular boundary. For any $q'$ in the neighborhood take a small closed disk about it contained in the neighborhood. In the compact fiber of $f(q')$ in this disk there is a relatively clopen subset containing $q'$ and disjoint from the disk boundary. One way to see this is to use the equivalence classes of chains with steps below $1/n$. They are clopen, and the nested classes through $q'$ intersect in a connected set, since any separation of the compact intersection would eventually preclude such chains between its two separated parts. The intersection is therefore just $q'$. Take a small open set $V$ about a suitable class with closure inside the disk and boundary missing this fiber. The Brouwer degree on $V$ is constant in a disk about $f(q')$ avoiding $f(\partial V)$. In that target disk there is a value attained in $V\cap\Omega$ outside $\pi Z(E)$, by density, openness on the regular set and the null-set assertion. All its preimages in $V$ are regular of positive sign, and there are finitely many by compactness and the boundary choice. Thus the degree is positive. Every point of the target disk is attained in $V$. This proves openness.

Apply Stoïlow's theorem to this local continuous open light map. See R. Luisto and P. Pankka, [*Stoïlow's theorem revisited*](https://arxiv.org/abs/1701.05726), 2017 preprint, Theorems 1.1–1.3 and Remark 1.4. In a neighborhood of $q$ it is a power map up to homeomorphisms, with a positive local multiplicity $m$. We may take the actual Euclidean target coordinate, identifying the oriented plane with $\mathbb C$, and choose the source coordinate $\zeta$ so that
$$
                        f-f(q)=\zeta^m .                           \tag{2}
$$
Indeed restrict to the component over a sufficiently small round disk about $f(q)$ in the topological power chart. Away from the center the map is the connected $m$-sheeted covering of a punctured disk. Lifting it through the ordinary $m$-th power covering gives the homeomorphism off the center, and the lift extends with value zero at the center. If $m=1$ this is just the projected plane chart. In all cases $\zeta$ is a smooth coordinate on $\Omega$ in this chart, and $E$ has zero one-dimensional Hausdorff measure in the $\zeta$ coordinate. For the latter use (2) and countably many local inverse branches away from zero, then add the single point zero if needed.

## 3. Conformal charts through the collapsed set

In (2), off $E$, the surface $Z$ is locally a graph over $f$ with slope vector $s$ obtained from the horizontal and vertical components of $N$ as
$$
                     s=-\frac{\pi N}{N\cdot N(q)} .
$$
In particular $s$ is continuous on the full coordinate disk and vanishes at its center. In the orthogonal splitting into the plane and $N(q)$ direction we have on the regular set
$$
            dZ=(df,s\cdot df),\qquad
            |dZ|\le 2m|\zeta|^{m-1}.
$$
By (1), $|ds|\le C m|\zeta|^{m-1}$ there. The continuous $s$ is Lipschitz on smaller disks. To see this, translate a segment by arbitrarily small amounts in its normal direction until it avoids $E$. Such translates exist because projection of $E$ on that normal line has measure zero. Use the regular derivative bound along the translates and pass to the limit. Also $|s(\zeta)|\le C|\zeta|^m$ by applying the same estimate on disks of radius $2|\zeta|$.

The induced metric of $Z$ in the regular part of this coordinate disk is
$$
            m^2|\zeta|^{2m-2}\,G,\qquad
            G=L^T(I+s s^T)L ,
$$
where $L$ is rotation by $(m-1)\arg\zeta$. The matrix $G$ extends as a Lipschitz positive definite metric with $G(0)=I$. Indeed $G-I=O(|\zeta|^{2m})$ and derivatives of $L$ cost only $O(1/|\zeta|)$, multiplied in the difference from $I$ by $|s|^2$. This gives the Lipschitz bound by integration off zero or directly by taking differences. The bounds on the eigenvalues are uniform on each smaller disk. This construction divides out the possible branch factor before taking conformal coordinates.

We recall why such a local metric admits orientation-preserving isothermal coordinates which are $C^1$ diffeomorphisms, with bounded derivatives in both directions on smaller disks. Write
$$
              G=\Lambda\,|d\zeta+\nu\,d\bar\zeta|^2 ,
\qquad
 \nu=\frac{G_{11}-G_{22}+2iG_{12}}
          {G_{11}+G_{22}+2\sqrt{\det G}} .
$$
The Lipschitz $\nu$ vanishes at zero. Rescale a small disk to the unit disk and multiply by a smooth cutoff supported there and equal to one near zero. The resulting coefficient is as small as desired in $C^\alpha$, say $\alpha=1/2$. For compactly supported $C^\alpha$ functions on this disk let $\mathcal C$ denote convolution with $1/(\pi\zeta)$ and $\mathcal T=\partial_\zeta\mathcal C$. Then $\partial_{\bar\zeta}\mathcal C h=h$ and $\mathcal T h$ is bounded in $C^\alpha$ on the disk by a constant times the $C^\alpha$ norm of $h$. For the estimate use the principal-value kernel $-1/(\pi\zeta^2)$ and subtract the value at the evaluation point under the integral over a fixed larger disk. The kernel integrates in principal value to zero over a disk containing the evaluation point, by the Cauchy integral of the disk indicator, equal to $\bar\zeta$ up to translation inside. This gives the uniform bound by integrability of $r^{\alpha-2}$ in two dimensions. For two nearby points distance $d$ apart split off the disk of radius $3d$ about the first. The separate local contributions are $O(d^\alpha)$. On its complement the kernel difference is bounded by $Cd/r^3$, giving $O(d^\alpha)$ after multiplication by the Hölder difference from the first point and integration. The constant difference of subtracted values makes zero contribution since both disks contain the second point. The derivative identities follow first for smooth data by the Cauchy kernel formula and then by approximation, or by the same subtracted integrals.

Consequently
$$
             h=\nu(1+\mathcal T h)
$$
is a contraction equation on the compactly supported Hölder functions, for sufficiently small rescaled disk, with the cutoff coefficient understood. The support can be restricted to the fixed closed support of the cutoff. The map $\zeta+\mathcal C h$ has first derivatives uniformly close to those of the identity and solves the isothermal coordinate equation $\partial_{\bar\zeta} w=\nu\partial_\zeta w$ near zero. This proves the assertion. On $\Omega$ these coordinates are ordinary conformal coordinates of $Z$. For example comparison with smooth isothermal coordinates there gives $C^1$ transitions satisfying the ordinary Cauchy–Riemann equations, hence holomorphic.

The charts so obtained give a Riemann surface structure on the **whole topological sphere** $\Sigma$. Indeed the images of $E$ in these charts still have zero one-dimensional Hausdorff measure. The transitions are holomorphic off that set and locally bounded across it. A locally bounded function holomorphic off a relatively closed set of zero one-dimensional Hausdorff measure extends holomorphically. For completeness, on a compact test support cover the bad set by disks of arbitrarily small total radius and insert a cutoff vanishing on those disks. Use the product of individual cutoffs to obtain total $L^1$ gradient bounded by a constant times that sum and area loss tending to zero. Testing the distributional $\bar\partial$ equation and removing the cutoffs gives the assertion by the distributional Cauchy–Riemann lemma. For the coordinate transitions the extensions agree with the given continuous transitions, and the same holds for the inverses.

## 4. Two vanishing differentials

On $\Omega$ the Hopf quadratic differential of $Z$ is holomorphic in this conformal structure because its mean curvature is constant. In a conformal coordinate this follows directly from Codazzi, which makes the $\bar\partial$ of the $(2,0)$ coefficient a multiple of the derivative of the mean curvature. Its coefficient is locally bounded up to $E$. Indeed the second form is bounded in norm by the first form by (1), and in (2) the first form is bounded above in the $\zeta$ coordinate, with a further bounded coordinate change to the true isothermal chart. By the same null-set removal, the differential extends holomorphically over $\Sigma$. It is zero there, since a nonzero holomorphic quadratic differential has zeros of positive order and the square of the canonical line on a sphere has degree $-4$.

Thus on $\Omega$ the trace-one endomorphism $(dN)(dZ)^{-1}$ is $\frac12 I$. We have $\epsilon dW=dN$, or
$$
                       \epsilon JQ=-P .
$$
The trace of $JQ$ vanishes since $Q$ is symmetric. It follows that $P$ is trace-free on $\Omega$. The reasoning applies to **every** connected component of the variation set, with either choice of sign as needed. Outside that set $P=0$, so $P$ is a smooth trace-free Codazzi form on the original Riemannian sphere. Its $(2,0)$ part is therefore holomorphic with respect to the original metric, again by the conformal-coordinate Codazzi equation. The same degree argument gives $P=0$ globally. This contradicts $\det_g P<0$ on any varying component and proves the theorem.
