# Constructing a thick C² motion from finite three-dimensional distance inequalities with no derivative data

**Proved.** Fix a connected smooth closed material surface $M$, a positive $C^{1,1}$ metric $g$ and $R>0$. Put
$$
          c_R(u)=2R\sin\big(\min\{u/(2R),\pi/2\}\big).
$$
Let $h>0$ be small and $\eta=h^6$. Choose any finite $\eta$-net $P$ for $d_g$. The only unknowns at a time are points $x_p\in\mathbb R^3$ for $p\in P$. Impose, on **every pair**,
$$
     c_R(d_g(p,q))-\eta\le |x_p-x_q|\le d_g(p,q)+\eta.             \tag{1}
$$
The additive allowances can be any fixed multiple of $\eta$, with corresponding changes to constants. From such coordinates alone one can construct an entire smooth embedding $F$ with
$$
 \begin{split}
          \|F^*e-g\|_{g,\rm op}&\le C h^2,\qquad
              \operatorname{reach}F\ge R-Ch,\\
          \max_{p\in P}|F(p)-x_p|&\le Ch^2,\qquad
                 \|DF\|+\|D^2F\|\le C .                            \tag{2}
 \end{split}
$$
The construction is linear on point coordinates and preserves translations. Constants and the smallness threshold depend only on the fixed geometry and charts. A continuous path of such finite arrays gives a motion continuous in spatial $C^2$ with (2). A finite chain with corresponding point differences $\le\eta$ gives the same by linear interpolation, enlarging the allowance to $3\eta$.

In particular the leading curvature constant here is **$1/R$**, without a fixed factor loss. A single three-point second difference using the two extreme distance bounds would give $2/(\sqrt3 R)$ in the small-scale limit. The proof uses an increasing number of sample points on a shorter segment inside each smoothing chart.

## Nearest labels and local almost planar coordinates

Extend the positions to a bounded measurable map $X$ on $M$ by the nearest net label with fixed tie breaking. Boundedness here can be understood after translating one position to the origin. Since $c_R$ is increasing and 1-Lipschitz we have for every pair
$$
      c_R(d_g(x,y))-C\eta\le |X(x)-X(y)|\le d_g(x,y)+C\eta .        \tag{3}
$$
Average in the fixed charts at scale $h$ and combine by a partition of unity as in the [material net theorem](./R940-linking-position-nets-of-thick-spheres-with-only-quadratic-added-metric-error.md). Take the kernel smooth, even, of integral one, nonnegative and supported on a unit ball before rescaling. This gives the claimed linear rule, equivalently by integrating the fixed kernels over the material Voronoi regions. We prove the estimates without differentiating $X$.

At the point under consideration choose local coordinates $z$ centered there, normalizing $g(0)=I$ and eliminating its first derivatives at zero by a quadratic coordinate change. These have uniformly bounded derivatives through every needed fixed order on common small patches. Then $g(z)=I+O(h^2)$ on balls of any fixed multiple of $h$, by $C^{1,1}$. The distances on these balls differ from ordinary distances by $O(h^3)$, by straight comparison and the fact that a minimizing geodesic stays in a fixed enlarged ball. By (3), $c_R(u)=u+O(u^3)$ at zero and $\eta=h^6$, every **squared** image distance there differs from its Euclidean coordinate square by $O(h^4)$.

Use the two image differences from zero to $h e_1,h e_2$ divided by $h$. Their Gram is $I+O(h^2)$. Their span is a plane with isometric identification $A:\mathbb R^2\to\mathbb R^3$ obtained by orthonormalization. Subtraction of squared distances to the three points gives throughout the ball
$$
   X(z)=X(0)+Az+ A\,O(h^3)+n\,O(h^2),                             \tag{4}
$$
where $n$ is perpendicular to the plane. Indeed the two projected components have error $O(h^4)/h$, and the residual perpendicular component has square $O(h^4)$. All charts contributing at this center can use this same plane.

Write $Z$ for a single chart convolution. Applying derivatives to its kernel in (4) costs $O(h^{-j})$ for order $j$. The coordinate function $z$ itself is smooth in that chart, with uniformly bounded derivatives; its convolution differs in value and first derivative from itself by $O(h^2)$ by evenness. Hence $Z-X=O(h^2)$ at the center, and
$$
                DZ=A\,Dz+A\,O(h^2)+n\,O(h)
$$
there, with derivatives expressed in any common chart. The Gram error is $O(h^2)$. The same conclusions hold for the partition average $F$, since derivatives of the partition multiply differences of size $O(h^2)$. In particular the maps are immersions. Also $\|D^j Z\|\le C h^{2-j}$ for $2\le j\le4$ locally, by using (4) at each center. The second derivative bound extends to $F$.

## Recovering the normal acceleration from short discrete velocities

Work first in a single averaging chart at center $x$. Let $v$ be any unit vector for $g(x)$ and $a=-\Gamma_x(v,v)$ the source coordinate acceleration for a geodesic. For every $y$ in the averaging ball use the same translated quadratic path
$$
          \gamma_y(s)=y+sv+\tfrac12s^2 a,\qquad |s|\le l/2,
                       \qquad l=h^{3/2}.
$$
Its covariant acceleration has norm $O(h)$ by Lipschitz continuity of the Christoffel symbols and boundedness of $a$. Its speed is $1+O(h)$.

We use the energy estimate
$$
  \frac1l\int_{-l/2}^{l/2}|\dot\gamma_y|_g^2\,ds
       -\frac{d_g(\gamma_y(-l/2),\gamma_y(l/2))^2}{l^2}
                           \le C h^2l^2.                            \tag{5}
