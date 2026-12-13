# One scalar test at the pole after the finite closed-sphere inverse

**Proved, conditional on the indicated background.** For either symmetry of the [large closed-sphere theorem](./R940-a-four-row-kernel-test-for-a-large-closed-background.md) and its [interchanging extension](./R940-an-exact-closed-sphere-reduction-with-no-planar-waist.md), the polar rank tests for all high modes and both means follow from finite-dimensional conditions and **one even scalar at the pole**. The odd regular stress has an automatic nonzero central value. The large background need not already have an interval of radial roughness.

Use the hypotheses of the applicable theorem including its four-row injectivity test and the radial fractional germ $K=\Psi(r^2,r^{10/3})$, $\partial_2\Psi(0,0)\ne0$, at a positive unequal pole. Assume also the background has a meridian mirror through principal axes. Use equivariant charts, an odd angular gauge, and four controls of definite mirror parity, two of each kind. Take the four rows to be the true optical and gauge conditions and the two physical pole conditions in the geometric differential with no assignment variation. Equivalently these last two may be tested before passing to the virtual polar constants by the invertible change in the [elliptical terminal result](./R940-the-elliptical-terminal-solve-with-static-polar-loads-on-the-whole-critical-phase-strip.md).

Write $b(h)$ at phase zero for the coefficients of the four extra tensors. We specify the two additional tests at this background.

1. Give arbitrary right sides to the two physical pole conditions only, with no direct metric change. Let $P$ be the resulting four by two matrix of control coefficients. Require $\operatorname{rank}P=2$. Equivalently the unforced geometric kernel with the optical and gauge rows but **without** the two pole rows must vanish. Indeed a kernel element with nonzero pole data gives a null vector of $P$, and zero pole data give zero by the bordered test. Conversely a null vector of $P$ gives a solution of the free-pole problem with just those pole entries. This is a finite test after the bordered inverse.
2. For any nonzero even covector $\alpha$ killing $P$, fix a real smooth weight $w$ supported in $(1,2)$ with $\int t w(t)\,dt=1$. On the north use
$$
      H_\rho=\frac1{2\pi\rho^2}w(r/\rho)\,dr^2
$$
and the prescribed copy on the south. Require
$$
                        \lim_{\rho\downarrow0}\alpha\,D b(0)H_\rho\ne0 . \tag{1}
$$
This limit exists, is independent of the weight, and can equivalently be taken by evaluating one regular adjoint solution at zero.

Under these two tests, two linear combinations of the four observations of polar loads have independent singular coefficients. The two remaining regular rows have independent central values. The even observations on purely radial meridian entries are onto $\mathbb R^2$ on every sufficiently small punctured disk. No large-mode test remains for the four polar columns of the [moving stress theorem](./R940-four-moving-stress-rows-have-a-common-polar-matrix-and-small-unscaled-errors-on-both-edges.md).

## Intrinsic probes and the pole matrix

For direct metric variations supported on compact annuli in the small punctured polar disk the differential is defined for arbitrary smooth symmetric tests, with the half-turn projection understood. This follows either by inserting already evaluated tests in the differentiated inner equation as in the moving stress theorem, or directly by solving the local regular elliptic differential with inhomogeneous terms from those tests, followed by the bordered inverse. Both follow the same matching and normalize the same center, so uniqueness gives the same observations. The output is continuous on every fixed annulus with a finite derivative loss, and the convention of using a copy on the other half is fixed throughout.

For a displacement supported in this disk which need not vanish at its center, let $k$ be its induced metric variation, zero near the center, and $E$ the variation of the physical pole entries. Then
$$
                                D b(0)k=-P E.                            \tag{2}
$$
In fact the displacement already solves the whole linearized geometry with unchanged optical and gauge quantities and no control, but with pole data $E$. Subtract the solution for those data. Compactly supported strains off the center are in particular killed by all four observations. Thus the observations are represented on punctured annuli by homogeneous stresses, divergence free and orthogonal to the actual second form. Local regularity follows by the first-order elliptic estimate for the two stress components in the [two-row proof](./R940-two-independent-stresses-control-both-the-optical-and-geometric-rows-at-every-nonzero-even-phase-mode.md).

