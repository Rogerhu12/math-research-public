# An oblique common shoulder metric satisfies the curvature and total area screens

**Status.** A single positive $C^2$ metric on the complete closed material sphere has the true belt and disk metric jets, a uniform intrinsic curvature bound on the shoulders, and total area below 361. These quantities are compatible with two necessary thick-surface tests. Both whole-sphere physical developments returned large metric errors and failed the ordered normal-chord and diameter tests.

## A positive metric on the two shoulders

Use the different true yawed saddle placements of R1899, with the same raised height schedule and physical belt. Write $v_0=26.16/(2\pi)$, $R=6/5$, $k=1/36$ and $p_R=1-kR^2=24/25$. On one shoulder let
$$
 L(q)=10-A\cos(2q+\delta),\quad 0\le A\le .2,\qquad
 \beta(q)=-L'(q),\quad u=s/L(q),\quad
 g=(ds+\beta\,dq)^2+r^2dq^2,\qquad 0\le s\le L(q).
$$
Here $d\xi=ds+\beta\,dq$ is globally exact, with $\xi=s-L(q)$. The disk edge $\xi=0$ receives normal geodesics. The belt edge launches obliquely: with unit material tangent $E$ toward the shoulder and longitudinal tangent $V$, the launch direction is $\sqrt{1-(\beta/v_0)^2}E+(\beta/v_0)V$. No polar disk material clock shear is used. The desired boundary values of $(r,r_s,r_{ss})$ are
$$
 (r_0,d_0,0)=(\sqrt{v_0^2-\beta^2},\beta'/r_0,0),
 \qquad(r_1,d_1,b_1)=(R,-1/\sqrt{p_R},kR/p_R^2).
$$
At the belt this also follows from its intrinsic straight coordinates $(v_0q+s\beta/v_0,w+s\sqrt{1-(\beta/v_0)^2})$. At the disk the true radial coordinate solves $dR/d\xi=-1/\sqrt{1-kR^2}$. Both formulas extend across their own port on the material sphere and agree through two metric derivatives. Glue the lower copy by the original $J$. Off the seams $K=-r_{ss}/r$. The same formula remains continuous through the seams.

Set $h=L/2$, $m=1.3$. On either half, in the local coordinate $v$ going from its true port to the common middle, use the degree-five Bernstein control values
$$
 r_e,\quad r_e+hd/5,\quad r_e+2hd/5+h^2b/20,\quad m,\quad m,\quad m.
$$
The outer triple is $(r_e,d,b)=(r_0,d_0,0)$; the inner triple is $(R,-d_1,b_1)$. At the middle both first and second radial derivatives vanish. Each half can also use the two central degree-seven Bernstein controls, of indices three and four, with arbitrary smooth angular coefficients of modulus at most $.01$. They leave every one of these boundary and middle two-jets fixed. The joint is $C^2$ in the material coordinates even when $L$ changes with $q$.

## Uniform estimates for the whole continuum

We have $4.12<r_0<4.17$, $|d_0|<.195$, $|d_1|<1.021$, $0<b_1<.037$, and $4.9\le h\le5.1$. Each unperturbed control value is at least $1.2$, so the actual width stays at least $1.19$. Directly differentiating the degree-five curve with respect to arclength gives
$$
 r_{ss}=\frac{20(r_e-m)}{h^2}\,3v(1-v)(2v-1)
       +\frac{d}{h}\,3v(1-v)(20v-12)
       + b(B_0^3-2 B_1^3+B_2^3).
$$
Here $B_i^3$ are the cubic Bernstein polynomials. The first weight has maximum absolute value $\sqrt3/6<.289$. Since $20v-12=10(2v-1)-2$, the second has absolute value below $4.39$. The last weight has modulus at most two. These give $|r_{ss}|<.87$ on the outer half and $<1.016$ on the inner half before perturbation. The degree-seven correction contributes at most $.04\cdot42/4.9^2<.0700$, by its second-difference representation. Thus the actual shoulder satisfies $|K|<.92$.

For each $q$, the integral of every degree-five Bernstein polynomial over the unit interval is $1/6$. Consequently the unperturbed total radial integral on the two halves is
$$
 \int_0^{L(q)}r\,ds=
 \tfrac h2(r_0+2m+R)+\tfrac{h^2}{10}(d_0-d_1)+\tfrac{h^3}{120}b_1<23.55.
$$
The two bounded middle corrections add at most $.01L\le .102$. Both shoulders therefore have combined area below $4\pi\cdot23.66$, since $dA=r\,ds\,dq$ even for the oblique launch. Add the true flat belt area $26.16\cdot2.08$ and two disk areas each below $\pi R^2$ to obtain $A<361$. In comparison, for any proposed closed sphere with reach $\tau=D_0/10$, its open normal tube has volume $2\tau A+8\pi\tau^3/3$ by Gauss--Bonnet, and diameter at most $D_0+2\tau$. The Euclidean isodiametric inequality yields $A\le(428\pi/3)\tau^2$. Here the hardware lower bound $D_0>9$ from R1899 puts the right hand side above 363. This comparison supplies the area screen only.

One may separately choose a smooth metric as close in $C^2$ as needed. First extend the actual belt and disk metrics a little beyond their true mouths by the displayed genuine normal coordinate formulas. In a collar of width $\epsilon$ interpolate their widths to the above curves. Matching two derivatives makes the three residual orders $O(\epsilon^3),O(\epsilon^2),O(\epsilon)$ before differentiating the cutoff, so the change tends to zero in $C^2$. Use the same construction across the middle with either smooth polynomial extension. The hard pieces stay fixed and the strict intrinsic inequalities persist. The numbers below concern the stated piecewise polynomials.

## Actual return and remaining discrepancy

The two runs used the genuine arc and long yaw schedules, including nonzero initial yaw. They restored both original native input arrays by content hash. The two free degree-seven widths used bounded hyperbolic tangents of real half-turn angle modes. Both true ports supplied the complete position and frame. Codazzi transport used the angle derivative at fixed $\xi$:
$$
 \partial_q|_\xi=\partial_q|_u-(u-1)L'\partial_u/L.
$$
The Volterra initial weights are now $r_0^2b_{\rm out}$ and $r_0c_{\rm out}$. The Gauss target and position residuals were differentiated by Jacobian-vector products and their transposes, and damped normal equations were solved by conjugate gradients with backtracking on the actual full residual.

Original run 48748194223 completed both words. At levels $4\times16\times17$ and $5\times24\times25$ there were two passes of 12 and 16 damped steps respectively. Each final audit used $9\times48\times49$ nodes independently from the fitting grid. The width jet error was below $7.2\cdot10^{-14}$ and the exact hard position errors were zero.

| Word | Computed intrinsic area | Sampled maximum $\lvert K\rvert$ of the metric | Initial radius | Largest actual row error | Whole-time ordered tube ratio |
|---|---:|---:|---:|---:|---:|
| arc | 345.933 | .485 | 7.653 | 1078.8 | 1375.4 |
| long | 345.913 | .485 | 7.589 | 1027.6 | 417.8 |

The maximum Gauss residuals on the independent fine mesh were above $9.5\cdot10^7$ and $1.0\cdot10^7$ respectively. The two prescribed developments disagreed over their central overlaps by more than ten in the combined position and frame diagnostic. The fitted second forms were highly unstable under refinement. The accessible intrinsic metric and genuine hard initial data remain available; the recovered free shape does not establish an isometric immersion or the required thickness.
