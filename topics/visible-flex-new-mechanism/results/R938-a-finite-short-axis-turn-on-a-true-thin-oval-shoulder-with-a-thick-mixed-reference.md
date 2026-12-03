# A finite short-axis turn on a true thin-oval shoulder with a thick mixed-curvature reference

There is a rotational metric \(dt^2+p(t)^2du^2\) with a closed rotational reference of diameter \(D_0<2.32\) and reach at least \(0.30\). The entire waist path from the circle to the original thin R938 oval carries embedded isometric shoulders on this fixed metric. Their principal curvatures have absolute value below \(4.143<10/D_0\). At the terminal oval the upper short-axis meridian turns outward from vertical by more than \(0.182\) radians before leaving the shoulder. The reference beyond the shoulder includes a separate negative-curvature annulus and a regular spherical pole.

Only the reference is closed here. An all-time closed family must also match the remaining material at the true outlet and verify its own global normal neighborhoods. The previously derived \(0.17\) necessary turn applied to a different cap remainder.

## The waist path and the common collar

Use the original outward normal angle \(x\) and the terminal curvature radius
\[
 \rho(x)=.24+\frac{cb^2}{(\sin^2x+b^2\cos^2x)^{3/2}},\qquad b=.035,\quad1.189<c<1.195 .
\]
Here \(c=.76\pi/(2E(1-b^2))\) with elliptic-integral parameter \(1-b^2\). For \(0\le\sigma\le1\) the planar support \(h_\sigma=1-\sigma+\sigma(.24+c\sqrt{\sin^2x+b^2\cos^2x})\) has curvature radius \(\rho_\sigma=h_\sigma+h_\sigma''=1-\sigma+\sigma\rho\). Label the point \(h_\sigma e_r+h_\sigma'e_\theta\) by its true arclength \(u=\int_0^x\rho_\sigma\,dx\) modulo \(2\pi\). The points \(0,\pi\) are antipodal short-axis labels. The vertical cylinder has half-height .005. With \(b_0=.029,\ k_H=4.143\), the [original normalization](R938-a-fixed-true-negative-oval-outlet-and-the-complete-reset-angular-window.md) gives \(b_0<1/\rho_\sigma<k_H\).

Set \(a=.04,\ d=.0001,\ C=.1,\ v_f=.009,\ S(x)=10x^3-15x^4+6x^5\). Put \(p=1+.005t^4\) on \(0\le t\le a\). Over the next interval prescribe
\[
 p''(t)=(1-S((t-a)/d))\, .06t^2+S((t-a)/d)C .
\]
Then use \(p''=C\) until \(p'=v_f\) at \(t=t_f\). Integrate at each join with the preceding \(p,p'\). The acceleration is nondecreasing, with its first two derivatives matched. We have \(v(a+d)<.000012,\ t_f<.1301,\ 1\le p<1.00118\), where \(v=p'\). The complete sixteen-column state at \(t=.04\) for the terminal oval is the first element of the history array of [the actual inlet solver](../scripts/r938_a_genuine_oval_outlet_and_one_closed_cartesian_cap_on_a_shared_signed_metric.py), in particular on the 2048-point archive of run 47048922707. Its previous final shutdown is not part of the new metric.

## Full-circle continuation for all waist shapes

Use the inward normal, the angular unit tangent \(e=X_u/p\) and the radial unit tangent \(T=X_t\); their shape entries are \(\ell,m,n\). Set \(L=p\ell,\ q=\sqrt{p''/p},\ d\tau=q\,dt\). At the waist \(L=1/\rho_\sigma,\ m=0\). The [regular inlet proof](R938-a-fixed-true-negative-oval-outlet-and-the-complete-reset-angular-window.md) applies to the initial quartic uniformly in \(\sigma\): its Fourier norm bound for \(P=\rho_\sigma\) follows by convexity from those of \(1,\rho\); \(G=1,\ V=0\), and \(m/q\to0\). Its difference estimates on a narrower strip give continuous dependence in spatial derivatives.

With \(r=(1+m/q)/L,\ s=(1-m/q)/L\), the [full characteristic equations](R938-macroscopic-negative-shoulder-with-an-injective-normal-tube-and-positive-round-disk-area-transport.md) have speeds \(s,-r\) and right sides
\[
 -A(r-s)/2+B r^2s,\qquad A(r-s)/2+B rs^2,\qquad
 A=(\log(p^2q))_\tau,\quad B=pv q .
\]
They apply to the specified \(p\). Here \(A\ge0\) because \(p^2q=p^{3/2}\sqrt{p''}\) is nondecreasing, \(B\ge0\), and \(B\,d\tau=v\,dv\). A common minimum cannot decrease and at a common maximum \(M\) the source is at most \(BM^3\). Thus
\[
 1/k_H\le r,s\le M(v)=(b_0^2-v^2)^{-1/2}.
\]
On any compact interval starting at positive time the cited equations for \((r+s)r_u,(r+s)s_u\) are linear transport equations with bounded coefficients under these bounds. Gronwall first bounds the gradients, after which differentiation gives the smooth positive-time continuation and continuous dependence on the parameter through \(t_f\). The initial frame and positions develop around the entire circle, because the Gauss–Codazzi system propagates the angular frame and closure constraints with the initial identity monodromy.

In the exact development
\[
 \ell=2/[p(r+s)],\quad m=q(r-s)/(r+s),\quad n=-2p''rs/(r+s).
\]
The determinant is \(-q^2\); the trace \(2(1/p-pq^2rs)/(r+s)\) decreases in either positive variable. At equal arguments \(1/k_H\) and \(M(v)\) the eigenvalues are explicit. Monotonicity in the trace bounds both eigenvalues between \(-p''M(v)\) and \(k_H/p\), with \(p''M(v)<3.64\). The upper inequality is strict relative to \(4.143\) by the strict initial bound on the compact family.

The turning speed of a meridian is \(|n|\), so its angle to vertical is at most \(\int p''M(v)dt=\arcsin(v/b_0)<.317\). Thus \(|T_h|<.311,\ T_z>.949\); subscripts \(h,z\) denote horizontal and vertical components. Since \(|m|\le q\), \(|e-e(0)|,|e_z|\le\int q\,dt\le\sqrt{.06}\,a^2/2+\sqrt C(t_f-a)<.029\). The horizontal displacement from the labelled waist point is at most \((p-1)/b_0<.041\). Each waist is a positive planar parallel of radius \(1-.76\sigma\ge.24\), so its normal foot arclength \(U\) is smooth over this displacement and the straight line leading to it. There \(|dU|\le 1/(1-.041k_H)<1.206\). The present foot tangent \(\xi\) differs in angle from the original waist tangent by at most \(k_H(1.206)(.041)<.206\), hence \(\xi\cdot e_h>\cos(.206)-.029>.94\). For each fixed \(t\), the complete map \(u\mapsto U\) increases strictly and has degree one. At fixed \(U\), the height derivative equals
\[
 T_z-e_z\,(\xi\cdot T_h)/(\xi\cdot e_h)>.949-.029(.311)/.94>0 .
\]
Thus the horizontal foot and height separate the whole shoulder including its terminal circle. The two reflected shoulders move strictly away from the vertical cylinder and match its two-jets because \(v=n=m=0\) at their starts.

## A lower bound for the actual short-axis turn

Set \(\sigma=1\). Reflection and uniqueness give \(m=0\) at \(u=0\); there \(r=s=1/L\). In the fixed short-axis plane the angle from vertical towards the exterior satisfies \(\theta_t=-n=p''r\), since \(T_t=nN\) and the initial normal points inwards.

Any backward characteristic from that axis, including arbitrary switches between the two speeds, travels at most \(\int qM(v)\,dt\) in waist arclength. Over the first piece this is less than \(\sqrt{.06}\,a^2 M(v_f)/2<.0072\); over the ramp it is at most \(d\sqrt C M(v_f)<.0012\). On the constant-acceleration piece \(q\,dt\le dv/\sqrt C\). Thus the foot interval at current \(v\) lies within \(|u|<J(v)=.010+116v\), as \(M(v_f)/\sqrt C<116\). On this backward cone the pair \(r,s\) stays above the minimum initial \(\rho\) on its base: the cone boundary speed dominates both characteristics and at a first common constant lower value the reaction is nonnegative. Start at positive time and pass to the uniform inlet limit. This localization uses true physical arclength.

For \(x\in[0,\pi/2)\), substitute \(y=\tan x/b\). Direct calculation gives
\[
 u=.24\arctan(by)+c\int_0^y\frac{\sqrt{1+b^2w^2}}{(1+w^2)^{3/2}}\,dw
 \ge \frac{cy}{\sqrt{1+y^2}},\qquad
 \rho=.24+\frac cb\left(\frac{1+b^2y^2}{1+y^2}\right)^{3/2}.
\]
For \(|u|\le J<c_0=1.189\), reflection and \(3/2<2\) give
\(\rho\ge.24+(c_0/b)(1-(J/c_0)^2)^2\). Integrate from \(v_1=.000012\) to \(v_f\), omitting earlier nonnegative turn. With \(g(y)=y-2y^3/3+y^5/5\),
\[
 \theta(t_f)\ge .24(v_f-v_1)+\frac{c_0^2}{116b}
 [g(J(v_f)/c_0)-g(J(v_1)/c_0)]>.182 .
\]
Indeed \(J(v_f)/c_0\in(.88,1)\), \(J(v_1)/c_0<.01\), \(g(.88)>.530,\ g(.01)<.01,\ c_0^2/(116b)>.348\). This turn is accumulated by a single regular full-circle field.

## Thick closed reference and a separate negative annulus

Let \(p'=\sin\psi,\ z'=\cos\psi,\ z(0)=.005\). At \(t_f\) put \(\psi_f=\arcsin(.009)\) and \(\alpha=C/\cos\psi_f<.101\). On an additional length \(h=.003\) prescribe
\[
 \psi'(t_f+x)=\alpha(1-S(x/h))-c_* S(x/h),\qquad 0\le x\le h.
\]
Determine \(c_*\) by \(c_*p_B=\cos\psi_B\) at \(B=t_f+h\), selecting the smallest root in \([.995,1.005]\). For every trial in that interval \(0<\psi_B<.010,\ 1<p_B<1.00122\), so the continuous difference has opposite signs at the endpoints. The next meridian is a circle of radius \(S_*=1/c_*\), with \(\psi=\psi_B-c_*(t-B)\), \(p_{\rm sph}=S_*\cos\psi,\ z_{\rm sph}=z_c-S_*\sin\psi\), \(0<z_c=z_B+S_*\sin\psi_B<.149\). It matches both derivatives and reaches the regular pole at \(\psi=-\pi/2\).

On this circle change the radial profile in true material arclength by
\[
 p=p_{\rm sph}-\tfrac14\epsilon^2(1-y^2)_+^3,\qquad
 \epsilon=.04,\quad y=(t-B-.30)/\epsilon .
\]
Define \(z\) by integration of \(\sqrt{1-p'^2}\) from its actual starting height, so the final sphere is translated vertically by the actual accumulated change. The increment and its first two derivatives vanish at its ends. For \(f=(1-y^2)^3,\ |y|\le1\), we have \(|f'|<2,\ |f''|\le6\) by differentiation, \(f''=-6+36y^2-30y^4\). At its center \(p''=-c_*\cos\psi+1.5>0\). Outside its support both adjacent sphere patches have positive intrinsic curvature. This is a second, separated negative-curvature region on the same full input.

On the support, \(|\psi|<.35,\ |\delta p|\le.0004,\ |\delta p'|<.020,\ |p'|<.364,\ p>.93\). The derivative of \(\sqrt{1-v^2}\) thus gives \(|\delta z'|<.008\), for a total \(|\delta z|<.00064\). The original sphere lies in a ball about the origin of radius \(S_*+|z_c|<1.155\), and on or after the bump the position changes by less than .0011. On the earlier meridian \(p<1.00122,\ z<.139\). Reflection and inclusion of the waist cylinder give \(D_0<2.32\).

The rotational principal curvature magnitudes are \(z'/p\) and \(|p''|/z'\) in the open meridian. On the new bump they are bounded by \(1/.93\) and \((1.005+1.5)/\sqrt{1-.364^2}<2.70\). On the sphere they equal \(c_*\). On the short join \(|\psi'|\le1.005\) and \(p\ge1\); on the initial negative band \(p\ge1,\ |p''|\le.1,\ |p'|\le.009\). These are pointwise bounds for the actual new reference.

For \(|d|<.30\) the signed normal surfaces have meridians \((p+d z',z-dp')\), joined across the cylinder and reflected at the equator. At nonpoles their radii are positive by \(z'/p<2.70\) and their heights strictly increase along the whole bottom-to-top oriented meridian by \(z'-dp''>0\). At fixed interior height and azimuth the radius derivative with respect to \(d\) equals \(1/z'>0\), since the radial derivative in \(t\) equals \(p'(1-dp''/z')\). The set of admissible offsets for a fixed height is an interval, from the two pole heights \(\pm(z_{\rm pole}+d)\). Only the respective poles have zero radius, and their heights strictly separate in \(d\). The normal parametrization is therefore injective on all these offsets. Existence of nearest points on the closed compact reference gives reach at least .30.

The change of the short-axis antipodal chord enforces \(\delta_{\rm mat}\ge1-(.24+cb)>.718\) for any complete extension keeping these labels, under a single arbitrary orthogonal rigid alignment and translation. The terminal long-axis chord \(2(.24+c)>2.858>D_0\) also gives positive Hausdorff separation from every rigid copy of the reference. Both comparisons use this input's own diameter. The remaining two-dimensional geometric problem starts from the true noncircular outlet and includes the later mixed-curvature region and the pole.
