# A common metric anchored to a genuinely thick initial sphere with two varying saddle disks

**Status.** Proved. One closed geometric movie retains $D_0<9.97$, reach greater than $.998$, terminal material discrepancy above $2.04$ and terminal image discrepancy above $.24$. A single metric $g_0$ is its actual initial induced metric. The belt and two intrinsically fixed, extrinsically changing saddle disks have this metric throughout the movie. On exactly this $g_0$, smooth symmetric tensors $B_t$ extend all the genuine moving hard second forms, solve the complete Codazzi equations on the closed sphere, and equal the actual initial second fundamental form everywhere at $t=0$. They can additionally satisfy the initial total mean curvature and both shoulder integrals of the Gauss equation at every time. A marked shortcut in this near-convex initial metric excludes an isometric path to the prescribed terminal belt. The construction isolates what the Codazzi and integral equations can realize on a genuine initial sphere.

## Real positions through the entire interval

Use the original $d=6.54$ four-turn belt, its original material coordinates and the compact relative smoothing in [R1781](R1781-smooth-geometric-caps-and-two-rigid-curved-polar-disks-on-the-four-turn-belt.md). Use the smooth closed levels there just before the last optional bump on each plane disk. Through the entire time interval each has a horizontal material disk of radius $.0015$ at each pole with a larger planar neighborhood. The true belt also has a slightly larger open continuation. The quantitative diameter, tube and terminal width inequalities there are strict. The shallowest allowances used below can be chosen after fixing that one smoothing.

In horizontal coordinates on the upper disk take $\lambda>0$ and put
$$
 k=\lambda^2,\quad a=\lambda(1+t/2),\quad b=-k/a,\qquad
 I_c(x)=\int_0^x\sqrt{1-(k+c^2)v^2}\,dv .
$$
Replace $(x,y,H_t)$ by
$$
 \big(I_a(x),\,I_b(y),\,H_t+(ax^2+by^2)/2\big)
$$
where $x^2+y^2<(.0008)^2$. Interpolate the difference from the plane by a fixed smooth material cutoff before radius $.0010$ and use the reflected prescription on the other disk. Protect the physical radius $.0006$ and an open collar around it. For fixed radii every position difference tends to zero in spatial $C^2$ uniformly in time as $\lambda\to0$. Direct multiplication gives
$$
 g_D=dx^2+dy^2-k(x\,dx+y\,dy)^2
$$
independently of $a$. The center has the unique maximum $K=-k$ in this disk, since $K=-k/(1-kr^2)^2$. Its squared shape norm changes from $2\lambda^2$ to $(9/4+4/9)\lambda^2$. Hence the marked hard disk itself changes extrinsically. Its visible amplitude is small; the large displacement on the closed sphere comes from the original belt and global widths.

We also reserve finitely many disjoint tiny neighborhoods in the planar free ring between radii $.0010$ and $.0015$, and their lower counterparts. On two patches place a piece of a sphere of curvature $+\lambda^2$, and on one place a regular patch of a pseudosphere of curvature $-\lambda^2$ with nonconstant trace of its shape operator. A regular nonumbilic tractricoid patch away from the edge has two unequal principal curvatures with constant product and varying sum; equivalently use a local rotational metric $dv^2+e^{2v}dq^2$ with $0<e^v<1$ and its standard surface of revolution. Scaling by $1/\lambda$ gives the specified negative curvature. Rotate the tangent planes to horizontal at the centers and express these fixed patches as graphs. Their cutoffs to the surrounding original plane cost $O(\lambda)$ in spatial $C^2$ on the fixed disks. They serve as free regions in the tensor adjustment below.

