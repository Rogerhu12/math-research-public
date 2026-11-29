# R862. Two marked meridian length obstructions and a full spatial equal-length input on the R860 shell

## 1. Physical clearance and an attained high point of the ideal shoulder

Use the R860 positive spatial graph, with $T=3/4$, $B=.0705$, $\epsilon=.002$, stationary top $-.45$, bottom $-.81$, $R_b=1.05$, and the newly defined positive outer continuation of R860 §6. In this section $z$ is the integral along the whole continuous meridian at its exact height root. R860's Cartesian spline, its finite angular projection, and every later candidate have separate positions. All decimal constants in the following strict inequalities allow the binary input constants used by R860. Write $h(p)=p/\sqrt{1-p^2}$. The inner and outer widths obey $w_i<.1385$, $w_o<.071$, $|p_i|\le P=.96$, $0<p_o<10^{-10}$, $|k_i|<2.93$, $|k_o|<1.1\,10^{-8}$. On the support of the inner kick the interpolation fraction $A$ is zero, and the kick has modulus at most $.1385(2.93)(.002)<.00082$. The corresponding outer bound is below $1.6\,10^{-12}$. Off the two kicks each $p$ is the original convex combination with the common middle slope $\lambda$.

If $\lambda\ge0$, the inner band has $p\ge-P(1-A)$ away from its kick. On the interval $2\epsilon\le v\le1-\epsilon$, $dv=(1-2\epsilon)dA$. Thus the negative height variation there is at most
$$
 w_i\int_0^1\frac{P(1-A)}{\sqrt{1-P^2(1-A)^2}}\,dA
 =w_i\frac{1-\sqrt{1-P^2}}P=.75w_i.
$$
On the complementary three $\epsilon$ of normalized length a negative slope gives $|h(p)|\le h(.961)<3.49$. The middle has no decrease and the entire outer negative variation is below $.071 h(1.6\,10^{-12})<2\,10^{-13}$. Consequently every point has $z\ge -9/16-.1385(.75+.006\cdot3.49)-2\,10^{-13}>-.670$.

If $\lambda<0$, the total **increase** after the inner band is at most $.071 h(1.02\,10^{-10})<10^{-11}$. Every point after the inner band thus has height at least $z_1-10^{-11}$, where $z_1>-.450000021$. On the first $\epsilon$ of the inner band the slope differs from $p_i$ by at most $.00082$. If $p_i\le0$ the total possible increase on that subinterval is below $.1385\epsilon h(.00082)<3\,10^{-7}$, and the rest of the inner band is nonincreasing. Comparing any point to the exit gives the bound $z\ge z_1-10^{-11}-3\,10^{-7}$. If $p_i\ge0$ the possible decrease in that first interval is below the same $3\,10^{-7}$, starting at $z_0\ge0$. On the remainder $p=(1-A)p_i+A\lambda$ decreases and changes sign at most once, from positive to negative. Its height minimum is at one of the two endpoints. This proves the same uniform $-.670$ lower bound for every angle, including $p_i=0$. The Enneper disk has $z\ge-9/16$ and the R860 positive outer collar has $z\ge-.450000021$. The fixed lower disk, including its markers, has $z\le-.81$. Every active-to-bottom distance exceeds $.140>2\tau$, $\tau=.068$. For each ordered pair in this class both radius-$\tau$ tangent balls consequently exclude the other point, for either unit normal. A finite representative having a separate uniform lower height error of at most $.003$ against this ideal image still gives distance above $.137$. No such approximation bound is presumed for the R860 solver.

On the high axis the true initial tangent has $p_i=.96$, $z_0=9/16$, $\rho_0=39/64$, and $\xi$ is radially outward. Before reaching the lower endpoint the slope must pass through zero. With $b=.0705(1-.004)$, the proven planar meridian curvature bound $|p_\ell|\le b^{-1}$ gives up to that first zero
$$
 \rho-\rho_0\ \ge b P,\qquad z-z_0\ \ge b\int_0^P h(p)\,dp=b(1-.28).
$$
The second inequality follows by integrating $h(p)\ge b h(p)|p_\ell|$ on the positive segment and using the total variation of its primitive. Thus the *same attained point* has $\rho>.6767$ and $z>.61305$. This alone determines neither its distance to the other whole shell nor the diameter.

## 2. A necessary amount of additional vertical variation

