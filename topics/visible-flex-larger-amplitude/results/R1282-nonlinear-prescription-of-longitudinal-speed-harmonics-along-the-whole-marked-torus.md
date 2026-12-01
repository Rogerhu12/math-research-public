# R1282. Nonlinear prescription of longitudinal speed harmonics along the whole marked torus

**Result.** Use the arclength and parallel-frame chart $(s,\phi)$ of R1281, its actual circular-section reference movie $X_*$ in (4), and its fixed target $g_0$ induced by $X_*(0)$. Fix an arbitrary integer $N\ge1$ and let $\Pi_N$ be the orthogonal angular Fourier projection onto $|j|\le N$, with circle measure $d\phi/(2\pi)$. In an open neighborhood of the entire movie the following physical map has a smooth tame right inverse for its derivative:
$$
 \mathcal J_N(X)=\big(|X_\phi|^2,\ X_s\cdot X_\phi,\
                 \Pi_N|X_s|,\ X(0,\pi),\ X(L/2,\pi)\big).
\tag{1}
$$
The first two data are arbitrary whole functions of $(s,\phi,t)$, the speed data are $2N+1$ arbitrary real functions of $(s,t)$ and the last two data are world vectors at each phase. All spatial coordinates are periodic. Consequently the associated nonlinear data near the reference have a smooth local section through the reference. The constants and neighborhood can depend on $N$.

There is an actual smooth movie with the same initial immersion, two full transverse rows, both marks, reach $>.261$, material displacement modulo all Euclidean motions $>.730$, and image distance modulo all Euclidean motions $>.23$, for which the longitudinal error in the first $2N+1$ coefficients of speed is multiplied by a common factor $1-\eta$ at every station and phase. Here any sufficiently small fixed positive $\eta$ is available. The reference longitudinal error in speed lies entirely in this projected space. The squared error integrated over the **whole** material and phase decreases strictly. One can take an actual nonplanar material section at a fixed station at every positive phase. The remaining higher harmonics belong to the physical immersion and need further correction. This result supplies neither an inverse on the infinite angular sequence nor a maximum relative Gram estimate at one part per million.

## 1. The real reference and its curvature functions

Write $\rho=.30$, $\epsilon=.01$, and $\alpha=\pi t/2$. The physical horizontal projection in R1281 is a strictly convex centrally symmetric closed plane curve $P_a$ parametrized by planar arclength $u$, of length $2\pi$. During the first half of the movie it is a unit circle, with height $\epsilon\sin(2u+\chi)$ where $\chi$ runs from $0$ to $\pi/2$. During the second half the height is $\epsilon\cos 2u$ and the planar curvature radius at normal angle $\theta$ is
$$
 r_a(\theta)=1-a+a\big[r_*+(1-r_*)\cos^{2n}\theta/c_n\big],\qquad
 c_n=4^{-n}\binom{2n}n,\qquad n=65536 ,
$$
with $a$ changing from zero to one and the fixed $r_*\in(.5668,1)$ of R1281 (2). All time junctions are smooth. Actual arclength $s$ has the same period $L$ throughout. The closed parallel normal frame is $U,V$, the tangent is $T$. The optional time-dependent rigid pose in R1281 is understood in every position. Set
$$
 n=U\cos(\phi+\alpha)+V\sin(\phi+\alpha),\quad E_2=n_\phi,
 \quad K=(T_s\cdot U,T_s\cdot V).
$$
In frame formulas $n$ denotes the radial unit vector. Put $k_c=K_1\cos(\phi+\alpha)+K_2\sin(\phi+\alpha)$ and $k_s=K_1\sin(\phi+\alpha)-K_2\cos(\phi+\alpha)$. Thus $k_c=c e^{i\phi}+\bar c e^{-i\phi}$, $k_s=-ic e^{i\phi}+i\bar c e^{-i\phi}$, for a smooth complex $c=c(s,t)$. The actual map $X_*=C_t(s)+\rho n$ has $(X_*)_s=H T$, $H=1-\rho k_c>0$, and $(X_*)_\phi=\rho E_2$. Write $H_0(s,\phi)=H(s,\phi,0)$. Both $c$ and the angular coefficients of the metric are half-periodic in $s$. The horizontal convex curvature in (3) of R1281 is everywhere nonzero and the height slope is finite. Thus $T_s$ and $c$ are nowhere zero.

