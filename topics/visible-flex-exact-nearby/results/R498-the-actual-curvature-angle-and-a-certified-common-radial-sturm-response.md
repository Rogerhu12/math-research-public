# R498. The curvature angle of the actual scalar and the common radial Sturm response at its two turning circles

For a threefold scalar in the fixed-type region, the signed principal energy has an angular coordinate in which the two real wave speeds differ by the same amount on the whole circle. The identity holds at nonzero scalar residual. Initializing this coordinate at a turn yields one radial comparison equation for every incoming angular label. On the phase-corrected R487 metric we give two-sided interval bounds on its positive response, a degree-15 polynomial on each of six successive intervals of its spectral parameter, and a bound for cross-mode first moments valid for the full radial curvature profile. The continuous approximations cover normalized frequency $1024\le |n|/q_0\le8192$. The lower and upper cap comparisons for the **complete** operator are supplied independently by [R495](R495-all-frequency-robin-bounds-for-the-two-positive-polar-caps.md).

## The scalar and its angular curvature

Let $g=w^2(d\tau^2+d\theta^2)$ be a rotational metric, $u=w_\tau/w$, $k=w^2K$. On a band carrying a real scalar $v$ write
$$
 W=2v-|\nabla v|_g^2,\qquad B=\nabla^2_gv-g,\qquad F=\det_gB-KW .
$$
Suppose $W>0$ and $B_{22}<0$ in the orthonormal frame $e_1=w^{-1}\partial_\tau$, $e_2=w^{-1}\partial_\theta$. Put
$$
 (S,P,Q)=-\frac{w}{\sqrt W}(B_{11},B_{12},B_{22}),\qquad
 R=uS-\frac{wFv_\tau}{W^{3/2}} .
$$
In particular $Q>0$. These are quantities of the stated scalar even when it has positive residual. The determinant identity is $SQ-P^2=k+w^2F/W$.

## Codazzi identities with their residual

The tensor $\mathrm{II}=-B/\sqrt W$ satisfies
$$
 \nabla_i\mathrm{II}_{jk}-\nabla_j\mathrm{II}_{ik}
 =-\frac{F}{W^{3/2}}(g_{jk}v_i-g_{ik}v_j). \tag{1}
$$
Indeed $W_i=-2B_i{}^l v_l$, the covariant commutator of the Hessian is $K(g_{ik}v_j-g_{jk}v_i)$, and the two-dimensional determinant identity is
$B_{jk}B_{il}-B_{ik}B_{jl}=\det_gB(g_{jk}g_{il}-g_{ik}g_{jl})$. Combining these three terms gives (1). In conformal coordinates $\mathrm{II}_{\tau\tau}=wS$, $\mathrm{II}_{\tau\theta}=wP$ and $\mathrm{II}_{\theta\theta}=wQ$. The two independent components of (1) give
$$
 Q_\tau-P_\theta=R,\qquad P_\tau-S_\theta=-uP+\frac{wFv_\theta}{W^{3/2}} . \tag{2}
$$
The formulas hold classically for a $C^3$ scalar and on each smooth piece of a $C^2$ trial with continuous $P,Q$. The first line of (2) then holds in distributions across radial seams.

The common drift is $c_0=-P/Q$. Where $k\le0$, the two principal speeds of [the fixed-type scalar operator](../results/R476-a-globally-self-adjoint-centered-potential-jacobi-operator-with-fixed-turning-circles.md) on the region with cutoff one are $c_\pm=-(P\pm\sqrt{-k})/Q$. For a flow with any of these speeds, let $J=\partial_\alpha\theta$ be its angular Jacobian in an increasing initial label. Since $Q c_\pm=-P\mp\sqrt{-k}$ and $k$ is radial, one has exactly
$$
 \frac{d}{d\tau}(QJ) = R J. \tag{3}
$$
Moreover, $W_\tau=2\sqrt W(Sv_\tau+Pv_\theta)/w$ and $W_\theta=2\sqrt W(Pv_\tau+Qv_\theta)/w$. In particular on a common-drift trajectory,
$$
  (\partial_\tau+c_0\partial_\theta)W
  =\frac{2\sqrt W}{wQ}\left(k+\frac{w^2F}{W}\right)v_\tau . \tag{4}
$$
Equations (3) and (4) use only second derivatives of the trial and the value of the radial curvature. Their right sides have no third angular derivatives or radial curvature derivatives.

## One curvature angle on the whole material band

Let $q(\tau)=\langle Q(\tau,\cdot)\rangle>0$, with normalized angular average, and define the lift
$$
 \xi(\tau,\theta)=\frac{1}{q(\tau)}\int_0^\theta Q(\tau,\vartheta)\,d\vartheta .
