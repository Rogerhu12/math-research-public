# Finite convex steps for the signed quarter frame and the two-ended chord of a registered latitude

**Proved sufficient update for two necessary geometric tests.** Fix one physical latitude and its two registered meridian frames. Its material angle is $\alpha$ ($\pi/2$ for a quarter). Let $p>0$, $v=p'$ and $a=p''$ belong to the trial metric in physical meridian arclength. Write $B>0$ for the curvature budget. On a chamber of positive $K=-a/p$ with fixed sign $\sigma$ of the second form, put
$$
 y=(\sigma(Bp-a/B)/2,0,v),\qquad \beta=(Bp+a/B)/2 .
$$
Require $|a|\leq B^2p$, so that $\beta\geq0$ on the positive chamber. On the nonpositive chamber take $y=(0,0,v)$ and $\beta=Bp$. Thus $y=p(h,0,v/p)$ and $\beta=pd$ for the constant comparison generator and the allowed angular-velocity discrepancy. The quantities $y,\beta,p$ are affine functions of the candidate radius data within each chamber. A working step uses $0<p\leq P$ on the line segment between its old and new values. The directed full shape and frame inequalities remain separate requirements. The constant-frame estimates used below are in [the spin and short-chord result](the-spin-of-an-embedded-latitude-and-its-short-chords-constrain-a-thick-rotational-metric.md).

## Registered frame

Identify imaginary quaternions with $\mathbb R^3$. Let $q$ be the required unit lift of the relative physical frame. The upper pole and its two extended material mirrors determine the sign in a signed quarter test. If only the physical rotation is given, either lift may be considered separately. Set $w=\alpha y/2$, $c=\alpha\beta/2$ and
$$
 H(q,w,c)=q\cdot\exp(w)-\cos(\min(c,\pi)).
$$
The signed frame inequality is $H\geq0$. The truncated cosine makes the condition valid for all $c\geq0$. Quaternion exponentials here have their usual Euclidean norm and round-sphere angular distance.

For imaginary increments $b$ the first derivative of the exponential is the integral of $e^{(1-t)w}b e^{tw}$ over $0\leq t\leq1$. Differentiating once more gives two ordered simplex integrals with two inserted increments. Every exponential factor has norm one, so $\|D\exp(w)[b]\|\leq |b|$ and $\|D^2\exp(w)[b,b]\|\leq |b|^2$. The truncated cosine has a 1-Lipschitz first derivative, including $c=\pi$. Consequently the following convex constraint is sufficient at finite amplitude:
$$
 H_0+DH_0[\delta w,\delta c]\ \geq\ (|\delta w|^2+|\delta c|^2)/2 . \tag{1}
$$
Its value and differential agree with the true signed residual at the old state. The supporting plane to the lower radial side of a given full-circle odd-integer window also yields a rotated cone if it is needed. One must keep the chosen winding window explicit or take the union over the relevant integers.

## Displacement between the two true endpoint frames

Let $F_i=[T_i,e_i,N_i]$ be the two fixed orthogonal frames, $e_2=(0,1,0)$ in body coordinates, and let $D=Q_1-Q_0$ be the registered spatial chord. Choose the body cross-product convention for which the constant column generator is $[y]_\times$. With $t_*=\alpha/2$ define
$$
 A(y)=\int_0^{t_*}\!\left(F_0 e^{t[y]_\times}+F_1e^{-t[y]_\times}\right)e_2\,dt,\qquad
 J(b)=4\int_0^{t_*}\!\sin\big(\min(bt,\pi)/2\big)\,dt .
$$
The two-ended chord condition is $\|D-pA(y)\|\leq pJ(\beta)$. Each half is estimated from its own prescribed endpoint in the inward direction. Its actual and comparison tangents differ by at most $2\sin(\min(\beta t,\pi)/2)$; summing both integral errors gives the displayed bound. These formulas extend through zero angular speed. Below saturation $J(b)=16\sin^2(b\alpha/8)/b$ with continuous value $0$ at $b=0$.

The orthogonal-matrix version of the same ordered integral gives
$$
 \|DA(y)\|\leq \alpha^2/4,\quad \|D^2 A(y)\|\leq \alpha^3/12,\quad
 |J'(b)|\leq\alpha^2/4,\quad \operatorname{Lip}(J')\leq\alpha^3/24 .
$$
In particular the possible clipped portion in $J$ produces no corner in $J'$. For any fixed $\gamma>0$ write $Y_\gamma(x,z)=(\gamma x^2+z^2/\gamma)/2$. Define
$$
 R_A=P\alpha^3|\delta y|^2/24+(\alpha^2/4)Y_\gamma(\delta p,|\delta y|),\quad
 R_J=P\alpha^3|\delta\beta|^2/48+(\alpha^2/4)Y_\gamma(\delta p,\delta\beta).
$$
Expanding the two products at the old state gives remainders bounded by $R_A,R_J$. For example the remainder of $pA$ consists of the new $p$ times the Taylor remainder of $A$, plus $\delta p\,DA_0[\delta y]$. Young's inequality bounds this last product. This proves the finite sufficient second-order cone constraint
$$
 \|D-(pA)_0-D(pA)_0[\delta p,\delta y]\|+R_A+R_J
 \ \leq\ (pJ)_0+D(pJ)_0[\delta p,\delta\beta]. \tag{2}
$$
All quadratic terms have nonnegative coefficients and can be represented by rotated second-order cones. The gap between (2) and the true endpoint-chord residual is at most second order in the increment, including a zero predicted displacement error. This statement uses the Lipschitz property of the norm and does not require a unique supporting direction there.

On a prescribed radial basis, radius positivity, the endpoint position and slope moments, (1), (2) and the previous joint matrix inner bounds can share one vector of coefficients across all tested latitudes. Changes of sign chamber, mirror placements or lift require their own treatment. Finite sampling and passing these tests by themselves provide no bridge immersion.
