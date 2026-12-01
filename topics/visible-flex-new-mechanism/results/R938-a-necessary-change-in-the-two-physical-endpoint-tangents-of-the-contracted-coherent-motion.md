# A necessary change in the endpoint tangents of the contracted coherent motion

At a specified material point, the two physically returned endpoints have more than $0.15$ relative operator error against every common metric. To bring both below $10^{-6}$, changes of their first spatial derivatives must have combined size greater than $.147$, measured in the wide reference metric. This conclusion uses one directed trace from the first run and an exact coefficient sum from the second. The measured one-direction ratio $.48740809754184544$ in the second run supplies an additional candidate for directed evaluation.

Use the lower planar material label from the [two-endpoint trace and ordered chord result](R938-two-endpoint-stretches-and-an-ordered-chord-exclude-the-returned-coherent-motion.md). Write $g$ for the wide form, $h$ for the original compact form, and $T$ for the level-weighted tangent trace there. The first run gave $T(h-(1-10^{-6})g)<-.024834$. The subsequent 28-visit run directly bounded the true mild polynomial's velocity deviation by the dyadic coefficient sum

$$
V=\frac{56667752534618080273321062833644335619787064539589808947098549545063192287658426635112563105021696328505}
{573374653997517877902705223825521735199141247292070280934397209846730719022121202017504638277531421638656}<\frac1{10}.
$$

Here the numerator comes from the constant deviation from $1$ plus the absolute real and imaginary coefficients of the other powers. The normalized angle is in $[0,1]$, so $|P_{40}|\le1+V$ at every argument in this mild field. On the flat face the material gradient is $(0,0,-2R)$. The second ambient material direction is preserved. The first physical derivative consists of that polynomial velocity and the signed height times the director derivative. The normalized ramp rate times the mild total turn is bounded by the stored `START/TURN`. Thus $R<.106$, $\mathrm{START}<.031$ and $\mathrm{TURN}>.21$ give

$$
 |Z_u|<1+.1+.016=1.116,\qquad
 T(g)=4R^2(1+|Z_u|^2)<.045(1+1.25)=.10125.
$$

Consequently $T(h-(1-.24)g)<-.024834+.24(.10125)<0$. For a material direction $v$ of unit $g$-length, $h(v,v)<.76$. The original fixed field already has common-metric relative error greater than $3/22$, because $(1-3/22)/(1+3/22)=.76$.

The 28-visit field started by scaling the compact endpoint by $125/128$ and retained no further change. The wide endpoint therefore still has form $g$, and the new compact length in this same unit direction is strictly less than

$$
 (125/128)\sqrt{.76} < (125/128)(.872)<.852.
$$

If both endpoints had relative operator error at most $.15$ from one positive form, their squared-length ratio would be at least $(1-.15)/(1+.15)=17/23>.852^2$. This proves the first assertion. It applies to every choice of a common tensor on this **fixed material identification and position pair**.

For the size of an actual repair, let $E_w,E_c$ be the physical displacements of the wide and compact endpoints. Write $b_j=\|dE_j\|_{g\to\mathbb R^3}$ at this material label. The new wide length is at least $1-b_w$, and the new compact length is less than $.852+b_c$. If both new endpoint forms are within relative operator error $e=10^{-6}$ of any positive tensor, then, with $m=\sqrt{(1-e)/(1+e)}>.999$,

$$
 .852+b_c>m(1-b_w),\qquad b_c+b_w\ge b_c+m b_w>m-.852>.147.
$$

A large material derivative does not require a large endpoint position displacement. Compact first-derivative fields on these actual labels can address this necessary change, with their second spatial traces and normal-ball partners evaluated on the resulting surface.

The trace is from [run 46594933194, job 142461571438](https://github.com/Rogerhu12/math-research-public/actions/runs/46594933194). The exact velocity sum, uniform endpoint contraction, zero change of the wide reference and zero retained updates are from [run 46596415636, job 142466540754](https://github.com/Rogerhu12/math-research-public/actions/runs/46596415636).
