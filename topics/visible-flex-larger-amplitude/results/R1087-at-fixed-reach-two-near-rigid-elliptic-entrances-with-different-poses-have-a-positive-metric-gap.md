# R1087. At fixed positive reach, two near-rigid elliptic entrances with different poses have a positive metric gap

On each of the fixed reference tori R1061 and R1085 there is a positive lower bound for the joint discrepancy in the metric and in two marked cap-entrance positions tending to different rigid poses. The metric is measured only in the *uniform relative first form*, without any derivatives of that form; the other error needs only uniform position on two fixed open patches, without their measured derivatives. The lower bound uses a fixed positive reach. It follows in particular that taking the cap bending in R1085 to zero while trying to take its *whole-body* metric error to zero with the prescribed separated upper and lower placements is impossible. A positive cap bending chosen to pay a stated shoulder tolerance and the single strict wall improvement there keep their proved scopes.

This theorem does not locate its positive separation relative to \(10^{-6}\). In particular a finite positive-tolerance witness with larger genuinely free cap changes, or with smaller error than the existing estimates, is not excluded. No one-sided hyperbolic uniqueness at \(C^{1,1}\) regularity is used. Only the touching *positive*-curvature components are needed in the limit.

## Exact statement with fixed metric and actual material patches

Write \(X_0\) for either fixed original embedding and \(g_0=X_0^*I\). On one of its genuine walls choose a relatively compact nonempty open disk \(U_-\) in its lower positive Gaussian curvature component adjacent to the lower collar, and another \(U_+\) in the upper positive component adjacent to the upper collar. The actual signs are easy to locate in these wall coordinates: with \(N=J\beta_s,\ N_x=-r\cos\theta/|\beta_\theta|\), \(K\) has the sign of \(a''(z)N_x\). Thus \(z<4,\ |\theta|<\pi/2\) and \(z>4,\ \pi/2<\theta<3\pi/2\) are the indicated components. Their closures meet at the same marked point \((4,\pi/2)\). One can take the two disks inside the original end-collar widths, away from their boundaries. Choose any fixed proper rigid maps \(P_-,P_+\) that differ in rotation or translation.

For any fixed \(r_*>0\) there is \(c>0\) depending on the displayed data, with the following property. For every closed \(C^2\) marked embedding \(F\) with reach at least \(r_*\), set
\[
 e(F)=\sup_M\|g_0^{-1/2}(F^*I-g_0)g_0^{-1/2}\|_{\rm op},\qquad
 d_\pm(F)=\sup_{U_\pm}|F-P_\pm X_0| .
\]
Then \(\max(e(F),d_-(F)/D_0,d_+(F)/D_0)\ge c\). The same conclusion is uniform when the given pair of poses varies in a compact set of pairs separated from the diagonal. Common ambient rigid motions can be removed before applying it. The proof is by compactness, with no scale normalization hidden in the regularity step.

## A marked compactness estimate from true curvature and lengths

Suppose the three errors tend to zero along embeddings \(F_j\). More generally let \(M,g_0\) be any closed smooth Riemannian surface, smooth enough for the local estimates below; in our examples \(g_0\) is smooth on the wall and at least \(C^4\) in the required global coordinate charts. Relative metric control implies the induced length distances obey
\[
     \sqrt{1-e_j}\,d_0\le d_j\le\sqrt{1+e_j}\,d_0 .
\]
It gives a uniform material Lipschitz constant for each \(F_j\). Because the positions are bounded at one material point of \(U_-\), compactness of \(M\) yields a uniformly convergent subsequence to a material-Lipschitz \(F\). The identical argument works after taking a further subsequence of any varying compact pose data.

