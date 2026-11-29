# R989. Every continuous matched-rim branch of the small R985 torus has only order-epsilon whole-image displacement

For the R985 doubled-band input, one can and here does choose the admissible translation direction \(e\) in the vertical \(xz\)-plane of R961's mirror (or in a sufficiently small open neighborhood of such a choice). Then there are constants \(C,\epsilon_0>0\), determined by the one fixed donor, such that **every** continuous branch of exact isometries in the R985 boundary architecture starting at its true initial placement obeys
\[
  \sup_t d_H(F_t(M),F_0(M))\le C\epsilon,\qquad 0<\epsilon<\epsilon_0 .
\]
This is a bound on the entire images in the frame of the fixed grip. It does not assume that the competing placements are near a perturbative expansion, solve R983 by its small-data iteration, have differentiable time parameter, or have a particularly signed second form. The relative upper end motion in fact stays \(O(\epsilon^2)\). Thus for all sufficiently small fixed inputs in this family even an exact solution of both R985 characteristic returns would miss the normalized macroscopic held distance. The result also gives an explicit dependence on an allowed positive metric tolerance, stated separately below.

## The actual fixed data and four independent obstruction functions

On one of the two translated copies use the actual physical ruling labels \((s,u)\), where the unchanged ruled reference is \(X(s,u)=\alpha(s)+uN(s)\), \(N=B'\), \(\alpha'=vT\), \(T=N\times B\). Write the two prescribed rim curves as \(\gamma_i(s)=\alpha(s)+u_i(s)N(s)\), with one fixed and the other moving by a single rigid motion \(Q(y)=Ry+d\) constrained by \(Re=e\). This is exactly the condition that the same upper connector fits the copies separated by \(d_* e\); distinguish the fixed copy separation \(d_*\) from the moving translation \(d\) in \(Q\). The two optical boundary values in R985 give smooth \(u_i(s)\) strictly ordered with a uniform positive gap. Write \(L(s)=|u_1-u_0|\), \(\zeta=\operatorname{sign}(u_1-u_0)\), so \(\gamma_1-\gamma_0=\zeta L N\). The unchanged lower and rigid upper connectors include both true rims with their specified material labels. When the two returns vanish these properties hold on the whole surface, independently of how they were obtained.

Choose \(e\) as in R985 with the following additional exact condition. The original \(O(x,y,z)=(x,-y,z)\) gives \(N(-s)=-O N(s)\) and makes \(v\) even. Thus \(\int vN\,ds\) is parallel to the \(y\)-axis (including the possibility of zero). Take \(e\) in the \(xz\)-plane near the vertical. Since \(B\) is strictly in the upper hemisphere, the required positive transversality of \(e\) is open. On the selected constant-\(v\) great-circle subarc of R985, choose the interior station where \(N\) has a nonzero projection onto the \(xz\)-plane. Such a point exists because \(N\) turns through a nonconstant arc in a two-dimensional plane there. Avoid the at most two nearby choices in the unit \(xz\)-circle orthogonal to that projection. This simultaneously gives \(e\cdot N(s_*)\ne0\) for the original genuine tilt control, \(e\not\parallel T(s_*)\), and \(e\cdot\int vN=0\). The station integrals here always use the original spherical arclength \(ds\), with a full period wherever its origin is placed.

For \((d,t)\in\mathbb R^3\times\mathbb R\), set
\[
  f_{d,t}(s)=\zeta N(s)\cdot[d+t\, e\times\gamma_1(s)]
            =\zeta N(s)\cdot[d+t\, e\times\alpha(s)] .                \tag{1}
\]
Every such function has zero integral: \(\int N=0\) by periodicity of \(B\), and
\[
      \int\gamma_1\times N\,ds
        =\int\alpha\times B'\,ds=-\int v T\times B\,ds=\int vN\,ds .
\]
Here \(T\times B=-N\); this calculation uses the true changing station positions, not a rigid body fit to finitely many rim points.

These four real functions are independent. On the reserved great-circle station interval one has \(\alpha(s_*+h)=P+v_*hT_*\) and
\(N(s_*+h)=N_*\cos h-B_*\sin h\). If \(f_{d,t}\equiv0\), use the independence of \(\cos h,\sin h,h\cos h,h\sin h\) on this genuine interval. The two coefficients of \(h\) give \(t(e\times T_*)\perp N_*,B_*\), so \(t=0\) since \(e\not\parallel T_*\). The two constant coefficients now force \(d\parallel T_*\). A different great-circle station arc with nonparallel constant \(T\) forces \(d=0\). R961 has such arcs in either of its vector-closing groups because the projected \(T_{xz}\)'s positively span a plane; \(N\) sweeps the whole local two-dimensional perpendicular span on any open great-circle subarc. This second argument needs no constant speed there.

Fix length units once and use any Euclidean norm on these four coordinates. A nonzero continuous mean-zero function takes both signs. Therefore the actual number
\[
       c_0=\min_{|(d,t)|=1}\ \max_{s} f_{d,t}(s)
\]
is strictly positive by the just proved injectivity and compactness. The same strict max bound persists for a sufficiently small change of \(e\) by continuity, although the exact mean-zero calculation was for the chosen \(xz\) direction. No uniformly large numerical value of \(c_0\) across different donors is assumed.

## All relative poses and all full images

