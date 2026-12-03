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

### A convergent directed verification of the finite position

There is a second test for the finite representative that does not require bounding the solution of a linearized or nonlinear PDE. Use the saved angular Fourier coefficients as exact binary numbers, the shared radial quintic interpolation, the true smooth waist and the true single spindle. Split the radial coordinate at every physical interpolation knot and at \(B-d\). Each angular rectangle uses exact fractional turns, with \(u=2\pi q\). On each resulting box, evaluating the two actual position derivatives by interval arithmetic encloses their dot products and the three relative Gram entries.

For reproducibility the nonpolynomial ingredients can all be tightened. The waist kernel is \(h(v)=\exp[-1/(1-v^2)]\) on \([-1,1]\), extended by zero. With \(y=(1-v^2)^{-1}\), \(|y^{(j)}|\le c_j y^{j+1}\) for \(j=1,\ldots,4\) with \(c=(2,10,72,696)\). Differentiating \(e^{-y}\) and using \(\sup_{y>0}y^j e^{-y}=(j/e)^j\) gives \(\max(|h^{(4)}|,|(v h)^{(4)}|)<10^6\). Tabulate directed Simpson sums for \(M(x)=\int_{-1}^x h,\ P(x)=\int_{-1}^x vh\), including an error \(10^6L^5/2880\) on every panel of length \(L\). Truncate the arguments of both primitives to \([-1,1]\); both resulting functions are 1-Lipschitz. With \(s\) the angular switching abscissa, \(a=(\delta-s)/\epsilon,\ b=(\delta+s)/\epsilon\), the average of \(\operatorname{clip}(\delta-\epsilon v,-s,s)\) is
\[
 \big[sM(a)+\delta(M(b)-M(a))-\epsilon(P(b)-P(a))-s(M(1)-M(b))\big]/M(1).
\]
The linear turning contribution has its original value by evenness of the kernel. For this material \(M(1)>1/4,\ \epsilon=.04,\ |\kappa|<4\). From \(|h'|\le2,\ |h''|\le38\), the two smoothed edges give \(|\kappa'|<600,\ |\kappa''|<30000,\ |\kappa'''|<14250000\). Thus \(|(e^{i\Theta})^{(4)}|<2\cdot10^7\) in physical arclength, using \(\Theta'=\kappa\). Directed Simpson integration of the unit tangent with this fourth-derivative bound encloses the true centered waist position. For a box of angular half-width \(\delta_u\) the position and tangent vary by at most \(\delta_u\) and \((25/8)\delta_u\). Both Simpson error sums tend to zero with increasing panel counts.

On the spindle rim the height is \(\int_0^s\sqrt{1-h_0^2\sin^2 z}\,dz\), where \(|s|\le.1,\ h_0=(1+\sigma)^{-1/2}\). Integrate its binomial series through power \(K\). The absolute omitted integral is bounded by \(.1(.011)^{K+1}/(1-.011)\). All sine-power integrals follow from integration by parts. The other rim positions, frame and first angular derivatives of the three radial jets use only the explicit spindle formulas. The material radius in the bridge is obtained from integrals of polynomial or sine-of-polynomial velocities on their true fixed segments; holomorphic interval quadrature applies on a neighborhood of each compact integration path. Near a segment join, enclose the radius at any material point by its value at a known nearby parameter and the global Lipschitz constant \(|p'|\le1\).

The resulting natural interval expressions use only finitely many Fourier terms and have no variable denominator approaching zero in the bridge. In the limit of fine cells, high working precision, fine waist quadrature and sufficiently many spindle terms, their excess width tends uniformly to zero, by continuity of each finite algebraic operation on its compact range. More explicitly one may first choose precision and quadrature to bound the pointwise evaluation error uniformly, then the spatial diameters to bound the remaining interval dependency; the lower bound \(p\ge\sin(.1)>.099\) makes division uniformly continuous. The exact disks and cylindrical waist contribute zero. Hence every finite map with Gram supremum *strictly below* the target admits a finite accepted cover with suitable settings. Conversely a single rigorously enclosed physical label with any entry strictly outside the target disproves that tolerance for this map. A budget-limited unresolved rectangle is retained. Neither outcome changes the underlying metric, width or load. The inexpensive coefficient-only bound above may greatly exceed one even when a local enclosure is accurate.