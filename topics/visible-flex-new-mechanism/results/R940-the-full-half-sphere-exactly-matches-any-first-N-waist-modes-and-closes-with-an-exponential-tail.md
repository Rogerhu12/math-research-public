# The full half sphere exactly matches any first N waist modes and closes with an exponential tail

**Proved.** On the [single-resonance family](R940-a-thick-sphere-with-one-transverse-waist-resonance-and-a-uniform-gap-for-every-higher-even-mode.md) take the **full** nonlinear [isometric half sphere](R940-a-whole-nonlinear-isometric-half-sphere-and-the-single-waist-equation-with-sharp-linear-order.md). There are constants $c,C>0$ independent of $N$ with the following property for every integer $N\ge2$. Prescribe its second input $a_2=e$ with
$$
                         |e|\le c N^{-11/10} .
$$
One can choose the conical length $X$ and the next $N-1$ even input coefficients to satisfy the first $N$ even waist equations **exactly**. Set all higher input coefficients to zero. This is a condition on the full output of the nonlinear disk equations. No frequency truncation is used in the interior solution. The remaining waist series in every fixed $C^k$ norm is at most $C_k |e|\exp(-N)$.

An explicit repair on a fixed equatorial collar gives a closed $C^2$ sphere with initial diameter below $2.80$, reach at least $.34$ and a fixed comparison metric for the entire angular motion. Its relative metric error is at most $C |e|\exp(-N)$ and is zero outside that collar. The marked displacement after a quarter turn is at least $.90|e|$. The input coefficients for different $N$ agree through increasing Taylor orders. The limiting formal series has a coefficient bound of Gevrey order $11/10$ in the convention $C^n(n!)^{11/10}$ for the coefficients themselves.

The allowed amplitude in this result decreases with $N$. In particular this does **not** prove convergence at fixed nonzero input. The angular motion of a single repaired sphere has constant image. The large displacement, a nonconstant image and convergence with the amplitude and metric fixed remain open.

## Uniform estimates on the actual waist equation

Use $X_*$ and $\mathcal F_X$ of the linked proofs. In the following norms all indices are positive and even:
$$
                 \|a\|_\rho=\sum_{j\ge2}(1+j)\exp(\rho j)|a_j|.
$$
Let $\Pi_N$ project onto the first $N$ coefficients. Write $M_j(X)$ for the linear multipliers at zero. The estimates needed below are
$$
\begin{aligned}
 \|\Pi_N\mathcal F_X(a)\|_1&\le C_0/N
                              &&(\|a\|_1\le c_0/N),\\
 \|\mathcal F_X(a)\|_{.9}&\le C_0\|a\|_1
                              &&(\|a\|_1\le c_0),\\
 |M_j(X)|^{-1}&\le C_0 j^{1/10}
                              &&(j\ge4).
\end{aligned}                                                            \tag{1}
$$
These hold for complex input in the stated balls and $X$ in one complex neighborhood of $X_*$. The numbers $c_0,C_0$ may be decreased and increased in the proof respectively. We detail the uniformity in $X$ since the positive ramp and the cone adjoin infinitely many frequencies.

For the first estimate, take $\rho=1$ and $r=r_0/N$ in (1) of the half-sphere proof, with $r_0$ a small fixed number at most $.003$. The input size there is bounded by $r_0/(24N)$. For $j\le 2N$ the loss $80r x_b$ of exponential width costs a factor at most $\exp(160r_0 x_b)$. At the output the factor between a $Q_j$ and its energy norm is bounded by three. This proves the first estimate at the fixed real length. The second follows using $r=r_0$ with the full remaining width above $.9$ and the linear size bound near zero from the contractions. Equivalently use the analytic bound on that fixed ball and the value zero at the origin.

Here are the details permitting complex changes of $X$ in those two assertions.

