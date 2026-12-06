# A saddle disk determines even the unknown radial metric across an angularly analytic collar

Consider an oriented immersed annulus attached with its entire true circle of two-jets to a truncated scale-one Enneper disk \(0<p\le q\). Suppose the first form of the joined annulus is **any** positive rotation-invariant metric on the given angular material coordinates. Its coefficients may be chosen freely outside the disk. Angle-dependent changes of the radial foliation are outside this hypothesis. Use outgoing orthogonal arclength \(s\) and angle \(u\); subtracting an \(s\)-dependent phase and reparametrizing \(s\) achieves
\[
      g=ds^2+P(s)^2du^2 .
\]
It preserves angular Fourier degree. Orient the initial basis by the true outgoing normal-to-circle tangent of the disk. On it \(ds=(1+p^2)dp,\ P=p(1+p^2)\).

Write \(e_1=\partial_s,\ e_2=P^{-1}\partial_u\), and denote the entries of the shape form in this basis by \(n=b_{11},m=b_{12},k=b_{22}\). It suffices that the immersion be \(C^2\) in space, the arclength chart regular, \(P\) be \(C^2\), and the Gauss and Codazzi identities hold (the two Codazzi identities may hold weakly in \(s\)). On each closed local \(s\)-interval require one positive angular strip on which the three shape entries extend holomorphically, are locally uniformly bounded, and are continuous in real \(s\) on smaller strips. In particular this includes a \(C^2\) finite-angular-degree position field in the stated arclength chart: \(N=P^{-1}X_s\times X_u\), hence the shape entries have uniformly finite angular degree there. The period is \(2\pi\). The hypotheses impose no analytic dependence on \(s\).

