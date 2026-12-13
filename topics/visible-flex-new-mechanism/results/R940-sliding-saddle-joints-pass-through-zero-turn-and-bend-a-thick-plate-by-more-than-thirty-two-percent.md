# Sliding saddle joints pass through zero turn and bend a thick plate by more than thirty-two percent

**Proved.** For any $\eta>0$ there is a strip of full width $2.4$ between two rigid planar ends with a continuous $C^2$ motion of one exact metric, having
$$
       D_0<9.96,\qquad {\rm reach}\ge1,\qquad
       \delta_{\rm mat}>.321D_0,\qquad \delta_{\rm E}>.167D_0 .
$$
The end-to-end signed rotation about a single axis passes from $\pi/100$ through zero to $-\pi$. The two changes above occur at the last pose. More than $1-\eta$ of the area between the end plates is in strictly negative curvature regions, all active across the sign change. In each joint the central material meridian is straight at the zero pose and its meridian curvature changes sign at ordinary interior stations. The entire metric is fixed before taking the motion. The strip has two free sides and is not a closed solution.

The [single full-width saddle bend](R940-a-full-width-saddle-bend-between-two-straight-flat-edges-with-exact-plate-poses-and-thirty-eight-percent-motion.md) uses one strict sign of the middle curvature in prescribing its data. We use the [sliding line and helicoidal receiver](R940-a-sliding-straight-line-drives-a-rigid-helicoid-from-a-fixed-flat-plate-through-an-exact-saddle-strip.md) to pass through zero, with a bound on the curvature needed for that passage. Small rigid connectors are included in the width and reach estimates.

## 1. A choice of the radial rate

We first make the scalar adjustment in the sliding joint with
$$
     b=\epsilon B,\quad B(0)=B'(0)=0,\quad B(1)=1,\quad B'(1)=0,
                \qquad \max_{[0,1]}|B'|<1.59 .                              \tag{1}
$$
As there, $r''=-b^2r$, $r(0)=1,r'(0)=0$, with primes denoting the coordinate $t$ in that construction. We need
$$
                      \int_0^1 r r'\frac{B'}{2B}\,dt=0.                     \tag{2}
$$
The limit of the left side divided by $\epsilon^2$ is $\frac12\int B^2\log B$, for the endpoint normalization in (1).

For $m>1$ set $P_m(t)=\min(mt,1+m(1-t))$ with peak $u=(1+m)/2$. Direct integration gives
$$
              \int_0^1 P_m^2\log P_m\,dt
                        =\frac{2u^3(3\log u-1)+1}{9m}.
$$
This is negative at $m=1.58$ and positive at $m=1.588$. For example in $\log u=2\sum_{j\ge0} v^{2j+1}/(2j+1)$ with $v=(u-1)/(u+1)$, using $0\le j\le3$ and tail at most $2v^9/(9(1-v^2))$ suffices. Choose $m$ in this closed interval. For a sufficiently large fixed integer $l$ take the Bernstein polynomial of degree $l$ with coefficients
$$
          c_0=0,\qquad c_l=1,\qquad
                   c_i=P_m((i-1)/(l-2)),\quad 1\le i<l.
$$
Use this polynomial for $B$. Its derivative is bounded by $lm/(l-2)<1.59$, since the derivative coefficients are $l$ times the forward differences. It has the endpoint data (1). The approximation to $P_m$ is uniform as $l\to\infty$, by the common Lipschitz bound and the Bernstein mean deviation estimate, with an additional $O(1/l)$ from shifting the sample points. Thus for our fixed sufficiently large $l$ the strict opposite signs of $\int B^2\log B$ at the two parameters persist. Equation (2) follows for each sufficiently small $\epsilon>0$ by continuous variation of $m$.

The construction and uniform estimates of the sliding joint apply to this new choice. In detail, $B=t^2 V(t)$ where $V$ is strictly positive on $[0,1]$ including zero, since $c_2>0$. By compactness for our fixed degree, $f=-\log V$ is analytic with uniform bounds in a common complex neighborhood of the interval. Use $\ell=2$ and this $f$ throughout that proof. In its convergence estimates one can shrink the strip in $w=-\log t$ to $\Re w>-\delta,\ |\Im w|<\delta$ for a fixed small $\delta>0$. Then $t$ stays in the required neighborhood. Replace the distance weight by $\min(\delta,\delta+\Re w,\delta-|\Im w|)$. It increases toward zero along the integration segments. The exponential estimates and the Cauchy loss there remain valid with changed constants. No other property of the old $f$ was used except the endpoint data and (2).

For perspective the limiting slope threshold in this class is given by the root of $2u^3(3\log u-1)+1=0$ with $u>1$, namely the slope $2u-1$ between $1.58$ and $1.588$. Indeed for a nonnegative profile of slope bounded in absolute value by $m$ one must cross the values in $[0,1]$, contributing at most $\int_0^1 y^2\log y\,dy/m$ to the nonpositive part. This follows by integrating the derivative of an antiderivative along the path up to its first hit of $1$, and using $|B'|\le m$. The positive part is bounded pointwise by that of $P_m^2\log P_m$ since $B\le P_m$ and $y^2\log y$ is increasing above one. Both bounds are attained by $P_m$. This optimizes the limiting scalar adjustment with $B(1)=1$, without asserting an optimum among other geometries.