The two-sided curvature of each embedded surface is at most \(1/r_*\). Indeed taking chords along normal sections at the base point in either ordered tangent-ball inequality gives the bound on its normal curvature in every direction, and hence on both principal curvatures. For two fixed material marks let \(\gamma\) be a length-minimizing intrinsic curve on the *actual* surface \(F_j(M)\) of arclength \(d_j\). Such a minimizer exists by compactness. It is a \(C^2\) unit-speed geodesic also when the induced metric is only \(C^1\): in local coordinates the energy Euler–Lagrange equation gives an absolutely continuous momentum for its Lipschitz arclength parametrization; solving for the velocity gives continuous velocity, and substituting again gives the usual continuous-acceleration geodesic equation. As a spatial curve its acceleration is normal and has norm at most \(1/r_*\). For its unit tangent \(T\),
\[
 \begin{split}
 |F_j(p)-F_j(q)|^2
 &=\int_0^{d_j}\int_0^{d_j} T(l)\cdot T(l')\,dl\,dl'\\
 &\ge d_j^2-\frac1{2r_*^2}\int_0^{d_j}\int_0^{d_j}(l-l')^2\,dl\,dl'
  =d_j^2-\frac{d_j^4}{12r_*^2}.                                  \tag{1}
 \end{split}
\]
The upper bound on that chord is \(d_j\). Both bounds pass to the limit for every material pair. They require no estimate for any derivative of \(F_j^*I\).

For any short original unit-speed geodesic \(\sigma\) through a point on \([-h,h]\), all its subsegments are minimizing inside a fixed smaller convex normal chart. Set \(A=F(\sigma(h))-F(\sigma(0)),B=F(\sigma(0))-F(\sigma(-h))\). Then \(|A|,|B|\le h\), while (1) for \(A+B\) gives
\[
    |A-B|^2=2|A|^2+2|B|^2-|A+B|^2\le \frac{(2h)^4}{12r_*^2}.
\]
Uniformly bounded symmetric second differences on coordinate lines follow as well: replace the original geodesic endpoints by the coordinate points \(x\pm h v\), using the local geodesic equation of the fixed \(g_0\) to bound that shift by \(O(h^2)\), and use Lipschitz continuity of \(F\). Thus every scalar Cartesian component has an \(O(h^2)\) second difference in each unit coordinate direction, uniformly on compact chart interiors. For a direct distributional proof of \(W^{2,\infty}_{\rm loc}\), pair the divided finite difference with a compactly supported smooth test and pass the divided difference onto the test. The limit in each fixed direction is bounded by a constant times the test's \(L^1\) norm, giving a bounded weak second derivative. Use the two coordinate axes and their sum to recover the cross derivative by polarization. Hence \(F\) has a \(C^{1,1}\) representative, identical to its uniform limit. Taking infinitesimal chords in (1) and the upper bound now shows \(dF^TdF=g_0\) at every point. In particular this is a regular locally embedded \(C^{1,1}\) immersion of the *same marked metric*. We do not require a global injectivity theorem for the limit.

## Local upgrade on the strictly positive components only

We supply details because the preceding argument did not produce continuous marked second derivatives. For a \(C^{1,1}\) isometric immersion of a smooth metric, the Gauss identity \(\det b=K(g_0)\det g_0\) holds almost everywhere on a chart, for \(b_{ij}=N\cdot\partial_{ij}F\). One verification mollifies the three coordinates of \(F\) on a smaller domain. They converge in \(C^1\) and \(W^{2,p}\) for every finite \(p\), their Hessians stay bounded, and the nearby maps are immersions. The induced metrics converge in \(C^0\) and \(W^{1,p}\), and their inverse matrices uniformly. The Christoffel symbols thus converge in \(L^p\) and remain bounded. Their first derivatives converge in distributions and their products in \(L^p\) for any fixed finite \(p\) after reducing exponents if needed. Apply the curvature identity in its mixed-index form, which differentiates Christoffel symbols *without* multiplying their derivatives by a varying metric, and uses products of Christoffel symbols. The other side is the corresponding contraction of two second-form entries with the inverse metric; it converges in \(L^p\) because of the strong Hessian convergence. Lower indices only after passing to the smooth limiting metric. This gives the asserted equality without treating an unsmoothed \(C^{1,1}\) immersion as a classical smooth one.

On a patch with \(K>0\) use a rigid Cartesian graph chart \((x,y,w(x,y))\) for this immersion. The map from material to \((x,y)\) and its inverse are \(C^{1,1}\) by the local inverse theorem, and \(w\in W^{2,\infty}\). The tensorial Gauss identity above and chain rule almost everywhere give
\[
        \det D^2w(x,y)=f(x,y)
          =K(g_0)(P(x,y))(1+|\nabla w|^2)^2 ,
\]
where \(P\) is the actual inverse material chart. On any smaller disk \(f\) is positive, bounded away from zero, and Lipschitz, since \(K(g_0)\) is smooth there. Apply Marta Lewicka, L. Mahadevan and Mohammad Reza Pakzad, *The Monge–Ampère constraint: matching of isometries, density and regularity, and elastic theories of shallow shells*, Ann. Inst. H. Poincaré C 34 (2017), 45–67, Theorem 7.1, with \(k=0\) and any \(\beta\in(0,1)\). The authors prove \(C^{k+2,\beta}_{\rm loc}\) regularity for a \(W^{2,2}\) solution of the two-dimensional Hessian determinant equation with positive \(C^{k,\beta}\) right side; their Theorem 2.3 supplies the convex/concave alternative rather than assuming it here. Full source: https://www.numdam.org/item/AIHPC_2017__34_1_45_0.pdf , theorem and proof on printed pp. 59–60; DOI 10.1016/j.anihpc.2015.08.005. Therefore the physical graph is \(C^{2,\beta}\).

In the original material chart the second form is now \(C^{0,\beta}\): pull back the graph's continuous Hölder second form by the \(C^{1,1}\) planar coordinate map and its continuous first derivatives. The a.e. Gauss formula
\(\partial_{ij}F=\Gamma^k_{ij}(g_0)\partial_kF+b_{ij}N\)
has a \(C^{0,\beta}\) representative on the right. Tangential projection of the weak second derivative follows by differentiating \(F_i\cdot F_j=(g_0)_{ij}\) a.e.; normal projection is its definition. A distributional Hessian equal to this continuous Hölder field gives the same classical Hessian by mollification. Consequently the *marked* immersion is \(C^{2,\beta}\) locally on each \(K>0\) component. No upgrade has been made at a sign-changing station or on the hyperbolic half.

## Real score separation and its scope

In the compactness contradiction, uniform agreement in the limit on the two open disks gives \(F=P_\pm X_0\) there with their actual marks. R848's open-agreement continuation for \(C^2\) exact immersions of strictly positive curvature applies on each component by the local upgrade just proved. Its other immersion \(P_\pm X_0\) is smooth there. Hence \(F=P_\pm X_0\) on their respective whole components. At the shared marked boundary point, \(F\) is \(C^{1,1}\), and its first jet is therefore single valued even though its second form there need not be continuous. Taking the one-sided limits of position and the two independent original tangent derivatives forces the two proper rigid transformations to coincide. This contradicts the hypotheses. The sequential contradiction proves the stated strictly positive lower bound, also for compact varying poses by passing to their limits.

For the actual R1085 terminal data the whole lower cap and its true attached collars converge uniformly to the original as the face bend \(k\downarrow0\). The upper cap and its true attached collars converge uniformly to one fixed translation of the original, with vertical component \(2.55-5.30=-2.75\); the additional downward perturbation used for the support plane tends to zero. These collar statements follow from the actual finite meridional ODE and open wall overlaps, not merely from face displacements. Thus there exist \(k_0,e_0>0\) (depending also on any fixed positive thickness lower bound) such that **no completion whatsoever with those two prescribed collar functions and that thickness** can have full relative metric error below \(e_0\) for \(0\le k<k_0\). Otherwise pick \(k_j\to0,e_j\to0\) and apply the theorem. The horizontally shifted pose is harmless: its fixed vertical displacement already separates the proper poses. The same conclusion applies if both collars are allowed an additional discrepancy tending to zero in this joint limit. This result concerns the small-bending endpoint prescription. It does not freeze the general unknown cap functions in a search that releases them, give a numerical comparison of \(e_0\) to a requested finite tolerance, or settle a field at larger bending. It establishes that limiting smallness of both caps cannot replace solving their genuine finite changes while refining the whole center.