For each phase the three functions $1,c,\bar c$ are linearly independent over $\mathbb C$. Indeed a dependence would put the real parallel curvature vector on an affine line (including the constant case). For a real unit coefficient pair $e$ perpendicular to that line, $D=e_1U+e_2V$ then obeys $D_s=-(e\cdot K)T$. If the constant is zero the center lies in a plane normal to the constant $D$. Otherwise $C+D/(e\cdot K)$ is a fixed center of a sphere containing $C$. Planarity is excluded at all phases by half-turn symmetry: the half-period rotates horizontal projection by $\pi$ and leaves the nonconstant height unchanged. A plane equation first forces its vertical coefficient to vanish and then puts the complete strictly convex projection in a line.

No sphere contains this center. Its putative spherical center must lie on the vertical axis before the final rigid pose: subtract the squared-distance equations at opposite horizontal points of equal height, which span the plane. In the circular-projection stage the horizontal squared radius is constant, whereas $(\epsilon\sin(2u+\chi)-z_0)^2$ has a nonzero fourth harmonic. The case $a=0$ of the second stage is included. When $a>0$, $u(\theta)=\theta+\sum_{j=1}^{n}b_j\sin(2j\theta)$, with real $b_n\ne0$, by integrating the displayed radius. Both horizontal coordinates are finite trigonometric polynomials in $\theta$, obtained by integrating the product of $r_a$ with the unit tangent of frequency one. No constant integration frequency occurs. In the variable $z=e^{i\theta}$, $e^{2iu}=z^2\exp(\sum b_j(z^{2j}-z^{-2j}))$. On a ray to infinity where $b_nz^{2n}>0$ is real it grows faster in absolute value than every power, while its reciprocal decays. Hence $(\epsilon\cos(2u)-z_0)^2$ cannot equal a Laurent polynomial. Equality on the real circle would give equality of holomorphic functions on $\mathbb C\setminus\{0\}$ by the identity theorem. This excludes the putative sphere.

## 2. A periodic control problem for arbitrary longitudinal functions

Set $\mathcal D=k_s+k_c\partial_\phi$. In the actual moving world frame the first two rows have zero variation for
$$
 W=xT+yE_2-y_\phi n,\qquad y_s=\mathcal D x-x_\phi/\rho .
\tag{2}
$$
Indeed the angular variation has zero $E_2$ component. The mixed variation is $\rho(y_s-k_s x)+H x_\phi$. Its vanishing gives (2). Direct differentiation also gives
$$
 \delta |X_s|=T\cdot W_s=x_s+\mathcal D y.
\tag{3}
$$
Let $g=\Pi_N g$ be the prescribed speed data. Use a trigonometric polynomial $x$ of degree at most $M=N+3$ and a $y$ of degree at most $M+1$. Choose the six real coefficients of $x$ at modes $N+1,N+2,N+3$ as free controls $b(s)$. The remaining coefficients of $x$ and every coefficient of $y$ obey the finite-dimensional differential system
$$
 (x_{\le N})_s=g-\Pi_N\mathcal D y,\qquad
 y_s=\mathcal D x-x_\phi/\rho .
\tag{4}
$$
Here and below a bound on an index denotes both signs of its Fourier modes. The input is a whole function at its actual stations. The second equation has exactly the indicated Fourier range. We now close its world coefficient functions after the entire period $L$.

In real orthonormal angular coordinates write $z_s=A z+B b+D_0 g$ for (4), and let $V(s,u)$ be the fundamental matrix of the homogeneous equation. The mismatch at $s=L$ is controlled by $(V(L,0)-I)z(0)+\int V(L,s)B(s)b(s)\,ds$. Take a fixed scalar $\chi_0$ positive on $(0,L)$ and extending flatly to zero at both ends. The matrix
$$
 G=(V(L,0)-I)(V(L,0)-I)^*
   +\int_0^L\chi_0 V(L,s)B B^*V(L,s)^*\,ds
