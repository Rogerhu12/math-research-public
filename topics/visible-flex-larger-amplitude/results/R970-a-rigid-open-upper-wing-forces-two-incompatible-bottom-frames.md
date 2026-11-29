# R970. A rigid open upper wing on the R966 shell forces two incompatible bottom frames

Fix any \(a\in[.40,1)\), the one original \(g=R_1^*e\) of R966, and the complete lower-face field \(C_a\) specified there. No spatial \(C^2\) isometric immersion of this closed material surface can coincide with \(MR_1\) on an open subset of the connected positive-curvature, low-\(z\) upper bending wing, for *any* one Euclidean rigid motion \(M\). In particular the exact full circle band of R968, with its single chosen common crown, cannot continue isometrically over the remaining longitudinal intervals. All the exact subdomain and whole closed comparison estimates of R968 continue to hold. The proof uses equality of the metric. It supplies no numerical \(10^{-6}\) exclusion.

## The channel in the actual core, ellipsoid, and shell

Use precisely the R966 solid and functions (1) of R968. The two lower-face low-\(z\) vertices are
\[
        b_-=(.10,0,-.18),\qquad b_+=(.90,0,-.18).
\]
On the low-\(z\) transverse side there are no oblique-core constraints: for core \(x_c\) between .098 and .902 near the indicated corners and \(z_c\le-.18\), both oblique upper bounds exceed \(-.18\) strictly. Work first on the local product above the low edge, with \(x_c\) between .10 and .90. The core transverse arc has \(z_c<-.18\), and we use its upper part \(y_0>0\) strictly away from its tip and top flat edge. Its normal has \(\nu_z<0,\nu_y>0,\nu_x=0\). In the ellipsoid and sphere support offsets,
\[
 {\cal P}(P)=P+\nabla h_{\cal E}(\nu)+.10\nu+(0,.123,0),\qquad
 h_{\cal E}(\nu)=\sqrt{.010^2\nu_x^2+.018^2\nu_y^2+.062^2\nu_z^2},
\]
the added \(x\) coordinate vanishes and the added \(z\) coordinate is negative throughout this arc. Thus the resulting physical material product carries exactly \(x=x_c,\ z<-.18\), and \(q=Q=0\). This local product extends all the way to \(x=.10,.90\); it does not require the *entire* transverse section to be a product there. The support map is locally regular and globally one-to-one as proved for this actual shell in R966.

