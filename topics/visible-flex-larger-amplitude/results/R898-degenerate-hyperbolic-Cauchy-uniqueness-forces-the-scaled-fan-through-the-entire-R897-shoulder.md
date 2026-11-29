# R898. Degenerate hyperbolic Cauchy uniqueness forces the scaled fan through the complete R897 shoulder

For the **exact \(C^2\)** isometry problem with the R897 initial metric and its prescribed planar-directrix terminal middle, no pair of caps, even completely free nonparallel ones, can close the sphere. On one open negative-curvature ramp the actual middle determines the entire shoulder up to an open interval of its real outer rim. The proof starts at the material type-degeneracy \(u=0\) and uses the coefficients of the competing field. It does not prove a corresponding \(10^{-6}\) instability estimate. The whole-metric 1-Lipschitz conclusion of R897 remains valid.

## The real test solution and true boundary

Use the upper increasing long graph on its rising ramp. On the open constant-rate part of that ramp the original signed curvature is \(\kappa_0=-.02/(3\cdot.98)<0\), with the signed inward normal \(j\). At terminal phase \(\kappa_t=\kappa_0/m,\ m=.02/1.02=1/51\). Write \(H=1-\kappa_0 d,\ g=H^2ds^2+du^2,\ K=-H_{uu}/H=\kappa_0\cos\alpha\,\alpha'/H\). Here \(0<u<L\) has \(K<0\), including at \(U=21.3\). At the center mouth,
\[
 K(s,u)=-u^2 k(s,u),\qquad k(s,0)>0 ,
\]
with \(k\) smooth locally on this ramp: indeed there \(\alpha=\varepsilon S_5(u/L)\), \(\varepsilon=.0005\), so \(\alpha'=30\varepsilon u^2(1-u/L)^2/L^3\). The relevant scaled fan is the actual local comparison solution
\[
 X_*=\Gamma_t+m d(u)j_t+\sigma[B+p_m(u)]e_y,\qquad
 p_m'(u)=\sqrt{1-m^2\sin^2\alpha},\quad p_m(0)=0 .
\]
Both spatial tangent columns give the original metric: \(X_{*,s}=H T_t\), and \(X_{*,u}=m\sin\alpha\,j_t+\sigma p_m'e_y\) is unit and orthogonal. At \(u=0\) the field has the same position, first derivatives and second derivatives as the given true middle in the signed collar coordinates. In particular an arbitrary \(C^2\) completion \(X\) has these same boundary jets. No agreement on an already curved two-dimensional open set is assumed.

## One-sided geodesic coordinates with a single quadratic degeneration

At each interior angular point of the ramp start with its radial line as a transverse curve, parameter \(w=u\) there. This is a unit geodesic. Issue the unit geodesics in its perpendicular increasing-angular direction with arclength parameter \(v\). The Gauss lemma gives local coordinates
\[
             g=dv^2+\mathcal H(v,w)^2dw^2,\qquad
             \mathcal H(0,w)=1,\quad \mathcal H_v(0,w)=0 .
\]
The last equality follows from the transverse line's zero geodesic curvature. Working at a boundary point is legitimate by smoothly extending the known metric to \(u<0\) locally, or restricting the resulting coordinates to the one-sided domain. The original \(u=0\) line is geodesic since \(H_u(s,0)=0\), so it is exactly \(w=0\). Along that line the transverse Jacobi variation starts at unit length and with zero derivative and has zero Gauss curvature, so \(\partial_wu(v,0)=1\) with the chosen orientation. Thus \(u=w\,d_1(v,w)\) with \(d_1>0\) smooth after shrinking. The actual curvature in these coordinates is \(-w^2 A(v,w)\) with \(A>0\) smooth and locally bounded below. The Jacobi equation \(\mathcal H_{vv}=-K\mathcal H\) and the initial conditions above give
\[
 \mathcal H=1+w^2 h(v,w),\quad \mathcal H_v=O(w^2),\quad
 \mathcal H_w=O(w),\quad \mathcal H_{vw}=O(w).
\]
All stated orders also hold after the needed differentiations in \(v\). They hold for this prescribed metric, independently of the unknown immersion. Using geodesics for \(v\) is important: it makes the material \(vv\) component of a covariant Hessian the actual Cartesian-coordinate second derivative \(z_{vv}\).

## Partial Legendre comparison for \(C^2\) immersions

Choose a constant unit vector \(e\) sufficiently close to the common spatial normal at the base point. For both \(z=e\cdot X\) and \(z_*=e\cdot X_*\), the two factors \(z_{vv}\ne0\) and \(1-|dz|_g^2>0\) persist on a small one-sided neighborhood. Indeed at the mouth the nonzero signed angular curvature is \(\kappa_t\) and \(v\) is the unit angular direction. Three linearly independent vectors can be chosen in this open normal neighborhood.

The \(C^2\) Darboux identity is \(\det\nabla_g^2z=K\mathcal H^2(1-|dz|_g^2)\). It follows from \(\nabla_g^2 z=(e\cdot N)II\) and Gauss; at \(C^2\) the moving-frame Gauss identity holds distributionally and the continuous determinants make it pointwise. Use the common independent variables \(w,p=z_v\), and \(Z(w,p)=z-pv\). The map is locally invertible on both fields, and their images contain a smaller common half-neighborhood of the same initial \(p\)-interval. The transformed functions are \(C^2\), \(v=-Z_p,\ z_w=Z_w,\ Z_{pp}=-1/z_{vv},\ Z_{wp}=z_{wv}/z_{vv},\ Z_{ww}=z_{ww}-z_{wv}^2/z_{vv}\). The covariant \(wv\) component is \(z_{wv}-c\); the \(ww\) component is \(z_{ww}-b\), where
\[
 c=(\mathcal H_v/\mathcal H) Z_w,\qquad
 b=(\mathcal H_w/\mathcal H) Z_w-\mathcal H\mathcal H_v p .
\]
Substitution gives
\[
 Z_{ww}+2c Z_{wp}+(c^2-w^2a^2)Z_{pp}=b,\qquad
 a^2=A\mathcal H^2(1-Z_w^2/\mathcal H^2-p^2)>0 .                     \tag{1}
\]
All metric coefficients are evaluated at \((-Z_p,w)\). Thus \(a\) is \(C^1\), bounded above and below on the closed smaller domain, even for the actual competing \(C^2\) field. Also \(c=O(w^2),\ c_p=O(w^2),\ c_w=O(w)\). This avoids assuming any third derivative of \(X\) or differentiating its second fundamental form.

Subtract (1) for \(Z_*\), retaining the leading coefficients of \(Z\). The difference \(V=Z-Z_*\) has identical zero initial value and gradient. Its right side has the form \(l_1V_w+l_2 V_p\), where \(l_1=O(1),\ l_2=O(w)\). Here are the actual coefficient losses. Differentiating the first-jet expression \(b\) with respect to the spatial point \(v=-Z_p\) yields \(O(w)\), while the corresponding derivative in \(c\) and \(c^2-w^2a^2\) gives \(O(w^2)\). Differentiation in \(Z_w\) is bounded in each case. Use the mean value formula and the bounded second derivatives of \(Z_*\) on a shrunk range. The same bounds result after replacing the left part by \(D^2V-w^2a^2V_{pp}\), with \(D=\partial_w+c\partial_p\), since \(c_w+c c_p=O(w)\). This order on the spatial first derivative is needed as the characteristic speeds meet.

Set \(U_1=DV,\ W=w a V_p\). For \(w>0\) the two first-order equations are
\[
 D U_1-w a W_p=O(1)U_1+O(1)W,\qquad
 D W-w a(U_1)_p=[1/w+(Da)/a-c_p]W.
\]
In the first equation \(w^2a a_p V_p\) and the \(O(w)V_p\) terms have bounded coefficients after the substitution. The symmetric principal matrix has speeds \(c\pm wa\), the actual competing speeds. On a small trapezoid let its two \(p\) boundaries sweep inward faster than both speeds, starting from a compact subinterval of the common zero data. For the integral \(E(w)=\int(U_1^2+W^2)\,dp\) the lateral flux is nonpositive. Differentiating under the integral on each \(w>0\) gives
\[
                       E'(w)\le (2/w+C)E(w) .
\]
The coefficient-derivative terms are bounded since \(a,c\) are \(C^1\). These energy identities need only first derivatives of \(U_1,W\), available at \(C^2\).

At \(w=0\), \(V=V_w=V_p=0\) on the interval. The transformed second jets agree at the boundary, either by the explicit Legendre formulas or by differentiation along the boundary together with (1) for \(V_{ww}\). In particular \(V_w(w,p)=o(w)\) and \(V_p=O(w)\) uniformly on smaller compact intervals. Hence \(E(\epsilon)=o(\epsilon^2)\). Integrating from \(\epsilon\) gives \(E(w)\le e^{Cw}(w/\epsilon)^2 E(\epsilon)\), which tends to zero for fixed \(w\). This proves equality on an open one-sided neighborhood of each inner ramp point. Inverting \(v=-Z_p\) in the two equal fields returns equality of the original heights in material coordinates. Repeating for three independent \(e\) gives equality of the full physical position. A finite subcover gives an initial common open band on each compact root interval.

## The characteristic loss up the whole true meridian

At any interior point of agreement the comparison's material characteristic slopes solve its asymptotic-line quadratic form. This follows directly by pulling back the two Legendre roots, as in R879, or by transforming the characteristic polynomial of the height equation; the nonzero factor \(e\cdot N\) does not change a null line. Up to one common normal sign the scaled fan has
\[
 II_{ss}=H\kappa_t \cos\alpha_t,\quad II_{su}=0,\quad
 II_{uu}=m\cos\alpha\,\alpha'/\cos\alpha_t,\qquad
 \sin\alpha_t=m\sin\alpha .
\]
Consequently on this negative constant-rate interval its relevant material speed is
\[
 \left|\frac{ds}{du}\right|=
 m\sqrt{\frac{\cos\alpha\,\alpha'}{|\kappa_0|H\cos^2\alpha_t}}
 \le \frac{m}{\sqrt{|\kappa_0|(1-m^2)}}\sqrt{\alpha'} .                \tag{2}
\]
The upper bound has total integral on the entire \(0\le u\le L\) strictly less than .57:
\[
 \frac{m}{\sqrt{|\kappa_0|(1-m^2)}}
  [\sqrt{21.3(.0005)}+\sqrt{(L-21.3)\pi/2}]<.57 .
\]
This uses Cauchy–Schwarz, \(\alpha(U)\le.0005\), and \(H\ge1\).

For clarity, propagate a compact angular interval of initial equality centered at \(g+1.5\) with half-width 1.38, wholly inside the actual constant-rate ramp \([g+.06,g+2.94]\). On any truncated radial range ending at \(L-\delta\) and starting inside the initial equality band, send both lateral boundaries inward at the right side of (2) plus .004. The total loss, including \(.004L\), is less than .669. Equality propagates in the remaining strip. One precise local argument at any putative last radius is the strictly hyperbolic partial-Legendre comparison on a small interior patch. Use geodesic coordinates based at that point with a spatial geodesic in a direction close to the angular one, where its height second derivative is nonzero. Equivalently use the strictly hyperbolic characteristic argument of R879 in another admissible local coordinate and compare in material coordinates. The two material speeds of the reference satisfy the strict inward boundary margins; by continuity the actual leading coefficients in (1), or in an interior chart newly centered there, have both characteristic directions in the same open cones near equality. A linear symmetric-hyperbolic energy for the difference, now with uniformly separated speeds and bounded first-order terms, gives local continuation from the known side. The starting \(u=\text{constant}\) curve is noncharacteristic since \(II_{ss}\ne0\). Under a change of coordinates it can be a graph; flattening that graph preserves strict hyperbolicity and the incoming-boundary signs. Compactness of a truncated interval and the inward margins allow covering its cross-section up to both lateral boundaries, giving an extension past the alleged last radius. This proves the assertion on each \(L-\delta\) without extending hyperbolic estimates across the final parabolic line. Letting \(\delta\downarrow0\), \(C^2\) continuity gives both full boundary jets and position of the scaled solution at \(u=L\) on a nonempty common open angular interval.

## Actual flat disk contradiction

Take one interior point of that rim interval. With \(c_*=\sqrt{1-m^2}\), its signed height is \(B+p_m(L)\ge B+c_*L\), and the material inward direction \(j_0\) on the flat disk has physical derivative \(m j_t+\sigma c_*e_y\). The continued straight fan's angular normal curvature there is \(c_*H\kappa_t\ne0\); its unique zero-curvature direction is the true material \(j_0\). Just as in R887, adjoining a small exterior straight fan collar matching the proven two-jet gives a \(C^2\) isometry on an enlarged flat domain. The planar developability theorem of De Lellis and Pakzad, Theorem 1 and Proposition 2.1 of the authors' preprint cited in R887, continues the one nonplanar constant-gradient inward line across the original material disk to its first real boundary hit. The remaining shoulder at that hit has length \(L\) from its *own* prescribed middle mouth, so its signed height is at most \(B+L\). The forced material ray length therefore obeys
\[
                  \ell\le L(1/c_*-1)<.0048 .
\]
But the original real flat domain has at least .03 of additional depth in that direction: \(d(L)<2.093\), and the section normal coordinates of R897 are embedded through depth 2.14. These interior points lie on the bounded side of the genuine \(L\)-parallel. This is a material width, independently of the prospective image's reach and its choice of caps. The incompatible lengths prove the exact obstruction.

Nothing in the energy proof stays valid merely from control of the size of the Gram coefficients to \(10^{-6}\). In particular the Darboux curvature identity uses the exact metric and its differentiated coefficients. The result neither supplies a lower bound on approximate Gram error nor excludes all \(10^{-6}\) candidates. It explains why the full path-compatible prescribed data in R897 must change if one is to obtain an exact completion, and why introducing an actually nonparallel rectifying middle changes the Cauchy problem.
