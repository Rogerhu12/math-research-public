# A certified cubic coefficient removes the even obstruction on the exact Airy sphere

**Proved.** On the [closed nonrotational sphere](R940-an-exact-nonrotational-embedding-of-a-thick-rotational-sphere-and-a-continuous-material-motion.md) at each sufficiently small fixed $e\ne0$, the geometric linearization with the material metric fixed has **no kernel in the even sector** of the north-half shooting problem, and its inhomogeneous equations have an inverse. Here the angular entries of the second form variation are cosines of even frequencies and the mixed entry is a sine series. We keep the reflection at the waist. The assertion concerns shape variations with coordinates fixed; rigid variations have zero shape variation.

This result removes the auxiliary scalar source from the even geometric inverse by adjustment of the physical waist amplitude. The slope in that adjustment has order $e^2$ with nonzero coefficient. Its proof uses a physical Wronskian and a directed calculation of a cubic coefficient $C$ in the interval
$$
                         .00074674<C<.00074695 .                         \tag{1}
$$
No derivative of the nonlinear root selection in the closed-sphere construction is assumed.

## The geometric variation at an exact solution

Use (8) through (9) of the [actual differential inverse](R940-an-approximate-differential-inverse-for-the-actual-Airy-sphere-with-a-scalar-residual.md) on the exact sphere, where all residuals and $\Omega$ vanish. Keep its **computed coordinate assignment fixed**. There is no need to recover a coordinate change when treating the geometric differential on this one surface. In particular the optical compatibility equation (10) of that result is not imposed here. The geometric pair $p,q$ and the scalar $\lambda=\delta\Omega$ solve precisely the equations of the [coupled inverse](R940-the-coupled-Airy-inverse-including-the-mean-resonance-and-elliptic-side-terms.md), including the genuine linearized polar response (6) through (7) of the actual inverse. The boundary conditions are the fixed reflection $q(l)=0$, the full terminal response, and the free normalization $p_2(l)=\mu$. All coefficients have the smallness needed at fixed finite orders by the convergence proof. For instance its $C^{200}$ solution is more than sufficient at orders through 50 of the coupled inverse, whose estimates use only finitely many derivatives. In the linearization the forcing enters $C_2$ as $+\lambda s S\sin(2z)$ with $s=e^{-h/4}$ in that notation. The function $S$ has support away from the coordinate change, so the same angle and radial variable are used there.

In this proof denote the **material** longitudinal variable by $t$ and its angle by $\theta$. Write $k=k_{\rm mat}(t)$, extending as $T$ on the ellipsoid, and
$$
   f''=k f,\qquad g=1+\sigma^2 f'^2=A^2,\qquad D=\sigma^2 f f'.
$$
Here $g$ is a scalar. The angular and mixed variables are
$$
    u=(Af I\!I_{\theta\theta}-1)/g,\qquad
    v=f I\!I_{t\theta}/A.
$$
In this proof $v$ is the mixed variable of the disk equations divided by $\sigma$. In material coordinates the exact equations are
$$
 \begin{aligned}
    u_t&=v_\theta-D W,\qquad
    v_t=-k u_\theta+g W_\theta,\qquad
    W=\frac{k u^2+v^2}{1+g u}.                                          \tag{2}
 \end{aligned}
$$
They follow from (1) of the [disk equations](R940-an-exact-nonlinear-boundary-map-on-the-entire-ellipsoidal-cap-with-all-even-frequencies.md) by $t=\sigma x-a$. Write $P=\delta u,\ Q=\delta v$ for the physical variation, and $\dot W$ for the derivative of the quotient with respect to those two fields with $f,k$ fixed. The equations for $P,Q$ are the linearization of (2) with the additional term $+\lambda S\sin(2\theta)/\sqrt\sigma$ in $Q_t$. Indeed $I\!I_{t\theta}=Av/f$ and $C_2=\nabla_\theta I\!I_{tt}-\nabla_t I\!I_{t\theta}$ has coefficient $-A/f$ on $v_t$, while $s=A/(\sqrt\sigma f)$ on the support. The other components of $C_2$ give the remaining terms of (2). All boundary entries used here are in the true material frame.

Take homogeneous data except for the waist normalization. Normalize by $P_2(l)=1$. This is allowed because the physical value for computational $p_2(l)=1$ tends to $1/\sqrt\sigma$ as $e\to0$. Indeed at the reference $s=A/(\sqrt{\sigma}f)$ and the coordinate assignment is the identity. At a nearby state the value depends continuously on the differential solution and the assignment. We will prove
$$
          \lambda=-\frac{2\sqrt\sigma\, C}{\int_l^T Y S\,dt}
                              \epsilon^2+o(\epsilon^2),
                 \qquad \epsilon=e/\sqrt\sigma .                         \tag{3}
