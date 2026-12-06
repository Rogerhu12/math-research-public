# A raised radial core gives four actual upper pieces with finite curvature and all ordered-ball gates passing

This construction changes the physical input after the retained-field audit located the old \(13.19\) core-curvature defect in the outer layer. It does not rerun the 42-coefficient graph fit. The actual new upper lobe consists of a radial floor, an upper normal fan, a vertical curtain, and a lower normal fan, on the newly certified thin eccentric lower hardware.

The returned object still has \(C^1\) fan seams. The rotational inner quarter from the lower planar opening to the neck, and an arclength chart covering the very innermost reflected collar, must be explicitly added to its complete cross-piece tests. No complete closed \(C^2\) family or common metric is asserted by the four-piece result.

## One physical change with an analytic radial curvature bound

Use \(q=.865766,\ H=2.15,\ r=.4997,\ R=.4999\), with the certified thin lower body
\(a=1.04,\ell=1.041,r_s=.5002,\tau=.0005,e=.002,c=.05,\delta=.0002\).
Its actual quarter travel is \(g=.5004500124940106\), and the core neck is
\(p_0=a-g-R=.03964998750598947\).

Let \(f_0(\rho)\) be the actual reflected core floor from the preceding construction. With the downward unit normal, its meridional principal curvature is
\[
 \kappa_0=-\frac{f_0''}{(1+(f_0')^2)^{3/2}}
 =\frac{\kappa_{\rm roll}}{1+R\kappa_{\rm roll}}
 \le\frac1{r_s+R}.
\]
Set
\[
 y_0(\rho)=\frac{f_0'(\rho)}{\sqrt{1+(f_0'(\rho))^2}},\qquad
 y(\rho)=y_0(\rho)+.16\,S((\rho-.55)/.6),
\]
where \(S(v)=35v^4-84v^5+70v^6-20v^7\) on \([0,1]\), with constant extensions. Define the actual new floor by
\[
 f(\rho)=f_0(\rho)+\int_{.55}^{\rho}
 \left[\frac{y(s)}{\sqrt{1-y(s)^2}}
             -\frac{y_0(s)}{\sqrt{1-y_0(s)^2}}\right]ds
\]
for \(\rho>.55\), and \(f=f_0\) below .55.

This is an exact integral definition; the scientific implementation evaluates its position integral and its analytic first three derivatives. The transition is \(C^3\), and the complete original physical neck is unchanged on an open annulus. For \(\rho\ge.55\),
\[
 y_0(\rho)\le(a-\rho)_+/(r_s+R)<.49,\qquad 0\le y<.65<1.
\]
The inequality \(S'\ge0\) gives the global pointwise curvature bound
\[
 \kappa_{\rm meridian}=-y'
 =\kappa_0-\frac{.16}{.6}S'\le\frac1{r_s+R}.
\]
The angular curvature is \(-y/\rho\le0\). Thus the entire radial core obeys the required upper-curvature inequality analytically. After \(F=C+R N_C\),
\[
 \kappa_F=\frac{\kappa_C}{1-R\kappa_C},\qquad
 -1/R<\kappa_F\le1/r_s.
\]
The radial raise also gives \(f\ge f_0\). It raises the floor without increasing its positive meridian curvature.

There is a useful exact height enclosure for later whole-circle verification. On the raised region the derivative of \(y/\sqrt{1-y^2}\) is at most \(5/2\), because \(0\le y\le13/20\). Therefore
\[
 0\le f(\rho)-f_0(\rho)
 \le \frac52(.16)(.6)\,J((\rho-.55)/.6),
\]
where \(J(v)=0\) for \(v\le0\), \(J(v)=7v^5-14v^6+10v^7-\frac52v^8\) on \([0,1]\), and \(J(v)=v-\frac12\) for \(v\ge1\). This bound needs no numerical integration.

## The full planar domain is injective

The outer horizontal core curve remains
\[
 P_q(u)=((q+A_q)\cos u-B_q\cos3u,\ (q-A_q)\sin u+B_q\sin3u),
 \quad A_q=2Rq/(1+q^2),\ B_q=q^3/3.
\]
It is not assumed to be star shaped. Use the previously defined planar annulus
\[
 P(p,u)=((p+A(p))\cos u-B(p)\cos3u,\
         (p-A(p))\sin u+B(p)\sin3u)
\]
with \(A=A_q I(p)/I(q)\), \(I(p)=\int_{p_0}^p(1-t^2)S((t-p_0)/.03)dt\), and
\(B=p^3S((p-p_0)/.03)/3\).

The new quarter bounds imply \(p_0\in[.0394,.0399]\). With \(k=A_q/I(q)\), the crude estimate obtained by discarding the first ramp integral already gives \(0<k<.86\); the actual evaluation is .8317109038731468. In the ramp \(p\le.0699\), \(A\le kp\), \(A'\le k\), \(B\le p^3/3\), and \(B'\le2.7p^2\). The ellipse part has Jacobian at least \(.14p\); the cubic perturbation changes it by at most \(6.882p^3+2.7p^5<.034p\). It is positive on the entire ramp.

Outside the ramp, the Jacobian is a concave quadratic in \(v=\cos2u\), whose quadratic coefficient is \(2p^3(A'-1)<0\). Its minimum is therefore at an endpoint. Those two values are
\[
 (p-A+p^3)(1+A'-p^2),\qquad
 (p+A+p^3)(1-A'-p^2),
\]
and are positive because \(A'=k(1-p^2)\), \(k<1\). The old phrase “affine in \(\cos2u\)” was corrected in the original note; concavity, not affinity, proves the endpoint reduction. The outer curve is the already proved injective hard-core projection, and the inner circle lies strictly inside it. Positive local degree and boundary degree one give global injectivity. The floor \(C=(P,f(|P|))\) is therefore a genuine single-valued core.

## Four actual pieces and their normals

Let \(C_0(u)\) be the original upper hard-core rim and \(C_1(u)=(P_q(u),f(|P_q(u)|))\). The vertical curtain is
\[
 C_v(v,u)=(1-v)C_0(u)+vC_1(u),\qquad 0\le v\le1.
\]
Its outward unit normal is the true horizontal planar normal
\(N_v=(P'_{q,y},-P'_{q,x},0)/|P'_q|\). Its core principal curvatures are zero and the signed curvature of \(P_q\).

The upper fan joins the hard-core normal to \(N_v\) along \(C_0\). The lower fan joins \(N_v\) to the actual radial-floor normal along \(C_1\). For either edge curve \(C_e\), use its true unit tangent \(t\), normal endpoints \(N_0,N_1\), \(T=t\times N_0\), and the actual oriented angle \(\psi\):
\[
 F(v,u)=C_e(u)+R[\cos(v\psi)N_0+\sin(v\psi)T].
\]
Every position derivative is differentiated from this same formula. The meridian fan curvature is \(-1/R\), while its other curvature is
\(k_e/(1-Rk_e)\), where \(k_e=N(v,u)\cdot C_e''/|C_e'|^2\).
The new source computes the actual cross-product normals and verifies them against the formula, rather than prescribing a convenient normal.

The intermediate finite design calculation on 768 independent rim angles found maximum lower-fan core curvature .9951045378, instead of the unraised curtain’s 1.0842446545. This selected one fixed input. No optimizer or old accepted parameter is hidden in the actual run.

## Returned complete four-piece data

Run **47630576023**, job **146021951916**, trigger **bf19f6d9df9b7f883e92826ac9aa25cdd55da4c8**, used **111.083776822 s** of scientific computation. The two layouts contain **20,736** and **84,700** real physical points. All six lower orders, all six upper orders, all six self orders, the entire axial-center interval and the initial inner-ball diameter checks use those same positions and true normals.

| Quantity | First layout | Independent layout |
|---|---:|---:|
| Maximum positive radial-core curvature | .99990000999904 | .99990000999905 |
| Maximum curtain/fan core curvature | .99445610969482 | .99506162417155 |
| Minimum actual offset factor | .50287139076356 | .50256869407664 |
| Physical minimum curvature | −2.00040008001603 | −2.00040008001603 |
| Physical maximum curvature | 1.99920031989015 | 1.99920031988461 |
| Minimum lower-piece ball clearance over all six orders | .00076620580339 | .00076620580339 |
| Minimum upper-piece ball clearance | \(1.42293\,10^{-6}\) | \(5.06262\,10^{-14}\) |
| Minimum self-ball clearance | \(-5.56\,10^{-16}\) | \(-6.67\,10^{-16}\) |
| Axis-ball clearance | .03985006194725 | .03985006194725 |
| Maximum excess in the static cross-diameter test | −.01183408136839 | −.01177148761190 |
| Maximum excess in the moving/upper diameter test | −1.30429653828694 | −1.30428937476379 |
| Minimum full graph height below the actual hard-core graph | .05491700494145 | .05488087839147 |

Near-zero upper and self gaps occur at coincident or joined physical points. These finite checks have no negative value larger than roundoff; they do not establish a continuous tube certificate. The graph-to-hard comparison uses the true inverse horizontal core map, with residual at most \(2.93\,10^{-13}\), not matching names of different coordinates.

The seam position and two angular derivatives agree to \(1.4211\,10^{-13}\). The offset curvature identity agrees to \(6.04\,10^{-12}\), and the actual normal identities to \(8.72\,10^{-15}\). Independent 64/96-point integration of the same height definition differs by at most \(4.17\,10^{-17}\). Actual position finite differences at four interior points give relative six-jet errors \(3.54\,10^{-7}\) to \(1.15\,10^{-6}\) at step \(2\,10^{-5}\); the smaller step is roundoff limited and is not presented as a refinement theorem.

## Reproduction and what is still missing

- Source `scripts/r940_build_a_raised_radial_core_with_two_actual_normal_fans_and_a_complete_vertical_curtain.py`: **aa609acad4012273d0f9cdd6fbc66858bd0b6a35**.
- Base source: **43676d135239855d535a1c0d4c39c62ad83486bf**.
- Configuration `computations/20261206-a-raised-radial-core-two-normal-fans-and-one-whole-vertical-curtain.json`: **ae0da66be45ad95c9b4bed389268fc8812b9b258**.
- Workflow: **ead77e7f802f1282ab8be56d5fb2840815f97381**.
- Artifact **15979606790**, **28,518,964 bytes**, SHA256 **8ef93af68162c8eaa12692533a930b59420a04e6e39ce98c74b944dddb970830**.
- First full physical member `complete-four-patch-physical-field.npz`, 4,270,912 bytes: **bf90398eb076c227c5b853c9238c9d4698ce637e40d8fe732e0fb96decfeb807**.
- Independent physical member `independent-complete-four-patch-physical-field.npz`, 24,699,853 bytes: **229d740e9bd5ec5c0f7d07bb701db3bee2451f6e61f3fc69c900faa94d87dd04**.
- Final JSON: **14df4fad80de57ed77bbcd02d36a08f296c364dc5e41c3d418d3ad06d93d6d27**.

The next geometry checks add the genuine lower inner quarter
\((a-w(l),d(l))\), normal \((\sin\gamma,\cos\gamma)\), and the innermost reflected arclength collar to all already saved physical pieces. Their new cross tests must use the retained four-piece arrays; no previous four-piece point solve is needed. The fan curvature and complete raised-floor boundary gap also admit direct one-dimensional interval proofs.

Even after these geometry checks, the fan seams need an actual \(C^2\) construction and the motion needs one fixed common metric with the required refinement. Rotating the image of this four-piece lobe and shifting its parameter does not by itself make its metric invariant. This result is an actual geometric starting object, not a solution of the topic.

## 2026-12-06 09:35 UTC: the promised whole-angle and new-neck calculations returned

The [complete new result](../results/R940-the-raised-core-has-a-complete-directed-curvature-cover-and-its-true-rotational-neck-adds-no-new-finite-ball-defect.md) proves the full smooth-piece curvature bound and a rim height gap at least .05380108630114654 with 1,660 certified intervals and no unresolved interval. The genuine lower quarter and reflected arclength neck have been added using the retained four-piece NPZ files, without repeating the original field calculation. Their 458,150-point independent field has all new ordered pairs nonnegative up to roundoff. The full axial passage and convex-hull diameter inheritance for the new neck are proved continuously. Full nonlocal reach, the C² seams and the common metric remain separate tasks.
