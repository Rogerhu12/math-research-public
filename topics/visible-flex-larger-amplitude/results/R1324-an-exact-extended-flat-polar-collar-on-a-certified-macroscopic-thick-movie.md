# R1324. An exactly isometric positive-width polar collar on one specified thick macroscopic movie

**Proved.** Keep the actual R1320 waist, global 3675 material action and three transported polar markers. The new strong $C^2$ movie on the closed material sphere satisfies $2.56921<D<2.56925$, $\operatorname{reach}\ge .256926>.1D$ at every phase, $\delta_{\rm mat}>.51840466>.20177D$ and $\delta_E>0$. One explicit fixed metric agrees exactly on both entire enlarged polar disks. The rest of the shoulder has an unresolved common-metric error. The present metric changes 58e near the polar boundaries. The later physical refinement iterates have their own geometry.

## Fixed physical construction

Use the actual R1320 world, its 3675 material map and its marked polar disk. In the positive shoulder material coordinates $(v,q)$ write the bare 58e target as $A(v)^2dv^2+r(v)^2dq^2$; $v=1$ is the original disk rim. Define
$$
 v_b=1993/2000,\quad v_e=499/500,\quad R(v)=\rho+\int_v^1 A(w)\,dw,
 \quad R_*=R(v_e).
$$
Let $H$ increase from zero to one on $[v_b,v_e]$ by the rescaled beta $(5,5)$ cumulative distribution, extended constantly on both sides. Fix
$$
 r_{\rm new}=(1-H)r+HR,\qquad A_{\rm new}=A.
$$
The integral is an exact antiderivative of the proper final cubic spline plus its constant part. The new metric is Euclidean on the **whole** positive material collar $v_e\le v\le1$, with actual developed polar radius $R(v)$, and on the old unmarked disk. The positive mark retains its individual old first form in the original central planar patch. The same reflected bare prescription is used for the other pole. The order-five endpoint contact gives $K_{\rm new}=O((v_e-v)^3)$ on the transition side at its new flat boundary. This proof uses finite positive width, with no limit in the definition of the selected metric.

Write the developed plane coordinates as $y=-R\sin q,z=R\cos q$. Keep the actual primary one-variable roll in $z$ with threshold $a=\eta=0.017$, ramp $0.02975$ and limiting curvature $0.58$. In the $y$ direction add the orthogonal copy with threshold $b=\sqrt{R_*^2-a^2}$, ramp $a^2/[2(R_*+b)]$, and limiting curvature $1/8$. Use exactly the original quintic-curvature unit-speed roll, in its own plane, with the same sign convention. If $C(z)$ is the Cartesian difference of the primary roll from its straight line and $D(y)$ the transverse difference in the other plane, define $Y=(p,y,z)+C(z)+D(y)$. Inside $R\le R_*$ the active crescents have disjoint interiors. Each point is in a unit-speed generalized cylinder or its common plane, proving the Euclidean first form on the entire disk, including seams. On the circle $R=R_*$ only $|z|=a, |y|=b$ have both curvature entries zero. There are four such points, unlike an open flat arc. The numerical values $R_*=.08858973425077611$, $b=.08694332070161073$ give $b>\rho=.08500000000000796$. The new transverse roll therefore does not touch the original polar disk. The three rotating marks and their plane collar are unchanged.

Let $X(v,q)$ be the actual original world, expressed by the inverse of its proven global material chart. Define
$$
 Y_{\rm new}(v,q)=X(v,q)+H(v)[Y(R(v),q)-X(v,q)]
$$
on the whole positive shoulder, using the same Cartesian roll formula also in the transition where both rolls might be active. At the original rim it uses the true developed disk formula on **both** sides. At $v_b$ and $v_e$ all jets of $H$ through fourth order are stationary. At these interfaces positions, first and second derivatives match. On $v\ge v_e$ its bare target-normalized columns are $-Y_R,\ Y_q/R$, an orthonormal pair everywhere, including the four flat points and the two axes. The rotation of the material circle preserves $g_{\rm new}$ there for every phase. Both cap disks and the central marker remain strongly $C^2$. The blend defines a complete closed material map, leaving untouched the true waist and its four macroscopic labels. The directed estimate below supplies continuous embedding and tube for this specific $v_e$.

