# Fixed-metric spatial trace variations before the two spherical-cap mouths

On the actual closed-angle two-turn annulus choose the genuine rapid radial continuation to the southern positive parallel $u=.46$ or the northern $u=.59$, where $u=w_\ell$ in outward polar arclength. Use only interior slope bands $(.10,.40)$ on the south and $(.05,.50)$ on the north to vary the clock. The entire intrinsic metric on the receiving side, its marked boundary circle, and the meridian arclength are preserved. The limiting linearized **spatial** traces include $B f(j)$ for arbitrary smooth $f$, in closure in every prescribed finite angular derivative norm. Here $B$ is the actual unit binormal to the parallel and $j$ is the actual angular speed of its unit tangent. Two independent marked-height rows on the specified bands have positive quantitative determinants.

Use the same outward orientation as in [the northern physical layer](R634-a-round-normal-cut-and-a-whole-receiver-beyond-the-northern-turn.md). On the old southern root $.04466<u_0<.046$ and $Q>.64516$. On the northern root $u_0=-s,\ .230<s<.391,\ Q>.72833$. Thus both stop intervals lie strictly between start and end, with $j^2-u^2>0$ even on the following common pulse to .46 or .59. The construction starts at a fixed sufficiently close positive analytic cut, so all subsequent statements with strict slack pass to actual finite smooth collars.

## The metric constraints and the spatial column

Use increasing slope $u$ inward and prescribe $D(u)=-d\ell/du>0$. Then $K=1/(wD)$, $w_u=-uD$. Choose a smooth variation $v$ supported inside the given band, with
$$
                 \int v\,du=\int uv\,du=0 .
$$
The variation $D+t v>0$ preserves total meridian length and terminal radius exactly. Since it vanishes near the ends, the metric and every jet in the adjoining collars agree. It is therefore possible to keep exactly the same receiving metric, pole and marked parallel for every finite member. Incoming boundary Dirichlet data and the receiver's response to those data may still vary.

On any actual regular parallel let $T=X_\theta/w,\ j=|T_\theta|,\ E=T_\theta/j,\ B=T\times E$. Write $U,N$ for the outward material meridian tangent and the normal. The angular frame identity $T_\theta=-uU+QN$, $Q>0$, and orthogonality give
$$
 Q=\sqrt{j^2-u^2},\qquad
 U=-\frac uj E+\frac Qj B,\qquad N=\frac Qj E+\frac uj B .
$$
Consequently the exact spatial evolution of the marked parallel is
$$
                         X_u=D\left(\frac uj E-\frac Qj B\right).
$$
At zero pulse thickness $X,T,E,B,j$ are fixed at their incoming values. The first variation associated to the above $v$, at every marked angle, is therefore
$$
               -B(\theta)\int v(c)\sqrt{1-c^2/j(\theta)^2}\,dc .                 \tag{1}
$$
The $E$ term cancels pointwise by the second moment. A subsequent common zero-duration pulse transports position by the identity for every initial frame, so (1) is the column on the desired terminal parallel.

For clarity about differentiation at this limit, first use $D=\epsilon(d_0+\sum z_i v_i)$ on compact slope intervals, with $d_0>0$. The familiar scaled rapid-layer equations, in these coordinates, are
$$
 Q_u=-u/Q-(D/w)(P_\theta+uP^2/Q),\qquad
 P_u=-\partial_\theta(1/Q)-(D/w)(\partial_\theta(P^2/Q)-uP).
$$
Take the scaled pair $Q,\sqrt\epsilon P$. On a fixed small complex polydisk in the $z_i$ the analytic angular estimate of the cited rapid layer applies with bounded time profiles, a common narrower angular strip, and the uniform positive gap $j^2-u^2>0$. In particular the principal matrix is $O(\sqrt\epsilon)$; the zeroth-order $u(\sqrt\epsilon P)^2$ term is regular, with vanishing second component in the limiting solution. No division by $d_0+\sum z_i v_i$ occurs in these equations. The spatial frames, or equivalently the frames recovered from their angular derivatives, converge uniformly on a narrower strip. Integrate the exact equation for $X_u$. The error after the explicit first term is $o(\epsilon)$ uniformly on the polydisk. Cauchy's parameter formula gives convergence of each scaled position derivative $\epsilon^{-1}\partial_{z_i}X$ to (1), also in every fixed angular $C^k$ norm by one further strip restriction. Real parameters in a sufficiently small open neighborhood keep positive density. This argument permits $C^\infty$ bump profiles in the one time variable. The unchanged startup and terminal transitions may be taken of vanishing width as in the layer construction.

## The range on either prescribed interior slope interval

The closed linear span of (1) in the continuous marked norm is precisely
$$
                     \{B(\theta)f(j(\theta)): f\in C(\operatorname{range}j)\}.
