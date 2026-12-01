# R938. Genuine normal motions strictly decrease the whole-time uniform Gram defect on both negative-curvature rings

Use [the two macroscopic rings](R938-two-macroscopic-negative-curvature-rings-with-exact-parallel-lengths-and-common-area.md) and their fixed initial metric \(g\). There exists a new, continuous closed-surface family starting at exactly that initial immersion, with the same original area element at every material point and time, for which
\[
 \max_{\text{both entire rings},\,0\le s\le1}
 \|g^{-1/2}(G_{\rm new}-g)g^{-1/2}\|_{\rm op}
 <
 \max_{\text{both entire rings},\,0\le s\le1}
 \|g^{-1/2}(G_{\rm old}-g)g^{-1/2}\|_{\rm op}.
\]
The perturbation moves the actual image normally at **every** old maximizer. Its tangential derivative there is isotropic. The strict first-order improvement of anisotropy uses the two unequal actual physical principal curvatures. The construction preserves both endpoint amplitudes, reach \(>.1D\) at every time, the entire initial negative-curvature budget, the exact belt, both Cauchy collars and both Bonnet patches. This strict decrease has no claimed size relative to \(10^{-6}\) and gives no estimate for the deep cap maximum.

## Locate every active pose and material point

Write \(\theta\) for lifted normal angle based at a common symmetric minor extremum, and \(U_s(\theta)\) for arclength from that extremum. The defining Minkowski support interpolation gives \(\rho_s=1+s(\rho_1-1)\), hence
\[
 U_s(\theta)-\theta=s[U_1(\theta)-\theta].
\]
The ring's attained dimensionless shear in the prescribed material marking is therefore
\[
 e=s\,[U_1(\theta)-\theta]\,
       \frac{b'(z)}{(1+b(z))\sqrt{1+b'(z)^2}},
\]
in agreement with the explicit material coordinate transformation. At each \((s,z)\) all angles occur. In the initial material orthonormal frame the physical differential in the orthonormal angular and meridian directions has matrix \(D=\bigl(\begin{smallmatrix}1&e\\0&1\end{smallmatrix}\bigr)\). Reflection gives the same singular values on the lower ring. Each Gram determinant is one; the operator defect is \(\lambda_+-1\), with \(\lambda_+\) the greatest eigenvalue of \(D^TD\), strictly increasing with \(|e|>0\).

The two nonconstant analytic periodic factors in angle and height are nonzero somewhere, and their absolute positive maxima occur at finitely many points on the compact intervals (the height function extends analytically past the endpoints). Thus the entire positive maximum occurs only at shape time \(s=1\), at a finite set of true material points in the interiors of the rings. At each maximum,
\[
 \rho_1=1,\qquad (1+b)b''=b'^2(1+b'^2),\qquad b'\ne0 .
