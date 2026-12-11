# R1982. Signed six-component return from the true waist to both complete caps

**Proved on the actual R1808 metric.** One may impose the full position and orthonormal frame of the R1878 disk up to a single rigid motion at the terminal meridian cut by six **signed** integral conditions per angle. For a Codazzi input these involve only its scalar Gauss defect and the developed world point and normal. The controls for all six end conditions have a uniformly bounded right inverse on a fixed positive collar supplied by [R1970](R1970-uniform-analytic-continuation-of-the-actual-thick-disks.md). The latter inverse uses unrestricted normal rotation rates on that collar. It need not preserve Codazzi. It preserves the radial metric exactly, fixes the full end germs, and is regular also on the two mirror meridians.

In comparison with the two-ended reconstruction of R1313, the metric need not be rotational and no position interpolation is used. All the estimates below are for the actual spatial field made by a single development. The size of the permitted terminal mismatch is local. No smallness is asserted for an arbitrary R1824 glued tensor.

## Radial evolution and the signed residual

Let $x$ increase from the waist towards the northern cap, $q$ the original material label. Work between fixed cuts $x_0,x_1$ inside actual end germs. Write $v=\sqrt{g_{qq}}$, $a=g_{xq}/v$, $h=\sqrt{g_{xx}-a^2}$ and use the oriented orthonormal frame $(T,D)$ corresponding to $u_q=(v,0,0)^T$ and $u_x=(a,h,0)^T$. The intrinsic angle form is $\nabla_iT=\omega_i D$. For any symmetric trial shape $S$ (outward $dn$ convention) let $s_{ij}$ denote the $j$-th orthonormal component of $S(\partial_i)$ for $i=x,q$, $j=1,2$. Put
$$
 U_i=\begin{pmatrix}0&-\omega_i&s_{i1}\\
 \omega_i&0&s_{i2}\\-s_{i1}&-s_{i2}&0\end{pmatrix}.
$$
The torsion identity $(u_x)_q+U_q u_x=(u_q)_x+U_xu_q$ holds by symmetry and the intrinsic connection. Start with the true oriented frame and position at $x_0$, using the true shape germ there, and solve, separately at each $q$,
$$
             A_x=A U_x,\qquad P_x=A u_x .
$$
Here and below $A$ has world vectors as columns. These fields are periodic by uniqueness and $|P_x|^2=g_{xx}$ even for inaccurate trial shapes. Take smooth inputs on the shoulder with continuous parameter dependence in the spatial norms used. Write $[w]_\times z=w\times z$ and set
$$
 [w]_\times=(A_q-AU_q)A^T,\quad \Delta=P_q-Au_q,\quad
 [f]_\times=A(\partial_q U_x-\partial_x U_q+[U_q,U_x])A^T.
$$
Differentiation and the torsion identity give
$$
 w_x=f,\qquad \Delta_x=w\times P_x,\qquad w(x_0)=\Delta(x_0)=0.
$$
Consequently the two signed primitive fields
$$
 w(x)=\int_{x_0}^x f(s)\,ds,\qquad
 z(x)=\int_{x_0}^x P(s)\times f(s)\,ds
$$
give the **exact** angular error
$$
 \Delta=w\times P+z
       =\int_{x_0}^x f(s)\times(P(x)-P(s))\,ds .                  \tag{1}
$$
For Codazzi $S$, the only nonzero skew entry pair in the curvature matrix is the tangent rotation. The $(2,1)$ entry before conjugation is $hv(\det S-K)$, since $d\omega(\partial_x,\partial_q)=hvK$ and the shape commutator contributes $hv\det S$. Thus $f=hv(\det S-K)A e_3$. R1824 gives such inputs with the current exact end germs by using R1970 in the same cutoff construction. It can be arranged to give the actual physical shapes at the two end times. Nothing here requires dividing by a coordinate normal curvature on the mixed region.

## Exact matching and metric errors

Assume the trial shape agrees with the cap shape on a terminal strip. Let $A_c,P_c$ be its true frame and position there. Define at $x_1$
$$
        Q=A A_c^T,\qquad b=P-QP_c .
$$
Directly,
$$
                   Q_q=[w]_\times Q,\qquad b_q=w\times b+z.       \tag{2}
$$
Indeed the $U_q$ terms cancel and the second equality uses (1). These relative data are constant in $x$ on the terminal strip by the radial equations. Therefore one common rigid placement of the whole cap agrees with the entire developed end germ if and only if
$$
                     w(x_1,q)=z(x_1,q)=0\quad\text{for all }q.    \tag{3}
$$
The rigid placement can be read off at one angle. These six conditions require no prescribed pole height. Changing world origin translates the moment by a cross product with $w$ and leaves the simultaneous zero set unchanged. Without exact zeros, integration along the shorter angle arc in (2) bounds $\|Q-Q(0)\|\le\pi\|w\|_\infty$ and $|b-b(0)|\le\pi(\|z\|_\infty+\|w\|_\infty |b(0)|)$ at the terminal cut, using the skew homogeneous propagator for $b-b(0)$.

