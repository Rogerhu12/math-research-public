# A positive cap variation controls a closed meridian mode and its actual first curvature change

Consider a reflected surface of revolution \(X(z,\phi)=R(z)e_r(\phi)+z e_z\). Work on a half-meridian from its reflected waist to its regular upper pole and suppose the intermediate coordinate is regular with \(R>0\). Put \(p=R'\), \(W=\sqrt{1+p^2}\), \(V=R''/R\) and \(b=R'/R\). The material orthonormal directions are the meridian and latitude; use \(N=(e_r-p e_z)/W\) and \(II_{ij}=N\cdot X_{ij}\).

For a standing mode of order \(n\ge2\), write its spatial displacement as
\[
 Y=u\cos(n\phi)e_r-(u/n)\sin(n\phi)e_\phi+h\cos(n\phi)e_z.
\]
The three linearized metric equations give \(Ru'=(1-n^2)pu-n^2h,\ h'=-pu'\). Differentiating once eliminates \(h\) and all first-derivative terms:
\[
 u''+(n^2-1)Vu=0,\qquad R''=VR .
\]
No division by curvature is involved. A zero of \(R''\) at a regular waist or in a transition thus does not invalidate this system. The original material radius and the bending modes solve scalar equations with one common potential.

For any original angular material point the complete derivative of the signed orthonormal shape matrix is
\[
 \begin{pmatrix}
 (1-n^2)R''u\cos(n\phi)/(RW) &
 (n-1/n)(-u'/R+pu/R^2)\sin(n\phi)\\
 (n-1/n)(-u'/R+pu/R^2)\sin(n\phi) &
 (1-n^2)Wu\cos(n\phi)/R^2
 \end{pmatrix}.
\]
Indeed \(\dot N\cdot X_z=-Wu'\cos(n\phi)\). In \(\dot{II}_{zz}\) the \(pR''u'\) terms from \(N\cdot Y_{zz}\) and \(\dot N\cdot X_{zz}\) cancel, leaving \(Wu''\cos(n\phi)\). The \(\phi\phi\) and \(z\phi\) entries follow from \(Ru'=(1-n^2)pu-n^2h\), including the derivatives of the cylindrical frame. The metric has zero first variation, so conversion to the original orthonormal coordinates adds no inverse-metric derivative. At a simple principal curvature its derivative is the corresponding quadratic form; at a repeated principal curvature use both eigenvalues of the full displayed matrix. At the mirror waist \(u(0)=1,p(0)=0\), this recovers the order-two response \(-3R''(0)\cos(2\phi)/R(0)\).

Let \(u\) solve the standing initial data from the waist and let \(v\) be a fixed nonzero solution regular at the pole. Take a smooth \(f\) compactly supported in a regular open meridional interval. Change the **actual initial surface** by \(R_\lambda=R e^{\lambda f}\), preserving both ends pointwise. At a fixed transverse section beyond the support use the same polar solution and define \(J_n=v u'-v'u\), with the waist solution propagated through the changed radius. The derivative of its potential is \(\dot V=f''+2bf'\). The Wronskian identity and compact support give
\[
 \dot J_n
 =-(n^2-1)\int vu(f''+2bf')\,dz
 =-2(n^2-1)\int\big[(u'-bu)(v'-bv)-n^2Vuv\big]f\,dz .
\]
At a closed root, \(v\) is a nonzero multiple of \(u\). On a strictly positive-Gaussian-curvature cap segment \(V<0\); there the quadratic factor \((u'-bu)^2-n^2Vu^2\) is strictly positive. A nonzero nonnegative bump on that segment is transverse to the exact period. In particular, locally one may use its one true amplitude to keep \(J_n=0\) as other initial meridian parameters change. This application of the implicit function theorem concerns the **design of a reference**, before freezing its metric for all bending amplitudes.

On a genuine ellipsoidal polar neighborhood let \(d\) be height distance to the pole. The regular order-\(n\) solution has \(u=C_nd^{(n+1)/2}(1+O(d))\) with nonzero \(C_n\), while \(b=-1/(2d)+O(1)\) and \(V=-1/(4d^2)+O(d^{-1})\). Its positive weight is asymptotic to \(n^2 C_n^2d^{n-1}/2\). At a hypothetical simultaneous closure for finitely many distinct orders these weights are linearly independent because of their distinct leading powers. Some finite set of distinct interior stations has an invertible evaluation matrix. Replacing each evaluation by a nonnegative smooth bump tightly supported around that station preserves its nonzero determinant. The bumps stay away from the pole and preserve the regular polar neighborhood. This yields independent controls for those **linear mode periods at a simultaneous root**. It supplies neither an existing multiple root nor transversality for the cubic and fifth nonlinear periods.

The [eleven waist design tests](../notes/2026-12-06-47585752274-changing-the-true-waist-curvature-improves-one-initial-tube-margin-but-retains-the-fifth-order-period.md) use this scalar meridian equation on genuinely different initial surfaces. Their fixed-metric higher-order compatibility and their whole finite-amplitude motion are independent of the transverse first-period conclusion.
