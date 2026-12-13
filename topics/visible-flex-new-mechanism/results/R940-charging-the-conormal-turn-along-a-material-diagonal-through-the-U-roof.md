# Turning a material diagonal on a surface with a rolling radius

**Proved.** In the [wide-wall U](./R940-macroscopic-exact-walls-up-to-the-roof-of-the-U-by-uniform-hyperbolic-scaling.md) fix $A=.62$, $B=1.10$, $b=.55$. The following wall budgets apply if the **initial** roof is kept intrinsically as in that construction. They apply even if all intermediate and final roof interiors are redesigned and the common-metric tolerance is one ppm.

| $F$ | $H$ | required free height per side $\tau$ | permitted full exact wall width $2(H-\tau)$ |
| --- | --- | --- | --- |
| 3.225 | .96 | $>.450$ | $<1.020$ |
| 3.28 | 1.21 | $>.475$ | $<1.470$ |

These are strict exclusions for sufficiently small smoothings, stretch errors, integral adjustments and central bar addition, in the order of the construction. Use the basic prescribed terminal translation. We assume the initial geometry of the carrier, or just its limiting lower diameter, local developed lengths and short distances specified below. In particular one cannot keep the width $1.80$ example and solve only for an isometric replacement at positive times. For the next construction one can reduce the wall widths or change the **input** roof itself. No exclusion of such inputs follows.

## A directional loss for a geodesic

Scale a $C^2$ closed surface to have reach at least one. For an oriented unit speed geodesic, let $T$ be its tangent, $N$ a surface unit normal and $P$ the remaining orthogonal unit tangent of the surface. For a fixed unit vector $w$ write $x=T\cdot w$, $y=P\cdot w$. Both derivatives $T',P'$ are normal. Their squared speeds add to the squared norm of the shape operator applied to $T$, at most one. Hence
$$
                    x'^2+y'^2\le 1-x^2-y^2 .
$$
This simultaneous restriction adds a cost even when an initial tangent alone would permit a quick turn toward $w$.

Write $\theta=\arccos x$, $G(\theta)=\theta-\sin\theta$. For any length $h$ we have
$$
 \int_0^h(1-T\cdot w)\,ds\ \ge\
 V(h,x(0),y(0)),\qquad
 V=G(\theta)-G((\theta-h)_+)+a(h)y^2 ,                         \tag{1}
$$
where
$$
 a(h)=\begin{cases}.1 h^2&0\le h\le1,\\
 .25\tanh(h-1+\operatorname{arctanh}(.4))&h\ge1.\end{cases}
$$
To verify (1) put $r=\sin\theta$, $D=\cos((\theta-h)_+)-\cos\theta$. Away from the poles and $h=0$, $D/r^2\ge k=\min(h,1)/2$. For $\theta\le h$ this follows from $1/(1+\cos\theta)\ge1/2$. Otherwise integrate $\sin u\ge (u/\theta)\sin\theta$ on $[\theta-h,\theta]$. The $x$ derivative of $V$ is $-D/r$. By concavity of the square root,
$$
 \sqrt{r^2-y^2}\,|\nabla_{x,y}V|
 \le D-\left(\frac{D}{2r^2}-\frac{2a^2r^2}{D}\right)y^2
 \le D-a'(h)y^2.
$$
Indeed $a'\le k/2-2a^2/k$ on both intervals. Thus $V_h+\sqrt{r^2-y^2}|\nabla V|\le1-x$. Integrate along the geodesic using remaining time $h-s$ and $V(0,\cdot)=0$. The angle to $w$ is Lipschitz along the tangent path, with zero derivative almost everywhere on the two polar level sets. There $y=0$ and $V_h\le1-x$, so the same argument applies. For $h>2.3999$ and $\theta\le h$ the price is at least $G(\theta)+.235 y^2$.

## Recovering the two input projections with only distances

Use reach units in this section. The ratio of squared distances in either direction is bounded by $J=(1+10^{-6})/(1-10^{-6})$. A probe runs length $l=2.4$ from a point $p$ into the initial roof to $q$. Assume its initial distance is $l+o(1)$, and for longitudinal neighbors $p_\pm$ displaced by $\pm e$ along the prescribed wall, $e=.002$, we have initial squared distances
$$
             d_0(p_\pm,q)^2\le l^2\mp 2el z+e^2+o(1).
$$
Suppose at the last pose the corresponding displacements are $\pm eU+E_\pm$ with $U$ unit tangent and $|E_\pm|\le e^2/2+o(1)$. Take a shortest geodesic there from $p$ to $q$, initial unit tangent $T$ and length $d$. Then
$$
                      |T\cdot U-z|<.0051 .                      \tag{2}
$$

