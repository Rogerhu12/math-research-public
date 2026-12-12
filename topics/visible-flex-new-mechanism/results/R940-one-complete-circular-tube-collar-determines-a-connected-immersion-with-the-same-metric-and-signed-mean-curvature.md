# One complete circular-tube collar determines a connected Bonnet mate

Let \(X,Y\) be smooth oriented immersions of the same connected surface in \(\mathbb R^3\), with the same first form and the same signed mean curvature after choosing their normals. Suppose an open annulus of \(X\) is an ordinary circular tube of constant radius \(r\) around a regular center arc; each cross section includes a full, single-valued material circle and \(r|\kappa|<1\). Then one Euclidean rigid motion carries \(X\) to \(Y\) at every material point. The center arc may be straight, planar or spatial. No tube hypothesis on \(Y\), compactness of the entire surface, or analyticity of the immersions is required.

In particular, **every intrinsic isometry between two closed embedded round-tube tori around smooth closed curves is the restriction of a Euclidean rigid motion**, even if their radii and curvatures were initially unspecified. Thus sliding or twisting the registration of a closed circular tube does not give an exact nonextrinsic marked deformation within that physical class. These exact statements do not give a uniform numerical bound at one ppm.

## The two principal directions on a whole meridian

Use the shape operator \(S=dN\), convex positive, with the tube normal directed outward. In a parallel normal frame the old metric is
\[
 g=J^2 ds^2+r^2d\theta^2,\quad
 J=1-r(\kappa_1(s)\cos\theta+\kappa_2(s)\sin\theta),
 \qquad f=1-r^2K=1/J .
\]
The eigenvalues are \(k=1/r\) in the circle direction \(E\) and \(\lambda=rK\) in its perpendicular direction \(F\). They are everywhere distinct on the collar since \(k-\lambda=f/r>0\). The equality of the first form and signed mean gives the same two eigenvalues for \(Y\). If necessary, reverse both choices of normal before starting.

The difference of the second forms is trace-free and satisfies homogeneous Codazzi. In any common isothermal chart it is the real part of a holomorphic quadratic differential. Indeed trace-freeness leaves two scalar components, and the two Codazzi equations in conformal coordinates give their Cauchy–Riemann equations. If it were nonzero on the connected surface, its zeros would be isolated. Inside a compact subannulus only finitely many whole circles can contain a zero. Restrict to a smaller full collar free of them. There the \(k\)-eigendirection \(\widehat E\) of \(Y\) is nowhere parallel to \(E\), since agreement of these simple eigendirections would give agreement of both second forms. Choose the global unit representative of \(\widehat E\) whose \(F\)-component is positive. Write \(\widehat E=\cos\psi\, E+\sin\psi\, F\) and \(z=\cot\psi\).

For both unit fields the same Codazzi identities hold:
\[
 \nabla_EE=0,\quad \operatorname{div}(fE)=0,\qquad
 \nabla_{\widehat E}\widehat E=0,\quad
 \operatorname{div}(f\widehat E)=0 .
\]
For instance \(E\lambda=(k-\lambda)\langle\nabla_F E,F\rangle\), while the derivative of \(k\) vanishes. Writing the two connections in the \(E,F\) frame and rotating by \(\psi\) gives
\[
   E(fz)=-Ff,\qquad F(z/f)=-E(\log f)/f.                 \tag{1}
\]
One can check these signs by putting \(u=\log f\). The connection of \(E\) is zero along \(E\) and equals \(-Eu\) along \(F\). The rotated connection adds \(d\psi\), which yields
\(E\psi=\sin\psi(\cos\psi\,Eu+\sin\psi\,Fu)\) and
\(F\psi=\sin\psi(\sin\psi\,Eu-\cos\psi\,Fu)\).

In the parallel frame \(E=\partial_\theta/r,\ F=J^{-1}\partial_s\). The integral of \(E(fz)\) around each entire circle vanishes. Since \(Ff=\partial_s J^{-2}/2\), equation (1) forces
\[
   \partial_s\int_0^{2\pi}J^{-2}\,d\theta=0,\qquad
   \int_0^{2\pi}J^{-2}\,d\theta=
      \frac{2\pi}{(1-r^2|\kappa|^2)^{3/2}} .
\]
The second identity follows by differentiating the elementary circle integral of \((a-b\cos\theta)^{-1}\) in \(a\). Thus the center curvature is constant on the whole selected collar, including if it is zero.

