# R1272. A freely steered complete longitude on the moderate tube, with exact world return, independent axial displacement and a two-sided isometric strip

**Proved.** On the single analytic torus metric of R1267 at its initial phase, there is a smooth one-parameter family of actual isometric strips containing the whole longitude $v=0$. The phase zero strip is the original tube strip. Every phase is defined on the same positive transverse width, has the complete material $q$ period and admits an injective signed surface-normal product on $|\sigma|\le .200$. The axial alternating mean of the four quarter-longitude labels starts at zero and at the final phase exceeds $1.29\,10^{-6}$ in original length units. The resulting material lower bound allows both components of $O(3)$. The construction independently controls the quarter frame angle and this true axial observable by changing the mixed second form on two specified parts of the same longitude.

The strip width is uniform but unquantified. The missing part of the transverse circle, including the elliptic region, has not been attached. The displacement proved here is smaller than the required macroscopic displacement. The whole torus of R1267 at other phases was a different comparison and its eight-point estimate does not become an estimate for this new isometric family.

R1263 fixes a center curvature profile by reparameterizing its tangent indicatrix and retains a torsion-mismatch coefficient on the tube. Here the material longitudinal normal and geodesic curvatures stay at their original stations and the mixed *surface* curvature is controlled directly. R1266 and R1269 construct whole transverse circles with narrow collars at four longitudinal cuts. We instead start at a longitude of the actual R1267 metric, close its entire physical period exactly, and develop in the opposite coordinate. The implicit scalar adjustment below enforces the world frame angle of the newly obtained longitudinal curve, rather than setting its four positions to a prescribed comparison curve.

## 1. The actual common metric on the complete longitude

Use the initial phase of [R1267](R1267-a-moderate-fixed-parameter-gives-a-complete-thick-tube-and-the-same-conformal-reduction.md). Here $B=1/256$, $a_*=\sqrt{1-B^2}$, $e=10^{-4}$, $\rho=.23$, $q=\theta+(e/4)\sin4\theta$, $\lambda=1+e\cos4\theta$, $u=2\theta$, $V=(\sin^2u+B^2\cos^2u)^{1/2}$ and
$$
 k=\frac{\pi}{2J_B},\qquad J_B=\int_0^{\pi/2} V^{-1}\,du .
$$
The quarter length in material $q$ is $L=\pi/2$. Write $T=\Gamma_q$ for the source unit tangent. In the periodic Bishop frame $E_1,E_2$ chosen in R1258 with zero spin angle at $q=0$, put $\kappa_i=T_q\cdot E_i$ and
$$
 c_*(q,v)=\kappa_1\cos v+\kappa_2\sin v,\qquad
 h=1-\rho c_*,\qquad g=h^2dq^2+\rho^2dv^2 .
$$
The reference surface is $X=\Gamma+\rho(E_1\cos v+E_2\sin v)$. On the entire $v=0$ longitude write $C=X(\cdot,0)$, $h_0=h(\cdot,0)$, $Y=E_2$, $\nu=-E_1$. Thus $C_q=h_0 T$, $T\times Y=\nu$. Its signed geodesic and normal curvatures and its mixed second form are
$$
 k_g=\kappa_2/h_0,\qquad a=-\kappa_1/h_0,\qquad m_0=0.
 \tag{1}
$$

Here $\kappa_1$ is positive through a full period. Indeed on $0\le u\le\pi$, put $s=(k/2)\operatorname{arsinh}(a_*\sin u/B)$ and $w=2a_*\sin u/V$. The spin and the two original curvature components in R1258 give
$$
 \kappa_1=(k\cos s+w\sin s)/\lambda,\qquad
 \kappa_2=(k\sin s-w\cos s)/\lambda .
$$
One has $0\le s<\pi/4$, since $\operatorname{arsinh}(a_*/B)=\int_0^{\pi/2}a_*\cos u\,du/V<J_B$. The other quarters have $\kappa_1(q+L)=\kappa_1(q)$ and $\kappa_2(q+L)=-\kappa_2(q)$. Since $V\ge\max(B,2u/\pi)$ on $[0,\pi/2]$, $k\ge1/(1+\log256)>.15$. Using the actual R1267 bound $|T_q|<2.016$ gives everywhere
$$
 \kappa_1>.105,\quad .534<h_0\le1,\quad .105<|a|<3.78 .
 \tag{2}
