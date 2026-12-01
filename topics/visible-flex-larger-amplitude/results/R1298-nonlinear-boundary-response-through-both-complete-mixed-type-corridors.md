# R1298. A regular nonlinear boundary map through both whole mixed-type corridors of the ten-wave torus

**Proved for the fixed R1291 metric, on each of its two formerly missing mixed-sign material cylinders.** Give the Cartesian height on the positive-curvature end circle as one freely chosen smooth periodic function near the reference. There is a unique nearby smooth periodic height on the whole cylinder with those data, solving the exact nonlinear Darboux equation of the same metric. Both the height derivative at the positive end and the full pair of height traces at the negative end are outputs. This includes every glancing point and an arbitrary smooth angular spectrum. The height develops to a genuine isometric immersion on the longitudinal cover. The planar rotation and translation of that development, and equality with the *other* actual shoulder derivatives, are separate period and matching conditions. Neither arbitrary prescribed negative-side Cauchy data nor a closed embedded torus follows from this theorem.

## 1. Physical domains and the divergence linearization

The north cylinder has $x=v\in[1,2.09]$. The south cylinder has $x=2\pi-v\in[\pi/4,2\pi-4.19]$. On either cylinder $q$ is the original $2\pi$-periodic longitude, the right end $x=x_+$ has positive curvature, and the left end $x=x_-$ has negative curvature. In both cylinders the R1291 section lies strictly outside the supports of its two smooth angular corrections. Consequently on each separate interval
$$
 y=d_0+\sigma e^{i\theta},\quad \theta=v+\delta_0,\qquad
 |d_0|<1.1\,10^{-5},\quad |\delta_0|<6\,10^{-6},\quad
 .399<\sigma<.401 .
 \tag{1}
$$
Indeed, $y-\sigma e^{i(v+\delta_0)}$ has zero derivative there, and the uniform estimate follows from R1291's bounds on $y-\rho e^{iv}$, $\sigma-\rho$ and $\delta_0$, with $\rho=.4$. The constant vector need not be the same on the other cylinder.

Put $u=.05\cos10q$, $W=\sqrt{1+u^2}$, $\gamma=(\gamma_1,\gamma_2)$ in the actual Bishop frame, $h=1-\gamma\cdot y$, $E=Wh$. The metric is $g=E^2dq^2+\sigma^2dx^2$. The reference is $F_*=C+Oy$ of R1291. Its outward normal $\nu_*=Oe^{i\theta}$ has vertical component $n_*=\sin(\theta-P_B)/W$, where $|P_B|<.0051$. In particular $|n_*|>.69$ on both cylinders. The real frame curvature satisfies
$$
 W^3\,\gamma\cdot e^{i\theta}
        =W\cos(\theta-P_B)+u'\sin(\theta-P_B),\qquad |u'|\le.5.
 \tag{2}
$$
This follows by resolving $T_q/W$ in the moving pair $(-e_r,(e_z-u e_\theta)/W)$, then rotating to the Bishop frame. Also $\gamma_1>.994$, $|\gamma_2|<.506$, $|\gamma|<1.119$, $h>.55$, as in R1291. All quantities here are real fields on the whole cylinder.

The unknown $Z(q,x)$ is one actual Cartesian height, with $Z_*=(F_*)_z$. For every nearby state let $n^2=1-|\nabla Z|_g^2>0$, $H=\nabla_g^2 Z$, and define
$$
 {\cal F}(Z)=e\,\sqrt{\det g}\,(n^2)^{-3/2}
                      (\det\nolimits_g H-Kn^2),\qquad
 e=-\operatorname{sign}(n_*) .
 \tag{3}
$$
Here $e$ is constant on each cylinder. The **full differential at every state**, without imposing its equation, is exactly
$$
      D{\cal F}(Z)\phi=\partial_i(C^{ij}\partial_j\phi),\qquad
 C=e\sqrt{\det g}\,(n^2)^{-3/2}\operatorname{cof}_g H.              \tag{4}
$$
To verify, in covariant notation $\operatorname{cof}_g H=(\Delta_g Z)g^{-1}-H^{ij}$, so its divergence is $-K\nabla Z$. Contracting that tensor with $H$ gives $(\det_g H)I$. Hence the divergence of the weighted cofactor contributes
$(n^2)^{-3/2}[-K+3\det_g H/n^2]\nabla Z$. Differentiation of (3)'s support and its prefactor gives exactly the same first-order coefficient, since $2K+3(\det_g H/n^2-K)=-K+3\det_g H/n^2$. The tensor density in (4) absorbs the volume factor. This exact identity is why an error-dependent approximate inverse is unnecessary.

