# R908. A continuously changing common longitudinal contraction cannot hold around a whole regular material level of a closed embedded surface

Let \(F_t\) be exact \(C^2\) isometric embeddings of a compact surface with a fixed metric \(g\). Fix a unit world direction \(e\) and denote \(X_t=e\cdot F_t\). Let \(C\) be a connected component of a regular level \(X_0=s_0\). It is an embedded material circle. Suppose on a neighborhood of \(C\) the physical longitudinal coordinate satisfies \(X_t=f_t(X_0)\). There cannot be a nondegenerate interval of attained values of \(c=f_t'(s_0)\) strictly between 0 and 1. In particular a continuous common longitudinal law cannot change that derivative continuously down from 1 to any value strictly between 0 and 1. This gives a constraint on a proposed representation, independent of the shapes or convexity of its level loops.

Parametrize \(C\) by original unit arclength \(l\) and orient it once. The original material conormal \(\nu=\nabla_g X_0/a\), \(a=|\nabla_g X_0|\), is a continuous unit vector field along it. By compact regularity \(0<a_{\min}\le a\le1\). Write \(\tau_t=(F_t)_l\), let \(j_t=e\times\tau_t\) be the chosen oriented normal in its world level plane, and write \((F_t)_{ll}=k_t j_t\) for its planar signed curvature. These formulas make sense at zero curvature and the same parameter is unit speed for every isometry. The material geodesic curvature with the chosen conormal,
\[
 q(l)=\langle\nabla^g_{\partial_l}\partial_l,\nu\rangle
      = k_t\langle j_t,dF_t(\nu)\rangle ,
\]
is independent of \(t\). Since \(dF_t(\nu)\) is unit and perpendicular to \(\tau_t\), its \(e\)-component is \(c a\). Thus its \(j_t\)-component \(b_t\) satisfies \(b_t^2=1-c^2a^2\). For \(0<c<1\) this never vanishes, so \(b_t\) has one sign around the entire circle. At time zero \(q=k_0b_0\), where the continuous real \(b_0\) may vanish or change sign.

Each \(F_t(C)\) is a regular simple closed planar curve, so its signed total turning is \(2\pi\) or \(-2\pi\). Hence for every attained \(c\) under consideration,
\[
 I(c)=\int_C\frac{q(l)}{\sqrt{1-c^2 a(l)^2}}\,dl\ \in\ \{-2\pi,2\pi\}.
\]
No agreement of the two orientation signs across different embeddings is needed. The integral is analytic for real \(|c|<1\), by the uniformly absolutely convergent power series for the kernel on every compact subinterval. On the alleged nondegenerate interval continuity makes \(I\) constant, with value \(\pm2\pi\). The identity theorem makes it constant throughout \((-1,1)\). Evaluating and differentiating the series at zero gives
\[
 \int_C q\,dl=\pm2\pi,\qquad
 \int_C q\,a^{2m}\,dl=0\quad(m=1,2,\ldots).
\]
On \([a_{\min}^2,1]\) polynomials approximate \(1/x\) uniformly. Therefore \(xP(x)\) approximates the constant 1 there. Integrating these approximants with the bounded density \(q(l)dl\) gives \(\int_Cq=0\), a contradiction. Equivalently one can use the explicit polynomials \(1-(1-x)^N\), which have no constant term and converge uniformly to 1 on that same interval.

For a single phase and a convex original regular loop there is also a direct statement. Its unsigned total curvature is \(2\pi\). The pointwise identity gives
\[
 |k_t|=|k_0|\frac{\sqrt{1-a^2}}{\sqrt{1-c^2a^2}}<|k_0|
\]
where \(k_0\ne0\). The new loop then has total absolute curvature strictly below \(2\pi\), contrary to its turning number. The continuous-family statement above also covers nonconvex original level curves.

R907 uses one physical function \(f_t\) for the longitudinal coordinates on its prescribed middle and two cap disks. Its slanted shoulder fibers have an independent longitudinal component throughout their interiors. The neighborhood assumption here would be an additional restriction on those unknown shoulder fields. This argument supplies no positive finite Gram error floor from the tolerance \(10^{-6}\) and puts no restriction on a deformation with genuinely varying shoulder longitudinal position outside the stated hypothesis.
