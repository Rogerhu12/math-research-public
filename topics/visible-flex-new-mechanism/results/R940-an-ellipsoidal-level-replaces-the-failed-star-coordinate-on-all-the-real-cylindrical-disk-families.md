# The angular inverse and a tube test on the actual cylindrical closed disks

**Proved.** The [one-multiplier reduction](./R940-the-angular-equation-at-fixed-radii-is-locally-invertible-and-globally-unique-with-three-mirrors.md) extends to all the [31.2 ppm disks](./R940-five-whole-thick-spheres-sharing-the-middle-metric-at-31-2-ppm.md), with a common choice of level function. In particular it does not require those physical disks to be star-shaped about any Euclidean center. It applies also to all the [seventeen disks](./R940-seventeen-whole-thick-spheres-with-one-metric-at-696-ppm.md) and to every position on the [continuous 66-chord path](./R940-the-full-thick-sphere-at-2095-ppm-on-sixty-six-physical-time-intervals.md) with its actual first form. The new projection both gives the angular inverse and certifies the tube on strict data. The local neighborhoods of the input metrics need not contain one common conformal class.

## A global coordinate on the actual surfaces

Fix $T=\operatorname{diag}(1,1,\kappa)$ with $\kappa>0$. Put
$$
    l(X)=X^t T X/2,\qquad V(X)=T X .
$$
On $\mathbb R^3\setminus\{0\}$ project along $e^{sT}X$ to the level $l=1/2$ and multiply by $T^{1/2}$ to get $\pi(X)\in\mathbb S^2$. This is a smooth global coordinate together with $l$: the derivative of $l$ along the flow is $|V|^2$ and the two limiting levels are zero and infinity. All these maps commute with the three coordinate mirrors.

If a closed immersed sphere satisfies $V(X)\cdot N>0$, then $\pi X$ is a local diffeomorphism because the kernel of $d\pi$ is the line of $V$. It is a diffeomorphism by compactness and simple connectivity. This proves embedding and makes $l$ a valid scalar alternative to the squared radius on the material sphere.

If in addition the absolute principal curvatures are at most $1/R$, the stronger condition
$$
                    V(X)\cdot N\ \ge R\, N^t T N               \tag{1}
$$
implies reach at least $R$. Every regular offset $X_s=X+sN$ with $|s|<R$ satisfies $V(X_s)\cdot N>0$ with the same normal, so its projection is a diffeomorphism. At a fixed angular label the derivative of the offset position in $s$ is parallel to $V(X_s)$ and has normal component one. Thus its level has strictly positive derivative $|V(X_s)|^2/(V(X_s)\cdot N)$. This separates the offsets and excludes any two nearest points at distance below $R$.

For the cited disk families the [cylindrical test](./R940-a-cylindrical-radial-test-for-the-full-normal-tube-without-horizontal-convexity-or-a-bound-on-K-over-c.md) holds with strict horizontal inequality off the two poles, and the two pole heights have magnitudes strictly larger than $R$ with the corresponding normal signs. Indeed these are the strict cylinder and pole tests in their cell calculations. On a chord the pole heights also interpolate. Write
$$
 A=X_h\cdot N_h-R|N_h|^2,\qquad B=X_3 N_3-R N_3^2 .
$$
Here $h$ denotes horizontal components. The left side of (1) minus the right side is $A+\kappa B$. Near the poles $B>0$ and $A\ge0$. Away from these neighborhoods $A$ has positive minimum by compactness in both space and time, while $B$ is bounded. This proves (1) **strictly** for every sufficiently small $\kappa>0$, simultaneously for all the stated families with their own certified radii. In particular the full 66-chord time interval admits the same level coordinate. This compactness argument specifies a range by those extrema, independently of any particular proposed numerical value of $\kappa$.

## Prescribing the level and the conformal class

On the normalized three-mirror sphere prescribe invariant $l>0$ and a conformal class represented by an invariant $g$. Solve for $X$ with this level function, positive transversality and
$$
                    \operatorname{tf}_g(dX^t dX)=0 .            \tag{2}
$$
Require $\pi X$ to preserve the six signed axes as in the earlier angular theorem. We prove global uniqueness and local smooth solvability at every solution, on $C^{2,\alpha}$ level and position fields and $C^{1,\alpha}$ metrics, $0<\alpha<1$. The cited physical disks have this regularity for example at $\alpha=1/2$: the jets at the pole are quadratic in regular planar polar coordinates through degree two with smooth angular remainders $O(\rho^3)$ and bounded third derivatives off the pole. The mixed derivatives of the remainders obey the corresponding power bounds by their spline formulas. At the waist the matched second jets and one-sided bounded third derivatives suffice. Thus the second derivatives are Lipschitz in these regular charts.

