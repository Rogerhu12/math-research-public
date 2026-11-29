# R849. The true vertical cap bounds the signed work, and a transverse correction changes the angular metric

Use the complete R743 terminal turn and the R750 comparison pose of R846. Work in the rigidly transported coordinates of one physical disc; all integrals use its actual material. Let \(a<u<b,\ c=\cos\theta>0,\ p=\sin\theta,\ \kappa=\theta'>0,\ h=1+kQ\), \(Z_u=c e_x-pn,\ Z_s=hT\). At the genuine vertical end \(b=.776-.174(.0005)\) the flat hard core starts and \(p(b)=1\). The clockwise ring has \(\int k=k_T=-2\pi\). The same proper rotation carries all vectors, positions and work expressions to the physical phase.

## 1. Exact endpoint work without dividing the unknown field by the limiting cosine

Let \(F\) be an exactly isometric \(C^2\) field reaching this physical cap with \(F(b,s)=Z(b,s)\). On each *actual radial material line*, the length between \(u\) and \(b\) is \(b-u\). Hence
$$
 n(s)\cdot (F(u,s)-Z(u,s))\le A(u):=\int_u^b(1-p(t))\,dt
 \le (b-u)c(u)^2,\qquad |(F(u,s)-Z(u,s))_x|\le 2(b-u).
$$
Indeed \(n\cdot(Z(u)-Z(b))=\int_u^b p\), and \(1-p=c^2/(1+p)\) with \(c\) decreasing. These inequalities hold without a second rigid inner collar. If the actual immersion agrees with \(Z\) on a nonempty open subset of **each** connected \(k<0\) component on \((l,b)\), R787 gives agreement on those components by the exact argument of R846. For such fields the negative-\(k\) portion of the traction vanishes, so
$$
 W(u;F-Z)\ge -(b-u)(2+c(u))\int k_+,\qquad \liminf_{u\uparrow b}W(u;F-Z)\ge0 .
$$
Apply the R846 equilibrium identity first on \([l,r]\), \(r<b\). Its nonnegative energy grows as \(r\uparrow b\); taking a subsequence realizing the lower limit gives
$$
 \int_l^b\!\!\oint \frac{k_+}{c}|(F-Z)_u|^2+
 \frac{\kappa}{hc^2}|(F-Z)_s|^2\ \le\ 2W(l;F-Z).                     \tag{1}
$$
This also proves finiteness of the nonnegative integral and existence of the limiting work via the compact-interval identity. If \(W(l)\le0\), the integral vanishes and the true anchored positive-Gauss component supplies a fixed point on every circle. Thus the entire strip is rigid down to the actual cap. An open interior coincidence on all elliptic components is sufficient. The flat end and the two limiting jets alone do not establish that coincidence. On the standalone R842 change in the rigid reference, genuine open radial collars inside the positive-Gauss region and a genuine unchanged left circle are present; an exact compactly supported shape different from \(Z\) is thereby excluded. On the observed R827 field only its prescribed material is known to be fixed. Its terminal journal gives no certificate of this interior coincidence. The R846 waves at positive phase move throughout every elliptic component and violate precisely that separate hypothesis.

## 2. A nonsingular material identity for every actual parent

Take \(V=F-Z\). Allow any \(C^1\) periodic finite position and write \(\delta E=|F_u|^2-1,\ \delta G=|F_s|^2-h^2\). With \(n=n(s)\) write
$$
 D(u,s)=\int_u^b |F_t(t,s)+n(s)|^2\,dt .
$$
Squaring \(F_t+n\) in the world frame and integrating along the true line yields
$$
 n\cdot V(u,s)=n\cdot V(b,s)+A(u)+\tfrac12\int_u^b\delta E(t,s)\,dt-\tfrac12D(u,s).
$$
Independently, the integration by parts \( \oint k n\cdot V=-\oint T\cdot V_s\) and the exact square for \(\delta G\) express the left side using the circumferential metric. With \(L(u)=\oint |V_s|^2/h\), these two formulas give
$$
 L(u)+\oint kD-2k_T A(u)-2\oint k n\cdot V(b,s)
 =\oint\delta G(u,s)/h(u,s)\,ds+\int_u^b\oint k(s)\delta E(t,s)\,ds\,dt . \tag{2}
$$
All coefficients are bounded up to \(b\). This identity holds for an arbitrary nonrigid parent as written, without filling any term from the rigid source. For exact metric and the prescribed cap it becomes
$$
 \oint k_- D=\oint k_+D+L+2|k_T|A .
$$
For a source-relative metric bound \(\eta\), divide the absolute left side of (2) by \(\oint h+(b-u)\oint|k|\) to get an actual necessary lower bound on \(\eta\). A discrete integration is a numerical read of this test and must retain its quadrature gap. Both components of the original angular/radial vector and every material shoulder are sampled. With no radial integration one also has
$$
 W(u)=\oint k V_x+\frac{\tan\theta}{2}\oint(\delta G-|V_s|^2)/h.
$$
This agrees with the R798 circle balance. Formula (2) at the genuine terminal cap removes the singular multiplier and keeps its complete boundary trace.

## 3. Sharp limitation for two axial columns, including a nonrigid parent

Fix the actual transverse projection \(Y=(F_y,F_z)\) of any surface at a true material label, and put \(C=g^{-1/2}(dY)^\top dY\,g^{-1/2}\). Varying the axial differential at that label adds \(vv^\top\) to \(C\). If \(c_1\ge c_2\ge0\) are its eigenvalues, the exact minimum over all axial differentials is
$$
           \inf_v\|C+vv^\top-I\|_{\rm op}=|c_1-1|.                       \tag{3}
$$
For \(c_1>1\) test the eigendirection for \(c_1\); for \(c_1\le1\) test a direction perpendicular to \(v\). To attain the lower bound add \((1-c_2)_+\) in the smaller eigendirection. The minimum is pointwise: differential exactness, centers and both hard material sets can impose more restrictions. In particular, no number of axial-only parameters can repair a fully fixed transverse projection if an actual point violates (3) at the requested tolerance.

For the rigid reference \(Y=\gamma-Qn\), its two source-orthonormal tangent vectors are \(-p n,T\). Hence an exact axial completion \(X\) requires \(X_s=0,\ X_u=\pm c\). On the connected open fillet the sign cannot change. The cap value fixes the constant, giving the original meridian or its reflection across the plane of the cap. A second correct boundary axial value at any \(l<b\) rules out that reflection, since \(\int_l^b c>0\). Thus the two R846 axial columns, with all other controls fixed on this reference, cannot give a nontrivial exact isometry; for *any* original coupled parent their best possible pointwise result is bounded by its own projected metric (3). No such lower bound was computed for the 3269 real R827 coordinates by their terminal success status. The full scientific input must read that parent and its angular/mixed/radial errors. It retains all of its transverse changes and the material receivers.

## 4. A transverse position change cancels the leading angular error everywhere on the true fillet

Use the R846 explicit field \(Z+\epsilon f(1+\alpha\chi)e_x\) and either signed \(\alpha\). Here \(f=f_*\) as in its §5, \(\chi\) is supported on two subintervals of one true upper shoulder where \(k=k_*>0\), and \(h_*=1+k_*Q\). Define
$$
 I_\chi=\oint \chi_s^2,\quad
 y=\frac{\alpha^2 I_\chi}{2k_T},\quad
 w(s)=y\int_0^s k(\sigma)d\sigma-\frac{\alpha^2}{2}\int_0^s\chi_\sigma^2d\sigma,\quad
 H(s)=w(s)T(s)+yn(s).
$$
The two **true** complete integrals make \(w(P)=w(0)=0\); its first two derivatives and those of \(H\) agree across the marked seam. One has \(H_s=-\alpha^2\chi_s^2T/2+k w n\). In the same physical placement form
$$
 F=Z+\epsilon f(1+\alpha\chi)e_x+qH,\qquad q=\epsilon^2 f^2/h_* .
$$
The actual source and both hard open regions are unchanged through order two; the transverse curves are not held fixed. On \(\operatorname{supp}\chi_s\), \(h/h_*=1\); outside, the tangential component of \(H_s\) is zero. Consequently on the **whole genuine circumference**, without dropping a finite term,
$$
  G-h^2=q^2|H_s|^2.
$$
Writing \(d=\epsilon f(1+\alpha\chi)\), the other two rows are equally explicit:
$$
 E-1=2c d_u+d_u^2-2p q_u\,n\cdot H+q_u^2|H|^2,\qquad
 F_u\cdot F_s=(c+d_u)d_s-pq\,n\cdot H_s+hq_uT\cdot H+qq_u H\cdot H_s .
$$
The six additional physical jets are \(qH,q_uH,qH_s,q_{uu}H,q_uH_s,qH_{ss}\). In particular the angular improvement from order \(\epsilon^2\) to order \(\epsilon^4\) is genuinely achieved by the same finite position; it does not cancel either of the other two equations. The transverse vector is active on open sets since \(\chi_s\) is nonzero there, and the old two signs, full old operator and original physical tests must remain. For a general parent \(B\), the additional Gram includes \(2(B_s-Z_s)\cdot qH_s\) as well as the real original axial change; neither is borrowed from the reference cancellation. Finite polynomial radial/periodic realizations use their own derivatives and full actual residuals. The true reach, supports, hard traces, comparison between representations and all-phase diameter need their respective original qualifications.

R827 completed its first real allocation with zero accepts, a 3269-parameter phase-one field, and a still-pending inherited R805 Cartesian block. Its record did not evaluate (1)–(3). Original operator data and the prior frontier remain attributed to that allocation; every new projected metric, vertical-end work and transverse column is a separate genuine physical read.
