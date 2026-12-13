# A validated second and fourth angular return on one thick nonconvex torus

**Proved.** In the [three-variable torus experiment](../notes/2026-12-13-two-angular-equations-on-a-new-nonconvex-meridian-and-the-mean-geometry-of-its-torus.md) there exists an exact simultaneous solution of the three shooting equations in the closed cube of radius $10^{-11}$ about
$$
 (c_+,c_-,d_-)=(-.283886803568188,\ .263147865016769,\ -1.387160207298857).
$$
Its unperturbed surface has diameter below $11.852$ and reach at least $1.187$ by the [quartic separation proof](R940-a-single-quartic-separates-all-normal-graphs-of-the-new-nonconvex-generating-curve-through-the-coupled-shooting-box.md). It supports a nonrigid second angular harmonic at first order and a simultaneous fourth harmonic at second order. The induced metric through these orders has **no nonconstant angular coefficient**. We prove this for actual globally defined $C^2$ spatial fields. Higher orders are open.

## Equations of the shots

Use $r,z$ and all other meridian parameters from the separation proof. On a quarter of each side change its parameter from $t$ to $s=\tan(t/2)$, so $0\le s\le1$,
$$
 x=2s/(1+s^2),\qquad z=h(1-s^2)/(1+s^2),\qquad
 p=r',\quad v=z'=s w,\quad w=-4h/(1+s^2)^2.
$$
Primes in this proof mean $s$ derivatives. The circle variable is $u$. In the cylindrical frame at $u$ use
$$
 \begin{aligned}
 X_0&=r e_r+z e_z,\\
 U&=A\cos(2u)e_r-(A/2)\sin(2u)e_\phi+Y\cos(2u)e_z,\\
 W_2&=P\cos(4u)e_r+Q\sin(4u)e_\phi+T\cos(4u)e_z.
 \end{aligned}
$$
Write $A=sB$. The verifier uses $B$ as its first state. Define
$$
 b=-(3pB+4wY)/r,\qquad y=-p b/w,\qquad sB'=-B+s b,\qquad Y'=y .