\tag{5}
$$
is positive definite. To prove it, a vector in its kernel generates the reverse homogeneous adjoint solution, periodic by the first term and annihilating $B(s)$ throughout the interior by the second. Equivalently write its coefficients as the real-valued trigonometric polynomials $S_{\le N},P_{\le M+1}$ multiplying the left sides $x_s+\mathcal D y-g$ and $y_s-\mathcal D x+x_\phi/\rho$. Integration by parts gives
$$
 P_s=\mathcal D^*S,\qquad
 S_s=-\Pi_M(\mathcal D^*P+P_\phi/\rho),\qquad
 \mathcal D^*=2k_s-k_c\partial_\phi .
\tag{6}
$$
In the second equality $S$ is extended by zero in the higher slots. The equations in those slots are the control annihilations. The first equality needs no projection because its right side has degree at most $N+1$. For every integer $j$,
$$
 (\mathcal D^*P)_j=-i(j+1)cP_{j-1}-i(j-1)\bar cP_{j+1}.
\tag{7}
$$
The coefficients $P_{M-1},P_M,P_{M+1}$ are constants. Row $M$ gives $(M+1)cP_{M-1}-(M/\rho)P_M+(M-1)\bar cP_{M+1}=0$. Section 1 makes all three constants zero. Descending rows $M-1$ and $M-2=N+1$ give $P_{N+1}=P_N=0$ since $c$ never vanishes. The first equation at $N+1$ now gives $S_N=0$. The second at $N$ gives $P_{N-1}=0$ and the first at $N$ gives $S_{N-1}=0$. Repeat downwards: the second at $1$ gives $P_0=0$, the first at $1$ gives $S_0=0$. Reality supplies the negative coefficients. Thus the annihilator is zero, proving (5).

For explicit right inversion take $v=-G^{-1}\int_0^L V(L,s)D_0g(s)\,ds$, $z(0)=(V(L,0)-I)^*v$ and $b(s)=\chi_0 B^*V(L,s)^*v$. Integrating (4) gives exactly periodic values. The controls return with all derivatives and the ODE gives the same for $z$. The frame and (2) are genuine periodic world fields. For fixed $N$, the bounds are uniform in phase, since (5) is continuous positive definite on a compact interval. With smooth phase as parameter the construction is smooth. At fixed reference $\|z\|_{C^1_s}+\|b\|_{C^1_s}\le C_N\|g\|_{C^0_s}$. Higher estimates follow by differentiating this finite ODE, including in phase. This gives the longitudinal functional statement at the reference. The following estimates extend it to the nonlinear domain.

## 3. The full-neighborhood inverse does not differentiate the longitudinal source

Use $\Phi=(|X_\phi|^2,X_s\cdot X_\phi)$ and its actual right inverse $R_X$ on a neighborhood of $X_*$ from R1280 §3 and R1281 §3. We detail its interactions with (4) because an inverse at $X_*$ alone does not prove nonlinear solvability. In this section $E_1,E_2,n$ refer to the frame of the actual nearby $X$: $E_2=X_\phi/l$, $l=|X_\phi|$, $X_s=a_1E_1+b_0E_2$, $a_1>0$. Choose $n$ with the reference sign. Write $\omega_i=(E_1)_i\cdot E_2$, $k_{ij}=(E_j)_i\cdot n$. At $X_*$ the value of $k_{\phi2}$ is $-1$. For $x,y$ obtained from (4) on the fixed reference, form the actual vector
$$
 \widetilde W=xE_1+yE_2+z_n n,\qquad
 z_n=(y_\phi+\omega_\phi x)/k_{\phi2},\qquad
 W_X=\widetilde W-R_XD\Phi_X\widetilde W .
\tag{8}
$$
Its first transverse error before correction is zero. Its second is
$$
 f=l(y_s+\omega_s x-k_{s2}z_n)
       +a_1(x_\phi-\omega_\phi y-k_{\phi1}z_n).
\tag{9}
$$
The term multiplying $b_0$ vanishes by the choice of $z_n$. In (9) $y_s$ is the second equation of (4). Thus $f$ is a smooth position-dependent matrix row in $(s,\phi)$ applied to $z(s)$ and the constant vector $v$ of §2. Here we use $b(s)=\chi_0 B^*V(L,s)^*v$. In particular (9) contains no derivative of $z$ and no unsmoothed $g$. At the reference it vanishes identically.

