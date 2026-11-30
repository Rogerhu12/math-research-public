# R1209. A nonlinear two-rim shooting problem on the full R1205 meridian and its actual spatial mixed response

2026-11-30 UTC. Fix the original unregistered R1205 material and its initial metric. This construction permits the two cylindrical cap directrices to be independently prescribed near the R1205 comparison, including its full finite phases. It solves both coordinate speed equations on the complete moving product and joins the true transverse positions, tangents and second derivatives of the two disks to the two spatial walls. It also supplies the mixed response on a full curved meridian interval and a nonzero spatial perturbation preserving the two rims. The original passive endcaps in the longitudinal direction still require a separate return. R1210 excludes the prescribed hard upper cap in any exact full solution; the construction here enforces two metric entries and exposes the remaining one.

## 1. The real angular problem on one entire side

Write $u$ for R1205's true periodic capsule-perimeter arclength, $y$ for the true longitudinal material station, and $P_0(u)=(C_x'(u),0,C_z'(u))$. Take the positive $x$ side from upper flat cap to lower flat cap, with the orientation for which $C_x'=\cos\alpha,\ C_z'=\sin\alpha$. The smooth function $\alpha$ goes from $0$ to $-\pi$; it is constant only on the flat rim collars and equatorial flat collar. Let $I=[-.20,.425]$ be the actual moving longitudinal interval. For $d=.051(1-2t)$ write $T_d(y)=(0,\cos\theta_d,\sin\theta_d)$ for R1205's actual top unit tangent. Fix the undeformed left-tail cross section at $y=-.20$. The required reference angle between the two unit derivatives satisfies $\cos\omega=P_0\cdot T_{d_0}=C_z'\sin\theta_{d_0}$; in particular $|P_0\times T_d|>\cos(.205)>.979$ on the complete side at all phases.

For a spatial unit loop derivative $P(u,y)$ and a real scalar $m(u,y)$, determine $Q$ by an ordinary differential equation on this entire side:
$$
 Q_u=m n,\quad Q(0,y)=T_a(y),\qquad
 n={P\times Q\over |P\times Q|}.
 \tag{1}
$$
Here $T_a$ is the actual unit tangent of the chosen first cap directrix. We allow a second genuine unit tangent $T_b(y)$, in the same $yz$ plane. Require both $T_a$ and $T_b$ to lie within $10^{-7}$ of $T_d$ in $C^0$. One can set $T_a=T_b=T_d$ at every phase, or use two different directions with that bound. They are to depend smoothly on $y$ and on phase, to agree with $T_d$ in collars of both ends of $I$, and their cap curves can be integrated from their original left-tail locations. Require the cap and control perturbations to vanish at phase zero so that the reference position and reference metric are the R1205 originals. Uniform compact support of the angular inputs suffices throughout this result. Small $C^0$ here controls existence of the moving cross section; higher requested space derivatives must be present for the resulting jets.

The output $Q$ remains unit. At a chosen $y$ and $u$ it is a genuine position derivative. Its change from its start satisfies $|Q(u)-T_a|\le\int|m|\,du$. We control the two observable components $(e_x\cdot Q,N_d\cdot Q)$, where $N_d=(0,-\sin\theta_d,\cos\theta_d)$. Write $u_1,u_2$ for the true upper and lower stations with $\alpha=-\pi/4,-3\pi/4$, respectively. Choose nonnegative smooth windows $b_i$ of integral one with support $|u-u_i|<.001$. This lies strictly inside each curved meridian quarter and is disjoint from every flat cap. For example set $v=(u-u_i)/.001$, use $\exp[-1/(1-v^2)]$ for $|v|<1$, extend it by zero outside, and normalize its integral. Each window has supremum below $1900$: its unnormalized numerator is at most $e^{-1}$ and on the central half of its interval is at least $e^{-4/3}$. They are fixed physical windows, independent of phase. The free input $f$ is any smooth scalar on the side and $I$, compactly supported away from the $u$ lips and the two longitudinal ends (it may vanish on the windows as well), with $\|f\|_\infty<10^{-7}$. Set
$$
 m=f+\beta_1 b_1+\beta_2 b_2. 
 \tag{2}
$$
The two coefficients are solved at each $y$, not chosen once to match a single sample or a sum over $y$.

## 2. The two actual steering directions

At the whole R1205 comparison $P=P_0,T_a=T_b=T_d,f=\beta=0$ the derivative of the two components of $Q$ at the bottom is the projection of the two actual integrals $\int b_i n_0\,du$. In the orthonormal target coordinates $(e_x,N_d)$ the integrand is
$$
 n_0={-\sin\alpha\cos\theta_d\,e_x+\cos\alpha N_d
       \over\sqrt{1-\sin^2\alpha\sin^2\theta_d}} .
