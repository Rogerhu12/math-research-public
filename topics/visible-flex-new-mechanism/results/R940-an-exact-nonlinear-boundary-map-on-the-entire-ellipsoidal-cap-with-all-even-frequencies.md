# An exact nonlinear boundary map on the entire ellipsoidal cap with all even frequencies

**Proved.** For the actual ellipsoidal end of the [isolated mode sphere](R940-a-thick-sphere-with-one-transverse-waist-resonance-and-a-uniform-gap-for-every-higher-even-mode.md) there is a nonlinear solution operator on the entire disk, including its pole and the full circle adjoining the ramp. It accepts one sequence of free boundary coefficients and produces the other sequence and the mean. The sum of the weighted absolute values of the inputs can be as large as $.030$. There is no cut in frequency. At fixed input the defining iteration contracts by a factor below $.51$. This solves the full Gauss and Codazzi equations on the cap and gives a $C^2$ immersion with the exact reference metric. The construction is nonlinear in the actual data and requires no expansion in the amplitude used in the [formal branch](R940-one-formal-branch-to-all-orders-breaks-ambient-rotation-on-the-thick-sphere-with-the-isolated-second-mode.md).

For matching to the other end of the equations, the mean gives **no additional equation** near the reference surface. If a solution coming from the closed waist agrees in all the specified nonzero modes, that mean agrees by frame closure. Thus the remaining matching problem has just one real sequence at the intermediate circle. This is a local reduction of the common metric problem. The waist data generating a nontrivial match at a fixed amplitude, the large displacements and an actual change of image have not been proved.

## A nonlinear version of the scalar transfer equation

Use all the notation of (2) through (7) in the isolated mode construction. In particular $R$ is the reference radius, $x$ satisfies $dx/dz=1/R^2$, and $f=1/R,\ f''=Bf$. Let $s$ be reference meridian arclength increasing from waist to north pole. Write
$$
            p=f'=-R_z,\qquad A^2=1+p^2,\qquad
            ds/dx=A/f^2,\qquad R_s=-p/A .
$$
The prescribed metric is $ds^2+R^2d\theta^2$ with Gaussian curvature $K=B f^4/A^4$. For the derivative of the outward normal in the orthonormal meridian and angular frame write the symmetric entries as $k,m,n$ in that order, with $m$ the mixed entry. Define
$$
       J=R n,\qquad u=(A J-1)/A^2,\qquad v=R^2 m .
$$
At the reference surface $u=v=0$. We use the three mirror symmetries, so $u$ is a cosine series in even frequencies and $v$ a sine series in those frequencies. For $1+A^2u>0$, reconstruct $k=(K+m^2)/n$. The complete equations are
$$
 \begin{aligned}
       u_x&=v_\theta-p f W,\qquad
       v_x=-B u_\theta + A^2 W_\theta,\\
       W&=\frac{B u^2+v^2}{1+A^2 u}.                                     \tag{1}
 \end{aligned}
$$
In fact Codazzi gives $J_s=m_\theta+R_s k$ and $(R^2m)_s=R k_\theta$. If $D=1+A^2u$, then $n=fD/A$ and
$$
          Rk=f^2 A \frac{B/A^4+v^2}{D}.
$$
Use $(A^2)'=2Bpf$ in the first equation. In the second use
$$
           \frac{B/A^2+A^2 v^2}{D}=B/A^2-Bu+A^2 W .
$$
This proves (1) in both directions. Its linearized equations on the cosine and sine coefficients at frequency $j$ are $u_j'=j v_j,\ v_j'=j B u_j$. Thus the same scalar transfer occurs as for the displacement field, with a nonlinear source quadratic to leading order.

## The pole variables

On the last interval $x\ge x_d$ put $q=2.20$, $B=q^2$ and use
$$
     y=e^{-q(x-x_d)},\qquad f=\alpha/y+\beta y,\qquad
     \alpha=(f_d-v_d/q)/2,\quad\beta=(f_d+v_d/q)/2 .