The following argument uses the two physical reflection axes. Suppose that their actual marked meridians stay in the corresponding vertical half-planes and have nondecreasing projected radius from $39/64$ to $R_e$. They start at heights $\pm9/16$ and end at $z_1=-.45-SM$, where $0<SM<2.1\,10^{-8}$. Both have the same length in every rotational metric $m(t)^2dt^2+D(t)^2d\phi^2$ using these labels. The high axis has length at least its chord
$$
 L_h\ \ge\ \sqrt{(R_e-39/64)^2+(z_1-9/16)^2}>1.09,\qquad
 .430<R_e-39/64<.432 .
$$
The taper's stationary convex closure has a continuous lower graph on this radial interval. Every point of that lower graph belongs to the fixed stationary surface and is at height at least $-.810025$. The small markers are inside $\rho<.25$. The low axis starts above this graph and, in an embedded shell, cannot meet or pass through it. This also works for a nondecreasing radial parametrization with stationary radial intervals since comparison is made at the continuously varying radius. If its height first decreases and then increases throughout, its total vertical variation is at most
$$
 -.5625+.810025+z_1+.810025<.60755 .
$$
Its length is bounded above by its horizontal variation plus vertical variation and is below $1.040$. Therefore a monotone projected low axis with just this one valley cannot form a marked isometry. More quantitatively any such monotone projected axis of a solution must have $TV(z)>1.09-.432=.658$; its excess over the largest single-valley allowance exceeds $.0504$. For hard endpoint slopes of opposite signs this forces extra vertical turns. A deformation can instead break these reflection conditions or create radial reversals, in which case this one-dimensional necessity does not apply as stated. The lower graph argument uses only disjointness and the true endpoints. It does not replace reach or the full two-phase Hausdorff comparison. At tolerance $\eta$ in normalized Gram operator norm one has $L_l/L_h\ge\sqrt{(1-\eta)/(1+\eta)}$ for $0\le\eta<1$, so the strict numerical gap persists at $\eta=10^{-6}$.

For the exact ray at $\sigma=\pi/2$, $\lambda>0$. At zero trial slope the inner bend contributes a nonpositive integral (strictly negative near its foot); the positive outer contribution is less than $10^{-11}$ while the required rise exceeds $.1124$. Monotonicity of the true height integral proves the assertion. Outside the first inner kick, which leaves $p<0$ at this angle, the inner slope increases from $-.96$ to $\lambda$ and crosses zero once, and the middle is positive. Only the outer kick can create additional negative height variation, less than $2\,10^{-13}$. Adding twice that error to the preceding one-valley bound still excludes the ideal seed as an isometry. This last inference refers to the actual rigid labels on the two axes. The ideal clocks respect each axial reflection: their endpoint maps and scalar transition coefficients commute with the reflection, and the inner and outer labels coincide there. The numerical Cartesian family permits further height turns, radial folds and nonsymmetric columns.

## 3. Full three-dimensional directions involving the exact outer material

Let $0\le t\le1$ be the whole moving annulus from the Enneper interface to the stationary rim. Use the actual exact positive $W(d)$ of R860 §6, including its mass normalization $A$, on the outer part $t\ge t_0$, where $d=\delta(1-t)/(1-t_0)$. Set $b(t)=tW(d)$ on this part and $b(t)=t v$ on the inner part, with $v=W(\delta)>0$. The factor is continuous and positive in the open interval and vanishes at both ends. No derivative of $W$ is required below. Let $M_{ij}=\int_0^1 b(t)t^{i+j}dt$, $0\le i,j\le1$. The Gram matrix $M$ is positive definite. For a polynomial $p$ define its projected value $p^\circ=p-c_0-c_1 t$ by solving $M c=(\int bp,\int btp)$. Put
$$
 B_p(t)=\int_0^t(t-u)b(u)p^\circ(u)\,du .
$$
The two null moments yield $B_p(1)=B_p'(1)=0$, and $b(0)=b(1)=0$ supplies zero second traces at both hard ends. Equivalently $B_p(t)=\int_t^1(u-t)b(u)p^\circ(u)du$, which is stable in the true deep collar. For degree $n$ take every $2,\ldots,n$ Legendre (or Chebyshev) input; modulo the two moments they are independent. Multiply these rows by *every* real Fourier mode through the selected angular cutoff and each of the three Cartesian vectors. Each row and its three component directions have literal radial first and second derivatives $B_p'=\int_0^t bp^\circ$, $B_p''=bp^\circ$, with ordinary angular derivatives of its actual trigonometric factor. The hard disk, marked outer face and their complete material two-jets stay fixed. The cusp-free positive continuation, the two moment coefficients, and its enclosing integrals have their own source and cost identities.