$$
At the two centers these are $(\cos\theta_d,\pm1)/\sqrt{1+\cos^2\theta_d}$. The least singular value of their column matrix exceeds $.97$. Variation of $n_0$ in $u$ has norm at most $2 K_m/\cos\beta<7.75$; averaging over the two true windows changes the whole operator norm by less than $.011$. Denote the resulting measured integral matrix by $A_d(y)$. At all phases and all $y$ its inverse has norm below $1.05$. Both coordinates determine the desired unit vector itself near $T_d$; the positive $T_d$ component is fixed by its norm.

Here are sufficient estimates for the finite displacement. As long as $\|P-P_0\|_\infty\le10^{-5}$ and $|\beta|\le10^{-4}$, one has $\int|m|\le\ell\,10^{-7}+\sqrt2\,10^{-4}<.000142$, where $\ell<.856$ is the whole side length. Therefore $Q$ stays within $.000143$ of $T_d$ and $|P\times Q|>.978$. For the normalizing map the Lipschitz constant in its cross product argument is at most $1/.978$. Differentiating (1) with respect to $\beta$ and integrating, or iterating its integral inequality, gives
$$
 \|D_\beta Q\|_\infty\le e^{.000142/.978}\sqrt2<1.416 .
$$
The derivative of the bottom observable differs from $A_d$ by less than $.002$ in operator norm. Indeed the contribution from differentiating the normal under its own small integral is at most $.000142(1.416)/.978$, and the direct columns change from their reference normals by at most $2(.000154)/.978$ each before the two-column norm. No sphere-coordinate denominator approaches zero. The output at $\beta=0$ has norm at most $.856\,10^{-7}+10^{-7}$. Its target has norm below $10^{-7}$. Multiplication by $A_d^{-1}$ in the fixed-point equation for $\beta$ consequently gives a contraction of the stated ball into itself: the Lipschitz constant is below $.003$, and its value at zero is below $3.1\,10^{-7}$. The unique branch returned near zero satisfies the stronger bound $|\beta|<3.2\,10^{-7}$. In particular $\|m\|_\infty<.00087$, including at both actual windows. These estimates do not assert global uniqueness for unrestricted controls. 

The right side evolution is now
$$
 P_y=m n,\qquad P(u,-.20)=P_0(u),                                   \tag{3}
$$
where (1)–(2) are solved from the current $P$ and the true cap inputs whenever the right side of (3) is evaluated. This is a regular ordinary differential equation in the Banach space of continuous tangent fields on the closed side interval, on the open cross-product domain above. The normal ODE in $u$ depends locally Lipschitzly on $P$ by its integral inequality. The two-by-two solve has a locally Lipschitz inverse by the displayed uniform margin. The right side is therefore locally Lipschitz in $P$. Its norm is below $.00087$ throughout the numerical neighborhood; integration across $.625$ changes $P$ by at most $.000544$. This first-exit bound retains the assumed $10^{-5}$ neighborhood if used alone only when the inputs are chosen smaller. With the stated $10^{-7}$ inputs the improved $|\beta|<3.2\,10^{-7}$ and $\sup b_i<1900$ give $.00087$ as above; accordingly the immediate numerical bound across $.625$ is $.000544$, which is larger than $10^{-5}$. We give an explicit feedback estimate to avoid treating this first bound as a continuation proof.

Let $p=\|P-P_0\|_\infty$. For the same inputs and $p\le .001$ the normalization bound and contraction proof still give $\|D_\beta{\rm output}-A_d\|<.004$ on $|\beta|\le10^{-4}$. Repeating it gives $|\beta|<3.2\,10^{-7}$ independently of $p$ because at $\beta=0$ the error from the free control is bounded by its own integral and the target error (the change of $P$ alone has no effect on $Q$ for $m=0$). Indeed for $p\le.001$ the two normals differ by at most $2(.00115)/.977$, the two-column change by less than $.0034$ plus the $.00022$ integral term. Hence the bound $.00087$ on $\|m\|_\infty$ persists throughout $p\le .001$. The actual displacement through the whole interval is below $.000544<.001$. At the ends of the angular-support interval the data are zero and the calculated feedback is zero. Unit length of $P$ follows from $P_y\cdot P=0$. For smooth data these are equations in $C^k$ as well for any finite $k$: differentiating the Volterra ODE and the two-coordinate implicit equations gives bounded $C^k$ norms on the finite interval by induction, using the same nonzero cross product and the same two-by-two inverse. More precisely the highest $u$ derivative of (1) has a linear forcing in the highest derivative of $P,m$, and (2) contains only $u$ integrals, smooth fixed windows and scalar coefficients depending on $y$; after $y$ differentiation the same inverse determines the highest $y$ derivative of $\beta$. Gronwall gives extension in each finite norm; smooth phase dependence follows from the same differentiations. No angular derivative loss or small-time continuation in each of infinitely many Fourier modes is needed here.

## 3. Integration, true reflection, and what remains to close

