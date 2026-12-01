# R1260. Physical motion of closed longitudes cancels the mixed circulation, fixes the swept area and decreases a positive shear energy

**Proved.** On the actual thick moving tori of R1258–59 there is a smooth motion in which different closed longitudinal curves undergo different spatial rotations and translations. One material clock and two periodic world displacements solve two entire functions of section angle. At every time and every section angle, the integral of the mixed metric coefficient around the longitude is zero and the longitude integral of the area density has its exact initial value. The longitudinal metric coefficient itself is pointwise exact. Where a longitude is moved by a nonzero angular velocity in the section coordinate, its weighted mean-square longitudinal shear decreases by an explicit strictly positive amount compared with the same registration before the spatial motion. These surfaces also have $D_0<1.927$, reach at least $.21$, $\delta_{\rm mat}>.49$ and $\delta_E>0$. Their remaining local mixed and transverse metric errors are specified in §6. Their convergence to zero has not been established.

## 1. The complete surface and its longitudinal circulations

Use $B=2^{-128}$, $a=(1-B^2)^{1/2}$, $e=10^{-4}$, $\rho=.23$, the common Bishop anchor of R1259 and its true arclength coordinate $s$. Write $\theta+(e/4)\sin4\theta=s$, $u=\theta-t/2$ and $0\le t\le t_1=\pi/2$. With $e_v=(\cos v,\sin v)$ and the Bishop directors $E=(E_1,E_2)$ define
$$
 Z=Ee_v,\quad S=Ee_v',\quad X=\Gamma_t+\rho Z,\qquad X_s=h_t T,\quad X_v=\rho S,\qquad
 h_t=1-\rho\,\gamma_t(s)\cdot e_v .
$$
Here $s$ and $v$ each range over a full $2\pi$ period, $T=(V e_\alpha,a\cos2u)$, $V=(B^2+a^2\sin^22u)^{1/2}$, and $\alpha_u=k/V$ increases by $\pi/2$ each quarter circle. The bounds $.539<h_t<1.461$ and $|\Gamma_t''|<2.001$ hold on every phase. Set the spatial center to put the average of the center curve at the origin. The orthogonal map $U$ that rotates the horizontal plane by $\pi/2$ and reverses height then obeys
$$
 X(s+\pi/2,-v)=UX(s,v),\quad T(s+\pi/2)=UT(s),\quad S(s+\pi/2,-v)=-US(s,v).
 \tag{1}
$$
The same centering applies to every time. Write $J_z x=e_z\times x$ and
$$
 D(s,v,t)=J_zX\cdot T,\quad L(v,t)=\oint h_tD\,ds,\quad L_0(v)=\oint h_t\,ds=\oint h_0\,dq .
$$
The final equality follows from the full period of the Bishop curvature primitive in R1259.

There is a uniform *positive* bound $D>.269 B$. Indeed the horizontal projection of $\Gamma$ is a strictly convex plane loop because its positive-speed heading makes one strictly increasing turn. For clarity, every tangent support inequality follows by integrating the normal component of the tangent, which changes sign once between a station and its next turn. Opposite and adjacent supporting lines at a minimizer of the centered support distance bound a square of side twice the inradius by the quarter symmetry. Its perimeter bounds the perimeter of the convex body, for example by integrating widths. But the horizontal curve length is $\int V(1+e\cos4\theta)d\theta\ge4(1-e)$, since $V\ge|\sin2u|$. Its centered inradius is therefore at least $(1-e)/2$. For each $v$, the full horizontal $X$ loop has the same heading, still positive speed $h_t V$, and every point moves by at most $\rho$ from the center loop. The convex support drops by at most $\rho$ in any direction. As $D$ equals the actual outward support times $V$, this proves the bound.

Use the real world motion and material registration
$$
 F(q,v,t)=R_z(\phi(v,t))\,X(s(q,v,t),v,t)+b(v,t)e_z,\qquad p=\phi_v,\quad d=b_v .
 \tag{2}
$$
Rotation and translation do not alter the existing length of any longitude. Away from azimuths where the motion varies, they are an ordinary rigid displacement. Both $p$ and $d$ below genuinely vary with $v$ at the chosen positive phases.

## 2. Fixing the entire swept-area function by spatial motion

Before material registration the magnitude of the actual area element is $h_t|\rho S+\Pi(pJ_zX+de_z)|$, with $\Pi=I-TT^t$. Define its integral
$$
 {\cal A}_v(p,d)=\oint h_t\,|\rho S+\Pi(pJ_zX+de_z)|\,ds .
 \tag{3}