$$
Here $v_d=-f'_d$ is the scalar in the profile construction, unrelated to the field $v$. The pole is $y=0$ and the boundary is $y=1$. Set
$$
 \begin{aligned}
      u&=y^2 U,\qquad v=q y^2 V,\qquad Q=U+iV,\\
      d&=y^2 A^2=y^2+q^2(\alpha-\beta y^2)^2,\qquad
      \gamma=q p f y^2=q^2(\alpha^2-\beta^2 y^4),\\
      d_0&=d(0)=\gamma(0),\qquad
      T=\frac{|Q|^2}{1+dU}.
 \end{aligned}
$$
The bounds $.875<f_d<.877,\ .630<v_d<.633$ from the profile hold throughout the allowed lengths $.0755<X<.0760$. Substitution gives
$$
 \begin{gathered}
       .410<d_0<.43,\qquad 0<d\le1.42,\quad |\gamma|\le1.25,\\
         |d-d_0|\le1.02 y,\qquad |\gamma-d_0|\le1.65 y .                 \tag{2}
 \end{gathered}
$$
For example $d$ is convex in $y^2$ with value $1+v_d^2$ at one. For the difference use $d-d_0=y^2(1-2q^2\alpha\beta+q^2\beta^2 y^2)$ and bound the linear factor at its two ends.

Equation (1) becomes
$$
      yU_y+2U=-V_\theta+\gamma T,\qquad
      yV_y+2V=U_\theta-dT_\theta .                                        \tag{3}
$$
For $j=2,4,\ldots$ use real $A_j,B_j$ for the coefficients of $e^{-ij\theta},e^{ij\theta}$ in $Q$, so $U_j=A_j+B_j$ is a cosine coefficient and $V_j=B_j-A_j$ a sine coefficient. Use $Q_0=U_0$ for the mean and $T_j$ for the ordinary cosine coefficients of $T$ with $T_0$ its mean. Then
$$
 \begin{aligned}
        y Q_0'+2Q_0&=\gamma T_0,\\
        y A_j'&=(j-2)A_j+(\gamma-jd)T_j/2,\\
        y B_j'&=-(j+2)B_j+(\gamma+jd)T_j/2 .
 \end{aligned}                                                            \tag{4}
$$
Primes here mean $y$ derivatives. In particular the coefficient of $A_2$ on its right side vanishes. A nonzero limiting source in that equation would give a logarithm.

The following choice avoids that term exactly. Allow a real $a$ and set
$$
  c(a)=\frac{\sqrt{1+d_0^2a^2}-1}{d_0},\qquad
  Q_*(\theta)=c(a)+a e^{-2i\theta},\qquad
  T_*=\frac{2c(a)}{d_0}.
$$
Since $2c+d_0 c^2=d_0a^2$, one has $|Q_*|^2=T_*(1+d_0\operatorname{Re}Q_*)$. Thus the nonlinear quotient at the pole is exactly constant, and $2c=\gamma(0)T_*$. The anisotropic second mode is allowed to remain nonzero.

## A contracting iteration with the input at the outermost circle

Fix any $\sigma>0$, and put $w_j=1+\sigma |j|$ for each integer $j$. Given real data $p_j$ on the positive even frequencies satisfying
$$
                   \sum_{j=2,4,\dots} w_j |p_j|\le.030,                  \tag{5}
$$
we prescribe $A_j(1)=p_j$. In the following norm the sum is over the ordinary complex exponential coefficients, positive, negative and zero. For a field $G(y,\theta)$ write
$$
   \|G\|=\sum_j w_j\sup_{0<y\le1}|G_j(y)|,\qquad
                     \|G\|_1=\|G/y\|.
$$
For a real even cosine series the first sum equals the sum with one copy of each cosine coefficient, with the same interpretation for the weighted residual. These norms use the supremum of each coefficient separately. Since $w_{i+j}\le w_iw_j$, multiplication obeys the usual absolute convolution bound. In particular $\|FG\|_1\le\|F\|\|G\|_1$.

