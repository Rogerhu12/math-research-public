# Shooting at an order-one waist coefficient through a smooth change of type

**Numerical evidence.** The [script](../scripts/r940_shoot_an_order_one_planar_waist_through_a_cubic_change_of_type_and_a_whole_pole.js) investigates a large input in the angular motion approach. It is standalone JavaScript for Node with no dependencies. By default it fits three coupled truncations and then keeps the last waist and metric parameters fixed for a finer evaluation. The option `--parameters` prints all fitted coefficients for reproduction; `--two` omits the last fit for a faster comparison.

A target for enlargement is a nonround planar waist with a large difference between its two axial half widths. At the input below their difference is approximately $.399442$, about $.12035$ of the sampled diameter. The largest sampled absolute principal curvature is $2.56145$ and the inverse curvature scale relative to the diameter is about $.11763$. The two-sided sampled normal comparison does not further lower it. This is a finite-resolution candidate with angular motion, below the target amplitude. No proof of existence at this amplitude, global reach certificate, or nonconstant-image deformation of this particular case follows from the computation.

## Data and equations

Use the variables of the [transport calculation](../results/R940-a-nonlinear-solution-from-the-flat-cone-through-the-parabolic-ramp-and-the-entire-ellipsoidal-pole.md) and the [pole integral equations](../results/R940-an-exact-nonlinear-boundary-map-on-the-entire-ellipsoidal-cap-with-all-even-frequencies.md). The reference radius is $R=1/f$, longitudinal parameter $x$ starts at the waist, $f''=B f$, $f(0)=1$, $f'(0)=0$. The reference metric is
$$
                 g=A^2 f^{-4}dx^2+f^{-2}d\theta^2,
                      \qquad A^2=1+(f')^2 .
$$
With $b=1$, $q=2$, $d=.01$, put $B=-b^2$ until $x_-=\beta/b-d/2$ and $B=q^2$ after $x_+=x_-+d$. Across the intervening interval use
$$
        B=-b^2+(q^2+b^2)t^2(3-2t),\qquad t=(x-x_-)/d.
$$
The transition center $\beta/b$ is fitted. There is no jump in $B$ or its first derivative. The subscript $+$ of $x_+$ denotes the start of the final constant-coefficient interval. The actual sign crossing is inside the transition.

At the waist take $\eta$ to be the outward planar normal angle, with a radius of curvature
$$
       W(0,\eta)=1+\sum_{k=1}^n c_k\cos(2k\eta),\qquad c_1=-.60.
$$
Thus $\theta(0,\eta)=\eta+\sum c_k\sin(2k\eta)/(2k)$. The axial half widths are
$$
      a_1=1+\sum_{k=1}^n c_k/(1-4k^2),\qquad
      a_2=1+\sum_{k=1}^n(-1)^k c_k/(1-4k^2),
$$
by integration of $W(-\sin\eta,\cos\eta)$. The material angles on the two axes are exactly $0,\pi/2$. Therefore a genuine quarter-turn solution with these data would have marked displacement at least $|a_1-a_2|$ by the two opposite markers and the triangle inequality, allowing any rigid alignment.

Start the transport equations (1) of the transport calculation at the waist with $H=1,\ V=0$ and the above $W,\theta$, hence $\theta_\eta=HW$. Evolve through $x_+$ with $\theta_x=-V$. The script uses cosine and sine collocation at $\eta_i=i\pi/(2N)$ and classical fourth-order Runge–Kutta. For the profile use $f=\cos(bx)$ through $x_-$ and run the scalar profile equation on half steps of the transition grid. The shape entries in the meridian and angular orthonormal frame are
$$
              k=\frac{f^3}{A^3}\left(BW+\frac{V^2}W\right),
                \quad m=\frac{V f^2}{A^2W},\quad n_{\rm ang}=\frac f{AW}.
$$
On the joining circle compute the coefficients in **material** angle of $u=(1/W-1)/A^2,\ v/q=V/(qA^2W)$ by the trapezoidal rule with weight $HW$. Use the negative coefficients of $u+iv/q$ as data for the polar integral equations. The mean is checked separately. The final profile has
$$
 f=\alpha/y+\beta_1 y,\quad y=e^{-q(x-x_+)},\qquad
 \alpha=(f(x_+)+f'(x_+)/q)/2,\quad\beta_1=f(x_+)-\alpha.
$$

For the polar iterations, integrate each forcing on uniform $y$ panels using the cubic through four adjacent nodes, keeping the mode's integrating factor exact on the panel. For example the forward moments for degree $j$ of a polynomial in $i-M y$ on panel $[(i-1)/M,i/M]$ are
$$
     I_j=\int_{i-1}^{i}(s/i)^p(i-s)^j\,\frac{ds}s,\qquad p=2k+2.
$$
With $a=((i-1)/i)^p$ they obey $I_0=(1-a)/p$ and $I_j=(ji I_{j-1}-a)/(p+j)$. The backward moments use $(i/s)^p(s-i)^j$, $i\le s\le i+1$, $p=2k-2$. Their denominator is $p-j$; when it vanishes use the elementary logarithmic integral. At $i=0$ the second-mode forcing vanishes at zero, so only the positive powers contribute, with weights $1/j$. The pole mean is set by the regular limiting equation as in the disk proof. The nonlinear quotient is evaluated with $2n+2$ angular subintervals on the quadrant, retaining $n$ nonconstant cosine and sine modes.

The $n$ positive returned coefficients are matched by varying $c_2,\ldots,c_n,\beta$. The initial guess has only the prescribed $c_1$, with $\beta=\tfrac12\arctan(q/b)$ from the sharp-step linear resonance. The Jacobian is taken by forward differences and Newton steps shortened when necessary. The next truncation starts from zero-padding the previous fit.

## Geometric check independent of the matching quadratures

The script integrates the positions and the meridian, angular, normal frame $(T,E,N_0)$ from the initial plane curve. On the transported trajectories the equations reduce to
$$
 \begin{aligned}
   X_x &= A f^{-2}T-(V/f) E,\\
   T_x &= (V f'/A) E-(B W f/A^2)N_0,\\
   E_x &=-(V f'/A)T,\qquad
   (N_0)_x=(B W f/A^2)T .
 \end{aligned}
$$
Indeed the normal component of $E_x$ cancels by $V/(W A^2)=v$. At the joining circle switch to the fixed material angle there. On the polar side integrate
$$
    X_s=T,\quad T_s=-k N_0,\quad E_s=-m N_0,\quad
                          (N_0)_s=kT+mE
$$
with $ds/(-dy)=\sqrt{y^2 A^2}/(q(\alpha+\beta_1 y^2)^2)$. The frame uses fourth-order Lobatto panels. The endpoint defect compares the three position entries and all nine frame entries to the common pole $(0,0,z)$ with $z$ from the first endpoint, and the expected frame
$$
   (-\cos\theta,-\sin\theta,0),\quad
   (-\sin\theta,\cos\theta,0),\qquad(0,0,1).
$$
Thus agreement of the shooting coefficients alone does not force agreement of the measured endpoint data by construction.

The following were the observed results in JavaScript double precision. The first three rows refit the higher coefficients and $\beta$ with fixed leading amplitude. The last row **freezes** the previous fit, padding with zeros. The joining error is the maximum discrepancy of the two fields $u,v/q$ in samples of the joining circle, including their means and the effects of all harmonics seen by those samples. The positive-mode residual is the maximum of the retained coefficient residuals. The last column is the maximum endpoint component error just described.

| $n$ | $N$ | Polar panels $M$ | $\beta$ | Positive modes | Joining error | Endpoint error |
|---:|---:|---:|---:|---:|---:|---:|
| 12 | 32 | 40 | .5540984542174 | $2.71\,10^{-13}$ | $2.38\,10^{-5}$ | $2.26\,10^{-6}$ |
| 20 | 56 | 60 | .5540984524682 | $9.95\,10^{-16}$ | $4.47\,10^{-8}$ | $1.93\,10^{-7}$ |
| 28 | 80 | 90 | .5540984538729 | $2.69\,10^{-15}$ | $1.34\,10^{-9}$ | $3.71\,10^{-8}$ |
| 40 | 124 | 160 | fixed | $4.69\,10^{-10}$ | $9.14\,10^{-10}$ | $3.51\,10^{-9}$ |

For the 28-mode fit the observed minima were $W=.390404468$, $H=.849085678$ on the transported part, and angular normal curvature $.455503016$ over the polar samples. The endpoint height was $1.60437665$. The sampled diameter uses central opposition by the two reflections and is twice the maximum sampled distance from the origin. This gave $3.3189533$ at the 28-mode fit and $3.3191498$ at the finer frozen check. The axial half-width difference was $.3994416424$ at both.

In addition to sampling both principal curvatures, the first three runs take an octant subsample and check the two normal directions against all eight coordinate sign choices of every sample. With a current upper estimate $R_0$ of the limiting radius, the code uses the nearest sign choice to each center $X\pm R_0N_0$ by taking absolute coordinates. If this flags a violation it tests the eight reflected points $Y$ explicitly using
$$
                        \frac{|X-Y|^2}{2|(X-Y)\cdot N_0|}.
$$
The distance-squared tolerance and the cutoff for coincident pairs are $10^{-12}$. In the 28-mode fit this used 5428 points before reflection and retained $.390404468$ from the curvature sample. The frozen 40-mode check omits this quadratic comparison. This is a sampled diagnostic; neither its resolution nor the pointwise position defects certify a normal tube.

## Remaining limitations

The held inputs have a finite angular truncation. In particular the one finer evaluation only checks how well those fixed inputs transfer to a different discretization. It cannot imply convergence to an exact immersion. The numerical errors above are errors of the shooting and frame checks, **not** full metric-error bounds. There is no verified transfer of the small-amplitude closed-sphere existence or nonconstant-image arguments to this profile or this amplitude. Even a true solution with pure intrinsic angular translation would have constant unmarked image. The measurement indicates that simply raising one low waist mode is already costly in maximum curvature, and motivates profile changes that can generate several large waist harmonics simultaneously.
