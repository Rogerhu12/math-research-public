# R1601. A global error and tube test on the actual nonrotational fourfold sphere

Fix the exact sphere, initial placement $F$ and metric $g$ of [R1600](R1600-a-thick-dihedral-sphere-with-a-macroscopic-material-relabelling.md). We give a sufficient test on one moving symmetric tensor for the entire closed movie. It needs neither a prescribed equatorial curve nor exact Codazzi in the numerical data. Both poles, the free seam, the final reflection and the full normal tube are included. The test is conditional; [the finite-amplitude solves](../notes/2026-12-10-r1601-whole-dihedral-metric-and-trace.md) have not reached its thresholds.

## Input and thresholds

Use the metric bundle $E=TM\oplus\mathbb R\nu$ with unit last vector, and the metric connection
$$
 D_v(w+b\nu)=\nabla^g_v w-bS^\sharp v+
                  [v(b)+S(v,w)]\nu .
$$
Take a continuous path of spatially $C^2$ symmetric two-tensors $S$ in the strong $C^2$ topology. Start with the actual second form of $F$ for the outward normal. Require invariance under $x\mapsto-x$ and $q\mapsto q+\pi$, and at the terminal frame also under $\sigma_1:q\mapsto-q-\pi/2$. The metric need not have orthogonal coordinate rows. Write $D^2=\mathcal R\,dA_g$ for the curvature two-form, in a chosen orientation. Use the endomorphism norm and set
$$
 \delta=\sup\|\mathcal R\|,\qquad
 \epsilon=\sup\|D_{\partial_q}\mathcal R\|.
$$
Here the second bound uses the induced connection on endomorphisms. In an oriented orthonormal frame the three independent skew entries of $\mathcal R$ are up to sign $K-\det_g S$ and the two components of the exterior covariant derivative of $S$ on the oriented unit area element. Its norm is the Euclidean length of this triple.

The construction below, with transition $-2\le x\le2$, gives a strong spatial-$C^2$ path $Y$ starting at $F$ and ending with the required **exact ambient mirror**, and the bound
$$
 \|I_Y-g\|_{g,\mathrm{op}}\le 58\delta+857\delta^2. \tag{1}
$$
Thus $1.7\cdot10^{-8}$ for $\delta$ suffices for one ppm, and $1.7\cdot10^{-13}$ suffices for $10^{-11}$, in all three entries in any orthonormal frame. With $\|S\|_{g,\mathrm{op}}\le3.04$, $\delta\le1.7\cdot10^{-8}$ and $\epsilon\le .001$, the actual principal curvatures have magnitude below $3.045$.

For the global tube, one additional test is made only on the north development $(Y_+,P_+)$ defined below, $x\ge0$. Put $W=\operatorname{diag}(1,1,.12)$, $N_+=P_+\nu$. It suffices that
$$
 |Y_+|\le 3,\qquad
 (WY_+)\cdot N_+-.328(WN_+)\cdot N_+>.00001. \tag{2}
$$
These bounds give reach at least $.328>D_0/10$ through the reflected path and material separation $\ge.664$ in full $E(3)$. In the exact case R1600 gives the image change. For a finite error there is also an explicit independent sufficient test for image change below.

## Development with no imposed waist

This extends the two-pole construction [R1401](R1401-a-closed-cartesian-sphere-from-a-controlled-gauss-residual.md), including its curvature estimate, from rotational metrics and exact Codazzi. The new features are transport of the complete curvature matrix in the actual nonorthogonal metric, free-seam alignment by the pole action, and physical constants including an offset criterion on R1600.

Write $s$ for signed meridian arclength of the base surface of revolution $X$, increasing with $x$, zero at the waist, $ds=A\,dx$. Thus $g\ge g_0=ds^2+r^2dq^2$. Identify the north-pole fiber with space as on $F$. Extend the isometry $P_+:E\to\mathbb R^3$ by $D$-parallel identification from the pole along every fixed $q$. Integrate $(Y_+)_s=P_+\partial_s$ from a common pole value, initially the origin. By the differentiated R1600 expansions the metric is at least $C^3$ in regular charts: besides integer radial powers the first possible noninteger term of the vertical perturbation has order $2+2/B>5$, and the horizontal one is of still higher order. The transport and integral are $C^2$ at the pole by smooth dependence through order two along the straight rays in $(r\cos q,r\sin q)$, which are the actual meridians there. This also proves continuous dependence in the specified spatial norm.