$$
It has degree one and inherits the threefold reflection symmetry. Assume the zero meridian is a reflecting axis, so $P(\tau,0)=0$. Then $q'=\langle R\rangle$, and for $\theta$ corresponding to $\xi$ set
$$
 \beta(\tau,\xi)=\frac{\int_0^\theta R(\tau,\vartheta)\,d\vartheta-\xi q'}{q},
 \qquad \partial_\xi\beta=\frac{R}{Q}-\frac{q'}q . \tag{5}
$$
By (2), $\partial_\tau\xi+c_0\partial_\theta\xi=\beta$. The two real characteristic speeds in the new material circle are consequently
$$
 \frac{d\xi_\pm}{d\tau}=\beta(\tau,\xi_\pm)\mp\frac{\sqrt{-k(\tau)}}{q(\tau)}. \tag{6}
$$
Their separation is independent of $\xi$. The common advection $\beta$ retains the angular geometry. A continuous box for the scalar's second jet suffices for an upper Lipschitz bound in (6) by (5). Larger aperture variables or other prescribed angular labels require their actual endpoint change of variables.

On any part where the R476 correction has cutoff one, the signed principal energy with positive $\tau\tau$ coefficient takes the exact form
$$
 \int \frac{q}{wW}\left(
 |z_\tau+\beta z_\xi|^2+\frac{k}{q^2}|z_\xi|^2\right)d\tau\,d\xi . \tag{7}
$$
The original zeroth-order density changes by $d\theta=(q/Q)d\xi$. Indeed in the fixed material angle the first coefficient is $a=Q/(wW)$, the drift is $c_0$ and the residual transverse coefficient is $k/(wWQ)$. The Jacobian and $\xi_\theta=Q/q$ give (7). Near a pole where the correction varies, the transverse determinant has the additional $(1-\chi)F$ term specified by R476.

Alternatively initialize the label $\phi$ only on a particular turning circle by $\phi_\theta=Q_0/q_0$, $q_0=\langle Q_0\rangle$, and transport it with the common drift. In this angle the two positive coefficients have the form $a=QJ/(wW)$, $k d=k/(QJwW)$; in particular $d_0/a_0=q_0^{-2}$ everywhere on the turn. Let $H(\tau,\phi)=\int R/Q\,d\tau$ along that ray, starting from the turn. Then
$$
 \frac{a}{a_0}=\frac{w_0W_0}{wW}\exp H,\qquad
 \frac{d}{d_0}=\frac{w_0W_0}{wW}\exp(-H). \tag{8}
$$
Conjugating by the positive entrance multiplier $\sqrt{a_0}$ normalizes the entrance radial coefficient to one. The radial principal reference reaching into the positive collar is the single family $Y''=(n^2 k/q_0^2)Y$ with the full actual $k(\tau)$ shared across all entrance angles. The factors in (8), the derivative of the entrance multiplier, the zero-order term and the outer polar response must still be retained. The interface with the conjugated negative return must use the full angular diffeomorphism and half-density conversion to the prescribed wave variables.

The [whole-cap complementary estimate](../results/R495-all-frequency-robin-bounds-for-the-two-positive-polar-caps.md) applies in the transported angle. The complete positive and negative scattering matrices still require separate estimates.

## The physical radial reference and its entrance variation

Use the common-drift label initialized at the selected turning circle as in (8). Write $t\ge0$ for conformal distance from that circle into its positive region, and let $\varepsilon=dt/d\tau$, equal to $-1$ on the south and $+1$ on the north. The normalized radial and transverse coefficients $a/a_0$, $d/d_0$ have first $t$ derivatives $\varepsilon(g_0+h_0)$ and $\varepsilon(g_0-h_0)$ respectively, with
$$
 g_0=-u_0-(D_{c_0}W)_0/W_0,\qquad h_0=R_0/Q_0 .
$$
At zero residual, (4) and $SQ-P^2=k$ give the particularly simple values $g_0=-u_0$, $h_0=u_0(P_0/Q_0)^2$. At a prescribed trial the residual terms in (2) and (4) are part of these coefficients.

For $L=1/16$ put $\kappa(t)=k(\tau_{\rm turn}+\varepsilon t)$ and let
$$
 f_\nu''=\nu^2\kappa(t) f_\nu,\quad f_\nu(0)=1,\quad f_\nu(L)=0 .
$$
Here $\nu=|n|/q_0$, $n=3j$ for threefold material harmonics and $q_0=\langle Q(\tau_{\rm turn},\cdot)\rangle$. The following cancellation does not assume a linear turning-point approximation. For any $\mu,\nu>0$ set
$$
 A_{\mu\nu}=\int_0^L t f_\mu'f_\nu'\,dt,\quad
 C_{\mu\nu}=\int_0^L t\kappa f_\mu f_\nu\,dt,\quad
 B_{\mu\nu}=\mu\nu C_{\mu\nu}.
$$
Multiply each differential equation by $t$ times the other solution, integrate by parts and average. The far traces vanish, and $-\frac12\int(f_\mu f_\nu)'=1/2$. Hence
$$
 A_{\mu\nu}+B_{\mu\nu}=\tfrac12-\tfrac12(\mu-\nu)^2C_{\mu\nu},\qquad
 0\le \tfrac12-A_{\mu\nu}-B_{\mu\nu}\le\frac{(\mu-\nu)^2}{4\mu\nu}.
$$
Indeed $A_{\nu\nu}+B_{\nu\nu}=1/2$ and $A_{\nu\nu}\ge0$, so weighted Cauchy–Schwarz bounds $0\le C_{\mu\nu}\le(2\mu\nu)^{-1}$. The positive-frequency cross term uses $\mu\nu>0$; an opposite-sign Fourier pair in the full angular form has the corresponding signed tangential factor. In particular the common radial linearization is fully specified before adding the angular multipliers.

## Numerical intervals for one specified metric

Use the binary64 controls $\eta=4.061398403453756\,10^{-6}$, $\lambda_m=6.581255954053919\,10^{-7}$ of [the 96-mode phase-corrected scalar](R494-complete-geometry-transfer-to-the-final-phase-corrected-threefold-scalar.md). In the metric's bridge clock $T$ the directed signs of the curvature at the two endpoints of each of
$$
 [.03965089853288,.03965089853292],\qquad
 [1.59915301476523,1.59915301476527]
$$
are opposite. The signed slopes do not vanish there, and R487 gives uniqueness. Its log-radius phase-control column vanishes identically on both outward intervals of length $1/16$. The amplitude column and the southern smooth repair are included. Denote by $D_N(\nu^2)$ and $D_D(\nu^2)$ the values $-f'(0)$ for zero Neumann and zero Dirichlet data at $L$, in that order. The variational characterization bounds the response for **any nonnegative far Robin form of the radial problem** by these two numbers. The table gives a closed interval containing both.

| $\nu$ | South | North |
| ---: | ---: | ---: |
| $1024$ | $[202.442589,202.442896]$ | $[130.530188,130.530270]$ |
| $2048$ | $[323.032520,323.033374]$ | $[209.915808,209.916030]$ |
| $3360$ | $[448.976501,448.978384]$ | $[286.439350,286.439768]$ |
| $4096$ | $[512.198355,512.200949]$ | $[322.005320,322.005846]$ |
| $8192$ | $[812.407235,812.415234]$ | $[470.512774,470.513861]$ |
| $32768$ | $[2045.407829,2045.483981]$ | $[1005.914498,1005.919976]$ |

The calculated quantity in this table applies directly to $|3j|=\nu q_0$. A material mode with a different normalized frequency can use the continuous interpolation below. The comparison retains the actual radial metric on these intervals. The complete positive operator also contains (8), the angular derivative of the entrance multiplier, its potential, and the connected true polar cap. Coupling it to the ordered negative-band propagation requires all of those terms.

## Proof of the directed curvature and transfer bounds

Use root-relative nodes $t_i=L(i/N)^2$, with $N=16384$ for the table. All lengths are dyadic; both root locations are carried as outward intervals throughout. The [curvature oracle](../notes/2026-12-06-e68bc6c3-R487-positive-tail-supersolution.mjs) differentiates the frozen R487 Hermite charts and their smooth cutoffs. It also includes the true amplitude column and the southern log-radius bump. For the latter, put $x=(T-.02732)/.001$ and $y=1/(1-x^2)$. Its first derivative within the support is $-.00000022\,x y^2 e^{1-y}$. For $|x|\ge.99$ within the support, monotonicity of $y^2e^{1-y}$ gives absolute error below $10^{-23}$ upon enclosing it by the symmetric interval of that radius. Intervals which straddle an endpoint may use the coarser global bound. The second derivative is included in $k$ as in the two-turn certificate.

On each cell of width $h_i$ the true curvature average $\kappa_i$ is the exact signed difference of the endpoint values of $u$, divided by $h_i$, since $k=-u_\tau$. Intersect its directed enclosure with the enclosure of $\kappa$ on the whole cell. Write $e_i=h_i\operatorname{osc}_i\kappa/4$, with the oscillation bounded by the directed extrema and the positive sign from R487. The primitive of $\kappa-\kappa_i$ vanishes at both endpoints and has magnitude at most $e_i$: at interior distance $x$ from the left endpoint it equals $x(h_i-x)/h_i$ times the difference of the two subinterval averages.

For constant $\kappa_i$, let $s=\nu^2$, $X=h_i^2s\kappa_i$. Propagation of the nonnegative far response $D$ through this cell is exactly
$$
 D\longmapsto\frac{D+s\kappa_i b}{1+Db},
 \qquad b=h_i\frac{\tanh\sqrt X}{\sqrt X}.
$$
The endpoint $D=+\infty$ gives $1/b$. The variational principle orders the map with respect to both the curvature coefficient and the far response. Positive power series for $\cosh\sqrt X$ and $\sinh(\sqrt X)/\sqrt X$ enclose their ratio on $0\le X\le1$ by retaining terms through degree eight and adding twice the next positive term to each upper endpoint. Larger $X$ is handled by exact halving of $\sqrt X$ before the tanh duplication identity. The source uses outward 128-bit fixed-point intervals, including the input root brackets.

It remains to bound the cost of replacing the coefficient by its true cell averages. Every normalized minimizer for the true or averaged profile with either far boundary condition is nonnegative and nonincreasing: use the one-dimensional maximum principle and $f''=s\kappa f\ge0$. Integration by parts on cell $i$ therefore bounds $\left|\int(\kappa-\kappa_i)f^2\right|$ by $e_i(f(t_i)^2-f(t_{i+1})^2)$. A common upper envelope $v_i$ of those minimizer values is obtained from the piecewise lower curvature floor with free far boundary. Indeed extension of a minimizer on a tail gives its impedance at the next node, which is no smaller than the lower-floor free impedance $D_*$ there. Comparison backwards across the cell (the positive hyperbolic kernels increase with the potential) gives
$$
 \frac{f(t_{i+1})}{f(t_i)}
 \le\left[1+X_*/2+h_iD_*(1+X_*/6)\right]^{-1},\qquad
 X_*=h_i^2s\inf_{\rm cell}\kappa .
$$
This also covers a zero far value by continuity. Starting $v_0=1$, use the displayed ratios. If $m_i=\max_{\ell\le i}e_\ell$, $m_{-1}=0$, summation by parts bounds the total absolute energy price by
$$
 s\sum_i(m_i-m_{i-1})v_i^2.
$$
Testing the true minimum with the averaged minimizer and vice versa proves both endpoint enclosures. The primitive estimate is applied to both variational problems and does not require a pointwise bound on higher curvature derivatives.

## Continuous frequency intervals

Let $D(s)=D_D(s)$ and $G=(-\partial_t^2)^{-1}$ with both endpoint values zero. For $h=\sqrt{\kappa}(1-t/L)$, $B_*=\sqrt\kappa G\sqrt\kappa\ge0$, minimizing the energy about $1-t/L$ gives
$$
 D(s)=L^{-1}+s\langle h,(I+sB_*)^{-1}h\rangle.
$$
For $s\ge a>0$ the spectral theorem and $\partial_s^m[s/(1+s b)]=(-1)^{m-1}m! b^{m-1}/(1+s b)^{m+1}$ give $|D^{(m)}(s)|\le m!D(a)/a^m$ for $m\ge1$. Also $D$ is increasing. On $[a,2a]$, let $s_j=a(3+\cos((2j+1)\pi/32))/2$, $0\le j<16$. The product of the sixteen monic interpolation factors has supremum $2(a/4)^{16}$, so the degree-15 interpolation error at exact node ordinates is bounded by $2D(a)/4^{16}$. The Chebyshev cardinal polynomial formula and discrete cosine orthogonality yield $\sum_j|\ell_j(s)|\le\sqrt{31}<5.568$, since $\sum_j|\ell_j(s)|^2\le(1+2\cdot15)/16$. Thus interval ordinates with midpoint error $\delta$ add at most $5.568\delta$ to the uniform error. The cosine nodes are enclosed by dyadic half-angles and integer square roots.

For $a=2^p$ the table gives strict upper bounds on the uniform absolute errors of the actual midpoint interpolant; 8,192 dyadic graded cells are used for this part. The per-octave relative errors on the entire range are below $2.617\cdot10^{-5}$ on the south and $2.094\cdot10^{-5}$ on the north.

| $p$ in $[2^p,2^{p+1}]$ for $s$ | South | North |
| ---: | ---: | ---: |
| 20 | $.001307$ | $.001277$ |
| 21 | $.002091$ | $.002069$ |
| 22 | $.003478$ | $.003189$ |
| 23 | $.005852$ | $.004628$ |
| 24 | $.009916$ | $.006321$ |
| 25 | $.016879$ | $.008193$ |

The [directed checker](../notes/2026-12-06-e68bc6c3-R498-common-radial-sturm-certificate.mjs) returns the exact fixed-point midpoint ordinates and their uniform error. The [replay](../notes/2026-12-06-e68bc6c3-R498-common-radial-sturm-replay.mjs) regenerates them and compares the SHA-256 of all exact integer outputs to the [receipt](../notes/2026-12-06-e68bc6c3-R498-common-radial-sturm-receipt.json). No finite scalar solve or radial BVP refit is required to reproduce this calculation.

## Bounds on the full two-dimensional polar response

Use $L^2(a_0\,d\phi)$ and $L_0=-a_0^{-1}\partial_\phi(a_0\partial_\phi)$. With the actual distant R484 cap and all angular couplings included, the whole polar Dirichlet-to-Neumann form lies between two explicit increasing spectral functions of $L_0/q_0^2$. At $\sqrt{s}=3360$ the lower and upper envelopes lie in $[448.2172,449.6350]$ on the south and $[282.8950,291.1730]$ on the north. At $\sqrt{s}=8192$ the corresponding bounds are $[811.2862,813.4337]$ and $[467.1958,475.7703]$. The comparison is valid on arbitrary angular sums. Its proof integrates (8) on 8,192 closed cells, retains the signed potential and the actual far Robin lower bound from R495, and verifies positive derivative reserve on the zero-trace space, including angular mode zero. The angular eigenfrequencies differ from $|3j|/q_0$ by less than $15.23$ and $12.42$ respectively. These broad enclosures do not establish a gap for the combined cap and negative-band return. [Proof and exact integral certificate](../notes/2026-12-06-e68bc6c3-R498-whole-positive-cap-form-in-the-curvature-angle.md)

## Finite time regularity at a simple turn

For the final degree-96, continuous $C^4$ scalar spline, each positive or negative principal coefficient in the cutoff-one region uses at most $v_\tau$, $v_{\tau\theta}$, $v_{\theta\theta}$ and lower jets. With angular derivatives the time regularity is consequently $C^{3,1}$ on any fixed compact substrip. This assertion uses the finite piecewise-smooth spline and bounded fifth time derivatives on its individual pieces. Interior balancing polynomials may have degree nine. The residual potential itself uses $v_{\tau\tau}$ and has two bounded weak time derivatives. Each true root of the metric has a common smooth simple germ by R487.

Write the two physical characteristic speeds on its negative side as $c_0(s,\theta)\pm\sqrt{s}\,m(s,\theta)$, $s$ the distance in conformal time from the root, $m>0$. Both $c_0,m$ have the above $C^{3,1}$ regularity through the root in their signed smooth continuations, since the smooth quotient $|k|/s$ is positive. Use their cubic Taylor polynomials in $s$ to define two comparison flows. The errors $\delta c_0,\delta m$ and their $j$-th time derivatives are $O(s^{4-j})$, $0\le j\le4$, at the last order almost everywhere. The same estimates apply after a fixed finite number of angular derivatives.

Let $\widetilde a_\pm(s,\theta)$ be the backward foot labels on the root for the polynomial-valued speeds, and $a_\pm$ the true labels. They start in the same increasing smooth boundary coordinate. The even and odd parts are the half-sum and half-difference. Changing the variable to $\sqrt{s}$ in the smooth comparison gives an even part smooth in $s$ and an odd part $s^{3/2}$ times a smooth function of $s$; its leading coefficient is nonzero. Each independent transport equation gives $E_\pm=a_\pm-\widetilde a_\pm=O(s^5)$, with the same estimate after angular differentiation. With $E=(E_++E_-)/2$ and $O=(E_+-E_-)/2$, subtracting the two transport equations gives
$$
 O_s+c_0 O_\theta
   =-\sqrt{s}\,m E_\theta-\delta c_0\,\widetilde a_{o,\theta}
                        -\sqrt{s}\,\delta m\,\widetilde a_{e,\theta}
   =O(s^{9/2}) .
$$
It follows that $O=O(s^{11/2})$. Differentiating the even and odd equations inductively gives $\partial_s^j E=O(s^{5-j})$, $\partial_s^j O=O(s^{11/2-j})$ for $j\le5$; the final derivatives are in the weak bounded sense on compact intervals with the stated weights. In the induction the even forcing is $O(s^4)$ and the odd forcing is $O(s^{9/2})$, with precisely one power lost per time derivative. The smooth comparison can be checked by Taylor expansion in the signed square root: reversal of its sign exchanges the two flows, their difference starts in third order, and their average contains only even powers.

The optical coordinates $\phi=a_e$ and $\xi=s(3|a_o|/(2s^{3/2}))^{2/3}$ therefore agree with the smooth comparison through fourth time order, with order-five remainders and the differentiated bounds above. Extend the smooth comparison coordinates on the positive side by their degree-four Taylor polynomials at zero. The normalized principal matrix on the hyperbolic side is diagonal with entries $1,-\xi$. Its jets through degree three are the same for the positive continuation: the coordinate first derivatives agree to order four and the original principal coefficients are $C^{3,1}$. Thus the mixed coefficient is $O(t^4)$ and the tangential coefficient is $t+O(t^4)$ for $t=-\xi>0$, after the common half-density conjugation. The coefficients of the scalar potential in this gauge have two bounded weak derivatives and common value and first derivative at the root. These are the local regularity hypotheses for the integrations of [R480](../results/R480-effective-two-derivative-control-of-the-full-angular-airy-interaction.md) and the positive principal weights of [R485](../results/R485-the-full-elliptic-side-schur-remainder-at-a-scalar-turning-circle.md). Their quantitative constants, admissible widths, coordinate prices and complete polar matching remain to be bounded for the specified scalar.

## Finite-frequency effect of the actual northern positive curvature

There are true even threefold angular subspaces of dimensions at least 10 and 13 on which replacing the complete polar response by the tangent linear-root Airy response misses at least $25.63\%$ and $17.01\%$, respectively. The comparisons are form inequalities on the whole of each subspace in the curvature angle, including arbitrary sums of its eigenfunctions.

For inward distance $t$ from the turning circle into the positive cap set $\kappa=|k'(\tau_0)|$ and $A(\nu)=-\operatorname{Ai}'(0)\operatorname{Ai}(0)^{-1}(\kappa\nu^2)^{1/3}$. This is the positive impedance of the decaying solution of $Y''=\nu^2\kappa tY$. At the actual northern root $A(3360)<215.043366$ and $A(8192)<389.546967$. The lower functions of the **complete** northern polar form at these same frequencies are at least $282.8950$ and $467.1958$. Since those functions are nondecreasing, on the spectral subspace of $\nu=\sqrt{L_0}/q_0$ in $[3360,3600]$ the complete form is at least $1.2563\,A(\sqrt{L_0}/q_0)$ as a quadratic form. The corresponding factor on $[8192,8500]$ is $1.1701$. Only a lower endpoint value of the true response and an upper endpoint value of $A$ are needed. In particular the second inference uses monotonicity beyond the polynomial interpolation interval.

Indeed $q_0=\langle-wB_{\theta\theta}/\sqrt W\rangle>.1465$ from $w>.9987$, $-B_{\theta\theta}>.3882$ and $W<7.001$ at the true root. The first bound is in the [full metric bridge estimate](../notes/2026-12-06-e68bc6c3-R487-low-schur-root-bridge-strip.md) and the other two in R496. For an interval $[a,b]$, every integer $j$ with $(a+12.42)q_0/3\le j\le(b-12.42)q_0/3$ gives an eigenfrequency in that interval by the preceding angular variational bound. The two integer ranges have lengths greater than 10 and 13. On the southern side the complete envelope at $\nu=3360$ is within factors $1.00079$ to $1.00397$ of $A$; at $\nu=8192$ the factors are $.99999$ to $1.00265$.

The actual radial variation can be located independently: at $t=.002$, the ratios $k(\tau_0\pm t)/(\kappa t)$ are in $(1.01125,1.01126)$ in the south and $(3.55487,3.55488)$ in the north. These endpoint prices use the certified Q160 root brackets and signed-curvature jets of the actual continuous metric. For the Airy constant use $-\operatorname{Ai}'(0)/\operatorname{Ai}(0)=3^{1/3}\Gamma(2/3)/\Gamma(1/3)$. The checker integrates $y^{p-1}e^{-y^3}$ on $[0,3]$ between the exact alternating Taylor polynomials of degrees 127 and 128 in $y^3$, for $p=1,2$. The omitted integral is bounded by $e^{-27}/3^{4-p}$, and the positive exponential series proves $e^{-27}<10^{-11}$. Integer cube-root brackets finish the comparison. These form bounds concern the positive cap. The complete central return and its spectral gap remain separate. [Directed checker](../notes/2026-12-06-e68bc6c3-R498-finite-frequency-polar-Airy-comparison.mjs) · [Output receipt](../notes/2026-12-06-e68bc6c3-R498-finite-frequency-polar-Airy-comparison-receipt.json)

## The actual mean curvature labels and four ordered angular eigenmodes

On the same two true turning circles the [complete angular average](../notes/2026-12-06-e68bc6c3-R487-low-schur-optical-row-prices-receipt.json) gives $1.00700399846468<q_S<1.00700448657088$ and $.91952407671725<q_N<.91953089146987$. The following intervals apply to the ordered even threefold eigenmodes of the actual $L_0$. For an eigenfunction of norm one we bound its full cap Dirichlet-to-Neumann form. A common lower or upper spectral multiplier also bounds sums by the Loewner inequality above. Incident modes in a different optical coordinate require conjugation to that coordinate.

| $j$ | South $\sqrt{\ell_j}/q_S$ | South whole form | North $\sqrt{\ell_j}/q_N$ | North whole form |
|---:|---:|---:|---:|---:|
| 978 | $[2911,2917]$ | $[407.3992,409.3176]$ | $[3188,3193]$ | $[273.9321,282.4527]$ |
| 1120 | $[3334,3339]$ | $[445.9054,447.7655]$ | $[3652,3656]$ | $[297.5214,306.0311]$ |
| 1575 | $[4690,4694]$ | $[559.6332,561.5588]$ | $[5137,5140]$ | $[362.7493,371.3176]$ |
| 1717 | $[5113,5117]$ | $[592.7493,594.7290]$ | $[5600,5603]$ | $[380.6493,389.2405]$ |

To tighten the underlying spectral offset, set $p=(\log a_0)'/2$ in the curvature angle $\phi$ and $M=\|p\|_\infty$. On the symmetry interval $[0,L]$, $L=\pi/3$, parity gives $p(0)=p(L)=0$. For an eigenfunction set $\psi=\sqrt{a_0}h$, $\lambda_j=\sqrt{\ell_j}>0$, and $Z=(\psi'-p\psi)/\lambda_j$. The factorization gives $\psi'=p\psi+\lambda_jZ$, $Z'=-pZ-\lambda_j\psi$. Writing $(\psi,Z)=r(\cos Y,-\sin Y)$ with the Neumann initial condition gives $Y'=\lambda_j-p\sin 2Y$. Here $\lambda_j>M$ at the displayed orders, and the Sturm nodal count yields $Y(L)-Y(0)=j\pi$. Integration by parts using $(\cos 2Y)'=-2(\lambda_j-p\sin2Y)\sin2Y$ yields
$$
 |\lambda_j-3j|\le\frac{\operatorname{Var}(p)/(2L)+M^2}{\lambda_j}.
$$

A finite variation bound is available from the actual 96-mode field even without further derivative samples. At each true root write $x=\cos y$ for the Möbius material angle. The scalar and its conformal-time derivative are polynomials of degree at most 96 in $x$. The angular Jacobian $d y/d\theta=3J(x)$ has linear $J$. Thus $W(x)$ is a polynomial of degree at most 194 and $B_{22}(x)$ one of degree at most 98. Since $a_0=q_0/(w_0W)$ and $d\phi/d\theta=Q/q_0$, the function $p$ as a function of $x$ is a constant times
$$
 \sqrt{1-x^2}\,\frac{R(x)}{B_{22}(x)\sqrt{W(x)}},\qquad R=J W',\quad\deg R\le194 .
$$
The real denominator has no zero. Inside $(-1,1)$ the numerator of its derivative after removing nonvanishing factors is
$$
 -2x R B_{22}W+2(1-x^2)R'B_{22}W
 -2(1-x^2)R B_{22}'W-(1-x^2)R B_{22}W',
$$
of degree at most 487. If identically zero the variation vanishes. Otherwise there are at most 488 monotonic intervals. Both changes of angle are monotone, hence $\operatorname{Var}(p)\le976M$ on the symmetry interval. Using $\lambda_j\ge3j-M$ and the earlier $M/q_0$ bounds, the normalized offset at $j=1120$ is below $2.191807$ in the south and $1.770806$ in the north. Monotonicity of $D_\pm$ then gives the table by evaluating the same actual curvature model at the two integer frequency endpoints. These prices cover the genuine caps and the final shell. A coupled cap-to-cap spectral gap still needs the intervening propagation. [Directed calculation](../notes/2026-12-06-e68bc6c3-R498-actual-angular-orders.mjs) · [Exact receipt](../notes/2026-12-06-e68bc6c3-R498-actual-angular-orders-receipt.json)


## Whole-cap intervals using the ten measured positive layers

The complete material receipt encloses $B_{11}/B_{22}$, $-B_{22}$ and $|B_{12}/B_{22}|$ on each of the five closed root-relative layers with endpoints $0,.001,.0025,.005,.010,.015$ on each side, at all material angles of this same physical field. In the first layer the last ratio is below $.455507$ in the south and $.244285$ in the north. These bounds include the true turn by the directed root bracket. Thus the angular-frequency estimate preceding the variation refinement above gives
$$
 \big|\sqrt{\ell_j}/q_0-3j/q_0\big|
 \le 2.105\sqrt{1+(B_{12}/B_{22})^2}/\sqrt{W_*}
 <2.90\ \text{south},\quad <2.05\ \text{north}.
$$
For the component of either cap coefficient arising from $H'$, intersect the former enclosure of $H'$ with $u[B_{11}/B_{22}]+[-E,E]$ on every layer covered by a radial cell. Here the brackets enclose the union over the cell, including both adjacent layers when needed. In the bound for $D_{c_0}\log W$ strengthen $b_*$ locally with that layer's lower bound on $-B_{22}$. The comparison outside the first $.015$ is unchanged. The reserve for zero entrance trace is positive on both complete models. With $32768$ radial cells the Q128 comparison gives these outward intervals for the full positive polar form on a norm-one eigenfunction of $L_0$.

| Angular order $j$ | South whole form | North whole form |
|---:|---:|---:|
| 978 | $[407.9855,408.8011]$ | $[277.2017,277.6691]$ |
| 1120 | $[446.5221,447.3178]$ | $[300.7311,301.1931]$ |
| 1575 | $[560.2960,561.0634]$ | $[365.8534,366.3033]$ |
| 1717 | $[593.4427,594.2082]$ | $[383.7378,384.1847]$ |

The coupled angular operator retains its full Loewner bounds in the $L_0$ spectral basis. Conjugation to the incoming optical coordinates and propagation through the middle region still enter the full seam equation.

[Complete material layers](../notes/2026-12-06-e68bc6c3-R487-low-schur-complete-material-receipt.json) · [Reproduction entry](../notes/2026-12-06-e68bc6c3-R498-physical-turning-layer-form.mjs) · [Directed integer endpoints](../notes/2026-12-06-e68bc6c3-R498-physical-turning-layer-form-receipt.json)

## The actual Liouville potential and its individual spectral projections

Set $b=-B_{22}$. Multiplication by $\sqrt{a_0}$ identifies $L_0$ unitarily with $-\partial_\phi^2+V_0$ in the unweighted even threefold space. On $[0,\pi/3]$ reflection gives Neumann conditions at both ends, since $a_0$ is even there. At the actual turning circle,
$$
 V_0=\frac{(\sqrt{a_0})_{\phi\phi}}{\sqrt{a_0}}
 =\frac{q_0^2}{2w^2b^2}\left[-W_{\theta\theta}+
       \frac{W_\theta^2}{W}+\frac{b_\theta W_\theta}{b}\right],
 \qquad \partial_\phi=\frac{q_0\sqrt W}{wb}\partial_\theta .
$$
For both true root brackets the directed calculation covers the whole circle. The three columns give bounds on the indicated supremum norms.

| Turn | $M=\|V_0\|_\infty$ | $\|V'_0\|_\infty$ | $\|(\log a_0)'\|_\infty$ |
|---|---:|---:|---:|
| South | $<2.519494$ | $<8.762848$ | $<1.403247$ |
| North | $<1.295743$ | $<4.641698$ | $<.634198$ |

The finite field is differentiated in the true physical angle through order four. On each of 2048 half-circle cells the nodal interval extension includes the componentwise linear interpolation remainder from the full Fourier second-derivative bound. The true $q_0$ bounds, the physical radial intervals and both actual root endpoints enter before any division. [Verifier](../notes/2026-12-06-e68bc6c3-R498-turning-liouville-potential.mjs) · [Directed receipt](../notes/2026-12-06-e68bc6c3-R498-turning-liouville-potential-receipt.json)

Let $e_j$ be the normalized free cosine of frequency $3j$, and $E_j$ the actual spectral projection in these unweighted coordinates. By min-max $|\ell_j-9j^2|\le M$. If $g=9(2j-1)>2M$, the actual eigenvalue is simple. On the orthogonal complement of $e_j$ the free resolvent at $\ell_j$ has norm at most $1/(g-M)$. A Neumann series after addition of the compressed potential gives the bound $1/(g-2M)$. Resolving the eigenfunction equation there and taking its remaining scalar row gives
$$
 \|E_j-e_j e_j^*\|\le\frac{M}{g-2M},\qquad
 \left|\ell_j-9j^2-\langle V_0(1+\cos(6j\phi))\rangle_\phi\right|
 \le\frac{M^2}{g-2M}.
$$
The unweighted mean of $V_0$ equals $\langle((\log a_0)')^2\rangle/4$. The oscillatory mean has modulus at most $\|V'_0\|_\infty/(6j)$ by integration by parts. At $j=1120$ the full projector errors are below $.000126$ and $.000065$ respectively. These estimates compare to explicit cosines in the true curvature angle. The independently enclosed means $q_0$ still enter conversion to physical frequency $\sqrt{\ell_j}/q_0$.
