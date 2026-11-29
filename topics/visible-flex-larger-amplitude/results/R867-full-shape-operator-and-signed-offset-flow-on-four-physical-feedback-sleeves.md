# R867. Full shape operator and signed normal flow on the four physical feedback sleeves

Every point of each physical width-\(.0095\) sleeve in R863, including its two rims, satisfies
\[
 \|\mathrm{II}\|_{g,\mathrm{op}}<6.40<1/.1422,\qquad
 n\cdot X_{16}(F+d n)>.003\qquad (|d|\le .1422).
\]
The normal is oriented outwards and \(X_{16}\) is precisely the world field of R857 and R864. These inequalities hold at every angle and phase for all three yaw families, independently of the two central density words. They supplement the true-initial Gram estimate already proved on the same four sleeves. The still open metric and tube conditions can now be restricted to the two actual central segments of length \(.881\).

## True sleeve tangents and normal

Use director spherical arclength \(\xi=\lambda\psi\), skew \(d_0=10^{-7}\), and \(a=2,1\), \(e=+1,-1\) respectively on the outer and inner lips. Put \(A=(a^2+(d_0/\lambda)^2)^{1/2},\ c=a/A,\ s_0=d_0/(\lambda A)<1.22\,10^{-7}\). In the spherical frame \((u,t,N)\) write \(E=ct+s_0N,\ B=u\times E\). With \(\kappa\) the signed spherical geodesic curvature, differentiation gives
\[
 u'=cE-s_0B,\quad E'=-cu+\kappa B,\quad B'=s_0u-\kappa E .
\]
The prime denotes \(\partial_\xi\). Each sleeve has true position \(F=P+(a+ef)u+jE+\mathrm{constant}\), with \(P_\psi=hu+d_0 N\), \(|h|<1.01\,10^{-6}\). Its inward arclength \(l\) can also be used on the lower sleeve. The prescribed pulse satisfies \(0\le f\le.0095,\ 0\le j<.000132,\ 0\le\gamma\le.025\). Define
\[
 D=h/\lambda-cj,\quad C=A+ecf,\quad K=\kappa j-e s_0 f,\qquad
 T=e\cos\gamma\,u+\sin\gamma\,E,\quad V=-e\sin\gamma\,u+\cos\gamma\,E .
\]
Exactly, \(F_l=T,\ F_\xi=Du+CE+KB=mT+QV+KB\), with \(m=eD\cos\gamma+C\sin\gamma\), \(Q=C\cos\gamma-eD\sin\gamma\). Thus \(C\ge.9905a,\ |D|<.000134,\ Q>.99967C,\ |m|<.0252C\). Put \(J=(Q^2+K^2)^{1/2}\). The actual unit normal is \(n=\sigma(QB-KV)/J\), with \(\sigma=+1,-1\) on the upper and lower sleeves. This sign follows by continuity from the respective incident cores. Since \(|\kappa|<5.99\), \(|K|<.000791\). The unit-vector distance to \(\sigma B\) is at most \(|K|/Q\). As \(B=cN-s_0t\), the distance from \(n\) to \(\sigma N\) is below .00081 everywhere. The pulse tangent's \(.025\) rotation takes place within the original tangent plane.

## Angular derivative of the true director

The continuous R834 donor satisfies \(|\partial_\xi\kappa|<1150\). With \(k=\pi/.78,\ N_0>.9983\), the smooth third longitude derivative of the truncated broad cosine on its open support before convolution has magnitude at most \((.25/N_0)k^3\). Its truncated second derivative gives two endpoint atoms of absolute mass \((.25/N_0)k^2\) in the distributional third derivative. The normalized mollifier has supremum \(315/(256\cdot.02)<62\). Hence after convolution the third derivative is bounded by \((.25/N_0)(k^3+124k^2)<530\). For a marker of amplitude \(\eta\) and half-width \(b_0\), three differentiations of \((1-v^2)_+^4\) give the bound \(336\eta/b_0^3\), at most 216 for either marker. The supports are disjoint, also through the packet's motion. This proves \(|\beta'''|<530\), including both convolved edge regions.

