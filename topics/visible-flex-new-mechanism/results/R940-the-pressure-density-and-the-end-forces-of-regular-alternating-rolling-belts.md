# The pressure density and the end forces of regular alternating rolling belts

**Proved.** Use the [signed-load problem](./R940-no-antipodes-signed-offset-loads-and-actual-contact-pressure-on-the-fixed-middle-sphere.md) in units with lower reach one, and the [positive focal representation](./R940-every-actual-double-contact-can-be-spread-as-positive-focal-pressure-on-its-entire-short-arc.md). Consider regular open belts of actual radius-one contact arcs. We give the transmission law when successive belts have opposite signs. It permits nonzero value forces transmitted between arcs. The result is conditional on the regular belt geometry, which is not assumed for all possible limiting images.

## A belt and its adjacent centers

Use a common transverse parameter $s$ and central angle $0<t<\ell(s)<\pi$. Suppose the actual model on a belt of sign $\sigma$ is
$$
   X=C(s)+m(s,t),\qquad N=-\sigma m,\qquad
   m=m_0(s)\cos t+m_1(s)\sin t ,
$$
where $C$ is an immersed curve and $m_0,m_1$ are an orthonormal frame perpendicular to $C'$. Thus $C=X+\sigma N$ is the matching center and $Y=C+2m$ the other center. Assume regular charts with $C^2$ data, including the edge curves on compact subarcs, and no extra sheets at the seams considered below. For the interior formulas one continuous derivative of the normal and a twice differentiable center with continuous derivatives suffice. Write
$$
       v=|C'|,\quad T=C'/v,\quad \kappa=T'/v,\quad U=m_t,
                            \qquad D=1-2\kappa\cdot m .
$$
The tangent component of $Y_s$ along $T$ is $vD$. In fact $D\ge0$. Each $Y(s,t)$ has distance two from $C(s)$ and distance at least two from the entire curve $C$. Differentiate the squared distance along the latter twice at this minimum to obtain $2v^2 D\ge0$.

Writing $m_s=-v(\kappa\cdot m)T+\omega U$ gives
$$
 \begin{aligned}
 X_s&=\tfrac12v(1+D)T+\omega U,\qquad X_t=U,\\
 k_U&=-\sigma,\qquad k_T=\sigma\frac{1-D}{1+D},\qquad
                    J_{-\sigma}\,dA=2vD\,ds\,dt . 
 \end{aligned}                                                        \tag{1}
$$
Here $k_U,k_T$ are the eigenvalues of $D_SN$. For the second one subtract $\omega$ times the $t$ derivative from the $s$ derivative of both position and normal. Thus $J_\sigma=0$ and the signed load on this belt is
$$
             h\,dA=-\sigma\,g\,ds\,dt,\qquad
                  g(s,t)=2vD w_{-\sigma}(Y)\ge0.                      \tag{2}
$$

For the end values $A=D(s,0)$ and $B=D(s,\ell)$, using just the two adjacent centers $C_{\rm prev}=Y(s,0)$, $C_{\rm next}=Y(s,\ell)$ gives
$$
      A=C'_{\rm prev}\cdot T/v,\qquad B=C'_{\rm next}\cdot T/v,
      \qquad D=1+\frac{(A-1)\sin(\ell-t)+(B-1)\sin t}{\sin\ell}.        \tag{3}
$$
The last equality is the harmonic interpolation of $D-1$. Thus if a previous center is constant, $A=0$ and nonnegativity at the initial end forces $B\ge1-\cos\ell$. If the next center moves, the product of $B$ and the starting $A$ on the next belt is $(T\cdot T_{\rm next})^2$. In (3) all velocities are taken with the same choice of $s$ on the seam.

## The pressure equation and a regular seam

Assume $D>0$ inside each belt under consideration. Then its pressure has only the matching sign and the $U$ line by the focal center estimate (3) of the [rolling-center proof](./R940-rolling-centers-localize-pure-pressure-even-at-C11-regularity.md), using (1) and continuity of the two principal values. For its positive position pressure $p$ in these coordinates we have
$$
                       \partial_{tt}p+p=-g\,ds\,dt .                  \tag{4}
$$
Indeed use the [joint center equation](./R940-convex-center-potentials-localize-pressure-even-for-accumulating-double-feet.md). On smooth tests of the position alone, the acting operator in that equation is $\partial_{tt}$, by $X_{tt}=\sigma N$. All compactly supported $C^2$ position tests are available by approximation. On a regular chart they realize product tests in $(s,t)$ by ordinary local extension. Formula (2) gives the sign.