$$
For a proof, let $\beta$ be a constant-speed minimizing geodesic with the same ends. It stays in the chart and has bounded coordinate velocity. The difference $w=\gamma_y-\beta$ vanishes at both ends and satisfies $\|w''\|_\infty\le Ch+C(\|w\|_\infty+\|w'\|_\infty)$ from the coordinate equations. Integrating with zero boundary values gives $\|w'\|_\infty\le Cl\|w''\|_\infty$ and $\|w\|_\infty\le Cl^2\|w''\|_\infty$. Absorb the small terms. Taylor expansion of the energy at $\beta$ has zero first variation; its remainder is bounded by $Cl(\|w\|_\infty^2+\|w'\|_\infty^2)$ by $C^{1,1}$ regularity. This proves (5).

Divide the segment into $N=\lceil h^{-1/2}\rceil$ equal intervals of length $b=l/N$. Write $s_j$ for their midpoints, $v_j$ for the forward differences of $X\circ\gamma_y$ on them divided by $b$, and $\bar v=N^{-1}\sum v_j$. The upper bound of (3), with Cauchy–Schwarz on each subarc, gives
$$
          N^{-1}\sum |v_j|^2\le l^{-1}\int|\dot\gamma_y|_g^2+
                                                         C\eta/b .
$$
The long chord gives $|\bar v|\ge (c_R(d)-C\eta)/l$ with $d$ the endpoint distance in (5). Since $c_R(d)^2=d^2-d^4/(12R^2)+O(d^6)$ and $d\le l(1+Ch)$, subtraction yields
$$
 \frac1N\sum |v_j-\bar v|^2
    \le \frac{l^2}{12R^2}(1+Ch)+C(h^2l^2+l^4+\eta/b).
$$
Here $\eta/(b l^2)=N\eta/l^3=O(h)$. Using $\sum s_j=0$ and $N^{-1}\sum s_j^2=l^2(1-N^{-2})/12$, Cauchy–Schwarz gives
$$
             \left|\frac{\sum s_j v_j}{\sum s_j^2}\right|
                                \le 1/R+C h.                        \tag{6}
$$
This is the needed sharp coefficient. Using two subintervals only would leave the factor $(1-1/4)^{-1/2}$.

## From the discrete estimate to the actual surface

Integrate (6) with the chart kernel in $y$ centered at $x$. Translation of $\gamma_y$ by $y-x$ shows that the resulting vector on the left before the norm is exactly the same finite difference expression for $Z(\gamma_x(s))$. It annihilates constant, linear and cubic terms in $s$ by symmetry, and gives the second derivative for any quadratic. Its error from the second derivative at zero is bounded by $Cl^2\sup|(Z\circ\gamma_x)^{(4)}|$. Indeed apply the third-degree Taylor expansion to the function, bounding the derivative of the remainder by $C l^3$ times the fourth derivative bound on each subinterval before averaging the forward slopes. This error is $O(l^2 h^{-2})=O(h)$. Consequently
$$
                |(\nabla^g dZ)(v,v)|\le 1/R+C h .
$$
In the partition sum the first derivatives of partition functions multiply first derivative differences $O(h)$ by (4), and the second derivatives multiply value differences $O(h^2)$. Thus the same estimate holds for $F$. Projection onto the unit normal and the first form bound give absolute principal curvatures at most $1/R+C h$.

The pointwise approximation $|F-X|\le Ch^2$ and (3) separate any pair beyond a fixed small positive material distance. Uniform second derivative and immersion bounds separate all closer pairs, proving embedding. To see the whole tube estimate, suppose a point has two distinct nearest points on this surface, at common distance $\rho<R$. Denote their chord length by $q$ and their material distance by $u$. If $u$ is below a fixed small threshold, the normal-chord comparison along a short geodesic in the material net proof gives $\rho\ge R-Ch$. For larger $u$ there is a uniform positive lower bound $q_0$ on $q$ and
$$
                      c_R(u)\le q+C_1 h^2 .
$$
If $q+C_1h^2\ge2R$ then $\rho\ge q/2\ge R-O(h^2)$. Otherwise the intrinsic distance on the new surface obeys
$$
  2\rho\arcsin(q/(2\rho))\le d_F\le(1+C h^2)u
      \le(1+C h^2) 2R\arcsin((q+C_1 h^2)/(2R)).
$$
The lower bound follows by projecting any joining path radially onto the empty open ball's boundary, without increasing length. The last expression is at most $2R\arcsin(q/(2R))+Ch$ by the half-Hölder estimate for arcsine. The negative derivative of $2r\arcsin(q/(2r))$ with respect to $r$ is bounded below by a positive constant on $q/2<r\le R$ for $q\ge q_0$, by differentiating and using $\tan\theta>\theta$ for $0<\theta<\pi/2$. Thus $\rho\ge R-Ch$. This proves (2) including nonlocal contacts.

The distance window is motivated by Jean-Daniel Boissonnat, André Lieutier and Mathijs Wintraecken, [The reach, metric distortion, geodesic convexity and the variation of tangent spaces](https://doi.org/10.1007/s41468-019-00029-8) (2019), Theorem 1. In particular the inequalities with zero allowance are necessary for exact isometric embeddings of reach at least $R$. The argument above gives the reverse **finite-net reconstruction** without assuming any surface in advance. With an invariant choice of the charts and of extension weights (average over all nearest labels in ties), symmetry is preserved. For a prescribed $C^{2,1}$ reference position used at one knot, its reconstruction differs in $C^1$ by $O(h^2)$ and in $C^2$ by $O(h)$ by evenness and the $O(\eta)$ extension error before smoothing. The same correction can be added throughout as in the material net proof if that knot is to be exact. No claim that the required arrays exist at every resolution on the current sphere is made.