$$
The omitted parameter $t$ is always the actual phase of $X$. On a uniform neighborhood of $(0,0)$ the vector inside the norm has length $>\rho/2$, so this function is smooth in all variables, and real analytic in $t,p,d$ locally. At $(0,0)$ its value is $\rho L_0(v)$, with derivatives $J=\oint h_t S\cdot J_zX\,ds$ and $Z_0=\oint h_t S_z\,ds$. For $v=0$, $S=E_2$ and $(E_2)_z=V\cos\psi$, where
$$
 \psi=-(k/2)\operatorname{arsinh}(a\sin(2u)/B),\qquad
 |\psi|<\pi/4 .
$$
Indeed $k=\pi/(2\int_0^{\pi/2}(B^2+a^2\sin^2w)^{-1/2}dw)$ and inserting $a\cos w$ in the numerator of that integral gives $\operatorname{arsinh}(a/B)$. At $v=\pi$ the sign of $S_z$ reverses. On fixed neighborhoods of the two angles $Z_0$ thus has opposite signs bounded away from zero uniformly in time. Within these neighborhoods the scalar implicit function theorem gives $d=d_{t,v}(p)$, smooth, $d(0)=0$, $d'(0)=-J/Z_0$, such that (3) is *exactly* $\rho L_0(v)$. From (1),
$$
 {\cal A}_{-v}(-p,d)={\cal A}_v(p,d),\qquad d_{t,-v}(-p)=d_{t,v}(p).
 \tag{4}
$$

At the terminal phase $J=0$ for every $v$. Here are the spatial symmetries needed for that assertion. Reflection $u\mapsto\pi/2-u$ leaves the terminal arclength weighting $1-e\cos4u$ unchanged, changes the sign of the vertical tangent and reflects the heading about its value at $u=\pi/4$. If $Q$ is that horizontal reflection and $D_*=(Q,-1)$, then $T_{\rm ref}=D_*T$. The horizontal tangent-normal director $L_h=e_{\alpha+\pi/2}$ transforms to $-D_*L_h$, the second director $T\times L_h$ to $-D_*(T\times L_h)$, and $\psi$ is unchanged. Hence both Bishop vectors transform by $-D_*$. Parameter reversal and centering give $\Gamma_{\rm ref}=-D_*\Gamma$. Thus $X,S$ transform at *fixed* $v$ by the same vertical-plane reflection $-D_*$, $h_t$ is unchanged, and $J_z$ anticommutes with this reflection. The integral for $J$ vanishes.

At terminal time the second derivative in the yaw direction is
$$
 ({\cal A}_v)_{pp}(0,0)=\rho^{-1}\oint h_t (J_zX\cdot Z)^2\,ds .
 \tag{5}
$$
It is strictly positive on two pairs of section intervals, one pair close to $0$ and one close to $\pi$. In fact $J_zX\cdot Z=J_z\Gamma\cdot Z$. At the actual $u=0$, $E_1^h=e_{\alpha+\pi/2}$ and $E_2^h=-a e_\alpha$ are independent horizontal vectors. Also $\Gamma^h\ne0$ by the support bound. The dot product in this last display at $u=0$ is a nonzero first trigonometric harmonic of $v$, with only two zeros. Choose a small $v_*>0$ avoiding its zeros near $0,\pi$ at $v_*,\pi-v_*$. Equation (4) gives the same strict second derivative at the reflected angles. Take small disjoint closed intervals about these four points, within the two preceding sign neighborhoods. The minimum of (5) on them is positive. All choices are made once on this exact input.

Differentiating (3) twice along $d(p)$ proves more generally
$$
 d''(0)=-\frac{1}{\rho Z_0}
 \oint h_t\big[ Z\cdot(J_zX-(J/Z_0)e_z)\big]^2\,ds .              \tag{6}
$$
By (5), on a time neighborhood of $t_1$ this quantity is strictly negative with a uniform margin on the pair close to zero and strictly positive on the pair close to $\pi$.

## 3. The two signed periods

On each interval pair select two linearly independent smooth, odd, periodic functions supported in its interior. They can be made by reflecting two disjoint bumps. On their real two-dimensional span consider the time-dependent linear functional
$$
 \ell_t(P)=\oint (J/Z_0)P\,dv .
$$
Both components are real analytic in $t$ near $t_1$. This follows from uniform complex neighborhoods in $t$ for the fixed positive denominators and the explicit analytic old tube on the compact integration circles; the test bumps need no analyticity in $v$. There is a smooth time-dependent unit vector in the kernel on a smaller one-sided time interval. If both components vanish identically, use any fixed unit vector. Otherwise divide both by their largest common vanishing power of $t-t_1$ and take the normalized perpendicular vector of the resulting nonvanishing row. Choose $P_+(v,t)$ and $P_-(v,t)$ in this way, on the intervals with $Z_0>0$ and $Z_0<0$, respectively.

