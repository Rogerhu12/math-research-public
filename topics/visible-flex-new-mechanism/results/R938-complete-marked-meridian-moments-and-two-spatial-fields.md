# R938. Preserving the complete marked meridian displacement and length with a curvature bound

The following construction uses the R924 material, the zero-control R931 signed shoulder and its R936 angular-sector estimates. It replaces the entire saturated part of each selected meridian. Its applicability to the specified physical sector rests on five explicit interval inequalities in §2. The accompanying public program tests them on a closed rectangle. A run with unresolved cells establishes only the covered subdomains. The closed rectangle passed all five tests in the public run recorded in §2. The scope is the meridian construction below.

## 1. Three moments for the actual meridians

Keep the R931 physical endpoints and its common width $1/10$, with $\delta=1/2048+1/20,\ L=47/40,\ v_L=(1/20)/(L-2\delta),\ d=1-2v_L$. Work on $\sin\phi>0,\ |\cos\phi|\le.12$. The original height on $v_L\le v\le1-v_L$ is $Z=A_z+cv-4bv(1-v)$. Here the true horizontal chord has norm $h$, the vertical rise is $c$, and the unchanged R931 arclength root is $b=b(\phi)$. Its proved bounds give
$$
 .484<h<.514,\quad .70<c<.749,\quad .322<b<.44,\qquad H=hd .
$$
The lower $h$ uses the axial $y$-difference $>.503$ less the two errors $.65(.12)^2$. In the vertical plane of this chord, normalize all lengths by $H$. The horizontal displacement is then one and the vertical displacement is $m=c/h$. Set $k=4bd/h$. For the normalized horizontal coordinate $0\le x\le1$ the original vertical slope is $m+k(2x-1)$. In particular $a=k-m>0,\ b_+=k+m>0$; the endpoint tangent angles are $\alpha=-\arctan a,\ \beta=\arctan b_+$. Throughout this angular sector,
$$
 1.36<m<1.55,\quad 2.26<k<3.31,\quad R/H<.277,\qquad R=.121 .
$$
We retain the actual arclength of this same meridian,
$$
 L_0=\frac{a\sqrt{1+a^2}+\operatorname{arsinh}a
           +b_+\sqrt{1+b_+^2}+\operatorname{arsinh}b_+}{4k}.
$$
The original angle density is $\rho_0=ds/d\theta=\sec^3\theta/(2k)$ in these normalized units. Any positive density with the same three moments against $e(\theta)=(1,\cos\theta,\sin\theta)$ gives exactly the same arclength and both signed displacement components. Each integral is in the vertical plane oriented along the actual horizontal chord, so no global coordinate axis or tilt is omitted.

R722 §§1–2 and 4 use the positive definite moment Hessian and attainment in the interior of a convex moment domain. Here the moment functions are the two components of a circular arc after fixing mass, and the chord condition is essential. To see it directly, put $u_\alpha=(\cos\alpha,\sin\alpha),u_\beta=(\cos\beta,\sin\beta)$. Since $0<\beta-\alpha<\pi$, the convex hull of these unit directions over the arc is the part of the closed unit disk satisfying
$$
       y\cdot(u_\alpha+u_\beta)\ge 1+u_\alpha\cdot u_\beta .
$$
Indeed its two boundary pieces are precisely the designated unit arc and the straight chord between its endpoints. Strict disk and chord inequalities describe its interior.

## 2. Actual uniform radius test

Use the more demanding normalized constant $r_* =277/1000$, representing the density already assigned to all angles of the turn. The remaining mass and displacement are
$$
 M=L_0-r_*(\beta-\alpha),\quad X=1-r_*(\sin\beta-\sin\alpha),
 \quad Z=m-r_*(\cos\alpha-\cos\beta),\quad V=(X,Z).
$$
The five tests are strict positivity of
$$
 M,\quad M^2-|V|^2,\quad (u_\alpha+u_\beta)\cdot V-(1+u_\alpha\cdot u_\beta)M,
 \quad \rho_0(\alpha)-r_*,\quad \rho_0(\beta)-r_* .