$$
Here the exact sphere is chosen by the smoothing proof and $Y$ is the mode-two solution of the limiting [Airy sphere](R940-a-thick-Airy-sphere-with-two-simultaneous-arithmetic-gaps-and-a-bounded-geometric-Green-operator.md). In particular the denominator is nonzero by construction. Once (3) holds, use the coupled inverse first with any prescribed sources and then add a multiple of the normalized homogeneous shot to set the total $\lambda$ equal to zero. This proves surjectivity for the original linearized rows and uniqueness since the only possible homogeneous freedom before setting $\lambda=0$ was the normalization. The cost for this scalar elimination is at most $C'|e|^{-2}$ in addition to the fixed estimates of the coupled inverse.

## Expansions that do not require a smooth branch

Subscripts $0,2,4,\ldots$ are real angular coefficients, with the mean convention at zero. Write $k_0(t)=\min(t,T)$ and $f_0,g_0,D_0$ for the limiting coefficients. Define
$$
      Y''=4 k_0 Y,\qquad Y(l)=1,\quad Y'(l)=0,\qquad R=Y'/2 .
$$
Thus $Y$ is the decaying regular solution at infinity. Let $y=\exp(-\sqrt T\,(t-T)_+)$ and measure fields $u,v,P,Q$ in the supremum norm after division by $y^2$, including a fixed small number of angular derivatives. In the following estimates $O_*(\cdot)$ and $o_*(\cdot)$ refer to this norm. For $W,\dot W$ use division by $y^4$, and use the symbol $*_4$ in those estimates. The coefficients $g,D$ are $O(y^{-2})$.

With $\delta=3/5$ we have
$$
 \begin{aligned}
 u&=\epsilon Y\cos(2\theta)+O_*(|\epsilon|^{1+\delta}),&
 v&=\epsilon R\sin(2\theta)+O_*(|\epsilon|^{1+\delta}),\\
 P&=Y\cos(2\theta)+O_*(|\epsilon|^\delta),&
 Q&=R\sin(2\theta)+O_*(|\epsilon|^\delta),&
 \lambda&=O(|\epsilon|^\delta).                                        \tag{4}
 \end{aligned}
$$
Here are the details on the rates. Equation (6) of the smoothing proof gives an error $O(|e|^{970/600})$ uniformly in the positive parameter. The selected root therefore has $|\Lambda(\alpha)|\le C|e|^{370/600}$ in the notation there, and $|\alpha|\le C'|e|^{370/600}$ by the nonzero derivative at zero after choosing the initial interval sufficiently small. The other parameter $\beta$ is $O(|e|^{970/600})$ by its zero first variation. The first-order physical fields at each fixed $\alpha$ are the pure second mode from the scalar ODE in (14) of the actual inverse proof, depending smoothly on $\alpha$. For extracting the first-order fields, the Lie derivative of the background tensors cancels when returning to the material coordinates. Taylor expansion of the coordinate change uses just bounded derivatives on the finite strip. This gives the first line of (4), since $970/600>1+\delta$. It also gives $k-k_0=O(|\epsilon|^\delta)$ and $g-g_0,D-D_0=O(|\epsilon|^\delta y^{-2})$ by the profile and ellipsoid formulas.

For the second line the coupled linear problem in computational coordinates differs from its reference by coefficients of size $O(|\epsilon|^\delta)$ in every fixed low norm needed here, including the extra positive coefficients divided by $t^3$ there, using the integral division formula at zero. The pole response has the same bound for the change of the operator by (7) of the actual inverse proof. Subtracting the affine iterations in (8) through (11) of the coupled inverse proof gives $O(|\epsilon|^\delta)$ changes in the solutions in fixed low norms: apply the uniformly bounded difference inverse to the change of coefficients times the fixed reference solution. Concretely the low contraction absorbs the low unknown difference first and (10) there absorbs each higher one. Changing to ordinary coordinates and normalizing costs bounded factors, with the same rate for their changes by the assignment estimates. On the polar disk, the analytic disk iteration in the $y^2$ scale and its derivative give the stated weighted estimates on both lines, since the derivative at zero on mode two is the decaying solution. This proves (4). All uses below require only finitely many of these low norms.

At the waist $v=Q=0$ and $u_0(l)=0$. The last identity is the turning number one of the planar waist with curvature $1+u$ and unit speed. Its variation for the auxiliary forced system satisfies
$$
                              |P_0(l)|\le C|\lambda| .                   \tag{5}