For small $\tau$ set $p=\tau(P_++\ell P_-)$. This odd $p$ already has period integral zero. Set $d=d_{t,v}(p)$ in the four intervals and zero outside. The two functions have smooth joins and $d$ is even. The integral $\oint d\,dv$ has zero constant and linear coefficients in $\tau$ for every $\ell$. Dividing by $\tau^2$ gives a smooth function with value $-A_+(t)+\ell^2 A_-(t)$ at zero, where $A_\pm$ are the positive magnitudes of the integrals of $d''(0)P_\pm^2/2$ on their supports. Equation (6) gives strictly positive lower bounds on both after restriction to a closed time neighborhood. At the positive real root $\ell=(A_+/A_-)^{1/2}$ the derivative is nonzero. The implicit function theorem gives a smooth positive $\ell(t,\tau)$ on a uniform small neighborhood of this compact time interval. For every such $(t,\tau)$ we now have
$$
 \oint p\,dv=\oint d\,dv=0,\qquad {\cal A}_v(p,d)=\rho L_0(v)\quad\text{at all }v. \tag{7}
$$
Choose $\tau(t)$ smooth, zero until the terminal time neighborhood, and positive at $t_1$, with arbitrarily small fixed amplitude. Set $p=d=0$ at all earlier phases. Obtain $\phi,b$ by integrating in $v$ from $\pi$, so both are genuinely single-valued. In particular the actual spatial motion in (2) is the identity at $v=\pi$. Decreasing the amplitude makes it arbitrarily small in any fixed finite spatial $C^j$ norm, uniformly in time. These two functions arise from the same world equations and the same two periods.

## 4. The material clock pays the mixed circulation

Put $\mathbf P_t(s)=\int_0^s\gamma_t(x)dx$ as in R1259 and subtract the constant $\tfrac12P_{2,t}(\pi/2)$ from its *second* component, obtaining $\widehat{\mathbf P}_t$. Write
$$
 H_t(s,v)=s-\rho\,\widehat{\mathbf P}_t(s)\cdot e_v,\qquad
 H_t(s,v)=H_0(q,v)+\eta(v,t).
 \tag{8}
$$
For any real $\eta$, the last equation uniquely defines $s$ on the real lift, with $s_q=h_0/h_t>0$. The $2\pi$ increments of $H_t$ and $H_0$ agree. Under $(q,v)\mapsto(q+\pi/2,-v)$ the $H$ increment (using $s\mapsto s+\pi/2$) equals $\pi/2-\rho P_{1,t}(\pi/2)\cos v$, independent of phase. This uses quarter-periodicity of $K_1$ and anti-periodicity of $K_2$ in R1259. Consequently at the same scalar $\eta$ the corresponding $s$ is advanced by exactly $\pi/2$.

In the frame rotated back by $R_z(-\phi)$ the true derivatives are $F_q=h_0T$ and
$$
 F_v=(A+pD+dT_z)\,T+\rho S+\Pi(pJ_zX+de_z),\quad
 A=\eta'+\rho(\widehat{\mathbf P}_t(s)-\widehat{\mathbf P}_0(q))\cdot e_v' .
$$
Prime on $\eta$ denotes $v$ differentiation. Because $\oint h_0 T_z\,dq=\oint h_tT_z\,ds=0$ by closure of each longitude, the equation $\oint F_q\cdot F_v\,dq=0$ is exactly
$$
 \eta'=-\frac{\rho}{L_0(v)}
 \oint h_0(q,v)(\widehat{\mathbf P}_t(s)-\widehat{\mathbf P}_0(q))\cdot e_v'\,dq
 -\frac{L(v,t)}{L_0(v)}p(v,t),\qquad \eta(\pi,t)=0.               \tag{9}
$$
At fixed $\eta$ its right side is odd in $v$. Indeed the first component of the primitive difference is invariant under the paired quarter shift above, the second reverses, and $e_v'$ acquires the opposite signs to $e_v$. Also $L,L_0$ are even by (1). The right side is smooth and globally Lipschitz in the scalar $\eta$, since $\widehat{\mathbf P}'_t=\gamma_t$ is bounded and $s_\eta=1/h_t$. It grows at most linearly. Integrate from $\pi$ to $0$ and reflect evenly; uniqueness on the real line and periodicity of the ODE's coefficients give a smooth periodic solution, also smoothly dependent on time. For example reflection about $0$ gives $\eta(-\pi)=0$ and uniqueness then glues its deck. At $t=0$ one has $p=d=0,\ \eta=0,\ s=q$. Both real material periods in (2) are proved. Equation (7) gives the same area at each $v$ after registration since $h_t\,ds=h_0\,dq$.

