# Signed affine position changes with a global diameter bound

Let \(X\colon S^2\to\mathbb R^3\) be a \(C^2\) position map and let a single ball \(B(O,L)\), \(L>0\), contain its entire image. A continuous enclosure, or the construction of the position itself, can supply this hypothesis. Write \(x=(X-O)/L\), \(h=1-|x|^2\), \(q=\sqrt h\). Assume \(h\ge h_*>0\) on the whole material sphere. Define
\[
 E(x)=q\left(I-\frac{xx^T}{1+q}\right),\qquad
 Y=O+L\,[x+E(x)c].
 \tag{1}
\]
Here \(c\) is a dimensionless Cartesian vector field on the material sphere. The matrix in (1) always uses the original \(X\) throughout one simultaneous change. In particular \(Y\) and its six Cartesian position derivatives through order two are affine in the coefficients of \(c\) if \(c\) is linear in those coefficients. No inverse of a small radial eigenvalue is required to evaluate these derivatives.

## Exact domain and uniform room

One has \(Ex=hx\), and direct multiplication gives \(E^2=h(I-xx^T)\). Both identities include \(x=0\), where \(E=I\). Consequently
\[
 1-|x+Ec|^2=h\big[(1-x\cdot c)^2-|c|^2\big].
 \tag{2}
\]
The exact open admissible set at each material point is
\[
                  |c|+x\cdot c<1 .
 \tag{3}
\]
Indeed the factor \(1-x\cdot c+|c|\) is at least 1 since \(|x|<1\). Condition (3) is convex in the full coefficient vector for a linear field \(c\); retaining both signs of each coordinate is allowed.

If \(\|c\|_\infty\le\eta<1/2\) on the whole sphere, (2) gives the uniform estimate
\[
 1-|x+Ec|^2\ \ge\
 h\big[(1-|x|\eta)^2-\eta^2\big]\ \ge\ (1-2\eta)h.
 \tag{4}
\]
The first inequality follows from \(1-x\cdot c\ge1-|x|\eta>0\); the second follows from \(|x|\le1\). The same bound holds on the complete real segment from \(0\) to \(c\). Thus \(\operatorname{diam}Y(S^2)\le 2L\sqrt{1-(1-2\eta)h_*}<2L\). A subsequent change based on the new whole map may reuse this \(L\), with the positive lower bound in (4) as its new input. A finite sequence uses the product of the factors \(1-2\eta_j\). This supplies a whole-image upper bound even when an active support or diameter pair moves between sampling sites. A concrete way to bound the amplitude is to express \(c\) as a nonnegative partition-of-unity combination of fields with known pointwise norm bounds and control the convex combination at every coefficient. Such a bound must also cover polar charts and any special endpoint lifts used in that representation.

## Cartesian jets, protected regions and symmetry

In any regular material coordinates, set \(E_i=\partial_i(E(x))\), \(E_{ij}=\partial_i\partial_j(E(x))\). The actual derivatives of (1) are
\[
 \begin{split}
 Y_i&=X_i+L(E_i c+E c_i),\\
 Y_{ij}&=X_{ij}+L(E_{ij}c+E_i c_j+E_j c_i+E c_{ij}).
 \end{split} \tag{5}
\]
All coefficients here are \(C^0\) at the regularity stated. They can be computed by differentiating (1), where \(1+q\ge1\); derivatives of \(q\) use the known positive room \(h_*\). A physical data array of six jets for an independent prescribed shape operator would not give (5). The six inputs on each side are those of a single \(C^2\) map.

A field equal to zero on a protected open material region preserves the whole position there. For gluing at its boundary, zero traces for \(c\) and all its derivatives through order two give the original position two-jet. The same statement holds across two material charts by the chain rule. At a pole the quantities are differentiated in a regular Cartesian chart of the material disk; a nonconstant angular coefficient without the required radial vanishing does not define such a field. In particular a field supported outside a polar collar and a constant vertical Cartesian field on an open polar collar are both admissible local building blocks.

Suppose a material symmetry \(s\) acts on the reference by \(X(sv)-O=R_s(X(v)-O)\), for an orthogonal \(R_s\). Then \(E(R_sx)=R_s E(x)R_s^T\). The condition \(c(sv)=R_s c(v)\) preserves the same symmetry for \(Y\). It handles both material mirrors, their half-turn, and the reflection joining the lower cap. If a field is defined initially on a fundamental domain, its extension must be \(C^2\) at the fixed arcs and poles. One can equivalently enforce this condition by averaging a global \(C^2\) field over the finite symmetry group with the indicated Cartesian action. The averaging preserves a uniform norm bound. The upper/lower reflection on a retained waist is compatible with the protected zero field.

## Coverage of directions and finite geometric checks

The eigenvalues of \(E\) on the radial line and its orthogonal plane are \(h\) and \(q\), respectively. In particular \(E^{-1}=q^{-1} I+xx^T/[h(1+q)]\), with the same formula at \(x=0\). For every equivariant \(C^2\) physical variation \(V\), the field \(c_0=E^{-1}V/L\) is \(C^2\), has the same symmetries, and has zero jets through order two on any clamp where \(V\) does. The family from (1) with \(c=\tau c_0\) is exactly \(X+\tau V\). Some open interval about \(\tau=0\) satisfies (4) by compactness. In fact any equivariant \(C^2\) map with image inside the same open ball can be written in (1), using \(c=E^{-1}(Y-X)/L\), and then satisfies (3). The auxiliary uniform half-radius restriction in (4) is useful for an explicit quantitative certificate. Coverage by the unrestricted space does not assert that a particular finite basis spans a desired correction.

At a regular point, for an affine segment in (1) each entry of the first form is quadratic in its segment parameter. Given a fixed tolerance, each ordered comparison \((1+\epsilon)g_i-g_j\succeq0\) is a two-dimensional positive-semidefinite test with entries of degree at most two and determinant of degree at most four. The same physical positions may be tested for the optimal common first form and the two principal curvatures using the [complete-position polynomial tests](R938-convex-combinations-of-complete-position-maps-in-a-fixed-ball-and-their-physical-curvature-tests.md). At a polar point the regular disk chart is used. On a regular embedded sphere the [transverse-flow tube theorem](R938-a-transverse-flow-certifies-the-entire-signed-normal-tube-of-a-closed-surface.md) can turn continuous curvature and signed support bounds into a two-sided reach certificate. Equations (1)–(5) alone control the diameter and position regularity. They leave the common metric, physical curvature, transverse support and embedding to be verified on the updated map.