$$
The verification source takes the *whole* rectangle in §1, including its boundary. It encloses $L_0$ monotonically in $m,k>0$. For the $k$ derivative pair the nodes whose slopes are $m\pm kt$, $0\le t\le1$, and use the increasing derivative of the convex function $\sqrt{1+s^2}$. For $m$ the slope-pair derivative is nonnegative because the function is even and convex. Square roots use directed integer endpoints on the $2^{-88}$ lattice. Twice halving the circular angle gives an alternating arctangent series, with the sign of its first omitted term. Three hyperbolic half-angle steps followed by $2\operatorname{atanh}$ give $\operatorname{arsinh}$ with a geometric tail bound. Each leaf retains a proven lower value for each of the five expressions. A single unresolved leaf prevents a whole-rectangle assertion.

The public proof run 46321189233, job 141529442819, at commit b063320332dac3d74d6bda759825cb89f645f071 completed at 23:03:53 UTC. It covered the entire closed rectangle in 148 accepted leaves, to maximum depth 11, with zero unresolved leaves. In the order displayed above, rigorous uniform lower bounds are the following numerators divided by $2^{88}=309485009821345068724781056$:
$$
 (425067945883524642535029228,\ 76683127675692965019967,\ 103302403418565915419107,\ 
 39666122165722235657779611,\ 3438807910456549807330563314).
