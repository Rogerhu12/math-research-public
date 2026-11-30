# Physical circle motions and a positive finite angular clock on the complete shell

Let $Y(x,\phi)$ be the first bridge with the positive angular-length registration, in its actual meridional arclength $x$. Its analytic angular derivative has length $D(x)$. The following additional spatial controls preserve this component exactly and change the other two components. For any $C^2$ rotation $R(x)$ and translation $d(x)$ define
$$
 Z=R(x)Y(x,\phi)+d(x).
$$
Take $R=I$ and $d=0$ on both prescribed open Enneper collars. The complete position and both derivatives through order two then agree with the initial hard surfaces throughout those collars. Write $R^T R'v=\omega\times v$, $a=R^T d'$, and $u=Y_x+\omega\times Y+a$. Its three first-form components are
$$
 E=|u|^2,\qquad F=u\cdot Y_\phi,\qquad G=|Y_\phi|^2=D^2 .
$$
The translations change the actual position of every point on an affected latitude. Rotations change its placement and can alter the horizontal projection. Both operations preserve the full closed spatial curve up to its own rigid motion at the chosen radius. The independent rigid motions at different radii usually alter the image of the bridge as a whole. Infinitesimal control on $E,F$ follows from their two displayed products. For scalar controls the implementation uses each actual rotation matrix and its first three angle derivatives to give the derivatives of $Z,Z_x,Z_\phi,Z_{xx},Z_{x\phi},Z_{\phi\phi}$ with respect to that control. It includes the full nonlinear matrices at every trial. [Normalization of the physical first bridge](R938-vertical-length-normalization-and-a-regular-entire-first-bridge.md)

At zero controls this analytic bridge has positive horizontal Jacobian. Positivity persists for an open $C^1$ neighborhood of the zero controls by compactness. For example, for pure horizontal translations of the polar graph $p(x,\psi)e_r(\psi)$ the determinant is
$$
 p p_x+\det(d'_{xy},p_\psi e_r+p e_\psi).
$$
The pointwise condition $|d'_{xy}|\sqrt{p_\psi^2+p^2}<p p_x$ suffices. The fixed end circles and degree then give the same global graph as before. Finite steps outside a verified neighborhood require their own embedding and ball checks. A new angular profile with no change to its actual perimeter also comes from replacing the zero-mean height seed $W$ by $W+\sum_{k\ge3}(a_k(x)\cos k\alpha+b_k(x)\sin k\alpha)$ **before** solving for its positive scale. Vanishing on both open collars preserves the hard data. The untouched second cosine coefficient yields the same lower bound on the mean absolute angular derivative and the positive scale still exists for the measured horizontal capacity. These additional height functions describe a larger analytic class.

## The finite primitive used in the spatial search

At each actual radius the finite world uses $N=192$ equally spaced original angles. It solves the positive height equation for the arithmetic mean of the *actual Cartesian speed* at those points. If $v(\alpha)=\sqrt{|P_\alpha|^2+b^2W_\alpha^2}$, the derivatives of this same scalar root are
$$
 b'=\frac{D'-\langle v_x\rangle_N}{\langle v_b\rangle_N},\qquad
 b''=\frac{D''-\langle v_{xx}+2v_{xb}b'+v_{bb}(b')^2\rangle_N}{\langle v_b\rangle_N}.
$$
The true positive angle density used by the **finite** position field is a convolution of these same speeds by the square of the Fejér kernel of order 46. Its degree is 90. The translated kernels on the 192 sampling nodes sum to their constant total because the degree is below 192; after normalization they form a nonnegative partition of unity. Consequently the interpolated speed $S$ has mean $\bar v_N$, is positive everywhere, and obeys $S\ge\min_j v_j$. Its Fourier coefficients, first two radial derivatives and the elementary primitive anchored at zero are taken from this one density. The finite clock has $p_\alpha=S/\bar v_N$; its inverse and its first two derivatives follow by differentiating that same primitive. The position is the original polar formula at the resulting **inverse** angle. All six spatial jets use that evaluation. Its actual angular Gram is $\bar v_N^2(v/S)^2$. The finite world therefore measures $E,F,G$ against the same fixed target on both material grids. The discrepancy $v/S$ remains part of the finite calculation. On a true hard open collar $v$ is constant in the original angular label and the independent source formula gives the prescribed position and six derivatives there.

There are 15 interior cubic-spline coefficients per Cartesian translation or Euler-angle component. Their supports lie outside both open collars, and each compact join has two zero derivatives. The 90 controls on the other bridge are the original independent Cartesian fields, with the same radial supports and coefficients read from the retained spatial parent. The new first bridge replaces the old first bridge. Both marked meshes and all four original full observations are evaluated on their common new shell before its first step. The signed $E,F$ direction uses both whole first-bridge grids and true translations and rotations. The full-shell direction also includes physical curvature, both ordered normal balls, all opposing triangles and the closed diameter. Every candidate is measured again at its true spatial coefficients. The first bridge's rigid motions make that measurement necessary even for a direction obtained from its tangent Cartesian columns. [All opposing triangles and the closed diameter](R938-finite-height-changes-against-every-opposing-triangle-and-every-diameter-pair.md)