Then both the metric and the full immersion are the continuation of the original Enneper disk, for as long as this positive regular annulus exists. In particular such an annulus cannot terminate on a round horizontal planar open collar with the usual polar angle, since the Enneper continuation has
\[
      P'(s)=\frac{1+3p^2}{1+p^2}>1
\]
at every positive finite \(p\). On either orientation of an ordinary planar round collar \(|P'|=1\). The assertion concerns exact isometry. A numerical Gram tolerance on a single mesh, or existence of a sequence with increasing angular complexity and shrinking analyticity widths, is a different question.

## Closing the equation for an unknown metric function

With \(h=P'\) and \(K=-P''/P\), the equations in this orthonormal frame read
\[
 kn-m^2=K,\qquad
 m_s=P^{-1}n_u-2hm/P,\qquad
 k_s=P^{-1}m_u+(h/P)(n-k),\qquad
 P'=h,\quad h'=-KP.
\]
The base continuation has
\[
 k_0=-a(s)\cos 2u,\qquad m_0=-a(s)\sin 2u,\qquad
 n_0=a(s)\cos 2u,\qquad a(s)=2/(1+p^2)^2 .
\]
Subtract the two Gauss identities for any comparison immersion, using \(\Delta f=f-f_0\):
\[
       k_0\Delta n-\Delta K=(m+m_0)\Delta m-n\Delta k .
\]
At the *known* angle \(u=\pi/4\) its first term vanishes. Since \(K\) and \(K_0\) are independent of angle, this immediately bounds their difference on the whole circle by the real sup of the right-hand side. No regularity of zeros of the comparison immersion is required.

Choose \(d>0\) with \(2d\) inside a common angular strip, locally in \(s\). For each width \(d\le w\le2d\), \(k_0\) on \(\Im u=\pm w\) has modulus at least \(\min a\,\sinh(2d)>0\). Divide the displayed difference identity on **those two lines only**. The maximum modulus principle on the periodic cylinder for the holomorphic function \(\Delta n\) yields
\[
    |\Delta K|+\|\Delta n\|_w
        \le C\big(\|\Delta m\|_w+\|\Delta k\|_w\big).
\]
The constant is locally uniform in \(s\) and the stated range of widths. This avoids the division by \(k\) at the true characteristic points on the rim. Bounded positive \(P,P_0\) and the other holomorphic coefficients now allow a single angle derivative in the difference of all four differential equations. Let \(M_w(s)\) be the maximum of \(|\Delta P|,|\Delta h|,\|\Delta m\|_w,\|\Delta k\|_w\). From equal initial data at \(s_0\), for \(d\le w<w+\eta\le2d\),
\[
 M_w(s)\le (A/\eta+B)\int_{s_0}^s M_{w+\eta}(t)\,dt .
\]
Indeed \(\partial_u\Delta n,\partial_u\Delta m\) use Cauchy's estimate on the wider strip. All remaining terms have bounded coefficients, including the base derivatives multiplying \(\Delta(1/P)\). Weak Codazzi suffices since, under the angular hypotheses, the right sides on compact smaller strips are continuous in \(s\), giving the integrated equations (first on the real line and then by holomorphic continuation).

With \(j\) equal subdivisions of the width \(d\), the upper bound becomes \(\sup M_{2d}(A j/d+B)^j(s-s_0)^j/j!\). For a sufficiently short interval it tends to zero. Repeat along the connected annulus: at every common slice the same original sinusoid, its real zero and its uniform lower modulus on smaller strip boundaries are available. This proves equality of the two forms in the entire collar. Agreement of the true initial frame and position then gives agreement of the immersions by integrating the Gauss–Weingarten frame and position equations along each fixed material meridian. On the Enneper side \(p(s)\) stays positive and finite on every finite forward \(s\) interval.

## A finite Fourier version without complex strip estimates

Let \(\mathcal P_D\) denote the real trigonometric polynomials of angular degree at most \(D\), and assume \(n,m,k\in\mathcal P_D\) throughout a collar. The real linear map
\[
 T_k:\mathcal P_D\times\mathbb R\longrightarrow\mathcal P_{2D},\qquad
                   (b,c)\longmapsto kb-c
\]
is injective whenever \(k\) is nonconstant. If \(kb\) is a nonzero constant, \(k\) is a unit in the Laurent polynomial algebra, hence a monomial. A real-valued monomial on the whole unit circle is constant. If \(kb=0\), then \(b=0\). Thus near any such \(k\), \((T_k^*T_k)^{-1}T_k^*\) is a smooth real matrix taking \(m^2\) to the actual pair \((n,K)\). Projecting the Codazzi right sides onto \(\mathcal P_D\) and adjoining \(P',h'\) gives a locally Lipschitz finite system for \((P,h,m,k)\). Every exact immersion in the class solves it. Since \(k_0\) is nonconstant on every finite positive Enneper circle, ordinary differential equation uniqueness gives the same conclusion. Full-rank of this finite map supplies a local continuation test also for other actual reference immersions.

The result strengthens the earlier whole-circle Taylor calculation for a free radial metric in its angularly analytic setting: an infinitely flat radial change cannot branch while the angular bounds hold. For ordinary smooth angular data, a nonzero function can vanish on an angular interval and the maximum-modulus step has no counterpart. Local smooth fixed-metric characteristic crescents on other actual minimal annuli have precisely that kind of angular support. The [positive wide-mouth hard data](R940-two-eccentrically-widened-horizontal-lids-admit-a-whole-axis-path-of-inner-balls-to-a-moving-saddle-disk-and-strict-hard-size-and-motion-budgets.md) remain compatible with searches outside the uniqueness class; the existence of a complete thick bridge is open.


## It suffices to impose angular regularity only on the scalar mean curvature

The full second-form hypothesis above follows on a continuation from the true Enneper circle if **only its mean curvature** \(H\) has a fixed finite angular band. More generally the same holds if on every compact local radial interval \(H\) alone has a common positive complex angular strip with uniform bounds and continuity on smaller strips. The other curvature components need no angular analyticity assumption at the outset. Keep the original \(C^2\) immersion, radial metric and weak Codazzi hypotheses.

Pass from the radial arclength \(s\) to a conformal coordinate \(x\) by \(dx=ds/P\) and put \(z=x+iu\). Thus \(g=e^{2\sigma(x)}(dx^2+du^2)\), \(t=e^{2\sigma}/2>0\), \(Q=\langle X_{zz},N\rangle\), and the angular clock has only been shifted by an angle depending on the radial coordinate. The standard conformal Gauss and Codazzi equations with this normalization are
\[
 |Q|^2=t^2(H^2-K),\qquad Q_x+iQ_u=t(H_x-iH_u).
\]
These identities also follow by substitution in the Gauss and Codazzi equations at the start of this note. For \(W=Q-tH\) the radial derivative of \(H\) cancels, giving the distributional angular mode equation
\[
 W_j'= j W_j+(2jt-t')H_j,\qquad j\in\mathbb Z.                    \tag{6}
\]
Its integral formula is valid for continuous mode data and \(t\in C^1\). On the native Enneper disk \(x=\log p+\mathrm{constant}\), \(H=0\), and \(Q=C e^{2z}\) with \(C\ne0\), up to the fixed choice of angular orientation or an initial phase. When \(\deg_u H\le M\), modes outside \([-M,M]\) in (6) solve homogeneous scalar equations. Only the inherited order-two mode can remain. Hence \(Q\) and all three entries of the shape form have finite angular degree at most \(\max(M,2)\). This is precisely a case of the complete-circle uniqueness theorem above, including its unknown radial metric.

For an angularly analytic \(H\), take a closed substrip of width \(\eta>0\) on which it is uniformly bounded, so \(|H_j(x)|\le C_\eta e^{-\eta |j|}\). Start at a circle carrying the genuine Enneper data. On \(0\le x-x_0<\eta/2\), (6) implies
\[
 |W_j(x)|\le e^{|j|(x-x_0)}|W_j(x_0)|
       +C(1+|j|)e^{-(\eta-(x-x_0))|j|}.
\]
All three curvature entries therefore have a common smaller strip and are continuous in \(x\) there, by uniform convergence of their Fourier series. The earlier theorem forces the Enneper continuation up to the end of this interval. Restarting there uses its one-mode \(Q\) exactly. Every finite compact radial subinterval can be traversed this way. This argument does not require analyticity of the radial coefficients.

For purely radial \(H\) one can see the locking without a Fourier cutoff argument. Choose a real radial primitive \(A\) with \(A_x=tH_x\), zero on the hard disk. For continuous \(H\) this is given by integration by parts. Then \(Q-A\) is holomorphic and agrees with \(C e^{2z}\) on the original disk collar. Thus on the connected annulus \(Q=A+C e^{2z}\). Since \(|Q|\) is radial by Gauss, its angular order-two cross term forces \(A=0\), and \(H_x=0\). The actual continuation is minimal; its matched open disk determines its spatial continuation. In particular simply assigning a radial, nonconstant mean curvature in a new side band, while keeping a radial first form, cannot lead from this true hard disk to the stationary circle. A successful nonanalytic route on such a material foliation must release the angular behavior of \(H\) itself.
