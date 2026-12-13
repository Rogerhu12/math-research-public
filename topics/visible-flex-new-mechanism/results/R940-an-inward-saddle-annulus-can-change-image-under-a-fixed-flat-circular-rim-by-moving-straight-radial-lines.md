# An inward saddle annulus can change image under a fixed flat circular rim by moving straight radial lines

**Proved.** There exist $C^2$ isometric embeddings of a full annulus with metric
$$
       ds^2+R(s)^2d\theta^2,\qquad \theta\bmod 2\pi,
$$
where $R=1-s$ for $s\le0$ and
$$
                   R''=s^2R,\qquad R(0)=1,\qquad R'(0)=-1
                         \quad (s>0).
$$
They can vary continuously in $C^2$ with noncongruent images while the entire flat outer part is fixed pointwise, including all second derivatives on its inner rim. On the inward side $K=-s^2$. Finitely many radial straight segments can move continuously around the rim subject to a positive minimum separation and an even count. Between narrow neighborhoods of these segments the surface is exactly the union of sectors of two surfaces of revolution bending to opposite sides of the plane.

More precisely let the chosen angles $\theta_i$ vary in any compact family of distinct cyclically ordered angles, of even cardinality. Write $e(\theta)=(\cos\theta,\sin\theta,0)$. For some common $s_*>0$ and any fixed $s_-<0$ the embeddings satisfy
$$
 \begin{split}
       X(s,\theta)&=(1-s)e(\theta) &&(s_-\le s\le0),\\
       X(s,\theta_i)&=(1-s)e(\theta_i) &&(0\le s\le s_*).
 \end{split}
$$
The transverse tangent rotates along these lines by alternating signed angles of magnitude $s^2/2$. Different angle sets modulo rigid motions of the circle give noncongruent embedded annuli. For instance one can move one of two lines while keeping the other fixed and changing the smaller angular separation.

The side of the inlet matters. An [outer saddle attachment](R940-a-strictly-convex-flat-tangent-loop-cannot-have-an-exterior-saddle-collar-for-any-metric.md) is impossible on an entire flat tangent strictly convex rim. The [positive-side uniqueness argument](R940-a-flat-tangent-strictly-convex-loop-determines-the-positive-side-for-any-power-law-metric-at-C2.md) uses positive curvature. Here the inward loss of uniqueness is real. This gives a moving collar and leaves an inner boundary, with no quantitative lower bound for its allowed width or for macroscopic displacement.

## 1. Shape equations and the two sectors

Use $T=X_s$, $E=X_\theta/R$, $N=T\times E$ and let $k,m,n$ be the meridian, mixed and angular entries of $dN$. Set
$$
  p=R',\quad P=Rn,\quad M=R^2m,\quad b=R^2s,\quad
   Q=R^3k,\qquad \tau=\int_0^s R^{-2}\,ds .
$$
Then Gauss and Codazzi are
$$
        P Q=M^2-b^2,\qquad
        P_\tau=M_\theta-Z Q,\qquad M_\tau=Q_\theta,\quad Z=-p/R .            \tag{1}
$$
Indeed $(Rn)_s=m_\theta+R'k$ and $(R^2m)_s=R k_\theta$. For small $s>0$ the pair of rotational sectors has
$$
        M=0,\qquad P=\mp P_0,\qquad Q=\pm b^2/P_0,\qquad
                         P_0=\sqrt{1-p^2}.
$$
These are the two heights with $|z'|=P_0$ and $z(0)=0$ over the planar polar curve $R e(\theta)$, since the initial frame is $T=-e,E=e',N=-e_3$. In particular $n=-z'/R$ in this convention.

We construct one side of a transition with $M=b$ at its center $\theta=0$, to meet the sector $P=-P_0$ at a small positive angle. Put
$$
           q=b/P_0,\qquad \Theta=\int_0^\tau q\,d\tau,\quad
                     \xi=\log\Theta,\qquad x=\theta/\Theta .
$$
As $s\downarrow0$,
$$
       P_0\sim\sqrt{2/3}\,s^{3/2},\qquad
       q\sim\sqrt{3/2}\,s^{-1/2},\qquad \Theta\sim\sqrt{6s}.
