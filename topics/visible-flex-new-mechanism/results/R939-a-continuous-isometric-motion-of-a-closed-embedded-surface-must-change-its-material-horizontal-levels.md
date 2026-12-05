# A continuous isometric motion of a closed embedded surface must change its material horizontal levels

**Proved.** Let \(M\) be a connected compact surface without boundary and let \(F_t:M\to\mathbb R^3\), \(0\le t\le1\), be a continuous \(C^2\) family of embeddings with the same first fundamental form \(g\). A continuous choice of unit spatial axis at each time can first be aligned with the fixed vertical vector \(e\) by a time-dependent rigid motion. Put \(q=e\cdot F_0,\ h_t=e\cdot F_t\).

Suppose that, for every \(t\), \(h_t\) is constant on each **connected component** of every level set of \(q\). Then \(h_t=q+c_t\), and \(F_t\) is a single ambient rigid motion of \(F_0\) at that time. In particular \(h_t=\phi_t(q)\) with any common change of height coordinate is included. The hypotheses allow nonconvex sections, multiple boundary components of a sublevel set, critical levels of arbitrary type, horizontal open plateaus and any genus. No continuity or monotonicity of a separately specified \(\phi_t\) is required. The surfaces themselves give the radial derivative used below. This is an exact-family result. It does not by itself rule out one unrefined finite-error input.

## Signed turning on a complete regular level

Take a regular value \(c\) of \(q\) and one component \(C\) of \(q^{-1}(c)\). A compact regular level is a union of circles. A small continuation of this particular component gives a regular annulus with \(q\) as transverse coordinate. This follows by flowing in \(\nabla_g q/|\nabla_g q|^2\) in a collar of the compact level. Hence \(h_t=\phi_{t,C}(q)\) throughout this collar and \(\lambda_t=\phi_{t,C}'(c)\) exists and varies continuously with \(t\). Different components may initially be given different \(\phi_{t,C}\). Write \(p=|\nabla_g q|\) on \(C\). It is bounded above and below by positive constants. Use an oriented unit tangent \(T\) to \(C\) and its material conormal \(V=\nabla_g q/p\). The signed intrinsic geodesic curvature is
\[
                         k_g=\langle\nabla^g_T T,V\rangle .
\]

In every embedding the same parametrized curve lies in a horizontal plane and is simple and regular. Use its unit horizontal normal \(\nu_t=e\times dF_t(T)\). Let \(\kappa_t\) be its signed curvature for that choice. Then
\[
  k_g=\kappa_t\,\nu_t\cdot dF_t(V),\qquad
  (\,\nu_t\cdot dF_t(V)\,)^2=1-\lambda_t^2p^2 .
\]
The second identity follows from the orthonormality of \(dF_t(T),dF_t(V)\) and \(e\cdot dF_t(V)=\lambda_t p\). Necessarily \(0\le x_t=\lambda_t^2\le 1/\max_C p^2\). Whenever the upper inequality is strict the conormal projection has one sign on the *whole* circle. The turning theorem for a simple regular plane curve gives \(\int_C\kappa_t\,d\ell=\pm2\pi\), including for a nonconvex curve. Consequently all such \(x_t\) satisfy
\[
       |J(x_t)|=2\pi,\qquad
       J(x)=\int_C\frac{k_g}{\sqrt{1-x p^2}}\,d\ell .
\]

This real function is analytic throughout \((-\infty,1/\max_C p^2)\). Around each real point of the interval the positive denominator stays uniformly away from zero, and its binomial expansion converges uniformly on the compact circle for a sufficiently small complex increment. Since \(\min_C p>0\), \(J(x)\to0\) as \(x\to-\infty\). Thus \(J(x)^2-4\pi^2\) cannot vanish on an interval. If \(x_t\) changed, its continuous range would contain an open interval strictly below the upper threshold, even if \(x_0\) were exactly at the threshold. We conclude \(x_t=x_0=1\). Continuity from \(\lambda_0=1\) fixes its sign and yields \(\lambda_t=1\) on every such regular component.

At a point with \(dq\ne0\), the submersion theorem and density of regular values approximate the point by points over regular values. Sard's theorem applies to this \(C^2\) map from a surface to the line. Thus \(dh_t=dq\) wherever \(dq\ne0\), by continuity of the covectors. On the interior of \(\{dq=0\}\) every small connected open patch belongs to one level component, so \(h_t\) is constant there as well. All remaining critical points are limits from the regular-point set. This proves \(dh_t=dq\) on all of \(M\), hence \(h_t=q+c_t\).

## Why identical height forces rigid congruence, even across vertical open pieces

Subtract \(c_t e\) and fix \(t\). Orient \(M\) using the initial embedding and transport that material orientation to each image. At each \(p\) there is a unique proper orthogonal \(Q(p)\) taking \(dF_0\) to \(dF_t\) on tangent vectors and the oriented normal \(N_0\) to \(N_t\). This is a \(C^1\) field in \(p\). The tangential components of \(Q^T e\) and \(e\) agree since the height differential is the same. Their normal components agree too: \(|N_t\cdot e|=\sqrt{1-|\nabla_g q|^2}\), independent of time, and a nonzero normal component cannot change sign along the family. At its zeros the equality is automatic. Hence \(Qe=e\) throughout \(M\).

Locally \(Q^TdQ\) is the skew map \(v\mapsto(e\times v)\,\omega\) for a real one-form \(\omega\). Differentiating \(dF_t=QdF_0\) and using exactness gives
\[
 \omega(V)\,e\times dF_0(W)-\omega(W)\,e\times dF_0(V)=0
\]
for any tangent \(V,W\). Wherever \(N_0\cdot e\ne0\), horizontal projection of the tangent plane is invertible and this identity makes \(\omega=0\), so \(Q\) is locally constant there. On the complement \(|\nabla_g q|=1\) and \(dF_0(\nabla_g q)=e\). Use this latter vector for \(V\), with a horizontal tangent for \(W\), to obtain \(\omega(\nabla_g q)=0\). Hence \(Q\) is preserved along every \(\nabla_g q\)-flow line globally, including crossings between the two sets.

The \(C^1\) gradient vector field on the compact surface has a complete flow. If a forward flow from a vertical point never reached a nonvertical point, then \(dq/ds=|\nabla_g q|^2=1\) along it for all positive \(s\), contrary to bounded height. Thus at some finite time the flow takes the point into an open set where \(Q\) is constant. Its inverse flow takes that neighborhood to a neighborhood of the original point on which \(Q\) has the same value. This proves local constancy everywhere, then global constancy by connectedness. Integrating \(dF_t=QdF_0\) gives the asserted single rigid motion.

The earlier [two-realization horizontal-foliation result](R939-the-intrinsic-geodesic-curvature-of-a-common-foliation-determines-the-physical-height-between-convex-planar-sections.md) derives a speed comparison from convexity or prescribed common absolute turning and gives a transport law on an open band with a registered entrance. The signed-turning argument uses a *continuous* family and only the nonzero turning number of each simple closed level. It places no restriction on a two-frame pair with distinct isolated roots of the signed period. The last propagation argument uses compactness without boundary; nonrigid vertical cylinder strips on an annulus are consistent with it.