The actual nonradial metric errors are
$$
               g^{P}_{xq}-g_{xq}=P_x\cdot\Delta,\qquad
               g^{P}_{qq}-g_{qq}=2A u_q\cdot\Delta+|\Delta|^2.     \tag{4}
$$
Only tangential components enter at first order. Even a largely normal signed integral should therefore be tested as a vector before taking absolute bounds. For computing the actual second jet, relative to the formal vectors $A((u_j)_i+U_i u_j)$ the errors in $xx,xq,qq$ respectively are
$$
              0,\qquad w\times P_x,\qquad w\times Au_q+\Delta_q.
$$
Together these determine the actual first and second forms wherever the calculated position is immersed. A curvature bound on the trial shape is not a substitute for this check.

## Six controls supported strictly inside the positive collar

Use two cuts strictly within the additional thickness interval of R1970 and a smooth nonnegative bump $\chi$ supported between them and positive on an interval. Before and after this interval use the cap rates. The radial equation through the interval is an ordinary equation on proper Euclidean motions. Consider first the exact cap trajectory there in any fixed reference pose. Vary only the two components $s_{x1},s_{x2}$, which can be varied independently since $h>0$ and a symmetric form can have arbitrary values on a nonzero vector. Equivalently vary the axial vector of $U_x$ by $(\xi_1,\xi_2,0)$.

Write the spatial infinitesimal motion as $\delta A=[y]_\times A$, $\delta P=y\times P+c$. With fixed entrance, differentiation gives
$$
    y_x=A(\xi_1,\xi_2,0)^T,\qquad c_x=P\times y_x .
$$
The endpoint derivative has columns integrated against the controls,
$$
        L(x)=\begin{pmatrix}T&D\\P\times T&P\times D\end{pmatrix},
        \qquad T=Ae_1,\quad D=Ae_2 .
$$
The matrix $M=\int\chi LL^T dx$ is positive definite. Indeed an annihilator $(u,v_0)$ would make $u+v_0\times P$ normal to the tangent plane everywhere on the positive bump. Write this vector as $\alpha N$. Differentiate in $x$ and dot with $P_x$. The left side vanishes and the right is $\alpha\,S(\partial_x,\partial_x)$ in form notation. This coefficient is strictly positive on the actual extended cap. Thus $u+v_0\times P=0$ on an interval. A nonzero Euclidean infinitesimal motion can vanish only on a line or the empty set, whereas the curve cannot be straight by the same nonzero normal curvature. Hence $u=v_0=0$. In particular planar mirror meridians have full rank too.

For $\lambda\in\mathbb R^6$ take the two rates $\xi=\chi L^T M^{-1}\lambda$ using the unperturbed trajectory. The spatial endpoint differential is exactly the identity. The inverse function theorem in an ordinary rigid-motion chart gives exact terminal steering for all sufficiently small pose errors. All these formulas are smooth and periodic in the angle. The original compact time and angle set gives a uniform lower eigenvalue, a uniform inverse radius and a unique small branch, hence continuous dependence in time. Uniform $C^j$ bounds of the relevant reference trajectories and targets give $C^j$ dependence by differentiation of the pointwise inverse. The same argument applies on a sufficiently small analytic trace neighborhood by R1970. Using a normalized reference pose avoids any conditioning issue from arbitrary world translations.

More explicitly, for a trial field agreeing in rates with the cap on this collar, use at each angle its own incoming rigid pose as reference coordinates. The outgoing target is the cap in the one fixed pose from angle zero. The bounds after (3) imply that sufficiently small signed terminal moments give targets in the inverse neighborhood, for bounded reference placements. The controls can be extended to a symmetric shape correction, keeping for example the component on the unit line perpendicular to $\partial_x$ unchanged. They vanish in neighborhoods of both cuts. The exact return preserves the end strip and the radius row, with no position blending. At exact data the correction vanishes. In particular exact endpoint spheres are unchanged. Developing the south by the material half-turn and central inversion gives the full closed map when using the true R1820 waist germ.

For perturbed controls one must use the full expression for $f$ in (1), including the two Codazzi errors. If a sequence of smooth trial fields with the same fixed metric and end germs tends to zero in the curvature residual with sufficiently many angular derivatives, under uniform bounds for the fields and their needed derivatives, the return correction tends to zero as well. For example uniform $C^3$ bounds for $U_i$, and convergence of the matrix curvature defect to zero with two angular derivatives, give $C^2$ convergence to zero of the terminal moment errors in $q$ and of the control correction. The angular defect after correction tends to zero in $C^1$ by the displayed equations. Equations (4) then give uniform first-form convergence, and the second jet errors tend to zero. This conditional transfer does not produce such a sequence or verify the whole-surface tube.
