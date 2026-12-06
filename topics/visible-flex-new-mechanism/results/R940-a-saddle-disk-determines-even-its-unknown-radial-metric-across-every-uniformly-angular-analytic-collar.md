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
