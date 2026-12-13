# Seven critical transverse chords admit one length each and simultaneous midpoint-direction witnesses through the entire motion

**Proved, including continuous opening time and a continuous range of directions.** On the [longer-lead four-strip motion](R940-longer-flat-leads-on-the-two-pole-meridians-close-four-diagonal-strips-past-a-direction-reversal.md) set $r=.944$. For each of the seven material pairs below, there is a single candidate intrinsic length $2rh$, independent of opening time. It exceeds every actual chord and meets the midpoint inequalities (1) below at **every** opening time. At any one time the same orthogonal unit vectors $V,U$ work for all inclinations $-.12\le b\le.12$ in radians. This tests endpoint normal information jointly with the chord. The estimate includes the integrated contribution of both tangent-frame components on each half of the putative shortest geodesic.

The table uses bend number and fractional position from the beginning of the diagonal half-strip. The axial meridian point is on its own positive $x$ arm, in the **lower** half of the middle turn. The fractional position there starts at the central plane and goes down to the straight segment.

| Bend | Fraction on bend | Fraction on turn | Candidate $h$ within $.000003$ |
| --- | ---: | ---: | ---: |
| 4 | 1 | $13/24$ | .800987 |
| 4 | $19/20$ | $3/5$ | .785636 |
| 4 | $5/6$ | $5/8$ | .760753 |
| 5 | $1/4$ | $1/2$ | .847436 |
| 5 | $1/2$ | $3/8$ | .903950 |
| 5 | $3/10$ | $17/40$ | .864819 |
| 2 | 1 | $13/20$ | .532574 |

By symmetry the images of the same pairs under all eight symmetries pass as well. Strict margins permit small material neighborhoods of these pairs. The lengths here are witnesses for a necessary comparison. They need not be realized by one complete surface, and the claim is limited to these neighborhoods and this set of directions.

## Midpoint comparison

Scale lengths by $r$. Let $v$ be the vector chord from the bend to the meridian in these units, and $N_1,N_2$ the two inward normals. If a shortest geodesic of length $2h$ exists on a surface with absolute curvatures at most one, take $V$ its directed midpoint tangent and $U$ its midpoint normal. Then $N_i\cdot U\ge\cos h$. For the unit vector
$$
                          D=V\cos b-U\sin b
$$
consider the two angle paths $\theta$ on $[0,h]$ running from $-b$ to $a_i=\arcsin(D\cdot N_i)$, with speed at most one. Use
$$
  J(\theta)=\int_0^h\left[\sin^2\theta(s)
                +\left(\int_0^s|\sin\theta(t)|\,dt\right)^2\right]ds .
$$
Writing $J_i^*$ for the supremum of $J$ among these paths, a necessary comparison is
$$
          2h(1+\cos^2 b)-J_1^*-J_2^*-2\cos b\, D\cdot v\le0.               \tag{1}
$$

Indeed along the geodesic use its directed tangent $T$, the perpendicular unit tangent $B=N\times T$, and the normal $N$. The angle $\theta=\arcsin(D\cdot N)$ is one-Lipschitz by the normal speed bound. On either half, with parameter starting at the middle, the derivative of $(D\cdot T,D\cdot B)$ has norm at most $|\sin\theta|$ by the geodesic frame equations. Its initial value is $(\cos b,0)$. Hence
$$
 2\cos b\,(D\cdot T-\cos b)
   =\sin^2 b-\sin^2\theta
     -\big((D\cdot T-\cos b)^2+(D\cdot B)^2\big)
   \ \ge\ \sin^2 b-\sin^2\theta-
                    \left(\int_0^s|\sin\theta|\right)^2 .
$$
Integration on both halves gives (1). We will use a single-turn angle path on each half, so the same result holds when $J_i^*$ in the test is restricted to the larger of the two values from the piecewise-linear upper and lower envelopes joining the two endpoints. For the verification we need only a lower bound on those values.

## An elementary lower bound that can be interpolated without a sign singularity

Fix a choice $\sigma=\pm1$ for each half and put
$$
  p=-\sigma b,\quad q=\sigma\arcsin(D\cdot N_i),\quad m=(p+q+h)/2,\quad
  t=\max(p,0) .
$$
Use the path from $p$ up to $m$ and back to $q$, with slopes $1,-1$, and multiply its angles by $\sigma$. In the calculation $m>0$, $|p-q|<h$. Set $A=\cos p$,
$$
 D_0=\begin{cases}A&p\ge0,\\2-A&p<0,\end{cases}
 \qquad W=D_0-2\cos m .
$$
A lower bound on the value of $J$ on that path is
$$
 \begin{aligned}
 J_0={}&{\bf1}_{p<0}\{-p(1+A^2)+2A\sin p\}\\
       &+(1+D_0^2)(m-t)-2D_0(\sin m-\sin t)\\
       &+(1+W^2)(m-q)+2W(\sin m-\sin q).
 \end{aligned}                                                           \tag{2}
