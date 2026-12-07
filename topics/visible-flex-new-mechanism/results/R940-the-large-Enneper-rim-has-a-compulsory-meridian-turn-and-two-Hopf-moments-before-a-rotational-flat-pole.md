# Complete meridian and angular compatibility conditions for the large Enneper rim and the lower polar disk

December 7, 2026. The unit-scale Enneper donor extends to \(q=23/20\). Its source is \(X_h=p e^{iu}-p^3 e^{-3iu}/3,\ X_z=p^2\cos(2u)\). With \(w=1+p^2,\ ds=w\,dp,\ P=pw\), its metric is \(ds^2+P^2du^2\). At the incoming rim the six physical traces are \(X,X_p/w,X_u,X_{pp}/w^2-2pX_p/w^3,X_{pu}/w,X_{uu}\). An outward trip through the shoulder from this rim has increasing \(s\). We use the shape operator with \(II_{ij}=N\cdot X_{ij}\). A rotational collar has intrinsic curvature \(K=-P''/P\). These calculations concern actual distances and the degree of a full rim frame.

## A full rim frame and compulsory displacement

For the conformal Cartesian parameter basis of the disk the frame at \(p=q\) is the Euclidean rotation of angle \(\chi=2\arctan q\) about \((-\sin u,-\cos u,0)\). The polar ordered frame \((X_s,X_u/P,N)\) is this rotation times \(R_z(u)\). On an arbitrarily posed rotational end the ordered frame is \(A Q_+(u)R_z(u)\), with fixed \(A\in SO(3)\), and \(Q_+(u)\) a rotation through \(\beta\) about a horizontal axis turning with angle \(+u\). Here \(\cos\beta=P'_{\rm end}\). The horizontal axis of the donor rotation turns with angle \(-u\). In the product of their unit quaternions all horizontal first harmonics and real and vertical second harmonics average to zero. The mean relative quaternion before the fixed pose is the scalar \(\cos(\chi/2)\cos(\beta/2)\). If its inner product with the pose quaternion changes sign, it vanishes somewhere. With constant sign, the minimum absolute value does not exceed the absolute mean. The rotation angle between the two true endpoint frames therefore reaches at least
\[
2\arccos\sqrt{\frac{1+P'_{\rm end}}{2(1+q^2)}}.
\]
In the orthogonal meridian gauge \(X_s,X_u/P\) are parallel for the intrinsic radial covariant derivative. Their physical rotation speed is \(|S X_s|\le 1/r\) if the full surface has reach at least \(r\). This gives the preceding angle times \(r\) as a lower bound for the common physical length \(L\). The angular relabeling \(\Theta=u+\int F/G\,dx\) transforms an arbitrary radial metric \(E dx^2+2F dx\,du+G du^2\) to this gauge with \(ds=\sqrt{E-F^2/G}\,dx,\ P=\sqrt G\).

In particular \(L>\pi r/2\) for either planar receiver. At \(u=\pi/4,5\pi/4\) two true points with horizontal radius \(q+q^3/3\) start in precisely opposite outward horizontal directions. Their respective support projections along the initial tangents increase by at least \(r\) in the first \(\pi r/2\), by integrating \(\cos(s/r)\). Thus \(D_0\ge2(q+q^3/3)+2r\). Setting \(r=D_0/10\) yields \(D_0\ge4.1423958333\). Independently \(P'(q)=(1+3q^2)/(1+q^2)>2\), while \(P'_{\rm end}\le1\). Before the first maximum of \(P\), \(P^2+r^2(P')^2\) is nondecreasing by \(|K|\le r^{-2}\). The receiver radius in all three cases is below \(P(q)=2.670875\), so that this first maximum is required.

## The low flat pole, including the possible lifted turn of a symmetric meridian

Take \(a=1/4,\ H=-5/2,\ c=q-q^3/3,\ d=(q^2-1)/w,\ \nu=2q/w\), where now \(w=1+q^2\). On the high incoming ridge the point, unit outgoing tangent and outward normal are
\[
(c,0,q^2),\qquad(-d,0,\nu),\qquad(-\nu,0,-d).
\]
The low disk has outward normal \(-e_z\). At the first point and at \((-a,0,H)\) take the two interior balls of radius \(r=D_0/10\). The diameter of their union gives
\[
8r\ge\sqrt{(c+a+r\nu)^2+(q^2-H-r(1-d))^2}.
\]
The right side minus \(8r\) decreases strictly since the center velocity has norm at most 2. Substitution of \(r=23/50\) gives a positive difference greater than \(0.0022\), by rational squaring. Thus \(r>0.46\). The central donor curvature of magnitude 2 also gives \(r\le1/2\).

For any unit displacement direction \(e\), a starting angular distance \(\alpha\) and ending angular distance \(\beta\) between \(e\) and the endpoint tangents cost at least \(r(\alpha-\sin\alpha+\beta-\sin\beta)\) in \(L-e\cdot\Delta X\), provided the two charged time intervals are disjoint. This follows by integrating \(1-e\cdot X_s\) using the tangent speed bound \(1/r\) at both ends. Here \(q^2-H>2\pi r\) already ensures disjointness. Testing \(e=-e_z\) over every possible endpoint azimuth gives
\[
 L\ge q^2-H+r\{\arccos(-\nu)-d+\pi/2-1\}>5.40224.
\]
If \(r=.49\) the same bound exceeds \(5.50526\).

A stronger result holds when the actual shoulder has the two reflection planes of the donor and the half-turn about the polar axis, with the given material action. The high meridian in the \(xz\) plane, paired with its antipodal, is a regular simple closed planar curve. Each nonpolar point on its right half has \(x>0\), since meeting the axis would identify a distinct antipodal pair. The top pole is at \(z=0\) and the bottom at \(z=H\). The portion of the axis strictly between the poles is in the bounded inside of this planar Jordan curve: there are only two transverse crossings of the axis. The right half goes clockwise from top to bottom, so the total tangent turning of the full curve is \(-2\pi\). Reflection and reversal give identical signed turns on its two halves. Consequently the high ridge has lifted initial angle \(\chi\), followed at the low flat disk by angle exactly \(-\pi\) in the \((x,z)\) plane. The high ridge and disk positions differ by \(\Delta=(a-c,H-q^2)\). For every unit planar \(e\), the curvature bound and one-dimensional change of variables give
\[
L-e\cdot\Delta\ \ge r\int_{-\pi}^{\chi}\{1-e\cdot(\cos\psi,\sin\psi)\}\,d\psi .
\]
The tangent angle on the meridian may reverse. Its weighted total variation still bounds the displayed positive integral. Maximization over \(e\) yields
\[
 L\ge r(\pi+\chi)+\sqrt{(a-c-r\nu)^2+(H-q^2+r(1-d))^2}.
\]
At \(r=.49\) this exceeds \(5.88946\), and at \(r=.46\) it exceeds \(5.76167\). The right side increases with \(r\) since the net vector velocity is bounded by the integrated arc length \(\pi+\chi\). This bound concerns intrinsic arclength. A number used to scale an endpoint Hermite derivative need not be the length of any actual meridian.

## Exact Fourier constraints on the whole shoulder

Let \(v=\int_0^s ds/P\), and use the complex conformal coordinate \(v+i\Theta\). With orthonormal shape components \(L_b,M_b,N_b\), set \(H_b=(L_b+N_b)/2,\ Q=P^2(L_b-N_b-2iM_b)/4\). The Fourier convention is \(f_n=(2\pi)^{-1}\int f e^{-in\Theta}\,d\Theta\). The two real Codazzi equations become
\[
(\partial_v+i\partial_\Theta)Q=\tfrac12P^2(\partial_v-i\partial_\Theta)H_b .
\]
The real Gauss equation is \(H_b^2-4|Q|^2/P^4=K\). At the exact incoming rim \(H_b=0\) and \(Q=q^2 e^{2i\Theta}\). On the low planar open collar both fields vanish. The Codazzi transport of one Fourier mode is
\[
\frac{d}{ds}\!\left[e^{-nv}\{Q_n-\tfrac12P^2H_n\}\right]
=e^{-nv}P(n-P')H_n .
\]
Here \(H_n\) denotes the mode of \(H_b\). This identity works distributionally for continuous second forms, by integration against the Fourier test function and the one-dimensional integrating factor. No division by a normal curvature is needed at an asymptotic direction. For mode two it yields the two distinct moment constraints
\[
\int_0^L P e^{-2v}(2-P')H_2\,ds=-q^2,\qquad
\int_0^L P e^{2v}(2+P')H_2\,ds=0 .
\]
The second comes from mode minus two and reality of the mean curvature. All other nonzero modes obey the corresponding homogeneous moments. Mode zero requires \(\int_0^L P P'H_0\,ds=0\). Integrating the positive modes from the flat receiver and the negative modes from the donor keeps the exponential kernels bounded by one.

If \(|S|\le B=1/r\), then \(|H_b|\le(B^2+K)/(2B)\). For \(K>0\) the mean curvature has constant sign on each connected latitude and magnitude at least \(\sqrt K\). Thus a nonzero mode satisfies \(|H_n|\le V_B(K)\), with
\[
V_B(K)=
\begin{cases}
(B^2+K)/(\pi B),&-B^2\le K\le0,\\
(B-\sqrt K)^2/(2\pi B),&0<K\le B^2.
\end{cases}
\]
Indeed the Fourier coefficient of a real function with range in \([a,b]\) has modulus at most \((b-a)/\pi\). Subtract any constant multiple of the second moment from the first to conclude
\[
q^2\le\inf_{t\in\mathbb R}\int_0^L P V_B(K)\,
\left|e^{-2v}(2-P')-t e^{2v}(2+P')\right|ds.
\]
This last condition depends only on the proposed metric and the curvature window. The pointwise Gauss equality and the spatial receiver pose remain to be imposed.

## Directed computation for the two earlier upper receivers

Run 47740535574, job 146370454695, elapsed scientific time 0.196251 s, used 2,048 directed relative-angle boxes for each of two physical receivers and three radius levels. At \(r=.49\) the all-pose lower bounds are \(5.1796832779\) for the \(a=1.60,H=2.30\) ring and \(5.8457350458\) for the \(a=.95,H=2.80\) disk. For \(r=D_0/10\) the corresponding unconditional bounds are \(4.9914535505,5.5918789237\). The artifact 16025553087 (101,569 bytes, SHA-256 4d62920501e8d84c6c541bf49bd6b62fe85574c97cb441ba6267987813887891) includes the 256 actual incoming material full two-jets, the realized frame, and every angular enclosure. The source blob is a67c8117d0ae9277271c9f3d2545e9e3eb7ab036. The lower-pole inequalities above are additional analytical bounds for a different receiver.