$$
The Gaussian curvature is $K=-c_*/(\rho h)$. In particular it is uniformly negative on $|v|\le.02$, since $c_* \ge .105\cos(.02)-2.016\sin(.02)>.06$. These inequalities permit real, periodic hyperbolic evolution from $v=0$.

Use the reference centering for which $S_0=\operatorname{diag}(J,-1)$ acts by $q\mapsto q+L$ on this longitude, with $J$ the positive horizontal quarter turn. The reference frame transforms as $(T,Y,\nu)\mapsto(S_0T,-S_0Y,S_0\nu)$. About the midpoint $q_m=L/2$ of its first quarter, $h_0$ is even, $T_z$ is odd, the horizontal $x$ coordinate of $C$ is odd and its $y$ coordinate is even in the square convention of R1267. This follows by $u\mapsto\pi-u$, the even clock and the odd heading about $\pi/2$. Both end heights are zero.

## 2. One real control and the exact nonlinear frame and position

Allow an arbitrary smooth real $m(q)$ of compact support in $(0,L)$. On this interval let
$$
 R_q=h_0 m R[T]_\times,\quad R(0)=I,\qquad
 C_m(q)=P+\int_0^q h_0 R T\,dq,\qquad P=C(0).
 \tag{3}
$$
Here $[w]_\times z=w\times z$. The motion is in $SO(3)$ and the actual frame is $(RT,RY,R\nu)$. Its Darboux equations per unit arclength are
$$
 T^{\rm new}_s=k_gY^{\rm new}+a\nu^{\rm new},\quad
 Y^{\rm new}_s=-k_gT^{\rm new}+m\nu^{\rm new},\quad
 \nu^{\rm new}_s=-aT^{\rm new}-mY^{\rm new}.
$$
Thus (3) preserves the prescribed longitudinal speed, geodesic curvature and normal curvature. It is a physical change of mixed second form. Neither the spatial curvature $\sqrt{k_g^2+a^2}$ nor an angular clock is moved to a different material station.

Set
$$
 S=R(L)S_0,\quad d=C_m(L)-SP,\quad G(x)=Sx+d .
$$
With $m(q+L)=-m(q)$ the next actual quarter is $GC_m$ with frame $(ST^{\rm new},-SY^{\rm new},S\nu^{\rm new})$. This follows from the Darboux equations, the signs in (1) and uniqueness, including the translation. All derivatives agree at the joins because $m$ vanishes on neighborhoods of both endpoints. Impose just
$$
                             \operatorname{tr}S=-1.             \tag{4}
$$
An improper orthogonal three-matrix of trace $-1$ has eigenvalues $-1,i,-i$. Therefore $I-S$ is invertible, $S^4=I$ and $I+S+S^2+S^3=0$. It follows that $G^4$ is the identity for every actual $d$. The entire longitude has true position and frame period.

Write $w(S)=\operatorname{axial}((S-S^T)/2)$, where $\operatorname{axial}([z]_\times)=z$. Under (4), $|w(S)|=1$ and $Sw(S)=-w(S)$. For the four fixed material labels $(jL,0)$ the alternating vector mean is $\frac14\sum_{j=0}^3(-1)^jG^jP$. With $G$ centered at its unique fixed point, this is the projection of the centered $P$ onto the negative eigenaxis. Its norm is the absolute value of
$$
                        Z=\tfrac12 w(S)\cdot(P-C_m(L)).         \tag{5}
$$
We use the same smooth polynomial expression off (4) to differentiate. At the reference $w(S_0)=\mathbf e_z$ and $Z=0$. For any two phases the difference of the two norms in (5) in absolute value is a lower bound for the largest of the four matched material errors modulo the entire Euclidean group. Translations cancel in the alternating mean and every orthogonal part preserves its norm.

## 3. Two actual response densities and the finite displacement

