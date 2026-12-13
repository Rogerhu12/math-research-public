# One formal branch to all orders breaks ambient rotation on the thick sphere with the isolated second mode

**Proved.** The [single transverse resonance](R940-a-thick-sphere-with-one-transverse-waist-resonance-and-a-uniform-gap-for-every-higher-even-mode.md) permits a compatible formal series of whole spheres whose metrics are rotational to **every** order in the amplitude, even though the physical shape breaks the rotation in the first order. There is just one scalar matching equation at each order. The coefficient of the conical length at the preceding order solves it with the same nonzero divisor throughout. The construction uses the true closed surface including the regular poles and both curvature transitions.

More precisely use the sphere $F(X)$ and the value $X_*$ of (6) of the linked result. There is a single sequence of real numbers $x_j$ and $C^2$ vector-valued fields $V_j$ on the reference material sphere such that, formally,
$$
 \begin{aligned}
 X(e)&=X_*+\sum_{j\ge1}x_j e^j, \qquad U(e)=\sum_{j\ge1}e^j V_j,\\
 (F(X(e))+U(e))^*\mathrm{eucl}&=F(X(e))^*\mathrm{eucl}.
 \end{aligned}                                                            \tag{1}
$$
All odd $x_j$ vanish. In polar components $V_j$ has only angular frequencies at most $2j$. The first term is the normalized nonzero bending of the linked result. The single parameter $e$ in (1) is an amplitude, separate from the angular time of a motion. The right side changes with amplitude and is held fixed in angular time.

We give actual finite truncations and their geometric consequences at the end. **Convergence of the series at a nonzero amplitude has not been proved.** These are compatible Taylor equations of arbitrary order at a particular thick sphere. They do not establish the required fixed-input refinement, large displacement, or an exact nonconstant change of the unmarked image.

## A common domain and the linear problem

All the spheres $F(X)$ near $X_*$ are identified equivariantly. Use the $x$ of the reference sphere, called $y$ for this paragraph, and put
$$
          x_X(y)=y+(X-X_*)\chi(y)
$$
on the upper half. Here $\chi$ is smooth, zero before an interior point of the straight part in (4) of the linked result and one after a second such interior point. This is increasing for small changes and moves both ends of the positive ramp exactly. Use the reflection on the lower half. Near the upper pole take material coordinates $\sigma\cos\theta,\sigma\sin\theta$ with $\sigma=\exp(-q(y-y_d))$, where $y_d$ is the start of the terminal ellipsoid on the reference sphere. This equals $\exp(-q(x_X-x_d(X)))$. Use the analogous chart at the lower pole. These prescriptions give $F(X)$ real analytic in $X$ with values in spatial $C^2$. Indeed the negative part is fixed. On the straight part $f$ is affine in $x$, and the next ramp uses an unchanged equation with linearly varying initial values. The height follows by integration of $f^{-2}$ with a uniformly positive denominator on these compact parts. At the pole $R=\sigma/(a_0(X)+a_1(X)\sigma^2)$ with $a_0(X)>0$, and the height is analytic in $\sigma^2$ and $X$ by the ellipsoid formula. The two-jet matches occur at fixed chart positions by the choice of $\chi$.

Write $L_X W=\operatorname{sym}(dF(X)^\top dW)$, where the symmetrization takes the average of a matrix and its transpose. Write $L=L_{X_*}$ and $\dot L=\partial_X L_X|_{X_*}$. Consider $LW=H$ in the class equivariant for the three coordinate reflections. We use tensors $H$ with finitely many angular frequencies, analytic near the poles, and with
$$
              H_{\theta\theta}\ \text{of class } C^2,\qquad
                 H_{z\theta}, H_{zz}\ \text{of class } C^1               \tag{2}
$$
on compact regions off the poles in the reference coordinates $(z,\theta)$. For $H_{\theta\theta}$ this asks for two derivatives of its angular coefficients in $z$. All quadratic products of the first derivatives used below have this regularity: any number of angular derivatives of a finite mode field is still $C^2$ off the poles, and each $z$ derivative costs just one spatial order.

On a mode $m\ge2$ even, use the components $a,d,c$ of the linked result. Denote by $P,Q,J$ the corresponding cosine coefficients of $H_{\theta\theta}/R,H_{zz}$ and sine coefficient of $2H_{z\theta}$, respectively. The equations become
$$
 \begin{aligned}
      a+md&=P,\\
      R_z a_z+c_z&=Q,\\
      R d_z-R_z(ma+d)-mc&=J.
 \end{aligned}                                                            \tag{3}
$$
For $Y=c+R_z a$ they are just a first-order system:
$$
        Y_z=Q+R_{zz}(P-md),\qquad
        d_z=(R_z d+mY+J)/R,\qquad a=P-md.                               \tag{4}
