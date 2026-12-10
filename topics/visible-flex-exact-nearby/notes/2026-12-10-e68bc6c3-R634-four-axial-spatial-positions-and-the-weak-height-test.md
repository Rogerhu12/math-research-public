# Four spatial points and principal directions of the same closed-angle body

Use the closed spatial annulus and its fixed origin on the intersection of the two symmetry planes from the [middle closure](../results/R634-closing-the-spatial-period-on-the-physical-two-turn-annulus.md). Put $\ell=\pi/3$. At the two material angles $j=0,\ell$, write $U_j,V_j,N_j$ for the orthonormal meridian, angular tangent and positive angular-shape normal. Choose one oriented spatial axis
$$a=(V_0\times V_\ell)/(\sqrt3/2),\qquad b_j=a\times V_j .$$
The two vectors $V_j$ are constant along their respective radial meridians, since $P=0$ there. The two symmetry planes intersect at angle $\pi/3$ modulo supplement, so $a$ is an exact common unit axis, on both wings and at the middle. Use increasing material time for $U$. The outward meridional direction of the northern receiver is $-U$.

**Reduction to measured signed data.** At a reflection point $c=P=z_2=0$. With $k=u'\ge0$ on the negative band, $S=-kd$. Along the fixed material angle $U'=SN$, $N'=-SU$. Thus
$$
 (U(t),N(t))=(U_m\cos\varphi+N_m\sin\varphi,-U_m\sin\varphi+N_m\cos\varphi),
 \qquad \varphi=-\int_m^t kd .
$$
The original closed-angle speed comparison relative to the bare scalar on this same metric gives $|k(d-d_*)|\le\sqrt k\,E$. This remains valid at both true turns and uses no lower bound on the speed separation. In particular each physical foot has
$$X=z_1 U-\sqrt W N,\quad H=a\cdot X,\quad R=b_j\cdot X.$$
The meridional tangent and normal projections onto $a$ give the inclinations of the two principal directions in the symmetry plane. The angular principal direction is $V_j$. The signed tuple $(H,R,a\cdot U,a\cdot N)$ uses the same center throughout; translating or rotating the two ends independently would lose the placement information.

The [four-point reader](r508_physical_material_integral/r634_axial_spatial_placement.py) takes the preserved original scalar and the separate true metric clock, and the full two-leg speed and support estimates in [the recent bare comparison](2026-12-10-e68bc6c3-R634-a-bare-reference-comparison-for-the-closed-physical-middle.md). It does not solve new field equations. Evaluate the two exact reflection cosines and their second derivatives on all old time cells, correcting the radius and drift to the same current metric. Integrate the whole-cell outward enclosures of $-k d_*$ after adding the measured $4E$; $\sqrt k<4$ throughout. Endpoint boxes of radius $2.1\,10^{-12}$ enclose both true latitudes, and the first derivatives and support use the full measured $Z$ at these boxes. The middle frame at zero is chosen to be the standard Cartesian basis. On the half-sector integrate its full angular connection with axial $(Q,-P,u)$. The true initial $Q,P$ are enclosed by the bare expressions $-w(C_*,M_*)/\sqrt{W_*}$ after adding $10^{-6}$ to each component. Indeed $|\Delta C|<8\,10^{-9}$, $|\Delta M|<6\,10^{-9}$ and $|\Delta W|<2.5\,10^{-8}$ with $W_*>.629$, while closure changes both $Q,P$ by at most $10^{-8}$. In the balanced angle $y$ divide all three entries by $dy/d\theta>0$. The whole arcs use the original cosine and sine interval recurrence. On each arc the directed generator integral differs pointwise from its constant skew center by its vector radius. Real orthogonality gives this integrated radius as an operator error. For center norm $b<.01$ its quadratic exponential costs at most $b^3/[6(1-b)]$ in operator norm; for the matrix product add $2\,10^{-13}$ per step while the propagated error stays below .2. The bound covers the three products and sums per matrix entry at norm below 1.2. The reader propagates the product error before forming the exact axis from the two angular tangents. All small-dimensional interval sine and cosine evaluations at the ends use degree 64 with tail less than $10^{-30}$ for phases of magnitude below eight.

**Weak phase discrepancy controls spatial displacement.** On a strictly positive receiving latitude in each of the two small collars take the actual whole-spectrum disks, and let $\mathcal P$ be the incoming-weight observation in [the signed two-receiver test](../results/R634-one-signed-linear-boundary-test-for-both-complete-positive-receivers.md). At either latitude let $M^2=\langle\|S_{\rm disk}-S_{\rm body}\|_{\rm F}^2\rangle$ and let $A=w\ell$. Then $\sum M^2\le80\mathcal P$. Place the disk and body frames and points together at the first reflection point, only for computing invariant differences. For $0\le t\le\ell$, the orthogonal propagator difference is at most $w\int_0^t\|\Delta S\|_{\rm F}d\theta$ because their angular connection differs by $(w\Delta C,-w\Delta B,0)$. Reflection and rotation give $\int_0^\ell \|\Delta S\|^2=\ell M^2$. The two terminal frame and chord differences therefore cost $AM$ and $A^2 M/\sqrt3$, respectively, the latter by integrating $(\ell-\theta)\|\Delta S\|$. In particular $|\Delta a|\le 2AM/\sqrt3$.