Near a coincidence of two solutions use a smooth oriented orthonormal frame $E_1,E_2$ perpendicular to $V$ in a small ambient neighborhood, ordered with normal $V/|V|$. Choose an oriented conformal coordinate $z$ of $g$. With $\theta=(E_1+iE_2)\cdot dX$ denote its coefficients by $\theta_z,\theta_{\bar z}$. Projection to this plane has positive Jacobian, so $|\theta_z|>|\theta_{\bar z}|$. The Hopf equation is
$$
       \theta_z\overline{\theta_{\bar z}}=-l_z^2/|V(X)|^2 .
$$
For two solutions set $D=X_1-X_2$ and $h=(E_1+iE_2)(X_1)\cdot D$. The equality of levels gives $V(X_1)\cdot D=D^t T D/2$, so near a coincidence $|D|\le 2|h|$ on shrinking the neighborhood. The difference of the two $\theta$ forms is $dh+O(|h|)$ since the frame is smooth and the first derivatives are bounded. Subtract the equations for $\theta_{\bar z}$ after dividing by $\overline{\theta_z}$ and conjugating the original product. This gives
$$
       h_{\bar z}=\mu\,\overline{h_z}+O(|h|),\qquad
 \mu=\frac{\overline{l_z}^{\,2}}
 {|V(X_1)|^2\overline{(\theta_1)_z}\ \overline{(\theta_2)_z}} .
$$
At coincidence the modulus is strictly below one by the two positive Jacobians and equal products of moduli, hence also nearby. The zero proof of the angular theorem applies directly. A nontrivial coincidence has positive winding in the $h$ coordinate. This is also the intersection index of the two direction maps: $d\pi$ on $V^\perp$ preserves orientation, is invertible and identifies their difference to first order with $h$ in oriented frames, up to $O(|h|^2)$. The six axis coincidences are forced by the prescribed level and normalization. The total intersection number is two. As before, this proves uniqueness.

At the linear level the unknown $W$ belongs to the plane bundle $V(X)^\perp$. It has Euler number two: the Gauss direction $V(X)/|V(X)|$ is homotopic to $N$ by positivity and the normalized embedding has normal map of degree one. Equivalently the map $W\mapsto dX^t W$ identifies the plane bundle with the material cotangent bundle. Linearizing in this frame gives the same first order equation on the complex section $h=(E_1+iE_2)\cdot W$ with coefficient of modulus $|\theta_{\bar z}|/|\theta_z|<1$. Thus each isolated zero has positive index. The six axis values force every equivariant kernel element to vanish.

For clarity, the Fredholm index on the equivariant subspace is zero even without a known path of transverse surfaces to a round one. At the symbol level the operator is the trace-free symmetrized product with the one-form $dX^t W$, with a factor two in the symmetrized derivative convention. One can approximate $X$ in $C^2$ by a smooth equivariant immersion with positive transversality. Identify its plane bundle with the old one by orthogonal projection. The two first order symbols after identification are close uniformly, so their straight interpolation remains elliptic. Lower order terms can be interpolated arbitrarily, and the coefficients along the path are $C^{1,\alpha}$. The smooth plane bundle can now be identified with the cotangent bundle by the approximating immersion's $dX^t$. Its operator differs by order zero from the conformal Killing operator on one-forms for a smooth metric after deforming $g$ through invariant positive metrics to a smooth round one. In this deformation keep the trace-free projection of the symmetrized derivative, identifying the target bundles as in the angular theorem. Ellipticity follows from the symbol on covectors. The final round operator has index zero on the equivariant subspace by the previous proof. All deformations are equivariant, so the same holds initially. Injectivity and the implicit function theorem in the global $(l,\pi)$ coordinates give the asserted local inverse.

## The actual remaining scalar field

At each of the indicated inputs there is therefore an open neighborhood of its level function and conformal class with a unique solution there. Write its scalar as
$$
          \Phi_{g,T}(l)=\tfrac12\log
                    \left(\tfrac12\operatorname{tr}_g(dX^t dX)\right).
$$
The original inputs have $l=X^tTX/2$ and $g=dX^t dX$ with scalar zero, taking each pose's own metric here. To continue toward one metric, changing both $g$ and $l$ is allowed. For an infinitesimal change $\dot l$ first take $W_0=\dot l\,V/|V|^2$. With the conformal class held fixed, solve the invertible angular derivative for a correction in $V^\perp$ canceling the trace-free strain of $W_0$. The full logarithmic multiplier derivative is the trace in the actual metric of the resulting metric derivative divided by four. This is a concrete computation with two first order angular unknowns. No curvature-sign condition occurs in the solve.

For a path in a common class the same optimal spectral comparison $\tanh(\max_t\Phi-\min_t\Phi)$ pointwise and the same time-continuity argument as in the angular theorem apply. The two horizontal axis half-chords are exactly $\sqrt{2l}$ at their labels. Thus changes of the level elsewhere need not lose the original gap if these labels are preserved. The closed path on 66 chords has its **own moving classes** in this chart. The outstanding problem is continuation to a single class and removal of the temporal oscillation there, preserving the other geometric inequalities.