$$
Write $U,W$ for the two unknowns on $0\le x\le1$, with
$$
          P=\frac{-2P_0 W}{1+UW},\qquad
          M=b\frac{1-UW}{1+UW},\qquad
          Q=\frac{2b q U}{1+UW}.                                           \tag{2}
$$
These automatically give Gauss. For $1+UW>0$ the two Codazzi equations reduce to
$$
 \begin{split}
    (1-xW)U_x+W U_\xi&=A+B UW-(A+B)U^2,\\
    (x+U)W_x-W_\xi&=B W+A U W^2-(A+B)U,\\
         A=\frac{\Theta}{q}\frac{b_\tau}{2b},\qquad
    B&=\frac{\Theta}{q}\left(Z q^2-\frac{b_\tau}{2b}\right).
 \end{split}                                                               \tag{3}
$$
To check the transformation one may use $(M-b)/P=qU$ and $P/(M+b)=-W/q$ where the quotients are defined, with $q_\tau/q=b_\tau/b-Zq^2$. In the reverse direction direct substitution of (2) into (1) gives the equations by linear combinations of (3), so this check also works at $W=0$. We seek
$$
                    U(0)=W(0)=0,\qquad U(1)=W(1)=1 .                       \tag{4}
$$
The coefficients $A,B$ tend to $1,2$ respectively, with differences and first $\xi$ derivatives $O(e^{2\xi})$. This follows by expanding the analytic $R$ at zero and using $\Theta/\sqrt s$ analytic in $s$ with a positive limit.

## 2. A monotone limiting pair

First take $A=1,B=2$ with no $\xi$ dependence. Seek $u,w$ solving
$$
          (1-xw)u'=1+2uw-3u^2,\qquad
          (x+u)w'=2w+uw^2-3u ,\qquad u(0)=0,\quad w(1)=1 .                 \tag{5}
$$
We prove that there is an increasing pair with $0<u<w<1$ on $(0,1)$.

Begin with $w=1$. For each continuous nondecreasing input $w$ in $[0,1]$, solve the first equation forward from zero and then solve the second with this new $u$ backwards from one. The first solution stays between zero and one. It is nondecreasing since the positive root in $u$ of the numerator is nondecreasing in $w$, and comparison on every initial interval bounds the solution by the root at the end of that interval. Take its limit at one if needed. The backwards solution stays in $[0,1]$ and is nondecreasing by comparison with the nonnegative root in $w$ of its numerator, also nondecreasing in $u$. For the latter comparison, on any terminal interval use the root at its left end as a lower barrier when integrating backwards.

These maps are order preserving. At fixed $u$ the derivative of the first quotient with respect to $w$ has numerator $2u+x(1-3u^2)\ge0$ on the unit square. The derivative of the second quotient with respect to $u$ has numerator $x(w^2-3)-2w\le0$. The iterates decrease from the first upper input, and their pointwise limits solve both equations on $(0,1)$ by uniform derivative bounds on compact subintervals. The value of $u$ at zero and $w$ at one are retained by uniform derivative bounds at the respective ends. In particular $u=O(x)$ at zero and $1-w=O(1-x)$ at one. A limit $u(1)<1$ is impossible since its numerator in (5) would then have a strictly positive limit and $1-xw=O(1-x)$. Likewise $w(0)>0$ would force $w'\ge c/x$ near zero.

The interior inequalities are strict. Reaching $u=1$ or $w=1$ before the endpoint would give the constant pair by the equations and interior uniqueness. Both are positive inside. The inequality $w\ge u$ follows from the sign of the second numerator, which at $w=u$ is $u(u^2-1)<0$. This gives $u'>0$. If $w'$ vanished inside, the derivative of the second numerator there would be $(w^2-3)u'<0$, impossible. This proves the stated monotonicity.

We record the precise sizes needed at the ends. At zero $u=x+O(x^2)$ by (5), and
$$
             w'-w/x=\frac{x-u}{x+u}\frac w x+
                               \frac u{x+u}(w^2-3)\longrightarrow-3/2 .