Write $C^{qq}=A$, $C^{qx}=D$, $C^{xx}=B$, and set $d_1=D/A$, $\lambda=B/A$. At the reference $D=0$, $A=W^2/[E\sin^2\beta]$, and
$$
 B=-\frac{W\cos\beta+t\sin\beta}{\sigma\sin^2\beta},
 \qquad \beta=x+\delta(q),\quad |\delta(q)|<.0052,\quad |t(q)|\le.5 .
 \tag{5}
$$
On the north $\beta=\theta-P_B$ and $t=u'$; on the south use $\beta=2\pi-\theta+P_B$ and $t=-u'$. Indeed the coordinate second form with the outward normal is $S_{vv}=-\sigma$, $S_{qv}=0$, $S_{qq}=WE\,\gamma\cdot e^{i\theta}$. In particular $B<0$ at $x_-$ and $B>0$ at $x_+$. Compact strict collars of both signs exist. Formula (5) applies at every point of the sign-changing interior as well.

Two quantitative monotonicities will be used. Put $\alpha=e^x\sin^2x$ and $g_1=\alpha A$. Throughout both cylinders one has
$$
 (g_1)_x>c_*,\qquad \alpha B_x-\alpha_xB>c_*,\qquad
                                      \lambda_x>c_*                 \tag{6}
$$
for a single strictly positive constant $c_*$. Here and below such constants may be decreased. First $|h_x/h|<.817$ and $|\cot\beta-\cot x|<.0115$ (both sines exceed $.70$ after allowing the angular error). Thus $(\log g_1)_x=1+2\cot x-2\cot\beta-h_x/h>.15$. If $s=\sin\beta$, $c=\cos\beta$, direct differentiation gives
$$
 \frac{\sigma s^3}{\alpha}(\alpha B_x-\alpha_xB)=
  W(1+c^2)+tsc+(1+2\cot x)s(Wc+ts).
$$
Changing $\cot x$ to $\cot\beta$ costs less than $.036$. The resulting expression is bounded below by $1+3c^2+sc-\tfrac12|s^2+3sc|$; here $1+3c^2+sc>0$ and $W\ge1$. The two possible expressions after removing the absolute value are $\tfrac12+3.5c^2-.5sc$ and $1.5+2.5c^2+2.5sc$. Each exceeds $.48$, by $0<s\le1$ and completing the square. Finally in the north
$$
 \lambda_x=-\frac{W^2}{\sigma}
      (\gamma\cdot i e^{i\theta})
                  (1-\gamma\cdot d_0-2\sigma\gamma\cdot e^{i\theta}) .
$$
On the south the derivative changes sign, giving the same estimate with the positive sine of the reflected angle. The first signed factor in absolute size is at least $.994(.70)-.506(.72)>.33$ throughout both domains, with the required sign. The second exceeds $1-1.119(1.1\,10^{-5}+.802)>.102$. These prove (6). In particular the third inequality concerns *the whole normalized principal coefficient*, not just its slope at individual parabolic points.

## 2. The incoming data are on the elliptic side

For $\phi(q,x_+)=b(q)$ solve (4) with prescribed scalar output $f$. With $w=\phi_q$, $z=\phi_x$, the unweighted system is
$$
 -w_x+z_q=f_1,\qquad
 w_q+2 d_1 z_q+\lambda z_x+\ell w+m z=f_2,\qquad
 \ell=(A_q+D_x)/A,\quad m=(D_q+B_x)/A .                             \tag{7}
$$
For the scalar problem $f_1=0$, $f_2=f/A$. In (7), if the independent curl slot $f_1$ is nonzero the formula for $f_2$ simply defines the system; an extra known multiple of $f_1$ may equivalently be moved to its right side. The only boundary component prescribed is $w(q,x_+)=b_q(q)$. With $f_1=0$ the angular mean of $w$ is constant in $x$ and equals zero, so the resulting closed differential $w\,dq+z\,dx$ is exact and the given $b$ fixes its integration constant.

