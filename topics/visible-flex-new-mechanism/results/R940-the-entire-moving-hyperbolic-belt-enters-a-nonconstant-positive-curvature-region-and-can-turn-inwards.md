# Turning the whole moving belt into positive curvature

**Proved.** Use the [hyperbolic belt](./R940-a-fixed-wide-hyperbolic-belt-with-reach-including-the-edges-and-an-initial-rolling-ball-budget.md) at half-width $w=.36$. There are two conclusions.

* Its particular data with $\lambda=.064$ admit exact continuation through $K=0$ to a region of positive curvature $K_+(s)=.228+.012\cos(4s/C)$. The width is uniform over all the time gaps between the five original waists. This preserves the strict diameter, reach, initial inward ball and displacement tests below.
* In the same construction with another **fixed positive** $\lambda$, the positive region also achieves $a_r<0$ everywhere on the final circle and all the outward radial coordinate lines have turned horizontally inwards there. The curves shrink pointwise in their length elements. This is a genuine change of the terminal data for a cap.

In both cases there are still two boundary curves. We do not claim closure or a reach test on a closed extension.

## Prescribed intrinsic strip

Write $r$ for distance from the waist on the upper side, using reflection for the other side. Use $dr^2+a^2 ds^2$ and $p=a_r$. Keep the original waist clock. Use the hyperbolic construction up to $r=w$ with $0<\lambda\le.064$. Choose $\delta>0$, put $\tau=(r-w)/\delta$ for $w\le r\le w+2\delta$, and impose
$$
 K(s,r)=-\lambda^2+(K_+(s)+\lambda^2)\chi(\tau),
 \quad \chi(\tau)=
 \begin{cases}
 3\tau^2-2\tau^3& 0\le\tau\le 1,\\
 1& 1\le\tau\le 2 .
 \end{cases}
$$
Use the same waist and material formulas at every order of evaluation. For the first assertion fix $\lambda=.064$. For the second choose $\lambda^2=\delta/2$. The assertions hold for every sufficiently small positive $\delta$ in the respective constructions, and each gives exact equality of the full metric at that width. In particular $\delta$ need not be changed when the error tolerance is decreased.

## Uniform analytic data at the actual cut

We first show that the interior solution on the hyperbolic side supplies analytic Cauchy data uniformly in the angle and the time parameter, with bounds uniform even as $\lambda$ decreases. Use (2) of the linked proof. Set $P=A/\lambda$, $B_1=B/\lambda$, and $g_\lambda(y)=\tan(\lambda y)/\lambda$, with the continuous definition at zero. These scaled unknowns are bounded by 14. Indeed their upper bound before division is the angle with tangent
$$
 \frac{\lambda\cosh(\lambda w)}
 {\sqrt{.0763^2-\lambda^2\sinh^2(\lambda w)}} .
$$
The right sides of the two transport equations for the scaled fields are $f g_\lambda(B_1)$, $f g_\lambda(P)$, and the commutator satisfies
$$
 [\partial_r,D]=G D,\qquad G=f\lambda^2 g_\lambda(P)g_\lambda(B_1).
$$
All these functions are analytic in the dependent variables on fixed complex neighborhoods of the indicated range. The initial data are uniformly analytic in the initial normal angle. This follows from (1) there and the analytic inverse function theorem on finitely many neighborhoods of the compact family of real waist points. In particular the initial inverse turns have derivatives bounded uniformly. The scalar function $\arctan(\lambda/k_0)/\lambda$ has a removable parameter singularity at zero.

Here are details of propagation to $w$, since repeated local analytic continuation without a width estimate would not justify using the constructed cut. Write $M_j$ for the larger of the two suprema of $|D^jP|,|D^jB_1|$. Take
$$
 E_N(x)=\sum_{j=1}^N M_j x^j/j! .
$$
All suprema may first be taken at each fixed $t,\lambda$. Constants below are independent of those parameters. For either field $Z$ the transport commutator at order $j$ contributes
$$
 \sum_{i=0}^{j-1}\binom{j}{i+1}(D^i G)D^{j-i}Z.
$$
This follows from the derivation rule and the sum of the first $j$ binomial rows. After division by $j!$ the factor multiplying the two factorial-normalized derivatives is $(j-i)/(i+1)$. Analytic expansion of the sources and $G$ at the current values therefore gives the upper right derivative bound
$$
 \partial_r^+ E_N(x)\le F(E_N(x))+H(E_N(x))\,x\partial_x E_N(x)