Let $s_x=\operatorname{diag}(-1,1,1)$. Denote by $\Gamma_a$ the upper right-lip trace in the plane $x=W$, starting at its actual R1205 left-tail position with derivative $T_a$. On the right side set
$$
 F(u,y)=\Gamma_a(y)+\int_0^u P(v,y)\,dv .
$$
Then $F_y=Q$ by (1) and (3), and $F_u=P$. Both are unit by construction. Thus in the original R1205 material side these two rows of the full first form agree **exactly**, independently of the mixed entry. Near the lower rim $P=-e_x$ is constant, $Q=T_b$ is constant in $u$. Integrating in $y$ gives
$$
 \Gamma_b(y)=\Gamma_a(y)+\int_0^\ell P(v,y)\,dv .
$$
Its $x$-coordinate remains $W$ (with the initial lower coordinate chosen accordingly), since its derivative $Q(\ell)\cdot e_x$ is zero. The straight portions of the two generalized cylindrical disks over the entire $x$ interval now attach: use their actual $yz$ directrices and keep $F_x=e_x$ in the upper and lower cap coordinates. All the cap jets at both lips match, because the three coordinates are genuinely the same fields on open straight rim collars there. On the left side reflect the entire right position by $s_x$ with the corresponding reversal of meridian labels. The reflection agrees on the two cap boundaries $x=\pm W$ when each cap is written from its symmetry plane $x=0$. It gives the correct position, both first derivatives and all three second derivatives there. The whole closed $u$ period has zero position return and zero differentiated frame return at every $y$. In particular no mismatch vector is hidden by simply translating a bottom face after the construction. The bottom translation is determined by the spatial integral and its derivative, with its original left-tail value prescribed once; it is not an independent registration at each $y$.

This constructs the two active walls through the full physical longitudinal interval. Beyond its right end the cross-section derivative can have changed. If $m=0$ there, the continuation is a straight cylinder over that actual final closed space curve, and there is no automatic attachment to the original passive endcap. Equations (1)–(3) do not control this second functional position/frame return along $y$ or its actual normalized tube. They also do not fix the R1205 all-angle mixed function
$$
 \mathcal A[P](u,y)=P(u,y)\cdot Q(u,y)-p_{d_0}(y)C_z'(u).              \tag{4}
$$
Its values at the two caps vanish, since the material transverse tangents there are orthogonal to the $yz$ cap directions; it need not vanish at intermediate stations. At $m=0,T_a=T_b=T_d$ this is exactly the original R1205 comparison on the whole moving side at that phase, with its original mixed error. The feedback has the same quantitative existence neighborhood for every one of those baseline phases.

## 4. One spatial mixed response and its actual finite-rim inverse order

We give a direction that preserves both prescribed cap directions and all the two-speed identities at the finite perturbation level. Take any compact curved subarc of the right side outside both steering windows. Use a nonzero smooth $G(u)$ supported strictly in this subarc, equal to $\cos(\alpha(u)-\alpha(u_*))$ near one interior label $u_*$. Set, with smooth compact angular support $\chi$ in the interior of $I$,
$$
 f(u,y)=D(u,y)\left[\partial_u\left({G'(u)\over\alpha'(u)}\right)+\alpha'(u)G(u)\right]\chi(y),\qquad
 D=(1-\sin^2\alpha\,\sin^2\theta_d)^{1/2}.
 \tag{5}
$$
The quotient is only formed on the interior of the curved arc; extend the resulting source by zero. Scale (5) by a sufficiently small real amplitude to stay in the stated $C^0$ range. Higher frequencies are allowed with correspondingly smaller amplitudes. At the zero-control comparison the first variations are $\delta Q(u)=\int_0^u \delta m\,n_0\,dv$ and $\delta P(u)=\int_{-.20}^y\delta m\,n_0\,dv$. The meridian Volterra term in $\delta\mathcal A$ due to (5) is precisely
$$
 \cos\theta_d\,G(u)\chi(y).
$$
Indeed $G$ is the integral of $\sin(\alpha(u)-\alpha(v)) f(v,y)\chi(y)^{-1}/D(v,y)$: differentiating the sine kernel gives the cosine companion $G'/\alpha'$, and differentiating this companion yields $f\chi^{-1}/D-\alpha'G$. Compact support makes both endpoint moments zero on the entire side, so the linearized steering coefficients vanish identically for this direction. At $u_*$ the bracketed expression in (5) vanishes, since its chosen $G$ locally solves the homogeneous equation. The history contribution $\delta P(u_*)\cdot T_d$ therefore vanishes. Thus the real closed-rim mixed response at that station is $\cos\theta_d\,\chi(y)$ at first order. It comes from a spatially nonzero normal mixed derivative $F_{uy}$ on the supporting intervals. This supplies a directional response under the honest cap and closed-meridian constraints. It is not a right inverse for arbitrary mixed functions on all caps, flat collars and passive ends. The operator in (5) costs two meridian derivatives on the curved compact subarc; its coefficient degenerates where $\alpha'=0$. No extension of this inverse across those zeros or nonlinear all-row convergence is asserted.
