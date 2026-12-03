# Exact polar caps with one even angular harmonic, variable curvature and both tangent balls

For every even integer \(k\ge2\) and real parameters
\[
       4/5\le c\le11/10,\qquad 0\le d\le3/20,\qquad |a|\le3/20
\]
there is an analytic embedded closed disk with a rotational metric and explicit first and second forms. On the full disk its two principal curvatures, with the chosen normal, lie strictly between \(0.35\) and \(1.4\). Every ordered pair of disk points satisfies both tangent-ball inequalities of radius \(1/1.4\). All angular Gauss and Codazzi equations hold exactly, up to and including the regular polar point. The boundary shapes in a registered radial frame are given below, allowing a bridge to receive a complete geometric cap with a short meridian and a nonspherical second form.

The case \(d=0\) has constant mean curvature and is the classical monomial Hopf-differential construction of a Smyth surface, restricted to a disk. The related [R352 disk and free boundary theorem](../../visible-flexible-closed-surface/results/R352-complete-Smyth-disk-and-exact-free-receiving-boundaries.md) uses physical harmonic three and a different parameter box. Here the even harmonic is compatible with the J12 half turn. For \(d>0,\ a\ne0\), the mean curvature is generally angularly varying. See also [Smyth surfaces and the Drehriss](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/5A0D2AFF31A7A15D53018958F7D49602/S0013091504000598a.pdf/smyth-surfaces-and-the-drehriss.pdf).

## The scalar disk and its regular center

Use \(z=x+iy=r e^{iu}\) in the unit disk and define
\[
 p=r e^h,\qquad q=(1+d p^2)^{-1/2},\qquad e=r h_r.
\]
Determine \(h\) from the single radial equation
\[
 (r\partial_r)^2h
 =p^2q^2\big[d(1+e)^2-c^2\big]+\frac{a^2 r^{2k}}{p^2q^2},
                  \qquad h(0)=e(0)=0 .                    \tag{1}
\]
In \(s=r^2\), \(e_s\) is half the sum of
\(e^{2h}q^2[d(1+e)^2-c^2]\) and \(a^2s^{k-2}e^{-2h}/q^2\);
also \(h(s)=\frac12\int_0^s e(\xi)\,d\xi/\xi\). These equations give a unique local solution analytic in \(s\). Indeed put \(e(s)=s f(s)\), \(h(s)=\frac12\int_0^s f\). The equation for \(f(s)\) averages the analytic right side for \(e_s\) on the straight segment from 0 to \(s\). On a sufficiently small complex disk its Lipschitz constant in bounded holomorphic \(f\) is \(O(|s|)\), since \(h,e\) vary by \(O(|s|)\|\Delta f\|_\infty\). A fixed closed ball around the value at zero is mapped to itself. This also gives the even real solution and the ordinary continuation away from the center.

On the angularly punctured disk prescribe the outward material radial arclength \(dt=e^h\,dr/q\). Then
\[
 \begin{split}
 I&=dt^2+p^2du^2
   =e^{2h}|dz|^2+d e^{4h}(x\,dx+y\,dy)^2,\\
 II&=c q e^{2h}|dz|^2-\frac{a}{q}\operatorname{Re}(z^{k-2}dz^2).
 \end{split}                                                    \tag{2}
\]
Both tensors are analytic Cartesian tensors at the center and \(I\) is positive. Write \(\ell,m,n\) for \(II\) in the ordered frame \((p^{-1}\partial_u,\partial_t)\). With \(A=a r^{k-2}e^{-2h}/q\), the complete traces are
\[
       \ell=cq+A\cos ku,\qquad
       m=q_{} A\sin ku,\qquad
       n=cq^3-q^2 A\cos ku.                                  \tag{3}
\]
For example \(dr+i r\,du=e^{-iu}dz\), so the polar part of (2) has precisely these components. The mixed sign in (3) refers to **outward** \(\partial_t\).

Set \(Y=p^2 q A=a r^k\). A direct change of radial variable gives
\[
 p_t=q(1+e),\qquad p_{tt}=-c^2p q^4+Y^2/p^3,\qquad
 Y_t=kqY/p,\qquad q_t/q=(p_t/p)(q^2-1).
\]
The determinant of (3) is \(c^2q^4-Y^2/p^4=-p_{tt}/p\), so every Gauss mode vanishes. For Codazzi one must check
\[
      (p^2m)_t=p\,n_u,\qquad (p\ell)_t=m_u+p_t n .
\]
The sine coefficient of the first is \(Y_t=k p q^2 A\). The second has constant identity \((pcq)_t=p_t c q^3\) and cosine identity \((pA)_t=kqA-p_tq^2A\). These follow from the displayed equations, also when \(a=0\) by direct evaluation. By continuity this exact solution extends at the pole. The fundamental theorem of surfaces on the simply connected disk gives the Gauss–Weingarten immersion and its Cartesian polar frame, unique up to the selected Euclidean registration. No independent period or polar scatter is imposed as an approximation.

## A whole-disk parameter box