$$
This yields $C^2$ solutions through the two continuous curvature ramps. Indeed $Y$ is $C^1$, the right hand side of the $d$ equation is $C^1$, and then $c_z=Q-R_z a_z$ is $C^1$. No third derivative of $R$ is needed. At $z=0$ the parity constraint is $Y=0$ and $d$ is free. Reflection of the system gives the other side with the claimed regularity. For $m=0$ one simply has $a=P,\ d=0,\ c_z=Q-R_z P_z$ with $c(0)=0$.

## Solvability at the actual pole

A regular inhomogeneous solution always exists locally there. We include the details to justify both the count of constraints and the regularity needed by the induction.

Use physical Cartesian coordinates $(u,v)$ in the plane of the pole, writing $F=(u,v,w)$ and $W=(W_h,c)$. By the explicit ellipsoid, with $\rho=\sqrt{u^2+v^2}$,
$$
      w=z_c^*+M\sqrt{1-\rho^2/L_0^2}
$$
on a neighborhood of the pole, where $L_0,M$ are the two semiaxes. In these coordinates (3) before separation is
$$
        \operatorname{sym}\nabla(W_h+c\nabla w)=H+c\nabla^2 w .
$$
For a symmetric planar tensor $D$ put
$$
     \mathcal C D=(D_{11})_{vv}+(D_{22})_{uu}-2(D_{12})_{uv}.
$$
The compatibility condition is
$$
           \operatorname{cof}(\nabla^2w):\nabla^2c=-\mathcal C H,          \tag{5}
$$
by expanding $\mathcal C(c\nabla^2w)$. Conversely $\mathcal C D=0$ suffices for $D$ to be a symmetric gradient locally. Indeed for a field $(p,q)$ set $p_u=D_{11},\ p_v=D_{12}-\omega,\ q_u=D_{12}+\omega,\ q_v=D_{22}$. The cross equations are $\omega_u=(D_{12})_u-(D_{11})_v$ and $\omega_v=(D_{22})_u-(D_{12})_v$, integrable exactly under this condition. Integrate first $\omega$ and then the two components on the disk. Analytic data give analytic solutions by integration on straight segments.

For each frequency $m$ of the scalar right hand side in (5) a regular analytic forcing has the form $\rho^m G(\rho^2)$ times a sine or cosine by its convergent Cartesian series. The radial and tangential eigenvalues of the Hessian of $w$ are $w''$ and $w'/\rho$. Thus, dividing by $w'/\rho$ and multiplying by $1-\rho^2/L_0^2$, the equation for the scalar radial amplitude is
$$
       (1-\rho^2/L_0^2)c''+c'/\rho-m^2 c/\rho^2=\rho^m G_1(\rho^2).
$$
The new forcing remains analytic. Put $c=\sum_{j\ge0}c_j\rho^{m+2j}$. With $g_j$ the coefficients of $G_1$,
$$
     4(j+1)(m+j+1)c_{j+1}=
                 L_0^{-2}(m+2j)(m+2j-1)c_j+g_j .                        \tag{6}
$$
This gives a convergent series near zero for any initial $c_0$ because for each fixed $m$ the multiplier of $c_j$ is bounded and $g_j$ grows at most geometrically. There are finitely many modes. The compatibility construction yields a regular local solution, and the angular mode and reflection projections may be taken afterwards. These projections preserve analyticity at the pole: rotate both input and output in the Cartesian power series and integrate its coefficients over the compact circle. The operator $L$ intertwines the rotations and reflections, so the projected solutions give exactly the desired right hand sides. The lower pole is treated by reflection.

For each even $m\ge2$ the difference of regular solutions is a multiple of the decaying homogeneous field of (2) of the linked result. For $m=0$ it is a vertical translation within our reflection convention in the vertical planes. Thus the zero-mode solution propagated from the waist is always regular, since it differs from the local pole solution only by a vertical translation on their overlap.

## The single matching condition and its transverse derivative

