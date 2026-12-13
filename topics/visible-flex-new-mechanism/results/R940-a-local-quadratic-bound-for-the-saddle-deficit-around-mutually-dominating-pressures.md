# A local quadratic bound for the saddle deficit around mutually dominating pressures

**Proved.** Use the [rolling-center equation](./R940-rolling-centers-localize-pure-pressure-even-at-C11-regularity.md) on the $C^{1,1}$ surface of unit lower reach. On an open patch $P$ suppose the two position pressures $\mu_\pm$ both dominate a fixed positive multiple of $\mu=\mu_++\mu_-$. This follows, for instance, from [two fourth-order opening bounds](./R940-the-two-rolling-centers-and-a-fourth-order-comparison-of-opposite-pressures.md). No double-foot exclusion is needed here if the pressure equation itself and this comparability hold.

Let $W=1+K$ almost everywhere and define
$$
              D_\ell(x)=\ell^{-2}\int_{S\cap B_\ell(x)} W\,dA .
$$
Near the pressure the mean of $D_\ell$ is $O(\ell^2)$ with a local right hand side. We give the precise estimate and its scaling limit. The scale of this bound matches the [universal lower estimate](./R940-opposite-focal-pressures-have-no-common-area-part-on-a-C11-limit-surface.md).

## The signed distance on a saddle

Write $d$ for signed distance, $N$ for the unit normal, $p$ for nearest projection, and $d_\eta$ for smoothing by a fixed radial nonnegative smooth kernel of radius $\eta$ positive on the half ball. For $x\in S$ and any unit tangent $w$ at $x$,
$$
   \eta^{-2}|d_\eta(x)|+\eta^{-1}|\partial_w d_\eta(x)|
      \le C\left(\eta^2+\sum_{j\ge0}2^{-j}D_{2^{1-j}\eta}(x)\right).     \tag{1}
$$
Indeed, with $t=d(y)$ and $H,K$ the sum and product of the eigenvalues of $D_SN$ at $p(y)$, the parallel derivative formula gives
$$
       \Delta d(y)=\frac{H+2tK}{1+tH+t^2K},\qquad
             |\Delta d(y)+2t|\le C\big(W(p(y))+|t|^3\big).
$$
Here $|H|\le 1+K$ because $(1\pm k_1)(1\pm k_2)\ge0$. In $B_\eta(x)$ one may replace $t$ in the term $2t$ by $N(x)\cdot(y-x)$ with error $O(\eta^2)$. Represent $d_\eta-d$ as convolution of $\Delta d$ with the difference between the smoothed and original Newton kernels in three dimensions. This difference is supported in the closed $\eta$ ball by the harmonic mean value formula. Its magnitude and gradient are bounded by $C/|z|$ and $C/|z|^2$ respectively by scaling. These formulas hold by local distributional convolution and give continuous first derivatives since both bounds are integrable. The linear term just introduced contributes zero to the value and to derivatives in tangent directions by radial symmetry. On balls of radius $b\le\eta$ the volume integral of $W\circ p$ is at most $C b^3 D_{2b}(x)$ by normal coordinates. Summing on dyadic annuli proves (1).

## Local pressure estimate

There is a finite signed measure $m$ on $S$ such that, for smooth scalar $f$,
$$
         \sum_{s=\pm1}\int (D_N f+sD^2 f[w,w])\,dF_s=\int f\,dm.        \tag{2}
$$
Use the test $f\nabla d_\epsilon$ of the rolling-center proof, with fixed tube cutoff and $\epsilon\to0$. Before introducing any center multipliers, its zeroth-order terms have uniformly bounded total variation and its differentiated $f$ terms converge to those on the left, exactly as for (5) there. In particular (2) holds for the two signs together and permits the general tangential stress. Set $\lambda=\mu+|m|$.

For $B_{2R}(z)$ meeting $S$ only inside $P$, $R$ small, put
$$
                 M(z,R,\ell)=\sup_{0<b\le\ell}
                       \int_{B_R(z)}D_b\,d\mu,\qquad 0<\ell\le R.
$$
We claim
$$
     M(z,R,\ell)\le C\ell^2\lambda(B_{2R}(z))
                  +C(\ell/R)M(z,32R,16\ell).                          \tag{3}
$$
The constant depends on the comparability. Take $f=\chi\,d_\eta$ in (2) with $\eta=8b$, $0<b\le\ell$, and cutoff equal to one on $B_R(z)$, supported in $B_{2R}(z)$, nonnegative, bounded by one, with first two derivatives bounded by $C/R,C/R^2$. The quantity
$$
            D_N d_\eta+sD^2d_\eta[w,w]+C\eta^2
$$
is nonnegative and bounds below a positive constant times
$b^{-2}\int_{S\cap B_b(x)} [1+\min_i(s k_i)]\,dA$ at the base $x$. This is estimate (6) of the area comparison, using $D_Nd_\eta=1+O(\eta^2)$ and the normal fibers over $B_b(x)$ up to height $b$. With the two position measures dominating $\mu$, their sum bounds the corresponding $W$ integral since $2+k_1-k_2\ge1+k_1k_2$ for ordered eigenvalues $k_1\le k_2$.