The script retains the actual native map near the collar, including the harmonic guide's pole subtraction, radial and angular splines, and physical transport times its signed anchor difference. It differentiates these factors twice analytically. It checks values against the independent 3675 map and four first derivatives against the original normalized frames on every modified radial block. The CDF and its first two derivatives, the primary and transverse roll position/angle/curvature, and the ordinary second derivative product rule provide the native six-jet. This is directly callable as `Collar.evaluate(t,u)`; no position or derivative is interpolated from the audit grid.

The canonical design dictionary has SHA-256 `8bb6da01458089261021c35f78fbfdc18a8f4dc8ad5a19db40aa565eb49a356a`. Source inputs and metric are the exact content-addressed 0280/3675/58e/49b7 files recorded in the script and R1320. Reproduce from the R1320 extracted inputs by running the following inside `computations` (the second command is a physical solve on the fixed new metric).
 
```sh
OPENBLAS_NUM_THREADS=1 python 199e704e_construction_collar.py INPUTS --whole
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python 199e704e_construction_refine.py INPUTS state.npz
```

The two polar grids were $46\times98$ and a separately offset $45\times97$. On the exact flat collar the measured relative operator maxima were $1.344\times10^{-15}$ and $1.222\times10^{-15}$. The new transition peaks were $9.114\times10^{-5}$ and $9.073\times10^{-5}$; maximum sampled absolute principal curvatures on the modified zone were $.952$ and $.963$. The old rim witness $t=.9991,u=163\pi/512$ lies in the new exact collar. It was on the active primary-roll side of the old rim since $|\rho\cos u|>.017$; merely filling the original flat arc cannot force that witness to vanish. The two numerical audits are independent of the analytical exact flat-collar proof.

## Directed geometry certificate on the specified, extended seed

Run the R1320 exact Cartesian packet and the 3675 material packet for this same physical partition (985 material cells). Their SHA-256 values respectively are
`4462ac696f8d71f9db4d89e51bd0540faf5ab07c1dafe6ad42702f49e812bf9a` and
`d0fdf94a6cbe0ab06286c367dfb39a19d904bb3798e412caa5e2825c0d758de2`.
The arclength input uses the same R1312 true-waist tables (the JSON used for the latter packet has SHA-256
`d984cbcb973b02a0102c082aede6c586bf49bbc55fc533eef2fcbdbaaceea4a3`).

```sh
g++ -std=c++17 -O2 -ffp-contract=off 199e704e_construction_bound.cpp -o bound
./bound physical.packet material.packet 0 256
```

On $t<.994$, the proven 3675 bound $v_t>.671$ and $v(1,u)=1$ give $v<1-.671(.006)<v_b$. The original Cartesian and material geometry remain in force there. The kernel checks all remaining cells and mirror angles. On every modified cell it encloses the actual old position, true $v,q$ and derivatives, the exact spline antiderivative for $R$, the true primary and orthogonal added roll and the CDF cutoff. It evaluates the difference $Y-X$ and its first two jets by a centered mean-value formula with enclosure of its derivatives on the whole box. It intersects this result with direct interval subtraction before differentiating the blend. Third derivatives need only be bounded piecewise, since the Cartesian maps are $C^{2,1}$. The center comparison is evaluated also when the center is on the unmodified side. This construction preserves cancellation in the term multiplying $H''$. The unscaled curvature pencils, signed central-flow support and original diameter-squared margin are exactly the six tests evaluated by `rows7` in the established Cartesian proof. The new code uses the same radial physical orientation. The formal $R_*$ and $b$ are exact real numbers defined by the frozen spline antiderivative and square root; the Python renderer rounds them and the certificate encloses them.

The strict endpoint enclosures are $R_*\in[.088589734250775265,.088589734250776972]$, $b\in[.086943320701609844,.086943320701611648]$. Across material cells 977 through 984 and all 256 quadrant intervals, the kernel completed 11,534 boxes and 6,791 terminal leaves, maximum subdivision depth 7, with no unresolved comparison. Cells 977--979 lie entirely in unchanged $v\le v_b$; the smallest of the six lower rows on the five other material cells was $6.3352790194287296\times10^{-18}$. All are strictly positive. The complete eight-row stdout has SHA-256 `baa7208a88f2067ed4566a7033cf0176176499761a6aaa0e0697cb6832642b3a`. The interval kernel was run locally. This note does not report a public CI run for the new object.

