# A fixed central radius in arclength and three spatial endpoint moments

The central material interval has length $6/5$. It joins the original noncircular waist to a long positional turn and then to the shallow, marked held disks. The construction below changes the intrinsic metric used in the seven-step Cartesian experiment. It also gives a way to close all three endpoint coordinates of a family of unit-speed meridians. The tangential and mixed Gram equations, regularity of the assembled surface, the global reach and the macroscopic motion still require a common solution.

## 1. One fixed metric on the entire material sphere

Use the original radian $p$ at both hard circles. In the registered core $0\le y\le1$ write $A=.58$, $B=.85$, $L=6/5$, $R_0=.825$. As in the shallow-cap construction, $R_1$ is the radius at the waist-facing tip of the positional turn, $v_0$ is the prescribed waist collar speed and $v_1=(18/25)/(B-A)$. Let $S_5(x)=10x^3-15x^4+6x^5$, $S_7(x)=35x^4-84x^5+70x^6-20x^7$. For $0\le y\le A$, put $x=y/A$ and define

$$
 b=L/A-(v_0+v_1)/2,\qquad
 m=v_0+(v_1-v_0)S_5(x)+140b x^3(1-x)^3,
$$

$$
 s=A\left[v_0x+(v_1-v_0)(5x^4/2-3x^5+x^6)+bS_7(x)\right],\qquad
 R=R_0+(R_1-R_0)S_5(s/L).
$$

Then $s_y=m$, $s(0)=0$, $s(A)=L$. Positivity follows from $b>0$ and $0\le S_5\le1$. The metric is $g=m^2dy^2+R^2dp^2$. Across the waist and the central junction, $R_s=R_{ss}=m_y=0$, with the two specified positive radial speeds. The sign of $K=-R_{ss}/R$ changes across the central midpoint in arclength.

For $A\le y\le B$ take $u=(B-y)/(B-A)$. Read the original 96-panel positional turn generated with length parameter $18/25$ about the radius $.90$ and top height $47/40$. Use one shared position, tangent and acceleration at each interior interpolation node. At $u=0,1$ prescribe tangents $v_1(B-A)(1,0)$ and $v_1(B-A)(0,-1)$ and zero acceleration. Interpolate each pair of endpoint triples by the unique quintic Hermite curve $\gamma=(r,z)$. The recorded intermediate positions and jets are the fixed binary rationals supplied to the interpolant. Each adjacent cell uses the same three pieces of data at its shared knot. Put $R=r$ and $m=|\gamma_u|/(B-A)$. The number $18/25$ specifies the parent design and the two exact boundary speeds. The positional interpolant supplies its own speed at every interior point.

For $B\le y\le1$, use the original decreasing planar radius $r_f(y)$, with $R=r_f$ and $m=-r_f'$. In particular $r_f(B)=.90$ and $r_f'(B)=-v_1$. This is the original positive smooth speed made from the two endpoint windows of widths $.025$ and $1/2048$. Its middle speed is fixed by integrating to the prescribed far radius, and the endpoint derivative agrees with that of the held planar collar. The spatial fold of this planar sheet is an isometry of the flat sheet. Attach the unchanged open waist, outer collars, reflected half and two static marked relief disks with their own induced tensors. These choices prescribe $g$ before varying any spatial coordinate. The registered family uses the same angle shift and rigid rotation on the moving halves as the original shell. The radial law and angle-independent component coefficients therefore define the same material tensor at every phase. The stored descriptor and shared turn table identify the numerical input. Point evaluations, the tabulation of the physical seed and their seam discrepancies are measured with floating-point arithmetic.

On the central interval the rotational comparison immersion has height derivative $\sqrt{1-R_s^2}$. Its two absolute principal curvatures are $|R_{ss}|/\sqrt{1-R_s^2}$ and $\sqrt{1-R_s^2}/R$. The accompanying rational check splits $s/L$ into 64 closed intervals. On $[a,b]$ the bounds $30b^2(1-a)^2$ for $S_5'$ and $60b(1-a)\max(|1-2a|,|1-2b|)$ for $|S_5''|$ give tests for $1-R_s^2>0$ and $R_{ss}^2<9(1-R_s^2)$. The other curvature uses $3R_0>1$. The program also tests the former waist necessary inequality with the new negative-curvature bound and records a true central $|K|$ witness at $s/L=1/4$. These tests concern the target and its rotational comparison. The actual waist and both held relief disks impose additional extrinsic data. For any exact embedding with the required reach, the two unchanged held disks give $D>74/25$, so the previous common necessary radius $\tau_*=37/125$ still applies.

## 2. A closed endpoint equation for unit-speed meridians

