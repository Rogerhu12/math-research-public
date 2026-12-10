# R1628. Exact material area form on the thick broad quarter screw

Use precisely the broad R1607 closed torus. Write $F_h$ for its original material embedding, $A_h$ for the actual area and $D_0$ for its actual initial diameter. There are two different implications.

* No re-registration of the **original** initial and final images can meet the common-metric tolerance. This remains true for unrestricted changes of material coordinates, without any hypothesis on their isotopy class.
* The new movie constructed below has $F_0$ itself as its initial placement. It is continuous in strong spatial $C^2$, with each member an embedding of the entire same torus. It has the exact initial area form at every material point, reach $>.1D_0$ throughout, material displacement $>.20827D_0$ modulo the full Euclidean group and genuine image displacement $>.08167D_0$ modulo that group. One can also require the full initial metric at any finite prescribed set, keeping the four witness labels.

[R1611](R1611-an-initial-material-shortcut-for-the-opposite-ruled-strip.md) tested a specific material shortcut. Here even the choice of the homology basis is free. [R1619](R1619-exact-area-between-every-two-latitudes-on-a-thick-closed-movie.md) prescribed the areas of latitude bands on the different R1600 sphere. The correction uses a change of the spatial images as well as a change of labels. Its two independent remaining strain components are not proved small. In particular the meridian entry of the original motion need no longer be exact. [Inputs and estimates](../notes/2026-12-10-r1628-physical-areas-and-directed-variation.md).

## An area functional that does not require a closed frame at intermediate arguments

Use the coordinates, coefficients and binary constants of [R1607](R1607-two-macroscopic-quarter-screw-torus-families.md). Temporarily replace the scalar closure parameter $c(h)$ by a free $c$. Even without closing the frame, the following integral is defined on the fixed quarter using its Frenet coordinates. Its value multiplied by four is denoted $\mathcal A(h,c)$. At the actual root $\mathcal A(h,c(h))=A_h$ by symmetry.

Split the first half-meridian into five segments according to its physical turning law, each affinely rescaled to $0\le t\le1$. The physical lengths in the pre-density coordinate are $.08/(1+e),d,\pi R-d,d,.08/(1+e)$. Write $V$ for physical velocity in this new variable, expressed in the moving frame. The two straight velocities are $(0,0,\pm.08)$. The turning angle on the long middle segment is
$$
 \pi t+(1/2-t)d/R .
$$
On each ramp use the original polynomial in $t$ or its terminal reflection. The $q$ derivative at fixed segment coordinate is legitimate: this chart change adds a meridian-tangent summand to the longitudinal derivative, leaving the area integral unchanged after the simultaneous speed change.

With $U$ the primitive of $V$ up to the current point, put
$$
 J(x,y,z)=(-y,x,0),\quad
 \Omega X=\kappa JX+\tau(0,-X_3,X_2),\quad
 W=e_1+U_q+\Omega U,\quad
 a=\frac{V\cdot W}{V\cdot V},\quad
 P=W-aV .
$$
The density is $|V||P|$. On the other half use instead the **suffix** integral from the current point to the end of the first half. This is precisely the primitive on the second half by the sign reversal of the velocity. The sign reversal of $V$ itself has no effect on the density or either derivative below.

At fixed $h$, $P$ is affine in $c$. Thus $\mathcal A$ is convex in $c$. Where $P\ne0$, the pointwise derivative with respect to $c$ is
$$
               |V|\,\widehat P\cdot JU,\qquad \widehat P=P/|P|.
$$

For $c_+(h)=1.5335-.4h$ write a dot for differentiation along this line. Since the only $h$ dependence of $V$ is its rotation through angle $\omega$, we have $\dot V=\dot\omega JV$. The density derivative on this line is
$$
 |V|\,\widehat P\cdot\left(\dot U_q+\Omega\dot U+
                  \dot\kappa JU-a\dot V\right).
$$
In particular neither time derivatives of a centering translation nor derivatives of an unknown quarter-closure root enter this computation.

## Directed bounds used in the construction

The [numerical proof](../notes/2026-12-10-r1628-physical-areas-and-directed-variation.md) bounds the very same integrals over the two complete halves and every $h\in[0,1]$:
$$
 1.11<c(h)<c_+(h),\quad c(0)>1.53086,\qquad
 \partial_c\mathcal A(h,1.11)>.25,
$$
$$
 18<\mathcal A(h,c_+(h))<31,\qquad
 \frac{d}{dh}\mathcal A(h,c_+(h))<-.25 . \tag{1}
$$
Convexity gives strict increase on the required $c$ interval.

For the comparison at zero we also need an absolute Lipschitz bound in $c$. It is at most $2\pi S^2$ if every half-meridian has length at most $S$. Indeed each of the prefix and suffix bounds uses the corresponding traversed length to bound $|JU|$; integrating against arclength contributes at most $S^2/2$ on either half. The input gives $|\eta|<.062$ by summing the absolute harmonic coefficients, $R<.347$, $e<.05$ and
$$
 S\le(\pi\cdot.347+.012+.16)\,1.05\sqrt{1+.062^2}<1.33 .