The pole action makes the shift by $\pi$ act by the vertical spatial half-turn. Subtract the midpoint of the maximum and minimum waist heights from all heights of $Y_+$. The result is the north development used in (2). The south development $Y_-$ is its material and spatial horizontal reflection, and $P_-$ uses the same reflection on both sides, with $\nu$ sent to $\nu$ on the bundle side. At the terminal time the vertical spatial mirror given by the north-pole action of $\sigma_1$ acts on both developments, by uniqueness of transport. It commutes with the horizontal mirror and fixes all polar translations.

Use the north development down to $x=-c$, the south one up to $x=c$. With $u=(x+c)/(2c)$ use $\chi=10u^3-15u^4+6u^5$ on the common strip and constant extensions by 0 and 1. Put
$$
 Y=\chi Y_++(1-\chi)Y_- .
$$
This has both persistent symmetries and the required terminal one. At the initial time both placements agree with $F$ by its ordinary Euclidean frame equations, half-turn and zero waist height. Thus the adjacent-reflection doubling of R1600 applies with no gluing error in time, even if the spatial equations have residual.

## Control before joining

Work on one chart; integrate along the meridian from its own pole, with positive element $|ds|$. Omit subscripts. Let $\omega=\sqrt{\det g_{s,q}}$. Take nonnegative meridian envelopes
$$
 |\partial_s|_g\le a,\quad |\partial_q|_g\le rb,\quad
 \omega\le rw,\quad |\partial_q\log\omega|\le\alpha,\quad
 |D_q\partial_s|\le C_q,\quad
 \|\nabla^g-\nabla^0\|_{g_0,g}\le Z .
$$
In the last bound use $g_0$ on the two inputs and $g$ on the output. Define
$$
 i=\int rw,\quad l=\int\alpha rw,\quad j=\int ai,\quad
 o=\int(al+C_q i),\quad k=\int ai^2
$$
with this same integration convention and running inner primitives. Define the skew matrix $E_q$ by $\partial_q(Pv)=P D_qv+E_qPv$. The corresponding $s$ matrix vanishes. Commuting the derivatives gives $(E_q)_s=\pm\omega P\mathcal RP^{-1}$. The initial value is zero since $\partial_q$ vanishes at the pole. Differentiating the integral in $q$ adds the commutator with $E_q$, whose norm is bounded using $2\|E_q\|$. Thus
$$
 \|E_q\|\le i\delta,\qquad
 \|\partial_q E_q\|\le l\delta+i\epsilon+i^2\delta^2.
$$
For the vector $J=Y_q-P\partial_q$ on this chart, torsion cancellation gives $J_s=E_qP\partial_s$ and the initial value is zero. Hence
$$
 |J|\le j\delta,\qquad |\partial_qJ|\le o\delta+j\epsilon+2k\delta^2.
$$

In particular $dY=P|_{TM}+J\,dq$. Differentiation gives
$$
 \|\nabla_g^2Y-P\nu\, S\|
 \le \left[(1+a)i/r+o/r^2+j(1/r+Z)/r\right]\delta
       +(j/r^2)\epsilon+(2k/r^2)\delta^2. \tag{3}
$$
Indeed the three contributions are $dq\otimes E_q P$, $dJ\otimes dq$ and $J\nabla_g^2q$. Use $|ds|\le1$, $|dq|\le1/r$ and $\|\nabla_g^2q\|\le r^{-2}+Z/r$, from the base connection with $|r_s|\le1$. Bounds extend through the pole by the regular chart.

## Free-seam comparison

At $s=0$, $V=P_+\partial_s$ is a unit vector and $D_q\partial_s=0$. In fact the equator is totally geodesic for $g$, $\partial_s$ is its unit conormal there, and the mixed shape component vanishes by horizontal symmetry. Write $i_0,j_0$ for the north primitives there. Then $|V_q|\le i_0\delta$. Its horizontal component is at most $\pi i_0\delta/2$ by comparing $q$ and $q+\pi$. Conjugating the material reflection by $P_+$ gives the reflection perpendicular to $V$; the norm of its difference from horizontal reflection is twice this horizontal component's length. Thus the frame difference is bounded by $d_F\delta$ with $d_F=\pi i_0$. The bound persists along each meridian since both frames have identical parallel transport there.