Let \(\ell=|u_\tau|=(\cos^2\beta+\beta'^2)^{1/2}>.825\) in true longitude \(\tau\). Then \(|\ell_\tau|=|\beta'(\beta''-\sin\beta\cos\beta)|/\ell<5.6\), using \(|\beta'|<1.01,\ |\beta''|<4.07\). Differentiating \(u=\cos\beta\,e_R+\sin\beta\,e_z\) gives
\[
 |u_{\tau\tau\tau}|\le|\beta'''|+3|\beta'\beta''|+3|\sin\beta\,\beta''|+
 |\beta'|^3+3|\beta'|^2+3|\sin\beta\,\beta'|+1<560 .
\]
The formula \(\kappa=\det(u,u_\tau,u_{\tau\tau})/\ell^3\), differentiated using \(d\xi=\ell\,d\tau\), bounds \(|\kappa'|\) by \(560/.825^3+3(5.99)(5.6)/.825^2<1150\).

## Entire sleeve shape operator

The actual second derivatives are
\[
 \begin{split}
 F_{ll}&=\gamma_l V,\\
 F_{l\xi}&=e\cos\gamma(cE-s_0B)+\sin\gamma(-cu+\kappa B),\\
 F_{\xi\xi}&=(-cC+s_0K)u+(cD-\kappa K)E+(-s_0D+\kappa C+j\kappa')B .
 \end{split}
\]
From \(|\gamma_l|\le1/.17\) and \(|n\cdot V|<.00081\), their absolute normal projections are respectively less than \(.00477,\ .151,\ 5.991C+.153\). For the last inequality \(j|\kappa'|<.1518\); the first two frame components have joint length at most \(C+.006\), and their normal contribution is at most \(.00081(C+.006)\). On the true orthonormal frame \(T,(F_\xi-mT)/J\) the second fundamental form thus satisfies
\[
 |k_{11}|<.00477,\quad
 |k_{12}|<\frac{.151+.0252 C(.00477)}{.99967 C}<.154,\quad
 |k_{22}|<
 \frac{5.991C+.153+2(.0252C)(.151)+(.0252C)^2(.00477)}
      {(.99967C)^2}<6.24 .
\]
The absolute eigenvalues are bounded by the largest absolute row sum, below 6.40. This uses both mixed and angular curvature of the Cartesian surface, in addition to the full preallocated meridional turning radius.

## Actual signed-offset flow

Use \(O,C(\tau),x,y\) of R857; put \(p=\cos\beta,\ z=\sin\beta,\ b=|\partial_\tau\beta|\). The upward ideal cone normal is \(N=w(-h_c e_R-h_c'e_\phi+e_z)\), where \(h_c=\tan\beta,\ w=p^2/(p^2+b^2)^{1/2}\). To sharpen the uniform lower bound to \(w>.612\), for \(\beta\le.40\) insert \(\cos^2(.40)\) and \(1.01^2\) as lower and upper bounds on \(p^2,b^2\). Above .40 divide into intervals with successive endpoints
\[
 .40,\ .42,\ .44,\ .46,\ .48,\ .50,\ .55,\ .60 .
\]
For each \([u,v]\) take \(q=\cos^2 v,\ B_0=16.24[.251^2-(u-.351)^2]\), using the R854 exact cosine branch. Each \(q/\sqrt{q+B_0}>.612\); for example on \([.42,.44]\), \(q>.818,\ B_0<.947\), giving \(>.615\). The function increases with \(q\) and decreases with \(B_0\). In all three world dimensions the graph-defining function \(y=Z-Rh_c(\tau)\) consequently has Lipschitz constant at most \(1/.612\), by straight-segment integration, also across the axis by continuity.

The actual point \(F\) differs by at most \(.000132+\pi m_P\) from \(O+s u+\sigma .235 e_z\), \(s=a+ef\in[.9905,2.0095]\), \(m_P<1.01\,10^{-6}\). Therefore at each actual signed offset
\[
 \sigma y(F+d n)>.235-(.1422+.000132+\pi m_P)/.612>.00241 .
\]
For the actual longitude difference \(\Delta=\arg_{\mathrm{world}}(F+d n)-\tau\), on its short branch, compare with the translated ideal conical point with offset \(d\sigma N\). Their distance is less than \(.000132+\pi m_P+.1422(.00081)<.000251\). At radius \(s\) the R864 ideal tangent-angle bound is
\[
 \frac{.1422\,b}{p\big(s\sqrt{p^2+b^2}-.1422z\big)} .
\]
Changing \(s=1\) to \(s\ge.9905\) costs a factor at most \(1.011\), since \(\sqrt{p^2+b^2}>.825,\ z<.565\). R864 bounds the original fraction by .126 on all longitude/latitude ranges. Thus
\[
 |\Delta|<1.011(.126)+\arcsin\!\frac{.000251}{.9905(.825)-.1422}<.129 .
\]
Using the difference-of-squares estimate for the actual offset's horizontal radius as in R864 now gives
\[
 |x|<.5095+.1422(.565)+
 \frac{.1422^2}{2(.9905(.825)-.1422(.565))}+.000251+
 1.5(.565)(1.01)(.129)<.715 .
\]
The radial pairing uses the actual offset longitude. In fact \(E_c=h_c(\tau+\Delta)-h_c(\tau)\cos\Delta-h_c'(\tau)\sin\Delta\) has \(|E_c|\le2.7\Delta^2\), from R864's global \(|h_c''+h_c|<5.4\). Hence \(|x E_c|<.0322\). Using \(n_z\) with the correct sign on each incident sheet and \(|e_R+h_c e_z|<1.22\) gives
\[
 n\cdot X_{16}(F+d n)\ge16(.00241)(w-.00081)-.0322w-.715(1.22)(.00081)>.003.
\]
This uses a single ambient vector field per phase on both complete cores and all four incident sleeves. R863 proves the relative true-initial metric bound \(<7\,10^{-7}\) on these sleeves. For both remaining central segments, showing relative Gram within the target and the full shape/constant-16 flow bounds at every point and phase of the same family would now suffice for the metric tolerance and whole-tube geometric estimate by R857 and R863. The requested fixed-metric approach to an exact solution under refinement, the corresponding reproducible fields and their mesh evaluations remain further requirements of the full problem. The continuous central conditions remain unresolved.
