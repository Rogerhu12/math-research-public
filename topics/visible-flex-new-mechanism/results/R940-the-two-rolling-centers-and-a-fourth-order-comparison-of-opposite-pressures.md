# The two rolling centers and a fourth-order comparison of opposite pressures

**Proved.** Use the $C^{1,1}$ surface and pressure equation (1) of [rolling centers](./R940-rolling-centers-localize-pure-pressure-even-at-C11-regularity.md). Rescale to $r=1$ and suppose there are no double feet at radius one. Write $a=x+N(x)$ and $b=x-N(x)$, and denote the two position pressures by $\mu_+,\mu_-$. For every two sites $x,x'$,
$$
         |a(x)-b(x')|\ge 2,
$$
with equality only for $x=x'$. Indeed the two open balls are on opposite sides. In the equality case the midpoint lies on the surface by tangency and is a foot of each center, so uniqueness applies. Both center maps are homeomorphisms onto their respective compact images $A,B$.

Suppose on a relatively open patch $P\subset S$ there is $\kappa>0$ such that, locally uniformly in $x\in P$, for all sufficiently close $x'$,
$$
                |a(x)-b(x')|^2-4\ge\kappa |b(x)-b(x')|^4.              \tag{1}
$$
Then on that patch, with a universal $C$,
$$
                              \mu_+\le (C/\kappa)\mu_- .               \tag{2}
$$
Interchanging $a,b$ interchanges the signs. Thus if the quotient on the left of (1) divided by the fourth power tends locally uniformly to infinity, both pressures vanish on the patch by (2) and the pure-pressure theorem. If there is a fixed positive fourth-order lower bound in **either** direction, the corresponding dominated pressure has no area part by [the area comparison](./R940-opposite-focal-pressures-have-no-common-area-part-on-a-C11-limit-surface.md). With both bounds the two pressures are mutually absolutely continuous and singular to area. In particular one cannot account for pressure merely by two mutually singular position measures with the same dense support on such a patch.

## Joint equation

Use $u$ for directions of $F_+$ and $v$ for directions of $F_-$. We first derive a signed finite measure $m$ such that for every smooth function $f$ of two ambient vectors,
$$
 \begin{aligned}
 \int f(a,b)\,dm
    &=\int L_b f\,dF_+-\int L_a f\,dF_-,\\
  L_b f&=4D^2_{bb} f[u,u]+2N\cdot D_b f,\qquad
  L_a f=4D^2_{aa} f[v,v]-2N\cdot D_a f .
 \end{aligned}                                                        \tag{3}
$$
The operators only differentiate the indicated argument. For example
$$
       \int h(b)L_a g(a)\,dF_-
           =\int g(a)L_b h(b)\,dF_+-\int g(a)h(b)\,dm                  \tag{4}
$$
for all smooth $g,h$. The terms on the right are measures as functions of $a$ for each fixed $h$.

Use $d$, $W=\nabla d_\eta$ and $C_{\sigma,\eta}$ of the rolling centers proof. Write $p_\eta$ for the mollification of the nearest foot $p=x-d\nabla d$. Its derivative at a surface site tends on tangent vectors to the identity uniformly: $Dp=I-\nabla d\otimes\nabla d-dD^2d$ almost everywhere in the tube. We also need
$$
          D^2p_\eta[w,w]=\sigma N+o_{L^1(F_\sigma)}(1),
                         \qquad w=u\ \text{or }v .                    \tag{5}
$$
To see this, $p=x-\nabla(d^2/2)$. On the ball of kernel radius $\eta$ about the base site, with $w$ held fixed,
$$
 D^2(d^2/2)[w,w]+\sigma d
                =(D_w d)^2+d(D^2d[w,w]+\sigma).
$$
The first term is $O(\eta^2)$. Also
$$
                |D^2d[w,w]+\sigma|\le w\cdot DC_\sigma w+C\eta
$$
a.e. there, since $DC_\sigma=Dp+\sigma D^2d$ is nonnegative and $w\cdot Dp\,w=1+O(\eta)$. Take a gradient on the smoothing kernel, bounded by $C/\eta$ times the kernel at scale $2\eta$. Estimate (3) of the rolling centers proof bounds the resulting error in $L^1(F_\sigma)$ by $O(\eta)$. This proves (5).

Take the ambient test $V=f(C_{+,\eta},C_{-,\eta})W$ with cutoff away from the surface. In direction $w$ at $F_\sigma$ the first derivative of the matching center tends to zero in $L^2$, its second derivative to zero in $L^1$, by (4) of the rolling centers proof. Since the two centers sum to $2p_\eta$, the other center has first derivative tending to $2w$ and second derivative tending to $2\sigma N$ in those norms. Their normal derivatives tend uniformly to zero. In $L_V$ the terms differentiating $f$ once outside its second directional derivative vanish in the limit, using $W=N+O(\eta)$ and $N\cdot DW=O(\eta)$. The tangential matrix term has the same property. The remaining second derivative terms give exactly the two displayed operators after moving them to the other side. The undifferentiated terms have weak-star limits as finite measures independent of the test. In fact $D^2W[w,w]\to-N$ by $C_{\sigma,\eta}=p_\eta+\sigma W$ and (5), while $D_wW\to-\sigma w$ and $D_NW\to0$. Thus $L_W\to-\sigma$ in $L^1(F_\sigma)$, and $m=-\mu_++\mu_-$ plus the limits from $DW:T$ and $W\cdot d\lambda$. This proves (3).

## A convex potential on the first center space

Put
$$
 U(z)=\max_{b'\in B}\big(z\cdot b'-|b'|^2/2\big),\qquad Q(z)=|z|^2/2-2 .
$$
This is a convex Lipschitz function with $U(a)=Q(a)$ and gradient $b$ at $a$, by unique contact. For $z$ near $a$, if $b'$ attains the maximum,
$$
       0\le |a-b'|^2-4\le 2(z-a)\cdot(b'-b).
$$
Hence $b'\to b$ uniformly as $|z-a|\to0$ by compactness and uniqueness. On any compact subset of the image of $P$ under $a$, for $|z-a|\le\delta$ we have
$$
                 |b'-b|\le \omega_\delta=(2\delta/\kappa)^{1/3} .
                                                                         \tag{6}
$$
This uses (1) on the feet, which are close by continuity of the inverse on $B$.

Use a fixed smooth nonnegative radial convolution kernel positive on the unit ball, supported in its closure. Write $U_\delta$ for the smoothing, $b_\delta=\nabla U_\delta$, $H_\delta=D^2 U_\delta$. These are evaluated at $a$ unless otherwise specified. For all small $\delta$ on the compact subsets just described,
$$
 \begin{aligned}
 |b_\delta-b|&\le\omega_\delta,\qquad
              0\le U_\delta-Q\le\delta\omega_\delta,\\
 0\le H_\delta&\le C(\omega_\delta/\delta)I,\qquad
 |D^2b_\delta[v,v]|\le(C/\delta)\, v\cdot H_{2\delta} v,\\
 |H_\delta(a-b)|&\le (C/\delta)(\omega_\delta^2+\delta\omega_\delta).
 \end{aligned}                                                        \tag{7}
$$
Use that $\nabla U(z)$ is the maximizing $b'$ almost everywhere, by convexity and differentiability a.e. The bound on the value follows by subtracting the affine tangent before integration. For the matrix bound subtract $b$ before differentiating the kernel. For the second derivative of $b_\delta$ use the gradient of the convolution of the positive distribution $\partial_{vv}U$ and domination of the differentiated kernel by $C/\delta$ times the kernel of radius $2\delta$. For the last estimate pair with $a-b$ before differentiating and use
$$
       2(a-b)\cdot (b'-b)=|b'-b|^2-(|a-b'|^2-4).
$$
In (6) and (7) the constants are universal with a single kernel fixed. The threshold of smallness of $\delta$ may depend on the surface and patch.

## A localized Hessian estimate

Use any fixed nonnegative smooth spatial cutoff $\xi(a)$, with support meeting $A$ only in $a(P)$. We claim
$$
       \int \xi(a)\,v\cdot H_\delta v\,dF_-
                \le C\omega_\delta^2\int\xi(a)\,d\mu_- + o(\delta^{2/3}).
                                                                         \tag{8}
$$
The remainder may depend on the fixed cutoff, measures, surface and $\kappa$. Test (3) with $f=\xi(a)(U_\delta(a)-Q(a))$. The value terms are $O_\xi(\delta\omega_\delta)$. The expression in $L_a$ applied to the difference alone is
$$
       4v\cdot H_\delta v - (a-b)\cdot(b_\delta-b).
$$
Use the last scalar identity of the preceding section, averaged in $z$, to bound the second scalar product from above by $\omega_\delta^2/2$. The remaining cross term uses $8(\partial_v\xi)v\cdot(b_\delta-b)$ since $v$ is perpendicular to $a-b$. Its crude bound is $O_\xi(\omega_\delta)$, so at first this yields only
$$
          \int_{\{a\in K\}} v\cdot H_\delta v\,dF_-=O_K(\delta^{1/3})
                                                                         \tag{9}
$$
on every compact $K\subset a(P)$, by using a slightly larger cutoff.

For the improvement, differentiate the smoothed gradient in scale. At positive $\ell$ positivity of the distributional Hessian gives
$$
           |v\cdot\partial_\ell b_\ell|
                    \le (v\cdot H_\ell v)^{1/2}
                                      (\operatorname{tr}H_\ell)^{1/2}.
$$
Indeed in the unit-scaled convolution the derivative inserts $D^2 U(a+\ell z)z$ under the integral. Use matrix and integral Cauchy–Schwarz with $|z|\le1$, first for smooth convex functions and then pass by mollification at fixed $\ell$. Integrating against $F_-$ over $a\in K$ and using (7) and (9) bounds the integral of the left side by $O_K(\ell^{-1/6})$. Integration from zero to $\delta$ gives
$$
        \int_{\{a\in K\}}|v\cdot(b_\delta-b)|\,dF_-=O_K(\delta^{5/6}),
$$
since $b_\ell\to b$ there. Thus the cutoff cross term is $o(\delta^{2/3})$. This proves (8).

## Testing the inverse map

Finally take in (3)
$$
                       f(a,b)=\xi(a)|b-b_\delta(a)|^2.
$$
The value integral tends to zero and $L_b f\to8\xi(a)$ uniformly on the graph. Put $e=b_\delta-b$. Applying $L_a$ to the squared norm alone gives
$$
       8|H_\delta v|^2+8 e\cdot D^2 b_\delta[v,v]
                             -2 e\cdot H_\delta(a-b).
$$
In absolute integral against $\xi\,dF_-$ the first term is bounded by $C(\omega_\delta/\delta)$ times the left side of (8), using the nonnegative matrix bound in (7). The second has the same bound with (8) at scale $2\delta$. The third is at most $C(\omega_\delta^3/\delta+\omega_\delta^2)\int\xi\,d\mu_-$. All terms from derivatives of $\xi$ vanish in the limit. Indeed the only one requiring a derivative of $b_\delta$ is bounded by $C_\xi\omega_\delta |H_\delta v|$, whose integral tends to zero by the first-term estimate with a larger cutoff and Cauchy–Schwarz.

Consequently (3) gives
$$
           8\int\xi\,d\mu_+\le C'\kappa^{-1}\int \xi\,d\mu_-,
$$
since $\omega_\delta^3/\delta=2/\kappa$ and the remainder of (8) times $\omega_\delta/\delta$ tends to zero for fixed $\kappa$. Approximation by cutoffs on $A$ and the homeomorphism to $S$ prove (2).

The compactness condition excluding double feet is important. The comparison concerns the opening of two **different center sets**. A test only of second derivatives on a smooth patch does not supply (1). The case of genuinely fourth-order or flatter opening still requires a separate argument to eliminate singular pressure.