After multiplication of both rows by $g_1=\alpha A$ the principal matrices in $(q,x)$ are the symmetric matrices
$$
 g_1\begin{pmatrix}0&1\\1&2d_1\end{pmatrix},\qquad
 g_1\begin{pmatrix}-1&0\\0&\lambda\end{pmatrix}.
 \tag{8}
$$
The symmetric zero-order matrix in the energy identity means the symmetric part of the lower matrix minus half the derivative sum of the two principal matrices. At the reference it is precisely $\tfrac12\operatorname{diag}((g_1)_x,\alpha B_x-\alpha_xB)$. The off-diagonal terms containing $A_q$ cancel since $\alpha$ depends only on $x$. Thus (6) proves strict positive definiteness. It persists in one low $C^3$ neighborhood of the height, since (4) uses two derivatives of $Z$. At the negative end the outward matrix (minus the second matrix of (8)) is positive definite. At the positive end the outward matrix has one negative component $w$, which the single boundary condition prescribes. Requiring two Cauchy data at the negative end as well would change this problem.

Here is a direct existence and regularity proof, including what happens at all the interior parabolic points. Subtract a smooth lift of $b_q$ supported in a strict elliptic collar. For $(w,z)=U$ add $-\varepsilon\Delta U$ to the left of the unweighted system (7), using the ordinary coordinate Laplacian and the same scalar viscosity in both rows. In the symmetrized weak formulation use the diffusion form $\varepsilon\int \nabla U\cdot\nabla(g_1 V)$, for arbitrary $H^1$ test vectors $V$, and add the boundary penalty $\int_{\partial}\langle C^-U,V\rangle$, where $C^-$ is the absolute value of the negative part of the outward matrix of (8). There are no corners on this periodic cylinder. For $V=U$, integration by parts in the first-order part gives the strictly positive bulk matrix above and boundary matrix $\tfrac12|C_{\rm out}|$. The diffusion cross term involving $\nabla g_1$ is absorbed into half the positive diffusion and an $O(\varepsilon)\|U\|_2^2$ remainder. For all sufficiently small $\varepsilon$, Lax--Milgram therefore gives a unique weak solution, with uniform
$$
             \|U\|_2+\sqrt\varepsilon\,\|\nabla U\|_2+
                  \|U|_{\partial}\|_2\le C\|\boldsymbol f\|_2 .       \tag{9}
$$
The nonzero boundary lift is handled as known forcing; alternatively take zero lifts and independent $f_1,f_2$ when proving the a priori bounds. Fixed $\varepsilon>0$ gives smooth interior solutions for smooth coefficients and data by the usual elliptic interior regularity for its scalar second-order principal part.

Pass to a weak limit. On integrating the first-order term by parts the unrestricted boundary factor is $C_{\rm out}+C^-=C^+$, the positive part. Consequently tests vanishing at the negative end and having only a $w$ component at the positive end remove this term exactly for every $\varepsilon$. The diffusion on any fixed such test tends to zero by (9). This gives the distributional interior equations and the incoming weak boundary condition of (7). On either strict collar the normal matrix is invertible. More explicitly solve (7) distributionally for $\partial_x U$ there in terms of $\partial_q U,U,\boldsymbol f$; this gives a continuous $H_q^{-1}$ trace. Green's formula with the just-specified tests identifies $w(x_+)=0$ after lifting. The negative end has no prescribed component. Lifts can instead be made at the level of the scalar $\phi$ so its curl equation stays homogeneous. Uniqueness among the regular solutions needed below follows by testing the difference in (8), using the true maximal nonnegative boundary conditions and (6).

## 3. Regularity through the complete type-change region

The essential point in (9) is to obtain higher regularity without estimating arbitrary derivatives of a weak solution by the graph norm. We supply the estimates on the viscous solutions first. Let $j$ be a nonnegative integer and put $U_j=\partial_x^j U$. Strict signs in (6) persist for nearby states; decrease the neighborhood to retain a fixed positive lower bound for $\lambda_x$. Choose a fixed small $\kappa>0$ so that $2\lambda_x-\kappa\lambda$ stays separated from zero. Use the symmetrizing weight
$$
                      g_j=g_1 e^{j\kappa x}.
$$
After applying $\partial_x^j$ to (7), its new top lower terms in the second row are $j\lambda_x z_j+2j(d_1)_x w_j$. To see the second term, use the true viscous first equation
$$
 \partial_q\partial_x^k z=w_{k+1}+
                 \partial_x^k f_1+\varepsilon\Delta w_k               \tag{10}