$$
To justify (5), start the frame variation at the pole-side terminal circle, where it is the derivative of an actual periodic disk frame by the terminal matching. Evolve the longitudinal linearized frame equations to the waist. All data are periodic and the resulting frame variation is periodic and infinitesimally orthonormal. Its angular equation has defect $O(|\lambda|)$ uniformly: differentiating the longitudinal equation gives the angular defect a linear longitudinal equation with zero terminal data and source the variation of frame curvature. In matrix notation, for a frame $E$ with $E_t=E U,\ E_\theta=E V_0$, the defect $(E_\theta-E V_0)_t$ equals $(E_\theta-E V_0)U+E(U_\theta-(V_0)_t+[V_0,U])$. Its linearization has only the indicated curvature source since the original equations hold. This curvature is given by linearized Gauss and the two Codazzi rows, all zero except the prescribed multiple of $\lambda$. At the waist the angular unit tangent $T_1$ and normal $N$ obey $(T_1)_\theta=-(1+u)N,\ N_\theta=(1+u)T_1$. Consequently $(\delta T_1\cdot N)_\theta=-P+O(|\lambda|)$ by infinitesimal orthonormality. Integration of the periodic scalar proves (5).

## The second harmonic above the input and the cubic row

Let $Z,U_4,R_4$ be the following real scalar functions:
$$
 \begin{aligned}
    W_0^*&=(k_0Y^2+R^2)/2,\qquad W_4^*=(k_0Y^2-R^2)/2,\\
    Z'&=-D_0 W_0^*,\qquad Z(l)=0,\\
    U_4'&=4R_4-D_0 W_4^*,\qquad
    R_4'=4 k_0 U_4-4g_0 W_4^*,\\
    R_4(l)&=0,\qquad R_4(T)+\sqrt T U_4(T)=0 .                            \tag{6}
 \end{aligned}
$$
The fourth mode is invertible by the finite certificate for the Airy sphere. Continue it onto the ellipsoid by the decaying homogeneous solution, since $R=-\sqrt T Y$ and $W_4^*=0$ there.

The following limits hold:
$$
 \begin{aligned}
 u_0&=\epsilon^2 Z+o_*(\epsilon^2),&
 (u_4,v_4)&=\epsilon^2(U_4,R_4)+o_*(\epsilon^2),\\
 (P_4,Q_4)&=2\epsilon(U_4,R_4)+o_*(|\epsilon|),&
 P_0&=2\epsilon Z+o_*(|\epsilon|)+O_*(|\lambda|).                        \tag{7}
 \end{aligned}
$$
In fact (4) inserted into (2) gives $W=\epsilon^2(W_0^*+W_4^*\cos(4\theta))+o_{*_4}(\epsilon^2)$, and the derivative gives the same with $2\epsilon$ replacing $\epsilon^2$ and error $o_{*_4}(|\epsilon|)$. The mean equations now give (7) on the finite strip by the initial values and (5). On the ellipsoid integrate the mean equations backwards from infinity, using the weighted decay there. The two determinations of $Z$ agree at $T$ by continuity of the limit. For frequency four the forcing after division by $\epsilon^2$ or $\epsilon$ tends to zero in the pole weight. The terminal condition of the limit is therefore the one in (6). More explicitly, the combination $v_4+\sqrt T u_4$ satisfies a scalar equation with growth rate $4\sqrt T$ and forcing $-(4g+\sqrt T D)W_4$ there. Integrate this combination backwards from infinity for its value and then integrate $u_4$ forwards with decay rate $4\sqrt T$. These two operations are bounded on the indicated weighted sources since $4\sqrt T>2\sqrt T$. The same applies to the variation with $\dot W_4$. On the finite interval the nonzero fourth-mode divisor and ordinary ODE continuity now prove (7).

The frequency-two coefficient of the quotient has the cubic limit
$$
 \begin{aligned}
      W_2&=\epsilon^3 W_2^*+o_{*_4}(|\epsilon|^3),\\
   W_2^*&=2 k_0 Y Z+k_0 Y U_4+R R_4
                      -g_0 Y(W_0^*+W_4^*/2).                            \tag{8}
 \end{aligned}
$$
Indeed a product of two pure second harmonics has no second harmonic. With one such factor, the quadratic numerator at frequency two uses just the mean and fourth harmonic of the other field. Two factors outside the second harmonics cost $O_{*_4}(|\epsilon|^{2+2\delta})=o_{*_4}(|\epsilon|^3)$ by (4). Expanding the denominator through its linear term in $g u$ gives the final term in (8), uniformly on the whole pole since $g y^2$ is bounded. The derivative satisfies
$$
       \dot W_2=3\epsilon^2 W_2^*+o_{*_4}(\epsilon^2)
                                     +O_{*_4}(|\epsilon\lambda|).         \tag{9}