$$
Thus $A'=s b$. Let
$$
 M=9 A^2/4+4Y^2,\quad G=3(A')^2/4+y^2,\qquad
 J=-15 A A'/8-2Y y-p M/(2r).
$$
Then use
$$
 P'=(J-15pP-16vT)/r,\qquad sT'=(-G/4-pP')/w,\qquad
 Q=(M/(4r)-P)/4. \tag{1}
$$
At zero set $B=0,\ Y=1,\ P=-2/(5R)$ with $R=3.249$. These values annul $-G/4-pP'$ there. First integrate $T(0)=0$ as a particular solution. For the homogeneous increment $(sH,I)$ of $(P,T)$ solve the first pair of equations again, replacing $(B,Y,3,4)$ by $(H,I,15,16)$, with $H(0)=0,\ I(0)=1$. The three residuals are
$$
 \mathcal F=\left(Y_+(1),Y_-(1),-T_+(1)/I_+(1)+T_-(1)/I_-(1)\right).
$$
When they vanish, adding $T_*(sH,I)$ to the particular pair with $T_*=-T_+(1)/I_+(1)$ produces both waist returns and the same initial axial value on both sides.

For clarity, the first-order metric equations are $r A'+3pA+4vY=0$ and $pA'+vY'=0$, with zero angular error by the choice of the azimuthal coefficient of $U$. At second order the nonconstant modes require
$$
 P+4Q=M/(4r),\quad pP'+vT'=-G/4,\quad
 r Q'-(4P+Q)p-4vT=(3 A A'/2+2Y y)/2 .
$$
Eliminating $Q$ gives (1). Consequently for the polynomial immersion $X_0+\epsilon U+\epsilon^2 W_2$ the metric through order two equals
$$
 g_\epsilon=
 (p^2+v^2)\,ds^2+r^2\,du^2+
 \frac{\epsilon^2}2\left[\left(\frac54(A')^2+(Y')^2\right)ds^2+M\,du^2\right]. \tag{2}
$$
The same equations before reparametrizing use $t$ derivatives throughout. The form (2) is global after the reflections below.

## Regular data at zero and a bound for the starting Taylor tail

We give details because an uncorrected division by $z'$ could select a singular branch. Compute ordinary power series at zero. At positive degree $j$ the coefficients for $B,Y,P,H,I$ use degree $j-1$ of $b,y,P'$ and the analogous homogeneous functions divided by $j+1,j,j,j+1,j$, respectively. Then $T_j$ is the degree $j$ coefficient of $(-G/4-pP')/w$ divided by $j$. There is no dependence on $T_j$ on the right since $v(0)=0$. This defines all coefficients. The homogeneous solution is obtained using the same recursion.

Use the weighted sum of absolute Taylor coefficients at $\rho=1/128$, including for finite truncations. All the following estimates hold for complex $c,d$ within $1/4$ of their real values, including either varying coefficient of the inner branch. One has $|c|\le1$, $|d|\le2$. From the geometric series for $1/(1+s^2)$ one gets $\|x\|\le2\rho/(1-\rho^2)$ and $\|x'\|\le2(1+\rho^2)/(1-\rho^2)^2$. Substitution in the polynomial for $r$ gives
$$
 \|1/r\|\le 1/3,\quad \|p\|\le5,\quad \|w\|\le18,\quad \|1/w\|\le1/17 .
$$
For either first system, with $k=4$ or $16$, write $L$ for the norm of the corresponding $b$. The coefficient recursion gives
$$
 \|B\|\le\rho L,\quad
 \|Y\|\le1+(5/17)\rho L,\quad
 L\le\frac53(k-1)\rho L+6k(1+(5/17)\rho L).
$$
These bounds also apply to the successive partial sums, using the already computed degrees on the right. They give $L<27$ for the first pair and $L<165$ for the homogeneous pair. In particular $\|G\|<100$, $\|J\|<22$. For $L_2=\|P'\|$ use
$$
 \|P\|\le .15+\rho L_2,\qquad
 \|T\|\le(25+5L_2)/17,\qquad
 L_2\le (22+75\|P\|+288\rho\|T\|)/3 .
$$
Again the inequalities hold for partial sums, with $T$ particular. These bounds give $L_2<22$. Thus the six state series converge with norms below $1024$. The recurrences prove the equations and analytic dependence, including in the indicated parameter disks. Cauchy's estimate in each parameter gives coefficient bounds for the first derivatives with an extra factor four. At $s=1/4096=\rho/32$, truncation after degree $N$ therefore costs at most $2^{14-5(N+1)}$ for each state and each first parameter derivative. This is added outward in the script.

## Complete integration and the three-dimensional inclusion

Run the [integer interval verifier](../scripts/r940_certify_the_second_and_fourth_angular_shots_of_the_nonconvex_torus_by_interval_taylor_transport.js) without arguments in Node. Arithmetic endpoints are integers on the grid $2^{-145}$. Division by an interval meeting zero stops the computation. The six ordinary differential equations away from zero are evaluated by power series addition, multiplication and reciprocal recursion. On the parameter box the script also propagates the variational equations by first derivative arithmetic. The outer side uses just the $c_+$ derivative and the inner side uses the two derivatives in $c_-,d_-$. Every starting truncation allowance just proved is included in those computations.

For a step of length $l$ from $s_0>0$, scale the Taylor variable to $(s-s_0)/l$. Add the coefficients of degrees $0$ through $N-1$ computed at the initial data. To validate the remainder, let $V$ be the augmented state, $D$ its right hand side, and $E$ an interval box containing the initial enclosure $V_0$ in its interior. The implementation expands the trial box or subdivides the step until
$$
 V_0+[0,l]D([s_0,s_0+l],E)\subset\operatorname{int} E.
$$
Indeed each upper and lower endpoint is checked against the computed degree-one coefficient containing the step factor, and the zero increment is included by construction. First exit proves enclosure on the step. Taylor's theorem in each component now encloses the remainder by the degree-$N$ coefficient computed over the whole time interval with initial values in $E$. The same logic includes the linear variational equations, without a smoothness assumption on any numerical samples.

At the center of the displayed cube, degree 25 used 171 steps per side after the initial series. On the whole cube, degree 18 with derivatives used 142 and 150. The interval divisions by the terminal homogeneous $I$ passed on the entire cube. The outer value $A_+(1)$ lies strictly between 15 and 16, and the inner $A_-(1)$ strictly between 0 and 1. Put
$$
 S=10^{-3}\begin{pmatrix}-325&0&0\\-9&3054&551\\-15&-4896&935\end{pmatrix}.
$$
For center $a$, cube $\mathcal B$ and radius $b_0=10^{-11}$, the program proves componentwise
$$
 -S\mathcal F(a)+(I-S[D\mathcal F](\mathcal B))[-b_0,b_0]^3
 \subset (-b_0/20,b_0/20)^3 .
$$
The largest absolute endpoint divided by $b_0$ in each row was below $.000825,.029084,.048180$, respectively. The exact script checks the common strict bound $1/20$. This enclosure by the mean value formula maps the cube into itself under $v\mapsto v-S\mathcal F(v)$. The same test bounds the absolute row sums of its derivative below $1/20$, since the input intervals are symmetric. The contraction gives a unique fixed point in the cube, and $S$ is invertible. This proves the simultaneous match.

## Smoothness at all four joins

Across the top use signed $s$, reversing its sign on the inner side. The equations are unchanged upon changing the parameter orientation, with $A,Y,P,T$ treated as physical coefficients. The signed polynomial for $r$ has common derivatives through order two. From the equations $A=O(s^2)$, while $A,Y$ have common two-jets by their coefficient recursions. The same holds for $P$ since $vT$ vanishes at zero and its derivative there uses only $T_*$. For $T$ the potential dependence on a third derivative of $r$ can be checked directly. In
$$
 -G/4-p(J-15pP-16vT)/r
$$
substitute $Y'=p(3pB+4wY)/(rw)$ and $A'=s b$. At $s=0$, with $B=0,Y=1,P=-2/(5R)$, the resulting expression vanishes for **every** $p$. Thus the derivative of this expression with respect to the independent variable $p$ is zero there. Its degree-two coefficient cannot contain the possibly different degree-two coefficient of $p$. The coefficients of $B$ through degree two use only the first derivative of $p$. The term involving $T$ contains $v$, so only degree one of $T$ is needed. This proves equality also of $T''$ and then of both jets of $Q$.

At the waist return to $t$. There $r_t=0$, $z_t=-h$, $z_{tt}=0$, $Y=T=0$. One obtains $A_t=P_t=Q_t=0$ and $Y_{tt}=T_{tt}=0$ by the equations, since $G_t=0$ there. The prescribed even reflection of $A,P,Q$ and odd reflection of $Y,T$ therefore give $C^2$ fields. Reflection supplies the lower tip as well. This argument proves a two-order return on an actual thick torus. It provides no convergence statement for the subsequent angular orders.