In one more such patch insert a small graph jet making $dK$ and $d|dK|^2$ independent on an open subset. For example first give the graph horizontal tangent and nonzero equal principal curvatures at its center. The leading dependence of $\partial_iK$ on the third derivatives is the contraction of $f_{abi}$ with the invertible cofactor of the graph Hessian. Hence the two derivatives of $K$ can be prescribed. At the next order the analogous contraction of the fourth jet onto the symmetric Hessian of $K$ is onto, as is seen in orthonormal principal coordinates, or from surjectivity of the Laplacian from fourth to second homogeneous polynomials in two variables. Choose $dK\ne0$ and a Hessian taking its gradient to a direction transverse to $dK$. Cut off the cubic and quartic jets on a sufficiently small neighborhood; their arbitrarily small $C^2$ cost is compatible with the previously fixed quadratic jet. Keep this patch separate from the three others. The small graphs may be held fixed in the local planar charts during the original geometric movie.

All these are finite small perturbations of the actual closed levels. Their normal product through radius $.9985$ was a regular embedding uniformly in time with strict margins prior to the perturbation. Openness on the compact product and the original strict diameter and width margins give one positive choice of the parameters retaining reach greater than $.998$, initial diameter below $9.97$ and terminal full-Euclidean image discrepancy above $.24$. This uses the true whole normal product and both global widths. The original material belt witnesses give the terminal material discrepancy above $2.04$. Freeze the resulting genuine initial metric $g_0$ and its genuine global second form $B_0$. Up to here all whole geometric assertions concern these explicit perturbed positional surfaces.

## An exact extension anchored at the initial surface

The genuine hard second forms on the common open collars satisfy Codazzi for $g_0$. We can protect in addition the three constant-curvature patches at their initial second forms. In each free shoulder choose a connected open domain $\Omega$ with smooth compact boundary just inside the guaranteed collars and punctured around those three smaller protected patches. The separate curvature-invariant patch lies in $\Omega$. Any Killing field on $\Omega$ annihilates $K$ and $|dK|^2$, hence vanishes on a nonempty open set. A Killing field and its first derivative determine its continuation along curves by the Killing transport equations. Connectedness now implies that the field vanishes everywhere on $\Omega$.

Extend the hard difference from $B_0$ by fixed material cutoffs to a smooth tensor $D_t$ on the sphere. Make this difference zero on the three reserved patches. Its cofactor, taken in the linear two-dimensional sense $P(S)=(\operatorname{tr}_{g_0}S)g_0-S$, has divergence supported in fixed compact subsets of the two free domains. For the divergence of *all symmetric tensors*, the formal adjoint is the Killing operator, so there is no compatibility obstruction. Apply E. Delay's compactly supported equation, Theorem 5.1 and §9.3 of *Smooth compactly supported solutions of some underdetermined elliptic PDE, with gluing applications*, Comm. Partial Differential Equations 37 (2012), [author manuscript](https://arxiv.org/abs/1003.0535). The weighted inverse in §§3–5 is linear with fixed coefficients and has the stated regularity up to zero extension. Use it on each fixed domain with the sign canceling $\operatorname{div}P(D_t)$. The extended correction is smooth, vanishes to all orders at the boundary and depends smoothly on the actual time-smooth hard data, by the same linear estimates for every differentiated source. Its value at $t=0$ is zero.

Applying $P$ again gives a smooth Codazzi family on the whole sphere, equal to $B_0$ initially and on the reserved smaller constant-curvature patches, and equal to each true hard second form on an open neighborhood. This construction is on the actual $g_0$; no replacement width is needed. Reflection copies give the same conclusion on the lower side.

## The integral Gauss and mean balances can both be exact

On a constant curvature patch $K=c$ define
$$
 S_f=\nabla^2 f+cf\,g_0,\qquad f\in C^\infty_c(\text{patch}).
$$
Commutation of derivatives gives Codazzi. Compact support and the Bochner identity in dimension two give
$$
 \int\operatorname{tr} S_f=2c\int f,\qquad
 \int\det S_f=-\frac{c}{2}\int|df|^2+c^2\int f^2 .
$$
All integrals use $g_0$ and determinants are intrinsic. Indeed $2\det\nabla^2 f=(\Delta f)^2-|\nabla^2f|^2$ has integral $c\int|df|^2$. The mixed term in $\det S_f$ contributes $c\int f\Delta f$. For any Codazzi $B$, integrating once by parts also gives
$$
 \int\langle P(B),S_f\rangle=c\int f\operatorname{tr} B.
