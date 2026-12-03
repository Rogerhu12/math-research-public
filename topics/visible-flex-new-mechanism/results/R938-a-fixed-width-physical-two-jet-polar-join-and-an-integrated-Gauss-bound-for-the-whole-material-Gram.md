# A fixed-width two-jet join to one polar disk and the angular defect of a meridian development

Let a waist and two collars carry the material metric \(dt^2+p(t)^2du^2\), with \(u\) of period \(2\pi\). On one side write \([A,B]\) for the bridge, with \(p>0\). A single smooth cap \(Z\) has this metric in a collar of \(B\), has a regular material pole, and uses one Euclidean placement for all \(u\). The construction applies independently at the two ends, including mirror-related ends. It preserves the waist, every material label and the given metric used for comparison.

### From the second form to the development error

In the orthonormal frame \((e,T,N)\), \(e\) points along increasing \(u\), \(T\) along increasing \(t\), and \(N=T\times e\). Let \(S=(l,m;m,n)\) in the \((e,T)\) basis. Define skew matrices \(A_t,C\) by
\[
 E A_t=(mN,nN,-me-nT),\qquad
 E C=(-p'T+plN,p'e+pmN,-ple-pmT).
\]
Products on the right denote the three columns. Define \(E_t=EA_t,\ X_t=T\) with \(E(A,u)\) orthogonal and \(X(A,u)\) periodic. All fields are single valued in \(u\). Assume enough regularity to differentiate these equations, for example \(p\) piecewise \(C^3\) with continuous two-jet and \(l,m,n\) piecewise \(C^1\) with continuous traces. For the two-jet position join below assume the developed position is \(C^2\), with its three end traces \(C^2\) in \(u\); smooth spline data and the true cap obey this on each regular chart.

Set \(\Omega=C_t-(A_t)_u+[A_t,C]\). Its upper-triangular entries are \(p''+p(ln-m^2),\ m_u-(pl)_t+p'n,\ n_u-(pm)_t-p'm\), as seen by multiplying the two displayed skew matrices. The subscript of \(A_t\) names the coefficient of \(dt\). Thus for exact Codazzi the skew operator norm is \(p|\det S-K_g|\), \(K_g=-p''/p\). For arbitrary input the norm is the Euclidean length of the three entries. Let \(\widetilde C=E^{-1}E_u\). The exact identity
\[
 (\widetilde C-C)_t=[\widetilde C-C,A_t]-\Omega
\]
and isometric conjugation by the orthogonal transport give
\[
 I(t)=I_A+\int_A^t\|\Omega(s,\cdot)\|_\infty ds
 \ \ge\|\widetilde C-C\|_\infty,\qquad
 J(t)=J_A+(t-A)I_A+\int_A^t(t-s)\|\Omega(s,\cdot)\|_\infty ds
 \ \ge\|X_u-pe\|_\infty .
\]
Here \(I_A,J_A\) bound the two respective initial defects. Indeed \((X_u-pe)_t=E(\widetilde C-C)(0,1,0)^T\). For a \(C^2\), periodic lower solution both initial defects vanish in its true frame. Numerical inlet defects must be retained when this identity is applied to an approximate inlet.

### Position matching with fixed support

Choose \(0<d<B-A\) once. Put \(g_j(u)=\partial_t^j(Z-X)(B,u)\) for \(j=0,1,2\). For a meridian development these are \(Z-X,\ T_Z-T,\ n_ZN_Z-nN\). On \([B-d,B]\), put \(s=(t-B+d)/d\) and set
\[
 Y=X+\sum_{j=0}^2d^j h_j(s)g_j,\qquad
 h_0=10s^3-15s^4+6s^5,\quad
 h_1=-4s^3+7s^4-3s^5,\quad h_2=\tfrac12s^3(1-s)^2 .
\]
Use \(X\) on the left and \(Z\) on the right. Each polynomial has a zero two-jet at zero and \(h_j^{(i)}(1)=\delta_{ij}\) for \(0\le i\le2\). Differentiation in \(u\) gives matching mixed and purely angular jets. The resulting periodic map is \(C^2\) on the material sphere, including both poles, provided the retained lower joins and true disks are \(C^2\). Its rank, image injectivity and radius of the normal tube require separate checks.