$$
The complete ordered leaf stream has SHA-256 021484a0d12136156fcc9306a8f26f0ea8c70989902c73c51774dfc8f874ebc2. The result file has SHA-256 099c9c768313160bff54d5b8f3faabbdc64075f520f01d8663dbebc51f8686d3. The measured scientific verification time was 0.30862317900000136 seconds. [Public run](https://github.com/Rogerhu12/math-research-public/actions/runs/46321189233)

For the physical radius use instead $r=R/H<r_*$. Its residual moments are the displayed ones plus $(r_*-r)\int e$. This added vector lies in the same moment cone, so interior persists. More quantitatively $M^2-|V|^2$ cannot decrease when adding any $(m',v')$ with $m'\ge|v'|$ to a vector with $M>|V|$. The chord functional is linear and nonnegative on the added moments. Both endpoint reserves increase.

## 3. A smooth density equal to the original on both open ends

Suppose the five strict inequalities of §2 hold on the closed parameter rectangle, and let $g>0$ be any common certified lower bound, capped at one. Fix $\epsilon_\theta=\min(10^{-5},g/20000)$. Take $w=1$ within $\epsilon_\theta$ of either endpoint of $[\alpha,\beta]$, zero at distance at least $2\epsilon_\theta$, with a clipped order-seven smoothstep across each intervening transition. Prescribe the endpoint contribution $w(\rho_0-r)$. Here $\rho_0<28$ and $|\rho_0'|<410$ throughout the arc, by $k\ge2.26$ and $|\tan\theta|\le4.86$. It is positive on the support of $w$ by the two endpoint reserves. Removing its moments changes the residual mass and vector norm by at most $112\epsilon_\theta$ each. Before this removal $M\le L_0<5,\ |V|<5$. Thus the loss in the disk-square gap is at most $2240\epsilon_\theta+2(112\epsilon_\theta)^2$. The mass stays positive. Replacing the two endpoints in the chord test by $\alpha+2\epsilon_\theta,\beta-2\epsilon_\theta$ changes each unit direction by at most $2\epsilon_\theta$. The combined loss, including the mass removal, is bounded by $500\epsilon_\theta$. Both strict reserves survive. Thus the remaining vector $m'$ is strictly interior even for directions on this trimmed arc.

Choose the unique finite $\eta\in\mathbb R^3$ satisfying
$$
 \int_\alpha^\beta (1-w)e^{\eta\cdot e}e\,d\theta=m',\qquad
 \rho_1=r+w(\rho_0-r)+(1-w)e^{\eta\cdot e}.
$$
The potential $\int(1-w)e^{\eta\cdot e}-\eta\cdot m'$ has a positive definite Hessian, because the three functions $1,\cos,\sin$ are linearly independent on every open interval. For coercivity, consider a divergent sequence of $\eta$ with limiting normalized direction $z$. If $z\cdot e>0$ on an open subset where $1-w>0$, the exponential on a smaller fixed interval dominates every linear function. Otherwise interior on the trimmed cone implies $z\cdot m'<0$; the linear term goes to $+\infty$. These two cases prove existence and strict convexity gives uniqueness. The implicit function theorem gives smooth dependence on the physical parameters. Consequently $\rho_1$ matches $\rho_0$ on the prescribed endpoint neighborhoods and is strictly larger than $r$ everywhere, with the three moments unchanged.

Use an angular cutoff $\chi=1$ on the upper half-circle sector $|\cos\phi|\le .06$, zero for $|\cos\phi|\ge.12$ and on the lower half-circle. Use the clipped seventh-degree smoothstep between these values. Choose $0\le\lambda\le1$, and put $\rho_\lambda=(1-\lambda\chi)\rho_0+\lambda\chi\rho_1$. Every member is positive, has the same three moments, and equals $\rho_0$ near both real endpoints. Outside the specified sector use the original world.

## 4. The physical surface and the normal balls obtained

Starting at the actual $v_L$ point, integrate $H\rho_\lambda(\cos\theta,\sin\theta)\,d\theta$ in the horizontal chord and vertical coordinates. The horizontal component is strictly increasing. Expressing the new curve at each original horizontal position hence preserves the R931 horizontal graph exactly. Equality of displacement gives the original terminal location, equality of length gives the original terminal material arclength, and equality of the density on open neighborhoods gives the original two physical endpoint germs. Dependence on $\phi,\lambda$ is $C^2$, including the moving saturation edges and the boundary of the angular cutoff. The original unsaturated continuations, both Enneper boundaries, all other shell pieces, the marked stationary body and the R924 metric have their original definitions. Register each point by true arclength from the first marked end as in R931. The first meridian equation then holds exactly for every phase and angle, and the entire two-jets at both prescribed boundaries agree. The physical annulus is embedded because its unchanged horizontal projection has degree one and positive Jacobian.

For $\lambda=1,\ \sin\phi>0,\ |\cos\phi|\le.06$, the curvature is $1/(H\rho_1)<1/.121$ on the **whole saturated meridian** from $v_L$ to $1-v_L$, including the matching endpoint windows. The smooth turn is convex and its angle range is shorter than $\pi$. The positive angular-arclength measure comparison of R936 §2 therefore gives both full three-dimensional surface normal-ball inequalities of radius .12 in both orders between any two such points on that meridian. There is no separate length-compensation bump. The unchanged horizontal projection also retains the R936 far-angle comparison for its original central sources. The meridional inequalities concern every selected arclength, and do not bound the other principal curvature or all nearby different-angle normal-ball pairs. The transverse and circumferential Gram rows of the same R924 target are still required; an exact solution of all the shell conditions is open.

## 5. Two independent spatial fields and their derivatives at fixed material marks

In the interior of the saturated turn over $\sin\phi>0,\ |\cos\phi|<.06$, retain the entire target $g$, including its radial clock. Write $h$ for the horizontal chord unit vector, $j=e_z\times h$, $T(\theta)=h\cos\theta+e_z\sin\theta$, $e=(1,\cos\theta,\sin\theta)$. Here $H$ is the positive physical scaling of §1. Choose two real periodic fields $f,W$ with compact support in this open set, at positive distance from the two tangent-angle endpoints. A unit of $W$ is a transverse displacement of size $H$. Write
$$
 C=r+w(\rho_0-r),\quad B=(1-w)\exp(\eta\cdot e+f),\quad
 \rho=C+B,\quad d=\sqrt{\rho^2+W_\theta^2}.
$$
At every $\phi$ solve
$$
 \int_{\alpha}^{\beta}(d,\rho\cos\theta,\rho\sin\theta)\,d\theta=(L_0,1,m).
$$
The transverse displacement integrates to zero between the prescribed ends because $W$ vanishes on both end neighborhoods. At $f=W=0$ this is §3, and its $\eta$ derivative there is the strictly positive definite matrix $\int B e e^{\mathsf T}$. On compact angular support its smallest eigenvalue has positive infimum by continuity. The implicit function theorem therefore gives a locally unique periodic multiplier field for sufficiently small $C^2$ inputs, smoothly dependent on the input parameters for smooth test families. Outside the support use the multiplier already fixed in §3. Taking $C^2$ fields on normalized moving coordinates or restrictions of smooth functions gives joint $C^2$ positions when the fields have the required third derivatives of $W$ for two angular differentiations of $d$. For example take both fields $C^3$, as in the compactly supported powers used below. This regularity choice imposes no condition on the prescribed hard germs.

The physical position and its material label satisfy
$$
 Y=P_0+H\left[\int_\alpha^\theta \rho T\,dt+Wj\right],\qquad
 s=s_0+H\int_\alpha^\theta d\,dt.
$$
Hence $Y_s=(\rho T+W_\theta j)/d$ and $E=1$ exactly. The three moment equations recover the same final position and arclength. On both end windows $\rho=\rho_0,\ W=0$; integrating inward from the known right endpoint verifies the right germ as well. All six physical traces there therefore agree, including the mixed derivative at fixed $s$. At zero field the horizontal projection has strictly positive Jacobian. On compact support a sufficiently small $C^1$ perturbation preserves it. The map is unchanged near the boundary, and degree one then gives a single sheet on the entire annulus. The change can be carried by the same rigid phase and material-angle shift as the original shoulder.

For a parameter variation keeping $s,\phi$ fixed, put
$$
 p=(\rho/d,\cos\theta,\sin\theta),\quad
 A=\int Bp e^{\mathsf T},\qquad
 A\dot\eta=-\int Bp\dot f-\left(\int W_\theta\dot W_\theta/d,0,0\right).
$$
All integrals without limits in this display cover the whole angle interval. Set $\dot\rho=B(e\cdot\dot\eta+\dot f)$, $\dot d=(\rho\dot\rho+W_\theta\dot W_\theta)/d$. Then
$$
 \dot\theta=-d(\theta)^{-1}\int_\alpha^\theta\dot d,\quad
 \dot Y/H=\int_\alpha^\theta\dot\rho\,T+\dot Wj+(\rho T+W_\theta j)\dot\theta .
$$
The derivative of the unit tangent uses the projection orthogonal to $Y_s$ on the variation of $\rho T+W_\theta j$, divided by $d$, plus $(Y_s)_\theta\dot\theta$. Thus the length multiplier and the material registration enter every signed column. For $W=0$ and a density variation the formula becomes $H\int_\alpha^\theta\dot\rho(t)[T(t)-T(\theta)]\,dt$, with $\int\dot\rho e=0$. A transverse variation at that same base has $\dot\rho=0$ and gives $\dot Y=u j,\ u=H\dot W$. The fields therefore supply independent physical directions.

For example, put $b=Y_\phi\cdot j$ at fixed $s$, $h_\phi=\omega'j$. Positivity of the projected Jacobian implies $b\ne0$ since $\cos\theta>0$. The unnormalized Gram entries $F=Y_s\cdot Y_\phi,\ G=Y_\phi\cdot Y_\phi$ respond to the transverse variation by
$$
 \dot F=b u_s-\omega'\cos\theta\,u,\qquad
 \dot G=2b u_\phi-2\omega'(Y_\phi\cdot h)u .
$$
At any finite family of distinct interior marks, disjointly supported functions with $u=0$ and prescribed $u_s,u_\phi$ can prescribe these two infinitesimal readings there. This gives no continuous two-equation existence theorem. The numerical basis below is fixed and finite; the solver measures its own columns and residuals.

For sufficiently small fields supported on a fixed compact subset, both ordered .12-ball inequalities along each *common* saturated meridian persist. At zero field the .121 inequality gives a strict fractional reserve $1-.12/.121$ in squared chord length. For pairs at parameter distance at least a fixed positive number the compact set and unchanged embedding give a positive absolute reserve, preserved by $C^1$ closeness. For near pairs Taylor's integral formula for the unit-speed curve gives $|Y(s+t)-Y(s)|\ge |t|(1-K|t|/2)$ and $2|N(s)\cdot(Y(s+t)-Y(s))|\le Kt^2$, with the same two bounds when the source is reversed. A uniform curvature bound $K<1/.12$ holds in a sufficiently small $C^2$ neighborhood of the zero field, so a common near-pair interval suffices. All other angles are unchanged outside support. This argument does not certify the size of any particular finite input or different-angle normals over the continuum.

The public numerical consumer uses four density and four transverse coefficients in compact radial and angular windows. It splits the integration at the boundaries of all windows, solves the three multiplier equations anew for every angle and trial, and compares its eight implicit columns against a signed finite-addition check on fixed material labels. It measures $F/D$ and $G/D^2-1$ against the original R924 radius on two independently positioned grids. A bounded step must decrease the measured residual on each grid and pass its recorded curvature and ordered source-ball tests. The finite quadrature, finite angular difference and sampled pairs remain numerical observations. The remaining transverse equations on the full shoulder, different-angle and cross-piece pairs, and the whole closed-shell target remain open.
