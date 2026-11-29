# R150 supplement: an exact held negative-curvature annulus with visible Hausdorff travel and uniform reach

**Status.** Proved for a compact annulus with two boundary components. In the scale below its initial diameter is \(D<4.000002\), a fixed closed grip with interior has diameter at least \(1\), its endpoint Hausdorff distance exceeds \(0.3186\), its two endpoint images are noncongruent even allowing reflections, and every image has reach at least \(0.13\), including at its boundary. This supplies an exact fixed-metric body with margins over the requested three ratios. Its two actual boundary curves still need a common-metric completion before it gives a closed-surface result.

## The body and its exact periods

Define \(P(x)=(1-x^2)_+^3\) for \(|x|\le1\), zero otherwise. On the \(\phi\)-circle, repeat each of the following bumps with period \(\pi\), using its indicated center and full support width. Set
\[
 \beta=.20+.0001 P\!\left(2(\phi-.10)/.10\right)
                 +.16 P\!\left(2(\phi-.90-1.05t)/1.25\right),\qquad 0\le t\le1.
\]
The supports of the fixed and moving bumps and their distinct repeats are disjoint. Let
\[
 d=(\cos\beta\cos\phi,\cos\beta\sin\phi,\sin\beta),\qquad
 V=|d_\phi|=\sqrt{\cos^2\beta+\beta_\phi^2}.
\]
Use spherical arclength \(\sigma=\int_0^\phi V\,d\phi\), \(T=d_\sigma\), \(B=d\times T\). The length \(\Lambda=\int_0^{2\pi}V\,d\phi\), the integral \(J=\int_0^{2\pi}\sin\beta\, V\,d\phi>0\), and \(I=\int_0^{2\pi}\cos^2\beta\,d\phi\) are independent of \(t\): each integral equals its constant-latitude value plus the separate local contributions of the fixed and translated bumps. The second half-turn cancels horizontal components of the two vector integrals \(\int d\,d\sigma\) and \(\int B\,d\sigma\); their vertical components are \(J,I\), respectively. In the latter identity \(B\,d\sigma=d\times d_\phi\,d\phi\).

Put \(A=-I/J\) and integrate \(\alpha_\sigma=A d+B,\ \alpha(0)=0\). Its full spatial period vanishes exactly. Fix \(U=10^8\). With material variables \(\sigma\bmod\Lambda,\ 1\le v\le2\) put
\[
 F_t(\sigma,v)=\alpha_t(\sigma)/U+v d_t(\sigma).
\]
These \(C^2\) maps depend continuously on \(t\) in \(C^2\); this follows directly from the \(C^2\) bump, the positive speed, and the integral for \(\alpha\). Their common metric is
\[
 g_{\sigma\sigma}=v^2+(A^2+1)/U^2,\qquad g_{\sigma v}=A/U,\qquad g_{vv}=1 .
\]
It is positive definite. The closed material sector corresponding initially to \(.18\le\phi\le.23,\ 1\le v\le2\) is fixed pointwise: the profile and its arclength and spatial primitives from \(0\) agree on the whole preceding interval at every time. This sector has interior and contains a straight unit generator.

## Explicit size estimates

