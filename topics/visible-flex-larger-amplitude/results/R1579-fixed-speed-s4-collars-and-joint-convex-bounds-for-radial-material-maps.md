# R1579. Fixed-speed S4 collars and joint convex bounds for complete radial material maps

**Status: proved within the stated scope.**

Use the R1537 closed initial body at $h_0=3/16$, including its two sufficiently short signed and positive collars. On a nonzero interval $h_0\le h<h_0+\delta$, there is a strongly spatial-$C^2$ continuous movie of this very body that retains the original moving hard annulus, the adjacent prescribed outer germs and an entire rigid interior disk on each side. The only modified regions are two fixed material annuli in the positive collars. There every transverse material speed equals its exact initial value. Every Gram coefficient is unchanged outside those annuli. The movie has reach at least $.19>.1D_0$ on this interval. The mixed and angular coefficients on the annuli and the requested macroscopic material displacement remain open.

## One real positive collar and both boundary germs

R859 already proves the normalized-tangent endpoint correction and its three-dimensional positive derivative on its two-cap meridians. R1199 gives a different exact-speed moulding return. Here the R859 correction is applied to the actual R1537 positive sleeves, with the entire original inner disk kept rigid, and with a quantitative derivative bound from that sleeve. The joint radius and terminal-map tests below address the different initial body needed at macroscopic times.

On each side choose a compact product annulus of positive width strictly inside the smooth positive part of the true R1537 collar. Orient the cross coordinate $t$ from the interior disk at $t=0$ toward the prescribed moving hard part at $t=1$, and retain the material periodic coordinate $q$. This choice only rescales a regular Fermi coordinate. The initial map $X_0(t,q)$ on this annulus is smooth. Set $u=|\partial_tX_0|>0$ and $e_0=\partial_tX_0/u$. R1537 uses strictly positive intrinsic curvature on an open strip of this collar. Its shape operator is definite there. In particular, no regular transverse curve on an open subinterval of that strip has constant unit tangent, since its normal curvature is nonzero.

Leave the full interior disk, including an open inner germ, at its initial position. Leave the true moving hard film and its known isometric collar in place beyond an open outer germ. On that germ,
$$
 e_h^{\rm out}=\partial_tX_h^{\rm out}/u
$$
is already a unit vector because the original collar has the common metric. Choose a smooth cutoff $\zeta$ supported inside the region where this actual outer solution is defined, equal to one near $t=1$ and zero near $t=0$. Put $B_h=(1-\zeta)e_0+\zeta e_h^{\rm out}$ there, extending by $e_0$ wherever $\zeta=0$. Choose a nonnegative smooth $\chi$ supported away from both fixed germs, strictly positive on one common transverse open interval of definite shape.

For $c\in\mathbb R^3$ and parameters near $(q,h_0,0)$ set
$$
 E(t,q,h,c)=\frac{B_h(t,q)+\chi(t)c}{|B_h(t,q)+\chi(t)c|}
$$
and impose three scalar endpoint equations
$$
 \int_0^1u(t,q)E(t,q,h,c)\,dt
 =X_h^{\rm out}(1,q)-X_0(0,q).
$$
At $h_0$ the solution is $c=0$ and the raw tangent has norm one. The derivative of the left side with respect to $c$ at $h_0$ is
$$
 A(q)=\int_0^1 u\chi (I-e_0e_0^{\mathsf T})\,dt .
$$
For $a\ne0$, the quadratic form equals $\int u\chi |a\times e_0|^2\,dt$. If it vanished, the continuous unit tangent would be parallel to $a$ throughout the open positive interval. It would therefore be constant there. This contradicts definite shape. Thus $A(q)$ is positive definite at every $q$. Compactness of the material circle gives a uniform positive least eigenvalue. The smooth implicit function theorem, compactness and uniqueness in a common neighborhood give one smooth periodic $c(h,q)$ with $c(h_0,q)=0$ on a fixed positive time interval. The raw tangent stays uniformly away from zero.

There is also a quantitative lower bound specific to the true sleeve. Use physical Fermi arclength $s$. R1537 and R1568 give $K=.035$ and $|S|<C_*=4.60$ on a sufficiently thin positive portion. Thus the absolute normal curvature of each Fermi geodesic is at least $\kappa=.035/4.60$. Take a common physical subinterval of length $\ell$ on which $\chi\ge\chi_0>0$ and $C_*\ell\le1/2$. Its normal turns at angular speed at most $C_*$, so the component of the geodesic tangent derivative along its starting normal has constant sign and absolute value at least $\kappa/2$. Pair every point of the first quarter of this interval with the point $3\ell/4$ later. The paired unit tangents $e,f$ have $|e-f|\ge3\kappa\ell/8$ and $e\cdot f>0$. For a unit vector $a$,
$
 |a\times e|^2+|a\times f|^2\ \ge\ 1-e\cdot f=\tfrac12|e-f|^2 .
