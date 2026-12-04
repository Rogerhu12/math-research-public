# Restoring the original curved rim while preserving a strict normal tube on the annulus

Let $Y$ be a smooth embedded annulus on $[0,L]\times S^1$. Suppose every two distinct labels satisfy
$$
 2\rho\,|N_Y(x)\cdot(Y(y)-Y(x))|\ \le\ |Y(y)-Y(x)|^2
 \tag{1}
$$
for a constant $\rho>r>0$. This holds, for example, on any subannulus of the [smooth globally supported body](R938-the-convex-hull-of-two-families-of-inner-ball-centers-builds-a-whole-spatial-cap-with-its-registered-open-rims.md) when its radius tensor is at least $\rho I$. At a rim of $Y$, prescribe a smooth surface collar $\Gamma(t,u)$ defined on a sufficiently short **inward** parameter interval, with the same position and first differential as $Y$ on the boundary circle. Suppose both principal curvatures of $\Gamma$ on that circle have absolute value strictly less than $1/r$. Principal curvatures and normals here use the actual Euclidean space, including where the hard collar has negative Gauss curvature.

There is an embedded annulus equal to $\Gamma$ on an open collar of the rim and equal to $Y$ outside an arbitrarily thin neighborhood. It satisfies (1) for some radius strictly larger than $r$, for all ordered pairs on the entire resulting annulus. The same construction works at two disjoint ends. Its closed surface-normal fibers of lengths $\pm r$ are injective. For a larger carrier, the pairs from its other retained pieces to the new annulus are further conditions.

## Two moments remove both boundary errors

Use a coordinate $t$ increasing into the annulus from the given rim, and put $E=\Gamma-Y$. On the rim $E=E_t=0$ as functions of angle. Choose a small $d>0$. Let $0\le\chi\le1$ be smooth, equal to one on $[0,1]$ and supported in $[0,2]$ on the positive axis. Choose two fixed nonnegative smooth functions $\psi_1,\psi_2$ supported in disjoint intervals inside $(1/3,1)$, each with a positive integral. For $0\le t\le d$, set
$$
 J_{tt}=\chi(t/d^2)E_{tt}(t,u)
       +c_1(u)\psi_1(t/d)+c_2(u)\psi_2(t/d),\qquad
 J(0,u)=J_t(0,u)=0 .
$$
For each angle impose $\int_0^d J_{tt}\,dt=\int_0^d tJ_{tt}\,dt=0$. After dividing the first equation by $d$ and the second by $d^2$, the matrix on $(c_1,c_2)$ is independent of $d$. Its columns consist of the mass and the first moment of each bump. It is invertible because the two centroids differ. The right sides after division have sizes $O(d)$ and $O(d^2)$, including two angular derivatives. Consequently $c_i=O(d)$ in $C^2(S^1)$. These estimates use bounded angular derivatives through order two of the supplied transverse acceleration on an inward collar.

The moment equations give $J(d,u)=J_t(d,u)=0$, and the acceleration vanishes near $d$. Extend $J$ by zero beyond $d$. On $0\le t\le d^2$ one has $J=E$, so $Z=Y+J$ agrees there with the entire prescribed position. Moreover $J_t$ and its first two angular derivatives are $O(d^2)$ and $J$ and its first two angular derivatives are $O(d^3)$. The complete differential stays uniformly regular. All second derivatives of $Z$ are bounded independently of $d$.

On the shrinking collar, the first fundamental forms of $Y$, $\Gamma$ and $Z$ differ from the common rim form by $O(d)$. Their normals agree there up to $O(d)$. Since their angular and mixed second derivatives match on the rim, in rim coordinates the second form of $Z$ is
$$
 (1-\chi(t/d^2))\,II_Y(0,u)+\chi(t/d^2)\,II_\Gamma(0,u)+O(d).
$$
The bounds $-B I_g\preceq II\preceq B I_g$ form a convex interval for a common first form $I_g$. By compactness, (1) and the strict bound on the prescribed rim, there is $B<1/r$ such that $\|S_Z\|\le B$ on the whole annulus for every sufficiently small $d$. The construction preserves both signs of the curvature bound even at the points where Gaussian curvature changes sign.

## The separation of all ordered pairs survives

Choose $r<r'<\min(\rho,1/B)$. For two nearby labels write $y=x+v$ in a lifted angular coordinate. The straight parameter segment stays in the closed annulus. The first differential, the metric and the normal of $Z$ have uniform Lipschitz constants, and the first differential has a uniform lower singular value. Taylor integration first gives $|Z(y)-Z(x)|^2=|DZ(x)v|^2+O(|v|^3)$. At a point on this segment the product of the local unit normal with $D^2 Z[v,v]$ has absolute value at most $B\,|DZ\,v|^2$. Replacing that normal by $N_Z(x)$ costs at most $O(|v|^3)$ because $D^2 Z$ is uniformly bounded. Integration gives
$$
 |Z(y)-Z(x)|^2-2r'|N_Z(x)\cdot(Z(y)-Z(x))|
 \ \ge\ (1-r'B)|DZ(x)v|^2-O(|v|^3).
$$
The error constant is independent of $d$. This is strictly positive on a fixed neighborhood of the diagonal with the diagonal itself removed. On its complement the old chords have a positive minimum length by compactness and injectivity. The old gap at $r'$ is at least $(1-r'/\rho)|Y(y)-Y(x)|^2$, so $C^1$ convergence of $Z$ to $Y$ preserves it. Together these inequalities establish (1) for $Z$ at $r'$. If $x+\delta N$ denotes a point on a normal fiber of the new surface based at $x$, every other surface point is farther from it than its base is, for $|\delta|\le r$; this follows by expanding the squared distances in (1). Two such fibers therefore cannot coincide.

The strict radius margin pertains to the actual auxiliary surface and the hard rim has to satisfy the true curvature budget. The [incompatible pair of wide hard circles](../notes/2026-12-04-47323866522-the-upper-hard-wide-support-plane-cuts-through-the-registered-lower-rim.md) fails the support hypothesis at every radius in its fixed horizontal pose. This lemma supports changing that geometry. It supplies neither an isometric deformation for a preselected reference nor an estimate on the normal balls from distant retained pieces outside the annulus.