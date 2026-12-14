# Positive curvature on two whole caps with a single negative belt and unequal polar curvatures

**Proved for the explicit physical inputs.** Use the [whole-cap source](https://github.com/Rogerhu12/math-research-public/blob/8cfe1570ce5a3d0bc0dfc8f81746f177ac653d32/topics/visible-flex-new-mechanism/scripts/r940_bend_the_whole_flat_cap_into_a_positive_cap_with_an_exact_rotational_pole.py) at 8cfe1570ce5a3d0bc0dfc8f81746f177ac653d32 with its default parameters. The claim refers to the exact analytic functions represented there. Floating-point evaluation and its short series are for numerical work.

The continuous $C^2$ motion of three-mirror spheres satisfies
$$
 D_0<2.724,\qquad {\rm reach}\ge .287,\qquad
 \delta_{\rm mat}>.916>.336D_0,\qquad\delta_{\rm E}>0
$$
with simultaneous displacement bounds. At all clocks,
$$
  |\kappa_i|<3.484,\qquad \nu\cdot{\cal L}(Y-.287\nu)>.0006,\qquad
       {\cal L}=\operatorname{diag}(1,1,.0491648)
$$
for the outward unit normal $\nu$. The previous planar parts become strictly positive, with exact intrinsic rotational disks at both poles and principal curvature magnitudes $.001,.0005$ at their centers. A single connected negative belt remains. The end of the proof describes how to keep that sign structure when smoothing. The motion does not have a verified common metric on the whole sphere. No estimate in this proof is transferred to later fitting fields.

## Data

Use the [closed cap construction](./R940-explicit-closed-caps-and-both-flat-poles-in-a-large-three-mirror-motion.md), including its notation for the meridian and its negative waist of amplitude $.15$. Denote these positions by $X=(p,z)$. For $v\ge .1$ the position before this next change is exactly that of the original convex construction. In the upper half put
$$
       Y=X+\chi(v)H(p),\qquad B(p)=(F(p),Z(p)),\qquad
       H(p)=B(p)-(p,0),
$$
using the analytic pole map $B$ of the cited result with $a=.001,\ b=.0005,\ k^2=ab$. Here $\chi=10s^3-15s^4+6s^5$, with $s=(v-.1)/.3$ clipped to $[0,1]$. Reflect in the waist to define the lower half. The operation keeps all mirror parities, is $C^2$ at the two cutoffs and depends continuously on time in $C^2$. Unlike a change within a polar subdisk, the map acts also in the curved part where the cap turns toward its plane.

For $v\ge.90$, $p=.165(1-v)(\cos\phi,\sin\phi)$ and the new position is $B(p)+(0,0,z_*)$. Thus this entire polar disk has metric $dr^2+(\sin(kr)/k)^2d\phi^2$, $r=|p|$, by the same calculation. Its two extrinsic principal curvature magnitudes at the center are $a,b$.

### The analytic map on all arguments used

Throughout $|p|\le1.362$. Use the pole-metric calculation in the preceding proof, now with $k^2=5\cdot10^{-7}$. In the Cartesian coordinates of $p$, the largest metric eigenvalue is one and the smaller is at least $1-k^2|p|^2/3$. The Christoffel bilinear map has norm at most $3\|g^{-1}\|k^2 |p|/2<.0000011$. The parallel curvature magnitude is $\sqrt{1-(b/a)\sin^2\xi}/(a^{-1}\cos\xi)$ and the other is $k^2$ divided by this one. Both are between $.00049999$ and $.00100001$. Decompose $D^2B$ into its tangential and normal parts, then integrate from zero. This gives
$$
      \|D^2H\|<.00101,\quad \|DH\|<.00138,\quad |H|<.00094 .
$$
The horizontal part of the upward unit normal of $B$ has length below $.00138$ by orthogonality to $dB$. The signed normal form for this choice is strictly negative by its value at zero and positive Gaussian curvature. Hence
$$
 \|D^2F\|<.0000026,\qquad D^2 Z\preceq-.000498 I,\qquad
       \|DF-I\|<.000004,\quad |F-p|<.0000025 .
$$
Indeed the vertical component of the normal exceeds $.99999$ and the entire tangential second derivative has norm below $.0000011$. Horizontal integration uses $DF(0)=I$.

In particular $Z\le0$ and $p\cdot\nabla Z\le0$. Since radial segments under $B$ have unit speed, $|B(p)|\le |p|$. Therefore $|(F,z+Z)|^2\le |p|^2+z^2$ on the upper half. The intermediate convex interpolations likewise cannot increase distance to the origin. This retains the old diameter bound by central symmetry. The waist marks have not changed. The increase of the positive second-axis half-chord and the same choice away from the initial critical radii prove both displacement statements.

## Positivity and focal bounds

For $v\in[.1,.4]$ write $u$ for the unperturbed meridian arclength, $\eta$ for the angle of its unit tangent, and use the orthonormal frame $E,T$ of the construction. Here $E=(-\sin\eta M,\cos\eta)$ and $T$ is horizontal along the section. The old normal is $n=(\cos\eta M,\sin\eta)$. The old second fundamental form with convention $n\cdot X_{ij}$ is
$$
           II=-\operatorname{diag}(\eta',C\cos\eta)
$$
where $C$ is the curvature of the planar parallel and primes denote $u$ derivatives. In this region $\eta'=1/.303$, $C\ge .19$ and $C\cos\eta\le 1/.303$ by the old tube. Also
$$
        \operatorname{Hess}_S\chi=\operatorname{diag}(\chi'',-C\sin\eta\,\chi').
$$
Indeed $E$ is the meridian at fixed planar normal, of unit speed, with tangential acceleration zero. Each section has horizontal acceleration $-CM$ in direction $T$, with component $C\sin\eta$ along $E$. The cross component is zero. These formulas also hold directly by differentiation of the $C^2$ chart before any change of variables.

Here are elementary bounds used below.
$$
 \begin{gathered}
 \sin\eta>.48,\quad \cos\eta>.089,\quad
 0\le\chi'<7,\quad -200<\chi''<50,\qquad .1\le v\le.4,\\
 \cos\eta>.170\quad (v\le .35),\qquad
 \chi'<3.4\quad(v\ge .35)
 \end{gathered}
$$
where the second line is within that interval. For the angle, use its monotonicity and the expression $(u-h-S\tau/2)/.303$ at $.1,.35,.4$. For the derivative bounds one can use the following finite rational check. For $i=0,\ldots,119$ put $l=i/120,\ t=(i+1)/120,\ x=3.141593(.1+.3t)/.6$. Set
$$
  D=.01+.7929\left(1+\sum_{j=0}^7(-1)^j x^{2j}/(2j)!\right),\qquad
  U=100t^2(1-l)^2/D .
$$
The alternating bound and the explicit meridian give $u_v\ge D>0$ and $-4.16<u_{vv}\le0$. Use $\chi'=\chi_v/u_v$ and $\chi''=(\chi_{vv}-\chi'u_{vv})/u_v^2$. The first bound is $U<6.79$ for all indices and $U<3.35$ for $i\ge100$. Direct substitution gives
$$
 \frac{(2000/3)t(1-l)(1-2l)_++4.16U}{D^2}<49,\qquad
 \frac{(2000/3)t(1-l)(2t-1)_+}{D^2}<195.
$$
These small checks can also be reproduced without trigonometric routines.

```python
from fractions import Fraction as Q
from math import factorial
for i in range(120):
    l, t = Q(i,120), Q(i+1,120)
    x = Q('3.141593')*(1+3*t)/6
    D = Q('.01') + Q('.7929')*(1+sum((-1)**j*x**(2*j)/factorial(2*j) for j in range(8)))
    U = 100*t**2*(1-l)**2/D
    assert D>0 and U<Q('6.79') and (i<100 or U<Q('3.35'))
    B = Q(2000,3)*t*(1-l)
    assert B*max(0,1-2*l)+Q('4.16')*U < 49*D**2
    assert B*max(0,2*t-1) < 195*D**2
```

The change in the differential from the original orthonormal frame has norm at most $.00138+7(.00094)<.008$. Thus regularity holds and $|\nu-n|<.0081$ since the projection of $\nu$ onto the old tangent has length below $.008$. For $v\ge.35$ in the transition the same argument gives $|\nu-n|<.0047$. Put
$$
             A_0=\nu\cdot(n+\chi DH\,n_{\rm hor}).
$$
Then $.9985<A_0<1.0014$. Moreover $\nu_z>.47$ and $\nu\cdot H\le0$, the latter by integrating the bounds on $D^2F,D^2Z$ from zero. For a tangent vector $V$ write $h_V$ for its old horizontal component. Differentiating along an old unit-speed geodesic gives
$$
 \widetilde{II}(V,V)=
 A_0 II(V,V)+\nu\cdot\left[
  \chi D^2H[h_V,h_V]+2d\chi(V)DH h_V+
  H\operatorname{Hess}_S\chi(V,V)\right].
$$
In the $E,T$ basis this yields
$$
 \begin{aligned}
  3.08&<-\widetilde{II}_{11}<3.374,\\
 .014&<-\widetilde{II}_{22}<3.307,\qquad
       |\widetilde{II}_{12}|<.01081 .
 \end{aligned}
$$
For instance the first diagonal upper error from $\chi''$ is at most $50(.00094)$ by the sign of $\nu\cdot H$. For the second diagonal the lower bound is at least
$$
         .19(.9985\cdot.089-7\cdot.00094)-.00101 .
$$
Thus $-\widetilde{II}$ is positive definite and the true principal curvature moduli are below $(3.374+.01081)/.992^2<3.484$.

For $v\ge .40$ the cutoff is identically one. On the remainder of the curved side and the planar face one has $n_z>.996$, so $\nu_z>.99$ and $|\nu-n|<.0014$. The bounds above give $\nu\cdot D^2H[h,h]\le-.00048|h|^2$. The old second form is negative semidefinite, and no nonzero tangent is vertical here. Hence the new second form is strictly negative definite even at the transition to the original plane. The same formula gives curvature moduli below $(1.0014/.303+.00101)/(1-.00138)^2<3.484$ there.

## Global support

For every planar waist the support $h_P(M)$ is at least $.427$. In the first half of the clock the curvature is nonincreasing along the first quadrant, so the radius $\rho_s$ there is nondecreasing as a function of turning angle. At any intermediate angle $\theta$, integration of the tangent from the two axes gives $y\le\rho_s\sin\theta$ and $x\ge\rho_s\cos\theta$. Thus the derivative of support in $\theta$ is $-x\sin\theta+y\cos\theta\le0$. Its minimum is the second half-chord, bounded in the original result. Reverse for the other clocks.

In the curved part the original inner centers satisfy $\bar\beta<.308$, $\bar z\ge0$. The unperturbed margin $n\cdot{\cal L}(X-.287n)$ is therefore greater than $.000786+.119\cos\eta$. On $[.1,.35]$ we lose at most $.00094+.0081(1.362+2\cdot.287)$. On $[.35,.4]$ use $.0047$ in place of $.0081$. With the stated cosine bounds both leave more than $.0006$.

On the final part $v\ge .4$ we have $|n_{\rm hor}|<.09$. Use an unnormalized normal
$$
        N=((DF)^{-T}(n_{\rm hor}-n_z\nabla Z),n_z).
$$
Here $|N-n|<.0014$, $\|(DF)^{-T}-I\|<.0000041$. The term $-n_z\nabla Z\cdot p$ is nonnegative. Consequently
$$
  N\cdot{\cal L}Y\ge n\cdot{\cal L}X-.00005,\qquad
  \frac{N\cdot{\cal L}N}{|N|}\le n\cdot{\cal L}n+.00035.
$$
For the first loss use $.0000041(.09+.00138)1.362+(.09+.0014)(.0000025)+.0491648(.00094)$. For the second, $N\cdot{\cal L}N$ exceeds $n\cdot{\cal L}n$ by at most $2(.09)(.0014)+.0014^2$, and $n\cdot{\cal L}n\le .09^2+.0491648$. The old margin is at least $.016(.0491648)$. After the indicated losses and division by $|N|\le1.0014$ the new margin exceeds $.0006$. The region below $.1$ has the old margin $.00078$ and the other half is reflected. The [global transversality criterion](./R940-an-anisotropic-linear-flow-gives-a-larger-position-and-normal-window-on-all-142-links.md#a-transversality-criterion) proves embedding and the full reach throughout.

## Exactly one change of curvature sign on each meridian

Only $v<.1$ remains to be checked. Use the notation of the amplitude $.15$ proof of the original waist, writing $G(\phi)$ for the waist and $w=.15v^2(1-(v/.06)^2)_+^4$ for its coefficient. In this section $X_0$ denotes the original cylinder and curved side **before** that waist change. The current map is $X_0+w(G,0)$ where $w$ is supported, with no barrel change there. Derivatives with respect to $u$ below are at fixed $\phi$.

For $u\le h=.001$ the position is $((1+w)G,u)$. Here $w_{uu}>0$ because $w_{vv}>0$, $w_v\ge0$, $u_{vv}\le0$. In the two directions $\partial_u,\partial_\phi$ the mixed normal component vanishes and the two normal accelerations have opposite signs. This follows from $M\cdot G>0$ and positive planar curvature. Thus $K<0$ including the waist.

Write $t=(u-h)/(S\tau)$ for the fraction of the first meridian rate transition, distinct from the motion clock. At $t\ge .1$ through $v=.06$, the meridian curvature $\eta'$ is at least $.1/.303$. In the frame
$$
   U=\partial_u-b_0\partial_\phi,\quad V=D^{-1}\partial_\phi,\qquad
       b_0=q\sin\eta/D,\qquad q=\theta-\phi
$$
of the earlier proof, the signed entries $H_{ij}$ of the new second form are the products with the new normal $\nu$ of the following vectors.
$$
 \begin{aligned}
 A_{11}&=-\eta'n+gT+w_{uu}G-2b_0w_uG_\phi+b_0^2wG_{\phi\phi},\\
 A_{12}&=-(\sin\eta/D)T+(w_uG_\phi-b_0 wG_{\phi\phi})/D,\\
 A_{22}&=-CM+wG_{\phi\phi}/D^2,\qquad
 g=q(\eta'\cos\eta+2\sin^2\eta/D).
 \end{aligned}
$$
Here $M,T,G$ are viewed as horizontal vectors. Use the earlier bounds $|\nu\cdot T|<.000046,\ |\nu-n|<.00231,\ |w_{uu}|<.1277,\ |w_u|<.00167,\ |w|<.000045$. These give
$$
        H_{11}<-.15,\qquad H_{22}<-.17,\qquad |H_{12}|<.0018
$$
because $C\ge .19,\ \cos\eta>.95$. Hence $K>0$. Between $.06$ and $.10$ the original strictly curved part applies.

For $0\le t\le .1$ the decisive term in $dH_{11}/du$ is $-\eta''(\nu\cdot n)$ with $\eta''=1/(.303 S\tau)>686$ in the open interval. The remaining terms are bounded as follows. All the differentiated quantities are Lipschitz before differentiation. The estimates apply almost everywhere and hence integrate through the changes of slope of the original planar rate.

* $u<.0015$, $v<.001$, $\sin\eta<.00008$, $\eta'<.331$ and $686<\eta''<687$. The old scalar offset satisfies $\beta<.000001$. Thus $D>.97$, $|D_u|<.00008$, $C<3.13$. In differentiating the parallel at fixed $\phi$ one has $s_u=q\sin\eta/(1-\beta k_{\rm waist})$ for the foot arclength $s$. Hence $|s_u|<.00013$, $|q_u|,|T_u|,|M_u|<.0005$. The original planar rate has Lipschitz bound $74$, so $|C_u|<.02$ by differentiating $C=k_{\rm waist}/(1-\beta k_{\rm waist})$.
* Substitution gives $|b_0|<.00014,\ |(b_0)_u|<.55,\ |g|<.53,\ |g_u|<1100$. Also $|n_u|,|E_u|<.34$. On this small interval $|w|<.00000016$, $|w_u|<.0002$ and $|w_{uuu}|<3$. For the last bound use $u_v>1.59,\ |u_{vv}|<.023,\ |u_{vvv}|<22$, and the displayed polynomial for $w_{vv}$ in the original waist proof, giving $|w_{vvv}|<4.1$. Differentiate $w_{uu}=(w_{vv}-w_u u_{vv})/u_v^2$.
* The vectors $Y_U=E+w_u G-b_0wG_\phi$ and $Y_V=T+wG_\phi/D$ differ from $E,T$ by less than $.00028$ and $.00000017$ respectively. Their $u$ derivatives have norms below $.54,.002$. Differentiating their normalized cross product gives $|\nu_u|<.6$, and $|\nu\cdot T|<.00000017$.
* Now $H_{22}<-.18,\ |H_{12}|<.0003$. Differentiating the three displayed vectors in their scalar products yields
$$
 \left|\frac{dH_{11}}{du}+\eta''(\nu\cdot n)\right|<7,\qquad
 |(H_{12})_u|<1,\qquad |(H_{22})_u|<3.
$$
For the first bound the term from $g_u$ is below $1100(.00000017)$. The term $w_{uuu}\nu\cdot G$ is bounded by $3(1.362)$. The derivative of the normal contributes at most $.6(.331+.53+.1277(1.362)+.001)$, and the remaining terms, including $\eta' n_u$, add less than $.2$.

It follows that $H_{11}-H_{12}^2/H_{22}$ has $u$ derivative below $-670$ almost everywhere in the small interval. It is positive at its start and negative at its end by the two sign checks. Thus the zero set is a single graph over $\phi$ for every clock. It is Lipschitz in $\phi$ and continuous in the clock by the uniform strict decrease. The curvature has negative sign before this graph and positive sign after it. Reflecting in the waist gives one connected negative annulus bordered by two such graphs, with strictly positive curvature on both complementary open caps.

## Smooth choices retaining the sign structure

The displayed family is $C^2$. If smooth positions are needed as input, first convolve the reflected planar waist rates in arclength with a smooth even periodic kernel. This preserves the quarter integral, bounds and Lipschitz bound. Dependence on the clock may also be smoothed by convolution after constant extension with the same properties. Reconstruct by integration and fractional parallel arclength. This converges uniformly in spatial $C^2$ by the original chart formulas. The uniform bounds just proved on the small meridian interval still apply there. A closed subinterval of $0<t<.1$ contains all the zero graphs in its interior with uniform margins by compactness. In a neighborhood of this subinterval the positions after smoothing the rates are smooth, since there the meridian and waist cutoffs are in their polynomial interiors. Retain this neighborhood and a smaller pair of exact positive pole disks. On their complement use the relative smoothing in the original proof with reflection averaging and fixed cutoffs. The remaining compact sets have strict sign margins. With sufficiently small smoothing the signs, support, tube, diameter and displacement estimates persist, and the only zeros are the smooth graphs just described. This pertains to freedom to choose the initial geometric data before freezing a comparison.