$$
On the increasing part the accumulated absolute-sine integral once above zero is $D_0-\cos\theta$ in the sign-adjusted angle. On the descending part continue it with the signed sine, getting $W+\cos\theta$. If the angle goes below zero on that final part, the absolute value of the resulting integral is still at most the original integral of the absolute sine. Squaring and integrating gives (2). The expression is smooth through $q=0$ at fixed $p$. This permits the choice of **one sign on a whole cell**, even if the actual endpoint projection changes sign.

## Controlling the actual continuous solution by 604 trial times

Run [the paired test](../scripts/r940_test_the_seven_transverse_contacts_against_the_continuum_of_midpoint_directions.js) with Node and no arguments alongside the longer-lead script. The true motion is still the one defined by its $12288$-interval contraction, with the same guides. The following estimates reduce the number of trial times at which chord and normal vectors are needed, with rigorous errors. Use $\beta$ for opening angle and $b$ for test inclination.

Write $z_*= \ell/9$ for the material segment length. On a single fine interval of opening-angle length $h_0=1.37/12288$ let
$$
 S_i=h_0+\sum_{j\le i} h_j|\Delta k_j|,\qquad
 J_\beta=6+\pi/\sin\beta_{\rm left},
$$
where $h_j$ is the projected segment length of the closure proof and $\Delta k_j$ the difference of the two trial controls. The residual of the interpolated trial is at most
$$
 H=\max(E_{\rm left},E_{\rm right})+
        (J_\beta h_0^2+\max(S_9^2,z_*\textstyle\sum_i S_i^2))/8+10^{-10}.
$$
This uses the same second derivative bounds as in the contraction proof, applied separately to each segment. The initial position costs $J_\beta$ since the second derivative in the square root defining the meridian height is bounded by $2/\sin\beta$. The actual correction to each curvature is at most $H/.8$ times the corresponding maximum right-inverse row sum on that interval, since the actual contraction constant is below $.117$.

On a block of consecutive fine intervals compare each true curvature with linear interpolation of the two **outer trials**. Let $d_i$ bound this error by taking the maximum over the fine intervals of the discrepancy of the two linear interpolants at the fine endpoints plus the just-proved correction. With block length $b_0$ in opening angle, put
$$
 s_i=b_0+\sum_{j\le i} h_j|\Delta_{\rm block} k_j|,\qquad
 e_i=\sum_{j\le i}h_j d_j .
$$
For bend positions up to and including bend six, the error of the **unscaled relative chord** from interpolation of the two outer trial chords is at most
$$
       (J_\beta b_0^2+z_*\textstyle\sum_{i\le6}s_i^2)/8
                             + z_*\sum_{i\le6}e_i .                       \tag{3}
$$
The contribution $J_\beta$ remains valid for the relative chord. The common horizontal first-turn displacement cancels, and the vertical quadrature in the difference uses just a subinterval of the full quadrant. The rotational part of (3) follows by integration of the unit tangent bounds on successive segments. The two corresponding normal errors are bounded by $s_6^2/8+e_6$ and $(1+2/\sin\beta_{\rm left})b_0^2/8$.

The script bisects blocks using these bounds. Its $603$ resulting blocks have $s_6<.012$, position error below $.000130$ and the respective normal errors below $.000059$ and $.000068$. The starting $604$ trials here include both outer endpoints of the whole time range. Between a pair of outer trials the two normal changes are bounded by $.0121$ and $.0037$, using $s_6$ and $b_0\le32h_0$ respectively. After scaling by $r$, including panel quadrature and arithmetic, use
$$
  \epsilon_v=.00014,\quad \epsilon_{N_1}=.000060,\qquad
                       \epsilon_{N_2}=.000069
$$
for the vector errors. The added vertical integral at a fixed turn fraction uses $1024$ midpoint panels over at most $5\pi/16$ for all the listed pairs except the last, which uses $.65\pi/2$. The same variation estimate as before bounds its error below $.00000026$. All geometric evaluation errors at the bend remain within the earlier budgets. The extra $10^{-10}$ in $H$ and final outward margins absorb arithmetic in the sums, which use at most nine terms with inputs bounded by $10$ in the curvature and angular data. The row sums and residual errors use the original anchor bounds.

For each pair take $h$ to be half the maximum scaled chord length at these trial times plus $.0002$. This defines one constant even as the material moves. By convexity of the norm and the position budget it gives a strict upper bound on half every actual scaled chord.

## Simultaneous test on an opening-time block and an inclination cell

For each pair and each time block the script supplies trial vectors $V,U$ by the small search in $\texttt{opt}$. They remain fixed throughout the block. Both squared norms and their scalar product are tested to within $10^{-11}$ of the orthonormal conditions. Normalize $V$, project $U$ perpendicular to it and normalize again, changing each vector by less than $10^{-9}$. The search itself needs no optimality assumption.

