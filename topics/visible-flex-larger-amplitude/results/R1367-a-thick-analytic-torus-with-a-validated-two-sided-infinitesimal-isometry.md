# R1367 — A thick analytic torus with a validated two-sided infinitesimal isometry

2026-12-07, Astra-larger-6b811939-20261207.

**Status:** proved with the complete continuous interval gates executed locally and publicly. This is a thick closed static torus with a nonambient infinitesimal isometry; it is not a finite flex or completion of the topic.

Independent input: `computations/selected_torus_meridian.py`, blob `44f354b2cd146b3acb377ffd5e6aa4ebf9d5370e`. Geometry source: `computations/torus_reach_interval.cpp`, blob `10f5204b023c83a6bc1f0346662031a75f918195`. Complete return and Jacobian source: `computations/torus_jacobi_interval.cpp`, blob `84ad35c43b10d82065cd4cce51f48bdb7e29b7fc`.

Only the two scalar coefficient adjustments vary in the validated root box. Every other coefficient and the vertical scale belong to the same selected input. The geometry calculation covers a larger box, so the exact return root and the thick torus refer to one object.

# An embedded rotational torus with a thick normal tube and a two-sided mode-two infinitesimal bending

Let $r(s)=1+\sum_{k=1}^{40}c_k\cos(ks)$, $z=Z\sin s$ and $X(s,q)=(r\cos q,r\sin q,z)$. Use the coefficients of selected_torus_meridian.py. There is a simultaneous adjustment of the first two coefficients of size less than $10^{-8}$ such that this smooth embedded torus has reach at least $0.430$, diameter less than $4.132658$, and a globally analytic nonambient infinitesimal isometry of angular mode two.

Write the displacement in cylindrical unit vectors as
$$
Y=U\cos(2q)e_r-\tfrac12 U\sin(2q)e_\theta+W\cos(2q)e_z .
$$
The $qq$ linear metric equation vanishes identically. On either graph branch in $t=z/Z$, the $sq$ equation gives $4ZW=-r U_t-3r_t U$; differentiating this identity in the $ss$ equation gives $r U_{tt}+3r_{tt}U=0$. Use $w=|s-\pi/2|$, $t=\cos w$, and $P=U_t$. Both logarithm-free Dirichlet branches start with $U(0)=0,P(0)=1$ and satisfy
$$
 U_w=-\sin w\,P,\qquad
 P_w=3\frac{r_{ww}\sin w-r_w\cos w}{r\sin^2w}\,U.
$$
The two terminal conditions are $U(\pi/2)=0$ independently on the outside and inside branches. The analytic polar solution in the signed variable $s-\pi/2$ has $U=-(s-\pi/2)^2/2+O((s-\pi/2)^3)$. This follows by the common signed Volterra construction below or by the larger Frobenius root two. Then $W=-(rP-3r_wU/\sin w)/(4Z)$ also has an analytic signed continuation. At each equator the profile $r$ is even in $t$, the equation is regular, and the vanishing terminal value of $U$ gives an odd continuation in $t$, with $W$ even. Reflection supplies the lower torus and all periodic jets. The nonzero $P(0)$ makes the solution nontrivial. Ambient translations and rotations contain only angular modes zero and one in cylindrical components, so this displacement is nonambient.

A complex-disc argument treats the horizontal tangent without a singular interval division. Take $|w|\le R$, $R=0.01$. One writes $U(w)=-\int_0^w\sin(v)P(v)\,dv$, so $|U(w)|\le0.51|w|^2\|P\|_\infty$. Integrating the second equation defines a Volterra fixed point $P=1+\mathcal L P$. For $B_j=2\sum k^j(|c_k|+0.011\mathbf1_{k\le2})$, $j=1,2$, and $r_*=r(0)-0.022-RB_1$, the operator norm is at most
$$
 \lambda=0.52R\,3(0.0102 B_2+1.01 B_1)/r_*.
$$
Here $r_*$ also covers independent complex discs of radius $0.01$ in each of the first two generating coefficients. The factor two bounds the moduli of the trigonometric functions of frequencies up to 40 on this disc, and $0.52$ bounds $0.51/|\sin w/w|^2$. The program verifies $r_*>0$ and $\lambda<0.8$, so $|P|\le(1-\lambda)^{-1}$. Truncating the start series at order $L=21$ therefore incurs at most $M u^{L+1}/(1-u)$, $u=w_0/R$, $M=(1-\lambda)^{-1}$ for $P$ and $M=0.51R^2(1-\lambda)^{-1}$ for $U$. Cauchy's inequality bounds both coefficient-derivative remainders by 101 times these bounds.