Use the closed ball
$$
          Q=Q_*+L,\qquad |a|w_2+\|L\|_1\le .040 .                      \tag{6}
$$
The variables are $(a,L)$ with the sum norm, with coefficient functions of $L$ continuous for $0<y\le1$ and the stated symmetries. This is a complete ball: each weighted coefficient divided by $y$ uses the norm of bounded continuous functions. Compute $T$ from this input. Let
$$
               G_j^-=(\gamma-jd)T_j/2,\qquad
               G_j^+=(\gamma+jd)T_j/2\qquad (j\ge2).
$$
Use the following for the new variables:
$$
 \begin{aligned}
   a^{\rm new}&=p_2-\int_0^1 G_2^-(s)\,\frac{ds}{s},\\
   L^{\rm new}_{-2}(y)&=\int_0^y G_2^-(s)\,\frac{ds}{s},\\
   L^{\rm new}_{-j}(y)&=p_j y^{j-2}
              -\int_y^1(y/s)^{j-2}G_j^-(s)\,\frac{ds}{s}
                                                 &&(j\ge4),\\
   L^{\rm new}_{j}(y)&=\int_0^y(s/y)^{j+2}G_j^+(s)\,\frac{ds}{s}
                                                 &&(j\ge2),\\
   L^{\rm new}_0(y)&=\int_0^y(s/y)^2
                   [\gamma(s)T_0(s)-d_0 T_*]\,\frac{ds}{s}.
 \end{aligned}                                                            \tag{7}
$$
The $s$ in these integrals is only a dummy radial variable. The new $Q_*$ uses the new $a$. At a fixed point differentiating gives (4), and all prescribed values hold at one.

Here are numerical bounds for contraction, included to specify the input size. In (6),
$$
 \begin{aligned}
    |c|&\le .215 |a|^2,\qquad |c'|\le .43|a|,\qquad
             0\le T_*\le a^2,\quad |T_*'|\le 2|a|,\\
    \|Q_*\|+\|L\|_1 &< .04036=:r,\qquad
             (1-1.42r)^{-1}<1.061 .
 \end{aligned}
$$
In particular the quotient defining $T$ is well defined by an absolutely convergent geometric series. Put $U_*=\operatorname{Re}Q_*$ and $\widetilde T=T-T_*$. Subtracting before dividing gives
$$
 (1+dU)\widetilde T
    = |Q|^2-|Q_*|^2-T_*\{d\,\operatorname{Re} L+(d-d_0)U_*\}.             \tag{8}
$$
The first difference has $\|\cdot\|_1$ at most $r^2$ by expansion. The braces have norm at most $1.42r$ in the same norm by (2). Thus
$$
                \|\widetilde T\|_1\le 1.061(r^2+.0016\cdot1.42r)<.00184.
$$
For two inputs at sum distance $D$ the norm change of $(Q_*,L)$ measured by $\|\Delta Q_*\|+\|\Delta L\|_1$ is at most $1.018D$. By subtracting (8) and using the preceding bound for the changing denominator, we get
$$
  \|\Delta\widetilde T\|_1\le 1.061\big[
     2r\cdot1.018+.080\cdot1.42r
      +(.0016+.00184)\cdot1.42\cdot1.018\big]D<.098D.
$$
This uses the difference of $2\operatorname{Re}(\overline{Q_*}L)+|L|^2$ in the first term, by differentiation on the line of inputs or by the product bound.

The total operator norm from $\widetilde T$ in its residual norm to the two new variables in (7) is at most $4.50$. For frequency two the two integrals with exponent zero and the positive coefficient give together at most
$$
                   (2+1/5)(1.25+2\cdot1.42)/2<4.50 .
$$
For $j\ge4$ the corresponding bound is
$$
            \left(\frac1{j-3}+\frac1{j+3}\right)
                        \frac{1.25+1.42j}{2}\le3.96 .