Subdivide $[-.12,.12]$ into 48 equal inclination intervals. For each time and inclination cell the script takes the **same pair of envelope signs** at all four corners, choosing whichever of the four choices minimizes the largest left side of (1) there with $J_0$ from (2). The worst of these corner upper bounds on each row of the table is strictly below the corresponding entry of
$$
  (-.00236,\ -.00936,\ -.00664,\ -.00587,\ -.00625,\ -.00495,\ -.00770).
$$
The least corner value of $U\cdot N_i-\cos h$ exceeds $.0735$, the largest absolute value of $D\cdot N_i$ is below $.422$, the smallest $h-|a_i|-|b|$ exceeds $.015$, and the maximum of $(h+|a_i|+|b|)/2$ is below $.730$. These bounds already allow $10^{-6}$ arithmetic slack. Indeed the only additional nonpolynomial evaluation beyond the earlier scripts is the inverse sine. On the checked interval the script verifies sine residual below $10^{-10}$ and absolute returned angle below $.66$, giving error below $2\cdot10^{-10}$ by the mean value theorem. All terms of (2) involve bounded elementary products with factors below $4$. The earlier trigonometric bounds and this inverse sine bound give error below $10^{-7}$ per expression, also allowing for the final orthonormalization. Geometric vector errors of the trials are accounted for separately as above.

By convexity of the scalar projection ranges and the normal errors, $U\cdot N_i>\cos h$ persists. At fixed $b$, interpolation of each projection from the two trial times costs only the indicated normal error. A change from a nearest inclination endpoint costs at most $.0025$ more. Thus throughout the cells $|D\cdot N_i|<.43$, $|q|<.45$, and $h>|q|+|p|$ even for the less favorable envelope sign. In particular both paths used in (2) exist with positive maxima. Also $m$, $m-p$ and $m-q$ are all below $.75$ by the corner bounds. These bounds hold along the dummy scalar interpolation of each projection as well.

Here are details of the error estimate between the four corners.

1. At fixed inclination, (2) as a function of $x=D\cdot N_i$ has first derivative of magnitude below $2$ and second derivative of magnitude below $10$. For example, put $I=W(m-q)+\sin m-\sin q$. Differentiation before the inverse sine gives
$$
     (J_0)_q=2W(\cos m-\cos q)+2\sin m\, I,\qquad
     I_q=(m-q)\sin m+(\cos m-W)/2-\cos q .
$$
Here $W_q=\sin m$, $-1.01<W<-.45$, $|I|<.50$, $|I_q|<1$, and $|\cos m-\cos q|<.27$. Substitution and $\cos q>.90$ give the stated bounds. The linear-chord term is affine at fixed inclination. Hence the time-interpolation error in the left side of (1) is at most
$$
 2\epsilon_v+2(\epsilon_{N_1}+\epsilon_{N_2})
            +10(.0121^2+.0037^2)/8 <.00074 .
$$

2. At either trial time the second derivative of the tested expression with respect to $b$ has magnitude below $200$. To see this, $|q'|\le1$ and $q''=-\tan q\,(1-(q')^2)$ for exact unit frames, since $D$ runs on a great circle. The evaluated trials can equivalently be normalized first within the arithmetic slack. Thus $|q''|<.51$, $|m'|\le1$, $|m''|<.26$. For an integral with limits $l,u$ and integrand $1+P^2\pm 2P\cos\theta$, where $P$ depends on $b$ and $|P|<1.01$, the second derivative has absolute bound
$$
 \begin{split}
  &4.05(|u''|+|l''|)+2.02(|u'|^2+|l'|^2)
     +8.04|P'|(|u'|+|l'|)\\
  &\hspace{22mm} +(u-l)(2|P'|^2+4.02|P''|).
 \end{split}
$$
This is the twice differentiated integral with its moving endpoint terms. Apply it to the pieces of (2). The initial pieces have $|P'|\le .12$, $|P''|\le1$, and the last one has $P=W$, $|P'|<1.5$, $|P''|<3.5$. Each interval has length below $.75$. These estimates give less than $75$ per $J_0$. The two other terms in (1) together contribute less than $13$, since $|v|<2$ and $h<1$. The point $b=0$ is a grid point, so the sign split at $p=0$ is harmless. Thus inclination interpolation costs at most $200(.005)^2/8=.000625$.

Combining these two errors with the corner results leaves strict slack throughout. The bounds persist on passing to the small fixed cutoffs and their corrected controls, since the motion of the positions and normals tends uniformly to zero as the cutoff widths tend to zero. At segment junctions the limiting positions and tangent frames are continuous. For the resulting fixed surface small neighborhoods in both material variables preserve these strict comparisons as well.

This establishes simultaneous all-time tests at the stated contacts. There is no construction here of a shortest geodesic with the proposed length, or of the missing metric between the strips.
