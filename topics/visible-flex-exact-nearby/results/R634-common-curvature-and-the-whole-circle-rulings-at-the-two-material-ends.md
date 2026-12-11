# Whole-circle motion of the rulings on the two actual flat shoulders

Start separately at either actual boundary of the [closed two-turn annulus](R634-closing-the-spatial-period-on-the-physical-two-turn-annulus.md). Use the positive angular second-form branch and measure meridian arclength away from the corresponding pole. Write $w$ for the radius of the parallel, $m=w_r$ for the signed metric slope, $U,T,N$ for the spatial meridian, unit circle tangent and oriented normal. Choose their signs so that
$$
 C_\theta=wT,\qquad T_\theta=-mU+QN,\qquad U_\theta=mT+PN.
$$
The actual roots have $Q>0,\ 0<|m|<1$, and $P$ is not identically zero on either root. The last fact follows from the nonzero winding about the rotational traceless tensor in [the actual three-turn boundary test](R634-three-turns-of-the-true-relative-tensor-at-both-ends.md): at the true root the off-diagonal entry is proportional to $P$ and the rotational one vanishes. Reversing the polar convention preserves nonvanishing. The threefold spatial rotation has axis $O+\mathbb Rp$, with $|p|=1$. The old reflection planes contain that axis.

**Whole-circle family.** On the common positive-length flat shoulder at each of these rims there is a smooth one-parameter family of exact isometric immersions, embedded after restricting its width and parameter, with the original shoulder at parameter zero. On the marked entry circle its ruling slope is precisely
$$
                            h_t(\theta)=h_0(\theta)+t,\qquad h_0=-P/Q.
$$
The full circle closes in space at every parameter. Threefold symmetry is retained. The variation is permitted to break the two old mirror conditions.

Here are the two period equations. With $P=-hQ$ fixed in this relation, changing $Q$ on a short arc inserts into the downstream spatial transport an infinitesimal rotation around the actual line through $C$ in direction $D=U+hT$. In fixed spatial coordinates its twist is $(D,-D\times C)\,\delta Q\,d\theta$; this follows either by differentiating the displayed frame equations or the six-component period formula for [rigid motions on the original middle](R634-independent-rigid-motions-on-open-patches-of-the-true-two-turn-annulus.md). Close one fundamental sector by prescribing its proper rotation angle and its signed screw translation. Near the old rotation of angle $2\pi/3$ these are smooth functions and their differentials, with a consistent common orientation, are integrals against
$$
     A=p\cdot D,\qquad B=p\cdot[(C-O)\times D].
$$
For the latter one may measure the displacement of $O$ along the *moving* screw axis: the displacement is zero at the old state, so differentiation of the axis direction contributes zero. With fixed angle and zero screw translation the third power of the sector motion is the identity. This closes the complete frame and position, including all angular derivatives by periodicity of the coefficients.

We check rank without a sampled determinant. $A$ is even and $B$ odd under an old spatial reflection with angular parameter reversed. Both repeat after one sector. If $A$ vanished identically, $D$ would be horizontal. On any interval where its horizontal bearing varies, developability $\det(C_\theta,D,D_\theta)=0$ would put $C$ and its ruled strip in a horizontal plane. This contradicts $Q>0$. If its bearing is constant, its unit direction is a global parallel vector on the flat annulus. Its holonomy rotates by $2\pi m$ modulo $2\pi$, so no such vector exists.

If $B$ vanished identically, each nonvertical ruling would meet the axis, say at $O+Hp$. Write $C=O+Hp+\sigma D$. Developability gives $H'\det(p,D,D_\theta)=0$. The horizontal bearing of $D$ cannot be constant on an open subarc of nonvertical rulings: that subarc and its whole ruled strip would be in one vertical plane, contradicting $Q>0$. Thus $H'=0$ throughout each nonvertical component, by continuity. Such a component cannot end at a vertical ruling: its finite constant $H$ gives bounded $\sigma$, forcing $C$ onto the axis there. An embedded once-traversed threefold rim has no point on the axis. The all-vertical case again contradicts holonomy. Therefore all rulings meet one common point $O_*$. On the developed cone the tangent field $X-O_*$ has covariant derivative the identity, as does $R\partial_R$ in cone coordinates. Their difference is a global parallel field, hence zero. All rulings would be radial, giving $h_0\equiv0$, contrary to the actual root test.

Consequently $A,B$ are independent; take the two fixed changes of $Q$ equal to $A,B$ on the sector. Their cross integral is zero by reflection and their diagonal squares are strictly positive. Apply the ordinary two-variable implicit function theorem to $Q_t=Q_0+a(t)A+b(t)B,\ P_t=-(h_0+t)Q_t$. The strict lower bound on $Q_t$ persists. Integration from an initial frame and the two period equations give the claimed spatial rim.