The same core supports all three original marker profiles in all phases. The bare map remains $C^{2,1}$ and the original flat/rolled marker discriminator lies on its unchanged original disk, since $b>\rho$. Thus the three distinct graph rims distinguish the endpoint images exactly as in R1311. The strict inward support proves embeddedness by the one-sheeted flow projection and supplies the uniform signed tube with the verified curvature, as in R723 and R1312. Diameter lower witness and waist marks are unchanged. **For this specified design** the complete strongly $C^2$ closed movie satisfies $2.56921<D<2.56925$, $\operatorname{reach}\ge .256926>.1D$, $\delta_{\rm mat}>.51840466>.20177D$, and $\delta_E>0$. The reference $g_{\rm new}$ is exact on both complete polar disks, their positive-width enlarged collars and the central marks for all phases. The independent $4929\times349$ full-shoulder scan has peak $.003868503434407085$ for both old and new worlds at the same untouched point; the new collar's measured error on this grid was $1.559\times10^{-15}$.

## Why a member of the new design class retains the actual strict tube and amplitude

There is an existence statement, separate from the numbers above. Let $e>0$ shrink; replace $v_e$ by $1-e$, $v_b$ by $1-7e/4$, and $1/8$ by $(500e)^3/8$. Keep the primary roll, shoulder, original material map and markers. In the transition and to its right write $W=Y_{\rm primary}(R(v),q)-X(v,q)$. At $v=1$ its full two-jet vanishes. Indeed the original shoulder has the original developed disk's matching two-jet, $R(1)=\rho$, and, in geodesic inward radial length, the original chart on the disk is its developed Cartesian chart. With the original material map this identification requires an exact matching two-jet: the original native collar has $v=t,\ q=u$ through order two at the seam, $A(1)=L, A'(1)=0$, as its pole guide removes precisely those jets and the angular/radial basis and physical displacements have vanishing end jets. Equivalently this follows from the pasting of the global strong material map. Continuity and Taylor's integral formula on a compact full circle give $W=o(e^2)$, $DW=o(e)$, $D^2W=o(1)$ on the changing strip. Since $\|H^{(j)}\|_\infty=O(e^{-j})$, $\|HW\|_{C^2}\to0$. The additional transverse displacement and its first two derivatives are $O(e^3)$ throughout a fixed slightly larger disk: $b(e)$ and its positive limiting ramp are bounded away from degeneracy, while its signed curvature has that amplitude. Its cutoff costs at most $O(e^{-2})$. The original marks remain inside a common open flat central disk even if the new secondary starts affecting the outermost part of the old disk for smaller $e$. Thus the new full movies converge in $C^2$ uniformly in phase to the R1320 movie. The new metric and its true Cartesian collar agree exactly at each **fixed** positive $e$.

Choose a normal radius strictly between $.1D_{0280}$ and the R1320 lower bound for the whole movie. The compact signed normal maps at this radius have nonsingular differential, uniformly separated far pairs and a uniform local inverse radius. $C^1$-openness of those embeddings under the uniform strong-$C^2$ perturbation supplies a positive tube margin throughout the perturbed movie. The actual diameter and the rigid-motion quotients of both material and image positions vary continuously under uniform perturbations (with the same label and the same phase); equivalently each quotient changes by at most twice the sup-norm perturbation. Consequently all sufficiently small **fixed** positive $e$ in this class have the strict R1320 geometric inequalities, and an exactly solved positive-width flat collar. The preceding directed computation supplies the independent quantitative result at $e=1/500$. The continuity argument alone does not reduce the error of the unmodified main shoulder.

## Source and identities

- [Six-jet fixed collar constructor](../computations/199e704e_construction_collar.py), SHA-256 `2131288148b529420651998bd35af37050881b233bb9ab810f3a0c56e8a0961e`.
- [Directed tube and diameter kernel](../computations/199e704e_construction_bound.cpp), SHA-256 `0d5fc71022a1e80a8c4fbebc80cc045741ab40e4700d65f7d6a9f0b258112041`.
- [Local solve and free-boundary continuation note](../notes/2026-12-06-199e704e-construction.md).
- [R1320 physical and material parents](R1320-a-certified-cartesian-descendant-of-the-fixed-3675-chart.md), [R1318 material monotonicity](R1318-a-certified-axial-successor-with-one-fixed-metric.md), [R1311 transported polar marks](R1311-strict-thickness-diameter-and-visible-material-motion-on-the-2228-sphere.md), [R723 support and tube](R723-directional-normal-flow-support-reach.md).
