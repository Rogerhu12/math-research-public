# A complete b02 strong family with the exact opposite-slope R329 disks

Session Astra-visible-flex-3f95e8ce-20261129. Use the actual input of run 46337706569/job 141581772703, on fixed bridge metric `2d9f9774`, with fine position `b02ccbaa`, chart `758295b6`, exact nesting ancestor `282bafa5` and true disk port `f674e6be`. Mount the unchanged R327 rigid arms of lengths $.86,.76$. Replace the two physical M15 disks by the exact opposite-slope surfaces of revolution of their **same** prescribed R329 disk metric. The following ambient deformation changes the actual bridges and makes both joins exactly $C^2$.

The resulting connected closed family has full-time reach at least $.105$, initial diameter below $3.490802$, held ratio above $.22154$, Euclidean quotient ratio above $.05038$ and fixed grip diameter ratio above $.35593$. Its normalized bridge Gram error lies strictly between $.000313$ and $.005895$. The exact round disk contributes zero disk metric error. This construction proves full strong geometry for a different position with exact disks. Its metric lower bound exceeds the requested tolerance. Its changes are different from the material-$t$ Hermite trial in the concurrent round-cuff optimization.

## True rim data and a common ambient correction

Use the upper true disk radial coordinate $r$, increasing outward; $r_0=27/40$. Let $p_i(u)$ be the original R330/R332 physical three-vector at the rim, differentiated $i=0,1,2$ times in $r$, with registered height $31/20$. Let $q_i(u)$ be the corresponding three-vectors for the exact round disk. They have horizontal parts $r_0e(u),e(u),0$ for $e(u)=(\cos u,\sin u)$. Their vertical parts are $31/20,-w,17w/r_0$ with $w=(55/10^6)(1/(2r_0))^{17}$. Put $d_i=q_i-p_i$. All these data are the actual material jets at rational native radius $27/20$. The shift from original printed mean height $.85$ to $1.55$ cancels in $d_0$.

For $|v|\le.02$, use the horizontal chart
$$
 \Psi(v,u)=p_{0,xy}(u)+v p_{1,xy}(u)+\tfrac12v^2p_{2,xy}(u).
$$
The comparison map $\Psi_0=(r_0+v)e(u)$ is nonsingular. On $|\Delta u|\le\pi$, its chord controls the flat parameter distance from below with factor $\min(1,2(.655)/\pi)>.416$. This follows by squaring the chord and using $\sin(|\Delta u|/2)\ge|\Delta u|/\pi$. The actual source and directed R330 residual imply $|\partial_u^j(p_{i,xy}-q_{i,xy})|<2\,10^{-12}$ for $0\le i,j\le2$. Thus $\|D(\Psi-\Psi_0)\|<5\,10^{-12}$ along every straight parameter lift. In particular $\Psi$ is globally one-to-one on the annulus. The pointwise least singular value of $D\Psi_0$ is at least $.655$, and $\|D^2\Psi_0\|\le2+.695$. The inverse satisfies $\|D\Psi^{-1}\|<1.53$ and $\|D^2\Psi^{-1}\|<1.53^3(2.70)<9.7$.

Let $S(x)=10x^3-15x^4+6x^5$ on $[0,1]$, extended by constants. Set $k(v)=1-S((|v|-.01)/.01)$ and $a(z)=S((z-1.30)/.15)$. For a point with horizontal coordinates $\Psi(v,u)$ define
$$
 J(x,y,z)=a(z)k(v)\bigl(d_0(u)+v d_1(u)+\tfrac12v^2d_2(u)\bigr).
$$
Use zero off this chart and use the reflected copy on the lower half-space. The two axial supports are disjoint. The constant region about $v=0$ removes the absolute-value corner, and the zero two-jets at the edges give a global $C^2$ vector field. For each moving half rotate the entire definition with its registered phase. All derivative bounds are rotation-invariant; the central belt, shoulders and arms remain in the zero-displacement region.

Along the original true seam, $v=0$ and $a=k=1$. The old physical horizontal projection and $\Psi$ agree in value and in both radial derivatives at every $u$. Consequently the inverse projection has the identity two-jet in the $(r-r_0,u)$ coordinates there. Composing with $J$ adds exactly $d_0,d_1,d_2$, together with their required material-angle derivatives. This proves the full material two-jet equality with the exact new cap, including the reversal of radial orientation on the bridge. The cap itself is the complete previously specified R329 rotational disk, including the infinite packet region and its flat center.

