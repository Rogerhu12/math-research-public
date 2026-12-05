# R420. The positive Airy boundary symbol on the genuine physical Jacobi space

Let $Q$ be an admissible complete primitive for the fixed positive disk in [R399](R399-finite-amplitude-full-physical-mixed-curvature-chart-on-the-R395-disks.md). Use the inward meridional direction and the unchanged material angle $\theta$ on its limiting rim. Write $a_*=a(0)$, $\kappa=K_y(0)>0$ and $C_0=C[Q]$. On any arc $I$ on which $Q$ is smooth, [R416](R416-local-smooth-positive-root-jets-on-smooth-primitive-arcs.md) supplies smooth positive-side coefficients through the root, and [R418](R418-differentiating-the-complete-positive-root-primitive-chart.md) supplies the genuine Jacobi variation for an admissible direction $\phi=\delta Q$ smooth on $I$. A global $C^{1,1}$ input with the hypotheses of the receiving-arc assertion of R418 suffices. Let
$$
 c=\delta C,\qquad v=B/C,\qquad W=\delta B-v\,\delta C,\qquad
 d_A=-\operatorname{Ai}'(0)/\operatorname{Ai}(0)>0 .
$$
Unadorned $\delta B,\delta C$ are variations at fixed material angle. On the root, with $D=-i\partial_\theta$ and the zero Fourier mode of fractional multipliers set to zero, the positive Cauchy relation is
$$
 W_0=d_A\,a_*^{1/3}\kappa^{1/3} C_0^{-2/3}
                  i\,\operatorname{sgn}(D)|D|^{-1/3}c_0+E .         \tag{1}
$$
Here and below a subscript $0$ denotes the rim. The coefficient uses the actual positive solution.

Precisely, take cutoffs $\chi,\chi_1,\chi_2$ supported in $I$, each of the last two equal to one on a neighborhood of the support of its predecessor. For every real $s$ the norm in $H^{s+2/3}$ of $\chi$ times the difference in (1), with $\chi_1 c_0$ in the multiplier, is at most
$$
        C_{s,\chi,\chi_1,\chi_2,Q}
       \big(\|\chi_2 c_0\|_{H^s}+\operatorname{osc}\phi\big).       \tag{2}
$$
Shrinking nested neighborhoods between these cutoffs is allowed. On a smooth entire circle no cutoffs are required. In that case, for $s>-1/2$ and the normalization $\langle\phi\rangle=0$, $\operatorname{osc}\phi$ on the right can be replaced by $\|\Pi_{\le N}\phi\|_2$ for a finite $N$ depending on $s$ and the base. Thus on the genuine Cauchy data with this finite head fixed to zero the remainder gains $2/3$ of an angular derivative from the circular trace; the principal term gains $1/3$. The assertion holds across zeros of $B_0$. It is a relation on states regular through the interior pole, and does not suppose that every prescribed circular trace is in their range.

## Physical system and root normalization

Inside the positive disk the base Gauss equation is $AC-B^2=K$. Its linearization yields
$$
 \delta A=2v W+(v^2-K/C^2)c .
$$
The true Codazzi equations give
$c_y=(\delta B)_\theta/a+b(\delta A-c)$ and
$(\delta B)_y=(\delta A)_\theta/a-2b\,\delta B$, with $b=a_y/a$. Substitution and the identity $\delta B=W+vc$ give a closed first-order system
$$
 \begin{split}
 (\partial_y-v\,\partial_\theta/a)c&=a^{-1}W_\theta+L_1(c,W),\\
 (\partial_y-v\,\partial_\theta/a)W&=-K(a C^2)^{-1}c_\theta+L_2(c,W).
                                                                    \tag{3}
 \end{split}
$$
Here $L_1,L_2$ are order-zero real linear forms with smooth coefficients on the chosen arc and collar. In the second equation the $c_\theta$ coefficients $v^2/a$ cancel and the two $W_\theta$ terms leave $v W_\theta/a$ before transport is moved to the left. Base derivatives of $v$ only multiply undifferentiated variations.

