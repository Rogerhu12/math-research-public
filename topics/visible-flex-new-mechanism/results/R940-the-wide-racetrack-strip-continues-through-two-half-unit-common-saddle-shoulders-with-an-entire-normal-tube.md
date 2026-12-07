# The full racetrack strip continues through two half-unit isometric saddle shoulders, with reach at least .978

Start with the actual moving planar circles $\Gamma_t(s+tP_0/4)$ from the [complete racetrack torus](R940-a-thick-closed-racetrack-torus-preserves-the-whole-distance-metric-on-a-wide-periodic-material-strip-through-a-macroscopic-chord-change.md), parametrized at unit speed around the fixed material period $P_0$. Keep its straight strip of width $.5$ and both full circular boundaries. In this note $v$ increases *out* of either end of this strip. On each side for $0\le v\le.5$ prescribe a new, time-independent metric
$$
g=dv^2+P(v)^2ds^2,\qquad P''=d(v)^2P,\quad d(v)=.055v,\quad P(0)=1,\quad P'(0)=0.
$$
This choice changes the full reference beyond the straight strip. On every material phase there is an actual isometric immersion through the whole indicated width on both sides. Together with the original strip it is a $C^2$ embedded compact annulus of total width $1.5$. Its reach, including its two boundary circles as a closed subset, is at least $.978$, and the original two material marks still have the lower bound $3.045$. The complete outer closure remains to be constructed.

## Crossing the zero of the Gaussian curvature

Use the orthonormal frame $E=Y_s/P$, $V=Y_v$ and the inward normal $N$ on the retained waist. Write its second form in this frame as $(k,m;m,n)$. The periodic initial functions are $k=k_m(s)>0$, $m=n=0$, and $Y,V$ are the actual curve and the constant outward-pointing longitudinal tangent of the straight strip. The principal derivatives obey
$$
 k_v=m_s/P+\alpha(n-k),\qquad m_v=n_s/P-2\alpha m,\qquad
 n=(m^2-d^2)/k,\qquad \alpha=P'/P .
$$
These two equations for $(k,m)$ are analytic at $v=0$ itself: the divisor there is $k>0$. The Cauchy–Kowalevsky theorem on a finite cover of the circle, followed by uniqueness and period identification, starts the solution uniformly for the compact analytic family of waist data, including its two endpoint phases. The ellipse arclength parameters are analytic since $e_t>0$ and the speed is positive. At $v=0$ the equations give $m_v=0$ (in fact $m_{vv}=0$); hence $m/d\to0$. This step precedes the use of the singular-looking characteristic variables.

For $v>0$ put $R=(d+m)/(dk),S=(d-m)/(dk)$, $h=d'/(2d)$, and
$$
 D_+=\partial_v+(dS/P)\partial_s,\qquad D_-=\partial_v-(dR/P)\partial_s .
$$
Direct substitution yields
$$
 D_+R=\alpha S(1+d^2R^2)+h(S-R),\qquad
 D_-S=\alpha R(1+d^2S^2)+h(R-S).
$$
Both variables approach the positive meridional curvature radius at the seam. The term multiplying $h$ points into every common interval at its appropriate endpoint. Write $R_{\min}=.98408$, $R_{\max}=322$; the true meridional radii $w_t+1/\kappa_{E_t}$ lie between these two numbers by the parameters in the source reference. The lower bound persists. Put $d_\star=.0275$. Since $\alpha'=d^2-\alpha^2$ we have $0\le\alpha(v)\le d_\star\tanh(d_\star v)$. The joint characteristic maximum is at most
$$
 Z(v)=\frac{R_{\max}\cosh(d_\star v)}
 {\sqrt{1-d_\star^2R_{\max}^2\sinh^2(d_\star v)}}<326,\qquad 0\le v\le.5.
$$
It is the comparison with $Z'=\alpha_\star Z(1+d_\star^2 Z^2)$. One can start these comparisons at any $\delta>0$ in the analytic region and let $\delta\downarrow0$ using the true traces.

Angular derivatives stay bounded at every positive $v$ up to $.5$. For example define $a_R=1+d^2R^2$, $a_S=1+d^2S^2$ and $U=(R+S)R_s/a_R,\ V_1=(R+S)S_s/a_S$. Differentiating the positive characteristic gives
$$
 D_+U=\left[\alpha(1+d^2RS)-h-2d^2hR(R+S)/a_R\right]U
       +(\alpha a_R+h)(a_S/a_R)V_1 .