For clarity we track every longitudinal dependence in the known inverse $R_X(0,f)$. In its angular integrating factor construction take $j_1=\cos(\phi+\alpha)$ and $j_2=\sin(\phi+\alpha)$. The angular constants $d_j=d_* h_{j,*}(s)$ are products of reference profiles and one scalar $d_*$ per phase. That scalar is a full $s$ integral of a smooth coefficient times the angular integral of $If/a_1$, divided by the nonzero position-dependent denominator in R1281 §3. The scalar $u(s)$ of R1280 (5) has initial value zero and obeys $u'=n_0u+\sum h_jd_j+G_f/A$, where $G_f=\int If/a_1\,d\phi$. All of $I,A,n_0,h_j$ are position-dependent coefficients. Then $y^{c}=u+\sum(j_j-\mu_j)d_j$ for the correction. The angular primitive for $x^c$ uses $y^c,y^c_\phi,y^c_s,f$ and fixed coefficients and $z_n^c$ uses $y^c_\phi,x^c$ and coefficients. Eliminating $u'$ by its displayed ODE shows that the entire correction has the form of smooth rows in $(s,\phi,t)$ applied to $z(s),v,d_*,u(s)$. This remains true after angular integration or differentiation. These coefficients depend smoothly with finite derivative loss on $X$, and the scalar integral and primitive always use the original full interval. Thus in (8) the two derivative rows are annihilated *exactly* at the actual nearby position.

Introduce $T_X g=\Pi_N[(X_s/|X_s|)\cdot (W_X)_s]$. From the preceding representation it has the concrete form
$$
 T_Xg=M_X(s)g(s)+N_X(s)\xi(s)+C_X(s)p,\qquad
 \xi'=A_X(s)\xi+B_X(s)g+D_X(s)p .
\tag{10}
$$
Here $\xi$ contains $z,u$ and optionally running integrals, and $p$ contains $v,d_*$. Indeed one differentiation of (8) acts on $z$ according to (4), on $u$ according to its scalar ODE, and on smooth coefficient rows. It produces the instantaneous value of $g$ and never $g_s$. The matrices are finite for fixed $N$. Endpoint and integral prescriptions for $p,\xi(0)$ are those of §2 and this section. Each definite integral may instead be represented by a first-order scalar or vector state with zero initial value and a final evaluation. For fixed $g$ these prescriptions determine the constants and all states uniquely: first compute $v$ from the explicit integral in §2, integrate $z$, compute $d_*$, and finally integrate $u$. All forward, backward and angular integrations here have bounded interval lengths.

At $X_*$ equations (2)–(4) show $T_{X_*}=I$ **on all** functions of $s$; in (10) the direct coefficient $M_{X_*}=I$. The operator depends continuously on $X$ in the norm $C^0_s\to C^0_s$, uniformly in phase. More explicitly, the reference map to $(z,v)$ is bounded in the sup norm by (5). Every further row in (8)–(10), including the derivative of its coefficients, is a finite composition of coefficient products, bounded definite or Volterra integrations, divisions by the strict denominators of R1281 §3, and derivatives of $X$ up to a fixed order. Ordinary ODE variation of constants bounds sup norms of the new state maps and their changes by a constant times the changes of those coefficients and boundary functionals. On a sufficiently small $C^k$ neighborhood for a fixed $k$ (for instance $k=6$ suffices for the formulas above), one has
$$
 \sup_t\|T_X-I\|_{C^0_s\to C^0_s}<1/2,\qquad
 \sup_{s,t}\|M_X-I\|<1/2 .
$$
The same estimates hold on the cut interval for continuous functions without a periodicity condition: (4) still enforces equality of state endpoint values, the algebra $T_{X_*}=I$ is pointwise, and none of the estimates use matching of source endpoint values. This observation allows the finite ordinary inverse on the cut to be used directly.