$
This follows from the largest eigenvalue $1+e\cdot f$ of $ee^{\mathsf T}+ff^{\mathsf T}$. Integration over the first quarter therefore yields
$
 \lambda_{\min}(A(q))\ge \frac{9}{512}\chi_0\kappa^2\ell^3
$
uniformly in the actual material label. The time of the continuation also depends on the higher derivatives and the prescribed boundary motion.

Define the actual positions by
$$
 Y_h(t,q)=X_0(0,q)+\int_0^t u(s,q) E(s,q,h,c(h,q))\,ds .
$$
The inner germ agrees identically with $X_0$. The endpoint equation and integration backward show that the whole outer germ agrees identically with $X_h^{\rm out}$. Consequently position and all available spatial derivatives agree on neighborhoods of both seams. In the annulus $|\partial_tY_h|^2=u^2$ exactly. Its induced mixed and angular coefficients come from differentiating the same position map. No auxiliary frame provides an independently selected reference metric.

Apply the construction to both collars, or carry it to the second collar by the true improper quarter and choose the conjugate rigid initial-disk placement when that ambient frame moves. At $h_0$ the result is exactly the original closed R1537 body. The changing annular maps and their endpoint germs are smooth in their product charts. The unchanged pieces retain the original spatial $C^2$ regularity and their given strong time dependence. Gluing on open neighborhoods gives strong $C^2$ continuity on the compact material surface. Only the smooth positive collar entered the endpoint calculation, so no third derivative across an earlier $C^2$ seam is required.

R1537 gives actual $D_0<1.818$, common-center outward support at least $.196$ and absolute principal curvatures at most $1/.196$ on this initial body. Strong $C^2$ continuity leaves support $>.19$ and all absolute principal curvatures $<1/.19$ on a possibly shorter common interval. The R1537 radial offset argument applies to the entire closed map. Its radial projection and all parallel offsets of signed distance less than $.19$ are local diffeomorphisms onto the sphere and hence degree-one coverings. The radial intersection increases strictly along the offsets, giving embedding and reach at least $.19$. The time interval has no asserted macroscopic length.

## A joint geometric feasibility test for a different initial cap

For a positive spherical radial graph $X(\omega)=\rho(\omega)\omega$, use an orthonormal frame of the round sphere, $v=\nabla\rho$ and $H=\nabla^2\rho$. Its exact first form, outward second form with the sphere-positive convention, and support are
$$
 G=\rho^2I+vv^{\mathsf T},\qquad
 II=\frac{\rho^2I+2vv^{\mathsf T}-\rho H}{\sqrt{\rho^2+|v|^2}},\qquad
 p=\frac{\rho^2}{\sqrt{\rho^2+|v|^2}} .
$$
Let $C>0$. If $\rho\ge2/C$ and
$$
 (\rho-C\rho^2)I\preceq H\preceq(\rho+C\rho^2)I ,
$$
then $-CG\preceq II\preceq CG$. Indeed, after dividing the numerator by $\rho$, replace the factor $\sqrt{1+|v|^2/\rho^2}$ on the right of the absolute curvature bound by its lower bound one. The remaining positive-semidefinite terms have coefficients $2/\rho+C$ on one side and $C-2/\rho$ on the other. This proves the test directly.

A more accurate convex test retains the slope. Fix reference values $s>0$, $v_*$, an allowed radius interval $\rho_-\le\rho\le\rho_+$ with $\rho_-\ge2/C$, and a permitted slope change $|v-v_*|\le e$. Set
$$
 d=\sqrt{1+\left(\frac{\max(0,|v_*|-e)}{\rho_+}\right)^2},\quad
 a=Cd-2/\rho_-,\quad b=Cd+2/\rho_+,\quad
 P=2s\rho-s^2,\quad M=v_*v^{\mathsf T}+vv_*^{\mathsf T}-v_*v_*^{\mathsf T}.
$$
Here $a,b\ge0$, $P\le\rho^2$, $M\preceq vv^{\mathsf T}$ and $d\le\sqrt{1+|v|^2/\rho^2}$. The two affine matrix constraints
$$
 (\rho-CdP)I-aM\preceq H\preceq(\rho+CdP)I+bM
$$
are sufficient for the exact principal-curvature bound $C$. On the lower side the exact condition is
$$
 H\succeq(\rho-Cd_{\rm true}\rho^2)I+(2/\rho-Cd_{\rm true})vv^{\mathsf T},