Indeed, in the [short-distance energy comparison](./R940-three-intrinsic-distances-transport-the-rim-displacement-through-a-one-ppm-return.md), with $v$ the ambient difference of a competing constant-speed path and the geodesic, $v(0)=\Delta$, $v(1)=0$, one has the improved lower bound
$$
 d_{\rm comp}^2\ge d^2-2d T\cdot\Delta+
 \int_0^1(|v'|^2-d^2|v|^2)\,ds
 \ge d^2-2d T\cdot\Delta+d\cot d\,|\Delta|^2 .
$$
The first inequality follows from the normal chord bound and integration by parts. The second follows by subtracting $\Delta\sin(d(1-s))/\sin d$ and using the Dirichlet inequality for the zero-boundary remainder, since $d<\pi$. By compactness shortest curves exist and are geodesics as in that proof. Here $l/\sqrt J-o(1)\le d\le l\sqrt J+o(1)$, $d\cot d>-2.63$. Consequently
$$
 |T\cdot U-z|\le
 \frac{(J-1/J)l^2+(J+2.401+2.63(1+e/2)^2)e^2}
 {2el/\sqrt J}+J^{3/2}-1+o(1)<.0051 .
$$
This argument does not differentiate a ppm estimate.

## A diagonal between the two walls

Take $R=.516$ and $.544$ in the two rows respectively. These are available from the required reach alone. Indeed, as the parameters tend to their limits the initial diameter is at least
$$
 \sqrt{(B+\sqrt{B^2+(A+F/2)^2})^2+4H^2}+2b-o(1)>10R .
$$
Use the tip of the right axis and the opposite point of the semicircle on the line through its center and the tip. Add heights $H,-H$ and then offsets $\pm b$ in the direction of this slanted chord. The offset at the tip lies in the end hemisphere, and the opposite offset is normal to the axis. Both have nonzero transverse height components, so the stretched smooth surfaces approach these points.

For each row take $\tau$ equal to the tabulated threshold. Any wider prescribed walls include these same test levels. Measure right half-axis stations $s$ from the middle. In the initial straight leg choose the inner and outer stations
$$
      s_i=B\pi/2+.003,\qquad s_o=s_i+.515 .
$$
At the level $H-\tau$ join them across the roof by a line in the developed coordinates of the leg. Its length and longitudinal component are
$$
        L=\sqrt{(\pi b+2\tau)^2+.515^2},\qquad z=.515/L.
$$
Use its first and last $lR$ for the probes, reversing the last one. They are disjoint. For the reversed probe the component is $-z$. The indicated neighbors at $\pm eR$ stay in the straight leg. Their distances to the probe ends are bounded above by the developed straight lines. The middle remainder has length $L-2lR$.

Here and below the limiting positions and lengths incur $o(1)$ errors. For clarity, the probes really do have the indicated **intrinsic distances** in the limit, even allowing paths through the rest of the closed surface. The straight leg tends on this compact interval to the product of a line with the stretched stadium profile in arclength. On the part of the unstretched circular arc with $|y|\le\eta$ the variation in the radial coordinate is $O(\eta^2)$, and the increase in height on the upper half is $H+\eta$. This gives convergence of arclength and position, with vertical limiting tangent there. Outside this part the circle is just translated. The small wall and axis changes on the leg tend to zero in position and first derivatives in these coordinates. The cap adjustments are away from the rectangle. Thus lengths of the straight competitors converge. Each limiting probe has normal acceleration almost everywhere, with Lipschitz tangent, including across the two joins. At its points the unit-radius normal chord inequality in $R$ units holds against all limiting surface points by passing to the limit in that inequality. Any shorter competing paths would have a uniformly convergent subsequence at bounded speed. Their limit is an ambient path of at most the limiting length with points on the limiting surface. Apply the preceding energy inequality with zero displacement to this path, reparametrized at constant speed, and the limiting probe. This rules out a strict shortening. The argument requires no smooth convergence of the curvatures.

At the last pose use the longitudinal unit directions $U_j=(\cos\psi_j,0,\sin\psi_j)$, where $j=-1$ at the inner and $+1$ at the outer mark. The limiting material station is $\sigma_j=s_j+jb\pi/2$. Put $f=F/2$ and $r=B+b$. The last plane positions and tangents are
$$
 X_i=(\sigma_i,b),\quad\psi_i=0,\qquad
 X_o=(f+r\sin\psi_o,B-r\cos\psi_o),\quad
 \psi_o=(\sigma_o-f)/r .
$$
Indeed the inner mark is still on the first straight and the outer one is on the turn, by the registrations $s+jb\alpha$. The neighbors are on these same pieces, of radii infinite and $r>R$, giving the errors in (2). Both tangent planes are spanned in the limit by $U_j,W$. Use the final shortest probes, both oriented in the direction of crossing from inner to outer. Their endpoint projections on $U_j$ are within $.0051$ of $z$ by (2). For $w=(\cos t,0,\sin t)$, $t=-.21$, put $c_j=\cos(t-\psi_j)>0$. Thus $x_j\le zc_j+.0051+o(1)$ and $y_j^2\ge (1-z^2-.008)c_j^2+o(1)$. The start angles are below $2.3999$. Apply (1) to the outer probe in reverse with $-w$ so the projections have the indicated signs. Bounding the intermediate chord by its transferred length gives
$$
 \sqrt J L\ge w\cdot(X_o-X_i)+R\sum_{j=i,o}
 \left[G(\arccos(zc_j+.0051))+.235(1-z^2-.008)c_j^2\right]+o(1).
$$
In the dot product use the two plane components of $w$. Outward bounds, in row order, are

| $\sqrt J L$ upper | projected chord lower | inner cost lower | outer cost lower |
| --- | --- | --- | --- |
| 2.67788 | 2.09786 | .60989 | .52839 |
| 2.72696 | 2.11250 | .61297 | .53024 |

For example use $3.14159265358<\pi<3.14159265360$, sine and cosine through degree 20 with remainder $2^{21}/21!$ on $[-2,2]$, and bound arccos by cosine bisection to width $10^{-8}$ there. Both inequalities fail by more than $.007$. This proves the budgets. The same test (1) works on a changed input wherever short geodesics and their longitudinal probes can be identified.