In a flat development the entry circle has radius $R=w/|m|$. One may reverse the radial and angular development conventions together at a negative slope. More invariantly, take the signed radius $R=w/m$, write $x=R e(m\theta)$, and launch each oriented unit line in direction $(e+h e^\perp)/\sqrt{1+h^2}$. With $\beta$ its bearing and $d=x\cdot e^\perp(\beta)$ its signed distance,
$$
 \beta=m\theta+\arctan h,\qquad d=-R h/\sqrt{1+h^2},\qquad
 \frac{\partial(\beta,d)}{\partial(\theta,t)}
        =-\frac{w\,\partial_t h}{(1+h^2)^{3/2}}.
$$
This is nonzero on the **entire** actual circle of our family. The line and distance are read in local developments, identified by the cone holonomy. The physical ruled map from the entry $C$ in the unit direction $D/|D|$ is an exact local isometry: that direction's angular derivative has zero normal component since $P+hQ=0$. The constant, linear and quadratic powers of ruling distance in its metric therefore coincide with those in the development. Transversality at entry and compactness give a common strip before the first intersecting generators. The old embedded strip persists for sufficiently small parameters.

## The actual common metric and its two line integrals

On any such family of flat shoulders consider *one* symmetric metric increment $k$, in fixed material coordinates, supported strictly inside the flat part. Put $f=\delta K_g[k]$, the **same** function for every member. Along a unit ruling write $l$ for physical arclength, $\lambda\ne0$ for the other principal curvature, and $n=\dot X\cdot N$ for the normal component of a metric variation, with the whole entry region held. There is an exact Jacobi equation and its two exit observations are
$$
 n_{ll}=f/\lambda,\qquad
 n_l(L)=\int_0^L f/\lambda\,dl,\qquad n(L)=\int_0^L (L-l) f/\lambda\,dl.        \tag{1}
$$
Indeed in an orthonormal basis starting with the ruling, $II=\mathrm{diag}(0,\lambda)$. Differentiation of the Gauss determinant gives $f=\lambda\,\delta II_{ll}$, including the metric variation of its denominator since the original determinant vanishes. The physical ruling is straight and its normal is constant, so $\delta II_{ll}=n_{ll}$. This requires that $l$ be the arclength of the *original* ruling, held fixed while the immersion varies.

Conversely (1) produces an infinitesimal deformation for each member. Its tangent part $W$ satisfies $\operatorname{sym}\nabla W=k/2+nII$. In flat coordinates the Saint-Venant compatibility equation for this tensor is exactly (1): differentiating $nII$ twice gives $\operatorname{cof}(II):\nabla^2 n$, the other terms cancel by Codazzi. One can first solve on the simply connected development by integrating the infinitesimal rotation gradient and then the displacement gradient, fixing zero on the entry subcollar. Deck continuation yields the same solution by this normalization. Thus these are observations of a genuine linearized *common metric*, with no angular projection or independent member-specific forcing.

Write the developed lines $x(y,l)=c(y)+l e(y)$, $J=\partial_y x\cdot e^\perp>0$ after orienting the generator coordinate $y$. The transverse interval is $J(y,l)=J(y,0)+l\,e_y\cdot e^\perp$. Since $N_l=0$, the Weingarten equation gives
$$
                        \lambda(y,l)J(y,l)=\lambda(y,0)J(y,0).                 \tag{2}
$$
For example $|N_y|=|\lambda|J$ throughout. Thus (1) samples moments of degrees at most two of the *same* curvature function on genuine straight lines. For $I_k(\beta,d)=\int s^k f(d e^\perp(\beta)+s e(\beta))\,ds$, where $s$ starts at the perpendicular foot, the exact cross-member compatibility includes
$$
                  \partial_\beta I_k=\partial_d I_{k+1}+k d I_{k-1},
                       \qquad k=0,1 .
$$
Here the $k=0$ last term is zero. Differentiate under the integral, using $x_\beta=-d e+s e^\perp$, and integrate the longitudinal derivative by parts. The source has zero collars at the segment ends. These identities also hold in local line charts using a smooth common localization of the source.

For **one entire member**, the only compatibility on the two smooth real traces $N=n(L),V=n_l(L)$ is $\int\lambda(y,0)J(y,0)V(y)\,dy=0$, when the full nonintegral cone shoulder is available for the common metric increment. To realize given traces choose two compactly supported smooth radial bumps in $l$, of unit mass and distinct means $\mu_1,\mu_2$, in a common interval before the shortest exit. Solve pointwise $c_1+c_2=V,\ \mu_1c_1+\mu_2c_2=LV-N$, and take $f=\lambda\sum c_i\chi_i$. Equation (2) makes the stated compatibility exactly $\int f\,dA=0$.

Here is a full-circle compact metric realizing any such $f$. In ordinary cone coordinates $R>0$ and angular period $2\pi|m|$, put $S_{RR}=a,\ S_{\alpha\alpha}=c,\ S_{R\alpha}=0$ in the orthonormal frame. Then
$$
 \operatorname{div}\operatorname{div}S
 =a_{RR}+(2a_R-c_R)/R+c_{\alpha\alpha}/R^2.
