# R877. A two-arc curvature budget at the first positive latitude of a hard Enneper disk

## 1. A test for actual positions with two continuous derivatives

Use meridian arclength $s$ measured outward from the prescribed Enneper rim, the original material angle $\phi$, and the metric $ds^2+D(s)^2d\phi^2$. Write $U=D_s$ and $T=3/4$. Suppose a closed embedded $C^2$ realization contains the prescribed entire Enneper disk, including its labelled boundary positions and transverse tangents, up to a single Euclidean motion. Suppose a material latitude $s=l>0$ has $K(l)>0$ everywhere. Let $M>0$ be a proposed bound for the absolute principal curvatures on the intervening band. All conclusions apply to each actual phase at which these hypotheses hold.

Choose a unit normal on the cylinder that gives the Enneper upper normal at the inner rim. Positive Gaussian curvature on the connected target circle makes $b_{\phi\phi}(l,\phi)$ strictly of one sign there. Define $a_0=2T/(1+T^2)=.96$, fix $0<h<\pi$, and suppose
\[
 Ml+a_0h<\pi/2.                                                   \tag{1}
\]
When the sign is positive use the hard normal $e=N_E(0)$, centered on $\phi_0=0$. When it is negative use $e=N_E(\pi/2)$, centered on $\phi_0=\pi/2$, and negate the height below. The Weingarten relation along each unit-speed meridian bounds the spherical distance traversed by its unit normal by $Ml$. The angular speed of $N_E$ along the hard rim is exactly $a_0$. The true target normals on the whole arc $|\phi-\phi_0|\le h$ consequently have $e\cdot N>0$. This argument uses no derivatives of the second fundamental form and no assumed upper-graph coordinate for the whole surface.

Let $u=F\cdot e$ using the chosen sign when taking inequalities, and use a fixed lift of the arc. Its angular covariant Hessian satisfies
\[
 u_{\phi\phi}+D(l)U(l)u_s=b_{\phi\phi}(N\cdot e).
\]
Set $\psi=(h-|\phi-\phi_0|)_+$. Its integral is $h^2$ and integrating the second angular derivative against it gives the endpoint second difference $u(\phi_0-h)-2u(\phi_0)+u(\phi_0+h)$. The signed sum of this difference and $D(l)U(l)\int\psi u_s$ is nonnegative. The material meridians are unit-speed geodesics, so $|F_{ss}|\le M$. Pointwise on the whole arc,
\[
 |F(l)-F(0)-lF_s(0)|\le Ml^2/2,\qquad |F_s(l)-F_s(0)|\le Ml.
\]
The total possible increase over the prediction from the exact hard circle is therefore at most $M(2l^2+|DU|\,l h^2)$. A rigid change of the common world frame has no effect. The test is valid even if there are other inflections between the two circles.

## 2. The six actual Fourier coefficients and a true ambient diameter

In the first arc write $f(\theta)=F(0,\theta)\cdot e$ and $p(\theta)=F_s(0,\theta)\cdot e$. Their coefficients of $\cos(j\theta)$, $j=1,2,3$, are
\[
 (f_1,f_2,f_3)=\frac{(-2T^2,(1-T^2)T^2,2T^4/3)}{1+T^2},\qquad
 (p_1,p_2,p_3)=\frac{(-2T,2T(1-T^2),2T^3)}{(1+T^2)^2}.          \tag{2}
\]
Indeed the hard position has horizontal complex coordinate $Te^{i\theta}-T^3 e^{-3i\theta}/3$ and height $T^2\cos2\theta$. The normalized radial tangent has horizontal coordinate $(e^{i\theta}-T^2e^{-3i\theta})/(1+T^2)$ and height $2T\cos2\theta/(1+T^2)$. The hard normal is $(-2T\cos\theta,2T\sin\theta,1-T^2)/(1+T^2)$. The second arc with its own normal gives $-f,-p$ as functions of the centered angle. Negating as in §1 thus gives exactly the same two trigonometric polynomials in both cases.

Writing $V=D(l)U(l)$ and using $\int\psi\cos(j\theta)=2(1-\cos jh)/j^2$, the full necessary inequality is
\[
 B(l,V,h)=2\sum_{j=1}^3(1-\cos jh)
             [f_j+l p_j-V p_j/j^2]\ \le\ M(2l^2+|V|\, l h^2).   \tag{3}
\]
The nonnegative remainder bound on the right controls the actual meridians, including angles arbitrarily near the extremes. No sign choice of the unknown second form survives in (3). Either a signed interval for the difference of the two sides or a lower bound for their quotient can be used.