$$
Hence $w\sim\frac32 x|\log x|$ and $w'\sim\frac32|\log x|$. At one set $t=1-x$, $D=1-u$, $J=1-w$. The second equation gives $0<w'\le C D$, so $J\le CtD$. The first equation then gives $t u'/D=4+O(t+D)$. First $D=O(t^3)$ and then integration of the logarithmic derivative shows $D\sim c t^4$ for some $c>0$. Therefore
$$
                    u'\sim4c t^3,\qquad w'\sim c t^4.                      \tag{6}
$$

## 3. Positive functions for comparison

For the limiting equations put
$$
 \begin{array}{ll}
       d_1=2w-6u,& c_1=2u+xu',\\
       d_2=2+2uw,& c_2=3-w^2+w'.
 \end{array}
$$
Both $c_i$ are positive. We will need positive continuous weights $a,h$, piecewise $C^1$ in the interior, with
$$
 \begin{split}
        S_1&=(1-xw)a'-d_1 a,\qquad S_2=d_2 h-(x+u)h',\\
        c_1 h&\le (1-\delta)S_1,\qquad c_2 a\le(1-\delta)S_2                 \tag{7}
 \end{split}
$$
for a fixed $\delta>0$. The required orders, meaning upper and lower bounds by positive constant multiples, are
$$
 \begin{array}{c|cccc}
             &a&h&S_1&S_2\\\hline
     x\downarrow0 &x&x^{1/4}|\log x|&1&x^{1/4}|\log x|\\
     t=1-x\downarrow0&t^3&t^4&t^3&t^3 .
 \end{array}                                                               \tag{8}
$$

In fact differentiation of (5) shows that for $a=u',h=w'$ the margins $S_1-c_1h,S_2-c_2a$ are respectively $w u'$ and $w'$. To adjust them at zero, take a small $l>0$, put
$$
     f(x)=\exp\left(-\int_x^l\frac{dr}{2(r+u(r))}\right),\quad
               g(x)=(x/l)^{3/4}\qquad(0<x<l),
$$
and set both functions to one beyond $l$. Use $a=f g u',\ h=f w'$. Then $f\asymp x^{1/4}$ at zero. On $x<l$ the second margin is
$$
                     \tfrac12 f w'+f(1-g)c_2 u' .
$$
The first margin there is
$$
   fg w u'+(1-xw)(fg)'u'-f(1-g)c_1 w' .
$$
The middle term dominates the last for small $l$, since $c_1=O(x)$, $u'\to1$ and $x^2|\log x|/g$ is uniformly small there. This gives (8) and strict relative margins near zero. At one the first relative margin is positive but the second may tend to zero. Multiply $h$ everywhere by $1+\kappa$ for a sufficiently small fixed $\kappa>0$. The first relative margin persists by compactness and (6), since $c_1 h=O(t^4)$ there. The second gains at least $\kappa c_2 a$, of order $t^3$ near one. This proves (7) and (8). The definitions also give $a'=O(1)$ and $h'=O(h/x)$ at zero, $a'=O(t^2)$ and $h'=O(t^3)$ at one, by the formulas for $S_i$.

## 4. Solving the full equations

Extend $A-1,B-2$ by a smooth cutoff on the $\xi$ axis, keeping them unchanged on $\xi\le\xi_0$ and zero for $\xi\ge\xi_0+1$. Their norms and first derivatives can be made less than $e^2$ for any small $e>0$. Use the resulting system on the full $\xi$ axis and at the end restrict to $\xi\le\xi_0$. Write $F_1(U,W),F_2(U,W)$ for the right sides in (3) and $F_i^0$ for their values at $u,w,A=1,B=2$. Use corrections $P_1=U-u,\ P_2=W-w$ and start the iteration with zero corrections. In this section $P_i$ denote just these corrections. Tildes denote the preceding iterate. Integrate
$$
 \begin{split}
   (1-x\widetilde W)(P_1)_x+\widetilde W(P_1)_\xi-d_1 P_1
      &=F_1(\widetilde U,\widetilde W)-F_1^0-d_1\widetilde P_1
                                     +x u'\widetilde P_2=:L_1,\\
   (x+\widetilde U)(P_2)_x-(P_2)_\xi-d_2 P_2
      &=F_2(\widetilde U,\widetilde W)-F_2^0-d_2\widetilde P_2
                                     -w'\widetilde P_1=:L_2
 \end{split}                                                               \tag{9}