$$
for $k=j-1$ in the commutator. The term containing $\varepsilon$ is a lower-order viscous error treated below. No division by $\lambda$ is made at a fold. After symmetrization the added **twice-energy matrix**, on top of $e^{j\kappa x}$ times the old matrix, is
$$
 j g_j
 \begin{pmatrix}
 \kappa&2(d_1)_x\\
 2(d_1)_x&2\lambda_x-\kappa\lambda
 \end{pmatrix}.                                                     \tag{11}
$$
The diagonal $\kappa$ comes from differentiating the weight in the negative first normal component. At the reference $(d_1)_x=0$. One and the same low-norm neighborhood therefore makes (11) positive semidefinite for *every* $j$; the old positive margin stays. Constants in the grade-$j$ estimate can depend on $j$. Taking smaller and smaller neighborhoods for these principal inequalities would not give a tame inverse at all states on an open set.

We describe the end treatment in detail. Choose two small fixed strict-sign collars and take the high-order estimate on a central closed interval overlapping both of them in their interiors. Use angularly periodic cutoffs in $x$ only, rising monotonically from zero inside the strict negative collar, equalling one on the central interval, and falling to zero strictly inside the positive collar. At a fixed final differentiation order one can nest the supports for lower orders slightly more widely in these same two collars. Test the differentiated symmetric equation against the cutoff squared times $U_j$. The term from differentiating that weight in the normal principal matrix is minus the cutoff times its derivative times $g_j\operatorname{diag}(-1,\lambda)$. It is nonnegative wherever the cutoff rises, since there $\lambda<0$. The part where it falls is confined to the strictly elliptic interior. **There are no physical normal-boundary terms in this high-order integration.** In particular we never differentiate a Robin viscosity condition $j$ times at either end.

The viscous systems have uniform bounds of all required orders on a compactly contained strictly elliptic collar, including the terms involving a falling cutoff. Here is a direct interior argument. After division by $g_1$ the first-order matrices in (8) remain symmetric and the viscosity is the scalar $-\varepsilon\Delta$. On a strictly elliptic subdomain the real symmetric symbol $S(\xi)$ of that first-order system satisfies $|S(\xi)a|\ge c|\xi||a|$, since its determinant is $-(\xi_q^2+2d_1\xi_q\xi_x+\lambda\xi_x^2)$ with $\lambda-d_1^2>0$ there. At a fixed coefficient point,
$$
 |(iS(\xi)+\varepsilon|\xi|^2 I)a|^2
                =|S(\xi)a|^2+\varepsilon^2|\xi|^4|a|^2 .
$$
Freezing the first-order coefficients in a small interior disk and using Plancherel thus controls $\|\nabla V\|_2+\varepsilon\|\nabla^2 V\|_2$ for a compactly supported $V$ there by the operator applied to $V$ and its $L^2$ norm. A small oscillation times $\|\nabla V\|_2$ absorbs the freezing error. The second-order coefficient is constant. Apply the estimate on nested cutoffs and differentiate: the first commutator with the viscosity needs only $\varepsilon\|\nabla U\|$ from (9); later ones use the $\varepsilon$-weighted next derivative from the preceding estimate. Products with differentiated first-order coefficients are of lower solution order. This gives for every fixed $j$ the needed local $H^j$ and $\varepsilon H^{j+1}$ bounds independent of $\varepsilon$. No viscosity estimate up to the physical positive boundary is invoked in this argument.

On the central interval the differentiated diffusion, integrated by parts, gives $\varepsilon\|\chi\nabla U_j\|_2^2$ with its positive bounded weight. Terms with derivatives of $g_j$ are absorbed by this dissipation and $O_j(\varepsilon)\|\chi U_j\|_2^2$; for any fixed $j$ it suffices to take $\varepsilon$ small in passing to the limit. Terms with derivatives of $\chi$ are bounded by $C_j\varepsilon\|U_j\|^2$ on its transition supports and a fraction of the same dissipation. On the lower transition support this is controlled by the preceding-order, slightly more widely supported $\varepsilon\|\nabla U_{j-1}\|_2^2$. On the upper one it is controlled by the strict elliptic estimate just given.