$$
These denominators follow by inserting the factor $s$ in each integral and dividing by $y$ where required. The mean has bound $1.25/3$, with the extra source $(\gamma-d_0)T_*$ of norm at most $1.65|T_*|$. Thus the output size is at most
$$
            .030+4.50\cdot.00184+1.65\cdot.0016/3<.040,
$$
and the contraction factor is at most $4.50\cdot.098+1.65\cdot.080/3<.51$. This proves existence, uniqueness within (6) and continuous dependence on the boundary input. The boundary map returns $Q_0(1)$ and every $B_j(1)$. At zero input its derivative vanishes, since the sources are quadratic and the solution norm is at most the input norm divided by $1-.51$.

## Why this solves the whole disk in space

The angular derivatives in (3) are continuous by the positive angular weight. On each compact subannulus of $y>0$ the same is true of the $y$ derivatives by (4) and the absolutely convergent weighted series. Recover the original second form at $y>0$ by the equations before (1). It is positive definite because $n>0$ and $K>0$. The reference rates at the corresponding point satisfy $1/q\le n_{\rm ref}\le1.0$ and $0<k_{\rm ref}<2.8$ by (3) of the profile construction on the ellipsoid. Indeed $n_{\rm ref}=f/A$ and $f'^2-q^2 f^2$ is constant and negative there, with the largest $n_{\rm ref}$ at $f'=0$. Hence on the whole cap
$$
   |n/n_{\rm ref}-1|\le 1.42 r,\qquad
   |m|\le q(.877)^2 r<.069,\qquad
   k\le \frac{2.8}{1-1.42r}+\frac{.069^2 q}{1-1.42r}<2.99 .
$$
The shape norm is less than $3.06$. This estimate is local in the surface variables. A lower bound on the reach of an arbitrary completion does not follow from it alone.

At the pole the limiting entries of the shape, in the meridian and angular frame, are
$$
 \begin{aligned}
      n&\longrightarrow (1+d_0 c+d_0 a\cos(2\theta))/q,\\
      m&\longrightarrow -d_0 a\sin(2\theta)/q,\\
      k&\longrightarrow (1+d_0 c-d_0 a\cos(2\theta))/q .
 \end{aligned}
$$
Indeed $f/A\to1/q$, $y^2 f^2\to\alpha^2$ and $K\to 1/q^2$. The last limit uses $(1+d_0c)^2-d_0^2 a^2=1$. In the physical Cartesian coordinates of the reference pole the meridian direction tends to the negative radial direction and the angular direction to the positive circular direction. The displayed limiting tensor is the single diagonal tensor with entries $(1+d_0 c\mp d_0 a)/q$ in the Cartesian frame. All residuals tend uniformly to zero by (6). We have a continuous tensor in a regular chart at the pole.

For clarity, the integration of the immersion equations does not require imposing a new period constraint on the input at $y=1$. Use a smooth orthonormal tangent frame of the reference metric over the whole disk. For example its meridian metric has a regular polar parametrization by $y,\theta$, with analytic metric in $y\cos\theta,y\sin\theta$ at zero, so one can orthonormalize Cartesian coordinate vectors. The connection and shape give the skew frame equations with continuous coefficients including at zero. On the punctured disk the coefficients are $C^1$ and the flatness equations are precisely Gauss and Codazzi. Transport of an orthonormal frame there is path independent on simply connected parts, by differentiating the transport along a homotopy of paths with fixed ends and using zero curvature. The transport around a small Cartesian circle differs from the identity by $O(y)$ because the coefficients are bounded. All circuits around the puncture are conjugate for a common winding number. Conjugation by rotations preserves matrix norm, so the monodromy around the puncture is the identity. The integrated frame therefore descends and extends continuously to zero: radial travel and the difference between two angular approaches at radius $y$ both cost $O(y)$. Its derivative extends continuously by the equation, giving a $C^1$ frame by integration on segments. The position differential formed from its tangent columns and the fixed orthonormal coframe is closed by symmetry of the shape and the torsion-free connection. Integrating on the disk gives a $C^2$ immersion with the prescribed metric.

