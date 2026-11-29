# R902. An exact outgoing annulus with a gentler turn and two-sided clearance to the entire marked stationary shell

## 1. A single changed active metric, with the original hard ends

Preserve the R877 active material up to the first endpoint of its straight cone, at meridian arclength \(s_L=.43\). Preserve the original R874 infinite outer material, including its true seven-piece dyadic slope \(W\), the hard Enneper disk, and the entire R893 stationary shell with its three held marks. All constants designated as binary in those sources retain their binary values. Choose the following one new positive radius \(D(s)\) between those two pieces before choosing a spatial candidate or a phase. Its metric is \(ds^2+D^2d\phi^2\), with the original full angular labels. This choice changes the material on the turn and the requisite cone length. The R895 material and its original paid records keep their own identity.

Let \(h=2/5,\ \delta=h/8,\ C=1/512,\ \sigma=\operatorname{fl}(1.02)/\operatorname{fl}(.22),\ R_b=\operatorname{fl}(1.02),\ Z_t=\operatorname{fl}(-.61)\). The outer cut has \(D_e=R_b-\sigma C,\ Z_e=Z_t+\sigma\int_0^C W(\xi)\,d\xi\). Put
$$
\theta_0=\arccos(-3/4),\quad \theta_+=\arctan(C^4/2),\quad
p=-\frac{2C^3}{\sigma(1+C^8/4)^{3/2}},\qquad
M=\frac{\theta_0-\theta_++p\delta/3}{h-2\delta/3}.
$$
On a turn of length \(h\), with local *arclength* \(x\in[0,h]\), define \(\theta(0)=\theta_0\) and
$$
\theta_x=
\begin{cases}
-M(2v-v^2),&v=x/\delta,\ 0\le x\le\delta,\\
-M,&\delta\le x\le h-\delta,\\
-M+(M+p)v^2,&v=(x-h+\delta)/\delta,\ h-\delta\le x\le h .
\end{cases}
$$
The two ramp integrals give \(\theta(h)=\theta_+\). The rate has matching first derivatives at the two interior joins. It is zero at the conical end and equals \(p\) at the dyadic end. It is negative throughout the open turn. Set
$$
 D(x)=D_e-\int_x^h\cos\theta(v)\,dv,\qquad
 Z(x)=Z_e+\int_x^h\sin\theta(v)\,dv,\qquad D_0=D(0).
$$
With \(D_L\) the true unchanged radius at \(s_L\), prescribe \(B=(D_L-D_0)/(3/4)\). On \([s_L,s_L+B]\) use \(D=D_0+\tfrac34(s_L+B-s)\), followed immediately by the above turn and the true original exterior. The metric is frozen for the entire candidate family.

Some generous rational bounds quantify this input. The original R877 terminal at run 46258662556 (blob 21f3718de780b7a8a5be3ced57e7331223fa7326) gives \(1.739<D_L<1.753\) from its original \(D_+-I_R+(3/4)B_{\rm old}\). Also \(1.010<D_e<1.0111,\ 2.41885<\theta_0<2.41887,\ -10^{-7}<p<0,\ 6.59<M<6.62\). If \(u=\theta(\delta)\), \(v=\theta(h-\delta)\), then \(u=\theta_0-2M\delta/3\) and \(v=\theta_++(2M-p)\delta/3\), which give \(2.197<u<2.201,\ .219<v<.222\). On the middle piece the signed radial and height integrals are \((\sin u-\sin v)/M\) and \((\cos v-\cos u)/M\). Use
$$
 .806<\sin u<.812,\quad -.60<\cos u<-.584,\quad
 .217<\sin v<.221,\quad .975<\cos v<1.
$$
The endpoints and monotonicity on the outer ramps now give
$$
 .099<\int_0^h\cos\theta<.112,\qquad
 .268<\int_0^h\sin\theta<.296,\qquad
 .898<D_0<.913,\quad 1.10<B<1.14 .
$$
For the lower height use the lower left-ramp contribution \(.05\sqrt7/4\) and the displayed lower middle contribution. For the upper height use the left ramp upper \(.05(.812)\) and the right ramp upper \(.05(.221)\). All elementary trigonometric inequalities here and below follow, for example, from the sine and cosine Taylor polynomials through degree 21 with the error \(3^{22}/22!\) on \([0,3]\). Throughout the turn \(D\ge D_e-h>.610\); its maximum is at an endpoint since \(D_x=\cos\theta\) increases.

## 2. The complete circular world and its six traces

