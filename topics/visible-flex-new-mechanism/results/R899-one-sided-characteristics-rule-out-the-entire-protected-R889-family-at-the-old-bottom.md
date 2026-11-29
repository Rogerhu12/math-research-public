# A one-sided characteristic bound for the entire protected R889 family at the stationary bottom

## 1. A common intrinsic sector for every registered design

Keep the entire marked hard Enneper disk, the R889 meridian speed and radius, and the R860 stationary bottom in their registered positions. Suppose a compact embedded closed \(C^2\) shell induces this metric exactly. Its reach is strictly less than \(63/1000\). Two stationary rim points have distance \(2\,\mathrm{fl}(1.05)>2.10\). Consequently this shell cannot reach \(0.03D\), where \(D\) is its full reference diameter. The assertion holds for all the R889 speed and radius design coefficients because none acts on the sector used below.

In the normalized conformal chart \(\zeta=x+iy\), write \(g=e^{2u}(dx^2+dy^2)\), with \(\rho=|\zeta|,\ \rho(0)=T=3/4,\ \rho_s=\rho/D\). On the disk \(u=\log(1+\rho^2)\). Genuine outward arclength is denoted by \(s\), with \(s=0\) at the hard edge. Through \(s=.12\) the common R889 law reads
\[
 r+r^3/3=T+T^3/3+s,\quad D_E=r(1+r^2),\quad D=D_E-cJ,\quad
 c=2/5,\quad J''=S,\quad J(0)=J'(0)=0.
\]
The bound source `r889_protected_radius_and_full_material_design.py` defines \(T,\mathrm{START},\mathrm{WIDTH},\mathrm{JOIN}\) through `Fraction(3,4), Fraction(1,200), Fraction(1,200), Fraction(3,25)`. Its `radius` uses `Fraction(2,5)` at all three derivative orders, and `inverse_enneper` brackets the real solution of the displayed cubic with exact rational arithmetic. The protected material uses the reference antiderivative \(s(t)\) before applying the design, whose multiplier vanishes through \(s=7/20\). The distinct \(\rho\) in \(g=e^{2u}|d\zeta|^2\) solves the displayed conformal-radius equation for this same \(D\). The interval midpoints used in finite observations do not enter the conclusion. Here \(S\) is the clipped nondecreasing quintic of \((s-.005)/.005\). In particular \(0\le S\le1,\ 0\le J'\le sS,\ 0\le J\le s^2S/2\). The conformal Gauss determinant is
\[
 LN-M^2=-k^2,\qquad k=(D/\rho)^2\sqrt{D_{ss}/D},\qquad e^u=D/\rho.
\]
\(L,M,N\) are the three components of the second fundamental form in the ordered Cartesian material chart for the normal of the hard disk. On the disk they are \(2,0,-2\) and \(k=2\).

The auxiliary radius satisfies \(T\le r<.827\). For this range,
\[
 D_E'=(1+3r^2)/(1+r^2),\qquad D_E''=4r/(1+r^2)^3>.68,\qquad
 -2<D_E'''=4(1-5r^2)/(1+r^2)^5<0.
\]
The lower bound for the second derivative follows from its monotone decrease in \(r\). In particular \(D_{ss}>.28,\ D_E>1.17,\ D>1.16\) and \(D_s\ge D_E'(T)-.4(.12)>1\). Differentiating the curvature factor gives
\[
 2D D''(\log k)_s=D D'''+(3D'-4)D''.
\]
For \(D_E\) this numerator vanishes identically. For \(D\) the exact remaining numerator is
\[
 -cJ D_E'''-cD S'-c(3D_E'-4)S-3cJ'D''.
\]
The only nonnegative contribution is bounded above by \(c(.12)^2S\), while \(3D_E'-4\ge 29/25\). Thus \(k\) is nonincreasing. Since \(r_s/r=1/D_E\), we also have
\[
 1\le\rho/r\le \exp\!\big(.12\,c(.12)^2/(2(1.16)^2)\big),\qquad
 k/2=(D/D_E)^{3/2}(r/\rho)^2\sqrt{1-cS/D_E''}>.635 .
\]
For the last strict bound, \(D/D_E>1-c(.12)^2/(2(1.17))>.9975\), the exponent in the previous bound is less than .00026, and \(\sqrt{1-.4/.68}>.641\). These three rational inequalities give \(k>1.27\), using \(e^{-z}\ge1-z\) and \(a^{3/2}\ge a^2\) for \(0<a\le1\). Since \(s(.82)\) in the auxiliary \(r\) coordinate is \(.82+.82^3/3-T-T^3/3<.12\), the true conformal radius reaches .82 before \(s=.12\). On the outer part \(0<u_\rho=(D_s-1)/\rho<1.12\). The same upper bound holds on the hard disk. In particular \(e^u\ge25/16\) for \(.75\le\rho\le.82\). All these comparisons use exact rationals. The R889 transition defining \(S\) makes \(k\) at least \(C^1\) throughout this sector, including the hard edge.

## 2. A sign bound for the weak characteristic equations

Use the material triangle
\[
   .73\le y\le.82,\qquad |x|\le1.25(.82-y).
\]
The maximum squared radius on each slice is bounded by \(y^2+1.25^2(.82-y)^2\). This convex function is at most \(.82^2\), and its value at the base is \(.73^2+.1125^2<T^2\). We bound the continuous second form without differentiating it pointwise.

On a neighborhood where \(L>0\), take the R886 change of variables
\[
 B=\int_0^x u_y(L+N)\,dt,\quad \xi_x=L,\quad \xi_y=M+B,\quad
 v=1/L,\quad w=M/L,\quad R_\pm=w\pm kv.
\]
In the integral, all functions are evaluated at \((t,y)\). The two weak Codazzi equations and the \(C^1\) change give
\[
 v_y=-(w+Bv)_\xi,\qquad w_y=-(k^2v+Bw)_\xi-vu_x(L+N).
\]
Derivatives on the left are at fixed \(\xi\). Upon combining, the conservative flux is \((B\pm k)R_\pm\). The extra source is \(\pm v k_y\), where \(k_y\) is now in Cartesian \((x,y)\). Indeed \(v k_y|_\xi+k_\xi(w+Bv)=v k_y|_x\). Since \(B_\xi=v u_y(L+N)\) and \(k_\xi=v k_x\) are continuous, each characteristic flow admits the moving-strip test of R886 for continuous weak solutions. Dividing by the flow Jacobian gives, along that flow,
\[
 \frac{dx}{dy}=-R_\mp,\qquad
 \frac{dR_\pm}{dy}=-(u_x+u_y R_\pm)(1+R_+R_-)
                    \ \pm v(k_y-k_xR_\pm).
\]
This argument uses \(C^2\) of the unknown immersion. The spatial derivatives of \(k\) belong to the specified material.

Put \(S_+=R_+\), \(S_-=-R_-\). At the base both equal one. Bootstrap \(0<S_\pm<1.2\) and \(L>0\) on the triangle. Backward characteristics stay inside it because their physical speeds have magnitude below \(1.2<1.25\). Along either characteristic
\[
 \frac{d\rho}{dy}=(y-xR_\mp)/\rho>0,\qquad
 k_y-k_xR_\pm=k_\rho(y-xR_\pm)/\rho\le0 .
\]
Thus the variable-\(k\) term lowers **both** \(S_\pm\). Here \(|1+R_+R_-|\le1\), \(|u_x|<.18,\ |u_y|<1.12\). The entire contribution in absolute value of the first source is at most \(.09(.18+1.2\cdot1.12)<.138\). For the second contribution use \(v=(S_++S_-)/(2k)\le1.2/k\), \(|xR_\pm|\le.135\) and monotonicity on the full radial interval. Its total decrease is bounded by
\[
 1.2\frac{.73+.135}{.73-.135}\int \frac{-k_\rho}{k}\,d\rho
 \ \le\ 1.2\frac{.865}{.595}\log(2/1.27)<.80 .
\]
For example \(\log(200/127)<.455\) follows from the first five positive terms of the exponential at .455. Hence \(.062<S_\pm<1.138\) uniformly on every bootstrap strip. Also \(L=2k/(S_++S_-)\) is bounded above and away from zero. Compactness of slices and continuity extend the argument through the vertex. No reflection symmetry of the unknown shell is used.

## 3. Actual oriented balls of the putative closed surface

In particular,
\[
 |M|=k\,|S_+-S_-|/(S_++S_-)\le2,\qquad
 |N|=2k S_+S_-/(S_++S_-)\le2.4 .
\]
Follow the material low axis \(x=0,\ .75\le y\le.82\). Its physical unit tangent \(T_y^*=e^{-u}F_y\) has derivative \((T_y^*)_y=e^{-u}N\nu\) because \(u_x=0\). Its angle to the starting tangent is bounded by \(.07(2.4)/(25/16)<.108\). The initial tangent has vertical component \(-24/25\) and horizontal magnitude \(7/25\). At every point its vertical component is at most \(-.96\cos(.108)+.28\sin(.108)<-.923\). The normalized Gauss–Weingarten equations give
\[
 |\nu_y|\le e^{-u}\sqrt{M^2+N^2},\qquad
 |\nu_z(0,.82)|\le .28+.07\sqrt{4+2.4^2}/(25/16)<.421,
\]
where \(\nu_z\) denotes the vertical component. At the vertex the distance in height above the prescribed flat bottom is positive (the traveled length is below .12), and at most
\[
 d\le\mathrm{fl}(.81)-(.75)^2-.923(.07)(25/16)<.147.
\]
For \(\tau=.063\), the two possible horizontal feet of the shifted ball centers lie on the actual unmarked flat disk. Indeed the starting radius there is \(T-T^3/3=.609375\), the entire traveled length is below .12, and each shift has magnitude at most .063. All these foot radii lie in \((.25,.828)\).

If the closed surface had reach at least \(\tau\), the opposite-side tangent-ball inequality of R882 would give \(d\ge\tau(3-|\nu_z|)>.162\). For any \(\tau'<\tau\), the upward stationary tangent balls based anywhere on the connected unmarked flat annulus belong to one complementary component. Select the moving tangent ball in the other component, writing its displacement as \(\epsilon\tau'\nu\). Choose the upward stationary ball with the same horizontal center as the selected moving ball. Their centers are at least \(2\tau'\) apart. The signed vertical difference \(d+\epsilon\tau'\nu_z-\tau'\) exceeds \(-2\tau'\) because \(d>0\), so \(d\ge\tau'(3-\epsilon\nu_z)\ge\tau'(3-|\nu_z|)\). Now let \(\tau'\) increase to \(\tau\). This contradiction applies to each exact \(C^2\) realization of the protected material. It does not supply a numerical lower bound on a nonzero metric strain or exclude a different initial profile before \(s=.12\).