All the other commutators have the following explicit orders. In the second row, for $2\le i\le j$ the terms from $\lambda$ are $\binom ji(\partial_x^i\lambda)z_{j-i+1}$. The terms from $d_1$ with $1\le i\le j$ use (10) at $k=j-i$; the term $i=1$ supplies the top coefficient in (11), and the first-order terms for $i\ge2$ involve only $w_{j-i+1}$. The remaining terms involve differentiated $f_1$ and
$$
                 \varepsilon(\partial_x^i d_1)\Delta w_{j-i}.
$$
In the latter pairings integrate the Laplacian once by parts. The factor with a derivative on the test is absorbed into the current dissipation plus a constant times the already bounded $\varepsilon$-weighted gradient of a lower normal derivative. Terms with a derivative on a coefficient or cutoff use that same lower dissipation and the current $L^2$ bound, by Cauchy's inequality. The differentiated terms from $\ell,m$ have only undifferentiated or lower $U_k$ for $k<j$ after the primary lower matrix has been retained. This proves by induction the uniform central estimates for $\|U_j\|_2+\sqrt\varepsilon\|\nabla U_j\|_2$ on the slightly smaller interval, for every fixed $j$.

The weak limit therefore has every normal derivative in $L^2$ on the central interval. The *inviscid* equations there express $\partial_q z$ and $\partial_q w$ in terms of $f_i,U,\partial_x U$. Repeated differentiation gives all mixed and angular derivatives at the same total order. This last reconstruction applies to the limit rather than substituting the regularized equations and losing two angular derivatives at every step. It gives smoothness through the entire type-changing interior including the glancing points, without interpreting a weak jump as a physical height.

It remains to recover regularity all the way to the boundaries and uniqueness of the solution selected in (9). Near the top, for scalar data the curl-free $L^2$ field is the gradient of an $H^1$ potential with actual Dirichlet value $b$. On the strict elliptic collar (4) is an ordinary uniformly elliptic divergence equation with smooth coefficients and this trace, so boundary Dirichlet regularity gives all orders up to $x_+$. One elementary derivative proof subtracts a smooth lift, takes tangential differences in the local Dirichlet energy near the flat boundary and then solves the equation for $\phi_{xx}$ since $B$ is separated from zero. Cutoffs supported on a slightly larger strictly elliptic collar only use interior estimates there. Near the lower end use the middle regular solution as Cauchy data in the strict hyperbolic region. Solving (7) for $U_x$ gives principal angular matrix $\left(\begin{smallmatrix}0&1\\-1/\lambda&-2d_1/\lambda\end{smallmatrix}\right)$, with symmetrizer $\operatorname{diag}(-1/\lambda,1)>0$. The ordinary finite-interval energy on the periodic circle extends smoothly in decreasing $x$ through $x_-$. It agrees with the $L^2$ limit there by local hyperbolic uniqueness, which follows, for instance, by testing against the smooth adjoint backward Cauchy solution for smooth compact forcings. Uniqueness for the resulting full scalar problem is now the undifferentiated positive energy of (8) with the single actual boundary condition. In particular, although the auxiliary weak argument used a boundary penalty at one end, the final solution obeys precisely its stated physical data.

## 4. Tame estimates, nonlinear height, and what its two traces determine

We spell out the regularity needed for nonlinear inversion. Give the smooth height and its sources the ordinary isotropic Sobolev gradings, with the boundary data on $S^1$. The preceding estimates imply, after increasing one fixed integer $k$ if necessary,
$$
 \|\phi\|_{H^{j+1}}
 \le C_j\bigl\{ \|f\|_{H^{j+k}}+\|b\|_{H^{j+k}(S^1)}
  +(1+\|Z\|_{H^{j+k}})(\|f\|_{H^k}+\|b\|_{H^k(S^1)})\bigr\}.       \tag{12}