Locally $p$ is a continuous function of $t$ with transverse measure coefficients. More precisely, after subtracting the sine-kernel particular solution of (4) from any interior station, the remainder is $\cos t\,dp_0(s)+\sin t\,dp_1(s)$ times $dt$. Pair first with transverse tests and determine the coefficients by two fixed longitudinal moments on an interior interval. These determine finite signed measures on compact transverse subintervals and the representation extends to the full open arc by uniqueness of the scalar distributional equation. In particular the values and $t$ derivatives at both edges are well defined as transverse measures, also when $\ell$ varies, by substitution in the formula. The value traces are nonnegative since the longitudinal densities are continuous after taking a common dominating transverse measure.

Consider a seam between two opposite belts with $D>0$ up to that seam on **both** sides. Each arc is transverse to the seam since $v(1+D)>0$. Orient the first arc to end there and the next to start there. Then both entering and leaving unit tangents have strictly positive component on the same surface conormal $n$ pointing from the first belt to the next. There is no focal pressure on the seam itself. To verify this, near every site of the seam at least one of the two one-sided continuous shape matrices has a strict gap for any given sign, simultaneously for all tangent directions. Indeed take the side with the opposite saturated sign and use $D>0$ and finiteness in (1). In the nonnegative smoothed center test $u\cdot DC_{\sigma,\eta}u$, that side has a uniformly positive fraction of the mass in each small spatial ball, by regularity of the edge and the normal chart. Its tangential gap persists on a smaller normal tube. Thus the lower limit is strictly positive at the seam for each sign. Fatou's lemma and the focal estimate exclude pressure there.

The value density $h\,dA$ gives no seam mass either. Integrate (4) by parts in $t$ using a smooth position test $f$ crossing the seam. Interior contributions agree with the prescribed load. The remaining identity, after dividing by the first sign, is
$$
     \int \big[\partial_{U_1}f\,dp_{\rm end}^{\,1}
                       +\partial_{U_2}f\,dp_{\rm start}^{\,2}\big]
      -\int f\,\big[d(\partial_t p)_{\rm end}^{\,1}
                               +d(\partial_t p)_{\rm start}^{\,2}\big]=0 .
                                                                         \tag{5}
$$
The notation $dp$ in (5) means the transverse trace measure, not its derivative. The two incoming signs agree in (5) because reversing the sign and switching to the starting edge each changes the integration-by-parts sign. Equivalently the same identity follows by integrating $\partial_{tt}f$ on each arc of the original charts, with no differentiation of any transverse measure.

Choose $f$ zero on the edge, with derivative equal to a nonnegative multiple of $n$ there. Such first jets are available by using edge coordinates and approximation in $C^1$, sufficient after (5) is obtained. Positivity of the value measures and of both conormal velocities gives
$$
         p_{\rm end}^{\,1}=p_{\rm start}^{\,2}=0,\qquad
               (\partial_t p)_{\rm end}^{\,1}
                         +(\partial_t p)_{\rm start}^{\,2}=0 .          \tag{6}
$$
For the second equality use arbitrary edge values. If different transverse coordinates are chosen the two derivative measures are first pushed to the same edge.

## Whole arc between regular seams

With zero value traces at both ends, the determinant $\sin\ell$ is strictly positive, so the homogeneous coefficients are absolutely continuous with respect to $ds$ and there are no singular transverse terms. The unique solution with these traces is
$$
          p(s,t)=\int_0^\ell
              \frac{\sin(\min(t,z))\sin(\ell-\max(t,z))}{\sin\ell}
                               g(s,z)\,dz                              \tag{7}
$$
as a density with respect to $ds\,dt$. The start and end force densities are
$$
 \begin{aligned}
 A_{\rm force}=\partial_t p(s,0)
      &=\frac1{\sin\ell}\int_0^\ell\sin(\ell-z)g(s,z)\,dz,\\
 B_{\rm force}=-\partial_t p(s,\ell)
      &=\frac1{\sin\ell}\int_0^\ell\sin z\,g(s,z)\,dz .
 \end{aligned}                                                        \tag{8}
$$
They are nonnegative, and both are strictly positive whenever the source on the arc is nonzero. By (6) the end force is exactly the start force on the next belt. In particular a zero source on one arc of a regular chain between such seams forces the adjacent sources also to vanish, with the common transverse registration. The density and force formulas are continuous for continuous regular data. Total pressure on an arc is given by
$$
       \int_0^\ell p(s,t)\,dt=
           \int_0^\ell \left(\frac{\cos(t-\ell/2)}{\cos(\ell/2)}-1\right)
                                                        g(s,t)\,dt .
$$
This follows by integrating (7). The pressure and load of the same arc therefore satisfy an explicit sharp bound with factor $\sec(\ell/2)-1$.

These results require neither zero load nor free boundary conditions at a regular sign switch. They leave possible chains with matched nonzero forces and also singular transitions at $D=0$, which require separate analysis.
