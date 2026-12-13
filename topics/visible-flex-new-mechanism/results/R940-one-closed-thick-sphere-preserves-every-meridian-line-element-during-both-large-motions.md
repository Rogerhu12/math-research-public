# One closed thick sphere preserves every meridian line element during both large motions

There is a smooth material movie of embedded closed spheres with initial diameter below **9.85**, reach greater than **1** throughout, marked displacement greater than **3.11** and terminal unmarked Hausdorff displacement greater than **1.49 world units**, allowing every rigid motion. The two hard caps are individually rigid. Everywhere on the terminal and intermediate free annuli **every longitudinal line element of the initial physical metric is exact**, including the true positions, lengths and both endpoint tangents of the material meridians. Each of the two free half-meridians individually preserves all its ambient chords. This gives a physical realization of the large opposite disk turns with complete marked meridional curves, including information that was [incompatible with the earlier eighty-percent Airy initial annulus](R940-a-first-exit-angle-excludes-even-2700-ppm-on-the-realized-eighty-percent-Airy-initial-annulus.md).

The circumferential direction identifies the remaining defect quantitatively. The present labels cost at least \(5/6\) in the full relative squared metric. Even if the entire free annulus is re-registered, with the rigid caps retained, every common target costs at least \(25/47\). These bounds are for this actual two-step surface.

## Two congruent meridional steps

Represent the horizontal plane by complex numbers, and set
\[
 a=2.20,\quad c=2.64,\quad g=3.72,\quad b=1.02,\qquad
 y(z)=\tfrac c2(1-\cos(\pi z/g)),\quad 0\le z\le g .
\]
First use this piecewise smooth profile. The small common smoothing below makes a genuine smooth movie. At time \(t\), let \(\Omega=\pi t/2,\ \psi=\arcsin((a/c)\sin\Omega)\). For every material angle \(\theta\) the lower free half has world position
\[
     X_t(z,\theta)=\big(e^{i\theta}(a e^{i\Omega}+y(z)e^{-i\psi}),z\big).
                                                                    \tag{1}
\]
For the upper half use the **complex conjugate of the parenthesis before multiplication by \(e^{i\theta}\)** at \(2g-z\), keeping the actual increasing world height \(z\). The common midpoint coefficient is \(a\cos\Omega+c\cos\psi>0\). At either cap rim the tangent of the free meridian is vertical. Attach a rigid shallow cap of rim radius \(a\) at each end, turning its material angle by \(+\Omega\) at the bottom and \(-\Omega\) at the top. In a half-plane the lower cap starts at a horizontal bottom disk of radius \(a-b\) and reaches its rim along the circular arc of radius \(b\) turning from horizontal to vertical. The upper cap is its vertical reflection.