$$
Here the constants are uniform on a fixed low-norm neighborhood and may grow with $j$; the high norms of the variable state on the right occur linearly. We give some bookkeeping for this last assertion, which is especially relevant for the prolonged systems. The coefficients $A,D,B,\lambda,d_1$ use at most two derivatives of $Z$ and their first derivatives and $\ell,m$ at most three. Sup norms of the coefficients and their $i$-th derivatives have tame bounds at height order $i+5$ by two-dimensional Sobolev embedding and multiplication, including reciprocals on intervals separated from zero. In each differentiated principal commutator of order $j$, a coefficient with $i\ge1$ derivatives multiplies a solution derivative of order $j-i+1$. If the latter is top order, $i=1$ and its coefficient belongs to the fixed low norms treated in (11). Otherwise the complementary orders above the base are $i-1$ and $j-i+1$, whose sum is $j$. For the integrated viscous commutator with a derivative falling on a coefficient use $i$ and $j-i$ instead; its solution factor is the already estimated $\sqrt\varepsilon$-weighted gradient of $w_{j-i}$. The second $\sqrt\varepsilon$ is either absorbed by the current dissipation or harmless. Lower-matrix terms have complementary orders at most $j$. The same counting holds in the strictly elliptic interior after freezing (ordinary multiindices), and for the smooth data lifts. Angular recovery in the inviscid equations trades one angular derivative for one normal derivative, so does not increase the total order in this count.

For an explicit way to apply this counting, fix the final order $j$ and use slightly nested collars at the finitely many lower orders. Interpolate coefficient norms between the fixed low height norm and its order-$j+k$ norm. Interpolate the input data between their low and order-$j+k$ norms. A coefficient factor costing $i$ orders above low contributes at most the $i/j$ power of $1+\|Z\|_{j+k}$; a data factor costing $k'$ orders contributes the $k'/j$ power of the high-to-low data ratio. Products generated by the preceding induction have total cost $\le j$ by the complementary counts. Weighted arithmetic-geometric mean bounds each product by a constant times the sum of the high data norm and the high state norm times the low data norm. This argument also applies after squaring energies and taking their square roots, or directly using the square-root dissipation estimates. Constants from weights $e^{j\kappa x}$ and the chosen finite sequence of cutoffs depend only on $j$ and the fixed low neighborhood. Boundary restriction to a strict interior Cauchy circle and recovery to the hyperbolic end cost a fixed additional trace surplus, as do the Dirichlet lift and the near-top elliptic boundary estimates; these can all be included in the same $k$. Fixed low data grades in (12) can be enlarged simultaneously on both terms. This proves a finite-loss tame bound rather than a neighborhood that depends on the derivative order.

Apply (12) to the differential of the map $Z\mapsto({\cal F}(Z),Z|_{x_+})$. For every nearby smooth state and every independent smooth source and boundary row the constructed solution gives its unique inverse. It is smoothly tame in state and data. Indeed (3),(4) are smooth tame differential maps at fixed material labels on these Sobolev gradings; subtract two inverse equations and apply (12) to obtain grade-wise continuity, then use the differentiated resolvent identity and the same bounds for difference quotients. Iterating this identity with product interpolation gives smooth tame estimates for each fixed differential order. The smooth spaces on the compact cylinder with boundary are tame, for example by a continuous extension to a compact double and angular and transverse Fourier smoothing there. Hamilton's local inverse theorem therefore applies to (3) and the one positive-side trace. Keep the equation source zero and vary that trace freely in the resulting open neighborhood. The output is the claimed genuine nonlinear solution through $Z_*$. Its normal derivative at $x_+$ and its full Cauchy data at $x_-$ depend smoothly tamely on the input. This is a one-function graph, with two actual data at the negative end. It is not a three-function surjectivity assertion.

## 5. Exact world period and the remaining interface equations

The reference normal choice gives an actual planar projection throughout each cylinder, so the solution height has a direct world reconstruction. Set $\hat g=g-dZ\otimes dZ$. This is positive definite with determinant $\det(g)n^2$. The graph of $Z$ over $(M,\hat g)$ has induced metric $g$ in $(M,\hat g)\times\mathbb R$, vertical normal component of absolute size $\sqrt{n^2}$, and second form $\nabla_g^2 Z/n$ with a consistent orientation. The Gauss equation in this product gives
$$
             K_g=n^2 K_{\hat g}+\det\nolimits_g(\nabla_g^2Z)/n^2 .
$$
Thus (3) with zero right side is equivalent to flatness of the real horizontal metric. This derivation uses the ordinary product curvature identity: a tangent two-plane projects to the base with oriented area ratio $n$, so its ambient sectional curvature is $n^2 K_{\hat g}$. In particular the horizontal developing map on the simply connected material cover, paired with $Z$, is a genuine isometric immersion.

Both components of its full affine period can be evaluated without an independently placed rim. One periodic coframe is
$$
 \theta^1=\sqrt{\hat g_{qq}}\,dq+\frac{\hat g_{qx}}{\sqrt{\hat g_{qq}}}\,dx,
 \qquad \theta^2=\sqrt{\det\hat g/\hat g_{qq}}\,dx .