1. At the [disk over the ellipsoid](R940-an-exact-nonlinear-boundary-map-on-the-entire-ellipsoidal-cap-with-all-even-frequencies.md) the two reference constants $\alpha,\beta$ depend analytically on $X$ by the scalar profile equations. The mean and the two signed mode equations have the same integral exponents for all $X$. With the real variables of that proof complexified coefficient by coefficient, replace the real product $|Q|^2$ by $Q(y,\theta)Q(y,-\theta)$ and use the even part in place of the real part. The pole constant is analytic near zero. All the bounds on the quadratic terms hold with uniform finite constants in a small complex neighborhood, by the same convolution estimates and the bounded reference coefficients there. Thus the small fixed point and the terminal correction are analytic in $X$ and the input on fixed small balls. The terminal correction vanishes quadratically. All angular weights $\rho$ needed here are allowed by submultiplicativity.
2. On the [cone and positive ramp](R940-a-nonlinear-solution-from-the-flat-cone-through-the-parabolic-ramp-and-the-entire-ellipsoidal-pole.md) rescale the cone to the fixed interval of length $X_*$ by $x\mapsto Xx/X_*$ in the translated coordinate, leaving the ramp length fixed with its origin translated. In the formulas for $P,Q,H$ use the pulled-back coefficients. The exponential defining $H$ uses the corresponding factor $X/X_*$ on the cone in its integral. Solve with the Green operator at $X_*$. On the cone the new linear source is just $-(X/X_*-1)Q_\eta$ in the first equation, and zero in the second since $B=0$. Its norm in the first source estimate there is at most $|X/X_*-1|$ times the solution norm, by $j d_j=\mu$ there. All remaining sources are the same analytic products of degree at least two with uniformly bounded coefficients, using the constant change of integration length. Thus for a fixed small complex neighborhood the new linear part in the iteration has arbitrarily small norm, and the contraction bounds hold on small input balls. In this piecewise rescaling the bounded sources may have a jump at the joining station. The integrated Green formulas and their bounds are unchanged for such sources, and $P,Q,H$ are continuous at the join. The construction is a change of independent variable for real $X$.
3. The negative strip remains fixed. The incoming norm and the initial value of $H^{-1}-1$ depend analytically on the data and are bounded by a fixed multiple of their norm. By decreasing $c_0$ relative to $r_0$, their bounds for the iteration can be made smaller than the corresponding bounds in the half-sphere proof, uniformly in the complex neighborhood. The energy estimate uses the real part of the complex product, and the exponential width loss and contraction proof then apply verbatim to the coefficients. In these variables no composition of the incoming data with a complex angle is required.

All three analytic assertions follow by locally uniform convergence of the analytic iterations. In particular the output used here is the transported-angle series, not a new series obtained by a nonlinear change of its independent angular variable. This proves the first two estimates in (1).

For the third estimate it suffices to show
$$
              |M_j(X)-M_j(X_*)|\le C |X-X_*| L_j^{-1/10},
         \qquad L_j=\max(1,4jbw/5) .                                     \tag{2}