Throughout \(r\le1\) one has
\[
       -\tfrac12 c^2 r^2\le e\le0,\qquad -\tfrac14 c^2r^2\le h\le0.
\]
Indeed, as long as \(-1<e\le0\) we have \(p\le r,q\le1\) and the right side of (1) is at least \(-c^2r^2\). Integrating \(r e_r\) and then \(r h_r=e\) gives the two lower bounds, with \(e\ge-1.21/2>-1\). In this range
\[
 \frac{a^2r^{2k}}{p^4 q^4}\le (3/20)^2 e^{1.21}(1.15)^2<0.101,
 \qquad d(1+e)^2-c^2\le0.15-0.64.
\]
The right side of (1) is strictly negative for \(r>0\), giving the upper bounds by continuation from the center. Its leading coefficient there is \(d-c^2+\mathbf1_{k=2}a^2<0\). These estimates give existence on the entire disk with a smooth extension past its rim. They yield
\[
  p_t=q(1+e)>0,\quad T=t(1)\le\sqrt{1.15},\quad
  |A|\le0.15e^{1.21/2}\sqrt{1.15}<0.296 .
\]
The oscillatory matrix in (3) is \(A\,\operatorname{diag}(1,q)
\left(\begin{smallmatrix}\cos ku&\sin ku\\ \sin ku&-\cos ku\end{smallmatrix}\right)
\operatorname{diag}(1,q)\), of operator norm at most \(|A|\). The constant diagonal has minimum at least \(0.8/(1.15)^{3/2}\) and maximum at most \(1.1\). Thus each principal value lies in \((0.35,1.4)\). For the decimal estimates one may use \(e^{1.21}<3.36,\ e^{0.605}<1.832\), directly from the positive exponential series with its geometric tail after degree ten. The disk is positive and has analytically known varying \(K=-p_{tt}/p\), independent of \(u\).

## One chord estimate gives embedding and both normal balls

A general geometric observation applies. Suppose any two points of a smooth immersed disk can be joined by an intrinsic unit-speed geodesic of length \(L<\pi/B\) and both principal curvatures have absolute value at most \(B\). For its space tangent \(U(s)\), \(\angle(U(s),U(t))\le B|s-t|\). Writing \(D_X=\int_0^L U(s)\,ds\) gives
\[
 |D_X|^2\ \ge\int_0^L\int_0^L\cos(B|s-t|)\,ds\,dt
       =4\sin^2(BL/2)/B^2 .
\]
For \(L>0\) this is positive. The chord's angle with \(U(0)\) is at most \(\theta=BL/2\). To see this, choose a unit \(E\perp U(0)\) in the direction of the chord's orthogonal component, or any such \(E\) if that component vanishes. For \(0\le s\le L\),
\[
 U(s)\cdot(\sin\theta\,U(0)-\cos\theta\,E)
 \ \ge\ \sin(\theta-Bs).
\]
Indeed if \(\gamma=\angle(U(s),U(0))\le Bs\), the dot product is at least \(\sin(\theta-\gamma)\), and the sine increases on \([-\theta,\theta]\). The integral of the right side over \([0,L]\) is zero. Since \(0<\theta<\pi/2\) this gives the claimed angle bound, including the parallel-chord case. Consequently for either unit surface normal at the first point,
\[
 |D_X\cdot N|\le |D_X|\sin(BL/2)\le \tfrac12 B|D_X|^2 .
\]
Both tangent balls of radius \(1/B\) miss every other disk point in their interiors. The positive chord lower bound proves injectivity independently of a preexisting embedding.

For (2) extend the intrinsic metric beyond \(t=T\) with smooth positive increasing \(p\) to a complete polar plane. This is possible since \(p_t(T)>0\). A minimizing geodesic between two of the original points stays inside the disk: a positive-radius interior maximum higher than the endpoints is impossible, since its geodesic equation is \(t''=p p_t (u')^2\) and at a radial maximum a unit tangent must be angular. Its length is at most \(2T\) by the route through the pole. With \(B=1.4\), \(BL\le2.8\sqrt{1.15}<\pi\). The preceding result gives the asserted two normal balls and embedding, including ordered pairs with either endpoint on the rim. This gives the surface-normal comparison at rim points; the larger boundary normal cone for a set of positive reach requires separate treatment. Across a future annular seam all ordered cap–bridge pairs also require their own comparison.

Uniform spatial scaling by \(\sigma>0\) multiplies all lengths and tangent-ball radii by \(\sigma\), divides all principal curvatures by \(\sigma\), and retains \(p_t\). To receive this cap from a bridge going *towards* the pole, set its end radius to \(\sigma p(1)\), its \(v\) to \(-p_t(1)\), and its \(p''\) to \(p_{tt}(1)/\sigma\). With a consistently chosen common normal, the end shapes are \((\ell,-m,n)/\sigma\); if the chosen normal is reversed, all three signs reverse together. This supplies a finite set of real cap parameters with exact full angular data. The cap is a standalone donor; it neither fixes the nonzero annular Gauss modes nor supplies a rigidly moving marked disk on an otherwise arbitrary J12 carrier. A true circular waist plateau or another verified image-changing mechanism is still needed when using a static circular metric to produce the requested family.