$$
Thus 12 suffices. In particular $17<A_0<31$ and
$$
 A_h\le A_0+.032-.25 h,\qquad A_1<A_0-.218 . \tag{2}
$$

Two metrics each within spectral error $\epsilon$ relative to the same positive reference have total areas with ratio at least $(1-\epsilon)/(1+\epsilon)$ in either order, by the two eigenvalue inequalities and the square root determinant. Equation (2) implies
$$
 \epsilon\ge\frac{A_0-A_1}{A_0+A_1}>.0035 .
$$
This holds for any registrations of the original two embeddings, including ones unrelated by a continuous path. It also excludes componentwise one-ppm tests which imply spectral error at most two ppm.

## Correct the images and the material density

Set $\lambda_h=\sqrt{A_0/A_h}$. Equation (2) gives $\lambda_h>.999$ and $\lambda_1>1$. The images $\lambda_h F_h(M)$ have exactly the original area. Their reach is at least $.999$ times the [R1625 lower bound](R1625-the-full-broad-quarter-screw-torus-has-a-uniform-two-sided-reach.md) and hence exceeds $.1D_0$. By R1617 and R1621 their final diameter exceeds $3.460967786610$, while $D_0<2.974994683792$. Thus the unmarked Hausdorff bound follows even after arbitrary Euclidean placements, since diameter changes by at most twice Hausdorff distance.

Write $w_h(q,r)\,dq\,dr$ for the positive material area density of $\lambda_h F_h$, and $m_h(q)=\int_0^2 w_h(q,r)\,dr$. The symmetry is $(q,r)\mapsto(q+\pi/2,-r)$, so $m_h$ has period $\pi/2$. Let $q_*=2\pi/5$. Define the increasing longitudinal lift $\psi_h$ by
$$
 \int_{q_*}^{\psi_h(q)} m_h=\int_{q_*}^{q}m_0 .
$$
It fixes all four longitudes $q_*+j\pi/2$ modulo $2\pi$. Put $b(q)=\frac34\cos(2(q-q_*))$, and define the increasing lift $\xi_h(q,r)$ of period increment two in $r$ by
$$
 \frac{\int_{b(\psi_h(q))}^{\xi_h(q,r)} w_h(\psi_h(q),t)\,dt}{m_h(\psi_h(q))}
  =\frac{\int_{b(q)}^{r}w_0(q,t)\,dt}{m_0(q)}.
$$
These are global lifts by positivity and equal total area. The two changes commute jointly with the quarter symmetry by the sign reversal of $b$ and reflection of the densities. The four labels $(q_*+j\pi/2,(-1)^j\,3/4)$ are fixed. The composite map starts at the identity, and multiplication of the two diagonal Jacobian factors gives the exact pointwise area assertion. The ramp matches the constant and linear pieces through three derivatives, so the original maps have at least three continuous spatial derivatives, continuously in $h$. In particular both densities and lifts are continuous in spatial $C^2$, including the joints and the period cuts.

For the displacement, let $a=(\rho_0,|z_0|)$ and $b_*=(\rho_1,|z_1|)$ be the two unscaled marked orbit data. The [original directed orbit calculation](https://github.com/Rogerhu12/math-research-public/actions/runs/48579064953/job/149267454722) gives, with outward loosening,
$$
 \rho_0<1.095,\quad |z_0|<1.044,\quad
 \rho_1>1.445,\quad .531<|z_1|<.533,\quad
 |b_*-a|>.61961483 .
$$
Consequently $(b_*-a)\cdot b_*>1.445(.350)-.533(.513)>0$. For any scale at least one, $|\lambda b_*-a|\ge|b_*-a|$. R1607's full rigid four-point bound now applies to the new material maps and gives the claimed ratio.

## Optional metric matching at marked labels

The new pullback $H_h$ satisfies $\det_g H_h=1$ for $g=I_{F_0}$. At each of finitely many distinct marks choose a disjoint area coordinate disk for $g$ centered on it. In those coordinates let $B_h=(g^{-1}H_h)^{-1/2}$ at the mark. This positive $g$-self-adjoint map has determinant one; $\log B_h$ is traceless. The linear vector field $(\log B_h)x$ therefore has a quadratic Hamiltonian for the coordinate area. Multiply the Hamiltonian by a smooth cutoff equal to one near zero and supported inside the disk. Its time-one flow fixes the mark, preserves area and has derivative $B_h$ at the mark. These disjoint corrections start at the identity and depend continuously on $h$ in spatial $C^2$. Include the four witness labels and compose the material maps on the right with the corrections. Thus $H_h$ pulls back to $g$ at the marks while preserving the entire area form and the witness positions. This assertion has no implied uniform error bound between those marks.