These levels are $C^2$ dense in periodic Cartesian perturbations with zero traces of radial orders 0, 1, 2 at both ends. For a smooth finite angular component take its continuous radial second derivative $g$ with $g(0)=g(1)=0$ and $\int g=\int tg=0$. The functions $bg/(b+\epsilon)$ converge uniformly to $g$: split the two short ends where $g$ is small from a compact interval where $b$ has positive minimum. Approximate $g/(b+\epsilon)$ uniformly by a polynomial. The two moment errors then tend to zero and $M^{-1}$ is fixed, so subtracting the two polynomial coefficients preserves uniform convergence of $bp^\circ$. Integrating twice proves convergence including the hard endpoint data. For a general $C^2$ perturbation first convolve in angle with finite Fejér kernels; convergence is uniform in every derivative of total order at most two, and all endpoint traces are preserved. For that fixed finite angular space the one-dimensional construction applies coefficient by coefficient. This proves approximation in unweighted $C^2$ on the *entire* compact annulus. It supplies no uniform inverse for the nonlinear isometry equations.

## 4. Exact total length and its synchronized material clock

Take a single physical Cartesian seed $(U(t,\phi),z(t,\phi))$, including any of the new three-dimensional perturbations of §3. No projection, quadrature or old stiffness matrix is treated as exact transfer of another representative. Suppose that $|U_t|$ has a strictly positive minimum. Choose a nonconstant real smooth height direction $c(t)$ supported strictly between the two rigid ends, with $c(0)=c(1)=0$. In particular it may be chosen to generate the additional turns in §2. Write
$$
 V=(U_t,z_t+a c'),\quad v=|V|,\quad H(a,\phi)=\int_0^1 v\,dt,\quad
 H_{aa}=\int_0^1 |U_t|^2(c')^2/v^3\,dt>0 .
$$
Since $H(a,\phi)\ge |a|\int|c'|-\int|z_t|$, the function is coercive. For any design length $L_*>\max_\phi H(0,\phi)$ the positive branch $H(a(\phi),\phi)=L_*$ is unique and $H_a>0$. At a later solver station any already selected branch is admissible on its uniform $H_a\ne0$ domain. Positivity of the tangents and compactness of the angle give a regular periodic solution. When a chart guard fails, retain the original Cartesian candidate and its full uneliminated three Gram rows. A failed chart confers no geometry or isometry qualification.

Let $m(r)>0$ be the chosen material speed, $\ell(r)=\int_0^r m$, $\ell(1)=L_*$. At the design step a strictly interior positive change of $m$ can increase its total while leaving all hard traces unchanged. Once the designed $g$ is frozen only this same $L_*,m,D$ may be used. For the first case choose $m$ with the speed and first radial derivative of the hard end traces. Define $s(t,\phi)=\int_0^t v(u,\phi)du$, using the actual periodic $a(\phi)$, and let $T$ solve $s(T,\phi)=\ell(r)$. The physical surface at material labels is
$$
 F(r,\phi)=f(T,\phi),\qquad f(t,\phi)=(U(t,\phi),z(t,\phi)+a(\phi)c(t)).
$$
The inverse has positive radial derivative. Its full values through second order are
$$
 T_r=m/v,\quad T_\phi=-s_\phi/v,\quad
 v T_{rr}=m'-v_t T_r^2,\quad
 v T_{r\phi}=-(v_\phi+v_t T_\phi)T_r,\quad
 v T_{\phi\phi}=-s_{\phi\phi}-2v_\phi T_\phi-v_t T_\phi^2 .
$$
Here $s_\phi,s_{\phi\phi}$ include derivatives of $a$. Ordinary composition gives all six world traces, for instance
$F_{r\phi}=f_{t\phi}T_r+f_{tt}T_rT_\phi+f_tT_{r\phi}$ and
$F_{\phi\phi}=f_{\phi\phi}+2f_{t\phi}T_\phi+f_{tt}T_\phi^2+f_tT_{\phi\phi}$.
For a merely $C^2$ family with positive speed, integration by parts removes the apparent third derivative. At fixed upper coordinate $u$, with $n=f_t/v$, $P=I-nn^T$, one has
$
 s_{\phi\phi}(u,\phi)=[n\cdot f_{\phi\phi}]_0^u+\int_0^u\left( |P f_{t\phi}|^2/v-(P f_{tt}/v)\cdot f_{\phi\phi}\right)dt .
$
Prove the identity for smooth families by differentiating twice and integrating $n\cdot f_{t\phi\phi}$ once. Smooth approximation in $C^2$ with a common positive speed bound passes the identity and its continuous right side to the limit. Polarization gives the corresponding mixed formula for the source parameters and $a$. Apply first at fixed $a$ to obtain $H\in C^2$ and hence $a(\phi)\in C^2$, then to the resulting full $f$ to obtain $s_{\phi\phi}$ for the same surface. Equality of $H$ to the same constant around the entire ring makes $T_\phi=T_{\phi\phi}=0$ at both ends; $T_r=1,T_{rr}=T_{r\phi}=0$ there by the hard speed and its derivative. This proves both rigid material two-jets in the same world coordinates. The first normalized Gram is identically one in this ideal chart. The two independent remaining tests are $F_r\cdot F_\phi$ and $|F_\phi|^2-D(r)^2$. Positive projection, determinant, both signs of the curvature forms and normal balls, complete diameter, stationary markers, both true phase images and the whole infinite collar still need actual qualification.

At fixed parameter values on a differentiable branch, for any true three-component source direction $\dot f^0=(\dot U,\dot z)$ and design direction $(\dot m,\dot D)$ one has
$$
 \dot a={\dot L_*-\int_0^1 V\cdot\dot f_t^0/v\,dt\over H_a},\qquad
 \dot f=\dot f^0+(0,0,c\dot a),\qquad
 \dot T={\dot\ell-\int_0^T V\cdot\dot f_t/v\,dt\over v},\qquad
 \dot F=\dot f+ f_t\dot T .
$$
Differentiation at fixed actual $(r,\phi)$ gives the two remaining Gram responses, both full curvature forms and the physical pair rows. At a piecewise $C^2$ internal knot the physical two-jets agree; derivatives of a nodal curvature read with respect to a moving knot need actual one-sided derivatives when the third traces differ. The continuous density theorem and regular exact chart do not identify a tolerance-stopped per-angle Newton result with a single finite surface. A numerical implementation must specify a single periodic angle function, a single monotone radial inverse (or certified integral/implicit errors), preserve all three physical Gram residuals, and record the same-label six-jet transfer and the original unaltered physical qualification. The original R791 unit-speed endpoint construction and R855 balanced raw-ray length computation do not contain the marked-axis variation test, this true-$W$ complete Cartesian space, or the synchronization on the actual two-hard-jet physical material here. R860's original cost and source remain its own.

## 5. An all-angle initial branch at the original length

Keep the R860 frozen *initial* rotational material, prior to any design updates. Replace the central shoulder by a new spatial seed while fixing the two hard surfaces and the strictly positive continued collar. Set $x=t/t_0$, $h=1/4096$, $a=e^{i\phi}$, $b=T^3/3$, $A=R_e-T$. The actual endpoints and full spatial chord are
$$
 P_0=(Ta-ba^{-3},T^2\cos2\phi),\qquad P_1=(R_e a,z_1),\qquad D=P_1-P_0 .
$$
Let $A_j=(F_{\rm hard})_x$, $B_j=(F_{\rm hard})_{xx}$ at each of these endpoints. Write $u=t_0\,{\rm RATE}$, $v_0=t_0\,{\rm OUT}$ with $\mathrm{OUT}=S\delta/(1-t_0)$ as the exact rational in the R860 corrected common source. The two horizontal rows are $A_0^h=u(a-T^2a^{-3})$, $B_0^h=-2Tu^2a^{-3}$, $A_1^h=v_0a$, $B_1^h=0$. The vertical components are $2Tu\cos2\phi$, $2u^2\cos2\phi$, $v_0v$ and $-v_0^2v_1/S$, respectively, using the exact same binary-rational mother $v,v_1,M$.

Put $\chi_0=1-S_5(x/h)$ and $\chi_1=1-S_5((1-x)/h)$ with clamped quintic. Define
$$
 C=\frac{D-\frac h2(A_0+A_1)-\frac {h^2}7(B_0-B_1)}{1-h},\qquad
 V=(1-\chi_0-\chi_1)C+\chi_0(A_0+xB_0)+\chi_1(A_1+(x-1)B_1),\qquad
 f=P_0+\int_0^xV .
$$
The two end integrals of $\chi_j$ equal $h/2$, and the first moments of the signed end distances are $h^2/7,-h^2/7$. Hence $f(1)=P_1$ exactly. Its first two radial derivatives and differentiated angular traces equal the hard traces. This is a single explicit piecewise-polynomial primitive, finite in angle.

The following estimates control both entries of the planar determinant. From $.290<A<.291$, $b=.140625$, the cut slope and height bounds, and $t_0$ the binary64 literal for $.82$ regarded as an exact rational,
$$
 |D^h|<.432,\quad |D|<1.102,\quad |(D^h)_\phi|<.72,\qquad
 |A_0|<.77,\quad |A_1|<.045,\quad |B_0|<.61,\quad |B_1|<10^{-8},
 \qquad |(A_0^h)_\phi|<1.33,\quad |(B_0^h)_\phi|<1.10 .
$$
For example $|D|^2\le.432^2+1.012501^2$, $|A_0|=u(1+T^2)$, $|B_0|\le2u^2\sqrt{1+T^2}$. At the outer end $|(A_1^h)_\phi|<.045$, $(B_1^h)_\phi=0$. The constant-vector formula gives $|C-D|<1.52h$, $|C^h-D^h|<.85h$, $|(C^h-D^h)_\phi|<1.42h$. Subtracting $D$ from the velocity and integrating gives
$$
 \int_0^1|V-D|dx<4.60h,\qquad
 |f_\phi^h-(P_0^h+xD^h)_\phi|<4.31h .
$$
Indeed each end contribution has norm at most $h(|A_j|+h|B_j|+|C|)$, with the same formula for the horizontal angular derivatives. This gives $\int |V|<1.104$ and $f_z>-.564$ everywhere.

For the straight homotopy $U=P_0^h+xD^h$, the dot product of $Aa+ba^{-3}$ with $(T+xA)a+3(1-x)ba^{-3}$ gives
$$
 \det(D^h,U_\phi)\ge(A-b)[T+xA-3(1-x)b]>.048 .
$$
On $h\le x\le1-h$ its difference from $\det(C^h,f_\phi^h)$ is at most $h(.85\cdot1.172+.434\cdot4.31)<2.88h$. In an endpoint band compare with
$$
 \det(\chi_j A_j^h+(1-\chi_j)D^h,(P_j^h)_\phi).
$$
The actual hard determinants are $uT(1-T^4)>.25$ and $v_0R_e>.043$. The straight-velocity endpoint determinants exceed $.048$. The first argument differs from $V^h$ by at most $(.85+.61)h$. The second differs from $f_\phi^h$ by at most $1.34h$, by integrating from its own exact endpoint using $|V_\phi^h|<1.34$. Since $|(P_j^h)_\phi|\le1.172$ and $|V^h|<.771$, the determinant error is below $2.75h$. The actual determinant therefore exceeds $.042$ on all three regions. The two nested simple positively oriented boundary curves and degree one give a globally regular injective annular projection. A vertical deformation preserves this projection.

Set $c(x)=64s^3(1-s)^3$ on $s=(x-1/8)/(3/4)\in[0,1]$, with zero extension. It is nonnegative, $C^2$, and of total variation two. The positive root of
$$
 \int_0^1|V+c'(x)\,a(\phi)e_z|dx=L_*,\qquad L_*=\operatorname{binary64}(1.52)
$$
exists at every angle by the strict $1.104$ bound. The inequality $H(a)\ge2a-\int|V_z|$ gives $a<1.3121$. The corrected true R860 target has $\int_0^{t_0}m=L_*$ exactly. Use precisely this scalar in both the root and its synchronized material clock. Section 4 then preserves both true hard $t$-jets and gives the entire prescribed radial Gram row. The height stays above $-.564$. On the untouched positive outer collar the target radial speed is already its actual speed; the same outer arclength is added on every meridian, and the synchronized clock there is the identity. The central-to-actual-bottom distance exceeds $.246$ for the two ordered balls. The $C^2$ surface has the original projected disk and closed lower body. The short end widths carry no asserted principal-curvature bound. The other two Gram equations, actual reach and both full-image displacement quantities remain to be assessed for this new surface.


## 6. Two marked physical axis profiles on the original unselected material

This section keeps the initial R860 cut and the common outer collar of §5. In the completed R860 run the final 439-control stage failed its independent Jacobian check, and both `material_selected` and `fixed_design` are null. The paid angular meridian measurements supply shape coefficients, with their original labels. The initial material is an explicit choice for this new boundary-value problem.

**The direct chord has a curvature obstruction even with broad shoulders.** Write $S(y)=10y^3-15y^4+6y^5$. For any $0<h\le1/3$ use the chord of §5 and the same nonnegative height bump supported on $[1/8,7/8]$. On the high symmetry axis evaluate at $x=3h/8$. At this point the bump and both its first two derivatives vanish. The actual axis curve is planar. The angular tangent there is horizontal and perpendicular to its vertical plane, so the signed plane curvature is the normal curvature up to orientation. A subsequent regular meridian reparametrization leaves this curvature unchanged.

In the radial-horizontal/vertical coordinates put $(a,z)=A_0+xB_0$, $(b,w)=C$, where $C$ is the §5 vector. Direct substitution, allowing the native binary inputs, gives
$$
 .169<a<.216,\quad .737<z<.800,\quad .386<b<.657,\quad -1.77<w<-1.012 .
$$
Indeed $a=u(1-T^2)-2Tu^2x,\ z=2Tu+2u^2x$. The two components of $C$ come from §5 using $D_\rho=R_e-39/64,\ D_z=z_1-9/16$ and $0<h\le1/3$. The lower radial bound follows already from $D_\rho-(A_{0,\rho}+A_{1,\rho})/6>.386$ and $B_{0,\rho}<0$; the upper uses $D_\rho+h^2|B_{0,\rho}|/7$ divided by $1-h$. The vertical bounds use $D_z< -1.0125$ and the maximal two endpoint contributions at $h=1/3$. Set $s=S(3/8)\in(.27,.28)$ and $S'(3/8)>1.64$. The actual velocity is $(P,Q)=(1-s)(a,z)+s(b,w)$. Its derivative is $(1-s)B_0+h^{-1}S'(3/8)(b-a,w-z)$. Thus
$$
 .225<P<.340,\quad .035<Q<.312,\quad P'>.47,\quad Q'<-8.11.
$$
Hence $|PQ'-QP'|/(P^2+Q^2)^{3/2}>.225\cdot8.11/(.340^2+.312^2)^{3/2}>18.5>1/.068$. This rules out the indicated chord inputs, including their positive length roots and $h=1/3$.

**A different spatial primitive.** Retain the broad $h=1/3$ horizontal projection $U=a(x)e^{i\phi}+b(x)e^{-3i\phi}$ and put $\rho=a+b$. Both marked axes use this same increasing projected radius. Write $C_0,C_3$ for the two real angular coefficients of $C^h$ and $a_3,b_3$ for the $e^{-3i\phi}$ coefficients of $A_0^h,B_0^h$. The formulas in §5 give $C_3>0$ and $b(0)+hC_3<0$. In the inner interval $b(x)\le b(0)+hC_3$, and thereafter $b$ is nondecreasing to zero. Throughout,
$$
 a'\pm b'\ \ge\ \min\{C_0\pm C_3,u(1-T^2)-h|b_3|,v_0\},\qquad
 a(x)+3b(x)\ge T+3[-T^3/3-h|a_3|/2-h^2|b_3|/7].
$$
Here the minimum in the first inequality can equivalently include both $C_0-C_3$ and $C_0+C_3$. In particular $C_0-C_3>(.149-.813/6-.365/63)/(2/3)>.011$, the second right side is above $.17$, and $v_0>.04$. The determinant of $(U_x,U_\phi)$ is affine in $\cos4\phi$, with endpoint values $(a'+b')(a-3b)$ and $(a'-b')(a+3b)$. It is above $.0013$. Both boundary curves are the prescribed simple nested curves. The degree of the annular projection and this strict determinant give global injectivity.

At $\rho_0=39/64,\rho_1=R_e$ use two genuine spatial height profiles $H_+,H_-$. The new central surface is
$$
 \left(U,\ \frac{1+\cos2\phi}{2}H_+(\rho)+\frac{1-\cos2\phi}{2}H_-(\rho)\right).
$$
Set $H_\pm(\rho_0)=\pm T^2,\ H_\pm(\rho_1)=z_1$. The first radial slopes at these ends are $\pm 2T/(1-T^2),v$ and their radial derivatives are $\pm2(1+T^2)/(1-T^2)^3,-v_1/S$. Consequently the chain rule with the displayed $\rho(x)$ recovers *both* original hard position traces through their two radial derivatives and all their angular derivatives. Each height is one scalar function of the actual radius. All intermediate angles interpolate the two true profiles rather than independent radial fits.

For ideal continuous profiles take the R860 exact $p$-height roots at the marked axes, $H_\rho=p/\sqrt{1-p^2}$. Their normal curvatures on the raw barrier are $|p_\rho|\le 1/[.0705(1-.004)]<14.25$. This includes the former witness $x=3h/8$. At arbitrary angles the determinant just proved is unchanged. All heights are above $-.670$ by §1. A positive height bump preserves that lower bound. A material reparametrization preserving the image also preserves the whole-image lower bound and the curvature at the same spatial point.

Here is an all-angle length margin for this ideal two-axis surface. Write $D=\rho_1-\rho_0\in(.430,.432)$ and $J(p)=\sqrt{(1+p)/(1-p)}$. On the high axis $\lambda_+<-.91$, since otherwise everywhere $p>-.910001$, including the two tiny kicks, and $\int H_\rho\,d\rho>-.432\cdot2.20>z_1-9/16$. On the low axis $\lambda_->0$ by §2. The identical widths obey $.138<w_i<.1385,\ .0705\le w_o<.071$, and $D-w_i-w_o<.224$. In the central portion of each ramp $dv=(1-.004)dA$. In its complement, of normalized length $.006$, use $J(.961)<7.2$. By monotonicity the inner contributions to $\int J(p_+)d\rho$ and $\int J(-p_-)d\rho$ are at most
$$
 w_i(1.38+.006\cdot7.2),\qquad w_i(2.10+.006\cdot7.2).
$$
The first constant bounds $\int_{-.91}^{.96}J(p)dp/1.87$, the second $\int_0^{.96}J(p)dp/.96$; an antiderivative is $\arcsin p-\sqrt{1-p^2}$. On the middle their integrands are bounded by $.218$ and $1$, on the outer portions both by $1.000000001$. Using $\sqrt{1+H_\rho^2}\pm H_\rho=J(\pm p)$ gives the marked lengths $\mathcal L_+<1.335,\ \mathcal L_-<.706$. For each angle $|U_x|\le \rho'+2(-b')_+$, and convexity of $\sqrt{(\rho')^2+z_x^2}$ in $z_x$ applies with the same two angle weights as the height. Therefore
$$
 \sup_\phi \mathcal L(\phi)
 \le \max(\mathcal L_+,\mathcal L_-)+h|a_3|+2h^2|b_3|/7<1.44< L_* .
$$
The additional term follows by integrating the negative part of $b'$ in the inner band. On the rest $b'\ge0$. Section 4 now gives a positive-height, synchronized full-angle chart at the original length, including the true positive collar. Its punctual mixed and angular Grams, intermediate-angle principal curvatures, both ordered normal balls away from the bottom class, common diameter and whole-image movement are separate requirements.

**Finite representative and its cellwise tests.** The actual source consumes two verified original R860 native ray or tensor records at the same nine binary cut values. Their native odd Fourier grid contains $j=0$ and the nearest retained low label $j=\lfloor(N+2)/4\rfloor$. Its measured slope root supplies the input coefficient for the new low profile at $\pi/2$; these material labels are recorded separately. Both original roots, their source member hashes and the R860 expenditure stay attached to their original measurements.

On each true ramp partition build the cubic Hermite interpolant to $H_\rho$ from the retained slope *parameter* and the two newly evaluated true-axis slope traces. Use the literal rational hard slopes and their radial derivatives at both ends. Add the single global quartic $30\delta y^2(1-y)^2$, $y=(\rho-\rho_0)/D$, with $D\delta=z_1-z_0-\int q_{\rm cubic}\,d\rho$. This preserves the endpoint slopes and their first derivatives and enforces the full height integral exactly. The resulting piecewise quartic slope $q$ is $C^1$. Its exact primitive $H$ is $C^2$. In a cell of physical width $d$ with Bernstein slope controls $q_i$, the six height controls begin at the true left height and obey $z_{i+1}=z_i+d q_i/5$. Their ranges enclose every physical height; taking the smaller of the two axial lower bounds and using the angular convex combination gives a lower bound valid on the whole central surface. The source compares it to the actual binary fixed-bottom plane and $2\tau$.

On any rational subdivision the available curvature-squared upper is
$$
 \frac{\max_i |4(q_{i+1}-q_i)/d|^2}
 {(1+\operatorname{dist}(0,[\min q_i,\max q_i])^2)^3}.
$$
The length upper is $d\sqrt{1+\max_i|q_i|^2}$ rounded upward. Recorded enclosures establish exactly the inequalities they satisfy at the paid input. Finite cell margins replace the ideal estimates before applying any finite chart gate. The one augmented surface supplies the six physical jets and all three additional mixed derivatives $(1,2),(2,1),(2,2)$ of the rectangular table requested by the length solver, with one-sided third radial traces where applicable. R860 measured neither this corrected primitive nor its whole-shell qualification.


## 7. The actual two-axis finite surface on complete radial and angular cells

The raw input of §6 has a direct interval curvature test on its entire central annulus, including both sides of its interior $C^2$ knots. Let $c=\cos(2\phi)$, $s=\sin(2\phi)$, $k=2c^2-1$, $j=2sc$, $m=(H_++H_-)/2$ and $n=(H_+-H_-)/2$, where both heights have been composed with $\rho(t)=a(t)+b(t)$. Express each derivative vector in the orthonormal world basis rotated by $\phi$ about the vertical axis. Then the actual five derivatives are
$$
\begin{aligned}
P_t&=(a'+b'k,\,-b'j,\,m'+n'c),\\
P_\phi&=(-3bj,\,a-3bk,\,-2ns),\\
P_{tt}&=(a''+b''k,\,-b''j,\,m''+n''c),\\
P_{t\phi}&=(-3b'j,\,a'-3b'k,\,-2n's),\\
P_{\phi\phi}&=(-a-9bk,\,9bj,\,-4nc).
\end{aligned}
$$
The $a,b$ symbols in this section are the two real coefficients of $U$ in §6, differentiated with respect to the true binary material $t$. The angular derivatives already contain both derivatives of the moving basis. At a pole of the parameter $c$, no derivative with respect to $c$ is used. The two signs of $s$ over the full closed $c$-interval cover every material angle, including $s=0$. Angles differing by $\pi$ rotate the Cartesian vectors by a common proper rotation and have identical Gram and signed curvature forms. The result of each cell applies to all its angular preimages.

For a physical radial cell in one of the three chord intervals the two horizontal functions are polynomials of degree at most seven. Their exact rational samples at $0,1/7,\ldots,1$ recover their coefficient polygons by forward differences in that whole interval. In particular $\binom{7x}{i+1}=\binom{7x}{i}(7x-i)/(i+1)$. These are new exact evaluations of the actual horizontal polynomial. Restriction of the coefficient polygons gives intervals for $a,b$ and their first two *physical* derivatives. The interval of radii is exactly $[\rho(t_-),\rho(t_+)]$ by §6. For each intersected actual axis-spline piece, restrict the three Bernstein polygons for $(H,q,q_\rho)$ to this radius interval. Their hulls give genuine two-sided enclosures for the composite jets, using $H_t=q\rho_t$ and $H_{tt}=q_\rho\rho_t^2+q\rho_{tt}$. The two polynomial splines may have different knots. This procedure includes every intersected piece on each axis separately. Third derivatives are unnecessary.

Let $N=P_t\times P_\phi$, $g=(P_i\cdot P_j)$, and $B=(N\cdot P_{ij})$. The positive lower bound of §6 for $N_z$ in $x$-coordinates becomes that bound divided by the exact $t_0$ in physical coordinates. Put
$$
 K_\pm=(|N|/\tau)g\ \pm B .
$$
As $g$ is positive definite, both $K_\pm$ are positive definite exactly when both absolute principal curvatures are strictly below $1/\tau$. Positive lower enclosures of the first diagonal and determinant prove this on a complete box. A strictly negative *upper* enclosure of either diagonal or of the determinant proves that every point of that box has a negative direction for the corresponding signed form. Boxes of undetermined sign remain explicitly outstanding. The reported Gram residuals divide the three genuine inner products by the corresponding original $m_{\rm tar}^2,m_{\rm tar}D,D^2$ and subtract the matching diagonal ones. Here $m_{\rm tar},D$ come from the actual R860 target polynomial and the positive original arclength primitive; neither uses the desired length of a trial surface. Both original source functions use outward rounding at 240 binary places in the coefficient arithmetic.

The optional cover starts with each of the three whole radial pieces, the full interval $[-1,1]$ for $c$, and both signs of $s$. It bisects angular and radial intervals alternately with exact rational endpoints. Each visited box is an independently restartable observation of the same source and shape identity. Its full signed forms, three metric entries and normalized deviations are retained. Early stopping at a strict curvature violation leaves the rest of the original partition in the frontier. At a refinement limit every remaining unresolved box is identified. The implementation has not yet produced a numerical all-cell verdict. The test applies to the stated raw finite surface; a subsequent diffeomorphic change of material labels preserves its physical principal curvatures and requires a fresh computation of its normalized Gram rows. A true spatial displacement requires new curvature and full-shell qualification. This central curvature test leaves distant normal-ball pairs, the remaining shell pieces, and the two-image displacement tests to the complete observer.