$$
To see this, apply any continuous linear functional annihilating (1) to $B\sqrt{1-c^2/j^2}$. The resulting analytic function of $c$ is affine on the open slope band by the two moment conditions. The same is true on $(-\inf j,\inf j)$. Its even Taylor coefficients of degree $2m,\ m\ge1$, show that the functional annihilates every $Bj^{-2m}$. Polynomials without constant term are already dense on the compact interval $\xi=1/j^2>0$, by division by $\xi$ before polynomial approximation. The reverse inclusion follows from (1). For the $C^k$ approximation of $B(f\circ j)$ with $f\in C^k$, use a continuous functional on $C^k$ in the same argument. The series converges in $C^k$ on each smaller slope interval. Approximate the $k$th derivative of the desired scalar function of $\xi$ divided as a function by $\xi$, integrate $k$ times with the correct endpoint jets, and multiply by $\xi$. Composition with the actual $j$ and multiplication by $B$ preserve this approximation. In particular the columns supply infinitely many independent $W^{2,2}$ directions: the two strict mirror bounds below show $j$ is nonconstant on both sides. An arbitrary prescribed finite rank persists on sufficiently short true positive finite layers. The closure argument alone supplies no bound on the clock variation needed to prescribe a general trace.

## Numerical submatrices on the actual marks

Let $p$ be the chosen unit pole, $A=pU,\ z=pN,\ b_{\rm ax}=pB=(QA+u_0z)/j$ on the original rim. The [southern true rim calculation](R634-the-southern-round-cut-and-the-spatial-height-of-both-circular-receivers.md) gives $b_{\rm ax}>.7608$; the northern physical layer gives $b_{\rm ax}>.762$. From the [actual relative tensor](R634-three-turns-of-the-true-relative-tensor-at-both-ends.md), the two mirrors obey $P=0$, and $Q_0>\sqrt{1-u_0^2}+b_*,\ Q_\ell<\sqrt{1-u_0^2}-b_*$ with $\ell=\pi/3,\ b_*=.22091,.15871$ on the respective sides. In particular the lower bounds for $j_0$ are $1.220,1.145$, the upper bounds for $j_\ell$ are $.780,.857$, and $j_0<2.378,1.252$ follows from the old $Q,u_0$ upper bounds.

For equally spaced stops $a,b,c$ use the three length variations $+t,-2t,+t$, which have both moments zero. Define
$$
 G(s,j)=\sqrt{1-s^2/j^2},\qquad
 D_{abc}(j)=2G(b,j)-G(a,j)-G(c,j)
 =\int_a^c(b-a-|s-b|)\,j^{-2}(1-s^2/j^2)^{-3/2}\,ds.
$$
The column is $+B D_{abc}(j)$, and the scalar factor strictly decreases with $j$. Narrow, equal-mass translates of one smooth even bump preserve both moment identities exactly. If the first or last stop is an endpoint of the displayed slope band, move both extreme stops a little towards their midpoint before using the bumps. The following rounded strict prices persist on interior bumps and sufficiently short actual smooth layers.

| side | triple for one signed height row | last mirror minus first, derivative floor | two triples for two independent mirror heights | determinant floor |
|---|---|---:|---|---:|
| south | $.10,.25,.40$ | .0174 | $.10,.16,.22$ and $.28,.34,.40$ | $1.1\,10^{-7}$ |
| north | $.05,.275,.50$ | .0210 | $.05,.15,.25$ and $.30,.40,.50$ | $1.4\,10^{-6}$ |

For the single signed row the limiting floors before the indicated slack are $b_{\rm ax,min}D(j_{\ell,\max})-D(j_{0,\min})>.0174614,.0210399$. For the two columns write $x=j^{-2}$. At given stop $s$, the ratio of the positive kernel values between $x_\ell>x_0$ is $(x_\ell/x_0)[(1-s^2x_0)/(1-s^2x_\ell)]^{3/2}$, increasing in $s^2$. With $a,b$ now denoting the maximum absolute stop of group one and minimum absolute stop of group two, respectively, their cross ratio $D_2(x_\ell)D_1(x_0)/(D_2(x_0)D_1(x_\ell))$ is at least
$$
 L=\left[\frac{1-b^2 x_0}{1-b^2 x_\ell}
          \frac{1-a^2 x_\ell}{1-a^2 x_0}\right]^{3/2}.
$$
Substitute $a,b=.22,.28$ or $.25,.30$, the endpoint upper bound for $x_0$, and the endpoint lower bound for $x_\ell$. This gives $L>1.05233,1.02970$. Each triangle of half-width $d$ has mass $d^2$. Thus the determinant for the two mirror heights is at least $b_{\rm ax,min}^2 (L-1)x_0x_\ell d_1^2d_2^2$, exceeding $1.14\,10^{-7},1.49\,10^{-6}$ before the smooth finite slack. This controls two actual marked spatial positions along their binormal components on a fixed downstream metric. The receiver's change under the incoming Dirichlet trace, other angular rows and the nonlinear sewing equations still require their own estimates.