## 2. The small signed turn of one joint

Write $X(s,x)$ for the initial joint and $F_\alpha=X(s,x-\alpha)+\alpha e_2$. Its rigid terminal pose is $G_\alpha$ with rotational part $\operatorname{Rot}_{\widehat\Omega}(-\omega\alpha)$, where
$$
         \omega=\epsilon(1+O(\epsilon^2)),\qquad
                           \widehat\Omega=e_2+O(\epsilon).
$$
The unscaled terminal seam is at $s_1=1+O(\epsilon^2)$. On the transition we will use more precisely, with $y=x-\alpha$,
$$
       k(t,y)=\epsilon y B'(t)
                    +O\left(|\epsilon y|^3+\epsilon^2|\epsilon y|\right),\qquad
       |m|+|n|=O(\epsilon)                                                   \tag{3}
$$
uniformly for $|\epsilon y|$ small. Here $m$ now denotes the mixed shape entry. In the odd series of the sliding joint,
$$
       A=a y+O(\epsilon^2 |y|^3),\qquad
       C=O(\epsilon^2 |y| t^2),\qquad a=B'/(2B).
$$
Thus $AC=O(|\epsilon y|^2)$ and inserting in $k=2b A/(R^3(1+AC))$ gives (3) using $R=1+O(\epsilon^2)$. In particular the apparent $1/t$ in $a$ does not enter the stated error.

Fix a large integer $N$ and momentarily use unscaled coordinates. For a desired signed turn $\Delta$ with $|\Delta|\le\pi/N$, put
$$
                         \alpha=-\Delta/\omega .
$$
We will use $|x|\le C_* N$ for a fixed constant $C_*$, and $\epsilon=N^{-12}$. Then $|\epsilon y|=O(1/N)$, so in the observation window
$$
            k=\Delta B'(t)+O(N^{-3}),\qquad |m|+|n|=O(\epsilon).
                                                                            \tag{4}
$$
At $x=0,\ \Delta=0$ the meridian is exactly straight. Where $B'\ne0$ the first variation of $k$ in $\Delta$ at this station is nonzero by the original odd series. The curvature sign change can in particular be read at a single fixed $t$ in the rising part of the polynomial, uniformly in the allowed parameter range, for large $N$.

## 3. A rigid return to a plane and assembly

Set $d=1/N$. Continue the stationary helicoid a distance $d$ past its first seam. Make a rigid connector in the initial coordinates by prescribing, on $s_1\le s\le s_1+d$,
$$
       Y(s,x)=(s,x,0)+
              \zeta((s-s_1)/d)\big(X(s,x)-(s,x,0)\big),
$$
where the fixed smooth cutoff $\zeta$ equals one near zero and zero near one. At every pose use $G_\alpha Y$ on the connector. The first seam matches the transition to order two, and the other end is a planar collar of the correct unit speeds.

Here the observation window in **initial** coordinates is still $|x|\le C_*N$. The unshifted joint estimates give
$$
     \|X-(s,x,0)\|_{C^2}\le C\epsilon N
$$
on that connector. Indeed the first and second derivative bounds follow from (12) and the frame argument of the sliding joint with $|\epsilon x|\le C_*\epsilon N$, and the position bound follows by integrating in $s$ from the exact plate. Thus the cutoff costs at most $C\epsilon N^3$ in the unscaled $C^2$ norm. This estimate is applied before rigid motion. In particular the end conditions and the common metric on the connector are exact.

Take
$$
 L=1.62\pi,\qquad
       \sigma=\frac{L}{N(s_1+d)},\qquad
             W=1.2,\qquad l_0=(9.65-L)/2 .
$$
Scale each transition with its connector by $\sigma$ in all three dimensions and also scale both material coordinates by $\sigma$. Both initial and final coordinate derivatives in the planar collars are unit vectors after this scaling. The half-width $W$ needs $|x|\le W/\sigma\le C_*N$ as above. Use $N$ copies in series between two planar end rectangles of length $l_0$ each, on the fixed total material rectangle of length $9.65$ and width $2W$.

More explicitly, in the frame at the start of one copy, its endpoint is the planar embedding
$$
                       \sigma G_\alpha\big((s_1+d)e_1+x e_2\big).
$$
Use its value at $x=0$ as the origin of the next copy, and the rotational part of $G_\alpha$ as the next relative frame. The same rule continues onto the terminal plate. Thus all longitudinal seams have coincident positions, first derivatives and second derivatives, since the entries at the flat starts vanish to second order after removal of the planar jet. The initial plate is fixed. The metric on each copy and each rigid connector is independent of the pose, with no approximation in that statement.

For time $0\le u\le1$ take the same $\Delta=\Theta(u)/N$ in every copy, where
$$
                      \Theta(u)=(1-u)\pi/100-u\pi .
