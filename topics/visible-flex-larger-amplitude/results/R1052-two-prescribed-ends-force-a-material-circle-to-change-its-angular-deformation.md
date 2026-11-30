# R1052. A moving material circle cannot meet both prescribed ends of the upper S shoulder at the required metric accuracy

At the terminal phase of the R1035 section with the R1042 cap placement, the upper descending S has an angular interval on which the prescribed bends at the two radial endpoints force more than **1.249 radians** between two unoriented planes. If every intermediate material parallel stays circular with its original uniform angular parametrization, a relative Gram error at most \(10^{-6}\) permits less than **1.061 radians**, even when the circle radii change, the centers move, and the frames tilt and spin arbitrarily. If the radii retain their original values, even a relative Gram error of \(10^{-5}\) permits less than **.90 radians**. There is a third conclusion with no uniformity assumption on the material angle. If the images of the angular slices remain arcs of circles and all their radii stay within four percent of the original radii, even arbitrary slip of the material points around those circles allows less than **1.200 radians** at metric error \(10^{-6}\). Three marked material points at each end suffice. The bounds are stable if all six prescribed positions are perturbed by \(10^{-6}\) in absolute distance.

The proof concerns the continuous analytic metric and terminal data used to design the Run129 and Run130 numerical inputs. It places a positive lower bound on one family of possible shoulder deformations. Their full Cartesian spaces allow additional angular motion. No claim about a returned computational result is required.

## The actual sector and its two end planes

Use the positive longitudinal copy on the upper arm and one axial side. The middle S turn changes the angle from \(.270001\) to \(-.229999\), with radius \(1.18\) and a quintic speed ramp of material length \(.0001\) at each end. Its constant-rate part spans angle \(.5-.0001/1.18>.4999\). With \(s_a\) at its midpoint, use
\[
 \theta=(s-s_a)/1.18,\qquad -a\le\theta\le a,\qquad a=.249.
\]
The sign convention can be reversed by changing one circle frame vector. In physical meridian arclength \(0\le u\le L\), write
\[
 g_* = du^2+r(u)^2d\theta^2,\qquad
 r(u)=1.18-d(u),\qquad d'=\sin\alpha,\quad p'=\cos\alpha.
\]
This follows directly from \(j_s=-\kappa q_s\), \(\kappa=1/1.18\), for the original developed point \(W=q+dj\). The furthest clockwise material correction in R1035 starts at \(s=11.552\), beyond the S. At the central mouth the phase-dependent first pulse has ended at \(A_0\) and the second pulse starts at \(B_0\) after the S. The auxiliary correction windows also miss this arc. The integral of the earlier bend translates the planar arc, and its tangent there equals the original tangent. Its three marked points \(\theta=-a,0,a\) lie on a material circle of radius \(1.18\) in a constant-\(Y\) plane. The unoriented normal is \(e_Y\).

At the prescribed cap seam \(u=L\), the physical points are the actual cap images \(P(W(\theta,L))\). The new central gap is \(4.70\), each middle bridge has length \(.05\), and the R1042 foot bounds for this upper arc are \(5.31<S<5.54\). Subtracting \(2.35\) puts the positive-side lobe coordinate in \((2.96,3.19)\), within its shallow interval
\[
 b_c+.12<q_c<b_c+1.90,\quad b_c=1.04\sqrt{1.04}\,1.25+.001 .
\]
The terminal spherical normal there has \(|n\cdot e_Y|=\cos r_c\), with \(1.25-2^{-18}\le r_c\le1.25\). Thus its unoriented angle with \(e_Y\) is at least \(1.25-2^{-18}\). The R1048 bounds give \(\|D^2 P[v,v]\|\le k_c |v|^2\), \(k_c=4.3\,10^{-6}\), on the actual material neighborhood. In particular the short straight segments from \(W(0,L)\) to \(W(\pm a,L)\) lie in that chart. They have length below .0125, and the foot changes along either segment by at most \(.0125\sqrt{1+.201^2}/.999<.0128\). This remains inside the shallow interval by the strict foot margins above. The cap map extends across the seam in this coordinate neighborhood, so the straight comparison does not require convexity of the whole cap disk.