On the **entire** conical interval take \(Z=Z(0)+(s_L+B-s)\sqrt7/4\), and on the turn use \(Z(x)\). On the exact dyadic exterior set
$$
 D=R_b-\sigma\xi,\qquad Z=Z_t+\sigma\int_0^\xi W(v)\,dv,\qquad
 ds=-\sigma\sqrt{1+W(\xi)^2}\,d\xi .
$$
The resulting world is \(X=D e_r(\phi)+Z e_z\) everywhere on these three pieces. In increasing arclength set \(\Theta=\theta_0,\theta(x),\arctan W\), respectively. With \(T=\cos\Theta\,e_r-\sin\Theta\,e_z,\ N=\sin\Theta\,e_r+\cos\Theta\,e_z\), the complete jet at each label is
$$
 (X,\ T,\ D e_\phi,\ -\Theta_s N,\ \cos\Theta\,e_\phi,\ -D e_r).
$$
Thus the three target coefficients are exact. The right turn meets the cone with \(\Theta_s=0\); at the exterior cut the true \(W(C)=C^4/2,\ W'(C)=2C^3\) give \(\Theta_s=p\). At \(\xi=0,\ W,W'\to0\), giving the true registered hard circle in its flat plane with the two radial, the two angular and the mixed traces. These agree with the R893 flat annulus in its natural continuation. A change to any fixed regular \(C^2\) label \(t\) gives \(X_t=s_tT,\ X_{tt}=s_t^2X_{ss}+s_{tt}T,\ X_{t\phi}=s_tX_{s\phi}\). A numerical clock must use its actual \(s_t,s_{tt}\); a binary spline approximation to this field has no claim to the exact Gram identities unless its error is bounded against the new target.

The absolute meridian curvature is bounded by \(K_0=6.62\) on the entire moving reference just given; the azimuthal curvature magnitude is \(|\sin\Theta|/D<1/.610\). On the true deep collar R874's all-depth bound is
$$
 |W'|\le40C^2+15\operatorname{fl}(.22)C\log(1024/C^2)<.13 ,
$$
so \(|\Theta_s|\le .13/\sigma\) there. Its length \(L_e=\sigma\int_0^C\sqrt{1+W^2}\,d\xi<.010\) uses \(0\le W(\xi)\le8\xi^3\). These are inherited analytic statements about the infinite dyadic law. No polynomial replacement of its height integral enters the exact world.

## 3. Both ball signs and both orders through all three moving pieces

Fix \(\tau=.12\). For two rotational points with radial and height coordinates \((R_p,z_p),(R_q,z_q)\), and source normal \(n=(n_r e_r,n_z)\), their signed squared ball deficit equals the deficit in the common meridian plus
$$
2R_q(R_p+\epsilon\tau n_r)(1-\cos(\phi_q-\phi_p)),\qquad \epsilon\in\{-1,1\}.
$$
Here the deficit is \(|q-p|^2-2\epsilon\tau n\cdot(q-p)\). Every rotational source considered below has \(R_p>\tau\); the angular correction is nonnegative. This reduction works with either source and includes angles arbitrarily near each other.

We record the arclength estimate used at the seams. Along a unit-speed meridian of curvature magnitude at most \(k\), let \(L\le\pi/k,\ A=kL/2,\ d=q-p\). The tangent at parameter \(u\) turns by at most \(ku\) from its starting tangent \(T_0\), and any two tangents differ in angle by at most \(k|u-v|\). Consequently
$$
 |d|^2\ge\int_0^L\!\int_0^L\cos(k|u-v|)\,du\,dv
 =4\sin^2(A)/k^2 .
$$
For either initial normal \(n\), the unit vector \(e=n\cos A-T_0\sin A\) makes angle \(\pi/2+A\) with \(T_0\). As \(ku\le 2A\le\pi/2+A\), we have \(T(u)\cdot e\le\sin(ku-A)\), whose integral vanishes. Together the two signs put \(d\) within angle \(A\) of \(T_0\) for \(A<\pi/2\). At equality the estimate \(|n\cdot d|\le |d|\) suffices. Thus \(2|n\cdot d|\le k |d|^2\). Reverse the parameter for the other ordered pair. For \(L\ge\pi/k\) a second bound, obtained by replacing the angle in the double integral by \(\min(k|u-v|,\pi)\), is
$$
 |d|^2\ge 4/k^2-(L-\pi/k)^2 .
$$