$$
for small $E_N(x)$ and $x>0$. Here $F,H$ are fixed positive-coefficient majorants with $F(0)=0$, for example sufficiently large multiples of $y/(1-By)$ and $1/(1-By)$ respectively. To see this, use the Taylor expansions along the unit flow of $D$ at each spatial point. Products become coefficient convolutions and all positive orders of either field are majorized by $E_N$. Bound the derivative of each supremum along its own characteristic. Only terms of order at most $N$ are needed.

On a fixed small interval $0\le y\le y_0$ take $F(y)\le My$, $H(y)\le M$. Starting at sufficiently small $x_0>0$ we have $E_N(x_0,0)<y_0 e^{-Mw}/2$ uniformly by initial analyticity. Along $x=x_0 e^{-Mr}$ the bound gives $E_N(x,r)\le y_0/2$ throughout. Letting $N$ grow proves factorial bounds at the cut. At each fixed $r$, $D$ differentiates in the coordinate $dx=J\,d\xi$. The corresponding material derivative of the inverse map is $ds/dx=m/a$ with $m=(g_\lambda(P)+g_\lambda(B_1))/2$ bounded above and away from zero. Thus the same uniform analyticity holds in $s$, by integrating and locally inverting. This includes $k=1/m$ and $h=(\tan A-\tan B)/(2m)$. Continuous dependence on the clock and uniform bounds imply continuity on smaller complex neighborhoods, for instance by the Taylor series with uniform factorial bounds.

## A uniform crossing to a prescribed positive region

Evolve the [radial equations](./R940-a-common-curvature-interval-for-the-entire-motion-and-automatic-closure-of-the-cartesian-pole-jet.md) with this prescribed $K$, i.e.
$$
 \partial_\tau(a,p,k,h)
  =\delta\left(p,-aK,\frac{h_s+p(l-k)}a,\frac{l_s-2ph}a\right),
 \qquad l=(K+h^2)/k. \tag{1}
$$
Here $a$ may now depend on $s$. Its defining equation indeed gives the prescribed intrinsic curvature. The data at the cut have
$$
 .0758<k<3.285,\qquad |h|\le.064 .
$$
The first lower bound follows from $k\ge\lambda/\tan b_0$ using the estimate above. On this closed range, even with the full new curvature interval $[-.064^2,.24]$ substituted, the shape operator stays strictly inside the focal limits $\pm 3.30$. For the upper limit minimize
$$
 3.30 k-\frac{3.30\cdot.064^2}{3.30-k}
$$
at the two endpoints by concavity. Both values exceed .245. The lower limit in the curvature test is at most $-3.30\cdot.0758$. This proves strictness by the two signed matrix tests.