On an arbitrary bridge let $s$ be target arclength from $0$ to $\ell$, let $A_0(p),A_1(p)$ be the real registered endpoint positions, and put $d=A_1-A_0$. Choose a smooth unit field $U(s,p)$ equal to the required tangent on both fixed collars. Let $w(s)\ge0$ vanish on those collars, with $W=\max w>0$. Where the numerator stays nonzero put

$$
 T_\lambda=\frac{U+w\lambda}{|U+w\lambda|},\qquad
 P(\lambda,p)=\int_0^\ell\frac{|U+w\lambda|-1}{w}\,ds-\lambda\cdot d.
$$

At $w=0$ the integrand is $U\cdot\lambda$. The gradient is $\int T_\lambda ds-d$ and the Hessian is

$$
 H=\int_0^\ell \frac{w}{|U+w\lambda|}(I-T_\lambda T_\lambda^{\mathsf T})\,ds.
$$

Its quadratic form is positive in every direction when the active unit tangents do not all lie in one line. This includes a direct sufficient condition to solve the three endpoint equations with a periodic parameter. On the ball $|\lambda|\le r$ with $Wr<1$, take $k=3\int w^2 ds/(1-Wr)^2$. Differentiating the integrand of $H$ bounds the operator-norm variation of $H$ by $k|\delta\lambda|$. If $\lambda_{\min}H(0,p)\ge h>kr$ and $|\int U\,ds-d|<(h-kr)r$ on the entire circle, the gradient points strictly outward on the sphere $|\lambda|=r$. The minimum in the closed ball is interior and unique. The implicit function theorem gives periodic $\lambda(p)$ with the angular regularity of the data. Compactness supplies uniform bounds whenever the strict inequalities hold pointwise with continuous data.

Here is an explicit periodic starting family when $0<|d(p)|<\ell$. Put $n=d/|d|$, $\rho=|d|/\ell$, and choose a periodic orthonormal pair $e_1,e_2$ perpendicular to $n$. For example, project the terminal tangent onto $n^\perp$ when that projection is nonzero everywhere. For either chirality let

$$
 U_0=\rho n+\sqrt{1-\rho^2}\bigl(e_1\cos(2\pi s/\ell)
                 \mathbin{\pm}e_2\sin(2\pi s/\ell)\bigr).
$$

Its integral is $d$. With $w=1$, the smallest Hessian eigenvalue is $\ell\min(1-\rho^2,(1+\rho^2)/2)$. Suppose smooth joins from the two prescribed tangent fields to $U_0$ exist on two short strips. A sufficient choice is a normalized smooth convex blend where the two directions are uniformly separated from antipodal values. Replace $U_0$ by the prescribed tangent on the collars, make the joins on adjacent short strips, and change $w$ from zero to one there. The perturbation of the integral and of $H(0,p)$ is uniformly bounded by a constant times the total strip width. With the strict direction and capacity conditions on the compact circle this gives the preceding local root for sufficiently short strips. A given finite hard collar may use a different check. Tight curvature bounds can require considerably wider strips.

The resulting spatial map $X=A_0+\int_0^s T_{\lambda(p)}\,ds$ satisfies $X(\ell,p)=A_1(p)$ and $|X_s|=1$. Differentiating the same integral gives $X_{sp}=\partial_pT$, $X_{ss}=\partial_sT$ and $X_{pp}=A_{0,pp}+\int\partial_{pp}T$. Thus the boundary position equation also holds through two angular derivatives. The specified tangent field and its first derivatives fix the mixed and second radial traces. On any collar where that tangent is prescribed identically, integration from the corresponding known endpoint recovers the prescribed curve throughout the collar. A single periodic surface realizes all these traces. The remaining conditions in this chart are $X_s\cdot X_p=0$, $|X_p|^2=R(s)^2$ and the whole-surface physical requirements.

## 3. A finite common surface and a public experiment

The computation starts with the actual 37 Cartesian controls saved after seven changes on the previous metric. The spatial waist translations pass to both physical halves. It recomputes all measurements against the new frozen target and starts its new acceptance count at zero. On each of several odd equispaced sets of real material angles it reads the actual position and two derivatives of that spatial seed. In these finite rules the integration grid is uniform in $y$ over $[0,B]$. The weights of the interior tangent equations are $h m(y_i)$ and the endpoint vector is $h\sum_{i\ {\rm interior}} X_y(y_i,p)$. Source and periodic helical directions are tried. Each successful Newton solve records its minimum Hessian eigenvalue, minimum tangent numerator and endpoint residual. Denominator, degeneracy or line-search failures are retained as trial outcomes.