Here is a smooth tame realization of the inverse with its parameter dependence. Substitute $g=M_X^{-1}(f_1-N_X\xi-C_Xp)$ into the second equation (10) and the endpoint and integral prescriptions. Integrate the resulting finite linear system on the cut with initial unknowns $\xi(0),p$ and impose those prescriptions. There is one scalar condition per integration constant or prescribed moment: states $z$ start at $(V(L,0)-I)^*v$, $u$ and running-integral states start at zero, and $v,d_*$ each equal their prescribed final integrals. This is a square linear boundary matrix. Its homogeneous kernel is zero: it would give a continuous solution of $T_Xg=0$ on the cut, hence $g=0$ by the preceding bound, and the original ordered prescriptions then force all states and constants zero. Its inverse is uniformly bounded near the compact reference. Variation of constants and this finite matrix give $g$ for full $f_1$. For periodic $f_1$ the inverse is the periodic $C^0$ solution, since $T_X$ preserves periodicity and the same Neumann estimate holds there. For smooth periodic $f_1$, substitution in (10) and the original periodic, flat-ended control gives equality of all jets inductively. One can also differentiate $g=M_X^{-1}(f_1-N_X\xi-C_Xp)$ on the two sides, using the periodically matched equations for $z,u,b$. Running integrals used for scalar endpoint data are constants in the output except through their prescribed endpoint evaluations.

All solutions of the auxiliary finite linear ODEs are smooth tame functions of their coefficients and forcings on bounded low-norm sets. For example, the sup norm of the fundamental matrix and its inverse is bounded by the exponential of the length times the coefficient bound. Commuting $s,t$ derivatives with the integral equation gives products of derivatives of coefficients with derivatives of smaller order of the matrix, controlled by variation of constants and the product interpolation inequality. Equivalently each differentiated Volterra series is bounded by the same exponential times finite sums of products of coefficient derivatives with total order at most the chosen order. Interpolation bounds each such product by one top norm times bounded low norms. Matrix inversion near an invertible matrix obeys the same estimates by its adjugate and determinant formulas. Together with the fixed derivatives of $X$ in (8)–(10) this gives a smooth tame inverse with a fixed derivative loss in $X$, including the passive phase. There is no iteration of a loss of one $s$ derivative of $f_1$. In particular $W_XT_X^{-1}f_1$ exactly realizes the selected speed functions while preserving the two full rows. To handle arbitrary row data first use $R_X$ on them and then subtract the speed contribution of this actual variation from the prescribed speed source before applying (8)–(10).

## 4. Actual marks, nonlinear section and decrease of the whole error

At the reference the field $yE_2-y_\phi n$ with $y$ a linear combination of $\sin((N+2)\phi)$ and $\cos((N+2)\phi)$ independent of $s$ preserves both rows. By (3) its speed variation $\mathcal D y$ has only degrees $N+1,N+3$. Choose $y(\pi),y'(\pi)$ to give the parallel vector $-U$ at the marked angle, possible because these two profiles span the two scalar evaluations. They may depend smoothly on phase. The pair of values has nonzero difference in the marked chord direction: in the original horizontal pose $U$ is the horizontal inward normal at both marked stations and the radial component of the half chord is at least $b>.56$ by R1281 §3. For nearby $X$ project this *world* field into the exact derivative kernel of the first three outputs of (1) using the complete right inverse just constructed. Its marked length component remains bounded away from zero. Use a scalar multiple for that component and the five independent effects of translations and rotations on a pair of distinct points for the remainder, exactly as in R1280 §4. These rigid variations change none of the metric data, including the speed. This proves (1) with the marks for arbitrary smooth data at each phase.

We spell out the nonlinear use and preservation of the original input. Use a smooth time multiplier $e=t$ on $[0,1]$. For compact smooth gradings one may extend the parameter by a smooth periodic function equal to $t$ there and lying in a small enlargement of the interval elsewhere, with the profiles extended smoothly and the strict margins preserved. Set $e$ equal to that extended parameter. Then
$$
 g_*=\Pi_N(H_0-H)/e
$$
is smooth also at zeros of $e$ by the fundamental theorem of calculus. At $X_*$ use the right inverse in (1) for source $(0,0,g_*,0,0)$ and denote its world field by $W_1$. Its component along $T$ has degree at most $M$ or one: before mark corrections it is the $x$ from (4), the angular mark-length field has zero such component, and rigid variations add only degrees zero and one.