$$
For the product with one leading and one second-order factor, differentiation gives coefficients one and two by (4), (7). Products of two remainders outside the second harmonic cost $O_{*_4}(|\epsilon|^{1+2\delta})=o_{*_4}(\epsilon^2)$. The denominator correction is cubic and its leading variation triples its coefficient. The extra term in (9) allows for (5). These estimates explain why a rate strictly better than $1/2$ for $\delta$ is sufficient.

By (2), the Wronskian of the actual and varied frequency-two pairs satisfies
$$
 \begin{aligned}
   (u_2 Q_2-v_2 P_2)'={}&(D v_2-2g u_2)\dot W_2
        +(2g P_2-D Q_2)W_2+\lambda u_2 S/\sqrt{\sigma}.
 \end{aligned}                                                          \tag{10}
$$
The left integral from $l$ to infinity is zero by the waist and polar conditions. All terms are integrable, with errors dominated at infinity by the indicated powers of $y$. By (4), (8), (9) we obtain
$$
       0= 2\epsilon^3 C +o(|\epsilon|^3)+O(\epsilon^2|\lambda|)
                 +\frac{\lambda\epsilon}{\sqrt\sigma}
                         \left(\int_l^T Y S\,dt+o(1)\right),
       \qquad C=\int_l^\infty (D_0 R-2g_0 Y)W_2^*\,dt .                   \tag{11}
$$
This proves (3).

## A certificate on the full meridian

Use [the integer Taylor calculation](../scripts/r940_enclose_the_cubic_waist_coefficient_of_the_closed_Airy_sphere.js), run with Node and no dependencies. It uses $2^{-224}$ directed integer endpoints and the same full interval $.8606005<T<.8606006$ for the tuned length as in the Airy proof.

On $[l,T]$ the script integrates $f_0,f_0'$, $Y,R$, $Z$, and the particular fourth pair with both initial values zero. It adds the homogeneous fourth pair with initial data $(1,0)$, solving for its multiplier by the last condition in (6). The two columns of the integral in (11) are accumulated at the same time since (8) is affine in the fourth pair. The independent variable is one of the state components with derivative one. The 95 steps of length $1/64$ are followed by the remaining positive step of length below $1/64$, all with Taylor order 16. At each step of length $h$ a box $V$ containing the initial box $X$ is enlarged until $X+[0,\sup h]F(V)\subset V$ for the polynomial vector field $F$. This encloses the trajectory by Picard iteration. The Taylor coefficients through order 15 are evaluated by convolution at $X$ and the coefficient of order 16 on $V$ bounds the componentwise remainder after multiplication by $h^{16}$. The elementary roots and $\pi$ are enclosed as in the Airy profile certificate.

For the polar integral put $b=\sqrt T,\ A_0=(f_0(T)+f_0'(T)/b)/2,\ B_0=(f_0(T)-f_0'(T)/b)/2$, $c=\sigma^2 T$, $d=1-2c A_0 B_0$, $P=Y(T)$ in this paragraph. Then
$$
 \begin{gathered}
 f_0=A_0/y+B_0 y,\qquad Y=P y^2,\quad U_4=U_4(T)y^4,\qquad
 Z=cP^2(A_0^2 y^2/2-B_0^2 y^6/6),\\
 W_2^*=T P y^2\left[(2U_4(T)-d P^2)y^4-4c B_0^2 P^2 y^8/3\right],\\
 D_0 R-2g_0 Y=-P(3c A_0^2+2d y^2+c B_0^2 y^4).
 \end{gathered}
$$
These follow by (6), (8) and the zero limit of the mean. The script integrates the resulting polynomial against $dy/(b y)$ on $[0,1]$. The two contributions to $C$ are respectively in
$$
        (.001118812,.001118873),\qquad
                    (-.000372067,-.000371927).
$$
The outward sum gives (1). In particular the nonzero slope is a property of the entire closed example, including its pole.

Finally the same nonvanishing persists under sufficiently small further fixed smooth changes supported in the interior of the positive ramp if the simple limiting frequency-two root is retuned with the positive parameter. In the above proof replace $k_0$ by that retuned limiting profile and $Y$ by its normalized decaying solution. The reference inverse for the perturbed equations still follows by the small positive-side perturbation estimate, and (6) and the integral in (11) are continuous by their finite integrations, nonzero fourth divisor and the explicit polar formulas. Only the constants in the low norm estimates change. The same argument uses just finitely many derivatives for any fixed choices of the regularity orders.