The finite tangent correction $Z_i=m_iT_i-X_{y,i}$ vanishes at the two end nodes. Give it centered interior slopes and zero end slopes. The integral of its piecewise cubic Hermite interpolant is $h\sum Z_i$, since the first-derivative terms telescope. A smooth scalar quintic times the remaining computed endpoint residual removes that residual from the position. The two endpoint position, tangent and second radial corrections are set to zero and shared by adjoining cells. At the angular nodes take the real trigonometric interpolant of each position, first and second radial correction, and use a quintic Hermite interpolant in $y$ on those common angular fields. This gives a concrete periodic $C^2$ spatial change on the core. The normalized-direction formula is exact in the analytic construction. Intermediate nodes and angular interpolation of the finite formula have measured radial Gram error.

For each selected seed and each new full Cartesian step the code reads both training meshes and all their phases. It records the three relative Gram components separately, the spectral error, both ordered normal balls at $\tau=.1D$, curvature and complete half-turn separation using the entire phase-zero diameter $D$. It also tests the fixed vector Laplacian and nonconstant compactly supported weak rows with the new $m,R$. A separate mesh and phase offsets check the selected complete bodies, both held components, all seam traces and repeated vertices. Each accepted step reports its actual generating controls. The descriptor, endpoint tables, acceptances, failures and independent readings are saved by the public run. Passing a finite search merit test supplies a candidate. A continuous space-time metric and rolling-ball certificate would be required to qualify the resulting shell.

## 4. Finite changes that keep all three endpoint integrals

A measured candidate can undergo further physical changes while keeping its meridional endpoints and controlling its radial speeds. The following construction also permits the complete waist to translate by a horizontal vector $a$. Fix interior meridional nodes, constant spacing $h$, and one original registered angle. Write $V_i^0$ for the existing spatial derivative there, take $s_i=|V_i^0|>0$, $t_i=V_i^0/s_i$, and let $m_i$ be the prescribed radial speed. Use positive varied speeds $\sigma_i=s_i\exp(\ell_i)$, varied vectors $v_i=t_i+P_i$, and weights $w_i>0$. The finite generator solves the three equations

$$
 h\sum_i\sigma_i T_i=h\sum_i V_i^0-a,\qquad
 T_i=\frac{v_i+w_i\lambda}{|v_i+w_i\lambda|}.
$$

Its convex potential is the finite version of Section 2 with $|v_i|$ subtracted in the numerator of each summand. For every nonsingular root put
$A_i=(I-T_iT_i^{\mathsf T})/|v_i+w_i\lambda|$ and $H=h\sum_i\sigma_iw_i A_i$. If $H$ is positive definite, any change in the true direction, speed or waist parameters has derivative

$$
 H\,\delta\lambda=-\delta a-h\sum_i\sigma_i(T_i\,\delta\ell_i+A_i\delta P_i),
 \qquad
 \delta(\sigma_i T_i)=\sigma_i\left[T_i\,\delta\ell_i+
               A_i(\delta P_i+w_i\delta\lambda)\right].
$$

At the original field $P_i=\ell_i=0$, $a=0$ and $\lambda=0$ solve the equations. Changing directions and the multiplier leaves the prescribed norm $\sigma_i$ at each of these interpolation nodes. A speed field proportional to $\log(m_i/s_i)$ therefore moves the radial Gram entry toward its true target where its coefficient is between zero and one. The dependent tangential and angular metric entries remain independent measurements.

To construct the complete candidate, start the position correction at $a$ on the waist. Integrate $Z_i=\sigma_i T_i-V_i^0$ exactly as in Section 3. Its total is $-a$. Subtract the smooth quintic multiple of the measured terminal closure residual before taking the shared radial and angular interpolants. Differentiating this *same* assembly, including the final endpoint correction, gives its six spatial variations in the original registered coordinates. The lower circle changes position by $a$ with its derivative traces preserved. Translating the entire attached open waist by $a$ glues those traces to the new core. The upper return and the two fixed disks keep their original positions. For the reflected and rotated copies use the same reflection and material-angle changes on all six derivatives, and rotate $a$ with the moving waist. This defines a periodic closed family of candidates on the original fixed target.

The numerical basis uses local radial functions at four locations, angular constant and first-harmonic speed changes, and Cartesian tangent changes through the second angular harmonic. The launcher can recover either the measured seven-change spatial field as an independent start on the new material or a complete later retimed surface from its actual saved parameters. At each real step it solves the three moment equations at every interpolation angle and takes the full spatial variation above. A centered finite check at two control directions tests all six traces and the fixed vector-Laplacian and compact integral rows. A finite speed-only step remains available when a derivative model fails its comparison. The true circumference, radial, mixed and spectral errors, the two ordered rolling balls, curvature, static welds and whole-image half-turn displacement are measured on each trial. On every phase cloud the inward-center diameter plus $2\tau$ supplies an additional necessary span. That span is compared to the diameter of the same phase, with $\tau=0.1D_0$ throughout. At a fixed pair of extremal centers its derivative includes both $\delta\tau$ and the derivative of the unit normals. Different material sample pairs can become extremal on replay. A successful reduced solve alone determines none of those global inequalities.