For the posted binary-source R858 material and static R851 shell there is a directly marked pair of real Euclidean points. In `scripts/r858_static_rims_and_marked_full_rotations.py`, `Stationary.__init__` sets the circular constant to the original binary64 sum $R_{\rm rim}=\operatorname{fl}(\operatorname{fl}(1.02)+\operatorname{fl}(.001))$. The `rim` branch of `Stationary.circle` uses radius $R_{\rm rim}+a\sin(\pi t)+2c\sqrt{\sin(\pi t)}$ with $a,c$ the lifted .070 and .003. At $t=1/2$, $\phi=0,\pi$ give two prescribed static points at the very same height and horizontal distance $2(R_{\rm rim}+a+2c)>2.192$. The three local bottom marks leave both points intact. This true pair at phase zero suffices for the reference diameter and for any all-phase diameter convention involving the reference shape. A reach of at least $.03D_{\rm ref}$ therefore entails $M\le1/(.03\cdot2.192)$. The implication from reach to curvature also follows by taking a normal-section limit of the two ordered rolling-ball inequalities. A separate diagnostic can take $M=1/.068$. For a different prescribed static shell substitute its own actual pair. A finite polyhedral sample and intrinsic circumference do not establish this diameter.

The post-R874 consumer reads the original paid sign bracket, its positive endpoint, and the complete preceding material-speed interval cover. It accumulates the **actual** $l=\int m\,dt$. This differs from the primitive of the undeformed reference speed that appears as the argument of the original radius quintic. The consumer checks coverage without gaps, orientation, denominator positivity, and positivity of $K$ at the chosen endpoint. It retains the exact source keys, input content digests, every signed budget, and any undetermined comparison. A strictly positive lower difference in (3) together with a strict upper bound in (1) excludes that curvature bound for every exact $C^2$ realization with these marked hard data. Individual frames and all phases are covered whenever the same hard disk and stationary pair are required. This test supplies no positive numerical gap for an unconstrained sequence of approximate metrics whose first or higher derivatives may oscillate.

## 3. A longer prescribed negative interval with an exact inner family

