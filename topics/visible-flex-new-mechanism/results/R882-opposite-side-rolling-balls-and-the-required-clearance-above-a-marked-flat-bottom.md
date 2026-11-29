# R882. Opposite-side rolling balls and the clearance needed above a marked flat bottom

## 1. A test for two points of a closed world

Let \(S\) be a compact, connected, embedded \(C^2\) surface without boundary in Euclidean three-space. Use a continuous outward unit normal \(\nu\). Assume \(\operatorname{reach}(S)\ge r>0\). For every \(p,q\in S\) and \(\epsilon\in\{-1,1\}\),
$$
 \left|q-p+\epsilon r(\nu_q+\nu_p)\right|\ge2r.                      \tag{1}
$$
In fact the open ball \(B(p+r\nu_p,r)\) lies in the exterior component and \(B(p-r\nu_p,r)\) in the bounded interior component. To see this first use \(0<r'<r\). The normal segment of length \(r'\) has nearest point \(p\), by the tubular-neighborhood characterization of reach for a closed smooth submanifold. Its open tangent ball avoids \(S\). That connected ball is on the side specified by its normal segment, as is seen near \(p\). The two sides are distinct components by separation of an embedded compact hypersurface. Apply the same argument at \(q\) and compare balls on opposite sides. Their centers have distance at least \(2r'\). Let \(r'\uparrow r\). No uniqueness assertion at distance exactly \(r\) is needed. Reversal of the **whole** normal field exchanges the two tests. Comparing two independently signed local normals needs a common orientation or a bound valid for both choices.

With \(\Delta=q-p\), put \(A=|\nu_q-\nu_p|^2,\ b=\Delta\cdot(\nu_q+\nu_p)\) and \(c=|\Delta|^2\). The two polynomial inequalities are
$$
    c+2\epsilon r b-r^2 A\ge0.                                      \tag{2}
$$
If \(c>0\) and \(|b|+\sqrt{b^2+Ac}>0\), a single pair gives
$$
   \operatorname{reach}(S)\le {c\over |b|+\sqrt{b^2+Ac}} .
$$
When \(A=b=0\), (2) provides no finite upper bound. At \(p=q\) both signs give equality. The ordinary distance from each point to the other point's two tangent balls remains a necessary test. For an incomplete surface patch, (2) is a condition on a proposed *closed* extension with the indicated reach. This use of the two complementary components is the extra information compared with testing only the two marked points against the individual balls.

The two separate signs avoid differentiating an absolute value. At fixed \(r\) the derivative of the left side of (2) is
$$
 2\Delta\cdot\delta\Delta+
 2\epsilon r[\delta\Delta\cdot(\nu_q+\nu_p)+
             \Delta\cdot(\delta\nu_q+\delta\nu_p)]
 -2r^2(\nu_q-\nu_p)\cdot(\delta\nu_q-\delta\nu_p).
$$
If the radius used in the rows varies, add \((2\epsilon b-2rA)\delta r\). Actual six-jet position data give \(\delta\nu=(I-\nu\nu^T)\delta(F_u\times F_v)/|F_u\times F_v|\) in an oriented regular patch. All positions, normals and their variations are taken at the same registered world points. On a pointwise finite mesh these formulas give sampled rows. A strict interval failure at two genuine surface points suffices for exclusion. Positive sampled values do not certify the untested pairs.

## 2. A flat bottom with a known horizontal domain

Let the surface contain a flat stationary patch \(P=\{(x,z_b):x\in\Omega\}\) and another point \(q\) above it, \(d=q_z-z_b>0\). Write \(k=(0,0,1)\). The upper ball at any point of a connected flat patch is on the same side. Choose \(\epsilon\) at \(q\) so that its ball is on the opposite side. Require the projected center
$$
                 x=q_{xy}+\epsilon r(\nu_q)_{xy}
$$
to lie in the actual unmarked flat patch. If the relative orientation has not been specified, it suffices to verify both projected centers in the same connected patch. At \(p=(x,z_b)\) the center of the upper ball is \(p+rk\). The two centers have the same horizontal coordinate, hence
$$
     |d+\epsilon r(\nu_q)_z-r|\ge2r .