Use the fixed *base* flow $\theta=\Theta(y,x)$ solving $\Theta_y=-v(y,\Theta)/a$, $\Theta(0,x)=x$. It has positive Jacobian $L=\Theta_x$ and $L(0,x)=1$. Pull (3) back by this flow. The two derivative coefficients are $A_1=(aL)^{-1}$ and $y B_1=K/(a C^2 L)$ with the sign in (3); $B_1$ is smooth positive on the collar. Write $h(x)=a_* C_0(x)/\sqrt\kappa$, $g(x)=C_0(x)/\sqrt\kappa$, let $\xi_x=h(x)$, and set $w=g(x)W(y,\Theta)$. In this section let $c$ also denote its pullback. Thus $A_1(0)h/g=1$ and $B_1(0)h g=1$. The system on the smooth arc becomes
$$
 c_y=A w_\xi+L_c(c,w),\qquad w_y=-yG c_\xi+L_w(c,w),\qquad
          A=1+yA_e,\quad G=1+yG_e .                               \tag{4}
$$
The coefficients, including $A_e,G_e$, are smooth; $A,G$ are bounded above and below by positive constants. Differentiation of the angular scale $g$ contributes only to $L_c$. Globally one uses the circle whose length is $\int h\,dx$ over one period. Locally the positive $h$ extends smoothly to a circle and gives a global angular diffeomorphism there; the solution is used only on compactly supported subarcs of the true smooth region.

We need a low norm of this *true* state for localization and the artificial top. Center $\phi$ by subtracting its mean, which leaves the tensor unchanged. The normalized primitive satisfies $\|\delta q\|_\infty\le\|\phi\|_\infty\le\operatorname{osc}\phi$ by comparison and R418. In any compact strictly positive band all derivatives of the tensor variation are bounded by $C_m\operatorname{osc}\phi$. Indeed the scalar homogeneous equation R399(5) has fixed smooth coefficients there, and its interior estimates followed by $a\delta A=\partial_y\delta q$, $a^2\delta B=\partial_\theta\delta q$ and the cofactor relation give these bounds. For the root collar, R418(2) before passage to the derivative controls $\delta P$ globally in $L^\infty_y H^{-2}_\theta$ and $\delta p$ in $L^\infty_y H^{-1}_\theta$ by $C\operatorname{osc}\phi$, where $P=aC,\ p=a^2B$. For the derivative this follows by taking a straight directional sequence whenever available, or by using $\phi_i\to\phi$, centering and passing against local smooth tests. For every cutoff compactly contained in the smooth arc, smooth pullback, multiplication and the limit imply
$$
 \|\chi(c,w)\|_{L^\infty_y H^{-2}_\xi}\le C_\chi\operatorname{osc}\phi.
                                                                    \tag{5}
$$
Consequently all cutoff negative norms used below are bounded without any division by a small variation parameter. The positive interior and the admissible full primitive have already selected the Jacobi state.

## Grushin energy controlled by the circular trace

Write $H^t$ for angular Sobolev space in $\xi$ and $L^2H^t$ for its square integral in $y$. We establish, on any sufficiently short subcollar over a smaller arc, for $t=s-1/3$,
$$
 \|c_y\|_{L^2H^t}+\|\sqrt y\,c_\xi\|_{L^2H^t}
 +\|c\|_{L^2H^{t+2/3}}+\|w\|_{L^2H^{t+1}}
   \le C_s\big(\|\chi_2 c_0\|_{H^{t+1/3}}+\operatorname{osc}\phi\big).
                                                                    \tag{6}
$$
The left side is localized by any fixed angular cutoff supported in the smaller arc. We prove this estimate for the smooth solutions given by R418 on these strips. Its constants use the base coefficients and cutoffs only.

Choose a smooth radial cutoff $\eta$ supported within the smooth strip and equal to one near zero, and an angular cutoff $\psi$ in the arc. Define $p=\eta\psi c,\ z=\eta\psi w$ just in this argument. By (4)
$$
 p_y=A z_\xi+F,\qquad z_y=-yG p_\xi+H ,
$$
where
$$
 F=L_c(p,z)+\eta'\psi c-\eta A\psi' w,\qquad
 H=L_w(p,z)+\eta'\psi w+\eta yG\psi' c .
$$
Extend $A,G$ smoothly and positively off the support, and set $f=1/A$. Eliminating $z_\xi$ gives the exact scalar equation
$$
       (f p_y)_y+(yG p_\xi)_\xi=(f F)_y+H_\xi .                    \tag{7}
$$
In particular the two highest derivative terms have the same elliptic energy sign. Let $\Lambda=(1+D_\xi^2)^{1/2}$. For an old bound on a larger supported region put
$$
 B_t=\|\psi_{\rm wide}(c,w)\|_{L^2 H^{t+1/3}}+\operatorname{osc}\phi ,