For clarity, apply the local strain solution and cutoff of the [polar ratio calculation](./R940-the-logarithmic-pole-ratio-has-an-independent-singular-stress-on-the-closed-Airy-sphere.md) to an arbitrary metric probe near zero. It gives a displacement on a disk with tangential $H^1$ and normal $L^2$ bounds by the $L^2$ norm of that probe. Its strain equals the input inside, up to a fixed-annulus error on cutoff. That error through every needed fixed order costs only the same $L^2$ norm, since the uncut solution is homogeneous near the cutoff. It follows from (2) that every covector killing $P$ gives a regular functional extending in $L^2$ to zero. More explicitly use the negative of the cutoff error to define the compact-disk extension, acting also on probes not vanishing at zero. For a compactly supported displacement use the difference from this local solution before cutoff. It has zero strain in the disk, so after cutoff (2) gives zero for the regular functional on the error. This proves the homogeneous stress equations distributionally through the center. The elliptic bootstrap in the [fractional pole construction](./R940-the-closed-Airy-sphere-admits-a-common-static-right-inverse-of-single-exponential-phase-cost.md) gives $C^{2,\nu}$ on a smaller disk for some $\nu>0$.

For a left inverse of $-P$, (2) instead gives the two local observations of the differentiated shape at zero, up to bounded regular terms. In the physical logarithmic-ratio and direction normalizations their leading densities are the cofactors of
$$
  \frac{D^2\Re Z^{-2}}{2\pi\sqrt{\det A}},\qquad
  \frac{D^2\Im Z^{-2}}{2\pi\sqrt{\det A}},\qquad
  Z=\sqrt{\lambda_1}x_1+i\sqrt{\lambda_2}x_2.
$$
Indeed the principal displacement calculation is local as in the ratio proof and the [direction proof](./R940-pole-direction-and-eigenvalue-ratio-separate-at-the-first-fractional-order-of-the-singular-stresses.md). The same cutoff error gives a homogeneous regular remainder on an inner disk for the exterior observation. The singular expansions through degree $-2/3$ therefore hold with these normalizations, regardless of lower-order regular additions.

## Identifying the entire odd regular observation

Let $Z_0=\partial_\theta$ be the intrinsic rotational field on the sphere. In invariant notation form
$$
                  L=\mathcal L_{Z_0}B,\qquad S=\operatorname{cof}_g L
$$
with indices raised on the stress. Since the translates have the same $g$, $L$ satisfies the homogeneous linearized Gauss and Codazzi equations. Thus $S$ is divergence free and $S:B=0$. These assertions hold across the joins by the shared traces and at the pole by ordinary Cartesian regularity. The stress is odd for the meridian mirror, invariant under the operation exchanging halves, and has nonzero central value. Indeed at the pole the derivative of $Z_0$ is the infinitesimal standard rotation and the off-diagonal derivative of $A$ has magnitude $|\lambda_1-\lambda_2|$.

Every actual linearized embedding variation annihilates the integral against $S$ by the strain formula, integration by parts and $S:B=0$. In particular let $q_i=\int_M S:J_i\,dA_g$ for the four controls. For direct compact polar loads $k$ and for the pure pole solutions,
$$
           q\,D b(0) k=-\int_M S:k\,dA_g,\qquad qP=0.                  \tag{3}
$$
To see that the pure pole solutions may also be used here, linearize the developed frame and position, including the homogeneous transmission of both fundamental forms. The one mixed mismatch is zero by differentiating the period argument of the applicable large-background theorem. In the planar case the waist circuit bounds translation to first order by rotation, and in the interchanging case $1-O$ is invertible for the exchanging operation. On the disk the circuit has zero infinitesimal period even with free pole data. A mismatch proportional to the area density gives zero rotational change and translation proportional to its coefficient times the nonzero oriented area vector of the small joining ellipse. Hence the full field integrates to an infinitesimal variation. In both applications the local pole solve permits those physical pole data before imposing the two central equations.

Since one can test $S$ on arbitrary annular symmetric tensors, $q$ cannot be zero. Equation (3) identifies the odd regular observation up to nonzero scale: the odd annihilator of $P$ is one-dimensional by parity and its rank. The factor two from integration over the whole sphere is nonzero. In particular that regular observation has nonzero central value without any extra determinant computation. For the even regular observation the limit in (1) is half the Cartesian trace of its density at zero, by polar integration. Its associated Codazzi value is diagonal and satisfies $\lambda_2 L_{11}+\lambda_1 L_{22}=0$. Thus nonzero trace is equivalent to nonzero tensor. The off-diagonal and diagonal regular values are independent.

Finally the [singular mean calculation](./R940-the-singular-polar-pair-separates-at-every-mode-including-a-radial-mean-test.md) gives both mean controls. Its proof also supplies the singular high-mode block, and the [all-anisotropy calculation](./R940-two-regular-phase-stresses-separate-for-every-positive-polar-anisotropy.md) gives the regular high-mode block. The construction only needs strict inequalities and the single fixed positive pair of unequal eigenvalues. Finite nonzero regular-frequency projections and the nonlinear common metric are not asserted in this result.