For two moving points on the specified cone, turn or deep piece, a meridian interval with \(L\le\pi/K_0\) passes both signs because \(\tau K_0=.7944<.795\). For \(\pi/K_0\le L\le.535\), the latter bound gives \(|d|>.29>2\tau\). Two points of the straight cone separately pass at any length. Any other remaining interval with \(L>.535\) starts on the straight cone and ends on the turn or deep collar since \(h+L_e<.410\). Write \(L=a+b\) for the conical and outer lengths. During the first .25 units of turn arclength \(\theta\in[\theta_0-K_0/4,\theta_0]\subset(.763,2.419)\), hence \(\sin\theta>.66\); all later vertical increments have the same sign. The vertical drop alone exceeds
$$
 .66(a+\min(b,.25))>.66(.535-.410+.25)>.247>2\tau
$$
when \(b>.25\); for \(b\le.25\) use \(.66L\). This treats the whole conical length and every cross-piece pair. Nothing is truncated at a material cut.


## 4. All pairs with the static shoulder, its held annulus and its marked bottom

Use the R893 upper flat annulus \(R_b\le r\le R_i\), and the full stationary shoulder
$$
 r=R_i+S\sin\alpha+2c\sqrt{\sin\alpha},\qquad
 z=Z_t-S(1-\cos\alpha)-c\int_0^\alpha\sqrt{\sin v}\,dv,\qquad
 S=1/8,\quad c=\operatorname{fl}(.003).
$$
Its arclength element is \((S+c/\sqrt{\sin\alpha})\,d\alpha\). R893 proves both ordered signs between any two stationary points, including all three actual nonaxisymmetric marks on the bottom graph. All moving reference points are at or above \(Z_t\); the bottom graph is entirely at or below \(Z_t-2S\), giving a vertical gap \(>.24\) even at the marks. Every point of the reference cone has height at least \(Z(0)>Z_t+.268\) and hence is farther than \(2\tau\) from the entire stationary set.

It remains to pair a turn or exterior point with the upper annulus or any part of the stationary curved shoulder. The moving point has \(D\le R_b,\ Z\ge Z_t\). The stationary point has \(r\ge R_b,\ z\le Z_t\). The radius gap and height drop through the hard rim are therefore sums of nonnegative increments. For \(\alpha\ge2.58\), the stationary shoulder's own displacement from the rim has magnitude at least \(2S\sin(2.58/2)>.24\), using its \(S\)-part alone in both coordinates. For a moving point whose meridian distance \(l_a\) to the hard rim exceeds .285, its own displacement to the rim is at least \(2\sin(K_0 l_a/2)/K_0>.24\), since \(l_a<.410<\pi/K_0\). In either case all opposite angular partners pass.

For the remaining pairs let \(l_f\) be the stationary arclength from the hard rim, including its planar annulus. If \(l_a+l_f\le\pi/8\), the same meridian arclength lemma now uses \(k=8\), covering the seam in both directions; \(\tau k=.96<1\). To treat all longer intervals, project the meridian displacement onto \((1,-1)/\sqrt2\). Over the moving arc the unsigned numerator is the integral of \(\cos\Theta+\sin\Theta\). At distance \(t\) from the rim \(0\le\Theta\le K_0t\). For \(t\le\pi/(2K_0)\) the integrand is at least 1. For \(t\le.285\) it remains greater than .62 since \(K_0t\le1.887\). Consequently its integral is at least \(.93l_a\) throughout the retained range; the largest fractional loss is at most \(.38[1-\pi/(2K_0\cdot.285)]<.07\).

On the stationary flat portion the integrand is 1. For the stationary \(S\)-part we use
$$
 \sin\alpha+1-\cos\alpha\ \ge .915\,\alpha,\qquad 0\le\alpha\le2.58 .
$$
The difference has positive initial derivative and, after its maximum, decreases to a positive value at 2.58. Through \(\alpha\le\pi/2\), the actual integrand \(\cos\alpha+\sin\alpha\) is at least 1, including for the \(c\)-part. For \(\pi/2\le\alpha\le2.58\), its possible deficit below .875 on the \(c\)-part is at most
$$
 (1.21)c(2.58-\pi/2)/\sqrt{.53}<.0051 .
$$
Here \(\sin\alpha\ge .53\) and \(\cos\alpha+\sin\alpha>-.32\). The surplus of the \(S\)-part above .875 is at least \((.915-.875)S\pi/2>.0078\). We have proved a stationary numerator at least \(.875l_f\). Hence, whenever \(l_a+l_f>\pi/8\), the common-meridian distance is greater than
$$
 .875\,\pi/(8\sqrt2)>.2429>2\tau .