Compare the three cap points with the affine tangent isometry of \(P\) at \(W(0,L)\). Here the center-to-tip distances in the material plane are \(2r_L\sin(a/2)\), where \(r_L=1.18-d_L\) is between .045 and .050. Each tip has affine positional error below \(\frac12 k_c(.0125)^2<3.4\,10^{-10}\). The area of the affine triangle, counted twice, is
\[
 2r_L^2\sin(a)(1-\cos a)>3.06\,10^{-5}.
\]
This follows from \(\sin a>.246,\ 1-\cos a>.0308\). For the exact prescribed three-point triangle the area-vector error is below \(2(.0125)(3.4\,10^{-10})+(3.4\,10^{-10})^2<9\,10^{-12}\). Its plane normal differs from the cap normal by less than \(10^{-6}\) radians.

For later use allow each of the six endpoint positions of a putative circle field to be within \(10^{-6}\) of its corresponding prescribed point. A more accurate area estimate than a direct bound on the two near-parallel edges is helpful. Use the half-chord \(v=(x_+-x_-)/2\) and sagitta \(w=(x_++x_-)/2-x_0\). At radius \(r_L\), their unperturbed lengths are \(r_L\sin a>.01107\) and \(r_L(1-\cos a)>.001386\), their directions are perpendicular and the chord lies in the tangent comparison plane. The new vectors differ by at most \(1.001\,10^{-6}\) and \(2.001\,10^{-6}\), including the preceding affine errors. An upper bound on the relative area-vector error is
\[
 \frac{1.001\,10^{-6}}{.01107}
 +\frac{2.001\,10^{-6}}{.001386}
 +\frac{(1.001\,10^{-6})(2.001\,10^{-6})}{.01107\cdot.001386}<.00154 .
\]
At the central mouth the same bound is less than \(.000060\) using radius \(1.18\). A vector perturbed by a fraction \(h<1\) changes direction by at most \(\arcsin h\). The two actual marked planes therefore have relative unoriented angle **greater than 1.248** under these endpoint perturbations, and **greater than 1.249** for the exact prescribed positions. In particular no assumed continuation across the final flat shoulder lip is used to determine the terminal plane.

## A bound for any radius and any moving circle frame