## 5. Physical size, normal tubes and both Euclidean quotients

For each $t$ the longitudinal registration is a full torus diffeomorphism and changes no image. In the old coordinates the image field in (2) converges uniformly in spatial $C^2$, over every time, to the R1258 closed tubes as the amplitude of $\tau$ tends to zero. Their full signed normal product is injective and regular on $|\sigma|\le.21$ by the center-curve argument of R1258, which works up to every radius below $.225$. For precision this property is uniform on a compact time interval: the smallest singular value of the offset map on the product is bounded below, its derivative is uniformly continuous, and local inverse patches with a fixed positive material size follow by tangent projections. For pairs outside those patches, compactness and injectivity give a positive separation. The perturbed signed normal maps converge in $C^1$ on the same product, so local injectivity and the separated pairs persist. This proves embeddedness and reach at least $.21$ for one fixed positive amplitude and all phases, including all nonlocal pairs. The initial image is unchanged and $D_0<1.927$.

At $q_j=j\pi/2$, $v=\pi$, (8) gives $s=q_j$ since $\eta(\pi)=0$ and $P_{1,t}(q_j)$ is independent of phase. At these four points $F=\Gamma-\rho E_1$. Initially their alternating vector average is zero: their horizontal positions form a quarter-turn orbit, $\Gamma_z$ is the same at all four and $(E_1)_z=0$. At $t=t_1$ and $q_0=0$, $u=-\pi/4$, and $(E_1)_z=V\sin\psi>0$; successive values alternate by (1). The alternating center height average is $-a(1-e/3)/2$ by direct integration in R1258. Consequently the terminal alternating height average is still more negative, with magnitude $>.49$. For every Euclidean motion of the initial surface the initial labeled alternating vector average remains zero, even with reflection. The largest of the four errors is therefore $>.49$. Finally R1258's initial and terminal center curves have distinct bending integrals. By continuity some $t_*<t_1$ already has a different bending integral from the initial one. Choose the time support of the nonzero physical corrections strictly after $t_*$. At $t_*$ the two original circular tube images are noncongruent by inward center recovery, as proved in R1258. The Euclidean quotient distance there is strictly positive by compactness of bounded rigid motions. Hence $\delta_E>0$ for this movie.

## 6. Physical shear decrease and the exact remaining obligation

Throughout the four support intervals set $D_{\rm eff}=D+[d_{t,v}(p)/p]T_z$, extending smoothly to $p=0$. At terminal time $J=0$, while $D>.269B$ everywhere. After restricting time and amplitude once more, $\lvert d(p)/p\rvert<.134B$ on all four intervals, so $D_{\rm eff}>.135B$. This very small allowed amplitude is independent of the macroscopic material clock. Elsewhere $p=d=0$ and take $D_{\rm eff}=D$. Its value outside the integrals at gate endpoints does not matter. At each affected $v$, (9) states $\oint h_0(A+pD_{\rm eff})\,dq=0$. Expansion gives the genuine physical improvement
$$
 \oint h_0\,\frac{(A+pD_{\rm eff})^2}{D_{\rm eff}}\,dq
 =\oint h_0\,\frac{A^2}{D_{\rm eff}}\,dq-p^2\oint h_0D_{\rm eff}\,dq .          \tag{10}
$$
Here the comparison uses the identical material map $s(q,v,t)$ and removes the spatial motions; its tangent coefficient is exactly $A$. The decrease is strict wherever $p\ne0$. The displacement in (2) also has a true normal component: the positive quadratic integrand in (5) and continuity of its integral persist for $Z\cdot(J_zX+[d(p)/p]e_z)$ on those support intervals. Thus at a nonzero $p$ the added transverse velocity has a nonzero normal-to-the-old-surface component somewhere along that very longitude.

Put $B_\perp=|\rho S+\Pi(pJ_zX+de_z)|$. The complete remaining local conditions are
$$
 A+pD+dT_z=0,\qquad B_\perp=\rho\quad\text{at every }q,v,t .
$$
Their longitude means with weight $h_0$ have both been paid. At each $v$, (7) yields the exact nonnegative residual identity
$$
 \oint h_0\big(|F_v|^2-\rho^2\big)dq
  =\oint h_0\big[(A+pD+dT_z)^2+(B_\perp-\rho)^2\big]dq .
$$
Only its vanishing would imply both missing pointwise conditions. The construction gives (10) and the two mean constraints, with no bound asserting that the remaining nonnegative residual meets the prescribed metric tolerance or tends to zero on a fixed input.
