# R2357. Nonnegative physical wave loads on complete saddle bands and at convex projected ends

**Proved, with geometric hypotheses.** For a closed $C^2$ immersed surface consider the cone consisting of all physical metric variations $L_FV$ plus finite sums of the two local saddle covector squares with smooth compactly supported *nonnegative* coefficients. One may use squares of smooth amplitudes. A finite Radon measure polar to this cone vanishes on every complete saddle height band
$$
 \{p:F(p)\cdot e\in I\}\subset\{K<0\},
$$
where $e$ is a fixed ambient direction and $I$ an open interval. The interval need not contain a regular value exclusively. Neither transversality of the height to the asymptotic lines nor a pointwise curvature lower bound is required. In particular:

1. If such bands, with possibly different directions, cover $\{K<0\}$ and the nonnegative-curvature set satisfies the weakly elliptic projected disk hypotheses of [R2353](R2353-uniform-density-of-physical-variations-and-signed-waves-across-weakly-elliptic-graph-disks.md), the cone is dense in **all** continuous symmetric two-tensors for the uniform spectral norm.
2. It also suffices if removing the union of the complete bands leaves finitely many pairwise disjoint compact end sets $K_j$, each contained in its own disjoint, larger, single-plane graph chart. In each chart assume the projected nonnegative-curvature region is a compact convex disk $D_j$ in its interior and satisfies the same weak ellipticity hypotheses. The rest of the chart has negative curvature. Under these assumptions the cone is again uniformly dense. In particular a single complete waist band can suffice even if it leaves saddle portions on both ends.

### The polar inequalities on a saddle piece

Let $\sigma$ be a continuous functional nonpositive on the cone, represented by a symmetric tensor-valued finite Radon measure in local coordinates. Since physical position variations occur with both signs, $\sigma$ annihilates them. The normal tests give $B:\sigma=0$ for the second form. With respect to the total variation measure write $S$ for its density in an orthonormal frame. At a saddle point write $B=\operatorname{diag}(-a,b)$, $a,b>0$. Thus $S_{22}=aS_{11}/b$. Testing localized nonnegative wave amplitudes on both asymptotic lines yields
$$
 2aS_{11}\ \pm 2\sqrt{ab}\,S_{12}\le0 .
$$
Indeed the unit covectors of [R2349](R2349-a-short-fixed-input-movie-and-the-positive-two-wave-decomposition-on-its-saddle-patches.md) are $(\sqrt a,\pm\sqrt b)/\sqrt{a+b}$. Squares of smooth scalar tests detect the sign of a Radon measure by local uniform approximation of the square roots of nonnegative continuous tests. The displayed inequalities give $S_{11}\le0$ and $S_{12}^2\le S_{11}S_{22}$. Hence $S$ is negative semidefinite almost everywhere for the total variation measure on the open saddle set. This statement also applies to measures on curves or sets of zero area.

### Two physical tests on an entire height band

Put $z=F\cdot e$. For any nonnegative smooth $\theta$ compactly supported in $I$ take a primitive $\chi'=\theta$. The globally defined field $V=\chi(z)e$ gives $L_FV=2\theta(z)\,dz^{\otimes2}$. Equilibrium and the preceding sign imply $S(dz,dz)=0$ almost everywhere on $\{z\in I\}$, by covering $I$ with supports on which the tests are positive. A semidefinite matrix with zero quadratic value kills that covector. Thus $S(dz,\cdot)=0$ on the entire band.

Next take $V=\psi(z)F$ with $\psi\ge0$ smooth and compactly supported in $I$. Its metric variation is
$$
 L_F V=2\psi(z)\,g+2\psi'(z)\operatorname{sym}\bigl(dz\otimes\langle F,dF\rangle\bigr).
$$
The second term pairs to zero, so the integral of $\psi(z)\operatorname{tr}_g S$ is zero. This nonpositive trace must vanish on the band. A semidefinite matrix of zero trace is zero. All fields used here are admissible by spatial $C^1$ approximation. The first variation permits different rigid translations on the two sides of the band. Countably many bands suffice to cover any union of open bands on the second-countable material surface.

In the first case the support of $\sigma$ now lies in the graph disks. The graph-equilibrium and compact Airy-potential proof of R2353 requires only this support, the full physical equilibrium, and definiteness almost everywhere in each disk. It proves that the remaining measure, including its boundary part, vanishes.

### A complete band with projected convex end regions

After the band tests the measure in a given end chart is supported in a compact $K_j$ in that chart. Write $(x,y,z(x,y))$ for its position and let $D$ be the compact convex projection specified above. On the horizontal plane define
$$
 h_D(n)=\max_{x\in D} n\cdot x,\qquad
 \Phi(x)=\int_{S^1} k(n\cdot x-h_D(n))\,dn .
$$
Here $k$ is smooth, is zero for $s\le0$, and has $k''(s)>0$ for $s>0$; one may integrate $e^{-1/s}$ twice on the positive half-line with zero initial data. Differentiation under this integral on compact sets is valid because $h_D$ is continuous and $k$ smooth. Its Hessian vanishes on $D$. At any $x\notin D$, strict separation gives an open arc of directions with $n\cdot x>h_D(n)$. The integral of $k'' n^{\otimes2}$ over those directions is positive definite.

Use the physical horizontal field $V=(\nabla\Phi,0)$ in this graph chart, multiplied by a cutoff equal to one on a neighborhood of $K_j$ and supported in the chart. Its metric variation on the measure support is $2D^2\Phi$. It vanishes on $D$; on its exterior $S$ is negative semidefinite while $D^2\Phi$ is positive definite. The zero equilibrium pairing forces $\sigma$ to vanish off $D$ in this chart. The argument on all ends leaves only the weakly elliptic disks, to which R2353 applies as above.

In either case there is no nonzero polar. Hahn–Banach separation of closed convex cones proves the density assertion. As in R2353, for a continuous compact movie satisfying the hypotheses in every section one can propagate a chosen finite approximant off each time and then combine by a nonnegative time partition of unity. Square roots of the nonnegative time weights multiply the amplitudes and are continuous in time. A zero target at the initial section can keep zero initial variation.

These are uniform density statements for the linear physical variation and nonnegative leading wave tensors. They impose verifiable geometric conditions on a proposed actual surface. They do not give a frequency, physical $C^2$ cost or a tube estimate. For finite wave positions those costs remain subject to [R2238](R2238-two-interacting-asymptotic-waves-with-a-pointwise-gram-identity.md) and [R2242](R2242-a-finite-scale-metric-and-curvature-test-for-double-waves.md).
