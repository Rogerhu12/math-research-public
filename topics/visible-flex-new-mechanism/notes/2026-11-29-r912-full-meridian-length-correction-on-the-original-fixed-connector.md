# Full-meridian length correction on the fixed R912 connector

Use the original R912 material, both hard wings, the original positive function $m=\sqrt{M_{tt}}$ in the source radial coordinate, and $L=\int m\,dt$. The exact target is $m^2dt^2+D^2d\phi^2$. This note concerns spatial changes and material clocks on the entire single unresolved annulus. Both are permitted to depend on the same original material angle. Every reference to curvature of a trial meridian means its full ambient curvature, including its geodesic curvature on the trial surface.

## 1. A uniform end-to-end length margin

The fixed tensor is the full angular average of the actual unbent Gram entries. On each of the two subintervals cut at the original concentric parallel circle of radius .925, the integral of $m$ is at least the normalized Hilbert-space norm of the total spatial displacement of its unbent circular rows. The first displacement is $-.55e_x+.10e_r+.80e_z$. The second is $-.125e_r+.115e_z$. Consequently
$$
 L\ge\sqrt{.55^2+.10^2+.80^2}+\sqrt{.125^2+.115^2}>1.145.
$$
The complete folded end-point displacement differs from the unbent same-material chord by at most $.49\cdot2\sin(.004/2)<.00196$, because the total planar curve differs by the integral of a unit tangent turning by at most .004. The horizontal part of the original full chord has norm at most .575, and its vertical part is .915. All same-angle chord lengths are less than $\sqrt{.575^2+.915^2}+.00196<1.083$. Hence the original full meridional length exceeds every prescribed chord by more than .062. These claims use the actual positions of the two hard circles with their original angle, for all allowed bend amplitudes.

A family of regular spatial meridians satisfying the radial metric and all six traces now follows by the four-direction construction of R895 §§2–3. For this input the normalized chord $d$ has vertical component greater than $(.915-.00196)/1.083>.84$ and $|d\cdot e_y|<.025/.90$. Use the projection of $e_y$ perpendicular to $d$ for the control triangle. For the transitions to and from the initial and final hard tangent use the intermediate direction $H=(e_x+e_z)/\sqrt2$. Both hard tangents have dot product with $H$ strictly greater than $-.72$. The initial tangent is $e_z$, and the terminal tangent has vertical component bounded by .004. Also $d\cdot H>(.913-.576)/(1.083\sqrt2)>0$. If the three control-circle directions use $e_y$, they only transition to one another and to $d$, so they need no relation to $H$. The R895 dwell weights are everywhere positive and the translated boundary two-jets have the required speed and curvature. The actual entire radial position is periodic in the original angle, both endpoint first radial derivatives agree as functions of the angle, and their angular derivatives give the missing mixed trace. The resulting first Gram entry equals the original $m^2$. Its transverse immersion, total curvature and the remaining two Gram entries require separate control. In particular the short guaranteed turns in this existence construction can exceed the shell curvature allowance.

## 2. A uniform spatial direction acting on meridional length

Let a periodic regular spatial connector $Y(t,\phi)$ have the prescribed positions and geometric boundary two-jets. Write $s(t,\phi)=\int_0^t|Y_t|\,dt$, $l(\phi)=s(t_1,\phi)$, $T=Y_t/|Y_t|$. Its true hard tangents $A,B$ in increasing radial orientation satisfy $A=e_z$, $B_z\in[-.004,.004]$; in particular $|A-B|>1.411$. Put $W=(A-B)/|A-B|$. For $0<2d<\min l$, on the first and last arclength intervals of width $d$ ramp a scalar $w$ from 0 to 1 and from 1 to 0 by the quintic $S(v)=10v^3-15v^4+6v^5$. Put $w=1$ between the ramps. The true spatial direction $V=wW$ has zero complete two-jet at each hard edge. The cutoff uses this reference field's arclength and stays fixed when forming the affine pencil $Y_a=Y+a(\phi)V$. Each length $l_a$ is convex in $a$. At zero the true derivative is
$$
 g(\phi)=\int T\cdot W\,dw .
$$
If the two end pieces have ambient unit-speed curvature at most $K$, then $g\ge |A-B|-2dK$. Alternatively, take the lower bound of $T\cdot W$ on the first piece minus its upper bound on the last, without estimating any second derivative. Every genuine isometry with reach at least $\tau$ satisfies $K\le1/\tau$, since its marked radial paths are geodesics. General spatial trials require their actual end tangents or their ambient meridional curvatures.

For instance, $d=.02, K\le1/.0894$ imply $g>.963$. On $|a|\le.002$ the speed measured in this original arclength is at least $1-15|a|/(8d)\ge.8125$. Differentiating the length twice in $a$ gives
$$
 0\le l_a''\le {1\over 1-15|a|/(8d)}\int |V_s|^2ds
 ={20\over 7d(1-15|a|/(8d))}.
$$
Here $\int_0^1(S')^2=10/7$. Therefore $l_a'>.61$ throughout the interval. Whenever $\sup_\phi|L-l(\phi)|<.00122$, there is a unique $a(\phi)\in(-.002,.002)$ with $l_a=L$. Both the amplitude and its true derivatives are determined by one scalar equation per full original angle. Wider tapers, or larger finite amplitude intervals, can be used if the same positive-speed and derivative bounds are verified on their actual end arcs. Neither the initial meridian curvature of an arbitrary field nor the fit of its length in this interval is assumed for the computed R912 center.

## 3. A complete two-equation reconstruction, including a $C^2$ field

For a positive-speed $C^2$ field $C(t,\phi)$, the function $A_C(v,\phi)=\int_0^v |C_t|dt$ is $C^2$ jointly. Its second angular derivative, in a form requiring only the two-jets of $C$, is
$$
 [T_C\cdot C_{\phi\phi}]_0^v+
 \int_0^v \left({|C_{t\phi}|^2-(T_C\cdot C_{t\phi})^2\over |C_t|}
                 - (T_C)_t\cdot C_{\phi\phi}\right)dt .
$$
This follows by smoothing on a slightly extended material chart and passing uniformly to the prescribed two-jets. The same calculation treats mixed external parameters, or it follows by two applications of the first-variation formula; the dependence of the window on the reference source therefore causes no lost spatial derivative. The implicit function theorem first gives a periodic $C^2$ root $a(\phi)$. It then gives a single positive radial inverse $v(t,\phi)$ on the complete material annulus by $A_{Y_a}(v,\phi)=\int_0^t m$. Thus $Z(t,\phi)=Y_a(v(t,\phi),\phi)$ has $Z_t\cdot Z_t=m^2$ exactly. At a rim this identity matches the true unit radial tangent, and the second radial derivative is $m' T+m^2\kappa$. Its full endpoint position and first radial derivative agree as functions of the original angle, so the pure angular and mixed jets agree as well.

It suffices to solve only $Z_t\cdot Z_\phi=0$ and $Z_\phi\cdot Z_\phi=D^2$ on this class, with the same fixed $M$. Conversely, any full solution within the reach class has its own representative in these coordinates with $a=0$ and identity arclength correction. For a genuinely nearby smooth variation the uniform end-tangent separation gives a nondegenerate local length solve. The normal-ball and self-avoidance conditions are still to be imposed on the changed world $Y+aV$. A change in the radial labels after this spatial correction leaves its image fixed. Failure of the per-angle length bracket, immersion or geometric tests is a failure of that attempted finite continuation, and cannot be counted as a successful correction. Neither whole-annulus solution of the last two equations nor a changed-world reach certificate is asserted.