In (1) every fixed-\(\theta\) half-meridian, including its full material parametrization, is a rigid copy of the planar arc \((y(z),z)\). The lower and upper copies meet at their common vertical tangent. Thus \(G_{zz}=1+y'(z)^2\) agrees pointwise with its true initial value on the whole free material. On both caps all metric components are constant. In particular there is no prescribed meridian for which an excessive endpoint chord or an incompatible endpoint tangent has merely been left to an unknown completion. The spatial curves are present at every time. The material curves in the free annulus need not remain surface geodesics.

## A full two-sided tube

The world image at a fixed height is a circle with radius
\[
 r^2=a^2+y^2+2ayh,\qquad h=\cos(\Omega+\psi)\in[-5/6,1].
\]
It remains positive, since \(a<c\) and this range stays strictly above \(-1\). Write \(u=y+ah,\ w=a^2(1-h^2)\), \(D=r^2+u^2y'^2\). The squared parallel and meridian principal curvatures are
\[
               1/D,\qquad (u r^2y''+w y'^2)^2/D^3 .
\]
Indeed \(r'=uy'/r\) and \(r''=(ur^2y''+wy'^2)/r^3\). To check all stations and phases use \(\tau=y/c\), so \(y'^2=(c\pi/g)^2\tau(1-\tau)\) and \(y''=c\pi^2(1-2\tau)/(2g^2)\). The [outward fixed-point checker](../scripts/r940_keep_all_material_meridian_lengths_on_a_moving_thick_closed_sphere.js) covers the whole rectangle \((\tau,h)\in[0,1]\times[-5/6,1]\) with 147,456 closed boxes. In order the two squared-curvature upper bounds are **0.67618336** and **0.94713410**. The caps have absolute principal curvatures at most \(1/b\).

For the signed offsets consider a nonhorizontal station of the meridional generating curve and the unit normal with outward radial component. On each offset \(|\lambda|\le1.003\) the height is still strictly increasing, since differentiation of its offset height in the old height coordinate gives \(1-\lambda r''/(1+r'^2)^{3/2}>0\). The offset radius stays positive on the free annulus, since the parallel curvature bound is strict. The same statements hold on the two rigid cap arcs and their cylinders. At fixed height the radius of the offset increases with \(\lambda\) at rate \(\sqrt{1+r'^2}\). The interval of heights on a layer extends from the lower flat plate height minus \(\lambda\) to the upper flat plate height plus \(\lambda\). Thus if two layers share a height, every intermediate layer has that height as well. At the height of a plate for one layer, any other layer at that height has strictly larger offset, with radius beyond the first plate edge by the same monotonicity. Each layer is embedded, and different layers are disjoint. This proves the full two-sided tube, including distant foot pairs.

To make (1) smooth across the central ring, extend the scalar \(y\) by its endpoint constants on both sides, convolve by a nonnegative smooth kernel of scale \(\delta\), and use \([-2\delta,g+2\delta]\) as the common half-step interval, shifting the vertical origins accordingly. It is identically constant near both ends, and the two halves meet on a true open vertical cylinder. For each \(\theta\) rigidity of the half-curve is exact after smoothing as well. At endpoint transitions \(y'=o(1)\) and \(y''\) ranges between the old one-sided bounds and zero up to \(o(1)\). The signed meridian curvature is affine in \(y''\) for the given \(y,y'\), and its other numerator term tends uniformly to zero there. The strict bounds necessary for \(|\lambda|\le1.003\) persist. Round the rigid cap joins relatively, with monotone turning angle, using the available \(b>1.003\) curvature margin and adjusting the bottom-plane radius slightly so the fixed vertical cylinder radius remains \(a\). These adjustments retain \(0\le r_{\rm cap}\le a\), preserve the diameter margins below, and give a smooth map at the entire two poles. The normal-layer argument applies to the smoothed profiles.

## Two macroscopic signatures

Initially the closed surface is centrally symmetric about the axial midpoint. In the free part its distance from that midpoint is at most \(a+c=4.84\). Indeed if \(v=(g-z)/g\), then \(r_0(z)=a+c-c\sin^2(\pi v/2)\le a+c-cv^2\). The square of the radius plus \(g^2v^2\) is bounded by a convex quadratic in \(v^2\) whose endpoints give \((a+c)^2\) and \(a^2+g^2\). On the cap the extremal distance is bounded by \(b+\sqrt{(a-b)^2+g^2}\). The resulting unsmoothed initial diameter is at most 9.845332, and the smoothed one is below 9.85.

The initial solid contains a centered ball of radius greater than 3.70. For each of the 384 height subintervals the same checker bounds \(a+y(z)\) below by \(a+c[\max(0,\alpha-\alpha^3/6)]^2\) using an enclosure of \(\alpha=\pi z/(2g)\), and separately bounds \(g-z\) below. The resulting minimum squared distance to the free surface is at least 14.24657945. On the caps the vertical distance alone is at least \(g=3.72\), and the center lies in the bounded region. At the terminal time \(r^2=a^2-2a^2y/c+y^2\), a convex quadratic on \([0,c]\) with endpoint maxima at most \(a^2\); all terminal material lies inside a cylinder of radius \(a=2.20\). Under any rigid placement its width normal to the cylinder axis is therefore at most 4.40, whereas every width of the initial surface is greater than 7.40. The width difference gives half that difference in Hausdorff distance and retains the claimed 1.49 after smoothing. The volume loss before smoothing is \(2\pi a(a+c)g>248.88\), obtained by integrating the change in \(r^2\). Indeed the bounded volume decreases strictly between every distinct pair of times because \(\cos(\Omega+\psi)\) decreases strictly.

Take opposite pairs on both equal hard rims along each of two perpendicular material axes. At the terminal pose the two half-chords belonging to a given original direction are opposite vectors of length \(a\). Against any one orthogonal placement of their common initial half-chord, their two squared discrepancies sum to \(4a^2\). At least one is \(\ge\sqrt2\,a>3.11>.30D_0\), and taking opposite labels eliminates every translation.

## What the preserved meridians leave open

On the middle material circle the terminal to initial ratio of squared tangential lengths is \((c-a)/(c+a)\), so any fixed tensor on these markings has error at least \(a/c=5/6\). More generally every essential closed curve on the initial free annulus has length at least \(2\pi a\), since its radius everywhere is at least \(a\). The terminal free annulus contains an essential circle at \(y=a^2/c\) of radius \(a\sqrt{1-(a/c)^2}\). This circle still exists after the monotone smoothing. Pulling it back by any annulus registration preserving the two hard disks gives \((1+e)/(1-e)\ge1/(1-(a/c)^2)\) and hence \(e\ge25/47\). Keeping every longitudinal length and moving the whole closed surface with its true tube therefore still allows a large incompatible decrease of the shortest essential circumferential length.