\]
For an upper-ring normal chosen radially outward, with \(II_{ij}=\partial_i\partial_j F\cdot N\), the principal curvatures in the angular and meridional directions are
\[
 k_a=-[(\rho_1+b)\sqrt{1+b'^2}]^{-1},\qquad
 k_m=b''/(1+b'^2)^{3/2}.
\]
The displayed directions are principal because the horizontal tangent is perpendicular to the normal section and the mixed second coefficient in the unshifted \(U,z\) coordinates vanishes. At every maximizer \(k_m=-b'^2 k_a\); in particular \(k_a\ne k_m\) and \(H=k_a+k_m\ne0\), since \(|b'|\le4B\pi/l<1\). The reflected lower ring gives the same test after the reflected choice of normal.

## A physical area-neutral velocity at all peaks

For a physical variation \(\dot F=dF(V)+fN\) the exact first variations are
\[
 \dot G=\mathcal L_VG-2fII,\qquad
 \dot{dA_G}=(\operatorname{div}_G V-Hf)dA_G .
\]
At each maximizer prescribe \(V=0\) and the intrinsic derivative \(\nabla^G V=(Hf/2)I\), with \(f=\pm1\) to be selected. Then \(\dot G=f(HG-2II)\), whose relative trace is zero. Let \(v\) be a unit top eigenvector of \(D^TD\), and let \(w=Dv/\sqrt{\lambda_+}\) be its physical unit tangent. In the principal angular and meridional basis \(w\) is the top eigenvector of \(DD^T=\bigl(\begin{smallmatrix}1+e^2&e\\e&1\end{smallmatrix}\bigr)\). Direct diagonalization gives
\[
 w_a^2-w_m^2=|e|/\sqrt{4+e^2}>0,\qquad
 \dot\lambda_+=f\lambda_+(k_m-k_a)(w_a^2-w_m^2).
\]
The latter follows by projecting \(\dot G\) on \(v\); the eigenvalue is simple at every peak. Select the sign of \(f\) to make this derivative strictly negative at each. A tangential isotropic dilation alone contributes a multiple of \(G\). The trace-free rate here is proportional to the anisotropic second fundamental form and uses nonzero **normal image motion**, with no tangential shear prescribed at the peaks.

Choose mutually disjoint material coordinate disks around all peak labels. On each disk at \(s=1\), choose a smooth compactly supported vector field \(V\) with the specified value and derivative at the center by cutting off the prescribed linear field in centered coordinates. Narrow the disks and shorten the terminal time neighborhood so that \(H\ne0\) throughout them. Extend \(V\) smoothly in \(s\), with a time cutoff identically one at \(1\) and zero before that neighborhood. Set \(f=\operatorname{div}_G V/H\) there and extend by zero. This realizes every prescribed jet, including each nonzero normal component, and leaves the area element stationary pointwise on the **entire surface**.

## Exact area and the strict uniform inequality

Use a small amplitude \(\tau\) and the preliminary positions \(F+\tau[dF(V)+fN]\). In each selected disk add an independent normal increment \(t\,\chi N\), where \(\chi\) is smooth of compact support and \(\int\chi H\,dA_G\ne0\). Its derivative on the disk's total area is \(-\int\chi H\,dA_G\). The implicit function theorem gives a smooth choice \(t(s,\tau)=O(\tau^2)\) making the total area of that disk precisely its initial material area. The estimate is uniform on a compact terminal time neighborhood since the area derivative in \(\tau\) vanished everywhere; outside the active neighborhood use zero. A smooth cutoff for \(V\), supported strictly inside the parameter neighborhood where the scalar area derivative is nonzero, makes these families agree smoothly.

The resulting area forms agree near each disk boundary and differ inside by \(O(\tau^2)\) smoothly with integral zero. Apply relative Moser separately on each disk, using a compactly supported divergence primitive depending linearly on the density difference; equivalently extend the density difference to a compactly supported equal-integral pair in a coordinate rectangle about the supports and integrate in its two coordinates. The flow is the identity through first order in \(\tau\) and fixes a neighborhood of the disk boundary. This restores the full pointwise material area everywhere without modifying any first-order calculation above.

Finally take small neighborhoods in ring material and time around the finitely many old maximizers. On them the top eigenvalue remains simple and its derivative in \(\tau\) stays strictly negative, uniformly after possibly shrinking the neighborhoods and the allowed positive amplitude. The complementary compact set has a strict gap below the old maximum, preserved for sufficiently small \(\tau>0\). Since the final determinant remains one, the operator defect equals the top eigenvalue minus one throughout. These facts prove the stated strict inequality on the complete closed time interval, including both whole ring regions. The supports leave the belt amplitude witnesses and the initial image exactly fixed. The closed family can be chosen with a strict reach margin above \(D/10\), which persists by compact-family \(C^2\) continuity of the local and far normal-secant bounds. At each old maximizer the nonzero normal derivative changes the spatial image; the \(O(\tau^2)\) area adjustment and reparametrization preserve that first-order displacement.
