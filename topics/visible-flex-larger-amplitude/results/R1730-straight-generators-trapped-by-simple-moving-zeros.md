# R1730. Simple moving zeros of normal curvature trap whole straight generators at finite spatial regularity

This rules out a smooth completion of the physical waist of [R1722](R1722-a-threefold-belt-with-moving-inflections-and-six-whole-polar-returns.md) by **any** metric or topology. No analyticity in either variable, angular truncation, orbit field, finite-dimensional height space, or temporal smoothness of the continuation is used. The actual threshold below is stronger than spatial $C^2$.

## Statement

Take a fixed arclength arc on a compact material surface without boundary. Consider strongly spatially $C^2$ continuous immersions on a compact interval of times, with the same induced metric. Along the arc let $T$ be its tangent, $E$ one of its intrinsic unit conormals, and choose the normal consistently. Put
$$
      (l,m,n)=(II(E,E),II(E,T),II(T,T)).
$$
Suppose the following hold.

* $m=0$ along the arc throughout the interval.
* On a nontrivial compact subarc $I$, two of the times give opposite strict signs of $n$ at every point. At every time any zero of $n$ on $I$ is simple as a function of arclength.
* There is a uniform spatial $C^{4,1}$ bound in a fixed smooth atlas. Here the fourth derivatives need only be Lipschitz.

Then this family cannot exist. Neither the arc nor its space image needs to be a full circle, geodesic or planar. We take the material arc smooth, or $C^{4,1}$. In particular the theorem applies to a moving planar geodesic on a smooth surface with a swept interval of simple inflections, for which the conormal is a constant vector in space and $m=0$.

The local result giving this contradiction is propagation along every geodesic starting in the conormal direction on $I$. All these geodesics remain straight in space **throughout their regular continuation**. There is no loss of material width at the ends of $I$. The estimates are local and include one-sided initiation at a boundary.

## A spatial interpolation estimate at the moving zeros

Use the common normal geodesic map $(s,u)$ with $u$ arclength on $I$ and $\partial_s=E$, $\partial_u=H T$, $H(0,u)=1$. Work on any strip of regularity of that map, without requiring global injectivity. With the same symbols for the transported entries, the intrinsic and extrinsic equations are
$$
     H_{ss}=-KH,\qquad (H^2m)_s=H l_u,\qquad (H n)_s=m_u+H_s l,\qquad
     K=ln-m^2.                                                     \tag{1}
$$
All bounds below are uniform on small compact strips. In particular $l$ is $C^{2,1}$ in $u$ with a common bound, and $n,n_u$ are jointly continuous. Indeed the induced metric is $C^{3,1}$, the geodesic system has $C^{2,1}$ coefficients, and the pair consisting of the geodesic and its unit velocity is $C^{2,1}$ in the initial parameter. This last fact follows by differentiating the flow equation twice and estimating differences of the resulting integral equations using the Lipschitz second derivatives. Use the oriented unit perpendicular to the velocity for $T$. The second forms are $C^{2,1}$ in the original atlas. Joint continuity through third spatial derivatives of the maps follows by compactness and strong $C^2$ continuity.

Near $s=0$ the two strict signs persist, and there are $b,c>0$ such that
$$
              |n(s,u,t)|<b \quad\Longrightarrow\quad |n_u(s,u,t)|>c
                                                                    \tag{2}
$$
by compactness. Let $q(s)=\max_{u\in I,t}|m(s,u,t)|$. At each $u$ choose a time with $n=0$ by continuity. The **same** $K$ applies at all times, so (1) gives
$$
            -q(s)^2\le K\le0,\qquad |l n|\le q(s)^2.                \tag{3}
$$
There is no regularity requirement on the chosen zero time.