$$
The negative equation interchanges $R,S$ and $U,V_1$. The angular quadratic terms cancel because differentiating the speed contributes $-dS_sR_s/P$ while transport of $R+S$ contributes the opposite term. At an absolute maximum of either weighted derivative, the $h$ part of the row sum is at most $h d^2 Z^2$: for the displayed row it equals $h d^2(S^2-3R^2-2RS)/a_R$. Therefore the derivative of the common upper envelope is bounded by $[2\alpha(1+d^2Z^2)+dd' Z^2/2]$ times that envelope. This coefficient is integrable at zero. The initial analytic interval supplies its finite initial bound. At positive $v$, the system is strictly hyperbolic, $R+S$ stays away from zero, and the angular first-derivative and amplitude bounds give smooth continuation on the compact cylinder. Higher derivatives and smooth dependence on $t$ follow by differentiating the first-order equations on compact subintervals away from zero and using the analytic common start at zero.

Gauss–Weingarten integration with $Y_v=V$, $E_v=mN$, $V_v=nN$, $N_v=-mE-nV$ gives the actual positions and frames. The compatibility equations preserve the angular equations and the full initial circumference has a periodic position and frame. Thus no spatial period is left to fit. The two signs of the strip end give mirror-copy developments with their respective outward longitudinal tangents. At $v=0$, $P'=m=n=0$ gives exactly the first and second traces of the flat strip, including $Y_{vv}=0$. The negative Gaussian curvature $-d(v)^2$ is nonzero beyond that seam.

## Curvature, spatial drift and the full normal tube

The entries of the second form are $k=2/(R+S)$, $m=d(R-S)/(R+S)$ and $n=-2d^2RS/(R+S)$. Its positive principal eigenvalue $\lambda$ satisfies $1/Z\le\lambda\le1/R_{\min}$. For instance, multiplying its characteristic polynomial at $a=1/R_{\min}$ by $R+S$ gives
$$
a(aR-1)+a(aS-1)+d^2(2aRS-R-S)\ge0 .
$$
Evaluating at $a=1/Z$ gives the reverse inequality. Both bounds persist at $v=0$ by continuity. The magnitude of the other principal eigenvalue is at most $d^2Z$ by the determinant. In particular the operator norm is at most $1/R_{\min}$. Also $|n|\le326(.055)^2v^2$, so integrating $Y_{vv}=nN$ twice bounds the displacement from the *same straight extrusion* of the original meridional curve through that strip end by
$$
\eta\le326(.055)^2(.5)^4/12<.00514.
$$
The two straight extrusions here are parts of a single straight cylinder continuing the central strip.

Let $r=.978$. For two points with world chord smaller than $2r$ their straight-cylinder comparison chord is smaller than $2(r+\eta)$. In particular the planar profile chord is smaller than $2(r+\eta)<2w_t$. The planar meridian has reach at least $w_t$ by its nested normal parallels, so its shorter arclength $a$ is bounded by $2w_t\arcsin((r+\eta)/w_t)$, by the metric characterization of reach. Schur's chord bound on this planar arc gives a chord of at least $2w_t\sin(a/(2w_t))$. Let $v_\Delta$ denote the axial separation on the straight comparison cylinder, allowing points across the central strip. Then
$$
 v_\Delta^2+4w_t^2\sin^2(a/(2w_t))<4(r+\eta)^2.
$$
Since $a^2-4w_t^2\sin^2(a/(2w_t))$ is increasing on $[0,\pi w_t]$, the true intrinsic distance is at most
$$
P_{\max}\sqrt{a^2+v_\Delta^2}\le 2P_{\max}w_t\arcsin((r+\eta)/w_t)<3.011<\pi r .
$$
The test path is the straight interpolation of axial coordinate and shorter periodic arclength. Here $P_{\max}\le\cosh(.0275\cdot.5)$ and $w_t\ge.98408$; the function $w\arcsin(c/w)$ decreases with $w>c$.

A minimizing path is a true surface geodesic, allowing endpoints on the two physical edges. Extend the axial metric beyond the edges with $P$ still nondecreasing away from the central strip. Clamping axial values to the strip plus its two shoulders never increases path length and strictly decreases it if a path leaves. A minimizing geodesic in the complete extension therefore remains within the permitted interval. Its ambient curvature is at most $1/R_{\min}<1/r$. Schur comparison gives $|Y(p)-Y(q)|\ge2r\sin(d_g(p,q)/(2r))$ for these short chords. The same argument for zero chord forces equal material points. The [metric characterization of reach by Boissonnat, Lieutier and Wintraecken](https://doi.org/10.1007/s41468-019-00029-8) then gives reach at least $r$ for the entire compact image, including both boundary circles. Only the enlarged common-metric annulus is covered here. The earlier complete racetrack's reach and diameter do not automatically transfer to a closed surface joined at the two new outer mouths.

## Reproduced physical fields

Two full-circle solves used 768 and 1,536 angular stations and 850 and 1,700 depth steps at each of nine times. The refined physical Gram discrepancy across those stations is at most $3.911\,10^{-11}$ and the independently differentiated angular shape discrepancy at most $2.302\,10^{-11}$. The largest sampled principal magnitude is $1.00004144$. The maximum sampled displacement from straight extrusion is $.004615$. Each fine state preserves the world position and both complete two-jets at eleven depths through the two actual physical shoulders, with the inward/outward orientation recorded. The continuous proof above supplies the between-station geometry. [Run 47805289041](https://github.com/Rogerhu12/math-research-public/actions/runs/47805289041) · [Archive 16053505893, SHA-256 b023ae95f03832926468ba6d24aa5bff0626834ca3f1a1c60e9f18494e2c3f4d](https://github.com/Rogerhu12/math-research-public/actions/runs/47805289041/artifacts/16053505893)