For an even nonzero mode take the traces $(d,Y)$ at any fixed intermediate latitude. The regular waist solutions of (4) give an affine line, and so do the regular solutions propagated from the pole. A matching trace gives the full solution by uniqueness of (4). For every $m\ge4$ these lines have distinct directions by the [all-frequency separation](R940-a-thick-sphere-with-one-transverse-waist-resonance-and-a-uniform-gap-for-every-higher-even-mode.md#uniform-angular-separation-above-the-resonant-mode). They meet uniquely. At $m=2$ the directions are the same and the remaining obstruction is a single scalar, linear in the inhomogeneous data: take the determinant of the trace difference with the common direction. For solvable data uniqueness is restored by prescribing $d(0)=0$ in this mode because the normalized kernel $V_1$ has $d(0)=1$.

We need that the input $\dot L V_1$ has nonzero obstruction. For this, solve the homogeneous equations at variable $X$ from the waist with fixed normalization and from the pole with a fixed nonzero decaying tail coefficient. Multiply the latter by a constant so the solutions agree at $X_*$. Call these two fields $U_L(X),U_R(X)$ on overlapping halves, taking the trace at the start of the ellipsoid. They depend analytically on $X$ in the common charts by the explicit equations. The determinant of their traces has a simple zero at $X_*$. In fact (8) of the linked result gives a nonzero derivative in the $(D,D')$ coordinates at the foot of the positive ramp. Transport through the positive ramp is invertible. Passing to $(d,Y)$ at the matching latitude is also invertible, since for the homogeneous solutions $d=R D$ and $Y=D'/m$. The latter formula uses $a=-md$ to cancel the $R_z$ term of (2) there. All these changes have nonzero determinant and are smooth in $X$.

If $LW=-\dot L V_1$ had a solution, take its mode two. On the two halves, the differences from $\partial_X U_L|_{X_*}$ and $\partial_X U_R|_{X_*}$ would be homogeneous regular solutions from the respective ends. Thus the difference of the two $X$ derivatives at the matching latitude would have trace in the common direction. When differentiating the traces themselves the derivative of the trace operator cancels in the difference because the fields agree at $X_*$. This would give a zero derivative of their determinant, a contradiction. This proves the asserted transverse property on the actual inhomogeneous range.

## Induction to any prescribed order

The divided residual in (1) is
$$
                    L_{X(e)}U(e)+\tfrac12\,dU(e)^\top dU(e).
$$
The first-order coefficient vanishes. For each $n\ge2$, after the previous steps, the new equation is
$$
                L V_n+x_{n-1}\dot L V_1=H_n .                             \tag{7}
$$
Here $H_n$ is minus the sum of the remaining contributions at order $n$ from $x_1,\ldots,x_{n-2}$ and $V_1,\ldots,V_{n-1}$. In particular $H_2=-dV_1^\top dV_1/2$. Every term has regularity (2) and is analytic near the poles. The greatest frequency is at most $2n$ by multiplication, since differentiation in the moving polar basis preserves the coefficient frequencies and all reference operators preserve the modes. Equation (7) has a unique scalar $x_{n-1}$ making the right side after subtraction satisfy the sole obstruction. The preceding solution formulas give the unique normalized $V_n$. This proves the claim for all $n$, with every lower coefficient unchanged at all higher orders.

For parity, act on a field by shifting its angle by $\pi/2$ and rotating its output back by the same angle. This preserves the mirror class and multiplies frequency $m$ by $(-1)^{m/2}$. It fixes $F(X)$, negates $V_1$ and preserves the higher normalization. Combining this action with $e\mapsto-e$ gives the same normalized formal problem. Uniqueness implies $X(-e)=X(e)$ and shows that the modes of $V_n$ have $m/2$ of the same parity as $n$.

## Actual finite truncations and the angular time

For fixed $n\ge2$ put
$$
   X_n=X_*+\sum_{j=1}^{n-1}x_j e^j,\qquad
   P_n=F(X_n)+\sum_{j=1}^n e^j V_j,\qquad g_n=F(X_n)^*\mathrm{eucl}.
$$
Then the relative metric error of $P_n$ against $g_n$ is $O_n(|e|^{n+1})$ uniformly on the sphere as $e\to0$. This follows from the Taylor identities on the fixed compact charts including the poles, positive definiteness and the analytic dependence of the reference family. The rotations $A_t$ in the material angle through $\pi t/2$ are exact isometries of $g_n$. Hence the same estimate holds on the full time interval for $P_n\circ A_t$ with $g_n$ fixed once $e,n$ are chosen. At the last time the two opposite marks at the initial positive and negative $x$ intercepts on the waist have half-chord $1+2e+O_n(e^2)$, compared with $1-2e+O_n(e^2)$ initially. Thus $\delta_{\rm mat}(1)\ge 4|e|-O_n(e^2)$, independently of the alignment sign. This underlying angular motion alone has constant image.

For all sufficiently small $e$ these are genuine $C^2$ embeddings with initial diameter less than $2.80$ and reach at least $.34$. Indeed the normal layer map of the reference sphere on the compact product with $[-.34,.34]$ is an injective local diffeomorphism with nonsingular differential, extending a little past the ends by the preceding proof. These properties persist by $C^1$ closeness of the normal map. To see injectivity explicitly, possible coincident preimages along a converging sequence would limit to the same point by compactness and reference injectivity, while in a small convex chart there the derivatives stay close to an invertible constant matrix. The normal map convergence follows from $C^2$ convergence. This also proves the claimed reach by the nearest point argument.

The constants and the allowed amplitudes in the truncation statement can depend on the order. No estimate uniform in that order has been obtained. The formal construction supplies a sequence of genuinely compatible nonlinear equations for a rotational metric. Producing convergence at fixed input, obtaining a large angular displacement, and adding an actual change of the image while preserving the common metric remain open.