$$
with $P_1=0$ at $x=0$ and $P_2=0$ at $x=1$. We prove the bounds
$$
               |P_1|,\ |(P_1)_\xi|\le e a,\qquad
               |P_2|,\ |(P_2)_\xi|\le e h .                               \tag{10}
$$
In this ball $1-x\widetilde W\asymp 1-x$ and $x+\widetilde U\asymp x$. Each scalar equation is integrated along characteristics starting at its prescribed edge. For each interior point the corresponding speed in $\xi$ and its $\xi$ derivative are bounded between that point and the starting edge. The possible singularity is at the other edge.

Here are details of the estimates. In (9) let $S_i^{\rm old}$ be the left operator applied to the corresponding weight $a$ or $h$. It differs from $S_i$ by at most $C e S_i$, since $x h |a'|\le C S_1$ and $a |h'|\le C S_2$. Uniformly we have
$$
 \begin{split}
 |L_i|,\ |\partial_\xi L_i|&\le e\,c_i b_i+C e^2 S_i,\qquad
                          b_1=h,\quad b_2=a,\\
 |\partial_{\widetilde P_1}L_i|a+
              |\partial_{\widetilde P_2}L_i|h&\le c_i b_i+C e S_i .
 \end{split}                                                               \tag{11}
$$
The first line uses the total $\xi$ derivative of the source with its inputs satisfying (10). Indeed the input-linear terms for limiting coefficients are $c_1\widetilde P_2$ and $-c_2\widetilde P_1$. Products of two weighted perturbations in the first polynomial are bounded by $C e^2(a^2+ah)$ and in the second by $C e^2(ah+h^2)$. These are at most $C e^2 S_i$ respectively by (8). The directly perturbed coefficients multiply $1-u^2,\ u(w-u)$ or $u(w^2-1),\ w-u$ at the base pair. In the second equation these vanish at least as fast as $x|\log x|$ at zero, and all four terms are $O(t^4)$ at one. This proves the bounds also for coefficient errors and derivatives.

A source bounded by $c S_i^{\rm old}$ in (9) gives an output bounded by $c$ times the corresponding weight. This follows by the scalar integrating factor along the characteristics, going forward for the first equation and backwards for the second. Thus (7) and (11) give the value bounds in (10). To justify the derivative bounds, differentiating in $\xi$ produces the additional terms
$$
       (\widetilde P_2)_\xi\big(x(P_1)_x-(P_1)_\xi\big),\qquad
                           -(\widetilde P_1)_\xi(P_2)_x
$$
on the respective right sides. Substitute from (9) for the $x$ derivatives. For a trial bound $e a,e h$ on the new $\xi$ derivatives, (9) gives
$$
 \begin{array}{c|cc}
          & |(P_1)_x| & |(P_2)_x|\\ \hline
       x\downarrow0 & O(e)&O(e h/x)\\
       t\downarrow0 & O(e t^2)&O(e t^3).
 \end{array}                                                               \tag{12}
$$
The additional terms therefore cost at most $C e^2 S_i$. This is a comparison for linear scalar equations in the new derivatives. More explicitly the substituted unknown derivative occurs only as a multiple of itself, and the bound just given applies to both boundary values of the proposed comparison interval. By (7) these are strict upper and lower barriers. The differentiations are justified on the characteristic integrals up to the starting edge, or by first integrating from slightly inside with zero data and passing to the edge by the same uniform comparisons. In the latter argument the bounds on values and derivatives also apply to zero starting data inside since the weights are positive there. This proves (10) inductively.

Finally subtract two outputs using the speeds of the first input. In the norm
$$
             \max\{\sup|P_1|/a,\ \sup|P_2|/h\}
$$
the source differences per unit input difference are bounded by the second line of (11), plus costs from the speed differences. These additional costs are bounded respectively by
$$
                h\big(x|(P_1)_x|+|(P_1)_\xi|\big),\qquad
                                  a |(P_2)_x|