Since \(|P'|\le96/(25\sqrt5)\), \(|P''|\le6\), the disjoint supports give
\[
 .20\le\beta\le.36,\quad |\beta_\phi|<.45,\quad |\beta_{\phi\phi}|<2.46 .
\]
Here and below all pointwise derivative bounds include the endpoints by continuity. We have \(V<1.1,\ |d_{\phi\phi}|<4.6,\ |A|<6\), the last by \(J\ge2\pi\sin(.2)\cos(.36)\). From \(\alpha_\phi=AVd+d\times d_\phi\) and \(|V_\phi|\le|d_{\phi\phi}|\) we obtain \(|\alpha|,|\alpha_\phi|,|\alpha_{\phi\phi}|<50\). Write \(e=50/U=5\,10^{-7}\). Thus \(D\le4+2e\).

The moving peak at time one is at \(\phi=1.95,\ \beta=.36\). Its unit direction is at spherical distance at least \(.16\) from the entire initial direction curve. Within longitude distance \(.22\) of this peak the initial latitude is \(.20\). At longitude distances between \(.22\) and \(\pi/2\), the distance from the peak to the corresponding meridional plane is at least \(\arcsin(\cos(.36)\sin(.22))>.20\). At larger longitude distance the dot product with the peak is at most \(\sin^2(.36)\). The peak at \(v=2\) consequently has distance at least \(2\sin(.16)-2e>.3186\) from the initial annulus (directions at obtuse angles give distance at least \(2\) before the \(2e\) correction).

## Uniqueness of a closest point through distance \(0.13\)

This also proves global embeddedness. Work with \(\phi\) at a single time. Suppose \(\operatorname{dist}(x,F_t)\le.13\). At every minimizing \((\phi_i,v_i)\) one has \(|x-v_id(\phi_i)|<.131\), so \(.869<|x|<2.131\) and the spherical distance of \(d(\phi_i)\) to \(w=x/|x|\) is less than \(\arcsin(.131/.869)<.152\). Write \((\psi,b)\) for the longitude and latitude of \(w\). Then \(|b-\beta(\phi_i)|<.152,\ .048<b<.512\), and \(|\psi-\phi_i|<.17\) in one common longitude chart. For the last bound project onto the normal of the meridional plane through \(w\), using \(\cos\beta_i|\sin(\psi-\phi_i)|\le\sin(.152)\) and the positive cosine branch implied by the small spherical distance.

If there were two distinct minimizing longitudes, consider the short interval between them, of length at most \(.34\). Throughout it \(|\phi-\psi|\le.17\) and \(|b-\beta(\phi)|<.19\), the latter by linear interpolation and the remainder \(2.46(.34)^2/8\). Put
\[
 h=w\cdot d=\sin b\sin\beta+\cos b\cos\beta\cos(\phi-\psi).
\]
The bounds give \(h>.967\) from \(1-h\le((b-\beta)^2+(\phi-\psi)^2)/2\), and \(|h'|^2\le V^2(1-h^2)<.080\). Twice differentiating in \(\phi\) gives the uniform one-sided estimate
\[
 h''\le-\cos(.512)\cos(.36)\cos(.17)+2\sin(.36)(.45)\sin(.17)
       +2.46[\sin(.19)+\sin(.36)(1-\cos(.17))]<-.26 .
\]
The omitted term \(-(\beta')^2h\) is nonpositive.

For the cone \(vd\), minimize squared distance over \(1\le v\le2\) at each fixed \(\phi\). Write \(q_0=|x|h\). On its three branches the minimized square is either \(|x|^2-q_0^2\) or \(|x|^2+j^2-2j q_0\) for \(j=1,2\). All three functions have second derivative \(>.24\) on the interval: the interior branch uses \(h'^2+hh''<.080-.967(.26)<-.17\).

For the actual annulus replace \(x\) in these three functions by \(Z=x-\alpha/U\), and \(q_0\) by \(q=Z\cdot d\). The minimizing \(v\) is \(q\) clipped to \([1,2]\). Each second derivative changes by less than \(100e\). Indeed \(|(q-q_0)^{(j)}|\le(1,2.1,8)_j e\) for \(j=0,1,2\); \(|q_0|<2.14,\ |q_0'|<2.36,\ |q_0''|<9.85\); and \(|(|Z|^2)''|<5e\). These estimates suffice by the product rule. The clipped objective is \(C^{1,1}\), since its branches have matching first derivatives at \(q=1,2\). Its second derivative is bounded below by \(.24-100e>0\) almost everywhere, including on a threshold set up to a null set (the agreeing branches there have equal second derivatives almost everywhere on that set). Strict convexity excludes two minimizing longitudes. At a fixed longitude the radial line segment has a unique minimizer.

In particular distance zero cannot have two parameter representatives, so the compact immersion is embedded. Every point at distance less than \(.13\) has a unique nearest point. This proves the claimed reach as a closed subset of Euclidean space, including both boundary curves.

## Noncongruence

It is convenient to multiply the coordinates by \(U\) and write \(u=Uv\). With \(\kappa\) the signed geodesic curvature of \(d(\sigma)\) on the unit sphere, \(T'=-d+\kappa B\). For \(X=\alpha+u d\) the unit normal can be chosen as \((T-uB)/\sqrt{1+u^2}\), and \(K=-1/(1+u^2)^2\). The two boundary components have different intrinsic curvature values. A congruence must take the outer boundary to the outer boundary. At fixed \(u=2U\) its speed in \(\sigma\) is the constant \(\sqrt{A^2+1+u^2}\), and
\[
 |X_{\sigma\sigma}|^2=(A-\kappa)^2+u^2(1+\kappa^2).
\]
On the plateaus \(\kappa=\tan(.20)\). On the interior of each bump the boundary curvature cannot take this plateau value on any open subarc. Otherwise the displayed nonconstant quadratic would make \(\kappa\) constant on that subarc and analyticity in the bump interior would make it constant throughout the bump. At the ends its value is the plateau value. Uniqueness for the spherical Frenet system, starting with the plateau endpoint tangent, would give the unchanged latitude throughout, a contradiction.

Thus the maximal open plateau arcs at this curvature value are detected by the unlabelled outer boundary. Per half-period their longitude lengths are \(\{.125,\pi+.05-1.525\}\) initially and \(\{1.175,\pi+.05-2.575\}\) finally, with unequal multisets. Their spatial arclengths are these same numbers times the common factor \(\cos(.20)\sqrt{A^2+1+u^2}\). This excludes congruence including reflections. Compactness of the orthogonal group and boundedness of translations in any Hausdorff-approximating sequence then give \(\delta_{\rm E}>0\).

The fixed sector has strictly negative Gaussian curvature, so its open part cannot lie in a plane. It contains four affinely independent fixed points and its pointwise stabilizer in the full Euclidean group is trivial. The Hausdorff comparison therefore uses the actual held positions. Dividing by the displayed upper bound on \(D\) gives \(\delta_{\rm hold}/D>.07964\), \(\operatorname{reach}/D>.03249\) throughout the family and \(\operatorname{diam}F_0(H)/D>.24999\).

The curves \(X(\sigma,U)\) and \(X(\sigma,2U)\) are genuine moving boundaries. The formulas above impose no cap metric or cross-boundary period.