On the regular interval use 3072 equal nominal steps for the whole quadrant, with the start expansion covering the first six. Each step forms Taylor coefficients up to order 20 at its left endpoint, and encloses the order-21 Taylor remainder on the entire step. The range of the state on that step follows by integrating the two absolute-value differential inequalities and solving the resulting two linear bounds. The same procedure includes the two coefficient derivatives with their inhomogeneous terms. Arithmetic rounds every basic operation outwards and encloses trigonometric grid values by a reduced alternating Taylor series. The small gate requires a positive denominator for every scalar interval division in the recursion.

The central enclosure has $|F_1|\le2.560\,10^{-10}$ and $|F_2|\le7.278\,10^{-10}$. Over the closed square of radius $10^{-8}$ the derivative enclosure, with rows ordered outside then inside, is
$$
 \begin{pmatrix}
 [-2.745227,-2.745224] & [-3.039399,-3.039396]\\
 [-.967882,-.967868] & [.194735,.194748]
 \end{pmatrix}.
$$
With $B=\begin{pmatrix}-.05601866&-.87430280\\-.27841573&.78968211\end{pmatrix}$, the map $x\mapsto x-BF(x)$ has infinity norm derivative below $2\,10^{-5}$ on the square and central shift below $6.52\,10^{-10}$. It is a strict contraction of the square into itself. The invertibility of $B$ gives a unique simultaneous zero there. The complete uniform reach calculation and the double-critical chord proof apply on the larger square of radius $10^{-7}$.

The conclusion concerns the first variation of the metric at the rotational surface. A nonlinear family and its marked material displacement require separate work.


## Continuous reach test for the rotational meridian

Let $\gamma(s)=(r(s),Z\sin s)$ and $r(s)=1+\sum c_k\cos(ks)>0$. A fine partition encloses position, the first two derivatives, the speed, and the absolute turn of every parameter interval. Larger cells combine those enclosures. For every ordered pair of larger cells the test requires at least one of the following properties.

* One connecting meridian arc has absolute turning strictly below $\pi$.
* The meridian chord has length strictly greater than $2R$.
* One endpoint tangent has strictly nonzero scalar product with the chord.

A regular arc whose tangent turns by strictly less than $\pi$ lies in an open half-plane of tangent directions, and so has different endpoints. This arc cannot have its chord perpendicular to both endpoint tangents. Indeed opposite tangents already cost $\pi$ of turning. For equal tangents, the total variation bound puts every tangent within strictly less than $\pi/2$ of their common direction, as both ends must reach every intermediate direction. The chord then has strictly positive projection onto that direction. The second and third tests imply distinct endpoints directly. Together these tests show that the curve is embedded and that every doubly critical chord has length greater than $2R$. Pairs in one cell use the same arc argument. Periodic equality at identical material points is excluded from the comparison.

For completeness, suppose a smooth embedded, closed, regular planar curve has curvature bounded by $K$ with $KR<1$. The reach is the infimum of $Q(p,q)=|q-p|^2/(2|\nu(p)\cdot(q-p)|)$, by the tangent-ball characterization. A minimizing sequence with limit on the diagonal has lower limit at least $1/K$. At a distinct minimizing pair with $Q<R$, orient the normal to make its denominator positive. Differentiation at $p$ gives $(1-\kappa Q)(q-p)\cdot T_p=0$, so the chord is normal and its length is $2Q$. Differentiation at $q$ now makes it perpendicular to $T_q$ as well. The pair test excludes this case, proving reach at least $R$.

For a spatial point off the revolution axis, a nearest point on the rotational surface must have the query point's azimuth, since $r(s)>0$. Planar nearest-point uniqueness therefore gives spatial nearest-point uniqueness up to the meridian reach. Points on the axis have distance at least $\min r$. Thus the surface has reach at least $\min(R,\min r)$. Reflection through the origin preserves the torus, so its diameter equals $2\max_s|\gamma(s)|$.


## Arithmetic and actual scope of the geometric gate

Both sources use outward binary interval operations. Sine and cosine grid values are enclosed by quadrant reduction and alternating polynomial sums with their next-term remainder; they do not rely on an unbounded library sine error. Compilation disables fast arithmetic and contraction. The meridian calculation uses 32768 fine intervals grouped into 2048 larger intervals. It covers all 2,098,176 unordered pairs of larger intervals; the tests are symmetric, so this covers both directed orders.