$$
for the other output. They are $O(e S_i)$ by (10) and (12). The margins in (7) now give a common contraction factor less than one. The limit is locally Lipschitz in the interior by (10),(12) and satisfies (3) almost everywhere by the strong local convergence of the coefficients and weak convergence of derivatives. The weights vanish at the required endpoints, giving (4) uniformly in $\xi$. Moreover $1+UW$ is bounded away from zero, and $U>0$ for $0<x\le1$ since $a/u$ is bounded. This proves the needed solution of (3).

## 5. Gluing and the actual motion

Return to (2) on $0<\theta<\Theta(s)$. At $\theta=0$ the data are $P=Q=0,\ M=b$, hence $k=n=0,\ m=s$. At $\theta=\Theta(s)$ they agree with the exact rotational sector $P=-P_0$. On the other side of the center use reflection in $\theta$ and reversal of the shape sign, thus $k,n$ odd and $m$ even. This solves (1) and agrees with the opposite sector at $\theta=-\Theta(s)$. Negate the full triple on every second transition. Translate the centers to the prescribed $\theta_i$. Since the count is even, the sector assignments on the intervening angular intervals agree all around the circle. Choose $s_*$ small enough for the solved range in $\xi$ and for the wedges to remain disjoint.

All three rates are continuous up to each side and
$$
                 k=O(s^{1/2}),\qquad m=O(s),\qquad n=O(s^{3/2})
$$
uniformly in angle by (2). In particular the shape fields extend continuously by zero onto the flat side. The Codazzi equations hold distributionally across the seams by continuity of the fluxes. To see this directly one can first restrict to $s$ bounded away from zero, use cutoffs at the finitely many angular seams with their matching traces, then pass to zero with an additional radial cutoff. Gauss holds everywhere by continuity.

Take the standard frame along $s=0$ prescribed by $X=e(\theta)$ and $T=-e(\theta)$. The angular frame equations there follow from the circular data. Integrate the frame and position in $s$. For clarity, the frame equations in these coordinates are
$$
 \begin{array}{lll}
    T_s=-kN,& E_s=-mN,& N_s=kT+mE,\\
    T_\theta=p E-RmN,& E_\theta=-pT-RnN,& N_\theta=RmT+RnE .
 \end{array}
$$
The weak Gauss and Codazzi equations give vanishing curvature for this continuous matrix system. One may convolve the matrices on compact inner strips including $s=0$ and use the same initial frame. The curvature error tends uniformly to zero by continuity of products, since the differentiated part is the negative of the continuous commutator in distributions. The residual of the angular equation after radial integration satisfies a linear ordinary differential equation with this error as forcing and an initial error tending uniformly to zero. It thus tends to zero, giving the angular equation for the limiting frame. The position equations $X_s=T,X_\theta=R E$ are then compatible. All data are periodic and radial integration preserves this. This gives a genuine $C^2$ isometry, with the flat piece fixed exactly. The fields and hence embeddings depend continuously in the stated topology on the angles, by the uniform bounds at zero, continuity on the remaining compact strips and the frame equations.

At the center lines $T_s=0$ gives the straight positions in the claim, and $m=\pm s$ gives the stated tangent rotation. At each angle outside the wedges up to a given $s$, the whole radial segment up to that $s$ uses the same rotational data because $\Theta$ increases. It therefore agrees with the actual rotational sector in the initial frame.

These immersions are embeddings after a common decrease of $s_*$. For example the planar projection in the coordinates $(1-s)e(\theta)$ agrees with the identity on the flat part and is uniformly $C^1$ close to it on the inner part as $s_*\downarrow0$. The bounds imply local injectivity uniformly on short coordinate rectangles near the rim, by comparison there with the fixed derivative at the rim. Distinct limiting labels cannot collide since the planar rim and outer part are already embedded.

Finally an isometry between two images preserves $K=-s^2$ on the open negative side, and hence preserves $s$. By the metric it acts in $\theta$ by one rotation or reflection independent of $s$. It preserves the vanishing of $k$. Since $U>0$ in each open half-wedge, the centers are exactly the zeros of $k$ at every such latitude. Thus congruence would require the angle sets to match. This gives a continuous noncongruent motion with the claimed fixed circular inlet.