Let \(G=C(u)+R(u)(E(u)\cos\theta+F(u)\sin\theta)\) with \(R>0\), where \(E,F\) form any continuously differentiable orthonormal pair. A time-independent reflection, moving angular origin, or change of angular orientation is allowed. The material parameter \(\theta\) must remain uniform around the circle at each fixed \(u\). Define \(n=E\times F\), \(e_r=E\cos\theta+F\sin\theta,\ e_\theta=-E\sin\theta+F\cos\theta\), \(v=C'\), and \(\omega\) the angular velocity of the frame. Then
\[
 G_u=(R'+v_r)e_r+(v_\theta+R\omega_n)e_\theta+
 (v_n+R(\omega_E\sin\theta-\omega_F\cos\theta))n .
\]
On squaring, \(v_r^2+v_\theta^2=v_E^2+v_F^2\) is constant. The first two squared terms consequently give at most the first angular harmonic. The last squared term gives the entire second harmonic. For
\[
 |G_u|^2-1=c_0+c_1\cos\theta+d_1\sin\theta+
             c_2\cos(2\theta)+d_2\sin(2\theta)
\]
there is the exact identity
\[
 \sqrt{c_2^2+d_2^2}=\tfrac12 R^2(\omega_E^2+\omega_F^2)
                    =\tfrac12R^2|n'|^2.
\]
This identity includes translations, radial motion \(R'\) and in-plane spin.

If the relative Gram error in the \(g_*\)-orthonormal frame \((\partial_u,r^{-1}\partial_\theta)\) has operator norm at most \(\epsilon\), then \(\big||G_u|^2-1\big|\le\epsilon\) and \(R\ge r\sqrt{1-\epsilon}\). The even part is a quadratic \(c_0+c_1 x+c_2(2x^2-1)\) on \(x\in[\cos a,1]\). Subtract twice the midpoint value from the sum at the two ends. This bounds \(|c_2|\le4\epsilon/(1-\cos a)^2<4217\epsilon\). Dividing the odd part by \(\sin\theta\) at \(a,a/2\) and subtracting gives
\[
 |d_2|\le\frac{\csc a+\csc(a/2)}
 {2(\cos(a/2)-\cos a)}\epsilon<265\epsilon .
\]
The conservative strict constants follow already from \(\sin(a/2)>.124\) and \(\cos(a/2)-\cos a>.023\) together with the bounds above. These sine and cosine inequalities follow by the alternating Taylor bounds through degree four. Hence
\[
 R|n'|<93\sqrt{\epsilon}.
\]

We evaluate the cost over the *whole* physical radial interval. The first two turns, \(0\to .34\to .0001\), total less than .708 and have \(d<.237\), so \(\int du/r<.752\) there. The lengthened shallow part has length 5.30 and \(\alpha\le .0002\), so \(d<.2381,\ \int du/r<5.64\). The final turn has \(\rho=1.012\), length \(\ell=\rho(\pi/2-.0002)+.0001<1.590\), and ends at \(u_f=L-.001\). With \(x=u_f-u\), \(\alpha(u_f-z)\ge\pi/2-z/\rho\), and
\[
 r(u)\ge .045+\rho\sin(x/\rho)\ge .045+2x/\pi
 \quad (0\le x\le\ell<\rho\pi/2).
\]
Its integral is below \((\pi/2)\log(1+(2/\pi)1.590/.045)<4.97\). The final flat .001 contributes less than .023. In particular \(\int_0^L du/r<11.4\). At \(\epsilon=10^{-6}\), the total spherical length of \(n\) is less than
\[
 \frac{93(10^{-3})(11.4)}{\sqrt{1-10^{-6}}}<1.061.
\]
It is shorter than the distance between either choice of the two unoriented endpoint planes. This proves the variable-radius obstruction even with the endpoint tolerance given above.

## The stronger estimate for rigidly moved original parallels

Set \(R=r\) and now allow \(\epsilon=10^{-5}\). The mixed component of the metric is \(G_u\cdot G_\theta/r=v_\theta+r\omega_n\), with absolute value at most \(\epsilon\). The values at \(0,\pm a\) give
\[
 |v_E|\le\epsilon/\sin a,\quad |v_F|\le2\epsilon/(1-\cos a),
 \quad |v_r|<21\epsilon .
\]
Indeed \(v_\theta=-v_E\sin\theta+v_F\cos\theta\), and \(|v_r|\le|v_E|+|v_F|\sin a\). Write \(h=v_n+r(\omega_E\sin\theta-\omega_F\cos\theta)\), and use \(r'=-\sin\alpha\). The true squared radial speed yields
\[
 |h^2-\cos^2\alpha|\le M(\alpha)
   :=\epsilon+42\epsilon\sin\alpha+442\epsilon^2 .
\]
Whenever \(\cos^2\alpha>M\), \(h\) has a constant sign on the angular interval. Up to this common sign it lies within
\[
 \eta=\frac{M}{\cos\alpha+\sqrt{\cos^2\alpha-M}}
\]
of the constant \(\cos\alpha\). Antisymmetrizing the two endpoints and then subtracting the center from their average gives \(r|\omega_E|\le\eta/\sin a,\ r|\omega_F|\le2\eta/(1-\cos a)\). Thus \(r|n'|<66\eta\). No derivative of a metric error is taken.

* On the first two radial turns \(\cos\alpha>.942,\sin\alpha<.334\), so \(M<.000151,\ \eta<.000081\). On the shallow interval \(\cos\alpha>.999,\sin\alpha\le.0002\), so \(\eta<.0000051\). Together these intervals contribute less than \(.0061\) to the length of \(n\).
* In the final turn at \(x\ge .21\), the integrated deficit of the true rate from its constant ceiling \(1/\rho\) on the entire turn is \(.0001/\rho\). The rate stays between zero and the ceiling. Thus \(\pi/2-\alpha\ge(x-.0001)/\rho\), and \(\cos\alpha>.20\). Here \(M<.000431,\ \eta<.001082\), and this portion contributes less than \(66(.001082)(4.97)<.356\).
* For \(0\le x\le .21\), \(\rho\sin(x/\rho)\ge .992 x\) from \(\sin y\ge y-y^3/6\). Thus \(\int_0^{.21} dx/r<\log(1+.992(.21)/.045)/.992<1.75\). The remaining .001 flat lip contributes less than .023. Use the earlier second-harmonic estimate \(r|n'|<93\sqrt{10^{-5}}<.295\) on precisely this last portion, where a common sign of \(h\) is unnecessary. Its contribution is less than .524.

The sum is below .90, again incompatible with the ends. In particular there is a quantitative separation in the *actual physical first derivatives*. Let any candidate \(F\) have the real prescribed endpoints and metric error at most \(10^{-6}\). If \(G\) is as in this section, agrees with the six marked positions to \(10^{-6}\), and \(\|dF-dG\|_{g_*\to\mathbb R^3,\mathrm{op}}\le4\,10^{-6}\) everywhere, then
\[
 \|g(G)-g_*\|_{g_*,\mathrm{op}}\le
 10^{-6}+2\sqrt{1+10^{-6}}(4\,10^{-6})+(4\,10^{-6})^2<10^{-5}.
\]
This contradicts the preceding bound. Some physical derivative must differ by more than \(4\,10^{-6}\) from any such circle family. A genuine change in the angular parametrization is one way to leave this class, just as a change in the shape of the angular curve is. Merely making its rigid frame or radius more flexible still leaves the variable-radius obstruction at \(10^{-6}\).

## Allowing arbitrary changes of the angular parametrization

Now assume only that the physical slices have circle images,
\[
 G(\theta,u)=C(u)+R(u)\left[E(u)\cos\phi(\theta,u)+F(u)\sin\phi(\theta,u)\right],
 \qquad .96r(u)\le R(u)\le1.04r(u).
\]
Here \(F(u)\) denotes the second frame vector. The angle \(\phi\) can depend on both coordinates, without a bound on \(\phi_u\). For a twice continuously differentiable immersion whose slice is an arc of positive radius, its plane and center can equally be recovered locally from three noncollinear points. On this radial interval choose a continuously differentiable orthonormal frame for the plane. The actual angular speed satisfies \(R|\phi_\theta|/r\ge\sqrt{1-\epsilon}\). It never vanishes, so it has one sign. The range of the unwrapped physical angle contains an interval of half-width \(a\sqrt{1-\epsilon}/1.04>.239\). We can recenter the moving frame at its midpoint and use \(-b\le\phi\le b,\ b=.239\), at each \(u\).

Let \(m=G_u\cdot e_\phi\) be the physical velocity along the circle, with \(e_\phi=-E\sin\phi+F\cos\phi\). The true mixed component gives \(|m|\le\epsilon/\sqrt{1-\epsilon}\), since \(G_\theta/r=(R\phi_\theta/r)e_\phi\). This eliminates the full angular slip, including \(R\phi_u\). The other two components of \(G_u\), in the radial circle direction and its plane normal, are exactly
\[
 A=q+M(\cos\phi,\sin\phi)^T,\qquad
 q=(R',v_n)^T,\qquad
 M=\begin{pmatrix}v_E&v_F\\-R\omega_F&R\omega_E\end{pmatrix}.
\]
Both \(q\) and \(M\) depend only on \(u\) in this moving frame. A radial change of its angular origin only affects the eliminated tangential component. For \(\epsilon=10^{-6}\) the scalar trigonometric polynomial \(f=|A|^2-1\) therefore obeys
\[
 |f|\le\epsilon+\epsilon^2/(1-\epsilon)<1.000002\,10^{-6}\quad (|\phi|\le b).
\]
Writing its coefficients in the same convention as before gives the three exact identities, with \(\lambda_1\ge\lambda_2\ge0\) the singular values of \(M\),
\[
 c_0=|q|^2+\tfrac12(\lambda_1^2+\lambda_2^2)-1,\qquad
 (c_1,d_1)^T=2M^Tq,\qquad
 2\sqrt{c_2^2+d_2^2}=\lambda_1^2-\lambda_2^2 .
\]
The first two coefficient estimates of the previous argument, now using \(b\), give \(|c_2|<.004961,\ |d_2|<.000299\). For example \(1-\cos b>.0284,\ \sin b>.236,\ \sin(b/2)>.119,\ \cos(b/2)-\cos b>.0212\). The difference of the even polynomial between \(x=1,\cos b\) gives \(|c_1|\le2\|f\|_\infty/(1-\cos b)+2(1+\cos b)|c_2|<.01992\). The odd part at \(b\) gives \(|d_1|\le\|f\|_\infty/\sin b+2|d_2|<.000603\). Evaluating at zero gives \(|c_0|<.025\). Consequently
\[
 \lambda_1^2-\lambda_2^2<.00995,\qquad |M^Tq|<.0101,\qquad
 |q|^2+\tfrac12(\lambda_1^2+\lambda_2^2)>.975 .
\]

These inequalities have two separated possibilities. If \(\lambda_1=.2\), then \(\lambda_2>\sqrt{.04-.00995}>.173\), so \(|q|\le .0101/.173<.059\). The constant-term expression would be at most \(.059^2+.04<.044\), contradicting the lower bound .975. Thus a continuous family of these matrices cannot cross \(\lambda_1=.2\).

The actual meridian selects the smaller possibility even if no radial endpoint derivatives have been prescribed. On the last .20 of the final turn the radial estimate above gives \(r(u_f-.20)>.045+.992(.20)=.2434\), whereas \(r(u_f)<.051\) by \(d_L>1.13\) and the flat lip width .001. Thus \(R\) drops by at least \(.96(.2434)-1.04(.051)>.180\) on this actual .20. Somewhere \(|R'|>.90\), so \(|q|>.90\), \(\lambda_2<.0101/.90\), and \(\lambda_1<.101<.2\). Continuity forces \(\lambda_1<.2\) everywhere. On this entire component the constant-term lower bound now gives \(|q|^2>.935\), hence \(\lambda_2<.0101/\sqrt{.935}\). Returning to the difference of the squared singular values shows \(\lambda_1<.101\) everywhere.

The length \(R|n'|\) is the norm of the second row of \(M\), thus at most \(\lambda_1\). Even though material angles were allowed to slide freely, the total rotation of the circle plane obeys
\[
 \int_0^L |n'|\,du < \frac{.101}{.96}\int_0^L\frac{du}{r}
                    <1.200 <1.248 .
\]
This contradicts the prescribed endpoint planes, with or without the stated positional perturbations. In particular, a successful completion which keeps every slice circular would require the physical radius to leave \([.96r,1.04r]\) somewhere. Alternatively the shape of some angular slices can change. The conclusion is about circle images in physical space and includes all \(C^2\) material reparametrizations of those images.

## Which finite representations inherit the bounds

The normalization against the independent analytic \(g_*\), the entire radial clock and the cap curvature bounds here are from the R1035, R1042, R1048 and R1051 analytic fields. The six-position allowance states exactly what transfers to a finite center and cap using the same metric and the circle and radius hypotheses of the applicable estimate. Floating-point positions, a finite mesh, and a best fitted circle alone do not certify the uniform Gram or the circular ansatz. In particular the full angular Cartesian shoulder terms in the independently prepared Run129 and Run130 have neither restriction imposed by this theorem. Their fitted mixed and angular components, whole surface curvature, normal pairs, and same-input refinement continue to require their own calculations.

The initial uniform-material-angle version of this result has Git blob `c0394cf6d5fb6081f191a132e4ac43edbba8b95a` (12449 bytes, SHA-256 `6e4354cfc8229c2a8ce9d4742e2034156a982e9fed844b37cc9a16ba7179df02`).