There is one $\delta_0>0$ for which (1) has solutions on $[0,2]$ for all $0<\delta<\delta_0$, and $a,p,k,h$ differ in every fixed angular derivative from their respective starting data by $O(\delta)$. For clarity, expand the changes in powers of the multiplier $\delta$ in (1), initially treating $\lambda$ as independent. The coefficients are obtained by integration in $\tau$ with zero initial conditions, and are analytic locally in $s$. At each center in $s$, the right side after removing $\delta$ has a common coefficient majorant
$$
 \frac{D_0'}{1-B_0(x+V+V_x)}
$$
for the changes, with $x$ the angular increment and $V$ bounding their absolute coefficients componentwise. This follows from the cut estimates, analyticity in the dependent variables and in $s$, and uniform boundedness of $\chi$ on $0\le\tau\le 2$. There is no $\tau$ derivative of $K$ in (1). The coefficient of order $j$ in $\delta$ is bounded by $\tau^j$ times the coefficient of order $j$ in $y$ of the scalar majorant solution
$$
 V_y=D_0'/(1-B_0(x+V+V_x)),\qquad V(x,0)=0 .
$$
In fact the integral of $\tau^{j-1}$ supplies just the factor $1/j$ in this recursion. The convergent scalar majorant construction in the linked radial proof applies with $B_0,D_0'$ enlarged to at least one. The resulting positive radii are uniform, so substituting $y=\delta\tau$ proves the assertion on smaller angular disks. The proof works with either subsequent choice of $\lambda$.

Thus the focal margin persists for all the times. The radial frame reconstruction gives the actual positions with the same metric and continuity into $C^2$. The frames and normal depend continuously on $K$ in these formulas. The curvature and the tangential data agree across both joins, hence the two-jets match by the frame equations. In particular one passes through $K=0$ without dividing by $K$ or taking its square root on the transition.

## Inward turning

Now specialize to $\lambda^2=\delta/2$. Uniformly on the hyperbolic part,
$$
 h=O(\lambda^2),\quad k=k_0+O(\lambda^2),\quad
 l=-\lambda^2/k_0+O(\lambda^4).
$$
Indeed $h=O(\lambda)$ first follows through every fixed angular derivative using the preceding scaled analytic bounds. Hence $l=O(\lambda^2)$ with derivatives, and integrating $h_r=(l_s-2ph)/a$ gives the improved estimate. Integrating the $k$ equation and substituting back gives the other two. In particular $n=n_0+O(\delta)$ where $n_0$ is the original horizontal waist normal. On the transition $h=O(\delta)$, $k=k_0+O(\delta)$, $a=1+O(\delta)$ and $n=n_0+O(\delta)$. Integrate $p_r=-aK$ and $Q_r=-l n$. At the final circle,
$$
 \begin{aligned}
 p&=\delta(w/2-3K_+(s)/2)+O(\delta^2),\\
 Q_{\rm hor}&=\frac{\delta}{k_0}(w/2-3K_+(s)/2)n_0+O(\delta^2).
 \end{aligned}
$$
Here $\int_0^2\chi\,d\tau=3/2$. Since $w/2=.18$ and $3K_+/2\ge .324$, the length derivative is strictly negative, and the last horizontal derivative has strictly negative dot product with the waist normal. It also points inwards relative to the vertical axis in the sense $X_{\rm hor}\cdot Q_{\rm hor}<0$, since $X_{\rm hor}=O_t+O(\delta)$ and the strictly convex centrally symmetric waists have uniformly positive support.

## The entire extended annulus still has reach

We include the boundaries. The intrinsic coefficient need not be increasing at the outer circle, so we use straight paths in parameter coordinates. For both choices and sufficiently small $\delta$ we have
$$
 1\le a<1.0004,\quad |a_s|<.001,\quad |p|<.002 .
$$
Indeed on the added interval $p$ changes by $O(\delta)$, and $a$ changes by $O(\delta|p(w)|+\delta^2)$. For the varying choice $a(w)-1=w^2\delta/4+O(\delta^2)$, which gives strict $a>1$ away from the waist in this case too. The upper bounds use $\cosh(.064 w)<1.0004$ and $.064\sinh(.064 w)<.002$.

Let $d$ denote the shorter waist arc separation, $v$ the radial difference and $D^2=1.0004^2d^2+v^2$. If $D\le\pi R$, the straight segment has length at most $D$. Its spatial curvature is less than $1/R$. Indeed its intrinsic acceleration with the straight parameter of unit Euclidean speed has frame components $a_s\dot s^2+2p\dot r\dot s$ and $-ap\dot s^2$. The intrinsic speed is at least one, hence after arc parametrization the intrinsic curvature is below $.006$. Its normal curvature has magnitude at most 3.30. The midpoint tangent proof for two closest points in the hyperbolic belt applies to this regular connecting curve, including at equality by the strict curvature margin. For $D>\pi R$ the same waist chord proof gives straight-cylinder separation at least $B(\pi R/1.0004)>.6085$ in the notation there. The displacement from the cylinder is at most $.027 w^2+4\delta$ by unit radial speeds. Thus the two points are more than $2R$ apart for sufficiently small $\delta$. This proves embedding and reach for the whole motion.

At the cut the initial inward balls lie strictly inside radius 1.49. The entire new region retains the same strict bound by uniform continuity of positions and normals at the cut, or directly by the additional change at most $2\delta(1+3.30R)$ in the center of each ball. In particular $D_0<2.98$. The marked separation exceeds $.897$ and unmarked separation is positive at $1-1/8192$ by the same intrinsic recovery of the unique shortest essential curve, since $a>1$ away from the waist. The positive region and, for the second choice, the first contraction occur on exact annuli with all the displayed properties simultaneously. The still missing part is positive cap continuation all the way to regular poles with global clearance.