For $0<q$ sufficiently small put $h=\sqrt q$. For each $u$, take six points at distances $h,2h,\ldots,6h$ on one side of $u$ within $I$, possible for $12h<|I|$. For each fixed time at most one of the six points can have $|n|<ch/3$. Otherwise the bound on $|n_u|$ puts the entire intervening segment inside $|n|<b$ for sufficiently small $h$. By (2) its derivative keeps sign and its variation is at least $ch$, a contradiction. At three of the good points (3) gives $|l|\le 3h^3/c$. Evaluating the second order Taylor polynomial of $l$ at $u$ there, the remainder is uniformly $O(h^3)$. The three signed integer nodes in the rescaled coordinate belong to a fixed finite set of invertible Vandermonde systems. Consequently
$$
                  |l|\le C h^3,\qquad |l_u|\le C h^2=C q.           \tag{4}
$$
For $q=0$ this follows by density from (2),(3). This estimate works right up to either endpoint. There is no division by $n$ at a point selected in advance and no differentiation of the film in time.

## Propagation without a seam assumption

Initially $q=0$. Integrating the second equation in (1) and using (4) on a sufficiently short strip gives
$$
                   q(s)\le C'\int_0^s q(v)\,dv.
$$
Hence $m=l=K=0$ there. Write $a(u)=H_s(0,u)$. Then
$$
               H=1+a(u)s,\qquad n(s,u,t)=n(0,u,t)/H.
$$
Each geodesic has zero space acceleration. At every finite limit of this continuation with $H>0$ on the whole closed interval $I$, the two strict signs and simplicity of all zeros persist by the displayed formula. We may restart the same argument with the positive initial $H$ and the same $u$ variable. Within a boundaryless complete surface the geodesic map exists for every finite parameter. Its transverse variation is the perpendicular Jacobi field with signed length satisfying (1), so a first loss of regularity would require $H=0$. At such a first zero the formula for $n$ at one of the two strict signs contradicts bounded second form. Thus the image contains a unit straight ray, impossible by compactness. This proves the statement.

A version with boundary follows by the same proof. On a compact side with the given arc on its boundary and conormals pointing inward, the first returning geodesic of the closed interval of labels must hit a boundary with $K=0$ at the contact. Here a uniform initial collar, existence until first boundary contact and compactness give the first contact if continuation is bounded in parameter. A boundary lying behind the emitted rays is unavailable. For $C^2$ welds to a patch with strictly positive intrinsic curvature even on its rim, the continuous determinant of the shape operator excludes contact with that rim.

## The threefold input and the spatial threshold

For R1722 the initial vertical unit conormal gives $m=0$ and $a=0$. The signed normal curvature up to an overall sign is
$$
       1-3A(t) x+6B(t)(2x^2-1),\qquad x=\cos(3u+\pi t).
$$
Here $A=.735+.020t$, $B=.027t$. At $u=0$ the signs at the endpoint times are opposite. The polynomial is strictly decreasing on $[-1,1]$, and its endpoint values have strict opposite signs at every time. This gives an entire interval of simple swept zeros. The same argument works whenever $3\min A>24\max|B|$ and $3\min A>1+6\max|B|$.

For this particular input one can even drop **uniformity** in the spatial $C^{4,1}$ assumption. In a fixed finite atlas with compact subcharts the times with all these norms bounded by an integer form a closed set, by compactness through derivative four and preservation of the Lipschitz bound. If every realization is $C^{4,1}$, Baire's theorem gives a nonempty open time interval of uniform bounds. The unique interior polynomial root is real analytic in $t$ by simplicity. Its zero label $(\arccos x(t)-\pi t)/3$ is nonconstant on every interval by analyticity and the disjoint ranges at the two endpoint phases. On the uniform interval choose two nearby times on opposite sides of a regular crossing, then a smaller closed label interval with strict signs. This suffices for the proof.

In the boundary version the exact vertical launches can never return to the original waist plane, and the positive-curvature pole disks in R1722 supply no other possible contact. A free annular return with quintic splines and even unlimited angular resolution fails if it has the stated spatial bounds and represents a true common metric. The local curved corridors of R1722 were deliberately placed outside the swept zeros, and do not close the trapped generators. This argument also applies to nonanalytic interiors. It gives no obstruction for general spatial $C^2$ continuations and no quantitative tolerance floor for a sequence losing the derivative bounds.