In particular $p_2=.010/w_2$, other inputs zero, gives $a\ne0$ by (7), since $w_2|a-p_2|\le4.50\cdot .00184<.010$. The two pole eigenvalues are different, so the full intrinsic angular action is not induced by ambient motions. The same holds for any sufficiently small nonzero pure second input by the quadratic bound at zero. At sufficiently small input the disks are embedded by $C^2$ continuity from the embedded reference disk. This continuity follows by integrating the frame with coefficients converging uniformly in the regular disk chart, using the pole cancellation just proved and the bound in (6) scaled by the input norm via contraction.

## Matching through one sequence at the circle

Here is the precise use of this boundary map. Suppose a solution of (1) starts at the waist with $1+u>0$ an even, $\pi$-periodic angular field of mean one and with $v=0$. Those data close a convex planar waist of perimeter $2\pi$: the turning angle increases with total increment $2\pi$, the tangent reverses after a half turn and the transverse tangent is constant. Assume regular continuation on the whole reference strip through $x_d$, with positive $1+A^2u$. We use the immersion equations, equivalently their periodic frame and position obtained from the waist. For example continuous shape coefficients with continuous angular derivatives and the two radial Codazzi equations in (1) suffice: integrate the frame and position along the meridians. Their angular discrepancies solve homogeneous linear equations with zero initial data by compatibility, using only the radial derivatives supplied by (1). Periodicity then follows from uniqueness. The mixed and positive ramps require no derivative of $B$.

At $x_d$ let
$$
               p_j=\tfrac12(u_j-v_j/q),\qquad
               b_j=\tfrac12(u_j+v_j/q),\qquad j=2,4,\ldots .
$$
The input must satisfy (5). Require
$$
                          b_j=B_j(1)\quad (j=2,4,\ldots).                 \tag{9}
$$
If these equations hold, the circle has identical mixed entries on the two sides and identical nonconstant modes of $J$. Only a constant difference in $J$ could remain.

To exclude that difference, let $E$ be the spatial unit meridian vector, $P$ the angular unit vector and $\mathcal N$ the outward normal on the circle. Use the ordered frame $(P,E,\mathcal N)$, positively oriented by the waist convention. The equations in increasing angle are
$$
 \begin{aligned}
   P_\theta&=-R_s E-J\mathcal N,\qquad
   E_\theta= R_s P-fv\mathcal N,\qquad
   \mathcal N_\theta=J P+fv E.
 \end{aligned}
$$
Align the two frames at angle zero and let $G$ carry the cap frame to the strip frame. With $\delta=J_{\rm strip}-J_{\rm cap}$ constant, differentiation gives
$$
                 G_\theta=\delta [E_{\rm strip}]_\times G,
$$
where the bracket is cross product by the vector written inside. Both frames are periodic, so $G(0)=G(2\pi)=I$. If $\delta\ne0$, integration and the operator norm bound $|G-I|\le|\delta|\theta$ imply
$$
                \left|\int_0^{2\pi} E_{\rm strip}\,d\theta\right|
                                  \le 2\pi^2|\delta|.                     \tag{10}
$$
This fails near the reference strip. At the reference the left side is $2\pi/A(x_d)>\pi$, while $\delta=0$. It is enough that the left side remain above $\pi$ and $|\delta|<.1$. Thus the mean agrees automatically in a whole neighborhood of the reference match. The remaining second form entry agrees by Gauss since $n>0$.

After aligning a single point and frame, the solutions now agree in position and frame along the whole circle by the same angular equations. Their two-jets agree by the common metric and second form. We have a $C^2$ joining, and horizontal reflection at the waist gives the other half. Close data give embedded closed surfaces with the reach margin of the [formal construction](R940-one-formal-branch-to-all-orders-breaks-ambient-rotation-on-the-thick-sphere-with-the-isolated-second-mode.md#actual-finite-truncations-and-the-angular-time) by the same $C^2$ stability. This last statement is conditional on (9). The contraction on the cap does not solve the remaining sequence of equations on the waist data. In particular it supplies no large-amplitude conclusion.