$$
The quantity inside the absolute value is strictly greater than \(-2r\), since \(d>0\). Consequently
$$
         d\ge r(3-\epsilon(\nu_q)_z)\ge r(3-|(\nu_q)_z|).           \tag{3}
$$
For a fixed coherent orientation the first bound retains its true sign. Merely projecting \(q\) itself, without accounting for the horizontal shift of its ball center, does not suffice on a finite flat patch.

There is a local geometric interpretation which does not require the remaining material metric. Choose at \(q\) a unit tangent with the steepest downward vertical slope \(-\sin\alpha\), where \(0\le\alpha\le\pi/2\) and \(\cos\alpha=|(\nu_q)_z|\). A unit intrinsic geodesic starting on that tangent exists for the necessary finite time on a closed \(C^2\) surface. In local coordinates the induced metric is \(C^1\); the geodesic equation has continuous coefficients, conserves speed, and compactness of the unit tangent bundle permits extension. No uniqueness assumption is needed. Its space tangent has speed on the unit sphere at most \(1/r\), by the bound on normal curvature. Thus its signed latitude for \(0\le u\le r\alpha\) is at most \(-\alpha+u/r\), and it descends at least \(r(1-\cos\alpha)\) by that time. If the entire projected horizontal neighborhood of radius \(r\alpha\) stays over the flat patch, the open forbidden interval just above the patch has thickness \(2r\), giving the same necessary bound. Equation (3) needs only the specified projected center and is usually easier to apply.

## 3. The actual R860 bottom and a prospective Enneper extension

The original R860 core has \(T=3/4\), the top rim \(R_b=\operatorname{fl}(1.05)\), and bottom \(z_b=-\operatorname{fl}(.81)\). Consider the **additional** prescription that the same world Enneper parameterization \(F_E(\zeta)=(\zeta-\bar\zeta^3/3,\Re\zeta^2)\) is retained through radius \(\rho=4/5\), in that same rigid frame. This requires the true extra meridian arclength
$$
   \rho+\rho^3/3-T-T^3/3=1921/24000<7/64 .
$$
On the negative height axis at \(\phi=\pi/2\) its horizontal radius is \(236/375\), its height is \(-16/25\), and \(|(\nu_q)_z|=(1-\rho^2)/(1+\rho^2)=9/41\). These are the actual spatial position and tangent plane, not just two scalar coefficients of a metric.

The retained R860 bottom is unmarked for horizontal radii between \(1/4\) and its last bend. The radius of that bend exceeds \(.828\). Indeed, the two circular portions together have zero net horizontal contribution from the constant turning-radius term. Their other terms have total absolute displacement at most \(2\pi\operatorname{fl}(.0003)<.00189\) by R860 §5. The straight wall's inward radial displacement is its vertical drop, at most \(\operatorname{fl}(.81)-\operatorname{fl}(.45)-2\operatorname{fl}(.070)<.22001\). The starting radius exceeds \(1.05\). Both possible projected centers for \(r\le.068\) lie in the annulus \([236/375-.068,236/375+.068]\subset(1/4,.828)\). At this point \(d<.170001\).

The actual fixed outer circle gives \(D_{\rm ref}\ge2\operatorname{fl}(1.05)>2.10\). Thus the requested \(0.03D_{\rm ref}\) reach would imply reach at least \(r=.063\); use this smaller fixed \(r\) in (3). But \(r(3-9/41)=.063(114/41)>.1751>d\). The same pair criterion rules out the fixed \(.068\) budget. More precisely the reach of any such extension is below \(.06115\): using \(r=.06115\) already contradicts (3) and satisfies the projection check. This result also applies if the rest of the shell has nonzero Gram error. It uses actual Cartesian data on the prescribed extended disk and actual stationary patch.

The original R860 disk ends at \(3/4\); its original accepted trials and receipts are unchanged. Specifying the *metric* \(D=D_E\) through length \(7/64\) does not prescribe the outer part's Cartesian parameterization or its second fundamental form. A genuinely different world with the same metric must be tested at its own points and tangent planes. Likewise moving the bottom changes the closed geometric input. For example, with a newly specified bottom at \(-.89\), extension through length \(7/64\) gives \(\rho<.818\), \(d>.89-.818^2>.2208\), so this particular flat-bottom necessary inequality is consistent for \(r=.068\) even for either orientation (since \(r(3+|(\nu_q)_z|)\) need not have that bound for arbitrary points; on the **outer low axis** \(\rho>.817\), \(|(\nu_q)_z|<.21\) and \(r(3+.21)<.219\)). For smaller radii on the low axis the larger gap compensates: \(x\mapsto .89-x-.068[3+(1-x)/(1+x)]\) decreases on \(0\le x\le .818^2\). The true projected centers must still lie over the actual new bottom; its static metric, all other ordered pairs, total diameter, markers and complete moving shoulder must be measured for that different input. No closed isometric surface is supplied by a choice of bottom height.