$$
with $\psi_{\rm wide}=1$ on a neighborhood of $\operatorname{supp}\psi$ and cut off radially on a larger strip if necessary. Interior contributions on $\operatorname{supp}\eta'$ cost $C_t\operatorname{osc}\phi$. All coefficient multiplications are bounded in each fixed $H^r$. Hence
$\|F\|_{L^2H^t}+\|H\|_{L^2H^{t+1/3}}\le C_t B_t$.

Use the lift $P=\eta(y)e^{-y\Lambda^{2/3}}p(0)$ and $d=p-P$, which vanishes at the bottom and top. Direct integration of each Fourier exponential gives
$$
 \|P_y\|_{L^2H^t}+\|\sqrt y P_\xi\|_{L^2H^t}
                +\|P\|_{L^2H^{t+2/3}}\le C_t\|p(0)\|_{H^{t+1/3}}.
$$
For $d$ with zero trace at zero its $L^2H^{t+2/3}$ norm is bounded by a constant times $\|d_y\|_{L^2H^t}+\|\sqrt y d_\xi\|_{L^2H^t}$. For a nonzero frequency of magnitude $n\ge1$ split at $n^{-2/3}$. Above that scale use the angular term; below it use $d(y)=\int_0^y d_y$. The finite small frequencies use the same vertical integral on the strip. Squaring and summing yields the assertion for every real $t$.

Apply $\Lambda^t$ to (7) and test by $\Lambda^t d$. The principal positive expression on $d$ bounds $\|d_y\|_{L^2H^t}^2+\|\sqrt y d_\xi\|_{L^2H^t}^2$. The lift costs its displayed norm times the energy norm. For a smooth coefficient $k$, the commutator estimate $\|[\Lambda^t,k]v\|_2\le C_t\|v\|_{H^{t-1}}$ holds for all real $t$. Indeed in Fourier variables the multiplier difference at output and input $m,n$ is bounded by $C_t|m-n|\langle m-n\rangle^{|t-1|}\langle n\rangle^{t-1}$ by the mean-value formula (with the harmless circle frequency scale). The Fourier coefficients of $k$ decay to every fixed order and convolution gives the estimate. For the $f p_y$ commutator use $p_y=A z_\xi+F$ to bound its cost by $C_t B_t$. For the $G\sqrt y p_\xi$ commutator the lost derivative is paid by $\|\sqrt y p\|_{L^2H^t}\le C_t B_t$. The differentiated source in $y$ costs $C_tB_t\|d_y\|_{L^2H^t}$. For the angular source use
$$
 \left|\int\Lambda^t H\,\partial_\xi\Lambda^t d\right|
                  \le \|H\|_{L^2H^{t+1/3}}\|d\|_{L^2H^{t+2/3}} .
$$
There is no factor $1/\sqrt y$ in this pairing. All boundary terms vanish because $d$ is zero there. These estimates give the first three norms in (6) for $p$, bounded by $C_t(\|p(0)\|_{H^{t+1/3}}+B_t)$. Finally $z_\xi=f(p_y-F)$ and the mean of $z$ is paid by (5), giving the fourth norm at order $t+1$ for $z$ with the same bound.

Whenever $t+1/3\le-2$, (5) pays the wider old bulk norm directly. For a prescribed higher $t$, pass to smaller nested arcs and strips a finite number of times, increasing $t$ by at most $1/3$ each time. The previous third and fourth norms control the needed wider $L^2 H^{t+1/3}$ norm, since their orders at the old $t'$ are $t'+2/3$ and $t'+1$. Each required boundary norm is controlled by the final order of $\chi_2 c_0$ using support separation. This proves (6). All angular projections and lifts act after localizing; the only input from outside the smooth region is already included in (5) and the interior compact-band estimate.

## Airy boundary calculation on those states

Choose possibly smaller cutoffs $\eta,\psi$ than in (6), equal to one where the output is wanted. Use $p,z,F,H$ as in (7), extended by zero past the collar top. With $A=1+yA_e,\ G=1+yG_e$ on their support, the exact constant-principal equations are
$$
 p_y=z_\xi+F^\sharp,\qquad z_y=-y p_\xi+H^\sharp,\quad
 F^\sharp=y A_e z_\xi+F,\qquad H^\sharp=-y^2 G_e p_\xi+H.          \tag{8}