The north waist height has period $\pi$. Its angular derivative is bounded by $\delta[j_0+\sqrt{1+9e^2/4}\,\pi i_0/2]$ since $P_+\partial_q$ is perpendicular to $V$. The oscillation is at most $\pi/2$ times this bound. By our centering, the difference of the two placements at the waist is at most that oscillation. On the strip this yields $|Y_+-Y_-|\le d_X\delta$ with
$$
 d_X=\tfrac\pi2(j_0+\sqrt{1+9e^2/4}\,\pi i_0/2)
         +d_F\max_{|x|\le c}\left|\int_0^{s(x)}a\,ds\right|.
$$

Let $M=\chi P_++(1-\chi)P_-$. With $j_*=\max j/r$ over all used chart portions, $\gamma=\sup|d\chi|_g$, $\zeta=\sup\|\nabla^2_g\chi\|$,
$$
 \|dY-M|_{TM}\|\le b_*\delta,\qquad b_*=j_*+\gamma d_X.
$$
The isometry defect of $M$ is at most $d_F^2\delta^2/4$ by the exact squared-norm formula for a convex combination. Thus the operator error is at most
$2b_*\delta+(b_*^2+d_F^2/4)\delta^2$.
For the full second derivative,
$$
 \|\nabla_g^2Y-M\nu\, S\|\le H_0\delta+H_1\epsilon+H_2\delta^2.
$$
Take the componentwise maxima of the three multipliers in (3) and add $2\gamma(d_F+2j_*)+\zeta d_X$ to the first. These additional terms come from differentiating the cutoff once and twice. As in R1401, normal projection of this Hessian computes the true second form. The true curvature bound follows by adding the Hessian error to $\|S\|_{g,\mathrm{op}}$ and dividing by one minus the Gram error.

## Actual bounds and physical consequences

Here are upper bounds from the directed calculation including the factor of three for the mixed derivative in $H_0$; $k_c=8c$. The [calculation and inputs](../notes/2026-12-10-r1601-whole-dihedral-metric-and-trace.md) include the infinite cap and all angles.

|$k_c$|$d_F$|$d_X$|$b_*$|$H_0$|$H_1$|$H_2$|
|---|---|---|---|---|---|---|
|4|8|11|79|4461|4|8|
|6|8|12|56|2475|4|8|
|8|8|12|45|1707|4|9|
|10|8|12|38|1314|4|9|
|12|8|13|34|1092|4|10|
|16|8|14|29|849|4|11|

Use the last row. This proves (1); the curvature estimate is
$$
 (3.04+849\delta+4\epsilon+11\delta^2)/(1-10^{-6})<3.045
$$
at the stated bounds. On $x\ge0$, $\|dY-P_+|_{TM}\|\le37\delta$ and $|Y-Y_+|\le14\delta$. The chosen actual unit normal differs from $N_+$ by at most $\sqrt2\,37\delta$: its component in the predicted tangent plane is at most $37\delta$, and the orientation stays positive. Thus the loss in (2) on substituting actual position and normal is at most
$$
 14\delta+(3+.656)\sqrt2\,37\delta<.00001 .
$$
By reflection the same strict offset support test holds on the entire sphere. Since $.328\cdot3.045<1$, the nested weighted-orbit argument of R1600 gives embeddedness and the asserted reach. The reflected part uses the same images up to isometries and (1) is preserved.

A sufficient finite-error image witness is that at any frame the maximum **horizontal radius** of $Y_+(0,q)$ differs from $1+e$. Indeed these radii equal those of the welded waist. If every image were congruent to $F$, its center of symmetry would stay at the origin by the two imposed symmetries and uniqueness of the center of a compact set. The horizontal reflection on each image would be carried back by a congruence to one of the finitely many symmetries of $F$ (R1600). Its fixed subset on the image is precisely the waist by injectivity. The maximum radius of that subset must then lie in a finite set and be constant by continuity. Initially it is $1+e$ by the waist formula. This test does not require exact metric equality at the later frames.

The result supplies no small residual by itself. In particular the numerical traces of the accompanying note do not satisfy the hypotheses for a successful movie.