$$
The relative-azimuth formula of §3 gives both orders and signs on the whole circle. This proves the rolling-ball inequalities on the union of the full circular cone, complete changed turn, genuine infinite exterior and full marked stationary shell, including pairs from opposite sides of every join. The union has a left boundary; the claim concerns surface-normal ball inequalities on that union. The displaced markers use their genuine graph normals. The proof supplies no ball inequality involving an as-yet-unspecified continuation inside its left boundary.

## 5. A usable incoming cut and the remaining fixed-material equations

The full conical reference is useful for checking contacts but cannot itself be imposed all the way to \(s_L=.43\) in a closed extension from the given Enneper disk. Its left radius exceeds 1.739, whereas every hard core point has horizontal radius at most \(57/64\). The horizontal gap alone exceeds .848. A true unit-speed material meridian of length .43 cannot span it. For the actual open filling problem retain only the rightmost \(1/8\) of this exact cone, starting at \(s_L+B-1/8>1.405\). The previous sections' positive conclusions persist on this subset.

The same cut also has length slack over the original full amplitude range of the R884 logarithmic cones. In its registered right port the transverse arclength tangent differs from the circular tangent by the angle error \(e(\phi)\) of R895 §1. Its sign may change with amplitude. On each quadrant its absolute value is bounded by a tent of height .108, with zero endpoint values and the original one-sided slope bounds. Centered antiperiodicity of the primitive therefore gives the sharper **vector** estimate
$$
 |\Gamma_\gamma(\phi)-D_0e_r(\phi)|
 \le \tfrac12D_0\int_\phi^{\phi+\pi}|e(v)|\,dv
 <D_0\pi(.108)/4<.078 .
$$
For the right noncircular cut the horizontal distance to the hard outer circle at the same label is below \(.123+.078=.201\), and the vertical distance is below .297 by §1 and \(0\le Z_e-Z_t\le2\sigma C^4\). Thus the actual spatial chord is shorter than .360, with material length \(h+L_e>.4\). At the left cut, first compare the hard point to the circular right cut at the same label. In the registered phase frame the formula \(T e^{i\phi}-(T^3/3)e^{-3i\phi}\) bounds the horizontal gap by \(D_0-T+T^3/3<.304,\ T=3/4\). The height difference is less than .906. Traveling back along a real cone meridian by \(1/8\) and adding the .078 primitive error gives a left chord less than \(1.160\). Both comparisons commute with the prescribed rotation and angular relabeling. The near-left material length exceeds 1.405.

For a global angular frame for the inner connector, at the trimmed cone \(r_0=D_0/(3/4)>.898/.75\), \(|w|\le.4,\ |\lambda|\le.125\) in the R884 development, and \(r_0-\lambda\ge r_0\) on the inward run \(\lambda\le0\). Thus \(|\delta|=|\arg(r_0-\lambda+i\lambda w)|<.042\), \(|\alpha-\phi|<.056\). Exactly as in R895 §1, \(-X_s\cdot e_r(\phi)>.62\), so the incoming cut has radial projection at least \(D_0-.078+.125(.62)>.897\), greater than that of every hard point. The outgoing chord has a nonzero vertical component by §1. With these nonvanishing projections and the strict length margins, the R895 §§2–4 construction supplies entire periodic spatial shoulders with unit meridional speed and the genuine physical endpoint two-jets. In the circular case keep the complete exact outgoing wing above and use that connector only on the incoming side. For a noncircular port the other two Gram equations on a filled shoulder and its newly changed point pairs require fresh evaluation. In particular the noncircular families inherit the new material, rather than the circular branch's ball estimates.

Under an eventual uniform relative Gram error at most \(10^{-6}\), \(\ell=s_L+B+h+L_e<1.98\). The two hard-end radial path bounds of R893 §3 give a whole-shell diameter below 3.90, with its other cases unchanged except for this new upper \(\ell\). Thus .12 would suffice for the required \(.03D\). For the remaining region one must still solve on the same fixed \(D\) for \(|F_s|^2=1,\ F_s\cdot F_\phi=0,\ |F_\phi|^2=D^2\), match the full hard disk and true conical Cauchy data in a single material chart, and check its self-pairs and mixed pairs against every part of the shell. This includes the unfilled points facing the static bottom. All phases must retain embedding, curvature, diameter and the specified entire-image motion. The estimates on the circular part alone do not give a phase family of closed isometries or a positive separation after rigid registration.
