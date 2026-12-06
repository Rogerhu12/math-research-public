# A transverse metric obstruction for material meridians confined to fixed physical bearings

Take any regular completion of the moving ruled rim to a common positive spherical rim about the \(x\)-axis. The sphere may translate along this axis. Work on the same positive side meridian under the two specified mirror symmetries. Let the entering radius at phase \(\lambda\) be \(R_{\lambda,\rm in}>0\), and suppose the terminal spherical radius in this mirror is the same \(R_{\rm out}>0\) at all phases. These radii mean distance to the \(x\)-axis.

Assume a material strip \((s,\theta)\) has its incoming and outgoing edges at \(s=0,1\). Suppose every \(s\)-curve remains in its own physical meridian half-plane \(\beta=\beta_\lambda(\theta)\). Allow each \(\beta_\lambda\) to be an arbitrary circle diffeomorphism taking the designated material meridian to the given mirror, and allow arbitrary regular longitudinal reparametrizations. Then at the two phases \(1,1/5\) the true rim in this problem imposes a relative common-metric error
\[
 \epsilon>0.26680 .
\]

Indeed the transverse quotient length in any material metric \(G\) is
\[
 m=\sqrt{\det G/G_{ss}}
   =\min_z\lVert X_\theta+zX_s\rVert .
\]
At the spatial mirror, the tangent plane contains the meridian tangent and the perpendicular azimuth direction. (The smooth crossing is transversal at the regular positive cylindrical boundary.) Thus \(m=R|\partial_\theta\beta|\). If \((1-\epsilon)g\preceq G_\lambda\preceq(1+\epsilon)g\), the quotient lengths at either boundary have pairwise ratio at most \(k=\sqrt{(1+\epsilon)/(1-\epsilon)}\). Dividing the two boundary comparisons cancels both angular derivatives and the common terminal radius:
\[
 \frac{R_{1/5,\rm in}}{R_{1,\rm in}}\ \le\ k^2 .
\]
The [directed true-rim bounds](R940-two-material-side-meridians-exclude-every-positive-round-hemisphere-equator-within-the-longitudinal-graph-and-initial-diameter-budget.md) give \(R_{1/5,\rm in}>5.715624\) and \(R_{1,\rm in}<3.308053\). Their ratio exceeds \(1.72779\), proving the stated bound. The argument concerns the angular registration along the intervening meridians; it uses neither the center trajectory nor a choice of curvature budget and allows any positive spherical cut angle.

More generally suppose the material mirror stays in the same spatial mirror for all \(s\) but neighboring bearings vary with \(s\). Write \(b_\lambda(s)=|\partial_\theta\beta_\lambda(s,\theta_{\rm mirror})|\). Then
\[
 k^{-2}\frac{R_{1/5,\rm in}}{R_{1,\rm in}}
 \le
 \frac{b_{1/5}(1)/b_{1/5}(0)}{b_1(1)/b_1(0)}
 \le
 k^{2}\frac{R_{1/5,\rm in}}{R_{1,\rm in}} .
\]
This specifies the relative change of angular stretch required between the two genuine edges. It permits arbitrary radial dependence and does not exclude such registrations.

## A physical circumference equation and a positive material angle

For profiles \(X_\lambda(s,\beta)=(x_\lambda,R_\lambda e_\beta)\), let the transverse physical scale \(a_\lambda(s)>0\) multiply \(R_\lambda\), with the common axis as origin. At fixed \(s\) the physical perimeter is
\[
 P_\lambda(a)=\int_0^{2\pi}\sqrt{x_\beta^2+
                      a^2(R_\beta^2+R^2)}\,d\beta .
\]
For a positive radial graph its range is \((\int|x_\beta|,\infty)\) and its derivative is strictly positive. Thus every common proposed circumference above those lower endpoints determines a unique positive physical scale at each phase. Mark the resulting latitude by angle \(\theta=2\pi l_\lambda(s,\beta)/P_*(s)\), where \(l_\lambda\) is the physical partial arclength measured from the same mirror. This gives \(G_{\theta\theta}=(P_*/2\pi)^2\) on every regular latitude. It also yields the required angular stretch change at the mirrors. Both remaining tensor components and all spatial curvature and ball conditions retain their full constraints.

For a finite smooth surface evaluation let \(v=|X_\beta|\) and \(T=X_\beta/v\). The complete second derivative of the partial arclength uses only its spatial two-jet:
\[
 (l_\lambda)_{ss}=
 \int_0^\beta\!
 \left(\frac{|X_{s\beta}|^2-(T\cdot X_{s\beta})^2}{v}
                 -T_\beta\cdot X_{ss}\right)d\zeta
 +[T\cdot X_{ss}]_0^\beta .
\]
This follows by differentiating smooth approximations and integrating by parts. A \(C^2\) regular graph permits passage to the limit uniformly on compact regular patches because the expression on the right involves only two derivatives. The boundary term cancels for the complete perimeter. The scalar root and inverse angle therefore admit their material two-jets from the same data. The exact circumference and remaining tensor components can be tested on separate quadrature layouts. At both ends of a \(C^2\) material graph with the same incoming metric germ and same spherical outgoing germ, choose a target \(P_*\) with the common value and two derivatives. The transverse scale has jet \((1,0,0)\) there. The angular arclength coordinate restores the prescribed seam whenever the adjoining material latitude already has constant speed and its angular two-jet agrees by the same partial arclength identity.

The [two complete evolving meridians and the actual round sector](R940-two-complete-fixed-length-mirror-meridians-and-one-separated-positively-curved-round-disk-exist-through-the-entire-translation-disk-motion.md) supply the input. The [full physical shape and two-dimensional material evaluation](../scripts/r940_construct_complete_spatial_caps_by_normalized_true_meridian_arclength_and_exact_scalar_transverse_circumference_matching_before_material_relaxation.py) uses a genuine meridian arclength clock, solves the transverse size equation, and includes angular, mixed, and longitudinal material second derivatives in the pullback. Continuous exact formulas and measured quadrature residuals are reported separately.
