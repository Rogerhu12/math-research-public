# A complete flat outer annulus and four planar seats on a thick, moving translation disk

Consider the two reflected disks and eccentric cylindrical receiver below. Every phase has one fixed material metric. Each complete outer annulus is intrinsically flat, contains four planar open sets carried by different actual rigid poses, and is reached through a region where the Gaussian curvature changes sign. Four fixed labels have rigid-invariant endpoint displacement greater than 2.9821382. The prescribed interior unit balls and all prescribed hard pieces have initial convex-hull diameter below 9.771. This supplies complete physical interfaces for a future closed joining annulus. A common metric on such a joining annulus remains an independent problem.

## Fixed data and the entire outer annulus

Put \(S=3.2,\ U=.85,\ w=.02,\ X=3.30,\ Y=1,\ k=.99,\ \epsilon=.004,\ \beta=.3,\ Q=\epsilon/\beta,\ l=.02\). Write \(L(v)=3v^2-2v^3\) and
\[
 \chi(t)=1-\tfrac32L(2t)\quad(0\le t\le\tfrac12),\qquad
 \chi(t)=-\tfrac12[1-L(2t-1)]\quad(\tfrac12\le t\le1).
\]
This derivative profile is \(C^1\), has integral zero, and has absolute value at most one. For \(E>0\), take the odd \(C^2\) function \(f_E(x)=x\) on \(0\le x\le E\), \(E+w\int_0^{(x-E)/w}\chi\) on \([E,E+w]\), and the constant \(E\) thereafter. In the two perpendicular planar generators set
\[
 p=\tanh(kf_S(x)),\qquad q=Q\tanh(\beta f_U(y)),\qquad
 A'=(\sqrt{1-\lambda^2p^2},0,\lambda p),\quad
 B'=(0,\sqrt{1-q^2/\lambda^2},q/\lambda),\quad F=A(x)+B(y)
\]
with \(A(0)=B(0)=0,\ l\le\lambda\le1\). The common metric, inward normal, the two principal-form entries in Cartesian coordinates, and the complete graph argument for global normal injectivity are derived in the [positive-disk calculation](R940-one-complete-positive-curvature-metric-disk-unfolds-by-a-large-finite-amount-without-material-relabeling-and-fits-a-true-reflected-hard-window.md). In particular \(g=dx^2+2pq\,dxdy+dy^2,\ K=p'q'/(1-p^2q^2)^2\) throughout. The sign changes take place on actual open sets. These formulas implement Bianchi’s finite bending of a translation surface with perpendicular planar generators. [Nassar, Theorem 4](https://doi.org/10.2140/memocs.2024.12.1).

The physical domain is the closed strictly convex material disk \(D=\{(x/X)^{128}+(y/Y)^{128}\le1\}\). Use the regular boundary and collar chart
\[
 \rho(u)=[(\cos u/X)^{128}+(\sin u/Y)^{128}]^{-1/128},\qquad
 (x,y)=s\rho(u)(\cos u,\sin u).
\]
All Gaussian curvature support lies in \([-(S+w),S+w]\times[-(U+w),U+w]\). Its corner has defining function on \(.98D\) less than .574. Therefore \(.98\le s\le1\) is a whole registered flat annulus, including its two true boundary circles at every phase. Since \(D\) contains the unit disk, the Euclidean separation of these homothetic boundaries is at least .02, and their metric separation is at least \(.02\sqrt{1-Q}\). In the angular sectors where both coordinate thresholds have passed, both second derivatives \(A'',B''\) vanish. Each sector has a planar open part on the outer annulus and on the boundary. For example the ray through \((3.23,.89)\) extends to the rim, stays beyond both thresholds and has defining function less than .065 at that point. Both independent sign choices are allowed. On each planar set the two affine tangent columns have constant Gram matrix; the unique oriented frame rotation between their values at two phases and the corresponding translation give its exact rigid pose. Curved open parts along the other sectors of the same boundary are developable.

## Full unit normal strips, two-point chords, and the receiver

Write \(a=\sqrt{1-\lambda^2p^2}, b=\sqrt{1-q^2/\lambda^2}, W=\sqrt{1-p^2q^2}\). Our inward normal is \(N=(-\lambda p b,-a q/\lambda,ab)/W\). Derivative bounds \(|p'|\le k(1-p^2)\), \(|q'|\le\epsilon(1-(q/Q)^2)\) retain the complete-graph absolute shape-operator bound \(k/(1-Q^2)<.991\). The bounded profiles make every signed offset \(|t|<1/.991\) a proper local horizontal graph. Its projection is globally invertible and its height at fixed horizontal position is strictly increasing at speed \(1/N_z\). This gives the ordinary and opposite unit-ball comparisons for the entire graph, hence also at every ordered pair of the material disk. The ordinary ball inequalities in squared form at unit radius have excess at least \((1-.991)|F(p)-F(q)|^2\).

Every pair in \(D\) is joined by a material straight line staying in \(D\), whose image still has unit-speed curvature below .991 by the generator estimates. If its spatial length is at most \(\pi\) the unit-radius short-chord inequality follows directly. For larger lengths the Cartesian separation is at least \(\pi/\sqrt{1+Q}\). Compare to the two monotone profiles with \(f_E^\circ(x)=\operatorname{sgn}(x)\min(|x|,E)\). The two starting tangents differ only on the two length-\(w\) intervals at either end of each coordinate range; the tangent angles are Lipschitz in \(f_E\) with constants \(k\) and \(\epsilon/l\). Indeed the derivatives are bounded by \(vk\operatorname{sech}^2/\sqrt{1-v^2\tanh^2}\le vk\) for a speed \(v\tanh\) (using the relevant rate in each coordinate). The total endpoint-chord vector error is bounded by \(2(k+\epsilon/l)w^2\), on any length of segment in the material plane. The monotone turning/chord and concavity argument for the positive disk applies without change to the clipped comparison. The actual new chord is therefore longer than
\[
 \sqrt{1-Q}\frac{2}{k}\sin\frac{k\pi}{2\sqrt{1+Q}}-2(k+\epsilon/l)w^2>2.005.
\]
This is an all-phase, all-pairs intrinsic short-chord comparison within the newly enlarged hard material.

Reflect the disk across \(z=h=-1.015\). Put the axis of the separate vertical cylinder at \((0,d)=(0,4.40)\) with radius \(a_0=1.15\) and \(|z-h|\le L_0=.20\). Let the upper-disk label \(j=0,+1,-1\) denote no offset, the interior unit center and the exterior unit center. Their heights are at least \(z_j=0,1,-1\). In fact \(F_z\ge0\), and the entire upper graph bounds an epigraph lying in \(z\ge0\); its contained tangent inside ball has center height at least one. The lower disk is its horizontal reflection, so every upper/lower condition has excess at least .03. Write \(q_m=Q\tanh[\beta(U+w)]\), \(\nu=q_m/[l\sqrt{1-Q^2}]<.17017\). All disk \(j\)-labels have \(|Y_j|\le Y+|j|\nu\). The cylinder label \(i\) has horizontal radius \(a_0+i\), with \(i=+1\) outward. Thus the distance for comparison \((j,i)\) is at least
\[
 \sqrt{(d-Y-|j|\nu-a_0-i)^2 + \max(0,z_j-h-L_0)^2}.
\]
Each horizontal bracket is positive. The seven requirements for \((0,0),(\pm1,0),(0,\pm1),(1,1),(-1,-1)\) have thresholds \(2,1,1,1,1,2,2\). All seven gaps exceed .1119. The circular receiver itself has normal injectivity radius 1.15. These inequalities address every phase and all ordered hard pairs.

## Initial diameter and both amplitudes

At \(\lambda=1\), the interior unit centers of the upper disk in absolute horizontal coordinates obey
\[
 H_x=\frac{\arctan(\sinh(kS))}{k}-\tanh(kS)+(X-S)+.0002,\quad
 H_y=Y+\frac{q_m}{\sqrt{1-Q^2}},\quad
 H_z=\frac{\log\cosh(kS)}k+(X-S)+\operatorname{sech}(kS)+Yq_m.
\]
Here \(|C_x|\le H_x\) because \(A_x-p\) is nondecreasing: \(A_x'-p'\ge0\). Also \(|p-pb/W|\le1-\sqrt{1-q_m^2}<.0002\). For the height, \(N_z\le a\), and \(A_z+a\) is nondecreasing on \(x\ge0\) since \((A_z+a)'=p(1-p'/a)\ge0\). Its endpoint uses \(p(X)=p(S)\). The other sign choices follow from the material reflections and \(C_z\ge1\). The necessary interior unit balls of the two disks have union diameter at most \(2+2\sqrt{H_x^2+H_y^2+(H_z-h)^2}<9.771\). Their cross diameter with the cylinder’s interior balls is at most
\[
 2+\sqrt{\big(\sqrt{H_x^2+(d+H_y)^2}+a_0-1\big)^2+(H_z-h+L_0)^2}<8.817.
\]
The receiver interior balls have union diameter below 2.51. The convex hull of all these balls contains all prescribed hard points and has the same diameter as their union.