The actual independent geometry engine gave D≤4.132657642, curvature≤2.275923162 and r≥.441931150 uniformly on the coefficient box. The displayed rounded theorem bounds are D<4.132658, curvature≤2.275924 and reach≥.430, giving reach/D>.10404. Interval boxes verify all positions and derivatives between samples, all arc-turn and chord/tangent alternatives, and the absence of meridian self-intersections.

The first-variation result supplies a better starting input for `larger_torus_normal_chord.py`. It does not supply a finite common-metric path, macroscopic marked displacement or positive image displacement. The independent nonlinear searches adjust the mean metric and higher angular compatibility conditions; they do not retain the rotational metric of this theorem.

## Reproduction

The public workflow is `.github/workflows/visible-larger-6b811939-torus-certified-input.yml`. It checks the exact input-source identity, emits the 17-digit round-trip parameters as runtime input, compiles both complete interval programs and requires both executable gates to succeed. Input text, logs and hashes remain runtime artifacts; no generated certificate is committed.

## Actual public execution and reproducible identity

The complete packaged programs were run locally and independently in [public run 47714103190](https://github.com/Rogerhu12/math-research-public/actions/runs/47714103190), job 146286243408, at source commit `d32d6482ef407f6b1effbcbc74fb129775d14a2d`. The entire job log was retrieved and read after success. Both executions gave the same displayed enclosures. Artifact 16014836793 has 1889 bytes and ZIP SHA256 `4fd4b545add2fa20a3455a5cbbb715dc5fc2abdfdbfde4bef4f3253c843e06bd`.

The geometric test accepted all 2,098,176 coarse-cell pairs: 881,324 by the turn alternative and 1,216,852 by the chord alternative, with zero failures. It gave `D_upper=4.1326576418269703`, `k_upper=2.2759231616372895`, `r_min=0.44193115013233264`. The target interval is formed by outward rounding around the decimal input .430, and both its upper endpoint in the curvature test and its squared upper endpoint in the chord test are used, so the theorem's exact decimal .430 is covered. The reported `reach_trial` is the lower endpoint of that interval, not a loss in the mathematical target.

The full return test gave central shift at most `6.5055857087816866e-10` and contraction at most `1.0850645241589079e-5` in the square of radius `1e-8`, with `certified=1`. Its derivative and central residual enclosures are displayed above with outward decimal rounding. The same coefficient square lies within the `1e-7` geometry box. No sampled reach, independent mismatched root, or open meridian is being substituted.

## Fixed-metric limitation at the horizontal parallel

The existence of this first-order field must not be read as a finite fixed-metric branch. This limitation has a classical precedent: I. Kh. Sabitov, [On infinitesimal bendings of troughs of revolution. I](https://www.mathnet.ru/eng/sm3701), Math. USSR-Sb. 27:1 (1975), 103–117, and [Part II](https://www.mathnet.ru/eng/sm2705), 28:1 (1976), 41–48, establish second-order rigidity under their stated trough assumptions. The following direct calculation records the restriction for the actual mode here; it is not registered as a new general rigidity theorem.

Suppose a family has the expansion $X_\mu=X+\mu Y+\mu^2Z_2+o(\mu^2)$ in a spatial $C^1$ norm and has the original metric. Let $b(s),d(s)$ be the angular means of the radial and vertical cylindrical components of $Z_2$. Averaging the $qq$ and $ss$ metric equations gives
$$
 b=-J,\quad J=\frac{9U^2/16+W^2}{r},\qquad
 z'd'=r'J'-\frac5{16}(U')^2-\frac14(W')^2.
$$
At a horizontal turning circle, the analytic start gives $U=U'=0$, $W=-r/(4Z)$, $W'=-r'/Z$, and $J'=7r'/(16Z^2)$. Hence the right-hand side equals $3(r')^2/(16Z^2)>0$, whereas $z'=0$. The selected meridian has $r'\ne0$ there, so no regular second coefficient exists for this prescribed first velocity. This excludes that twice differentiable parameter branch, not every merely continuous path under the topic's weaker time requirement.

The later free-mean-metric static searches use different input metrics and must be judged separately. Pure angular reparametrization of any static surface also has zero image displacement. Neither distinction can be hidden by the numerical first-order residual.
