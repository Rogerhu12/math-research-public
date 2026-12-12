# R2326. Both complements of a full shoulder annulus on three fixed initial spheres

**Numerical experiment on both sides of one annulus.** On the frozen R2246 section 3 initial sphere, two early-time samples give $.01532431$ and $.01226222$ ppb after subtracting the **ideal** signed annular correction. At both times the remaining peak is on the polar disk near normalized radius $.868$ and angle $\pi/4$. This experiment uses three distinct references. No wave is credited to the actual error.

Use the two shoulder coordinates of R2162. Let $w$ be the square of the quintic taper on $.294<x<1.464$, with transition width $.075$ at both ends, extended by zero elsewhere. Use the R2306 position solve on the complete material sphere, with the weight multiplier replaced by $\eta+(1-\eta)(1-w)^2$, reaching $\eta=10^{-6}$. On the independent grid at the end of step twelve recompute $R=G-G_*$, the current signed second form, and its two null lines. Whenever $w>0$ the second form is indefinite and both lines have $dx(v)dz(v)>0$, with $z=P_3$ and $v$ a reference-unit vector. These sign checks hold on the indicated grid.

The sampled price $\lambda$ and the paid rate $\gamma$ are
$$
 \lambda=\max_{w>0,\,v}\frac{R(v,v)}{2dx(v)dz(v)},\qquad
 \gamma=\max(10^{-13},1.01\lambda).
$$
The finite axial translation with derivative $-\gamma w e_3$ changes $R$ to
$$
 R'=R-\gamma w(dx\otimes dz+dz\otimes dx)+\gamma^2w^2dx^2.
$$
The target error to absorb is $T=R'-(1-w)R$. The **full** quadratic term is included, and both $T(v,v)$ are negative at every sampled point with $w>0$ on the pretranslation lines. Thus by R2381 two ideal nonnegative loads and a normal displacement line span $-T$ on the pretranslation form. The finite translated second form may differ. Neither the cost of that difference nor the cost of physically realizing the loads is included in the remaining column.

Use $a=5/256$ and $b=.015225383132953851$. Columns are the maximum of $(1-w)R$ before solving, the actual maximum of $R$ after solving, the price, the maximum of $R'$ in the open taper support, the maximum of the remaining $(1-w)R$, and the maximum on the waist after solving. All use the relative operator norm for the stated initial map, scaled by $10^9$ with the price in the same scaling. Values rounded.

|Input, time|Before|Actual|Price|Translated|Remaining|Waist|
|---|---:|---:|---:|---:|---:|---:|
|I a|2.3422|6.5348|7.14408|62.6144|.305277|.010663|
|I b|2.4986|6.1045|7.11110|62.3340|.245423|.011593|
|II a|2.3429|2.1919|2.24849|20.1882|.244394|.000133|
|II b|2.4984|2.3745|2.68600|24.0508|.196183|.000097|
|III a|.16722|4.9228|7.95323|69.7479|.036972|.000072|
|III b|.16596|5.8822|7.85275|68.8676|.036065|.000085|
|IV a|.12612|1.4005|2.14942|18.8765|.015324|.000205|
|IV b|.11831|1.2777|2.18036|19.1421|.012262|.000090|

Inputs I and II use R2151, with $(n_x,n_y,L,c)=(135,94,49,.48)$ and $(262,181,78,.787)$. III uses R2230 section 0 and $(249,173,78,.75)$. IV uses R2246 section 3 and $(251,177,76,.74)$. The last two restore the R2266 cubic predictor from the corresponding archive. Use five radial probes in each fitting span and check with seven shifted probes at offset $.229$, with $4L+9$ shifted longitudes plus the axes. The small remaining errors come with a much larger local strain to realize. In particular reducing the price has a direct role in controlling the finite waves.

[complements.py](../scripts/r2326/complements.py) prints the program for SECTION 0–7 in the R2162 environment. [Run 48920960020](https://github.com/Rogerhu12/math-research-public/actions/runs/48920960020), ZIP identifiers and SHA-256:

~~~text
RimFit2 0 16594509505 9b962cae3d73d4da4036d2d7d47c3dcc1e78a8c03240dfb5eeabb2a7e7804298
RimFit2 1 16593344079 fac8103baf75977dc65d642660d54584191afcb1909319b095d2e64caf561e7b
RimFit2 2 16593534179 b0027bc2b715b419cf920c46fc4cc2988378de17c69964eab8c22a0dab97fda9
RimFit2 3 16594732156 8aaff0d430c7022c8de79852f74be0c3f5a911d7b92a672c67dbd102a306a468
RimFit2 4 16595150144 db3cea457a5bc341c6a2355b11c2482591374d06e121166e0418e7b13cab7d60
RimFit2 5 16594229529 724642d1f79cd00d8be8e6b08fab4d0bc3e1a66f1107e429de12df0b1c3f346f
RimFit2 6 16594866464 bc75e2050eca055ea4b94b78484c19d11b2891d4523ad71be29ffb85cda890d1
RimFit2 7 16593759374 3e45bd32172443edd2e25782c806f6ff0567e7e3b33a3955749e54a1ab0b5eba
~~~