In the actual fixed initial \(F_0=X+\epsilon W_0+\epsilon^2U_2\) on this band, both corrections are zero in the rim collars and have uniformly bounded spatial derivatives. Its true length of the \(s\)-fixed material radial interval satisfies, uniformly in \(s\),
\[
       L(s)\le \ell_0(s)\le L(s)+C_1\epsilon^2 .                     \tag{2}
\]
Indeed the leading derivative in \(u\) is the constant unit \(N(s)\). The linear term in the integrated speed is zero because it is the endpoint difference of the component of the perturbation along this same constant vector. The second derivative of the Euclidean norm is uniformly bounded in a fixed neighborhood of a unit vector, giving (2); the lower bound is the fixed true endpoint chord. The same proof applies on the translated copy. This integrated estimate is unrelated to any numerical mesh.

For a true isometry the world image of that radial material interval has the very same length \(\ell_0(s)\). In particular its new endpoint difference \(\zeta L N+V(s)\), \(V=(R-I)\gamma_1+d\), obeys
\[
           2\zeta L N\cdot V+|V|^2\le C_2\epsilon^2 .
\]
All fields in this inequality use the same material labels; \(L\) has fixed positive lower and upper bounds. Near the identity write \(R\) as rotation through the unique small real angle \(t\) about \(e\); orientation is positive along a continuous branch issuing from the identity. Uniformly in \(s\), \(V=d+t\,e\times\gamma_1+O(t^2)\). Dropping the nonnegative square, dividing by \(2L\), and maximizing in \(s\) yields
\[
                 c_0 |(d,t)|\le C_3\epsilon^2+C_4 |(d,t)|^2 .        \tag{3}
\]
Choose a fixed parameter ball of radius \(r_*<\pi/4\) small enough that \(C_4r_*\le c_0/2\). On this ball (3) forces \(|(d,t)|\le 2C_3\epsilon^2/c_0\). For sufficiently small \(\epsilon\) the latter is less than \(r_*/2\). A continuous phase starting at identity cannot first exit that ball. This argument is global in phase and does not presuppose the branch small in the interior of the surface. Continuity of the upper pose follows either from the branch specification or by evaluating the placement and an oriented first frame on the rigid connector.

For any curve of length at most \(\ell\) joining two points separated by \(c>0\), its image lies in their closed prolate ellipsoid with major diameter \(\ell\), by the triangle inequality applied to the two pieces of the path. The maximal transverse distance from the focal line is \(\frac12\sqrt{\ell^2-c^2}\), and the excess of any axial projection past either endpoint is at most \((\ell-c)/2\). Conversely every point of the focal segment is the projection of some point on the curve by the intermediate value theorem, and hence is within that same transverse bound of its image. Here \(c=L+O(\epsilon^2)\) by (3), \(\ell\le L+C_1\epsilon^2\), so the true full radial image is within \(C_5\epsilon\), in both Hausdorff directions, of the new focal segment. The latter is \(O(\epsilon^2)\) from the initial fixed focal segment because its endpoints have moved that little. Applying the same ellipsoid bound to the original radial image and taking the union over \(s\) proves a \(C_6\epsilon\) two-sided Hausdorff distance on each complete copy. On the upper connector (3) gives \(O(\epsilon^2)\) directly, and the lower connector is fixed. Taking the union gives the claimed whole-image result. The initial diameter has a fixed positive lower bound from two reference points on the lower connector. This proves the strict failure of the \(0.2D_0\) held threshold for all sufficiently small fixed \(\epsilon\), even if the exact embeddings accomplished all other conditions.

If the actual metric is within multiplicative quadratic-form error \(\eta\) of \(g_0\), the same argument applies with the material length upper bound \(\sqrt{1+\eta}\ell_0\). For all sufficiently small \(\epsilon^2+\eta\), (3) instead bounds the full pose by \(C(\epsilon^2+\eta)\) and the full held distance by \(C\sqrt{\epsilon^2+\eta}\). The donor-dependent constants have not been certified strong enough to exclude the numerical tolerance \(10^{-6}\) at every other fixed amplitude. In particular this is not a universal rigidity theorem for the weaker assumption that only some open grip is fixed, nor does it exclude a different reference with genuinely precurved radial material of finite length reserve.

The immediate new-input requirement is to preserve a physical source of macroscopic displacement as the reference accuracy improves. R988 (full fixed reference and geometry, Git blob `46583c7c00e6d253ab0fad8cf4c75a9d2ad4a37d`) takes a different actual closed sphere with a finite moving bottom and material-axis sliding at both ends; its incoming and outgoing end data are not related to the R985 rigid translation architecture. On its lower constant chart \(g=du^2+[1+y(u)\beta'_1(x)]^2 dx^2\), the early region with \(y''>0,\ \beta'_1>0\) has \(K=-y''\beta'_1/(1+y\beta'_1)<0\), whereas the shoulder after the actual transverse extremum has \(K>0\). Its longitudinal coordinate terminates in two real caps. Hence the negative-curvature full-period Volterra result here cannot be pasted onto the entire R988 shoulder. A different closed reference with two nonstraight elliptic meridional returns and distinct fixed and vertically translating planar connectors is developed separately. It keeps a finite all-angle radial length surplus at its macroscopic end displacement. A new full metric solve on that input, or an honest treatment of the physical mixed-type R988 edges, is still required. No numerical run was used.
