# The attained convex waist and the marked final waist give a complete embedded reference movie

Use the fixed fifth-sphere initial metric induced by the actual state 114. The start of the additional interval is the attained full cap selected by the two signed equator-fixed support tests. The end of the interval has the original target waist with its four material marks. This construction gives a spatially $C^2$, $C^2$-continuous movie of actual closed embedded surfaces and supplies one world function on the entire remaining interval for the common-metric problem. Uniform curvature, rolling radius and metric accuracy of these worlds require their own estimates.

Let $h_*,h_1$ be the actual planar support functions of the start waist and final waist, centered at their common half-turn center. They have the same total circumference. The following exact extension statement assumes the two true endpoint curvature radii are positive. The native audit separately records the terminal ellipse bound and the sum of all perturbed curvature-radius Fourier amplitudes. A sampled radius alone would not certify this hypothesis. For $0\le s\le1$ set $h_s=(1-s)h_*+s h_1$. The curvature radius $h_s+h_s''$ is strictly positive since both endpoint radii are strictly positive. Its integral equals the common circumference. Integrate that positive radius from the original marked normal and invert against the original material arclength $S_0(u)$. The resulting plane curve $\Gamma_s(u)$ has the same speed at every material point and time. In particular the central embedded product cylinder carries the original three metric entries identically. In the code the support parameter becomes $q_s=(1-s)q_*+s$ and the attained additional support coefficients are multiplied by $1-s$. This uses the actual starting coefficients at their reached time. A direct check compares the full two-jet of the reconstructed starting waist with the stored physical cap.

Here is an extension that handles every point of both caps simultaneously. Write $\alpha=\arg\Gamma_*(u)$ and set
$$
k_s(\alpha)=\frac{|\Gamma_s(u)|}{|\Gamma_*(u)|},\qquad
A_s(\alpha)=\arg\Gamma_s(u).
$$
Every $A_s$ is an orientation-preserving circle diffeomorphism. Use the continuous lift prescribed by the computed outward normal angle together with the angle between that normal and the position. The latter angle lies strictly between $-\pi/2$ and $\pi/2$ by convexity and positive support.

Both centrally symmetric endpoint domains contain a centered disk. More explicitly, each contains the convex hull of $\pm x,\pm y$ for its actual marks at $0$ and $\pi/2$. This hull contains a disk of radius $|\det(x,y)|/\max(|x+y|,|x-y|)$. Let $b>0$ be the lesser of the two bounds. The entire interpolated domain contains $B_b$ by support interpolation. The initial diameter of the closed state 114 is below $2.063$. The initial waist lies in a disk of radius $2.063/2$ by its central symmetry. The perimeter of any convex planar curve in that disk is at most $2.063\pi$, by the integral of the widths. The antipode of each subsequent waist point splits its equal-perimeter curve into two arcs of length $L/2$, so $|\Gamma_s|\le L/4<2$. Thus $|\log k_s|\le\log(2/b)$ uniformly in the entire interval.

In world polar coordinates $(\ell,\alpha)=(\log r,\alpha)$ use two successive maps
$$
\ell'=\ell+\chi(\ell)\log k_s(\alpha),\qquad
\alpha'=\alpha+\chi(\ell')\big(A_s(\alpha)-\alpha\big).
$$
The first preserves the angle and the second preserves the new radius. The cutoff is 1 for $r\ge0.7b$, and is zero on a fixed neighborhood of the origin. Use the increasing quintic smoothstep on a logarithmic interval of length $W=4+2\log(2/b)$, whose derivative is at most $15/(8W)$. Consequently $\partial\ell'/\partial\ell>0$ everywhere. At fixed $\ell'$, the derivative of the second map is $(1-\chi)+\chi A_s'>0$. Each map has a global inverse on every corresponding fiber and extends by the identity near $r=0$. Leaving the vertical coordinate unchanged gives a $C^2$ ambient diffeomorphism taking the old cylinder, north cap and south cap to their new embedded positions, while preserving their exact mutual junctions. It is the identity on the full starting surface at $s=0$. Since both input and output waist radii exceed $0.7b$, their images are exactly the prescribed material waist.

The six world derivatives use complex logarithms and exponentials and the differentiated inverse of the true starting polar angle. For a nontrivial smooth triangular map with both radial and angular changes active, a centered finite-difference check of both physical components and all first and second derivatives gave maximum errors $3.979\times10^{-6}$, $9.948\times10^{-7}$, $2.487\times10^{-7}$ and $6.229\times10^{-8}$ at spacings $.004,.002,.001,.0005$. This checks the composition formula; the physical fifth-sphere prices are a separate calculation.

The simultaneous world correction uses the one fixed initial Gram tensor on both halves. Spatial trial fields vanish through order two at the material waist. The polynomial time coefficients vanish at the acquired start and act on every later time, including the true marked terminal waist. Any trial that loses the rolling or metric bounds at intermediate phases must retain those residuals. A changed sampled movie needs a continuous certificate before it could supply a uniform bound.

### Six actual pairs of marks and their intrinsic path lengths

Run 48527448319, job 149085809548, artifact 16397846303, ZIP SHA-256 `dcab44297559458aa0e78a70a8de4162e12596ffa5c13b5efda9a52cec88a843`, priced every pair of the four endpoint marks on the actual state 114. For each pair it varied a quadratic material-disk path, recomputed its initial induced arc length at 16, 32 and 64 Gauss nodes per half path and tested 13, 25, 49 and 97 short spatial chords. Under the required initial reach $R\ge.205084$, adjacent points at distance $d<2R$ have intrinsic distance at most $2R\arcsin(d/(2R))$. Only a finite position enclosure would be needed to turn a separated chord-chain test into a directed obstruction.

For marks 2 and 0 the terminal chord was $2.666799713724$, the final arc integral $2.940763112269$ and the 97-edge chain sum $2.943671554587$. The four adjacent terminal chords were $1.380395859024$, with trial path lengths between $1.648655265$ and $1.648823740$. The other antipodal pair had terminal chord $.714247994274$ and trial arc $2.941330998206$. None of these six finite trials forces positive relative metric error. At the long-axis tips the terminal normals are parallel to the chord, so the previously proved two endpoint turning bound raises the required length to $2.666799713724+R(\pi-2)$; this still lies below the trial arc. These samples do not enclose shortest paths. All inputs refer to the fixed initial state 114, separately from the changed initial height-profile experiment.

### An upper length budget controls an unknown point and its common normal

Write $c(b)=r(\arcsin b-b)$ for $0\le b\le1$. For a genuine unit-speed shortest geodesic on an embedded closed surface of reach at least $r$, its tangent rotates at speed at most $1/r$. At a fixed marked endpoint with normal $n_i$, its tangent starts at angle at least $\alpha_i=\arcsin|e\cdot n_i|$ from a test direction $e$. If $U_i$ bounds its length, the displacement in direction $e$ is at most $U_i-c(|e\cdot n_i|)$ for $U_i\ge r\alpha_i$ and at most $r[\sin\alpha_i-\sin(\alpha_i-U_i/r)]$ otherwise. With both endpoint normals $n_i,n$ known and budget $U_i\ge\pi r$, the bound is $U_i-c(|e\cdot n_i|)-c(|e\cdot n|)$. To see why an upper budget suffices even for a shorter path, bound the projection of its tangent by the cosine of the maximum of the two declining endpoint angle bounds and zero. Replacing its length by $U_i$ only decreases the lower bound from the terminal end, and the added cosine upper envelope is nonnegative.