Write $D=X_\ell-X_0$. The intrinsic placement observables with respect to each surface's true axis are
$$ R_0=-D\cdot V_\ell/(\sqrt3/2),\qquad R_\ell=-D\cdot V_0/(\sqrt3/2),\qquad H_\ell-H_0=D\cdot a .$$
Indeed the nearest point of the axis to $X_0$ in its reflection plane is $X_0+(D\cdot V_\ell)b_0/(\sqrt3/2)$. The second radius identity follows from $b_\ell=((V_0\cdot V_\ell)V_\ell-V_0)/(\sqrt3/2)$. Since $|D|\le A$, the actual two disk/body discrepancies satisfy
$$
 |\Delta R_0|\le {2\over\sqrt3}(1+1/\sqrt3)A^2M,\quad
 |\Delta R_\ell|\le {2\over3}A^2M,\quad
 |\Delta(H_\ell-H_0)|\le\sqrt3 A^2 M .
$$
For $U_j$ or $N_j$ the difference of the signed projection onto its own axis is at most $(1+2/\sqrt3)AM$. Thus a weak measurement on either disk supplies spatial position and inclination errors after a single axial height alignment, and observed discrepancies conversely give lower bounds on its contribution to $\mathcal P$. The four computed body points are on the true turning circles. By continuity, their intervals enlarged by any fixed positive amount hold for the corresponding points on sufficiently close positive receiving latitudes. The formulas with $M$ apply to the body and disk on the **same** strictly positive latitude. Its phase discrepancy is still a separate disk observable.

## Values on the two real turning circles and meridional reception

Here are outward enclosures from the four-point reader. The common oriented axis has Cartesian coordinates in $(.94059,.96966)\times[-10^{-12},10^{-12}]\times(.28220,.31127)$. The table uses increasing material time for $U$ on both sides. The upper endpoint $1$ in one entry also uses $|a\cdot U|\le1$.

| End and angle | $a\cdot X$ | $(a\times V_j)\cdot X$ | $a\cdot U$ | $a\cdot N$ |
|---|---:|---:|---:|---:|
| South $0$ | $[-1.18440,-1.11487]$ | $[-1.09601,-1.02759]$ | $[.95901,.99145]$ | $[.20472,.23907]$ |
| South $\ell$ | $[-1.19712,-1.01629]$ | $[-1.07442,-.81179]$ | $[.94432,1]$ | $[-.16049,-.07327]$ |
| North $0$ | $[.63766,.71664]$ | $[-1.66591,-1.58730]$ | $[.93055,.96092]$ | $[.30983,.34101]$ |
| North $\ell$ | $[.60866,.74686]$ | $[-1.67976,-1.43545]$ | $[.85657,.92160]$ | $[.42602,.49014]$ |

The two sets of marked points have an axial separation greater than $1.62495$. The measured support and phase use the fixed closed annulus throughout. The [workflow run 48643844458, job 149500402538](https://github.com/Rogerhu12/math-research-public/actions/runs/48643844458/job/149500402538) used CPython 3.12.16 with NumPy 2.3.5. Its artifact 16454306833 contains `axial.json`, SHA-256 `ba30a486e05db54fef0c64eb1f0f6807abdf38bf400a8ddf8cfbdbed65971f3c`, produced by running the linked four-point reader on the three inputs selected by its workflow. The clock is the 3,483-row member of the separate original clock archive 16237197415.

There is a direct test of the inclinations required from a regular receiver. Set $\sigma_S=1,\ \sigma_N=-1$ and $z_j=a\cdot N_j+i\sigma_e a\cdot U_j$. These numbers have modulus one, since $a\perp V_j$. Write $z_\ell\overline{z_0}=e^{i\delta_e}$. The displayed positive meridian projections choose the signed branches on both ends. On the true circles,
$$
 .279<\delta_S<.403,\qquad .092<\delta_N<.198 .
$$
For example the southern endpoints are enclosed by subtracting $\arccos(a\cdot N_0)$ from $\arccos(a\cdot N_\ell)$, and the northern endpoints by reversing that difference. The bounds persist on sufficiently close strictly positive receiving cuts.

For a complete symmetric receiving disk let $r$ increase from the pole to the selected rim $R_e$. Its two reflection meridians are geodesics with zero mixed second form. Their angular tangent is spatially constant, and $U_r'=A_c N,\ N_r'=-A_c U$ in arclength, with $A_c=II_c(\partial_r,\partial_r)$. The polar normal at the center is $\epsilon a_c$ for one sign common to both meridians. Thus $z^c_j(R_e)=\epsilon\exp(i\int_0^{R_e}A_c(r,j)\,dr)$, where the imaginary component uses the actual outward meridian. In particular
$$
 z^c_\ell\overline{z^c_0}=
 \exp\left(i\int_0^{R_e}[A_c(r,\ell)-A_c(r,0)]\,dr\right).
$$
This measures a principal-direction discrepancy on the original body and either complete receiver with two real line integrals. Independent axis translations and the choice of the polar normal sign cancel. At the initial reflection point align the two frames as above. Orthogonal projection of $F_j^\top a$ onto its two indicated coordinates bounds $|z_j^c-z_j|$ by $|\Delta a|+\|\Delta F_j\|$. At the initial point $\Delta F_0=0$, and at the terminal point $\|\Delta F_\ell\|\le AM$. Therefore on each common positive cut,
$$
 \left|\exp\left(i\int_0^{R_e}(A_c(r,\ell)-A_c(r,0))\,dr\right)
                   -e^{i\delta_e}\right|
 \le (1+4/\sqrt3) A M .
$$
This gives a lower bound on the full weak test from an observed inclination discrepancy. For instance, for the rotational receivers the integral is exactly zero. Using $w<1.727$, $\ell=\pi/3$ and the strict angles above gives $M_S>.046$, $M_N>.015$, hence $\mathcal P>.00002926$ for that particular pair. The pointwise relative modulus for a rotational receiver is zero, so the original inequality for $d\le d_b$ applies. The true prescribed-spectrum disks instead have their own radial curvature integrals. Complete matching requires these to take the measured angles modulo $2\pi$ and also requires the full phase agreement between the marked meridians.