Here is a separate fixed material that puts the first transition farther from the allowed hard disk. It retains the original physical Enneper disk, the true R858 exterior $0\le d\le1/512$, and the entire prescribed static shell, and changes the central material. Use actual arclength throughout the central definition. Define $\rho(s)$ by
\[
 \rho+\rho^3/3=T+T^3/3+s,\quad D_E(s)=\rho(1+\rho^2),\quad
 A_E(s)=D_E''(s)=4\rho/(1+\rho^2)^3 .
\]
Take $a=1/25$ and $w=6/25$. Set $\eta=1$ on $[0,a]$, $\eta=1-2S((s-a)/w)$ on $[a,a+w]$, where $S(z)=10z^3-15z^4+6z^5$. Prescribe
\[
 D(s)=D_E(0)+U_E(0)s+\int_0^s(s-y)\,A_E(y)\eta(y)\,dy
 \qquad(0\le s\le a+w).
\]
The inner hard interval has the full Enneper metric and spatial two-jets in its original coordinates. The function $A_E$ is positive and decreasing for $\rho\ge3/4$. The first curvature zero is **exactly** $s_*=a+w/2=4/25$. It is simple, $U(s_*)\ge U_E(0)=43/25$, and the regular parabolic cost $-D'''(s_*)/U(s_*)=2S'(1/2)A_E(s_*)/[wU(s_*)]$ is strictly below $7.5$. Even from the last original Enneper collar circle at $s=a$, the remaining arclength to the first positive region is $3/25$. For the curvature bound $1/(.03\cdot2.192)$ this length alone exceeds $\pi/(2M)$, so the short-distance proof from that circle does not apply. This is a change to the actual source geometry.

Write $(D_-,U_-,A_-)$ for the values at $a+w$. The outer cut has $D_+=R_b-S_0 C$, $U_+=(1+W_c^2)^{-1/2}$ and $A_+=W_cW'_c/[S_0(1+W_c^2)^2]$, with $C=1/512$, $S_0=R_b/\operatorname{fl}(.22)$, $W_c=C^4/2$, $W'_c=2C^3$. A naive length-$1.52$ quintic radius bridge connecting these endpoint jets has an additional obstruction. Its first derivative's middle Bernstein control is $5(D_+-D_-)/1.52-2(U_-+U_+)+(1.52/4)(A_+-A_-)$. The derivative at its midpoint is below $-1.7$ since $D_->1.587$, $U_->1.49$, $U_+>.99$ and $-.79<A_-<0$. The four controls of its second derivative have signs $-,-,+,+$; applying Descartes' rule after $z=y/(1+y)$ gives a unique minimum of the first derivative. R875 therefore forces an unbounded curvature at the first $U=-1$ met from its rotational exterior. This particular Cauchy datum concerns the entire inner edge of that exterior. A prescribed static rim alone supplies fewer data.

Instead define the following two transition lengths and one exactly determined intermediate length, as suggested by the independent R875 derivation. Let $m_0=-3/4$, $d_L=3/20$, $d_R=2/5$ and $H(x)=3x^2-2x^3$. First use
\[
 U_L(x)=U_-+(m_0-U_-)H(x)+d_L A_- x(1-x)^2,\quad
 0\le x\le1,\quad ds=d_L\,dx.
\]
It decreases strictly on the interior and stays above $m_0$, as is seen by factoring $U_L-m_0=(1-x)^2[(1+2x)(U_--m_0)+d_LA_-x]$. Next set $U=m_0$ for arclength $B$. On the final segment take
\[
 \theta_0=\arccos m_0,\quad\theta_+=\arctan W_c,\quad q_+=-A_+/\sin\theta_+,\qquad
 \theta(y)=\theta_0+(\theta_+-\theta_0)H(y)+d_R q_+y^2(y-1),
 \quad U_R(y)=\cos\theta(y),\quad ds=d_R\,dy .
\]
These derivatives match $A_-$ on entry, zero at both ends of the constant segment, and $A_+$ on exit. The last angle decreases strictly to the positive $\theta_+$: its derivative is $y[6(\theta_+-\theta_0)(1-y)+d_R q_+(3y-2)]$, and $|q_+|=W'_c/[S_0(1+W_c^2)^{3/2}]<10^{-7}$. Set
\[
 I_L=d_L(U_-+m_0)/2+d_L^2 A_-/12,\qquad I_R=d_R\int_0^1 U_R(y)\,dy,\qquad
 B=(D_--D_++I_L+I_R)/(3/4).
\]
Then $B>.19$: $D_--D_+>.56$, $I_L\ge-.15(.75)$ and $I_R\ge-.4(.75)$. Integrate these prescribed speeds to obtain the unique radius, which lands exactly at $D_+$. On the last segment its lower bound $D_+-.4>.60$ follows by integrating backward from its endpoint and using $U_R\le1$. The same lower bound holds on its preceding decreasing constant-slope segment. The first segment stays above $D_--.15(.75)$. Thus the full tensor stays positive. Attach the original outer cap beyond this new arclength using $ds=-S_0\sqrt{1+W(d)^2}\,dd$.

From the beginning of the constant segment to the exterior, the explicit rotational world profile $Z_s=+\sqrt{1-U^2}$ realizes the metric and the prescribed outer Cauchy datum through the full negative-curvature segment. It has $U\ge-3/4$, $|\kappa_{\rm mer}|=|\theta_s|<9.2$ (use $\theta_0<2.42$ and $\max H'=3/2$), and $|\kappa_\phi|=|\sin\theta|/D<1/.60$. The deep exterior keeps the R874 bounds. The remaining $U=+1$ on the inner transition has $A<0$, hence lies in a strictly positive-curvature region. The full shell still requires a compatible inward continuation or different nonaxisymmetric exterior data. This prescribed new metric includes its exact integral $I_R$ in the definition of the material. All subsequent refinements and all phases must retain its one value.

On $0\le s\le a$ the full image is the actual Enneper extension. There are also exact nonaxisymmetric inner solutions with the original disk unchanged. For the precise substitution in R871 take its packet halfwidth $b=1/128$, its height $h=b^2/4$, and its base radius $T_b=\rho(a)-h$. Then $.77<T_b<.78$ by direct substitution in $\rho+\rho^3/3$. In R871's notation $c=T_b/\sqrt2$ and $|v|\le b$ give $.53<c-v<.57$. The unchanged speed estimates use $12b<1/4$. On the marked characteristic $k\in(15b^2/256,17b^2/256)$, so at $|v|\le b/4$ the excess $2v^2+2(c-v)k+k^2$ is below $.21b^2$, and at $|v|\ge b/2$ it exceeds $.5b^2$. The target excess for the circle of radius $T_b+h=\rho(a)$ is between $.385b^2$ and $.391b^2$. The same derivative $2v-k-y(P-1)$ has magnitude $>.4b$ between those tests. The two seams still have excess $2b^2$, the four rotated supports remain disjoint, and the unchanged disk of radius $T_b$ contains the original disk of radius $T$. Thus the R871 real characteristic sign, normalized world frame and full rim intersection apply through the entire interval $s=a$ with the same control amplitude bound $|\epsilon|\le h/(4\cdot256)$. This supplies genuine inner spatial data for the same new metric. The region where $\eta$ descends through zero still needs a compatible nonaxisymmetric development and the full stationary-shell match. Its original R874 arclengths, curvature tests and surface qualification do not transfer.