On the join define
\[
 U(t)=\sum_j d^{j-1}|h'_j(s)|\|g_j\|_\infty,\qquad
 V(t)=p(t)^{-1}\sum_j d^j |h_j(s)|\|g'_j\|_\infty .
\]
Set \(U=V=0\) outside the join in the bridge. In the original \(g\)-orthonormal material basis the difference of \(dY\) from the isometric frame map sending \(\partial_t\) to \(T\) and \(p^{-1}\partial_u\) to \(e\) has norm at most
\[
 \epsilon(t)=\sqrt{U(t)^2+(J(t)/p(t)+V(t))^2}.
\]
Consequently the relative spectral Gram error is at most \(2\epsilon+\epsilon^2\), including each of the three scalar entries. If \(\epsilon<1\) the least material singular value is at least \(1-\epsilon\). Take the supremum over both bridges and include the separate lower collar estimates. The true cap contributes zero. All estimates persist under material longitude shifts because \(p\) is independent of \(u\). Composing one entire sphere with such shifts preserves its image; a family with distinct unmarked images also needs a separate construction on the complementary piece.

Every quantity in this bound has an explicit domain. If \(l,m,n\) are periodic finite Fourier sums with radial coefficient enclosures on cells, bound \(\Omega\) there by Fourier convolution and the sum of absolute coefficient bounds, including any non-Fourier analytic cap remainder. Integrating the cell upper bounds, including the factor \(t-s\), bounds \(I,J\). For the inlet and rim, use angular derivatives of the actual traces. For example \(T_{Z,u}=p'e_Z+p m_Z N_Z\), \((n_ZN_Z)_u=n_{Z,u}N_Z-pn_Z(l_Ze_Z+m_ZT_Z)\). On the numerical bridge, \(\widetilde C\) has the additional error \(I(B)\). Unenclosed spatial samples alone do not supply these suprema. An exact isometric limit via this bound would require control of the inlet, strong curvature integral and endpoint mismatch at fixed \(d,p\) and fixed load.

### A finite \(C^2\) representative from stored positions

A frozen numerical return also defines a new, explicit closed map without assuming its stored samples solve the meridian ODE exactly. Take the interpolating real trigonometric polynomial in \(u\) of the differences \(X_i-X_0\) at every physical radial knot \(t_i\), reserving the real cosine convention for an even-grid Nyquist term. Restore the exact arclength-parametrized waist curve \(\gamma(u)\) as the additive common position. Take interpolating trigonometric polynomials for stored first radial derivatives and selected common second derivatives, set the waist first derivative equal to the cylinder axis and second derivative to zero. Interpolate the three radial jets at adjacent knots by quintic Hermite interpolation. Common jets give a \(C^2\) lower and annular position, including at the true cylinder. Apply the same fixed-width formula to this position and attach one analytically placed disk. The underlying finite map uses the exact arclength quadrature defining \(\gamma\) and the exact height integral of the spindle. Evaluation of either integral by finite floating quadrature is a numerical measurement. The interpolant's Gram error is read from its actual \(Y_t,Y_u\); applying the meridian estimate directly to it needs its own radial ODE defects.

More explicitly, the finite representation also gives a continuum enclosure using derivative and mesh bounds. On any bridge cell where \(p\ge p_0>0,\ |p'|\le P\), let \(a,b,c,d_1,e\) bound \(|Y_t|,|Y_u|,|Y_{tt}|,|Y_{tu}|,|Y_{uu}|\). For the relative entries \(G_1=|Y_t|^2-1,\ G_2=Y_t\cdot Y_u/p,\ G_3=|Y_u|^2/p^2-1\), respective Lipschitz bounds in the two material coordinates are
\[
 (2ac,2ad_1),\quad
 ((cb+ad_1)/p_0+abP/p_0^2,\ (d_1b+ae)/p_0),\quad
 (2bd_1/p_0^2+2b^2P/p_0^3,\ 2be/p_0^2).
\]
Add the products with the maximum distances to the nearest verification node to *directed* nodal bounds, splitting at all knots and the fixed join endpoints. The finite polynomial and Fourier parts can be enclosed directly in Bernstein and trigonometric arithmetic; the waist derivatives are its unit tangent and its prescribed curvature times a unit normal. The disk is exactly isometric through the material pole and does not use \(1/p_0\) there. These bounds concern the whole domain only when their ingredients are enclosed. Sampled curvature or normal-ball values measure the finite map at the sampled pairs. Upper bounds on curvature and lower bounds on the normal quotient for every pair have their own requirements.

For the actual compact material the outer seam is \(B=1.93\); the fixed join width used by the postprocessor is \(0.45\). It lies entirely beyond the protected waist and the retained \(t=0.10\) lower state. Refinement must keep this support, the physical metric and the load fixed. When a raw rim or its derivatives have large errors the construction keeps and measures the resulting strain.