$$
Terms with angular cutoff derivatives require tags on slightly wider arcs in (6). Terms with $\eta'$ are controlled in every fixed norm by the strict interior estimate. If
$M_s=\|\chi_2 c_0\|_{H^s}+\operatorname{osc}\phi$, (6) with $t=s-1/3$ gives
$$
 \begin{split}
 \|F\|_{L^2H^{s+1/3}}+\|H\|_{L^2H^{s+1/3}}&\le C_s M_s,\\
 \|A_e z_\xi\|_{L^2H^{s-1/3}}+
                   \|G_e p_\xi\|_{L^2H^{s-2/3}}&\le C_s M_s .
                                                                    \tag{9}
 \end{split}
$$
All estimates concern the actual positive solution on a collar. They do not impose a stable boundary condition at an artificial interior circle.

Use angular harmonics $e^{in\xi}$ with $n$ in the dual period lattice; below $n\ne0$. Let $a_n(y)=\operatorname{Ai}(|n|^{2/3}y)/\operatorname{Ai}(0)$. It satisfies $a_n''=n^2 y a_n$, $a_n(0)=1$. Differentiate the first equation (8) and use the second. Integration against $a_n$ yields
$$
 z_n(0)= {a_n'(0)\over i n}p_n(0)
       -\int_0^\infty a_n H_n^\sharp\,dy
       +{1\over i n}\int_0^\infty a_n'(F^\sharp)_n\,dy.            \tag{10}
$$
Indeed $p_n''-n^2 y p_n=i n H^\sharp_n+(F^\sharp_n)'$. The boundary $F^\sharp_n(0)$ from this last derivative cancels the same summand in $p_n'(0)$. At the top the cutoff functions vanish. The leading multiplier in (10) is $d_A i\,\operatorname{sgn}(n)|n|^{-1/3}$. The Airy equation, initial values and exponential decay of $\operatorname{Ai},\operatorname{Ai}'$ on the positive real ray give, by dilation for $|n|\ge1$,
$$
 \|a_n\|_{L^2_y}\le C |n|^{-1/3},\quad
 \|y^2a_n\|_2\le C |n|^{-5/3},\quad
 \|a_n'\|_2\le C |n|^{1/3},\quad
 \|y a_n'\|_2\le C |n|^{-1/3}.
$$
See [NIST DLMF §9.2](https://dlmf.nist.gov/9.2) and [§9.7](https://dlmf.nist.gov/9.7). Thus the $H$ integral gains $1/3$ over its $L^2H^{s+1/3}$ order, the $G_e p_\xi$ integral gains $5/3$ over $s-2/3$, the $F$ integral gains $2/3$ over $s+1/3$, and the $A_e z_\xi$ integral gains $4/3$ over $s-1/3$. Formally these are direct Cauchy–Schwarz estimates at each Fourier mode, followed by the $\ell^2$ sum of (9). Hence the complete remainder in (10) is bounded by $C_s M_s$ in $H^{s+2/3}$. The zero mode of $z(0)$, and any finitely many small frequencies, cost at most $C M_s$: the boundary identity $\delta B(0)=\phi'/a_*^2$ bounds the localized mixed row in $H^{-1}$ by $C\operatorname{osc}\phi$ by angular integration by parts, and R414 bounds the localized circular row in $H^{-2}$ by the same quantity. Smooth multiplication and the angular coordinate change preserve these negative norms. These facts also pay the finite modes of $p(0)$ when needed.

Return to physical angle. If $T_\xi=i\,\operatorname{sgn}(D_\xi)|D_\xi|^{-1/3}$ and $\xi=\Xi(x)$, the pullback of $T_\xi$ applied to the transported root function is $h(x)^{1/3} T_x$ plus an operator $H^s\to H^{s+4/3}$. Here is the local kernel check. Up to a universal constant the singular periodic kernel of $T$ near the diagonal is $\operatorname{sgn}(r)|r|^{-2/3}$, with smooth error. This follows from the Fourier transform of the odd homogeneous kernel, by damping its sine integral and rescaling in frequency. Periodization adds a smooth local function: the two tails at opposite period translates cancel to order $O(k^{-5/3})$, and every derivative of positive order has an absolutely summable tail. The coefficient of the local kernel is independent of the period when the convolution uses Lebesgue measure, as is also seen by scaling the period. In the transformed kernel replace $r$ by $\Xi(x)-\Xi(x-r)$ and include the Jacobian $h(x-r)$. Since $h>0$, the leading singularity is precisely $h(x)^{1/3}$ times the old one. The error and its $\partial_x^i\partial_r^j$ derivatives, in coordinates $(x,r)$, are bounded by $C_{ij}|r|^{1/3-j}$ on either side of zero. To see the operator bound, split into smooth shells $|r|\asymp2^{-k}$. The Fourier transform in $r$ on each shell is bounded by $C_{i,L}2^{-4k/3}\min(1,(2^{-k}|n|)^{-L})$, also after each fixed $\partial_x^i$, by integration by parts. Summing with $L>4/3$ gives $C_i\langle n\rangle^{-4/3}$ and arbitrarily rapid decay in the output minus input frequency after Fourier transformation in $x$. The $\ell^2$ convolution bound proves the claim at every real $s$. A smooth global diffeomorphism extending the local one, with separated cutoffs, gives the same argument on an arc.

Choose $\psi=1$ on the output neighborhood with support where $\chi_1=1$. At the rim $x=\theta$, $z_0=\psi g W_0$ and $p_0=\psi c_0$. Replacing $\psi c_0$ by $\chi_1 c_0$ after output localization has a smooth separated-support kernel and is bounded in every fixed output norm by $C_s\|\chi_2 c_0\|_{H^s}$ (or by the local weak row bound for lower-order data). Finally
$$
               h^{1/3}/g=a_*^{1/3}\kappa^{1/3} C_0^{-2/3}.
$$
This proves (1)–(2), including the sign in the fixed material orientation. The calculation selects the decaying Airy multiplier through (10) for the actual interior-regular state. No assumption on an independently chosen root $c_0$ entered the calculation.

## Finite low data on a globally smooth disk

If the entire base and direction are smooth, omit all angular cutoffs. From (1)–(2) and the true mixed datum,
$$
 \phi'=a_*^2(W_0+v_0c_0),\qquad
 \|\phi\|_{H^{s+1}}
       \le C_s(\|c_0\|_{H^s}+\|\phi\|_\infty),\qquad
 \langle\phi\rangle=0 .
$$
Indeed the order $-1/3$ principal multiplier, order $0$ smooth multiplication and the remainder bound control the derivative in $H^s$, and the constant in (2) can use $2\|\phi\|_\infty$. For $s>-1/2$ the Cauchy–Schwarz tail bound
$\|(1-\Pi_{\le N})\phi\|_\infty
   \le C_s N^{-s-1/2}\|\phi\|_{H^{s+1}}$
holds on the circle. Pick $N$ large enough to absorb half of $\|\phi\|_\infty$. The finite low part has $\|\Pi_{\le N}\phi\|_\infty\le C_N\|\Pi_{\le N}\phi\|_2$. This proves the claimed finite-head estimate, including for $s=0$ and $s=1$. In particular any globally smooth state with $c_0=0$ and this head zero has $\phi=0$, so vanishes by R418. Thus the kernel of the circular-trace projection on the genuine smooth Jacobi space has finite dimension. Formula (1) gives its principal high-frequency Cauchy relation; a range theorem for that projection, the negative-side transmission inverse, and the nonlinear seam equation are further questions.

## The complete prescribed mixed row through zeros of the background shear

For the same smooth receiving arc and cutoffs, the actual derivative at a fixed base satisfies for every real $s$
$$
 \|\chi c_0\|_{H^s}+\|\chi v_0 c_0\|_{H^{s+1/3}}
 \le C_s\big(\|\chi_2\phi'\|_{H^{s+1/3}}+\operatorname{osc}\phi\big).
                                                                    \tag{11}
$$
In particular there is at most a $1/3$ angular derivative loss from the *prescribed mixed row* to the circular response through all zeros of $B_0$. On compact subarcs where $|v_0|$ is bounded below, multiplication by $1/v_0$ gives the same-order local response bound. For globally smooth data these statements hold without cutoffs. Their constants depend on the base and cutoffs and are uniform on families with common R399/R413 collar bounds and enough uniform smooth seminorms on the wider arc for the indicated finite order.

For the proof extend $v_0$ as a real smooth coefficient and the positive coefficient $d=d_A a_*^{1/3}\kappa^{1/3}C_0^{-2/3}$ as a smooth coefficient with a fixed positive lower bound. Write $u=\psi c_0$ for a supported cutoff, $M=i\operatorname{sgn}(D)|D|^{-1/3}$. Multiplying the true boundary condition $\phi'/a_*^2=v_0 c_0+W_0$ and using (2) at order $s-1/3$ gives
$$
 \psi\phi'/a_*^2=v_0 u+d M u+e,\qquad
 \|e\|_{H^{s+1/3}}\le C_s(\|\psi_{\rm wide}c_0\|_{H^{s-1/3}}
                                         +\operatorname{osc}\phi). \tag{12}
$$
Here $\psi_{\rm wide}$ is one on a larger neighborhood. Moving $\psi$ through $M$ costs order $-4/3$, since the difference of cutoff values vanishes to first order on the diagonal of its kernel; the shell proof following (10) applies. Terms separated from the output have smooth kernels. Angular integrals and norms in the rest of this argument are on the physical circle.

Let $P_\pm$ be the positive and negative frequency projections omitting zero, and $u_\pm=P_\pm u$. The commutator $[P_\pm,k]$ with a smooth coefficient $k$ is smoothing between any two fixed Sobolev orders: its nonzero entries connect opposite-sign indices (or zero), so $|m-n|\ge\max(|m|,|n|)$ and the coefficient Fourier factor $\widehat k(m-n)$ decays to arbitrarily high order. Such terms, including the localized mean, cost $C_s\operatorname{osc}\phi$ by the weak $H^{-2}$ bound on $u$. On either half axis one may replace $|D|^{-1/3}$ by $\Lambda^{-1/3}$ in the tested equation at a cost bounded by $C_s\|u\|_{H^{s-1/3}}$ in $H^{s+1/3}$; the multiplier difference is of order $-7/3$ at infinity. Thus applying $P_\pm$ to (12) gives a relation for $v_0 u_\pm\pm i d\Lambda^{-1/3}u_\pm$ with right-hand side bounded in $H^{s+1/3}$ by $C_s(\|\psi\phi'\|_{H^{s+1/3}}+\|\psi_{\rm wide}c_0\|_{H^{s-1/3}}+\operatorname{osc}\phi)$.

Use the imaginary part of the complex pairing against $\Lambda^{2s+1/3}u_\pm$, taking the sign appropriate to the chosen half axis. Since $v_0$ is real, its contribution is bounded in absolute value by $C_s\|u_\pm\|_{H^{s-1/3}}^2$: twice that imaginary part is, up to $i$, the quadratic form of $[\Lambda^{2s+1/3},v_0]$, of order $2s-2/3$. The Sobolev commutator estimate used at (7) holds between any two shifted orders by the identical Fourier convolution proof. The signed imaginary part from the second term is
$$
 \int d\,|\Lambda^s u_\pm|^2+
 O\big(\|u_\pm\|_{H^s}\|u_\pm\|_{H^{s-1}}\big),
$$
because $\Lambda^{s+1/3}d\Lambda^{-1/3}=d\Lambda^s+
[\Lambda^{s+1/3},d]\Lambda^{-1/3}$. The observed right-hand side pairs with norm at most $\|u_\pm\|_{H^s}$ times its $H^{s+1/3}$ bound. Positivity of $d$, Cauchy's inequality, summation over the two signs and the low-mode bound give
$$
 \|\psi c_0\|_{H^s}\le C_s\big(
 \|\psi\phi'\|_{H^{s+1/3}}+\|\psi_{\rm wide} c_0\|_{H^{s-1/3}}
                                 +\operatorname{osc}\phi\big).
$$
Starting with the local $H^{-2}$ bound and finitely many nested cutoffs, this proves the first estimate in (11) at any higher order. At orders at most $-2$ the same first estimate already follows from the weak bound. To obtain the second term use (12): $M u$ in $H^{s+1/3}$ is controlled by that just-proved $H^s$ norm and the remainder by the same estimate at order $s-1/3$ on a wider arc. No division by $v_0$ was used across its zeros.

The estimates also compare actual nonlinear outputs on a straight path of inputs lying in a common admissible box, with the indicated uniform smooth bounds globally or on the receiving arc and common global $C^{1,1}$ bounds as appropriate. At each parameter (11) applies to the constant direction $Q_1-Q_0$. The resulting derivative along the path is continuous by R418 and its receiving-arc assertion; at the two endpoints one can use the one-sided limit. Integrating the first term of (11) gives
$$
 \|\chi(C[Q_1]-C[Q_0])\|_{H^s}
 \le C_s\big(\|\chi_2(Q_1-Q_0)'\|_{H^{s+1/3}}
                     +\operatorname{osc}(Q_1-Q_0)\big).
$$
This uniformity uses bounded higher base seminorms for the coefficients in the proof. It supplies no fixed-order smallness radius for a nonlinear inverse.
