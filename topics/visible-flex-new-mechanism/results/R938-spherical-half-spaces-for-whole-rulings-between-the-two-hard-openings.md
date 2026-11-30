# Spherical half-spaces for a complete ruling between two prescribed shoulders

Use the [full conical band](R938-closed-spherical-directrices-and-two-sided-balls-on-the-full-affine-component.md), with its true fixed radii $r_L>r_R>0$, common apex $C$, material angle $p$, and $X=C-r\gamma(p)$ for $r_R\le r\le r_L$. Thus $|\gamma|=1$. In the exact metric $|\gamma_p|=|d'|$. A source or a target in another yaw phase is first brought into the physical coordinates of this band by the actual rigid rotation. The conclusions concern this particular family of complete rulings. They also give finite-dimensional rows for changing the spherical curve itself while retaining the original material.

## One ray, an entire ball, and no radial sampling

For a prescribed center $H$ and clearance $\delta\ge0$, set $q=C-H$. Define
$$
 a=\min\{r_L,\max\{r_R,\sqrt{\max(0,|q|^2-\delta^2)}\}\},\qquad
 b(H,\delta)=\frac{a^2+|q|^2-\delta^2}{2a}.
$$
The entire closed ruling at $p$ misses the **open** ball $B(H,\delta)$ exactly when $\gamma(p)\cdot q\le b(H,\delta)$. Indeed each radius requires
$$
 2\gamma(p)\cdot q \le r+(|q|^2-\delta^2)/r .
$$
The minimum over the actual closed interval occurs at $a$. This includes $H=C$ and tangency at an endpoint. For a specified *exterior* macroscopic witness in another phase take $\delta=.3 D_0$ and $H$ equal to its position in this band's coordinates. The same formula applies to either normal center $H=Z\pm\tau n_Z$ of **each actual hard point** $Z$, with $\delta=\tau$ and $\tau=.1D_0$. This is the test with the normal on the prescribed hard surface; the other ordered normal has its own condition. Any number of these ball conditions may be imposed simultaneously. Moving hard points and stationary points must use their correct phase and sign.

## The two actual endpoint caps and the constant-speed constraint

Let $A(p),B(p)$ be the prescribed points on the hard Enneper opening and planar opening. Put $\ell_L=5/4$, $\ell_R=1$, and $(Q_L,Q_R)=(A(p),B(p))$. The existence of the two wings requires
$$
 2r_i(C-Q_i)\cdot\gamma(p)
 \ \ge\ |C-Q_i|^2+r_i^2-\ell_i^2,\qquad i=L,R.
$$
This follows from the length of the actual same-label meridian. For pointwise relative radial error at most $\eta$, one may replace $\ell_i^2$ on the right by $(1+\eta)\ell_i^2$ when the central band itself still has the stated conical representation. If $\gamma(p_*)=T$ and the central immersion is exact, there is the additional requirement
$$
 \gamma(p)\cdot T\ge\cos\bigl(|d'|\,{\rm dist}_{S^1}(p,p_*)\bigr).
$$
The shorter of the two material arcs has the specified spherical length, at most $\pi|d'|<\pi$. Every pair of material angles satisfies the same constraint with its own spherical directions.

The exact meridians of the two wings also start at known tangent directions. Write $e_L$ for the forward unit Enneper radial tangent and $e_R$ for the negative of the outward planar radial unit tangent, both pointing *from a hard opening into its wing*. If the immersion has reach at least $\tau$, use any $0\le t\le\min(\ell_i,\pi\tau)$. The point reached after true arclength $t$ differs from $Q_i+t e_i$ by at most
$$
 \Delta_\tau(t)=4\tau\{1-\cos(t/(2\tau))\}.
$$
In the exact metric the unit meridian is a geodesic, so its unit tangent $V$ travels on the unit sphere with speed at most $1/\tau$. Hence $|V(s)-V(0)|\le2\sin(s/(2\tau))$ on this interval. Integrating and adding the remaining length proves the same endpoint-cap inequality with $Q_i+t e_i$ and $\ell_i-t+\Delta_\tau(t)$ in place of $Q_i,\ell_i$. These extra caps use the exact geodesic premise. The unshifted chord caps above only use the length upper bound.

## Exact feasibility for three rows and signed certificates for any number

At any material angle write the selected half-spaces, without normalizing their possibly zero normals, as $v_j\cdot x\ge h_j$. For all nonnegative weights $\lambda_j$, the necessary inequality is
$$
 \sum_j\lambda_jh_j\le\left|\sum_j\lambda_jv_j\right|.
$$
A strictly reversed inequality excludes that actual geometry irrespective of which spherical curve is chosen. A directed verification may simply lower-bound the left and upper-bound the squared norm on the right, first checking that the left is positive. Floating point scores are only candidate weights.

For **at most three rows** in $\mathbb R^3$ this family of inequalities is also sufficient for the existence of a unit vector at the particular angle. If the affine image of the unit closed ball under $x\mapsto(v_j\cdot x-h_j)_j$ misses the nonnegative orthant, the two convex sets have positive distance because the image is compact. Strict separation produces a nonnegative normal $\lambda$ violating the displayed inequality. Otherwise there is a feasible $|x|\le1$. There exists a nonzero $w$ with $v_j\cdot w\ge0$ for all three rows: take a null direction if their rank is below three, and solve $v_j\cdot w=1$ for all three in the full-rank case. The ray $x+tw$ hits the unit sphere and stays feasible. With additional rows the weighted test still certifies impossibility; feasibility in the closed ball alone need not give a direction on its boundary. Even a unit vector at every angle requires additional compatibility to belong to one positive-speed periodic directrix. The spatial solver must use one such directrix, both attached physical wings, both ordered normal tests and the whole rotating image.