Let \(v\) be transverse arclength. With \(\gamma_1'=(\sqrt{1-p^2},p)=T_1\), \(n_1=(-p,\sqrt{1-p^2})\), \(\kappa_1=p'/\sqrt{1-p^2}\), the true original position there is \(R_1=(\gamma_1+y n_1,z)\) in the split \(XY,Z\) coordinates. Its principal curvatures in the inward normal are \(k_\Gamma>0\) and \(\kappa_1\langle n_1,n\rangle/(1-\kappa_1 y)\). On the upper side \(\langle n_1,n\rangle=-\nu_y<0\); on the open bend \(.26<x<.40\), \(p'<0\) including the interiors of both monotone easing pieces. Consequently this entire product of the open bend with the stated transverse open arc is connected and strictly positive in Gaussian curvature. It lies in the same positive wing as the matching R968 upper crown. The \(C^2\) open-set continuation on a connected strictly positive curvature component (R848, using the Darboux height regularity and elliptic unique continuation there) implies that equality with \(MR_1\) on an open subset of this component propagates to the whole product. No elliptic continuation across a zero has been used at this step. Continuity gives identical position and all Cartesian two-jets at \(x=.26\) and \(x=.40\) from the product side.

Now take either of the straight intervals \(.10<x<.26\) or \(.40<x<.90\). Here \(p\) is constant, so \(g=dx^2+dv^2\) on the same transverse subarc. Each original embedding \(R_1\) is a true spatial cylinder with its sole curvature \(k_\Gamma>0\). Extend the restriction of the competing immersion on this rectangle a little past its bend-side edge by the *straight-cylinder extension* of \(MR_1\) in these flat labels. The jets there match, since \(p'=0\) at the edge. This is a \(C^2\) isometric immersion of a Euclidean rectangle. The flat developability theorem gives at any nonaffine point a straight material segment through it to both sides of the boundary on which the full gradient is constant. Here one may use P. Hornung, *Fine level set structure of flat isometric immersions*, Arch. Rational Mech. Anal. 199 (2011), 943–1014, [original publication record](https://researchportal.bath.ac.uk/en/publications/fine-level-set-structure-of-flat-isometric-immersions/). Its zero-area normal-image hypothesis in the \(C^1\) formulation follows here by the area formula for the \(C^1\) normal map of the \(C^2\) flat immersion. At a point in the artificial cylinder strip the kernel of the true second form is exactly the \(x\) direction. The guaranteed complete segment therefore travels along constant \(v\) across the original prism all the way to \(x=.10\) or .90. Applying this to every \(v\) in the selected open arc and integrating the constant gradient gives the single actual position \(MR_1\) on the whole straight product. This rules out changing the placement after an intervening planar patch. Equality through the Cartesian two-jet now reaches the entry arc of each rounded corner.

## The order and orientation of the corner degeneracy

Write \(s_c=.10-x_c\) on the left, \(s_c=x_c-.90\) on the right, \(r_c=-.18-z_c\), with \(s_c,r_c>0\) for the corner. Only those two horizontal constraints are active. The true core level is
\[
         (s_c/.002)^6+(r_c/.002)^6+(y_0/.005)^2=1.                     \tag{1}
\]
On a compact subarc of the incoming upper side choose \(r_c>0,y_0>0\) bounded away from zero. The boundary and support maps are one-sided real analytic up to \(s_c=0\). In particular \(|\nu_x|=s_c^5 b(s_c,r_c)\) with \(b\) positive analytic, so the actual material distance in \(x\) beyond the prism edge is \(s_c+O(s_c^5)\), not an extrapolated core coordinate. The Hessian of the defining level has diagonal entries proportional to \(s_c^4,r_c^4,1\); its gradient in the first direction is \(O(s_c^5)\), and in the other two directions at least one entry is nonzero uniformly. The implicit-surface Gaussian curvature is \((\nabla L)^T\operatorname{cof}(D^2L)\nabla L/|\nabla L|^4\) for the level function \(L\). The two terms involving its last two gradient components thus have a strictly positive joint coefficient multiplying \(s_c^4\), while the first term is \(O(s_c^{10})\). In particular \(K_{\rm core}=s_c^4 A_0\) with positive analytic \(A_0\) to the entry arc.

The support offsets preserve the normal and multiply the oriented area by the positive determinant of \(I+(D^2h_{\cal E}+.10 I)W_{\rm core}\) on its tangent plane. This follows directly by differentiating \({\cal P}\) on the plane. Since the Gaussian curvature is the signed Jacobian of the normal map relative to area, the material surface has the same finite order \(s_c^4\) with a positive analytic factor. At the left corner \(p=q=0\), and at the right \(p=-.80,\ q=0\); throughout the full corner \({\cal P}\) displaces \(x\) farther toward the corresponding outside and \(z\) farther down. Hence \(R_1\) is a *single rigid material motion* there. These true metric and curvature statements remain valid in \(g\). On the whole open quadrant of (1) its defining Hessian is positive definite; it follows that \(K>0\) on the whole supported quadrant including its interior points with \(y_0=0\). The quadrant surface is connected. Its two graphs \(y_0=\pm.005\sqrt{1-(s_c/.002)^6-(r_c/.002)^6}\) are connected through their boundary with both coordinates positive and \(y_0=0\); here their union is the smooth regular level (1). On its **lower** branch take \(s_c,r_c\downarrow0\). Its unit normal tends to \(-e_y\), and its actual supported points tend to \(b_-\) or \(b_+\), respectively. The whole convex corner therefore connects the upper entry to the prescribed true bottom, if equality enters across that finite-order seam. We verify that last uniqueness step precisely next.

## One-sided uniqueness through this rank-one positive boundary

The entry arc, at fixed \(x_c=.10\) or .90, is a geodesic in the original material metric: it is a plane unit-speed section of the cylinder and its acceleration is normal to the cylinder, hence also to the adjacent regular supported corner by common first jets. On the corner side choose at one point a transverse unit-speed surface geodesic, normal to the entry arc, with arclength \(s\) increasing into the corner. Shoot unit-speed geodesics orthogonally from this initial transverse geodesic, using \(v\) along the shot. The shot at \(s=0\) is precisely the geodesic entry arc. On a smaller one-sided box the metric is
\[
      dv^2+H(s,v)^2ds^2,\qquad H(s,0)=1,\quad H_v(s,0)=0.
\]
The initial conditions follow from unit speed and zero geodesic curvature of the launching transverse geodesic. The original core and support metric has an analytic one-sided extension so this chart and the needed estimates are regular. The coordinate \(s_c\) is a defining function for the same seam with nonzero transverse derivative, hence \(s_c=s\,b_1(s,v)\) with \(b_1>0\). Accordingly \(K=s^4 A(s,v)\) with \(A>0\) analytic. The transverse Jacobi equation \(H_{vv}=-K H\) gives \(H-1,H_v=O(s^4)\), \(H_s=O(s^3)\), also after differentiation in \(v\). These estimates refer to this actual chart; they do not replace the physical corner by a symmetric model.

Choose a fixed unit height direction close enough to the common spatial normal at a selected entry point. For both immersions the height \(z\) has \(z_{vv}\ne0\) throughout a smaller one-sided box because the seam has nonzero true radial curvature and \(v\)-lines are geodesic. Their common first and second jets give the same Legendre boundary chart. Put \(p=z_v,\ Z=z-pv\), so \(v=-Z_p\). In this box \(Z\) is \(C^2\) up to the seam even if the competitor is only \(C^2\). In coordinates \(s,v\) the height's covariant Hessian entries are \(z_{ss}-(H_s/H)z_s+HH_v z_v,\ z_{sv}-(H_v/H)z_s,\ z_{vv}\). Its determinant is \(K H^2(1-z_v^2-z_s^2/H^2)\) by the height-normal decomposition and the Gauss equation. In the actual Legendre coordinates this yields
\[
 Z_{ss}+2B Z_{sp}+C Z_{pp}=D,\qquad B=(H_v/H)Z_s,\quad
 C=B^2+KH^2(1-p^2-Z_s^2/H^2),\quad D=(H_s/H)Z_s-HH_v p.              \tag{2}
\]
All metric coefficients on the right are evaluated at \((s,-Z_p)\). The normal height component squared stays separated from zero by the choice of direction. Subtract the smooth reference equation, using the competitor's first jet in the principal coefficients. The difference \(V\) satisfies
\[
 V_{ss}+2B V_{sp}+C V_{pp}=l_sV_s+l_pV_p,
\]
where \(|l_s|+|l_p|\le C_1s^3\). Indeed varying \(Z_s\) or \(v=-Z_p\) in \(B,C,D\) costs at most \(O(s^3)\), and the reference Hessian is bounded. In particular there is no differentiated second derivative of the competitor. The \(C^1\) principal coefficients satisfy
\[
 B=O(s^4),\quad B_s=O(s^3),\ B_p=O(s^4),\quad
 C=s^4 A_2,\quad A_2>c>0,\quad A_2\in C^1,\quad C_p=O(s^4).
\]
Thus this is the positive-side finite-order estimate of R944/R948 with order four. For clarity we spell out the weighted uniqueness estimate here. Let \(P=\operatorname{div}(\mathsf A\nabla)\), \(\mathsf A=\left(\begin{smallmatrix}1&B\\B&C\end{smallmatrix}\right)\), and move the derivatives of \(\mathsf A\) to the right in the equation; their coefficients are still \(O(s^3)\). Center the lateral coordinate as \(p=0\) (subtracting its center only in the weight), and choose \(\varphi=s-Ms^2+\eta p^2\) with fixed \(M>1,\ 0<\eta<1\). Put \(L=\mathsf A\nabla\varphi,\ Q=\nabla\varphi\cdot L\). For a test \(f\) with zero value and gradient on \(s=0\) and compactly supported on all the other sides, \(h=e^{-\lambda\varphi}f\). The cross product in
\[
 e^{-\lambda\varphi}Pf=Ph+\lambda^2Qh+2\lambda L\cdot\nabla h+
                  \lambda(\operatorname{div}L)h
\]
between \(Ph+\lambda^2 Qh\) and \(2\lambda L\cdot\nabla h\) integrates to
\[
 2\lambda\int\langle {\cal M}\nabla h,\nabla h\rangle
       -2\lambda^3\int \operatorname{div}(QL)\,h^2,\quad
 {\cal M}=(\operatorname{div}L)\mathsf A+
   (L\cdot\nabla)\mathsf A-\mathsf A(DL)^T-(DL)\mathsf A .
\]
This follows by one integration by parts in each derivative of \(Ph\); it uses only first derivatives of the principal coefficients and the vanishing boundary data. With \(p,s\) small, \(L_1=1-2Ms+O(s^4|p|), L_2=O(s^4)\). Hence \({\cal M}_{11}=2M+o(1)\), \({\cal M}_{22}=s^3(4 A_2+O(s))\), \({\cal M}_{12}=O(s^3)\), and \(-\operatorname{div}(QL)=6M+o(1)\). The mixed entry squared divided by \(s^3\) tends to zero. The bounded \(\lambda(\operatorname{div}L)h\) term costs \(O(\lambda^2)\|h\|_2^2\), which is absorbed. It follows, after decreasing the box, that \(\|e^{-\lambda\varphi}Pf\|_2^2\) controls a fixed positive multiple of
\[
     \lambda\int (|h_s|^2+s^3|h_p|^2)+\lambda^3\int |h|^2 .
\]
The first-order terms \(O(s^3)\nabla f\) are absorbed for large \(\lambda\). The integrations are valid for \(C^2\) functions and \(C^1\) coefficients; the boundary terms at \(s=0\) vanish directly. For \(f=\chi V\), take the cutoff one near the base center. On the upper cutoff support \(s\) stays away from zero; on the lateral cutoff support \(|p|\) does. Choose a box with \(s-Ms^2\ge s/2\), so all commutators are supported where \(\varphi\ge d>0\). The estimate and \(\lambda\to\infty\) give \(V=0\) on a smaller positive one-sided neighborhood with \(\varphi<d/2\). Undoing the partial Legendre transform gives equality of the material height. Three independent height directions in the allowed cone give equality of the entire immersion on an open corner subset. The argument applies independently at both ends. It uses no smoothness assumption on an unknown frame beyond that furnished by a spatial \(C^2\) immersion.

Within each connected positive quadrant the R848 interior continuation now propagates the *same* physical \(M\) throughout, including to all sequences tending to its lower vertex. By continuity in one common material chart, the derivative of the competitor at that vertex is the derivative of \(MR_1\) on its whole tangent plane. The prescribed bottom face, whose interior also approaches the same vertex and has the same horizontal tangent plane, gives there the exact derivative of \(C_a\).

## The two incompatible frames and the remaining boundary problem

Let \(O\in O(3)\) be the linear part of \(M\). At \(b_-\) both the original and the moving bottom fields have ordered fields \(e_X,e_Z\) on the two independent material directions \(x,z\). Hence \(Oe_X=e_X,\ Oe_Z=e_Z\), even if reflection is allowed. At \(b_+\) the same two constraints read
\[
 O\bigl(.60\, e_X-.80\,e_Y\bigr)
      =\sqrt{1-.64a^2}\,e_X-.80a\,e_Y,\qquad O e_Z=e_Z .
\]
Taking the inner product with \(e_X\) gives \(.60=\sqrt{1-.64a^2}\), impossible for every \(a<1\). No choice of translation, of the rest of the spatial shape, or of another proper or improper rigid placement at the second vertex can repair the single \(O\) already transmitted from the one connected bending wing. At \(a=1\) both equations hold. The contradiction does not use the width or curvature bound of the local R968 band, the width of a motion in time, or a global reach test.

An exact candidate with the complete prescribed R966 face must therefore vary the physical second form on every open subset of this upper positive component at every nonzero phase. If an open subset had the original second form in an oriented convention, the local fundamental theorem would give a rigid placement there (opposite orientation is covered by reflection), which was just excluded. Conversely this necessary variation does not construct the missing upper component. A subsequent shoulder calculation must propagate an actually changing two-dimensional upper field and its physical end frames; choosing a new independent crown pose at each longitudinal station does not define such a field. For the approximate metric criterion, convergence of metric values alone gives neither convergence of Gaussian curvature nor a quantitative version of the propagation estimates. R970 rules out this prescribed exact continuation only.