$$
The rotations in successive frames are powers of the same one, hence the end plate has exactly the asserted signed turn about $\widehat\Omega$. This assertion concerns the rotational part, allowing translation. All the maps depend continuously in $C^2$ on time. The transition areas divided by the area between the plates tend to one, since the metric coefficients after scaling are uniformly close to the Euclidean ones and the connector length fraction is $d/(s_1+d)$. Every transition has strict negative curvature throughout its interior for the fixed positive $\epsilon$. Every transition undergoes the stated change of the second form in the local material chart, unaffected by preceding rigid placements.

## 4. Whole rectangle estimates

Use the ordinary product model on the same material rectangle. Its planar profile has unit speed, straight ends of length $l_0$, and constant signed curvature on the middle interval $[0,L]$ giving tangent $\operatorname{Rot}_{e_2}(\Theta s/L)e_1$ at distance $s$ along that interval. Extend the profile by the width coordinate in direction $e_2$. The following two different estimates hold for the assembled surfaces $F$ as $N\to\infty$, uniformly in time.

* There is $C^1$ convergence to this product. Indeed the incoming frame of copy $j$ counted from zero is $\operatorname{Rot}_{\widehat\Omega}(j\Delta)$. It differs from the corresponding product frame by $O(\epsilon)$. On each transition, the unscaled frame changes from its incoming value by $O(1/N)$ by integration along $s$ in (4). The first derivatives of the placed connector satisfy the same bound by the cutoff estimate and $|\Delta|\le\pi/N$. The product frame also changes by at most $\pi/N$ over a copy. The first derivative estimate therefore holds everywhere with error $O(1/N)$, including the terminal plate, and positions follow by integration from the fixed initial plate.
* The second derivatives obey the uniform bound
$$
              \sup\|D^2 F\|\le \frac{1.59}{1.62}+o(1)<1 .                  \tag{5}
$$
Here it suffices to take the largest norm on pairs of equal unit coordinate directions, meaning $\sup_{|v|=1}|D^2F[v,v]|$. On a transition the unscaled coordinate entries are $-kN_{\rm unit}$ in the $ss$ position and $O(\epsilon)$ in the other positions by the frame equations, $R=1+O(\epsilon^2)$ and $p=O(\epsilon^2)$. The subscript distinguishes the surface normal from the number of copies. Divide by $\sigma$ and use (1),(4) and $|\Delta|\le\pi/N$. On each connector the bound is $C\epsilon N^3/\sigma=o(1)$. The plates contribute zero.

In particular no convergence of the second derivatives to those of the product is needed. The nonuniform profile of the turns inside each copy is accounted for in (5).

## 5. Reach and the two changes

The product profile turns in one direction through angle at most $\pi$ at each pose, and its curvature magnitude is at most $1/1.62$. It is simple, including the straight and half-turn poses. For a chord $D$ of the product starting at any label and a unit vector $v$ having nonpositive dot product with all feasible inward tangent directions there, the product satisfies
$$
                           2v\cdot D\le |D|^2/1.62 .                       \tag{6}
$$
This is precisely the planar chord and endpoint inequality of Section 5 of the [full-width bend](R940-a-full-width-saddle-bend-between-two-straight-flat-edges-with-exact-plate-poses-and-thirty-eight-percent-motion.md). Its proof uses the angle measure of the arclength curve minus $1.62$ times the angle differential, which is nonnegative also for the present piecewise constant curvature. The two plane normals and the extra tangent half-cone at an endpoint are both included. The zero-turn product is a convex rectangle and satisfies the inequality directly.

For clarity these strict margins pass to the entire constructed motion. For large $N$ the surfaces are embedded by the uniform $C^1$ convergence, compactness in time and a uniform lower bound on chord ratios for short material segments from (5). If reach below one occurred along a sequence, take two nearest labels and a subsequence of times, labels and unit directions toward the centers. For distinct limiting labels the first-order tangent inequalities pass to the limit on the fixed rectangle, and the equal distances would give $2v\cdot D\ge |D|^2$, contradicting (6). For coincident limiting labels use Taylor's formula on the straight material segment. The contribution of the first derivative is nonpositive by the nearest-point condition, and the chord norm divided by label distance tends to one. By (5) the limiting upper bound on $2v\cdot D/|D|^2$ is strictly below one, again a contradiction. This proves the reach assertion even at corners.

The product at initial time has diameter at most $\sqrt{9.65^2+2.4^2}<9.95$. The central marks on the two outside ends have initial chord at least $9.65\cos(\pi/200)>9.648$ by projection on the middle tangent. At the final half turn their chord is exactly $2L/\pi=3.24$, since the end plates cancel. Half the chord change exceeds $3.204$ independently of rigid alignment. Also the final product has diameter at most
$$
                \sqrt{4.825^2+3.24^2+2.4^2}<6.29 ,
$$
using symmetry and monotonicity in the two axial directions of its planar semicircle with straight extensions. Half the diameter change therefore exceeds $1.679$. By the uniform position estimates, for all sufficiently large fixed $N$ the claimed strict diameter and displacement bounds follow. Increasing $N$ here proves the existence of acceptable **fixed** strips. Each such strip already has zero common-metric error at every time. There is no limit argument that assigns the product's metric to any of them.