$$
Choose $c$ compactly supported in two radial windows so that
$$
 \int c\,dR/R=(\partial_\alpha^2)^{-1}\int R f\,dR,\qquad
 \int c\,dR=(1+\partial_\alpha^2)^{-1}\int R^2 f\,dR .
$$
The first right side has zero angular mean and uses the zero-mean inverse. The second inverse exists since $0<|m|<1$. The two windows have distinct ratios of the prescribed moments. From the smaller radius integrate $(R^2a_R)_R=R^2(f+c_R/R-c_{\alpha\alpha}/R^2)$ with both initial conditions zero. The two moment equations give $a=a_R=0$ again past the support. Finally $k=-2\operatorname{rot}^{T}S\operatorname{rot}$ for a right-angle rotation satisfies $\delta K_g[k]=\operatorname{div}\operatorname{div}S=f$. Necessity of zero integral follows by twice integrating this divergence, or by the fixed two collars in Gauss–Bonnet. These formulae give bounded maps in each fixed smooth norm, allowing a fixed finite number of derivatives for the change between normal displacement and spatial jets. Positive definiteness of the perturbed metric is open; (1) itself is a differential statement.

## A metric variation that leaves the original spatial entry and exit exact

Let $b(y,l)$ be smooth and supported away from both ends. In the original member replace $X_0$ by $X_0+\epsilon bN_0$, and use its induced metric $g_\epsilon$ as the one proposed for all the other members. For every small $\epsilon$ this realizes the baseline with both whole collars unchanged. Its first curvature increment is exactly $f=\lambda_0 b_{ll}$.

In the family of lines through this member write $J=A+Bl$ as above and $G=\partial_t x\cdot e^\perp=C+El$ at fixed $y,l$. Set $q=G/J$. When (1) is differentiated in $t$, the only term differentiating $b$ in $y$ comes from the moving line sampling $f$. In fact
$\partial_t x\cdot\nabla f=q\,\partial_y f+(\partial_t x\cdot e-q\,\partial_y x\cdot e)\partial_l f$.
The change of weight and the variable endpoint contribute no such derivative. Taking $b=\chi(l)d(y)$, the full coefficient of $d_y$ in $\partial_t n(L)|_0$ is consequently
$$
 \int (L-l)q\,\chi''(l)\,dl
   =-2(EA-BC)(A+BL)\int\frac{\chi(l)}{(A+Bl)^3}\,dl.                      \tag{3}
$$
All other terms are of order zero in $d$. The coefficient in $\partial_t n_l(L)|_0$ is $\int q''\chi\,dl$. For the line chart, $B=\beta_y,\ E=\beta_t$ and $d_i=x_i\cdot e^\perp-\beta_i(x\cdot e)$ for $i=y,t$ at entry. Thus $EA-BC$ is the negative of the signed Jacobian computed above. With a nonnegative nonzero common bump, (3) never vanishes on the whole circle of the constructed family. This is a first-order elliptic differential operator in a full arbitrary angular profile: on periodic Sobolev spaces it has closed range and kernel and cokernel of dimension at most one, as one also sees from the integrating factor. Here the parameter dependence of the response is evaluated on the same physical cone, with the same source $f$. The finite $\epsilon$ baseline is exact; integrating other members for $\epsilon\ne0$ is a separate nonlinear problem.

## Joint frequency and the grip

This family supplies a nonzero line-space Jacobian for all angles, including those that were mirror angles at the base. Its spatial period includes no condition pinning an open material grip in the intervening negative band. The previously proved held family supplies that grip, but no assertion here identifies its complete $\partial_t h$ with $1$.

There is a precise limit on what smooth static line integrals alone can establish for a family. In a local physical coordinate a graph of lines has the form $(s,\Phi(s;t,y))$, with $\Phi_y\ne0$ before the envelope. For $I a(t,y)=\int M(s,t,y)a(s,\Phi(s;t,y))\,ds$, testing its adjoint on $e^{iLt}v(t,y)$ with $v$ smooth and compact in time gives an integral in $t$ at fixed material point, with smooth amplitude obtained by solving for $y$. Repeated integration by parts gives $O(L^{-j})$ in every fixed spatial derivative for every $j$. Adding finitely many such zones or fixed-time angular operators with smooth parameter dependence preserves this test. It excludes a right inverse of finite differential loss for *arbitrary* joint loads in smooth Sobolev scales. Reaching the particular nonlinear interface needs either the physical dependence of its load or additional freely varying spatial Cauchy data.

For comparison, the exact constant-shear model $I a(t,y)=\int a(s,y+ts)\,ds$ gives $(\mathcal F_t I a)_n(\omega)=2\pi a_n(\omega/n)/|n|$ for $n\ne0$. A measured load supported in $\omega/n$ within an allowed interval has one static right inverse with only half an angular derivative in the $L^2$ estimate. These are the measured time and angle variables, not a different choice of metric for each time. In the physical problem the exact moments (1), their line-space compatibility and the full cap response must still be imposed at the two ends.