At the four marks \((\pm S,0)\) on the two reflected disks the unmodified generators give the identical full-\(O(3)\)-and-translation lower bound \(2.9821382\) proved in the positive-disk paper. In particular any eventual closed completion with \(D_0\le9.94046\) meets the marked target on an open interval of terminal phases. The central round material subdisk of radius .80 keeps the strictly decreasing curvature away from its unique center. The centers of congruent copies in an initial closed surface are separated by at least \(.80\sqrt{1-Q}\) unless they coincide. Finitely many center images allow finitely many values of \(\lambda\), from the unordered pair of principal curvatures \(\{.99\lambda,.004/\lambda\}\). Thus all but finitely many terminal phases in that open interval have strictly positive unmarked Hausdorff distance if a closed completion exists.

## Six jets and numerical evaluation

The [field evaluator](../scripts/r940_evaluate_a_whole_flat_outer_annulus_and_four_planar_open_seats_on_a_finitely_bending_mixed_curvature_translation_disk.py), source f063b7d99562138a896d487f1fb34d3331c08a9a, blob c1d3c65ae3e90fc90ce3397b6c5b7790841fdb9e, supplies \(\texttt{rim_chart}(s,u,\lambda,\texttt{mirrored})\), Cartesian jets, and the complete cylindrical receiver. Each interface returns \(F,F_s,F_u,F_{ss},F_{su},F_{uu}\) and the physical outward normal. Heights and positions are the indicated true primitives. In the two length-.01 switching halves the evaluator performs 24-point Gauss integration of the two smooth tangent components. In the integration variable mapped to \([-1,1]\), the polynomial clip has complex change at most .26 from its real threshold on \(|z|\le2\): the local polynomial uses \(|v|\le2\) and \(\int_0^v L=v^3-v^4/2\). For \(|\Im(\mathrm{rate}\ f)|\le.26\), the primitive tangent functions are analytic and bounded by 2 there. The square root in the horizontal tangent can be taken from \(\sqrt{1+(1-\alpha^2)\sinh^2(\mathrm{rate}\ f)}/\cosh(\mathrm{rate}\ f)\), whose numerator radicand has positive real part. Truncating the Taylor expansion at degree 47 bounds each quadrature error by \(8\cdot2^{-47}\) times the half interval length, in exact arithmetic. The first and second material derivatives in the evaluator are direct derivatives of the integral definition; no quadrature of derivatives is needed.

The [directed scalar certificate and field export](../scripts/r940_certify_the_four_planar_seats_and_flat_outer_annulus_with_the_two_sided_hard_body_budgets.py) archives full outer annular samples and checks the numerical six-jet conventions against the common metric. The proofs above apply to continuous sets, independently of the exported angular samples.

Run 47670734389, job 146148988811, completed successfully. Artifact 15995888388 contains eight full material annuli (three radii by 4,096 angles per phase), their six jets, normals, and the directed certificate. The 11,118,031-byte archive has SHA-256 974e52bcb02d3c5fdd6750beba7b03a25d43bda8445ecac8ebaabb025dde2066.