$$
where $d_{\rm true}=\sqrt{1+|v|^2/\rho^2}$. Its right side is bounded above by the displayed affine lower barrier. The corresponding exact upper barrier dominates the displayed affine upper one by the same order inequalities.

These constraints are simultaneous with the convex support condition $\|(\rho,v)\|\le P/r$ sufficient for $p\ge r$, and the actual diameter conditions $\|\rho_i\omega_i-\rho_j\omega_j\|\le D$ on all physical pairs, including fixed hard points. True boundary positions and first and second jets in the fixed direction chart are affine conditions on $\rho$. Finally, for any actual material path $\gamma$ in this fixed chart and any chosen unit vector field $T$ along its parameter, the affine condition
$$
 \int T\cdot\frac{d}{ds}\bigl(\rho(\gamma(s))\gamma(s)\bigr)\,ds\ \ge L
$$
implies its physical length is at least $L$. One may use the unit tangent of a previous physical body for $T$. Reflection of a cap and the addition of fixed hard segments preserve the affine dependence. These statements concern the specified paths. A lower bound for every continuous connecting path requires covering every such path or a separate global argument.

A single auxiliary map can test all continuous paths at once. For a prescribed hard time, let $W$ agree with its genuine hard position map and agree in value across the complete rim. On every free chart choose $W$ jointly with $\rho$. In the spherical orthonormal basis impose the affine block matrix inequality
$
 \begin{pmatrix}
  PI+M & (DW)^{\mathsf T}\\
  DW & I_3
 \end{pmatrix}\succeq0 .
$
Its Schur complement gives $(DW)^{\mathsf T}DW\preceq PI+M\preceq G$. Thus every initial material path has length at least the Euclidean distance of its two $W$ endpoints. For paths crossing the rim, continuity and the same differential bound on both sides give the length inequality by local Lipschitz continuity in a boundary chart. Equivalently one may approximate by paths transverse to the smooth seam. On the prescribed hard band $W$ is an actual isometry. In particular all hard-hard endpoint chords at this time pass, including pairs whose shortest paths visit both caps. An independent $W_h$ may be used at every selected time with the same initial $\rho$. Prescribed endpoint-turn lower bounds for individual pairs can similarly be enforced by scalar auxiliary functions with the required endpoint value difference. This is a convex sufficient test in the unknown initial radius and auxiliary maps. Its global use requires the matrix inequality throughout every chart. Numerical satisfaction at finitely many points only tests those points.

For an actual candidate movie there is a two-sided precision version. Prescribe fixed material direction maps $\omega_h$ and let the candidate positions be $F_h=\rho_h\omega_h$ on every free patch. In one material frame choose any fixed $J_h$ with $J_h^{\mathsf T}J_h=(d\omega_h)^{\mathsf T}d\omega_h$. Stack $\rho_hJ_h$ above the row $d\rho_h$ to form $L_h$. This gives the actual material Gram $G_h=L_h^{\mathsf T}L_h$. Choose fixed reference matrices $U_h$ and write $A_h=U_h^{\mathsf T}L_h+L_h^{\mathsf T}U_h-U_h^{\mathsf T}U_h$. For $0<\eta<1$ the two affine matrix conditions
$
 \begin{pmatrix}(1+\eta)A_0&L_h^{\mathsf T}\\L_h&I\end{pmatrix}\succeq0,\qquad
 \begin{pmatrix}A_h&\sqrt{1-\eta}\,L_0^{\mathsf T}\\\sqrt{1-\eta}\,L_0&I\end{pmatrix}\succeq0
$
imply $(1-\eta)G_0\preceq G_h\preceq(1+\eta)G_0$. Indeed $G_h-A_h=(L_h-U_h)^{\mathsf T}(L_h-U_h)\succeq0$ and the two Schur complements give both inequalities. The subscript zero denotes the initial time. In a $G_0$-orthonormal basis each of the three symmetric coefficient errors has absolute value at most $\eta$. The same closed candidate must still satisfy the actual seam jets, smooth material dependence, shape bounds, cover and endpoint requirements. Fixed charts need not contain any particular solution. At $\eta=0$ both inequalities force the reference errors themselves to vanish. Tightening this sufficient test does not prove fixed-input convergence.

The accompanying records distinguish the original section-angle bodies from the later finite-time shooting on the frozen R1575 diagonal body. They give separate endpoint, radial, mixed and angular errors. The positive-collar theorem uses the actual smooth R1537 input and the implicit function theorem, independently of every finite solver return.