$$

Use the first positive patch with a function of nonzero integral to restore the desired initial trace integral, with one scalar multiple continuous and zero at the initial time. This may be done separately on the two sides, with any desired allocation of the change of trace on the hard belt. The second positive patch is spherical at baseline. Choose a compactly supported function $f_+$ there with zero integral and sufficiently large gradient-to-value norm that $d_+=\int\det S_{f_+}<0$. Smooth small dilations of a mean-zero test in an area coordinate chart supply this inequality. Its pairing with the fixed baseline vanishes since the spherical shape trace is constant. On the negative patch choose $f_-$ of zero integral but with $\int f_-\operatorname{tr} B_0\ne0$, possible because the actual trace there is nonconstant. Then $d_-=\int\det S_{f_-}>0$ and its pairing with the fixed baseline is nonzero.

The disjointly supported combination
$$
 C=S_{f_-}/\sqrt{d_-}+S_{f_+}/\sqrt{-d_+}
$$
has zero trace integral and zero determinant integral. Its mixed pairing with the already mean-corrected tensor $B_t$ is a single constant $\ell\ne0$ independent of time, since $B_t=B_0$ on both patches. Adding $\alpha C$ thus changes the integrated determinant by precisely $\alpha\ell$ without changing the trace integral. Choose $\alpha(t)$ to restore $\int_\mathrm{shoulder}\det B_t=\int_\mathrm{shoulder}K_{g_0}$ on that entire free shoulder. It vanishes initially since the genuine $B_0$ satisfies Gauss pointwise. Do this on both free shoulders. The hard parts already satisfy pointwise Gauss, giving the global determinant integral $4\pi$. The global initial mean-curvature integral, with $H=\operatorname{tr}B/2$, is also preserved.

The coefficients of these moment corrections may be large. The construction supplies no upper bound for the actual later form norm and no pointwise Gauss equality on the remaining annuli. The full closed geometric movie above is the initial reference and the source of its hard data. Only when the global pointwise equation has been solved and the resulting immersion tested could those later tensors certify the requested closed isometric movie.

## A marked finite distance excludes this nearly convex initial metric

Consider the two fixed belt labels $P_\pm=(X=d,3d;Y=w)$, $w=1.04$. Their initial positions are $(\pm x_*,0,z_*)$, with $x_*=A-.7w$ and $z_*=-Z+hw$. Here $h=\sqrt{.51}$ and the common upper tangent at those labels points upward and inward. The true outward unit normals are $(\pm h,0,.7)$ in their vertical plane. R1777 gives $h<.715$, $c>.819$, $S>1.039$, $m_0\le .0001$. Since $A=d/2-c h^2 S+h+\sqrt2 c h m_0$, it follows that $x_*<2.85$.

First take the unperturbed initial convex parallel body used in R1781. In the plane of these points and the vertical axis, its upper boundary between them is a concave graph over $[-x_*,x_*]$. Indeed the supporting normals at both endpoints have positive vertical component, and the plane contains interior points of the body. Its slopes are between the two endpoint supporting slopes $\pm h/.7$. Its length is consequently at most $2x_*\sqrt{1+(h/.7)^2}=2x_*/.7<8.15$. This argument works for any convex closed initial completion containing those actual positioned and oriented patches. In the present reference the convex graph lies on the real surface and furnishes an actual material path. The relative smoothing of R1781 converges in $C^1$ in radial coordinates and retains the two endpoints exactly; the subsequent graph modifications are small in $C^1$. In making the choices above keep the length of this one path below $8.4$.

The same two labels at the terminal belt have Euclidean distance $2(d/2+w)=8.62$. In any path with the same complete initial metric their distance cannot exceed the length of the fixed material path below $8.4$. This is independent of later disk positions, later symmetries and any terminal reach bound. In particular the Gauss equation cannot hold everywhere through the proposed full motion on this anchored metric with the prescribed hard continuation. An initial design for the original terminal belt must lengthen the actual intrinsic distance between these marks; altering the terminal cap alone cannot achieve it.