$$
Indeed the [two-sided real bounds](R940-a-whole-nonlinear-isometric-half-sphere-and-the-single-waist-equation-with-sharp-linear-order.md#the-linear-order-at-every-even-frequency) at $X_*$ then apply on a sufficiently small fixed complex disk. The only dependence in the normalized linear solution propagated through the negative part is its initial derivative $\lambda_j=\mu_j/(1+X\mu_j)$, where $\mu_j$ is real and positive. Since $\operatorname{Re}X>X_*/2$ we have $|\partial_X\lambda_j|\le4/X_*^2$. To propagate a unit change of the initial derivative, use the same scalar equation on the square root ramp with initial pair $(0,1)$. In the first constant scale of the norm estimate there, the initial norm is $1/\omega(t_*)$ with $t_*=w$ or $\tfrac45 t_*\omega(t_*)=1$. It is uniformly bounded and the cost before $t_*$ is at most $\exp(1.25)$. After that point, if needed, the norm decays with the already proved factor at most $\exp(.11)L_j^{-1/10}$. The real scalar propagation acts on a complex change by multiplication. This proves (2) and all of (1). Also $M_2(X_*)=0,\ M_2'(X_*)\ne0$ by the same real transfer, so $M_2$ has a single-valued local analytic inverse $J$ with $J(0)=X_*$.

## Finite exact matching without truncating the surface equations

Write $E$ for the sequence with second-frequency entry one and all others zero. Its norm in width one is the fixed number $3\exp(2)$. Put
$$
 \mathcal R_X(a)=\mathcal F_X(a)-M(X)a,\qquad
                 a=e(E+d),\quad d=\Pi_N d,\quad d_2=0 .
$$
On a fixed ball $\|d\|_1\le2$ and a smaller fixed $X$ disk,
$$
          \left\|\Pi_N\mathcal R_X(e(E+d))/e\right\|_1\le C_1 N |e|
                                  \quad (|e|\le c_1/N).                  \tag{3}
$$
The quotient extends by zero at $e=0$. To see this use (1) on a circle in $e$ of radius $c_0/[N(\|E\|_1+2)]$ and sum the Cauchy series starting at order two. Take $c_1$ at most half this radius times $N$. The same bound with a larger constant holds for the derivatives in $d$ and $X$ on smaller fixed balls by Cauchy's inequalities on complex lines. These estimates are independent of the number of coefficients.

Take the following simultaneous iteration. Denote the quotient in (3) by $B(e,d,X)$, put $d^{\rm new}_2=0$, and use
$$
 \begin{aligned}
     X^{\rm new}&=J(-B_2),\\
     d^{\rm new}_j&=-B_j/M_j(X)\qquad (4\le j\le 2N,\quad j\text{ even}).
 \end{aligned}                                                            \tag{4}
$$
The $X$ disk can be chosen so small that $J$ maps a neighborhood of zero strictly inside it. By (1), (3), and Cauchy estimates for the reciprocals on that disk, the map (4) moves the center $(X_*,0)$ by at most $C_2 N^{11/10}|e|$ and has Lipschitz constant at most $C_2 N^{11/10}|e|$ in the sum norm there on $\|d\|_1\le1$. Increase $C_2$ if necessary. Thus for one sufficiently small constant $c>0$ and $|e|\le 2cN^{-11/10}$ there is a fixed point on this product of fixed balls, unique there and analytic in $e$. It is real for real data and
$$
        |X_N(e)-X_*|+\|d_N(e)\|_1\le C_3 N^{11/10}|e| .
$$
The resulting $a_N=e(E+d_N)$ solves $\Pi_N\mathcal F_{X_N}(a_N)=0$, including the two-mode equation, for the true immersion. From the second line of (1) the full series has norm at width $.9$ at most $C_4|e|$. The missing modes are all larger than $2N$, so
$$
                    \|\mathcal F_{X_N}(a_N)\|_{C^k}
                       \le C_k |e|\exp(-N)                               \tag{5}
$$
for each fixed $k$. For example use $\sup_{j>2N} j^k\exp(-.9j)\le C_k'\exp(-N)$.

These equations give compatible coefficients as $N$ increases. At each Taylor order, any output coefficient built from inputs of frequencies $j_1,\ldots,j_l$ has absolute frequency at most $j_1+\cdots+j_l$. Indeed this is true successively in the pole iteration, the two first-order systems and all their Fourier projections. Linear propagation preserves frequency, multiplication adds signed indices, and integration in the meridian variables changes none. The limiting analytic iterations preserve the property by convergence of Taylor coefficients. In the pole iteration the special constant $c(a)$ is independent of angle and the linear pole mode has frequency two, arising only from that same input frequency at first order. Equivalently the support bound follows by applying this reasoning to the Taylor equations at the zero field, where the nonlinear sources start in degree two.

At order $k$ of $\mathcal F$, the new unknowns are the nonsecond entries of $a$ at order $k$ and the coefficient of $X$ at order $k-1$, the latter only in the second equation with coefficient $M_2'(X_*)$. All other terms come from lower orders and have frequency at most $2k$ by induction. The diagonal linear multipliers and this one nonzero derivative give uniqueness. Hence the coefficients of $a_N$ through degree $N$ and of $X_N$ through degree $N-1$ are independent of extending the system to any larger index. Taking $N=k+1$ in the analytic bounds of (4) gives growth at most $C^{k+1}(k!)^{11/10}$ for the limiting coefficients of order $k$, by the Cauchy estimate on radius $c(k+1)^{-11/10}$ and $k!\ge(k/\exp(1))^k$. This is the normalization by the second input on the conical boundary. The [earlier formal construction](R940-one-formal-branch-to-all-orders-breaks-ambient-rotation-on-the-thick-sphere-with-the-isolated-second-mode.md) used a waist displacement for its normalization.

## A fixed collar repair on the actual equator

We now use real data in the stated smaller disks. Return to material angle $\theta$ and meridian arclength $s\ge0$ from the waist, and denote the northern immersion by $Z$. Use $P=R^{-1}Z_\theta$ for the angular tangent in this paragraph, $E_s=Z_s$ for the unit meridian vector and $\mathcal N$ for the outward normal. Here $E_s$ denotes a vector field. In particular at the waist
$$
        \partial_\theta E_s=-f v \mathcal N,\qquad
       Z_{ss}=-k_{\rm mer}\mathcal N,\qquad
                       v=Q/W .
$$
The estimate (5) transfers from the transported angle to $v$ in the material angle, with constants for each fixed $k$. Indeed $W$ is bounded away from zero, all fixed angular derivatives of $W,H$ are uniformly bounded by the remaining exponential width, and $\theta_\eta=HW$ is positive with a uniform lower bound. The frame equations then bound any fixed number of angular derivatives at the waist by differentiation. The same estimates give uniform $C^2$ control in a fixed collar there, since $B$ is constant near the waist. The complete northern immersions are $C^2$ close to the reference as $c$ decreases, uniformly in $N$. For this last assertion one may use small fixed input balls for the half-sphere solve and $|X_N-X_*|\le C_3 c$ in the common coordinates of the formal construction.

Take $h=E_s(0,0)$, $O=Z(0,0)$ and define
$$
 \begin{aligned}
     b_0(\theta)&=(Z(0,\theta)-O)\cdot h,\\
     b_1(\theta)&=h-E_s(0,\theta),\\
     b_2(\theta)&=Z_{ss}(0,\theta)\cdot h .
 \end{aligned}
$$
Each field has $C^2$ norm in $\theta$ at most $C_5|e|\exp(-N)$. In fact $b_1$ has this bound by integration from zero of $\partial_\theta E_s$. Since $P\cdot E_s=\mathcal N\cdot E_s=0$, the derivative of $b_0$ and $b_2$ itself are scalar products of bounded fields with $b_1$.

Fix a smooth cutoff $\chi(s)$ equal to one near zero and zero from a small positive distance onwards, with support in the same fixed collar for all $N$. Set
$$
   \widehat Z(s,\theta)=Z(s,\theta)+
          \chi(s)\left[-b_0(\theta)h+s b_1(\theta)
                                      -s^2 b_2(\theta)h/2\right] .
$$
Its edge lies in the plane through $O$ perpendicular to $h$. The meridian derivative there is $h$ and the second meridian derivative has zero $h$ component. Reflection in that plane with reversal of $s$ therefore joins through two derivatives, including the mixed derivative. This gives one $C^2$ sphere. The repair has $C^2$ size at most $C_6|e|\exp(-N)$, with the collar and cutoff kept fixed. Against the single metric of the reference rotation surface at $X_N(e)$ the relative Gram deviation has this same order by metric nondegeneracy there. It vanishes identically off the repair collar and its reflection.

The full closed maps, after normalization of one frame, are uniformly close in $C^2$ to the reference closed sphere if $c$ is small. The orientation and plane used for reflection converge to the reference ones by frame convergence at the equator. The [same normal map stability](R940-one-formal-branch-to-all-orders-breaks-ambient-rotation-on-the-thick-sphere-with-the-isolated-second-mode.md#actual-finite-truncations-and-the-angular-time) proves the asserted strict diameter bound and reach bound. The motion given by $\theta\mapsto\theta+\pi t/2$, $0\le t\le1$, therefore has these bounds at every time. Its comparison metric and the repair collar are invariant under this action, so the stated metric error holds on the whole material and time product.

## A nonzero marked effect to first order

Let $A_*$ be the number $A$ in (7) of the isolated mode proof, so $.7070<A_*<.7072$. For input $a_2=e$ alone at $X_*$ the linearized second mode on the waist is
$$
                P_2=e/A_*,\qquad Q_2=0
$$
in the original notation of the half-sphere proof. This is the real resonant solution normalized at the conical edge instead of the waist. The angular normal curvature on the waist is $1/(1+P)$, so its first change is $-e\cos(2\theta)/A_*$. The angle registration contributes nothing to the first variation of the constant reference value. The mixed entry vanishes to first order, so in an aligned frame the waist is planar up to second order errors and the repair has zero first variation on this input. More explicitly the unit meridian vector is constant to first order by its angular equation. At the circular reference the ambient turning angle is $\theta$. With the initial frame aligned, the tangent angle relative to the initial tangent becomes
$$
                  \theta-\frac{e}{2A_*}\sin(2\theta)+O(e^2).
$$
Integrating unit tangents gives the two orthogonal half-chords between opposite waist labels. Their first variations are $-e/(3A_*)$ and $+e/(3A_*)$, using $\int_0^{\pi/2}\sin(2\theta)\cos\theta\,d\theta=\int_0^{\pi/2}\sin(2\theta)\sin\theta\,d\theta=2/3$. Equivalently integrate each projected tangent along the corresponding half-period and divide by two.

The error in this first-order difference of half-chords for the actual solution is bounded by
$$
       C_7 |e|\big(|e|+\|d_N\|_1+|X_N-X_*|\big).
$$
To justify the uniformity, the waist fields used for this calculation are analytic on one fixed input ball with angular weight one and output width above $.9$, by the second bound in (1) and its proof for the full fields. Passing to the material angle near the identity gives bounded first and second input derivatives in any fixed finite angular regularity: differentiate the inverse angle relation twice, using the uniform lower bound for $\theta_\eta$ and the additional angular derivatives from the weight. Integrating the frame in angle and the positions from that frame also has bounded first and second input derivatives on a smaller ball, by its linear equations. The explicit repair has the same property, and the two half-chords are nonzero at the reference. At zero sequence the waist is unchanged by $X$ throughout. Taylor expansion in the sequence and then comparison of the derivative with the one at $X_*$ give the displayed estimate.

The two half-chords are exchanged as material pairs by the quarter shift, so their absolute difference bounds the marked displacement from below for both signs of a rigid alignment. Since $2/(3A_*)>.94$, taking the uniform constant $c$ sufficiently small gives the claimed bound $.90|e|$ by (4). In particular these are physical nonlinear half solutions and genuine closed repairs with nonzero marked change. The estimates give no nonshrinking interval of $e$ on which the omitted tail goes to zero.