For explicit spatial sections also choose $m=M+3$, $x=\sin(2\pi s/L)\cos(m\phi)$. Set $Y=\mathcal D x-x_\phi/\rho$ and $y=-\tfrac12\int_s^{s+L/2}Y(u,\phi)\,du$. Actual half-periodicity of the reference coefficients makes $Y$ antiperiodic and gives $y_s=Y$ on the whole closed circle. Thus (2) preserves both rows, and its speed variation has lowest possible angular degree $m-2>N$. Make its two mark variations zero by the angular mark field and rigid motions above. Add the resulting kernel field to $W_1$, calling the sum $W$. At $s=L/4$ the $\cos(m\phi)$ coefficient of $W\cdot T$ is one with cosine coefficient normalized to give one for $\cos(m\phi)$ itself.

Seek $X_\eta=X_*+\eta eW+\eta^2 e^2 Z_\eta$. Prescribe the original $\Phi$ and both marks and prescribe
$$
 \Pi_N|X_{\eta,s}|=\Pi_N H+\eta\,\Pi_N(H_0-H).
\tag{11}
$$
Divide the residual in (1) by $\eta^2e^2$. This extends smoothly at all its zeros: the first variation has been chosen exactly, the position evaluation is linear, and the exact integral Taylor remainder of the positive smooth norm around $(X_*)_s$ treats the speed. Its derivative with respect to $Z$ at every nearby argument is $D\mathcal J_{N,X_*+\eta eW+\eta^2 e^2Z}$. At $\eta=0$ use the reference right inverse to cancel the whole second order Taylor term with $Z_*$. The augmented map sending $(\eta,Z)$ to $(\eta,\text{rescaled residual})$ has an open-neighborhood smooth tame right inverse for its derivative: copy the scalar input and apply the right inverse of (1) after subtracting the true partial derivative in $\eta$ times this input. Hamilton's surjective Nash–Moser theorem III.1.1.3 gives a smooth local section at $(0,0)$ through $(0,Z_*)$, and hence an actual solution for all sufficiently small $|\eta|$. This uses the complete source functions on compact spatial and phase domains. At $t=0$ the entire original $X_*(0)$ remains exact. For the cited version of the theorem see R. S. Hamilton, *The inverse function theorem of Nash and Moser*, Bull. Amer. Math. Soc. 7 (1982), 65–222, p. 172, [original publication](https://doi.org/10.1090/S0273-0979-1982-15004-2).

At the distinguished station any plane through the perturbed material circle would have a unit normal $T+O(\eta e)$, using the uniform area of the reference triangle at angles $0,2\pi/3,4\pi/3$. The reference circle dotted with any constant normal has no $m$-th coefficient. The coefficient for the perturbed curve is therefore $\eta e[1+O(\eta e)]$. This excludes planarity at every positive phase for any sufficiently small fixed nonzero $\eta$. The full signed normal product of $X_*$ at any fixed radius between $.261$ and $.263$ is an embedding uniformly in phase by R1281 §2. Its compact-domain differential and separated far points persist under $C^2$ perturbation (apply also with phase as an unchanged coordinate). Thus reach remains $>.261$, while $D_0<2.601$ is unchanged, the two true mark positions preserve the $>.730$ material witness, and the endpoint diameter still gives image distance $>.23$ for the full Euclidean quotient.

Finally, let $E_*=H-H_0$ and take the real $L^2$ norm over the full $s,\phi,t$ product with fixed material measures $ds,d\phi/(2\pi),dt$. The baseline error has only first harmonics, because each speed has constant term one. Its norm is strictly positive: equality of the full angular speed would give the two components of the parallel curvature vector, in the frame rotated by the constant section clock at each phase. Uniqueness for the ordinary Bishop frame and center position equations would give the reference initial tube up to a rigid motion, whereas the terminal diameter exceeds $3.08$ and $D_0<2.601$. Smoothness then gives positive product norm. By orthogonality and (11),
$$
 \|\,|X_{\eta,s}|-H_0\,\|_2^2
   =(1-\eta)^2\|E_*\|_2^2+
          \|(I-\Pi_N)|X_{\eta,s}|\|_2^2
   =(1-2\eta)\|E_*\|_2^2+O_N(\eta^2).
$$
The remainder estimate is for a genuine smooth family and the fixed initial metric. It yields strict finite decrease for small $\eta>0$. No uniform control on the inverse of (5) as $N$ increases has been used, and the complementary physical speed and its maximum remain to be paid in any full isometry construction.