## The helical development cannot descend to the material circle

First let the constant curvature be positive. In a Frenet frame, \(J=1-r\kappa\cos\theta\) and \(F=(\partial_s-\tau(s)\partial_\theta)/J\), where \(\tau\) is the center torsion. Integrating the first equation in (1) now gives
\[
 fz=r\tau f^2/2+h(s).
\]
The second becomes
\[
   r\tau'/2+h'J^2=(2h\tau+1/r)J J_\theta .
\]
Its sides are even and odd in \(\theta\), respectively. Since \(J^2\) is nonconstant, \(\tau'=h'=0\) and \(2h\tau=-1/r\). Thus this branch would be a circular helix of nonzero constant torsion, with
\[
      z=\frac{r\tau}{2J}-\frac{J}{2r\tau}.                \tag{2}
\]

Extend this helix as a helix in both longitudinal directions. On the universal cover of its tube consider
\[
 (s,\theta)\longmapsto(s+b(\theta),-\theta),\qquad
 b'(\theta)=\frac{2r^2\tau}{J(\theta)^2+r^2\tau^2}.
\]
Expansion of \(J^2ds^2+r^2(d\theta+\tau ds)^2\) shows that this map preserves the metric. It also preserves \(K\), hence signed \(H=(1/r+rK)/2\). Its pulled-back circle eigendirection is determined by \(d(s+b)=0\) and has exactly (2). Therefore the composed immersion has precisely the first and second forms of \(Y\) on the universal cover of the selected annulus. By uniqueness in the fundamental theorem of surfaces the two developments differ by one fixed rigid motion.

After an original turn of \(2\pi\), the developed axial coordinate advances by \(\Delta=\int_0^{2\pi}b'(\theta)\,d\theta\ne0\). In the direction of the fixed helical axis, the corresponding position displacement is \(\Delta\tau/\sqrt{\kappa^2+\tau^2}\ne0\): the transverse Frenet vectors' axial components are constant, and the angle has returned modulo \(2\pi\). This contradicts single-valuedness of the original \(Y\).

If the center curvature is zero, the collar is the flat cylinder with \(y=r\theta\) and \(f=1\). Geodesicity and zero divergence imply that \(\widehat E\) and its perpendicular \(\widehat F\) are parallel tangent fields. The latter has principal value zero, so \(Y_*\widehat F\) is a constant world vector. Pairing this vector with the position displacement of \(Y\) around an original closed \(y\)-circle gives \(2\pi r\langle E,\widehat F\rangle=0\). This forces \(\widehat E\) parallel to \(E\), contradicting the assumed different second form.

Both cases prohibit a nonzero differential, so the second forms agree on the entire connected surface. The first form and second form identify the immersions up to one rigid motion, and this equality descends from the connected cover. The proof allows arbitrary geometry outside the complete circular collar. A longitudinally or angularly truncated patch without a full circle does not have the same period conditions.

## Radius from the unmarked tube metric

For a complete regular round tube around a closed curve, let \(C>0\) be the maximum center curvature. Its intrinsic extreme values are
\[
  K_-=-C/[r(1-rC)],\qquad K_+=C/[r(1+rC)].
\]
Every angle of a maximum-curvature cross section is present. In particular
\(2r^2=K_+^{-1}+K_-^{-1}\), so an intrinsic isometry of two such tori forces their physical radii to agree. With the respective outward normals, the same isometry then identifies \(H=(1/r+rK)/2\). The collar theorem proves the claimed marked congruence.

The travelling-torsion sphere with pointwise prescribed principal values has complete round sections on an open belt. Any exact isometry to another immersion that also identifies its signed mean curvature would have to be a spatial rigid motion. An intrinsic isometry alone need not identify its signed mean curvature outside the belt; the [intrinsic minimum-arc clock](R940-unmarked-intrinsic-separations-for-the-elliptic-bridge-and-the-travelling-torsion-sphere.md) imposes a different, purely metric constraint there.