Thus all marks simultaneously constrain the same physical $X$ and $n$. In the implementation, supporting lines for the convex even function $c(|x|)$ give linear outer inequalities. When $U_i<\pi r$ one also has $n\cdot n_i\ge\cos(U_i/r)$. The six conditions $\pm n_j\ge1/\sqrt3$ cover every unit $n$. If every corresponding linear relaxation excludes the same candidate material point, those finite constraints can be interval-certified as a necessary obstruction. A feasible relaxation is inconclusive. Candidate $U_i$ values are supplied by short initial chord chains under the required initial reach. For a metric tolerance $\epsilon$ relative to the exact initial induced metric, inflate those budgets by $\sqrt{1+\epsilon}$. No differential curvature property of a merely $C^0$-near metric is used.

## Off-axis marks on the complete final waist

The marked test ran in [48532799382](https://github.com/Rogerhu12/math-research-public/actions/runs/48532799382), job `149104266191`, artifact `16400566065`, ZIP SHA-256 `dbb3419c1e4cb35a394e276b19283529c03b4a3571ccaf8d4df64017f43ceed3`. The saved paths include the physical material coordinates of every vertex. On the 69-ring initial graph with 192 waist marks there are 13,248 vertices and 1,281,559 admissible edges. Testing all 18,336 waist pairs gave indices 4 and 92 with terminal necessary length 2.855450637795 and conditional initial upper estimate 2.812296862666. Their ratio is 1.015344672784. The 128-mark graph also gave a ratio above one. The earlier four axial marks alone gave no separation. A separate exact-input evaluator now targets only the retained path between 4 and 92. Its endpoint marks are $u=\pi/24$ and $23\pi/24$. It evaluates each initial world position from the frozen Fourier–Hermite body, both common loads, compact bumps and the distributed Cartesian spline. The terminal direction is the horizontal chord direction by reflection. The test concerns the named initial metric, fixed marked material arcs and the stated terminal waist. A different initial shape or terminal marking requires a new comparison.


## A different terminal waist on the same initial sphere

A change of terminal support leaves the attained cap and the initial metric available as starting data. Take a centered disk of radius $r_b$ and add finitely many reflected pairs of ellipses by Minkowski addition. For a generator of aspect ratio $d$ and axis $\alpha$ put $f(v)=(\cos^2v+d^2\sin^2v)^{1/2}$. Use the average of $f(\theta-\alpha)$ and $f(\theta+\alpha)$ for each nonnegative weight. The terminal support $h$ is their weighted sum plus $r_b$. Its curvature radius exceeds $r_b$ since $f+f''=d^2/f^3>0$. The circumference is exactly $2\pi r_b+4E(1-d^2)\sum_jw_j$. Fixing this sum gives the same perimeter as state 114, independently of all generator angles. The original two short-axis labels stay at opposite quarter turns of the perimeter. Their final distance is $2s h(\pi/2)$ and the long-axis diameter is at least $2s h(0)$, with the unchanged physical waist scale $s=2\pi/P$.

To preserve the entire material speed, integrate the radius from the marked normal and invert its arclength at the original labels. An unshifted ellipse has exact primitive
$$
E(v\mid 1-d^2)-(1-d^2)\frac{\sin v\cos v}{f(v)}.
$$
For each weight correction, write $\delta S$ for the variation of this cumulative arclength, keeping the normal angle fixed. At a fixed material label the two real components of the point vary as the complex number $e^{i\theta}(\delta h+i\delta h'-i\delta S)$. This accounts for the angular movement of the normal. It supplies the physical endpoint derivative in the full marked distance comparison. For each selected candidate the explicit positional and normal evaluations reprice every pair and shared center test. The admissible short-axis and long-axis windows are independently checked with outward arithmetic. These marked distance checks are necessary. Exact common-metric solvability requires the entire Cartesian family and all three metric entries.

The complete waist continuation uses the original attained support at its initial time, followed by convex interpolation to the changed terminal support. Where the attained starting radius has been proved positive, this interpolation stays strictly convex. The material-speed inversion and ambient disk extension in the preceding sections apply to this changed waist. The coupled world solver loads the actual selected terminal parameters together with the previously attained Cartesian cap and keeps one initial metric through all its time nodes.
## Directed exclusion and the newly attained terminal waist

The original marked terminal waist is incompatible with a common metric at 1 ppm when coupled to this physical initial sphere. Under the required initial reach, the saved chain of 68 physical chords has intrinsic length at most $2.812296863576$. Every chord is shorter than $.097942$. At the same two final material marks the horizontal chord exceeds $2.660892027809$ and the normal angle lies between $.101650195647$ and $.101746069447$. With $r=.205084$ the endpoint tangent correction forces intrinsic distance above $2.855398693564$. Thus relative strain exceeds $.03088728819$ against the particular initial induced metric. Even allowing an arbitrary common positive metric with error on both states gives strain above $.01520826875$. The interval calculation evaluates every initial path vertex using its original world coefficients. Each working value agrees within $5.17\times10^{-13}$ with a separate Cartesian evaluator. The result applies to this initial sphere and its old marked terminal waist. The earlier attained partial interval still exists.

The replacement terminal shape has disk radius $.225$, ellipse aspect ratio $.016$ and two short generators tilted by $.3$ about the old short axis. At the same state-114 initial diameter $D_0<2.06212707232$, directed evaluation gives semiwidth in $[.372999999974,.373000000027]$, long semiaxis above $1.345242496884$, material separation above $.621272299973>.3D_0$, and image displacement above $.314178960724$. The physical contribution of the disk to every curvature radius exceeds $.224999999996$. The previous losing pair has new required length $2.76468270$ against $2.81006796$. All 18,336 pairs of the 192-mark table satisfy the tested directional inequalities, the largest required length minus its budget is $-3.33529\times 10^{-5}$. The worst of 24 interior shared-position and shared-normal relaxation values is $-.00538999667$. These finite necessary tests leave the construction of the complete caps, their common metric and the full tube open. The final stored weights equal the selected grid candidate, the optional weight LP accepted zero additional updates.

Sources and both returns are in [run 48536960447](https://github.com/Rogerhu12/math-research-public/actions/runs/48536960447), job `149118712619`, artifact `16402530325`, ZIP SHA-256 `10ef183760bd152b7dd4c1770e7ca044fb72f510735cce5dbe8f89018728a08b`. The artifact contains the directed original path, selected new support coefficients, and a full new initial-distance table for fresh terminal proposals.


## One exact circumferential metric entry on a positive-width annulus

Start this separate full-interval construction at the actual state-114 initial sphere with the newly selected terminal support. The angle and radial extension gives a reference world $F_t$ and keeps the same material labels at the waist. On any fixed regular latitude set $v_t=|\partial_uF_t|$, $T_t=F_{t,u}/v_t$, $A_t(y,b)=\int_0^b v_t(y,u)\,du$ and $L_t=A_t(y,2\pi)$. Define the unique increasing periodic lift $\psi_t$ by $A_t(y,\psi_t)/L_t=A_0(y,u)/L_0$. Take the unweighted latitude mean $C_t(y)$ of $F_t$. The entire corrected latitude is
$$
Y_t=C_t+\frac{L_0}{L_t}\bigl(F_t(y,\psi_t)-C_t\bigr).
$$
Consequently $|Y_{t,u}|=|F_{0,u}|$ exactly. At time zero this operation is the identity. It changes actual world positions whenever the circumference changes.

Spatial $C^2$ regularity suffices on a compact annulus with $v_t>0$. With the upper limit fixed, two differentiations and one integration by parts yield
$$
A_{t,yy}(y,b)=[T_t\cdot F_{t,yy}]_{0}^{b}
+\int_0^b\left(\frac{|\left(I-T_tT_t^\top\right)F_{t,yu}|^2}{v_t}
-\partial_uT_t\cdot F_{t,yy}\right)\,du .
$$
For $C^2$ inputs one may first smooth in both variables on a slightly larger annulus and then pass to the uniform $C^2$ limit. The whole-circle endpoint term vanishes by periodicity. The normalized primitive therefore has two continuous derivatives and a positive angular derivative, so its inverse has the same regularity. All calculations use the position and its first two derivatives.

In the implemented family a fixed smooth radial mask equals one for $.055\le y\le .89$ and zero for $y\le .012$ or $y\ge .965$. It interpolates the angle between $u$ and $\psi_t$ and the positive scale between one and $L_0/L_t$. The waist and pole retain their complete original spatial jets. Full amplitude enforces the circumferential identity throughout the designated annulus. The fractional amplitudes are separate genuine world candidates. Scaling individual rings does not settle embedding or the other two metric entries. The independent calculation differentiates the actual complete positions, reprices the two full cap metrics and both signed focal and ordinary-ball tests, and preserves every fixed time phase in one family.

### Whole-latitude correction on the changed terminal-waist movie

[Run 48539191416](https://github.com/Rogerhu12/math-research-public/actions/runs/48539191416), job `149126519154`, artifact `16403198631`, ZIP SHA-256 `0b65a0f25d81186ce5c0103ff1d9b71065c0408a798d5725385c2dc2bc94270c`, ran the changed waist over the entire unit interval on the literal initial 114 surface. At each depth the circumference ratio scales the physical ring about its center, and inverse normalized arclength fixes its material speed. The construction interpolates to the original map outside $0.012<y<0.965$ and has full amplitude on $0.055\le y\le0.89$. It preserves the actual first and last marked waist positions. To compute the second depth derivative of a partial arclength it uses $v=|F_u|$, $T=F_u/v$ and
$$
A_{yy}(u)=[T\cdot F_{yy}]_0^u+\int_0^u \left(\frac{|(I-TT^\top)F_{yu}|^2}{v}-T_u\cdot F_{yy}\right)du .
$$
This identity also holds at $C^2$ regularity by local smoothing with $v$ bounded away from zero. In the continuum the circumferential Gram entry equals the initial value on the full-amplitude annulus. At thirteen independent times its relative discrepancy on the material grid was at most $1.34\times10^{-15}$. The independently differentiated physical position at 513 angles gave relative first-depth error below $4.72\times10^{-9}$ and second-depth error below $1.13\times10^{-4}$.

At the terminal time the full-amplitude world had relative three-entry spectral error $1.1358071$, focus $6.858578$, ordinary-ball price $2.462227$ and opposite-center ratio $.566122$. The original uncorrected movie gave spectral error $1.1041904$ and the same limiting geometric prices. At $t=5/12$ the focal price was already $1.146371$. Of the five tested amplitudes $0,1/4,1/2,3/4,1$, the full-interval objective selected zero. This rules out advancing by this single circumferential correction and identifies the remaining radial speed and shear on the actual changed-waist world.

### Closed horizontal tangent primitives with a free physical height

Write the actual initial disk as $(\xi_0,z_0)$ with complex horizontal coordinate. Prescribe a $C^2$ height $z=z_0+h(y,u)$ and let $v_0^2=|\xi_{0,u}|^2+z_{0,u}^2$. For $v_0^2-z_u^2>0$ and $\xi_{0,u}\ne0$, set
$$
q=e^{i[\theta(y,u)+b_1(y)\cos u+b_2(y)\sin u]}\frac{\xi_{0,u}}{|\xi_{0,u}|}\sqrt{v_0^2-z_u^2}.
$$
The two real conditions $\int_0^{2\pi}q\,du=0$ produce one closed latitude. Their matrix in $b$ has columns $\int iq\cos u\,du$ and $\int iq\sin u\,du$. On a branch where this matrix is invertible, integrating $q$ with the chosen horizontal centroid yields one actual world position and $G_{uu}=g_{0,uu}$. The true waist tangent angle sets the edge value of $\theta$. On the open collar $y>.982$ the source uses the original Cartesian surface plus a constant vertical translation. The depth cutoffs reach that collar with two zero derivatives, which supplies the polar jet without division by a vanishing tangent. The full remaining spectral error includes both $G_{yu}$ and $G_{yy}$.

For the second depth jet write $q=e^{i\phi}f(D)$ with $D=(\xi_{0,u},z_{0,u},h_u)$. The only apparent third derivative is integrated as
$$
\int_0^u e^{i\phi} f'(D)\,\partial_v B\,dv=[e^{i\phi}f'(D)B]_0^u-\int_0^u e^{i\phi}\{i\phi_v f'(D)B+f''(D)[D_v,B]\}\,dv,
$$
where $B=(\xi_{0,yy},z_{0,yy},h_{yy})$. Thus only two physical derivatives enter both closure differentiations and the independent world-jet reconstruction. The implementation restores the exact initial and selected terminal waist primitives before integrating the residual, and checks both seam jets and the real closure Jacobian at every sampled latitude.

### Integrating the changed angular tangent and the complete height

The seven-parameter cap with the new marked waist took three steps of sizes $1/4,1/10,1/2$. On the independent terminal grid the starting full Gram error, focal ratio, ordinary-foot ratio and opposite-center ratio were $(3.07786570222,2.72766769358,2.31974368770,0.64443518106)$. The third accepted world has angular Gram residual $8.89\times10^{-16}$, full relative Gram error $2.95594619762$, focal ratio $1.80274941034$, ordinary-foot ratio $1.66265969893$ and opposite-center ratio $0.80774517096$. Its signed reflection clearance is $-0.00374782016$. The full endpoint is outside the geometric and metric windows. Its retained coefficients are an input for the two-component connection and the softened positive terminal radius.

### A two-component test for the whole metric of a closed angular primitive

Fix one candidate height $z$ and the initial tensor $g$. Write $E=g_{yy}-z_y^2$, $F=g_{yu}-z_yz_u$, $G=g_{uu}-z_u^2$. On a regular oriented projected ring let $\ell=\sqrt G$, $A=F/\ell$ and $B=\sigma\sqrt{E-A^2}\ne0$. For the true closed horizontal tangent $\xi_u=\ell e^{i\theta}$ set
$$
\omega_u=\frac{A_u-\ell_y}{B},\qquad \omega_y=\frac{B_u+A\omega_u}{\ell},\qquad W=\xi_y-(A+iB)e^{i\theta}.
$$
Differentiating the actual primitive gives the exact identity
$$
e^{-i\theta}W_u=(B-iA)(\theta_u-\omega_u)+i\ell(\theta_y-\omega_y).
$$
Adding a horizontal center $C(y)$ with $C'=-\langle W\rangle_u$ sets the mean of $W$ to zero. Integration starts at the marked waist. If the resulting center velocity is compatible with the waist and regular pole jets, each full circle satisfies $\|W\|_\infty\le \frac12\int|W_u|du$. Indeed the difference between two values is bounded by the smaller variation of the two connecting arcs. In the orthonormal material frame built from $\partial_u$ and $\partial_y-(g_{yu}/g_{uu})\partial_u$, the only changed target tangent is the second one, by the horizontal vector $W/\sqrt{S_g}$, where $S_g=g_{yy}-g_{yu}^2/g_{uu}$. Thus the full relative Gram error is at most $2\rho+\rho^2$ with $\rho=\|W/\sqrt{S_g}\|_\infty$. If a depth cutoff is needed, its contribution to the remaining mean must be retained. This bound requires control of the actual functions on the whole projected ring. Rank loss, branch changes and angular closure are separate conditions.

Only the physical second jets enter $\omega$. A free vertical center velocity $k(y)$ leaves the angular tangent and its prescribed length unchanged. Set $D=z_y+k$, $D_0=g_{yu}z_u/g_{uu}$, $J=F_{0,u}\cdot F_{0,uu}-z_u z_{uu}$, $n_0=F_{0,y}\cdot F_{0,uu}-g_{yu}J/G$, $n_1=z_uJ/G-z_{uu}$. Then the required turning has the explicit dependence
$$
\omega_u(D)=\frac{n_0+n_1D}{\sigma\sqrt{S_g G-g_{uu}(D-D_0)^2}}.
$$
A regular projected branch must have $\int\omega_u du$ equal to $2\pi$ times the turning number of its actual horizontal tangent. This gives a scalar equation for the center velocity, on the intersection of all strict positive-denominator intervals. The implementation checks both the residual and the full physical metric after integrating a smooth velocity.

The spatial curve also gives a test at every station where the projected metric loses rank. Put $L=\sqrt{g_{uu}}$, $a=g_{yu}/L$, $b=\sqrt{S_g}$, $T=F_u/L$ and $c=(a_u-L_y)/b$. If the whole metric is exact, $F_y=aT+bV$ for a unit $V\perp T$. Differentiating $|F_u|^2$ gives $T_u\cdot V=c$. Hence $|T_u|^2\ge c^2$ and, with the required reach $R$, the normal curvature bound gives
$$
c^2\le |T_u|^2\le c^2+(L/R)^2.
$$
On a connected ring where $|T_u|>|c|$, the two candidate unit conormals are $V=(c/|T_u|)\widehat T_u\pm\sqrt{1-c^2/|T_u|^2}\,T\times\widehat T_u$. The same sign is needed on that ring. A translation alone closes both remaining entries exactly when $aT+bV-F_y$ is one spatial vector independent of $u$. The sign freedom can rejoin where the square root vanishes. All these differential conditions concern exact metric compatibility. Their numerical evaluation supplies directions for changing the world and does not certify an approximate metric from derivatives alone.

### Choosing the complete terminal radius under the macro constraints

In the physical normalization with circumference $2\pi$, the curvature radius $\rho(\theta)$ of a symmetric strictly convex waist satisfies $\int_0^{\pi/2}(1,\sin\theta,\cos\theta)\rho(\theta)d\theta=(\pi/2,A,B)$ for its long and short semiaxes. This leaves freedom to reduce the largest curvature radius while preserving the two macro witnesses. For any $r\le\rho\le R_1$ and $f=\lambda_0+\lambda_1\sin\theta+\lambda_2\cos\theta$,
$$
\lambda\cdot (\pi(1-r)/2,A-r,B-r)\le (R_1-r)\int_0^{\pi/2}\max(f,0)d\theta .
$$
If an indicator of $[0,a]\cup[b,\pi/2]$ added to the floor $r$ realizes the three moments, take $f=\cos((b-a)/2)-\cos(\theta-(a+b)/2)$. This proves optimality of its upper radius among all bounded measurable radii with those moments. The indicator is used only to choose a smooth physical candidate.

For a genuine regular curve convolve that indicator, after reflection in both axes, with an even probability density $K_\eta$ proportional to $(1-t^2/\eta^2)_+^4$. When $a$, $\pi/2-b$ and $(b-a)/2$ all exceed $\eta$, both plateaus survive. Put $M=\pi(1-r)/(2(a+\pi/2-b))$ and $\lambda=\int K_\eta(t)\cos t\,dt$. The true maximal and minimal radii are $r+M$ and $r$. The semiaxes follow by integrating the tangent,
$$
A=r+M(1-\lambda\cos a+\lambda\cos b),\qquad
B=r+M(1+\lambda\sin a-\lambda\sin b).
$$
The code also admits convex combinations of reflected positive Fejér kernels and their normalized squares, with $h+h''=\rho$ fixing the support up to translation. It checks actual marked positions and normal windows, then evaluates each retained waist on the whole returned cap. Certified bounds on the terminal waist only concern that planar curve, its specified material displacement and its diameter contribution. All cap geometry and the common three-entry metric remain separate acceptance tests.

### Integrating a free unit spatial tangent without choosing a horizontal projection

Write $Q=X_u$, $L=|Q|$ and $T=Q/L$ on a regular latitude of the attained closed cap. Given a small spatial vector field $U(y,u)$, solve for one vector $b(y)$ and set
$$
\widetilde Q=L\frac{T+U-b}{|T+U-b|},\qquad \int_0^{2\pi}(\widetilde Q-Q)\,du=0.
$$
This equation permits both components of a spatial unit tangent to change. It preserves angular speed pointwise and has three scalar closure conditions. Its derivative with respect to $-b$ is $J=\int L(I-nn^T)/|T+U-b|\,du$, where $n=\widetilde Q/L$. At the original ring $J$ is positive definite whenever its tangents are not all parallel. The implicit function theorem then supplies a genuine nearby closed ring, uniformly on a compact regular annulus with a positive least eigenvalue. The whole construction fixes the waist two-jet by taking the turn and the added center velocity to vanish with their first two derivatives at the waist. Near the pole the turn vanishes identically and the center is a constant translation.

Let $P$ be the zero-mean periodic angular primitive. The new single-valued position is $\widetilde X=X+C(y)+P(\widetilde Q-Q)$. Put $\Phi(Q,V)=|Q|(Q/|Q|+V)/|Q/|Q|+V|$ and $V=U-b$. Its second radial derivative only uses the old spatial two-jet. In the angular primitive replace $(D_Q\Phi-I)\partial_u X_{yy}$ by
$$
(D_Q\Phi-I)X_{yy}-\langle(D_Q\Phi-I)X_{yy}\rangle
  -P\big(D^2\Phi[(Q_u,U_u),(X_{yy},0)]\big).
$$
The first two terms on the right are already integrated. The other second-order terms are $P(D^2\Phi[(Q_y,V_y),(Q_y,V_y)]+D_V\Phi(U_{yy}-b_{yy}))$. Differentiating closure fixes $b_y$ and $b_{yy}$ using the same matrix $J$. The identity follows by periodic integration by parts and is valid for a $C^2$ input by approximation in that norm.

In the reference orthonormal frame let $Y=(\widetilde X_y-\mu\widetilde Q)/s$, where $\mu=g_{yu}/g_{uu}$ and $s^2=g_{yy}-g_{yu}^2/g_{uu}$. The full relative distortion eigenvalues are $e/2\pm\sqrt{e^2/4+c^2}$, with $c=n\cdot Y$ and $e=|Y|^2-1$. For a nonzero current field and coefficient variation $v$, the true change of the tangent is $J_u(v-\delta b)$ with $J_u=L(I-nn^T)/|T+U-b|$ and $\delta b=(\int J_u)^{-1}\int J_u v$. Here the subscript on $J_u$ labels its value at $u$. The periodic primitive of its radial derivative, together with the center velocity, gives both derivatives of $c,e$. Fitting these two quantities, checking the mean closure, and testing the world curvature and remote feet separately avoids any implicit assumption about the rank of a planar projection. Finite sampling does not bound the continuum error.

### Physical scope of the connection and radius changes

Two accepted changes of the turn and the spatial center reduced the terminal relative spectral error on the independent grid from $2.95411624737$ to $2.42198973049$. At that endpoint the angular residual was below $7.8\times 10^{-16}$, the focal ratio was $1.86092814061$, the ordinary-foot quotient was $1.73655589665$, and the opposite-center ratio was $0.79235763049$. The graph therefore still needs a substantial change across the material latitudes. Finite differences of actual positions gave a relative radial first-derivative discrepancy below $9.3\times10^{-9}$ at 97 and 257 angular samples. The radial second-derivative discrepancy was $0.00647$ and $0.000459$ respectively. Sampling the angular primitives this way has not resolved the second derivatives at ppm precision.

Among eight actual changed waists, the first $16\%$ compact-kernel blend has a directed lower bound $66.68940310$ on the old maximum radius of curvature and an upper bound $65.95511008$ on the new maximum. The lower bounds for its material and image witnesses are $0.62127200340$ and $0.31417890141$. On the full independent 17-time comparison none of the three selected candidates beat the parent price $6.64155471386$. The subsequent spatial-tangent field therefore uses the original selected marked waist and the two attained connection changes. Reproduction uses the two-component connection and terminal-radius scripts, the seven saved height/turn parameters and the 96 saved linear-basis coefficients. Their uncommitted inputs are the corresponding native outputs from run $48549103233$: angular/center SHA-256 `89840bf41c2d6f042c0907c4711ab86d81f9adbf8bd98e5e69c53f0332de895a` and radius-selection SHA-256 `ec95f03c98e76bc8101a455ceda1ae7310afa9b571e539a5580fda41dbfdf51a`.

### A convex upper window and a constructive two-sided fit for each ring center

Fix the full angular tangent $F_u=LT$ and set $\mu=g_{yu}/g_{uu}$, $s^2=g_{yy}-\mu^2g_{uu}$. A translation $C(t,y)$ of each entire ring changes only the radial derivative, by $v=C_y$. At one latitude put $d=F_y-\mu F_u$, $Y=d/s$ and $W=(d+v)/s$. With $a=T\cdot W$, the exact relative metric is $\left(\begin{smallmatrix}1&a\\a&|W|^2\end{smallmatrix}\right)$. For $0<\epsilon<1$ the upper and lower Loewner conditions are
$$
|W|^2+a^2/\epsilon\le1+\epsilon,\qquad
|W-aT|^2\ge (1-\epsilon)(1+a^2/\epsilon).
$$
The same three-vector $v$ must satisfy these conditions at every angular station. The first is a convex ellipsoid. The second is the union over unit $e\perp T$ of the second-order cones $e\cdot W\ge\sqrt{1-\epsilon}\sqrt{1+a^2/\epsilon}$. Choosing the normalized current transverse component gives a sufficient cone tangent at that choice. Where the target is exact the additional equations $T\cdot v=-T\cdot d$ and $2d\cdot v+|v|^2=s^2-|d|^2$ are affine in $(v,|v|^2)$.

An upper ellipsoid has support $-w\cdot d+s\sqrt{(1+\epsilon)|w|^2-(w\cdot T)^2}$. In particular, for every common $v$, every pair $i,j$ and every unit $w$,
$$
w\cdot(d_i-d_j)\le s_i\sqrt{1+\epsilon-(w\cdot T_i)^2}+
 s_j\sqrt{1+\epsilon-(w\cdot T_j)^2}.
$$
A separating pair gives a lower bound for all integrable choices of center, without constraining the other possible changes of angular shape. The implementation uses the exact upper eigenvalue and the affine lower minorant $2W_0\cdot W-|W_0|^2$ in the radial diagonal to compute actual center velocities. It fits the shared velocities by degree-five radial splines in one knot basis, integrates them from the original waist, then reprices all three metric entries, focal ratios and both ordinary and opposite-center distances. The terminal pole is allowed a constant translation. A collection of independently optimized rings does not itself specify an accepted surface.

### The full spatial-tangent cap after eight simultaneous shape updates

The new spatial tangent field reproduced the canonical starting world bit for bit at zero controls. Its analytic two-component metric derivative passed the independent centered check ($10^{-5}$ relative threshold). Eight accepted updates moved angular shape and spatial centers. At the final independent terminal sample on 293 angles the angular metric residual was $1.34\times10^{-15}$, the closure residual $1.54\times10^{-17}$, and the normalized least eigenvalue of the closure Jacobian $0.192767$. The focal ratio improved to $1.44290462188$, the ordinary quotient to $1.42325883940$, and the opposite-center ratio to $0.86461593513$. The reflection clearance at this sample became positive, $0.01650556$. However the full relative spectral error rose to $2.93059523319$. The 23-time comparison therefore identifies a shape correction that relieves curvature at the expense of the two radial metric quantities. The next center fit requires a decrease of the actual complete spectral error across its held times. The uncommitted full spatial coefficients are the output of the integrated spatial-tangent script in run $48551040192$, SHA-256 `d44c49e5aecce42ca43818748c2289d78d6b5aabc88e0c0cc59d0e9b4bae0041`.

### The center fit and a depth-dependent phase of the complete spatial cap

On the terminal ring $y=0.42095$ the finite common-velocity fit changed the optimal sampled relative error bound from $2.92371865$ at zero velocity to $1.53831783$. At the same ring the upper ellipsoids for stations $22,65$ of 87 give the floating-point lower estimate $1.53823628$ by the two-station inequality. This explains why the integrated common-center fitting produced no accepted complete cap. The new independent terminal sample gave full spectral error $2.93240730485$ and focal ratio $1.43773870534$. These are numerical bounds for the sampled input. They do not obstruct changing the shape of the angular curves.

To change those curves throughout the disk, let $F(t)$ be the attained complete $C^2$ world and let $S(q)$ be a fixed degree-five time spline interpolating thirteen of its actual Cartesian positions, using the same scalar basis on each spatial jet. For a scalar $q=q(t,y)$ define the single position $P=F(t)+S(q)-S(t)$. This formula fixes the exact marked waist whenever $q=t$ there. Its radial and mixed derivatives contain $q_yS_q$, $2q_yS_{qy}+q_{yy}S_q+q_y^2S_{qq}$ and $q_y S_{qu}$. At each latitude project the new tangent to the old angular speed by the preceding three-dimensional closure equation, now with $L=|F_u(t)|$ and input direction $P_u/|P_u|$. Angular integration by parts handles both $F_{uyy}$ and $P_{uyy}$ in the second radial derivative. A fixed temporal spline defines the same spatial object as the angular and radial meshes are refined. The accepted delay coefficients form a nonnegative spline partition with values in $[0,1]$, so $q=t(1-\mathrm{delay})$ stays in $[0,t]$. The waist value and first two radial derivatives of the delay vanish; at the true polar patch the delay is constant in depth.

At fixed $t,y$ and fixed value of $q$, changing the clock slope by $\lambda$ changes the reconstructed radial derivative by $\lambda X_q$ and leaves its angular row fixed. Thus the exact two spectral windows above can select slopes using the angularly varying vector $X_q$ in place of a common translation. The source integrates the chosen slopes as an actual depth profile, then checks the metric, focal and foot values again including changes of $q$ itself. Its incoming ring-center fit is recovered from run $48552197661$, SHA-256 `58cec954b7c7eec1fa0eb1bbd4b4ebf3f2fc75936860baae80bb334bd2c5cd33`.

The independently evaluated whole disk under the depth clock retained its parent coefficients. At the terminal time the angular relative error was $1.12\times10^{-15}$, the full spectral error was $2.930972$, the focal ratio was $1.440102$, the ordinary rolling ratio was $1.384467$ and the opposite-center ratio was $.865558$. The peak of the metric was near $y=.40285$; the peak of the focal ratio was near $y=.75702$. This bank did not attain a joint decrease. The radial second difference of the nonzero trial clock disagreed with the evaluated jet by $7.90\times10^{-4}$ even after halving the difference step. These finite figures do not enclose the continuous surface.

The independent signed normal-support branch advanced to the material waist parameter $.17115349053$ on its original partial path. The largest reported three-entry spectral error across its prefix was $.06153380187$ on the held finite test. Its uncommitted support coefficients are the input to the physical squared-radius reconstruction; the terminal waist of the complete movie below is different.

### Integrating along the marked meridians with one common polar patch

There is a complementary spatial construction when the closed-latitude fit has a large radial metric error. On a regular annulus let $Q=X_y$ be the attained radial tangent, $G=F_{0,y}$ the one belonging to the fixed initial metric, and $k(y,t)\in[0,1]$ a smooth weight. Prescribe $L=(1-k)|Q|+k|G|$. Choose a two-jet-clamped nonnegative gate $w(y)$, positive away from the annular boundary, and a smooth vector predictor $U(y,u,t)$. For each material angle solve
$$
\Phi=L\frac{Q/|Q|+U+w b(u)}{|Q/|Q|+U+w b(u)|},\qquad
\int_{a}^{b_*}(\Phi-Q)\,dy=p(t).
$$
The vector $p(t)$ is shared by all meridians. The actual position is $X+\int_a^y(\Phi-Q)\,dr$. It equals the old world in the outer waist collar and the old polar patch translated by $p(t)$ in the inner collar. Regions with $k=1$ achieve the radial target pointwise in the continuous construction. The angular and mixed entries must be computed from this new position.

The endpoint Jacobian is $J=\int Lw(I-nn^T)/|Q/|Q|+U+wb|\,dy$, where $n=\Phi/L$. It is positive definite when the weighted directions do not all lie on one line. The endpoint chord $d(u)=\int_a^{b_*}Q\,dy$ gives the elementary necessary windows $|d(u)+p|\le\int_a^{b_*}L\,dy$. A common polar translation is selected inside their intersection while minimizing the largest predicted multiplier. Literal integration requires solving the three endpoint equations for every meridian. For a fixed meridian, write $a_0=Q/|Q|+U$ and subtract the fixed portions from the desired endpoint vector $d_*$. If $|d_*|<\int_{w>0}L$, the convex function $\int_{w>0}L(|a_0+wb|-|a_0|)/w\,dy-d_*\cdot b$ is coercive. This follows from dominated convergence on every escaping direction, since the absolute value of the normalized integrand is bounded by $L$. It therefore has a minimizer. If the distribution of $-a_0/w$ has no atoms, the derivative exists and gives the required endpoint equation; strict convexity holds when that distribution is not supported on one line. For a continuous regular meridian one must additionally keep $|a_0+wb|$ away from zero at every depth. The uniform regular branch can then be continued by the implicit function theorem.

Only the spatial two-jets of the old world and its reference are needed. In the expression for the second angular derivative, integrate $(D_Q\Phi-I)\partial_yX_{uu}+D_G\Phi\,\partial_yF_{0,uu}$ by parts. Its endpoint term at $y$ is $(D_Q\Phi-I)X_{uu}+D_G\Phi F_{0,uu}$; differentiating its two coefficient matrices uses only $Q_y,G_y,U_y,w_y,k_y$. The same endpoint term vanishes on both collars. Differentiating the endpoint equation determines $b_u$ and $b_{uu}$ using $J$. This gives the full spatial two-jet and remains valid by $C^2$ approximation when third derivatives do not exist. The implementation differentiates the predictor's fixed Fourier-polynomial representation independently of the sampled input. Its preferred direction aligns the radial tangent with the mixed target against the original angular row; the nonlinear geometric checks use the new angular row. No refit of the predictor or depth profile is allowed when checking the independent quadrature.

### A position correction on the complete disk from its two polar-frame rows

Write $L L^T=g$ in material coordinates, $A=L^{-1}DF$ with the two coordinate derivatives as rows, and $U=(AA^T)^{-1/2}A$. Of all orthonormal two-frames in three dimensions, $U$ minimizes the squared Frobenius distance to $A$. Its squared distance is $(\sigma_1-1)^2+(\sigma_2-1)^2$. At each fixed regular parent the Dirichlet problem with right hand side $U-A$ gives a displacement of one physical three-dimensional position. For any such $V$, the surrogate $\|A+L^{-1}DV-U\|_F^2$ majorizes the new pointwise squared distance to the Stiefel manifold, with equality at $V=0$. If $G_{uu}=g_{uu}$ and one elects to hold that angular row fixed, put $T=F_u/\sqrt{g_{uu}}$ and $Y=(F_y-g_{yu}F_u/g_{uu})/\sqrt{g_{yy}-g_{yu}^2/g_{uu}}$. The exact constrained squared distance is $(T\cdot Y)^2+(|P_{T^\perp}Y|-1)^2$; it vanishes precisely at all three desired Gram entries. Its half is exactly conformal Dirichlet energy minus the actual area density measured in the reference area units.

For the two-row physical correction both rows may change. For a simple signed principal curvature $k$ and contravariant principal material direction $v$ of current unit length, let $T=DF$, $g_F=TT^T$, $\beta=g_F^{-1}T F_{vv}$ and $n$ be the actual surface normal. A basis displacement $B(y,u)c$, $c\in\mathbb R^3$, has the exact differential
$$
\delta k=(B_{vv}-\beta^T dB)n\cdot c-2k\,dB(v)(T^Tv)\cdot c.
$$
This includes the change of the unit normal. It only uses the old actual two-jet. At a double principal value the two directional rows used for a proposal give candidate directions in the eigenspace; the independent physical prices must recalculate both eigenvalues. In our finite construction the scalar displacement fields are periodic in angle, have two zero jets at the waist, and have a common translation on the old polar patch. Displacements vanish over the complete initial cap at $t=0$. All real world tangents, both principal curvatures, both orientations of rolling feet and the full time-dependent comparison to the unchanged initial metric are repriced after moving the actual positions.

A second right-hand side projects the two physical singular values to $[\sqrt{1-\epsilon},\sqrt{1+\epsilon}]$, retaining their singular vectors. The squared distance is the sum of the squared scalar distances of the singular values to this interval. Every site already within the desired relative spectral band contributes zero physical load for this second choice. At a site with the prescribed angular speed, if $e$ denotes Dirichlet energy minus area, then $|Y-P_{T^\perp}Y/|P_{T^\perp}Y||^2=2e$. It follows that the absolute relative spectral error is at most $2\sqrt{2e}+2e$. Conversely a spectral error at most $\epsilon<1$ implies $e\le 1-\sqrt{1-\epsilon^2}$. Both statements are pointwise.

The first accepted common-patch meridian update moved the polar patch by $(-.00005852,-.00007423,-.02801920)$ at the terminal time. Its independent 17-time and intermediate-knot check returned terminal full relative spectral error $2.55217235$, compared with $2.93097147$ on the preceding independent depth-clock table. The new angular error is $.03253366$. The meridian closure residual is below $5.85\times10^{-17}$ on the terminal grid and the smallest endpoint Jacobian eigenvalue there is $.11463017$. The terminal focal ratio is $1.50697575$, ordinary ratio $1.42027167$, opposite-center ratio $.84734039$, mirror margin $.00982337$ and support $.09768712$. Thus the improved metric is paired with insufficient geometric thickness. The unique uncommitted positions are reproduced from the actual fitted direction, controls and ancestor coefficients in the attached workflow inputs.

The separate meridian tangent mixed-Hessian check returned relative error $2.26\times10^{-10}$. On the new world, halving the radial step gave first differences within $1.91\times10^{-8}$ and second differences within $5.04\times10^{-4}$. The angular FFT comparisons of first and second displacement derivatives on the fixed audit latitude gave $1.90\times10^{-4}$ and $.009361$. In particular its independently measured second-jet prices remain diagnostics, and the continuum isometry and reach of this new full cap are open.

### A whole-time correction through the attained support cap

The scalar computation at the attained waist parameter $.17115349053$ produced no accepted change of scalar coefficients or of the Cartesian cap. Initial-world and translation identities agreed within $1.61\times10^{-15}$. On the held material table the normalized squared-radius Gauss residual was $.730126$ and the signed focal proxy was $1.034779$. The actual direct Cartesian reconstruction with amplitude $1/16$ had three-entry error $.05749804$, but its tracked focal ratio was $1.006403$; the $1/32$ field still had focal ratio $1.005875$. The direct full amplitude had error $.630145$ and focal ratio $1.591795$. No reconstructed field was admitted as a new physical parent.

For a new whole-movie correction, use the actual support cap $X_*$ and its actual material waist $\Gamma_*$ as an interior phase. On the preceding segment use the original initial cap $X_0$ at $s=0$ and define the actual position
$$
X_s=(1-s)X_0+sX_*+h(y)[\Gamma_s-(1-s)\Gamma_0-s\Gamma_*].
$$
Here $h$ is one fixed quintic equal to one with two flat derivatives at the waist and equal to zero with two flat derivatives on the polar patch. The family $\Gamma_s$ interpolates the initial and attained planar support functions under their common arclength registration. The displayed correction therefore vanishes at both time endpoints. It installs the true material waist and matches its first two spatial jets without requiring the straight interpolation of two marked curves to have the right speed. The remaining segment goes from $X_*$ to the selected replacement waist. Four independent continuous time weights on the soft Cartesian displacement fix $X_0$ but allow $X_*$ itself to change. The last weight is a tent with its maximum at the junction. The actual failed scalar focal sites stay in every new spatial bank. This constructs and tests a different whole position family, including its initial segment; the sampled signed-support prefix is not being used as a continuous geometric certificate.

### Twelve physical frame steps and one literal position for the complete movie

Twelve accepted displacement steps on the common-patch meridian cap decreased the maximum relative error in all three Gram entries from $2.55248$ to $.753832$ on the held grid. On the independent grid of 21 uniform times together with the correction knots, the maximum was $.75288738$ and the largest focal ratio was $1.04978414$. The terminal focal ratio was $1.02165935$, the ordinary rolling ratio was $1.01822422$, and the opposite-center ratio was $.99970612$. The terminal Gram maximum was near $y=.09666$, $u=.02503$. The terminal angular error was $.22852914$. The original initial cap and the true terminal waist stayed fixed. Centered differences of the actual signed curvature and the oriented ball distances agreed with their analytic world derivatives within $4.1\times10^{-10}$ on the reported checks. These finite results narrow both gaps. The quantitative continuous goals remain open.

The meridian second-jet audit motivates freezing an explicit single Cartesian position. Use the original physical initial cap plus $(1-S(y))(\Gamma_t-\Gamma_0)(u)+S(y)p(t)$, where $S$ is a quintic transition with two flat end jets. A residual over $0\le y\le .982$ has 121 nonnegative Fourier coefficients and piecewise quintic Bernstein coefficients in $y$. Neighboring radial cells are constructed from the very same values and the first and second radial derivatives at their shared nodes. Explicit zero endpoint residual jets give the true waist and the translated original polar patch for every time. The angular and mixed derivatives are now obtained from this one Fourier polynomial. Between actual time knots the polynomial coefficients and polar translation are interpolated continuously. The analytical waist at each intermediate time is evaluated separately. This is a new fixed finite movie whose physical prices must be checked after transfer.

For a localized displacement $V=\sum B_jc_j$ use clamped $C^3$ spatial bases with value, two first rows and three Hessian rows near each active material site. In a reference-orthonormal direction $q$ define $T_q=q^T L^{-1}DF$ and $B_q=q^TL^{-1}DV$. The finite upper Gram inequality in $q$ is exactly $\|(2(T_q+B_q),\epsilon)\|_2\le 2+\epsilon$. The affine lower support is $|T_q|^2+2T_q\cdot B_q\ge1-\epsilon$. The actual updated eigenvalues are recomputed over all directions and both sampled sign tests. Focal and ordinary or opposite rolling derivatives are computed at the actual two endpoints, including reflected points. The old star-center support is recorded separately; it is a sufficient construction condition and does not enter the final definition of reach. Nonzero displacements leave the initial shape and both jets of the true waist fixed. The source for this construction restores the preceding uncommitted twelve-step coefficients by the verified native input saved with it.

### A pointwise rotation geodesic cannot provide the missing closed-surface time interpolation

Let $dF_t=R_t dF_0$ on a connected closed orientable material surface, where $F_0$ is a regular $C^2$ immersion and $R_t=\exp(tw(p)[n(p)]_\times)$ for all $t$ in a nontrivial interval. Here $w$ is the norm of the generator, continuous everywhere and $C^2$ on $w>0$, and $n$ is its $C^1$ unit direction there. Exact integrability at every time forces $w$ to be constant. Indeed the vector for the skew part $R_t^{-1}dR_t$ is
$$
t n\,dw+\sin(tw)\,dn-(1-\cos(tw))\,n\times dn .
$$
Where $dw\ne0$, use coordinates $(w,u)$. The coefficient of $t$ in the curl equation is $n\times F_{0,u}=0$, since $t$, $\sin(tw)$ and $1-\cos(tw)$ are linearly independent at fixed $w>0$. Thus $F_{t,u}=F_{0,u}$, so locally $F_t-F_0$ depends on $w$ only. Its $w$ derivative is
$$
(\cos(tw)-1)P_{n^\perp}F_{0,w}+\sin(tw)\,n\times F_{0,w}.
$$
For all times this is independent of $u$. The two vector coefficients are individually independent of $u$. Their cross product is the nonzero vector $|P_{n^\perp}F_{0,w}|^2 n$, by regularity. Therefore $n$ is constant along each connected regular level segment. Such a level is a regular curve mapped to a single spatial line. If $w$ were nonconstant, Sard's theorem on the positive range would give a nonempty positive regular level. On a closed surface each of its components is a circle, which cannot immerse in a line. This proves the claim. The extra $C^2$ assumption on the generator norm is used for the regular-value step. This result concerns the pointwise one-generator rotation interpolation. General time-dependent rotations and the physical Cartesian perturbations used above remain available.


### A single analytic position on each cap

Using the positions on the entire attained movie, define a common angular Fourier and radial quintic Hermite position, matching the waist and a regular central patch. This changes the world between knots. At the five transfer times the largest differences in position, radial derivative and second radial derivative were respectively $3.44\cdot10^{-5}$, $3.15\cdot10^{-4}$ and $9.69\cdot10^{-3}$. All three first-form entries and both signed principal curvatures were recalculated from this one position. Fourteen accepted world changes gave an independent finite whole-movie relative spectral error $.701812149405$ and largest focal ratio $1.023714747701$. At the terminal state the focal, ordinary contact and opposite contact ratios were respectively $1.009819679880$, $.998034392292$ and $1.000000000000$ to the shown precision. The shape retains its prescribed waist and both endpoint witnesses. The spectral tolerance and the whole-movie thickness bound remain open. A separate four-time-control interpolation through the earlier short attained prefix gave $.96337939$ on an independent spectral scan, with focal ratio $12.72333$; this interpolation fails the geometric threshold.

The unpublished input coefficients for the next change are the single-position archive $16413712365$, SHA-256 `d32021e630ef03ddb9e8ddc26c991f9414df68484259083936807f1fa79110c2`.

### An initial cap can move without spending the diameter margin of the two waist witnesses

Let $A_j$ be points of the original initial surface, and let nonnegative material weights $\lambda_j$ have sum at most one. They vanish on an open collar of the true waist. The new initial cap
$$
F_0'=F_0+V,\qquad V=\sum_j\lambda_j(A_j-F_0)
$$
lies in the convex hull of the original initial surface. Reflect the northern prescription on the southern cap. The complete original surface is reflection symmetric by construction, so the southern anchors also belong to it. It follows that $D'_0\le D_0$ for the entire changed initial sphere. This uses no estimate on $\operatorname{osc}V$. The two marked waist chord differences and the terminal long chord are unchanged. Thus the lower material bound $.621272299973$ still exceeds $.3D'_0$, and the lower bound $.314178960724$ from the terminal diameter still separates the two images. These statements concern the actual initial and terminal worlds of the new motion.

A nonnegative periodic tensor-product quintic spline with first and last three active radial columns removed, extended by zero outside a fixed annulus, gives two flat spatial jets at both ends. Each active tensor control is split among seven actual initial anchors. Coefficient row sums bounded by one suffice since the unsplit basis sum is at most one. The code tests the final coefficient sums as exact dyadic rationals. Its defining anchors are the evaluations of the original $F_0$ at specified material labels; numerical evaluations approximate those same points.

For fixed spatially uniform rotations $R_t$ on the northern cap, with $R_0=I$, install $V_t=R_t V$. The field is zero near the waist so its reflected southern extension has a common two-jet there. Writing tangents with spatial columns, the exact finite metric difference becomes
$$
G_t'-G_0'=G_t-G_0+2\operatorname{sym}[(DF_t R_t-DF_0)(DV)^T].
$$
The quadratic $(DV)(DV)^T$ cancels between the two actual Gram tensors. For a new finite change $dV$ of the shared displacement, the affine matrix $H_\mathrm{lin}=G_0'+2\operatorname{sym}[DF_0'(D dV)^T]$ is a lower bound for the new initial metric. At fixed $\epsilon$ the two inequalities $\epsilon H_\mathrm{lin}\pm(G_{t,\mathrm{new}}-G_{0,\mathrm{new}})\succeq0$ are affine sufficient conditions. The finite implementation exchanges signed directions at the actual time samples and reevaluates the full two eigenvalues on different samples. Actual curvature, ordinary rolling feet and opposite-center distances of the changed initial cap are tested along with the rest of the movie. The new target is its actual induced metric, and every future frozen refinement would refer to that same initial cap.


### Two positive material shears on the complete moved cap

Write $v=u/(2\pi)$. In native coordinates of one physical time slice, place the material label at
$$
Y=y+a_t(y,v),\qquad V=v+b_t(Y,v).
$$
Both fields vanish on open collars of the waist and pole, and both are zero at the initial time. Each field is a periodic angular quintic and clamped radial quintic spline with three zero boundary controls on both sides of the active annulus. Nonnegative derivative basis functions give lower bounds on $1+a_y$ and $1+b_v$ from adjacent control differences. Positive rational lower bounds at both endpoints of every affine time interval give positive lower bounds throughout. The first map is increasing on each radial fiber and the second on each angular fiber. Their composition $\Phi_t$ therefore defines a global material disk diffeomorphism. The reflected second cap uses the same material map; all three pieces still agree in the waist collar.

The new immersion is $F_t\circ\Phi_t^{-1}$. Comparing its full metric at $\Phi_t(q)$ with the fixed induced initial metric $H$ amounts to comparing the original $G_t(q)$ with $J^T H(\Phi_t(q))J$ at the native point $q$, where $J=D\Phi_t(q)$. This moves the metric calculation to known physical locations and preserves the actual images, focal radii, diameter and endpoint waist witnesses. For a simple generalized eigenvalue $\lambda$ with direction $e$ normalized in $J^THJ$, its material derivative is $-\lambda[(Je)^T(DH[\delta\Phi_t])(Je)+2(HJe)\cdot D\delta\Phi_t\,e]$. Both $DH$ and $H$ use the spatial two-jet of the very same initial immersion. Coarse positive-definite metric interpolation is only used for proposing maps. The acceptance calculation evaluates the original initial immersion after the map and the physical Gram matrix at its native point. This construction can reduce the registration part of the error. Any previously measured defect of geometric thickness belongs to the same unchanged images.