## 4. An exact formula for the reach and a continuous test near the diagonal

Keep the hypotheses of §1, including one coherent orientation on the closed surface. If (1) holds for **all** pairs and both signs at one fixed \(r>0\), the reverse triangle inequality gives
$$
 |q-(p\pm r\nu_p)|\ \ge\
 |(q\mp r\nu_q)-(p\pm r\nu_p)|-r\ \ge\ r.
$$
Thus \(\left|\nu_p\cdot(q-p)\right|\le |q-p|^2/(2r)\) for every pair. For any \(y\) at distance less than \(r\) from \(S\), compactness supplies a nearest point \(p\). First variation at this interior point of the surface gives \(y=p+t\nu_p\) with \(|t|<r\). Every \(q\ne p\) satisfies
$$
 |y-q|^2-|y-p|^2
   = |q-p|^2-2t\nu_p\cdot(q-p)
   \ge (1-|t|/r)|q-p|^2>0 .
$$
This proves uniqueness in the full open \(r\)-neighborhood. Together with §1 it gives the exact expression
$$
 \operatorname{reach}(S)=
 \inf_{p\ne q}\frac{|q-p|^2}{|b|+\sqrt{b^2+A|q-p|^2}},              \tag{4}
$$
with \(+\infty\) for a zero denominator. The infimum can include limits of distinct pairs approaching the diagonal. In particular one pair with a rigorously bounded quotient gives an upper bound. A lower bound for (4) requires covering every pair. These statements concern a closed embedded world; an isolated disk has additional boundary normal directions.

Here is one way to cover all sufficiently close pairs without dividing two small interval quantities. Suppose both principal curvatures of the actual material surface have magnitude at most \(K>0\). Where an explicit material path from \(p\) to \(q\) has length at most \(\pi/(2K)\), the intrinsic distance \(d\) obeys the same upper bound. Take a unit-speed shortest geodesic \(\gamma\) of length \(d\). Compactness gives a minimizer. In regular \(C^2\) charts its weak first-variation equation has continuous coefficients; its constant-speed tangent has a \(C^1\) representative solving the geodesic equation. Its ambient acceleration is normal, of magnitude at most \(K\). The spherical distance of \(T(u)\) and \(T(v)\) is thus at most \(K|u-v|\). Since \(T(0)\perp\nu_p\), the constraints \(Kd\le\pi/2\) give
$$
 \begin{split}
 |q-p|^2&=\int_0^d\!\!\int_0^d T(u)\cdot T(v)\,du\,dv
 \ge 2[1-\cos(Kd)]/K^2,\\
 |\nu_p\cdot(q-p)|&\le\int_0^d\sin(Ku)\,du
 =[1-\cos(Kd)]/K .
 \end{split}
$$
For \(rK\le1\) these two estimates give the required point-to-ball inequalities at \(p\), with lower margin \(2(1-rK)[1-\cos(Kd)]/K^2\). Reversing the geodesic covers the other endpoint. If \(K=0\), the geodesic is straight and the normal component vanishes. The curvature bound must cover every minimizing geodesic used in the argument. A global bound on the surface suffices. A local version needs evidence that a minimizer stays in the region where the asserted bound holds.

For a candidate whole world one may cover near pairs by this intrinsic-length test and cover every remaining pair by the two signed inequalities (2) using genuine enclosures of both world positions and oriented normals. The first paragraph then proves the desired reach. A global Cartesian parametrization is unnecessary; seams require the same physical points and consistent normals on both charts. For relative reach use an upper bound for the actual diameter when proving sufficiency, and a lower bound from actual points when proving exclusion. These tests require separately established regularity and embeddedness. The positive residuals of a finite list of boxes or sampled points establish a global certificate only with a complete covering argument.