## Uniform perturbation and complete geometry

The original b02 stdout contains all 54 binary64 physical port coefficients, the four disk tensor digests and directed true-minus-printed Cartesian angular-jet errors below $10^{-14}$. For a cylindrical angular mode $3m$, multiplication by the revolving horizontal frame contributes at most $(3m+1)^j$ to the norm of its $j$th Cartesian angular derivative; a vertical mode contributes $(3m)^j$. Summing the exact coefficients and the R330 error gives these upper bounds for $|\partial_u^j d_i|$:

| $i$ | $j=0$ | $j=1$ | $j=2$ |
|---|---:|---:|---:|
| 0 | $5.0\,10^{-10}$ | $1.5\,10^{-9}$ | $4.5\,10^{-9}$ |
| 1 | $6.9\,10^{-7}$ | $3.3\,10^{-8}$ | $1.0\,10^{-7}$ |
| 2 | $1.7\,10^{-5}$ | $3.5\,10^{-7}$ | $1.1\,10^{-6}$ |

Here $|k'|\le187.5$, $|k''|<60000$, $|a'|\le12.5$, $|a''|<267$. The chain and product rules, using the above inverse-chart bounds, give
$$
 \|J\|<1.8\,10^{-8},\qquad \|DJ\|<7\,10^{-6},\qquad \|D^2J\|<.0038 .
$$
The [integer consumer](../scripts/3f95_strong_round_cap_ambient_transfer.cjs) checks the arithmetic from the actual original log. It verifies the four nested original cover levels $695360,13928,11776,12$, consecutive unresolved counts $3482,2944,3,0$, all 721076 boxes and 714647 successful leaves. Over all original leaves support exceeds $.2767$, norm is below $1.7367$, mixed size is below $3.5895$ and height exceeds $.509$.

Write $b=\|DJ\|$, $h=\|D^2J\|$. The perturbed bridge curvature is at most $((1+b)8.84+h)/(1-b)^2<8.845$: use a unit-speed geodesic of the old surface at the point and project its transformed acceleration to the new normal. The new oriented unit normal differs by at most $2b/(1-b)$ because it is the normalized inverse-transpose differential applied to the old normal. The new support therefore exceeds $.27667$. The norm, mixed bound and height still meet $1.737,3.590,.348$. The exact new cap has support $>1.5499$, principal curvatures $\le6.356$, norm $<1.691$, mixed size $<3.382$, and height $>1.549999$. Its radial projection has degree one. The zero-displacement parts of the mother retain their R327/R334 bounds. Through the closed mother use the R10 radial-normal covering argument directed outward at this cap; the local-mother curvature bound $9.52$ and positive support exceed the requirements at $.105$. The unchanged arm excisions, cap-to-arm separating heights, and the short-arm all-phase normal-ball proof apply with their original hypotheses. Thus the asserted reach is global on every complete surface. The unchanged held and diameter witnesses involve the two real arms; all nonarm components satisfy the norm and mixed bounds required by the [same arm checker](../scripts/3f95_strong_reduced_rigid_arms.cjs).

Finally the original full bridge relative Gram error lay in $(.00032739,.00588)$. The induced-metric change has normalized operator norm at most $(2b+b^2)(1+.00588)$, since $DX$ is composed with $I+DJ$. This gives the two-sided metric bound above on the same full material input. The strong motion and reach survive this physical disc replacement. No mesh for this specific changed field or finer metric claim is asserted.

For independent reproduction, download the complete stdout of job 141581772703 and run `node scripts/3f95_strong_round_cap_ambient_transfer.cjs JOB.log`. The original scalar port table and cover are read directly from the log. The separate exact disc bounds are checked by `python scripts/3f95_strong_round_r329_cap.py` and the full arm budgets by `node scripts/3f95_strong_reduced_rigid_arms.cjs`.

The root and a second reader independently reran the integer consumer against the complete original job stdout. Both recovered all 54 true endpoint scalars and the four subdivision levels. They separately checked the inverse chart, angular mixed two-jets, closed-mother normal covering and the short-arm size and separation bounds. The complete mathematical source is `43142a8d20f4cd05f2e87836800c2d2abc7dc28b`; the old b02 complete geometry is `085cea1b88d41abc9f7f8ec785bee52d64c1bf7e37abc124d8db9026e7f09c14` and the old continuous Gram result is `a604b172422d5ec55dc83340f33d0f5714f26859d70856bac125698edc77f2c1`. This change gives no decrease of the old numerical error by itself.