At $m=0$ let the input variation be $f(q)$. Differentiation in (3) gives
$$
 W(q)=\int_0^q h_0 f T,\quad \delta R=[W]_\times,\quad
 \delta C_m(L)=\int_0^L f(s) C'(s)\times(C(L)-C(s))\,ds .
$$
All primes in this formula denote $q$ derivatives. The rotation response is
$$
 \delta\operatorname{tr}S=-2 W_z(L).
$$
At the reference, the derivative of $w(S)$ is $-(I+J)W_\perp(L)/2$ in the horizontal plane with zero vertical component. For example differentiate the negative eigenvector equation to get $(I+J)\delta w=W\times\mathbf e_z$ horizontally. Its length factor is $\sin(\pi/2)$ with vanishing first derivative. Since $C(L)=S_0P$, substitution into (5) yields the second response
$$
 2\delta Z=\int_0^L f(q)
          \big[(P+C(L)-C(q))\times C'(q)\big]_z\,dq .           \tag{6}
$$
This kernel is even about $q_m$. It depends on the motion of the negative axis as well as on the endpoint position.

For the actual input the kernel has a strict sign near $q_m$. In the centered square coordinates, if $d_0$ is the horizontal center-curve quarter chord and $b_0$ its outward midpoint bow, then the horizontal positions at $0,L$ are $(\mp d_0/2,-d_0/2)+\rho(\pm1,1)/\sqrt2$, respectively, with the upper signs at zero. At $q_m$ the position is $(0,-d_0/2-b_0+\rho\cos s_m)$ and $T(q_m)=(1,0,0)$. R1267 (8)--(12) and the clock integral $4e=.0004$ give $d_0>.992$ and $b_0<.046$ (even allowing $.0008$ change to the centered bow). Hence the midpoint $y$ excess over $P+C(L)$ is
$$
 d_0/2-b_0+\rho(\cos s_m-\sqrt2)>.28 .
$$
On $|q-q_m|\le.01$, (2) and $|T_q|<2.016$ give $T_x>.979$, $|T_y|<.021$, horizontal $x$ error at most $.01$ and $y$ excess at least $.27$. Thus the kernel in (6) divided by $h_0$ exceeds $.26$ throughout this actual interval.

Let $\phi(x)=\exp(1-1/(1-x^2))$ for $|x|<1$, zero outside. Use translates $\phi((q-j)/.01)$, centered at the indicated real $j$. Define $f_e$ as the positive bump at $q_m$, $f_o$ as the bump at $.15$ minus its reflection at $L-.15$, each divided by its own weighted $L^1(h_0dq)$ norm. They are even and odd, respectively. Their weighted norms are exactly one and their sup norms are $<270$ by $h_0>.534$ and $\phi\ge e^{-1/3}>.7$ on $|x|\le.5$. On the positive odd bump $T_z=a_*\cos(2\theta)>.94$ and its reflection changes sign. For $m=x f_o+y f_e$ the Jacobian at zero satisfies
$$
 \partial_x\operatorname{tr}S<-1.88,\quad
 \partial_y\operatorname{tr}S=0,\quad
 \partial_x Z=0,\qquad \partial_y Z>.13 .                       \tag{7}
$$

Here are explicit finite remainder bounds. Orthogonal variation of constants in (3) gives $\|R-I\|\le |x|+|y|$, $\|\partial_iR\|\le1$, $\|\partial_i\partial_jR\|\le2$ uniformly on the quarter. The latter bound follows by the two ordered double integrals of normalized controls. The same derivative bounds hold for $S$. Each second partial of $\operatorname{tr}S$ has absolute value at most $6$. The first and second derivatives of $C_m(L)$ have norms at most $L$ and $2L$, since $h_0\le1$. The linear map $S\mapsto w(S)$ has operator norm at most one for the spectral matrix norm, and $|P-C_m(L)|\le L$. Each second partial of $Z$ is consequently bounded by $3L<5$.

For every $0\le y\le10^{-5}$ the opposite signs of $\operatorname{tr}S+1$ at $x=\pm4 y^2$ for $y>0$ follow from (7) and Taylor's error $3(|x|+|y|)^2$. The $x$ derivative stays strictly negative on that bracket. There is a unique smooth solution $x(y)$ there, with $x(0)=0$. Formula (5) on this actual solution gives
$$
 Z(x(y),y)>.13y-\tfrac52(y+4y^2)^2 \quad(y>0),\qquad
                  Z(x(10^{-5}),10^{-5})>1.29\,10^{-6}.         \tag{8}
$$
This is a fixed finite physical range with exact angle and position return. The parameter may be run as $y=10^{-5}t$, $0\le t\le1$.

## 4. Whole-period hyperbolic development in the other coordinate

Let $z=\rho v$ and use the orthonormal directions $h^{-1}\partial_q,\partial_z$. Write the second form as $(a,m;c)$ with $c=(K+m^2)/a$. The prescribed data at $z=0$ are (1) and the actual $m$ from (3), extended over all four quarters. Since there $K=a/\rho$, the initial transverse curvature is exactly
$$
                         c=1/\rho+m^2/a .                       \tag{9}
$$
Codazzi is the real periodic system
$$
 a_z=h^{-1}m_q+(h_z/h)(c-a),\qquad
 m_z=h^{-1}c_q-2(h_z/h)m .                                       \tag{10}
$$
Put $k_-=\sqrt{-K}$, $P_+=(m+k_-)/a$, $P_-=(m-k_-)/a$. With $D=h_z/h$, (10) is equivalently
$$
 \begin{aligned}
 (\partial_z-P_-h^{-1}\partial_q)P_+
   &=-D P_-(1+P_+^2)+(k_{-,z}-P_+k_{-,q}/h)/a,\\
 (\partial_z-P_+h^{-1}\partial_q)P_-
   &=-D P_+(1+P_-^2)-(k_{-,z}-P_-k_{-,q}/h)/a ,
 \end{aligned}                                                    \tag{11}
$$
with $a=2k_-/(P_+-P_-)$. The data are smooth on a compact parameter interval, $k_->0$ in a fixed open collar by (2), and the two initial real characteristic speeds are uniformly separated. Thus the solution exists in both $z$ directions on a shared positive width, on the whole $q$ circle.

For clarity, the local smooth characteristic argument requires no solution of an elliptic Cauchy problem. On a closed smaller box in $(P_+,P_-)$ about the compact initial range away from the diagonal, the two speeds and sources have bounded derivatives of each fixed order. Successive linear transports along the preceding speeds preserve a uniform supremum bound and a uniform first derivative bound for sufficiently small $|z|$ by the characteristic ODE and Grönwall. For example the $q$ derivative of a transported component obeys the source derivative plus the speed derivative times that component's first derivative. For a fixed bound $M>2(1+\|\partial_q P_\pm(0)\|_\infty)$ these inequalities map the bound $M$ to itself on a common interval. Differences in the sup norm have factor $C|z|(1+M)$, so the iteration converges. With smooth data uniform second derivative estimates on a smaller interval follow by differentiating the linear transports twice: the preceding second derivatives enter linearly with bounded multipliers and the current second derivatives obey a linear Grönwall bound. This gives strong $C^1$ convergence after shrinking once. Differentiation of (11) then gives successively the higher derivatives by linear transport and Grönwall on a common smaller characteristic interval, and the same procedure with the compact external parameter yields the regularity needed for continuity (indeed smooth dependence) in the spatial $C^2$ topology. Lifting $q$ to the line and periodic uniqueness gives the circle solution. No analytic angular smallness is imposed.

Gauss holds pointwise by the formula for $c$. The metric connection and these two-form coefficients give a flat Gauss--Weingarten connection and a closed position coframe after developing the frame on the universal cover. On $z=0$ the initial frame and positions already satisfy the actual tangential equations by (3), with zero position period and identity frame holonomy by (4). Therefore the unique development with that anchor descends over the full $q$ circle. Its first and second derivatives realize this one $g$ and this one second form. At parameter zero it coincides with the actual reference strip by uniqueness. Orientation reversal in the $v$ component of the quarter glide is harmless: the copied data on $z=0$ have the stated signs and the complete metric is glide invariant. Uniqueness of (10) and the world anchor give $F(q+L,z)=G F(q,-z)$ after restriction to a symmetric strip.

## 5. All ordered signed normals on a common strip

We give full injectivity over the longitude, including distant quarters. First restrict the signed normal product to its central two-dimensional ribbon,
$$
                         D(q,\sigma)=C_m(q)+\sigma \nu_m(q).
$$
Uniformly for $|\sigma|\le.201$, this ribbon lies within $.00027$ of $\Gamma(q)+(\rho-\sigma)E_1(q)$. Indeed write $\delta=10^{-5}+4\,10^{-10}$. By (3) and the product formula for the copied frames, each moved frame differs from the reference frame by an orthogonal matrix within $4\delta<.000041$ of identity. Integration of $C'_m=h_0T_m$ over the full $2\pi$ bounds its position error by $.000258$. The additional normal error is at most $.201(.000041)$.

The unique reference center foot $\widehat q$ is defined on the entire straight segment between these two ribbon points: its distance from $\Gamma$ is $<.432<.445$, using R1267 for the actual reference center reach. In the original tube coordinates,
$$
 d\widehat q(X)=\frac{T(\widehat q)\cdot X}
 {1-\Gamma''(\widehat q)\cdot(D-\Gamma(\widehat q))}.
$$
The denominator is between $1-.432(2.016)$ and $1+.432(2.016)$, so the foot variation along the segment is $<.0022$ in arclength (the derivative norm is $<7.8$). The tangent and $E_1$ at $\widehat q$ differ from their original values at $q$ by $<.00444$.

The two scalar coordinates of the ribbon that will distinguish all of its points are $\widehat q$ and $s_1=(D-\Gamma(\widehat q))\cdot E_1(\widehat q)$. For every space vector $X$, $ds_1(X)=X\cdot E_1(\widehat q)$ by the Bishop property and the foot orthogonality. Also
$$
 D_q=h_0(1-\sigma a)T_m-\sigma h_0mY_m,\qquad D_\sigma=\nu_m .
$$
Here $|m|<.00271$, $h_0(1-\sigma a)>.128$ and $h_0(1-\sigma a)<1.77$. The foot derivative bounds just given and the moved-frame error yield
$$
 \widehat q_q>.067,\qquad |\widehat q_\sigma|<.036,\qquad
 |(s_1)_q|<.009,\qquad (s_1)_\sigma<-.999 .
$$
For example the numerator for $\widehat q_q$ exceeds $.128(1-.0045^2/2)-.201(.00271)>.127$, and its denominator is $<1.872$. These are uniform bounds for both signs of $\sigma$ and every phase. At each $\sigma$, $\widehat q$ is a degree-one strictly increasing circle map, since its lift is within $.0022$ of the identity. At fixed $\widehat q$, $s_1$ is strictly decreasing, with derivative at most $-.999+.009(.036)/.067<0$. This proves injectivity of the full central ribbon for all ordered pairs.

On $z=0$ the physical shape matrix has operator norm $<4.36$ by (2), (9), $|m|<.00271$ and the row sums. Consequently the normal map on $(q,z,\sigma)$ has nonsingular differential there throughout $|\sigma|\le.201$. For a uniform extension, include the phase as an unchanged extra coordinate. The map is locally injective near every central ribbon point by the inverse function theorem, with a smooth continuation slightly beyond the parameter endpoints if necessary. If increasingly thin strips failed global injectivity on $|\sigma|\le.200$, a compact subsequence of colliding pairs at a common phase would limit to the central ribbon. Its global injectivity would identify both limits, contradicting local injectivity at that limit. The differential remains nonsingular there on a smaller common width by compactness. This proves the claimed full signed product, not merely a bound on the focal radii or a check at four cuts.

All of the original full torus at phase zero has $D_0<1.975$ by R1267, so $.200$ exceeds one tenth of that diameter. An extension of this movie over the missing transverse range would also have to control contacts between that extension and the strip. A normal product for this open strip does not certify the closed-surface reach of an unknown extension. Neither (8) nor the strip norm asserts the macroscopic material threshold.

This is an analytic argument from the specified finite parameters. No scientific calculation or trial was executed, and the original Run163 source and budget are unchanged.