$$
Use $d\theta^1=\omega\wedge\theta^2$, $d\theta^2=-\omega\wedge\theta^1$. Flatness gives $d\omega=0$. On the cover choose $\vartheta$ with $d\vartheta=\omega$. The complex planar position then has differential $e^{i\vartheta}(\theta^1+i\theta^2)$, which is closed by those two structure equations. The angular holonomy is $\exp(i\int_{q\ {\rm circle}}\omega)$ and, when that is one, the translation is $\int_{q\ {\rm circle}}e^{i\vartheta}(\theta^1+i\theta^2)$. Each period integral is evaluated on the actual solution, or equivalently on one of its output circles since the connection is flat. For data invariant under $q\mapsto q+\pi$ the unique height has the same material symmetry. The half-deck is an oriented planar isometry with rotation angle near the original $\pi$. If that single angle is $\pi$ modulo $2\pi$, its square is the identity including translation. This gives an exact one-scalar world criterion in this sector; the boundary theorem has not imposed its value.

One can instead select a *true* R1297 immersion of the central piece and place it consistently first. Supply its Cartesian heights to the two mixed boundary maps on the common positive-curvature circles, using the actual fixed material coordinates with the indicated orientation in $x$. In each case there remains a full functional condition: the returned $\partial_x Z$ at that circle must equal the corresponding derivative of the central immersion. If it does, the mixed seam matches the full two-jet after one planar isometry of the developing map. Indeed $Z,Z_q,Z_{qq},Z_x,Z_{qx}$ agree there, and the nonzero tangential shape at that strict positive circle allows the Darboux equation to recover the same $Z_{xx}$. The two horizontal metrics and their first derivatives agree, so their one-dimensional position/frame ODEs agree all around the actual circle once anchored at one point. Their longitude holonomies are consequently identical. This argument explains why an independently prescribed equidistant rim in a different rigid pose would not fix the interface.

The two mixed outputs at the negative ends must also agree, including their actual positions, frames and jets, with the Cauchy data of a **single** negative-side solution. For gluing, the relative placements determined on the two routes must coincide; flatness of a connection on the longitude cover does not force its second, transverse world period. Thus the result supplies a full nonlinear response through both mixed zones against which R1295 and R1297 can be matched. It gives neither that common zero nor a large motion. The baseline itself and its rigid motions are realized. More generally an upper trace outside the restrictions of the four-dimensional span $1,(F_*)_1,(F_*)_2,(F_*)_3$ yields a developing immersion which cannot be a single rigid motion of the parameterized reference, since every such motion would have its vertical component in that span. This observation alone does not make its longitudinal deck the identity.

All estimates use the actual full periodic coefficients; in particular the factor $W\cos\beta+t\sin\beta$ can vanish with a moving longitude. The estimates never divide by it in the mixed interior. No scientific numerical calculation, assumed discretization convergence, or inherited reach bound for an unclosed developing surface is used here.

**Sources.** R1291 fixes the material coordinates, metric and reference embedding. R1295 gives an actual negative-side solution and R1297 treats the central two positive shoulders. The symmetric positive energy construction is written out for the present coefficients and boundary conditions. For the general framework see K. O. Friedrichs, *Symmetric positive linear differential equations*, Comm. Pure Appl. Math. 11 (1958), 333–418, and P. D. Lax and R. S. Phillips, *Local boundary conditions for dissipative symmetric linear differential operators*, Comm. Pure Appl. Math. 13 (1960), 427–455. The smooth tame inverse theorem used here is R. S. Hamilton, *The inverse function theorem of Nash and Moser*, Bull. Amer. Math. Soc. 7 (1982), 65–222, Part III, Theorem 1.1.1. A different periodic mixed problem studied by M. A. Khuri, *Boundary value problems for mixed type equations and applications*, Nonlinear Anal. 74 (2011), 6405–6415, puts the type-changing coefficient on the periodic second derivative; its existence theorem is not being applied to our normal degeneracy. [Lax and Phillips](https://doi.org/10.1002/cpa.3160130307) · [Hamilton](https://doi.org/10.1090/S0273-0979-1982-15004-2) · [Khuri](https://doi.org/10.1016/j.na.2011.06.022)
