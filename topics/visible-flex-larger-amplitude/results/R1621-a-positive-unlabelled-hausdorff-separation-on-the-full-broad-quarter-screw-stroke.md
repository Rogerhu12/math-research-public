# R1621. A positive unlabelled Hausdorff separation on the full broad quarter-screw stroke

**Status: proved for the same broad closed material torus as R1607 and R1617.** Write $K_h=F_h(\mathbb T^2)$ for its compact image and let $D_0=\operatorname{diam}K_0$. Its full-stroke image discrepancy satisfies
$$
 \inf_{Q\in E(3)}d_H(K_1,QK_0)>.242986551409>.08167D_0 .
$$
This estimate concerns the unlabelled image sets, permits reflections and uses the initial whole-body diameter. Together with [R1617](R1617-the-broad-quarter-screw-torus-has-a-uniform-focal-radius.md) the same movie also has the independent four-mark material discrepancy $>.20827D_0$, a uniform local focal radius $>.100488D_0$ and its fixed meridian-speed entry. The global normal-tube and remaining fixed-metric conditions are still open.

## An actual terminal pair

Take the two fixed material points
$$
 (r,q)=(29/32,13\pi/80),\qquad (29/32,93\pi/80).
$$
Their longitudes differ by exactly $\pi$. The square of the improper quarter action preserves height and reverses the two horizontal coordinates. The pair therefore gives a horizontal diameter witness at time one. The estimate below encloses both positions directly and is independent of the choice of a horizontal axis.

Use the frozen physical coefficients and source normalization in [R1607](R1607-two-macroscopic-quarter-screw-torus-families.md). The existing directed Frenet integrator encloses the quarter closure root, its translation center, quarter matrix and frame at the 40 angular divisions used by this pair. It takes 48,000 substeps of the actual quaternion evolution. In the notation of R1617 let $p=u_r$ denote its true meridian velocity. For either longitude on this first material half the required frame displacement is
$$
 u(q,29/32)=\int_0^{29/32}p(q,r,1)\,dr .
$$
The directed integration uses the first 14,848 of 16,384 equal intervals of $[0,1]$, enclosing all turning-law pieces met by each interval. For a full longitude in quarter $j$ the code applies $J^j$ to the base-quarter position and flips the local third frame coordinate by $(-1)^j$ before the frame multiplication. The two material vertices in the selected pair are in quarters zero and two. The interval norm of their difference gives
$$
 3.460967786610 < |F_1(29/32,13\pi/80)-F_1(29/32,93\pi/80)|
                   <3.461669102312 .
$$
The initial calculation of R1617 already gives $D_0<2.974994683792$ for every material point of this same compact torus. The new terminal calculation only needs the displayed pair, so the true terminal diameter may be larger.

## Removing material labels and all rigid placements

For two nonempty compact sets $A,B$ and any $\delta=d_H(A,B)$, choose $b_1,b_2\in B$ within $\delta$ of a diametral pair $a_1,a_2\in A$. The triangle inequality supplies $\operatorname{diam}A\le\operatorname{diam}B+2\delta$. Apply this with $A=K_1$ and $B=QK_0$. Every allowed $Q$ preserves the true initial diameter. The displayed pair bound and initial upper bound give the claimed discrepancy after taking the infimum over $Q$. The argument also holds for compact images of immersions before global embeddedness is settled.

The whole [physical witness and independent endpoint, normal-layer and fixed-metric tests](../notes/2026-12-10-r1621-broad-image-separation-and-closed-ring-clocks.md) retain their original inputs and bounds.
