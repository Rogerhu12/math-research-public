# A moving thick torus with an open material grip

This new physical input addresses the 2026-11-30 change to the required reach. Fix a circular tube radius $r=1$, initial centerline radius $R=7/2$, perturbation amplitude $a=5/4$ and transition half-width $h=1/256$. Write $S(x)=0$ for $x\leq0$, $S(x)=10x^3-15x^4+6x^5$ on $[0,1]$, and $S(x)=1$ for $x\geq1$. For a set of angles $A$ use its ordinary periodic distance $d(u,A)$. Set

$$
f(u)=-\operatorname{sgn}(\cos 2u)\,
 S\!\left(d(u,\pi/4+(\pi/2)\mathbb Z)/h\right)
 S\!\left((d(u,(\pi/2)\mathbb Z)-h)/h\right).
$$

The vanishing to order three at each zero of $\cos2u$ makes $f$ at least $C^2$. All other corners of the distance function occur where the cutoff is constant. We have $|f|\le1$, $f(u+\pi/2)=-f(u)$, and $f=0$ on the true interval $[-h,h]$. Define $\rho_t(u)=R+ta f(u)$, $n(u)=(\cos u,\sin u,0)$, $T(u)=(-\sin u,\cos u,0)$ and
$$
\gamma_t(u)=R n(0)+\int_0^u\rho_t(v)T(v)\,dv.
$$

The $\pi$-periodicity of $\rho_t$ closes the curve since $T(u+\pi)=-T(u)$. The strictly increasing tangent angle and positive radius $\rho_t\geq9/4$ give a simple convex curve. In detail, for each $u$ the tangent at $\gamma_t(u)$ has all other curve points strictly on its inner side, as follows by integrating the signed normal component of $\rho_t T$ forward and backward over the two half-periods. This also applies to every parallel $\gamma_t+s n$ with $|s|<9/4$, whose radius is $\rho_t+s$. Their convex bodies are strictly nested, since their support functions differ by the constant $s$. The planar centerline has unique nearest point within distance $9/4$ both inside and outside. Orthogonal projection to its plane gives the same lower bound for its reach in three-space.

For a material coordinate $s$ of period $2\pi R$, define $u_t(s)$ by $s=\int_0^u\rho_t(v)\,dv$ and take
$$
 X_t(s,v)=\gamma_t(u_t(s))+\cos v\,n(u_t(s))+\sin v\,e_z.
$$
The total length is $2\pi R$ at every phase by the quarter-period antisymmetry. This is an embedded closed $C^2$ torus and is continuous in $C^2$ through all $t\in[0,1]$. It is the level set at distance one from $\gamma_t$. Every point within distance strictly less than one of this level set has centerline distance $d\in(0,2)$ and a unique nearest center $c$. Its nearest point on the level set lies on the unique centerline normal ray through the point at radius one. For the inside case equality in the triangle inequality with $c$ identifies that nearest point. For the outside case use the nearest center of a prospective nearest tube point and equality in the triangle inequality to identify it with $c$. The centerline itself has multiple nearest points on the tube. Hence the reach of the entire torus is exactly one at every phase.

At time zero the diameter is $D=2(R+1)=9$. The common fixed region $|s|\le Rh$ contains whole tube meridians and has diameter at least $2>0.2D$. The complete relative reach is $1/9>0.1$. At time one the width in the $x$ direction has increased by $a\int_0^\pi f(u)\sin u\,du$. The integral for $-\operatorname{sgn}(\cos 2u)$ is $2\sqrt2-2$. The cutoffs alter it by at most $12h$, accounting for total width $8h$ at the three coordinate axes and $4h$ at the two sign changes in $[0,\pi]$. The $+x$ support remains fixed. Consequently
$$
 \delta_{\rm hold}\ \geq a(2\sqrt2-2-12h)>0.9769,\qquad
 \delta_{\rm E}\geq \tfrac12a(2\sqrt2-2-12h)>0.4884>0.05D.
$$
The second inequality uses the increased diameter and holds under reflections. The entire initial circular-tube metric on the $(s,v)$ chart is $g_0=(1+\cos v/R)^2 ds^2+dv^2$. At time $t$ the exact induced metric has $R$ replaced by $\rho_t(u_t(s))$. The maximum relative operator error over the tube and all phases is $32/81$. Indeed the relative scale is $(1+x/\rho)/(1+x/R)$ for $x=\cos v$ and $\rho\in[9/4,19/4]$. It is monotone in $x$ and in $\rho$ separately on the positive and negative halves, and the four corners give the stated maximum at $x=-1$, $\rho=9/4$. No refinement of this explicit tube can eliminate that strain. Deforming the full torus cross sections supplies new position degrees of freedom for the common-metric problem.
