# Centered transverse symmetry forces circular fibers, while nonsymmetric data give exact analytic annuli

**Proved.** Consider the true regular tube metric
$$
g=H^2ds^2+\rho^2(dv+\tau(s)ds)^2,\qquad H=1-\rho\kappa(s)\cos v>0,\quad\kappa(s)>0 .
$$
Here $s$ is center arclength and $v$ has period $2\pi$. Two finite conclusions concern arbitrary $C^2$ isometric immersions $Y$ of this metric. First, central symmetry of every transverse fiber in its registered $v$ parameter forces the entire image to be a rigid copy of the original round tube. Second, where the spatial transverse curvature is positive, the exact immersion problem has a two-scalar first-order Cauchy system. It produces analytic, noncircular isometric annuli running through both signs of intrinsic curvature and both parabolic generators. The extension of such an annulus to both periods of a closed embedded torus has independent conditions at its two ends.

## Central symmetry in the true material parameter

Assume $Y(s,v+\pi)=2C(s)-Y(s,v)$ for every $s,v$, with no prescribed position for the fiber centers $C$. Write $D_s=\partial_s-\tau\partial_v$. The two equal values $Y_s\cdot Y_v=\rho^2\tau$ at opposite labels give $C'\cdot Y_v=0$. If $C'=0$ at a station then the two values of $|D_sY|$ there are equal at all opposite pairs. Their actual values $1\mp\rho\kappa\cos v$ are different at $v=0$. Thus each transverse curve lies in the plane through $C$ perpendicular to $C'$.

By the Koszul formula $\nabla_{\partial_v}\partial_v=0$. Consequently $Y_{vv}$ is normal to the surface, and it is nonzero wherever the intrinsic curvature $K=-\kappa\cos v/(\rho H)$ is positive. Opposite fibers here mean opposite *points of the same* fiber. Their accelerations have the same length, so $Y_{vv}\ne0$ also throughout the negative-curvature half. Thus, on a dense subset of every fiber, its tangent and its curvature span the fiber plane. The vector $D_sY$ is perpendicular to both. Continuity and $H>0$ give one sign of $D_sY=\pm H C'/|C'|$ on the circle. Adding the vectors at opposite points gives precisely $2C'$, hence the sign is positive and $|C'|=1$.

Differentiate $C'\cdot(Y-C)=0$ in $s$. This gives
$$
 C''\cdot (Y-C)=\rho\kappa\cos v .
$$
In particular $C''\ne0$. Take orthonormal coordinates in the fiber plane along $C''$ and its perpendicular. The first coordinate of $Y-C$ is $A\cos v$, where $A=\rho\kappa/|C''|>0$. The second coordinate $y(v)$ has $(y')^2=\rho^2-A^2\sin^2v$. If $A>\rho$ this is negative at $\pi/2$. If $A<\rho$, then $y'$ never vanishes and $y$ cannot be periodic. Consequently $A=\rho$. On each component between adjacent zeros of $\cos v$, $y'=\pm\rho\cos v$. Since $Y$ is $C^2$, the signs match through every simple zero. Central symmetry fixes the additive constant in $y$. Thus each fiber is a true circle, its curvature vector fixes the marked direction $v=0$, and $|C''|=\kappa$. In the moving circle frame $(C',E_1,E_2)$, with $E_1=C''/\kappa$, the identity $Y_s\cdot Y_v=\rho^2\tau$ gives $E_1'\cdot E_2=\tau$. The frame equations and $C'=T$ agree with the original Frenet equations, with the initial orthogonal registration free. This proves rigidity on the whole connected annulus and, when applicable, its complete torus. For $C^2$ data the vectors $E_1,E_2$ can be read from the actual positions at angles $0,\pi/2$, yielding the required differentiability without assuming $C'''$ in advance.

## Exact development from a genuinely noncircular closed transverse section

Use the transverse arclength $x=\rho(v+\int^s\tau)$ to eliminate the mixed coefficient. Its period is $2\pi\rho$, and the prescribed $H(s,x)$ is evaluated at $v=x/\rho-\int^s\tau$. In the $(s,x)$ chart the metric is $dx^2+H^2ds^2$. Let $p,n,b$ denote the oriented Frenet frame of the actual closed $x$-curve, with $p_x=k n$, $n_x=-k p+t b$, $b_x=-t n$ and $k>0$. The geodesic property and the prescribed speed are equivalent on one orientation branch to
$$
 Y_x=p,\qquad Y_s=H b .
$$
For the opposite branch reverse the choice of ambient orientation. Differentiating gives
$$
 p_s=-Ht\,n+H_x b,\qquad n_s=Ht\,p+f b,\qquad
 b_s=-H_x p-f n,\qquad f=(H_{xx}-Ht^2)/k .
$$
The remaining frame compatibility equations are
$$
 k_s=-Ht_x-2H_xt,\qquad t_s=f_x+kH_x .
$$
After substitution for $f$, this is first order in the two scalars $k,t$ in both independent variables. For analytic prescribed data $H$ and any real analytic closed unit-speed embedded initial curve with $k>0$, Cauchy–Kowalevski gives analytic solutions on an open common strip in $s$ around the whole $x$-circle. Uniqueness glues the local solutions and preserves the angular period. Solve the three skew frame equations in $s$ from the actual initial frame. The scalar equations ensure that the initial $x$-Frenet equations propagate. Integrate $Y_s=Hb$ from the initial curve. Then $Y_x=p$ follows from $p_s=(Hb)_x$. This constructs a single-valued position with exactly the stated metric. It also shows why the complete initial angular frame and position return are real conditions for a second periodic variable. In the original chart the final $x$ labels must take account of $\rho\int\tau ds$ on going round the center.

For an explicit continuous family choose planar initial tangent
$$
 p_\lambda(x)=(\cos[v+\tfrac{\lambda}{3}\sin 3v],
                \sin[v+\tfrac{\lambda}{3}\sin 3v],0),\qquad
 v=x/\rho,\qquad |\lambda|\le\lambda_*<1 .
$$
After $2\pi/3$ the tangent rotates by $2\pi/3$, so its integral over the full material circle vanishes. Its curvature is $(1+\lambda\cos3v)/\rho>0$, its total turn is exactly $2\pi$, and its integral is a strictly convex embedded curve. At $\lambda\ne0$ opposite curvatures differ, which proves that it violates the registered central-symmetry condition. The analytic construction depends jointly on $\lambda,x,s$ on a uniform positive-width strip by compactness of the parameter and the initial circle. The full small annuli embed after a common shrinking: $Y_s=Hb$ is initially transverse to the initial plane, uniformly in both compact parameters, while each initial section is embedded. The systems at $\lambda=0$ recover the corresponding section of the round tube by uniqueness. These are exact noncircular developments, with their starting section independently variable. No positive lower bound on the full second period, nonlinear closure, macro displacement, or closed-surface reach follows from the local Cauchy theorem.

For perspective the first-order symbol has speeds given, up to the evolution sign, by $(Ht\pm\sqrt{H H_{xx}})/k$. Its type changes with $H_{xx}$, i.e. precisely where $K=-H_{xx}/H$ changes sign. Treating the $s$ development as a globally well-posed smooth time integrator would require more than the analytic local result. [Original R1273 tube](../../visible-flex-larger-amplitude/results/R1273-a-torsion-signed-thick-helix-torus-with-two-transverse-folds-and-full-negative-curvature-scattering.md) · [Actual displacement fields and their nonlinear tests](../notes/2026-12-04-47435906179-periodic-displacements-of-the-actual-helix-torus-fibers-reach-a-large-chord-change-and-lose-the-metric-and-tube.md).