The value term on the right of (2) costs $C\eta^2 |m|(B_{2R}(z))$. All cutoff derivatives on the left cost at most
$$
        C\int_{B_{2R}(z)}
          \left[\frac{|d_\eta|}{R^2}
                     +\frac{|\nabla_S d_\eta|}{R}\right]\,d\mu .
$$
Use (1). The $\eta^2$ terms inside its parentheses give $O(\ell^2)\mu(B_{2R}(z))$, and the other terms give the second term of (3) because $\eta/R\le8\ell/R$ and all the dyadic radii there are at most $16\ell$. Taking the supremum proves (3).

In particular as long as the estimating balls stay in the patch and radii before the last step are below a fixed small bound,
$$
 M(z,R,\ell)
 \le \ell^2\sum_{k=0}^{n-1} c_k\lambda(B_{2\cdot32^k R}(z))
           +c_n\mu(B_{32^n R}(z)),\qquad
 c_k=C_0^{k+1}2^{-k(k-1)/2}.                                         \tag{4}
$$
Indeed at each iteration $\ell/R$ halves. Absorb $16^{2k}$ in $C_0^{k+1}$ and bound the last mean $D_b$ by an absolute constant, choosing the last radius small enough. In particular the last coefficient tends to zero faster than any power of $R$ when stopping at a fixed outer radius.

## Consequence for arbitrary magnifications with polynomial growth

Take a $\mu$-typical $x\in P$ in the following precise sense. It is a differentiation point for $\lambda$ relative to $\mu$ with finite density $l(x)$, meaning $|\lambda-l(x)\mu|(B_r(x))/\mu(B_r(x))\to0$, and lies in the support of $\mu$. Take $r_j\to0$ with $m_j=\mu(B_{r_j}(x))$ and
$$
          \mu(B_{Tr_j}(x))\le C T^p m_j
                \quad (1\le T\le r_*/r_j)                              \tag{5}
$$
for a fixed small $r_*>0$ and finite $p$. One can always use $p=2$ on some sequence at almost every such point here. Indeed by the area comparison and domination of both signs, $\mu$ is singular to surface area there. Thus $\mu(B_r(x))/r^2\to\infty$ almost everywhere for $\mu$ by differentiation of area relative to $\mu$. Choose approximate record values of this ratio from larger to smaller radii. For example take radii achieving within a factor two of the growing supremum over $[\epsilon,r_*]$ as $\epsilon\downarrow0$.

Under $z\mapsto(z-x)/r_j$ let the rescaled measures be
$$
                     \nu_j=\mu/m_j,\qquad
                     \sigma_j=W\,dA/r_j^4 .
$$
The notation includes pushforward. On passing to a subsequence these converge locally weakly to nonnegative Radon measures $\nu,\sigma$ on $T_x S$, where $\nu$ is nonzero. The limit of $\lambda/m_j$ is $l(x)\nu$ by differentiation and (5). To check compactness for $\sigma_j$, apply (4) with $R=\ell$ a fixed large multiple of $r_j$ and $z=x$. Every point in $B_{r_j}(x)$ sees a whole ball of radius $\ell-r_j$ in its $D_\ell$. Thus $m_j$ times the $W$ integral on that latter ball is at most $\ell^2 M(x,\ell,\ell)$. Estimate (5) holds for $\lambda$ as an upper bound with another constant by the density condition. The series in (4) sums even with this polynomial growth. The last term, stopping at a sufficiently small fixed outer scale, is negligible since $m_j\gtrsim r_j^p$. This bounds $\sigma_j$ on every compact set. The graph convergence puts both limits in the plane. The mass of the closed unit ball for $\nu$ is at least one.

For all $y$ on this plane and all $t>0$ the following estimate holds:
$$
   \nu(B_t(y))\,\sigma(B_t(y))
                  \le C_x t^4\sum_{k\ge0} c_k
                                    \nu(B_{8\cdot32^k t}(y)).         \tag{6}
$$
Indeed use (4) at $z=x+r_j y$ with $\ell=R=2tr_j$. Every $D_\ell$ centered in the $tr_j$ ball about $z$ includes that ball. The product of the two unscaled masses there is bounded by $\ell^2 M(z,\ell,\ell)$. Divide by $m_j r_j^4$ and pass to the lower limit on the left with open balls, and to upper bounds on the right with closed balls then twice the radius. The tail is uniformly controlled by (5), enlarging radii about $x$, and stopping within the fixed small patch. This proves (6), including the case $y$ is not the magnification center.

The right side of (6) depends on the actual pressure of the magnified neighborhoods. An all-surface $O(\ell^2)$ integral would lose this localization. The estimate leaves open how much of the support of $\nu$ can be filled by characteristic lines.
