# R2329. Whole-time exact material disks at any finite set on the thick R2151 sphere

**Proved.** Prescribe any finite set of distinct material labels on the R2151 sphere, including all the R2179 contact labels if desired. There is a single continuous spatial-$C^2$ movie with the original initial map, metric $g_*$ and whole time interval, for which the entire tensor is exactly $g_*$ on a fixed open disk about each prescribed label for every time. The movie has global relative spectral error below $.39$ ppm, reach above $.330799$, material displacement above $.6636535$ and image separation above $.0653535$. The disk radii can depend on the finite set. No bound toward zero on the complement follows.

Write $P_t$ for R2151. R2150 gives error at most $.38$ ppm, R2245 gives both principal curvatures below $K_0=3.0229$ in absolute value and reach at least $r=.3308$. In particular $rK_0<1$. Take disjoint regular material charts around the prescribed points. In each, center the chart at zero and choose the two coordinate vectors orthonormal for $g_*(0)$. The argument applies also at a pole or seam by using a regular chart there. All choices of radii below are uniform in $t$ by compactness in spatial $C^2$.

**Normalize one tangent plane without changing the physical image.** Let $A_t=DP_t(0)$ and $B_t=(A_t^TA_t)^{-1/2}$. Fix a smooth function $h$ taking values in $[0,1]$, zero on $(-\infty,0]$ and one on $[1,\infty)$. Set
$$
\chi(u)=h(\log(R/|u|)/L),\qquad
\phi_t(u)=u+\chi(u)(B_t-I)u .
$$
Extend the cutoff by one near zero, and the map by the identity off the coordinate disk. We have $|u||D\chi|+|u|^2|D^2\chi|\le C/L$ for $L\ge1$. The derivative of $\phi_t$ equals $I+\chi(B_t-I)$ up to $C\|B_t-I\|/L$. The original ppm bound makes $\|B_t-I\|<10^{-6}$; hence for large $L$ this is a diffeomorphism (in the chart it is identity plus a globally Lipschitz perturbation of norm below one). Write $Y_t=P_t\circ\phi_t$. At zero $DY_t^TDY_t=I$. The positive square-root formula is continuous throughout time, including repeated eigenvalues, and $\phi_0$ is the identity.

At the center, for any $s\in[0,1]$ the squared singular values of $A_t(I+s(B_t-I))$ are $((1-s)\sqrt\lambda+s)^2$ for eigenvalues $\lambda$ of $A_t^TA_t$. Each lies between $1$ and $\lambda$. Increasing $L$ makes the extra derivative term uniformly small. Shrinking $R$ then makes $DP_t(\phi_t(u))$ uniformly close to $A_t$ and $g_*(u)$ close to $I$. Consequently the full $Y$ metric error can be held below $.385$ ppm. Its positions can be arbitrarily close to those of $P$, and every spatial image and its full reach and curvature agree with $P$'s.

**Install a genuine copy of the initial disk.** Let $Q_t\in SO(3)$ send the two ordered orthonormal columns of $DP_0(0)$ and their cross product to the corresponding columns of $DY_t(0)$ and their cross product. This gives a continuous rotation even when the tangent plane turns through a large angle. Put
$$
X_t(u)=Y_t(0)+Q_t(P_0(u)-P_0(0)),\qquad W_t=X_t-Y_t .
$$
At the center $W_t=DW_t=0$ and $X_t$ induces exactly $g_*$ on its entire chart. For fixed normalized $Y$ there is a finite uniform $M$ such that $|W_t(u)|\le M|u|^2$ and $|DW_t(u)|\le M|u|$. Use a new cutoff of the above form with radius $a$ and logarithmic width $b$. Put $Z_t=Y_t+\chi_{a,b}W_t$ in the chart. It equals the rigid copy on $|u|<a e^{-b}$ for every time. Its $C^1$ distance from $Y$ tends to zero with $a$, uniformly for $b\ge1$. Its second derivative is
$$
D^2Z_t=(1-\chi_{a,b})D^2Y_t+\chi_{a,b}D^2X_t+E_t,
\qquad \|E_t\|\le C'M/b .
$$
Indeed the two mixed terms contain $D\chi\,DW$, and the last contains $W D^2\chi$. This estimate is the reason for a logarithmic annulus.

At zero the unblended maps have the same oriented normal, first derivative and metric $I$. For every Euclidean unit coordinate vector $v$, the normal component of either center Hessian on $(v,v)$ has absolute value at most $K_0$. The same bound holds for every convex combination. Uniform continuity of both Hessians, convergence of $DZ_t$ on the shrinking disk to the common center derivative and the displayed estimate give
$$
\sup_{t,i}|\kappa_i(Z_t)|\le K_0+o_{a\to0}(1)+O(M/b).
$$
This follows directly by dividing the normal component of the Hessian by $|DZ_t v|^2$, whose uniform limit at the center is one. Fix $K$ strictly between $K_0$ and $1/r$. Choose $b$ large and then $a$ small so that the curvature bound is below $K$. With finitely many disjoint charts these choices hold simultaneously. The resulting spatial-$C^2$ movie depends continuously on time because the cutoffs are fixed. At zero time $Q_0=I$, $X_0=Y_0=P_0$, and all modifications vanish.

Shrink $a$ further to secure the global $.39$ ppm bound and a length factor $b_1\ge1$ from $Y_t$ to $Z_t$ with $b_1 rK<1$, by uniform $C^1$ closeness. Take both position costs together below $10^{-6}$. R2194, applied to the parametrized embedding $Y_t$, gives embedding and reach at least $r-\sup|Z_t-Y_t|>.330799$. R2151's two displacement witnesses lose less than $10^{-6}$ because the initial map is unchanged. Each chosen disk has positive radius independent of time. This construction makes each prescribed entire patch exact by changing the physical image in its transition region. R2129 instead gives strict descent of the global maximum on R2118. Neither assertion supplies uniform all-material convergence for a sequence of growing finite sets.

[Original geometry](R2151-geometry-transfer-to-the-fixed-fine-sphere-from-position-and-normal-cones.md) · [Global original metric](R2150-uniform-gram-control-on-the-fine-physical-sphere.md) · [Original curvature and reach](R2245-full-time-curvature-and-reach-of-the-fixed-fine-sphere.md) · [Short-chord reach transfer](R2194-reach-transfer-from-length-distortion-and-a-short-chord-test.md) · [Finite contact obstruction](R2179-three-certified-material-contacts-bound-every-convex-fourth-level-correction-from-below.md) · [R2129](R2129-strict-descent-of-the-full-spectral-maximum-on-the-fixed-sphere.md).
