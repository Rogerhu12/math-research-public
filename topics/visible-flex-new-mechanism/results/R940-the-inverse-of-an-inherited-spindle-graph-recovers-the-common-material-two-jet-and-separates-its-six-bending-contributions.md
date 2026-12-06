# Recovering the material jet before a physical graph

The [full transition audit](R940-the-transition-shells-of-all-144-contact-fields-locate-earlier-and-later-curvature-failures-on-the-same-physical-spindle.md) gives a positive curvature of 4.80196725 before subsequent contact corrections. The responsible stage is one of the original horizontal graph families. Its archived outputs cover many more material points than its input arrays. Those outputs determine the incident material jets.

Choose an orthonormal frame with last axis $e$, write $X=C+zv_1+yv_2+se$, and set $f(X)=P(z,y)q(s)$. The horizontal implementation uses absolute height for $z$, which only changes its origin. For an even graph, $q(s)=S(2(1-|s|/d))$, where the clamped quintic $S$ is constant outside $[0,1]$. For an odd graph, multiply this profile by $s$. The spatial map is $Y=X+ef(X)$. If $1+Pq'>0$, each physical line maps increasingly onto itself and the transverse coordinates stay fixed. The input depth is the unique root of $s+Pq(s)=e\cdot(Y-C)$. Both boundary depths $\pm d$ are fixed, furnishing a common bracket for every interior inverse. The exterior is stationary.

Write $g=\nabla f$, $H=D^2f$, and $a=1+g\cdot e$ at the recovered point. The inverse differential is $Lw=w-e(g\cdot w)/a$. For every retained surface jet the original tangents are $X_i=LY_i$. The three second derivatives are $X_{ij}=L(Y_{ij}-eH[X_i,X_j])$. A positive vertical map $Z=z+bI(z)$ has the same scalar inverse, with $z_i=Z_i/(1+bI')$ and $z_{ij}=(Z_{ij}-bI''z_iz_j)/(1+bI')$. Undoing the last operation first recovers the six-jet before the graphs at the same material point. Numerical inverses can be checked by replaying the forward map and comparing independent saved earlier witnesses.

For the convention $\mathrm{II}_{ij}=-N\cdot X_{ij}$, put $\nu=N\cdot e$, $m=N-\nu g/a$, and choose the output normal $m/|m|$. Then for every material vector $v$, with $V=dX(v)$,

$$
 |m|\,\mathrm{II}_Y(v,v)=\mathrm{II}_X(v,v)-\frac{\nu}{a}H[V,V].
$$

Normalize $v$ using the actual output metric and select each of its two generalized principal directions. In coordinates $(z,y,s)$ the six summands of $H[V,V]$ are

$$
qP_{zz}V_z^2,\quad 2qP_{zy}V_zV_y,\quad qP_{yy}V_y^2,\quad
2q'P_zV_zV_s,\quad 2q'P_yV_yV_s,\quad q''PV_s^2.
$$

Together with the original second form these terms reproduce the actual signed principal curvature on that ray. Reversing the stored normal reverses every summand's sign.

The coefficient update mixes the original net, the zero net and two neighbor averages, one along each index of the interior tensor-product quintic coefficients. Each average uses weights $(1/4,1/2,1/4)$ and zero exterior coefficients. Every updated net lies in their convex hull. Its coefficient maximum is bounded by the old maximum, and the three zero controls on each clamped side remain fixed. The original positive line-speed estimate and full hard-cap clearance continue to apply. All succeeding height corrections and spatial maps are reapplied before testing the final marked metric, curvature and both ordered balls.

The numerical inverse and finite decomposition are implemented in [the graph inverse](../scripts/r940_invert_the_actual_three_generations_of_compact_spindle_graphs_on_registered_cartesian_two_jets_and_recover_their_upstream_surface.py), blob 13942f487db66196a8466ca42505edf80be1447f. The numerical application has separate checks for positional recovery, curvature and the final geometric constraints.
