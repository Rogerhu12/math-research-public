# A complete flat return forces a minimum intrinsic radius gain on the adjoining bridge

**Proved for the exact fixed material and prescribed hard physical patches.** The R935 metric with SHA-256 b9aa1deeac204af28b94e7b4bbdce223f76744a541dbc7634cb0aca249afc6b6 has no closed $C^2$ isometric realization satisfying the specified hard patch data and ${\rm reach}\ge .03\,{\rm diam}(F_0)$. Already the initial image gives a contradiction. The bridge and the unknown part of its flat return may have arbitrary angular dependence. The argument supplies no numerical lower bound on a nonzero Gram error.

## 1. The rising circumference and its boundary curvature

Use intrinsic distance $s$ directed from the returning disk into the bridge, with $s=0$ at their common circle. Write the metric $ds^2+D(s)^2\,dp^2$, where $p$ has period $2\pi$, $D(0)=R$, $D_s(0)=1$. For an isometric immersion $F$, put $P(p)=F_s(0,p)$, $T(p)=F_p(0,p)/R$, choose a continuous unit normal $N$, and set $c(p)=II_{pp}(0,p)/R$. The connection of the stated metric gives $T_p=-P+cN$. Suppose the principal curvatures have absolute value at most $1/\tau_0$. Each curve $s\mapsto F(s,p)$ is a unit-speed geodesic. Its tangent at distance $t\le\pi\tau_0/2$ has turned by at most $t/\tau_0$. Thus $F_s(t,p)\cdot P(p)\ge\cos(t/\tau_0)$ and $|F_s(t,p)\cdot N(p)|\le\sin(t/\tau_0)$.

Testing the new circumference against the **initial** tangent and integrating by parts in the common material angle gives
$$
 2\pi [D(s)-R]\ \ge\
 \int_0^{2\pi} (F(s,p)-F(0,p))\cdot (P(p)-c(p)N(p))\,dp .
$$
With $A=(2\pi)^{-1}\int |c(p)|\,dp$, integration along the radial geodesics yields
$$
 D(s)-R\ \ge\ \tau_0\{\sin(s/\tau_0)-A[1-\cos(s/\tau_0)]\}.
 \tag{1}
$$
This calculation needs the curvature bound on the tested segment. The sign of the Gaussian curvature away from the initial circle plays no role in (1). If $A\le2$ and $s=\tau_0\arctan(1/2)$ is available, the required gain is at least $\tau_0(\sqrt5-2)$.

## 2. Which flat disk and which physical points are prescribed

The exact R935 descriptor gives $R=D(j)$, constant $D_{\max}$ on its middle plateau, $j> .97$, and right base speed $c_r>2.86$. Its rational bounds are
$$
 1.3343<R<1.335,\qquad 0<D_{\max}-R<.023 .
$$
The full return has $|D_s|=1$, hence its development uses ordinary polar coordinates $(r,p)=(D,p)$. On the right bridge, in the original increasing coordinate $y$, the speed $V(y)\ge c_r$. Directed into the bridge the radius slope is $D_s=S_7((y-y_s)/(j-y_s))$ on $y_s<y<j$, and zero on $.6<y\le y_s$. Here $S_7(t)=35t^4-84t^5+70t^6-20t^7$, with positive open derivative. The orientation gives $D_{ss}<0$ on the open shoulder, so $K>0$ up to the common circle from the bridge side. The available arclength to $y=.6$ is at least $c_r(j-.6)>.05$. All of this follows from the same integral for $D$ and the same positive speed polynomials as the frozen metric.

At phase zero, the hard flat collar and the prescribed end sheet reach $r=.80$. Their upper unmarked development in Cartesian material coordinates $(x,v)$ is
$$
 (C(x),v,47/40+B(x)),\qquad (C',B')=(\cos\alpha,\sin\alpha).
$$
The lower physical sheet is its reflection across the horizontal plane. The small stationary marks are confined to the interior of the flat central disk. For the proof, replace the marked center by its prescribed unmarked continuation inside the undisturbed open collar. Equivalently, glue the flat Euclidean disk of radius .80 with the displayed map to the candidate's flat annulus. The two maps agree to second order, and in a collar where both are prescribed. This produces an auxiliary flat $C^2$ immersion on the whole disk $B_R$. The outer circle, every unknown exterior point and the world positions used for the diameter are points of the original shell. The replacement only permits using the flat-disk theorem through the marked interior.

The true fold angle is constant on $|x|<.31$ and on each component of $.53<|x|<.80$. On either open strip $.31<\pm x<.53$ it is a signed nonzero multiple of the strictly increasing quintic step, with total variation on the two strips exactly $b_++b_-=1/400+1/640$. Thus its second form, up to the global normal sign, is $\alpha'(x)\,dx^2$. On $|x|\le .4$, $|B(x)|\le .4/400$. These statements use the mathematical sine and cosine primitives prescribed for the true hard sheet. The truncated Taylor/float field in the numerical solver is an evaluator with its separately identified discrepancy.

## 3. Where the second form of any returning disk can live

For a $C^2$ isometric immersion of the flat disk, every point with nonzero second form lies on a straight material chord extending to both sides of the boundary. The entire derivative of the immersion is constant on the chord. Distinct such chords have disjoint interiors and avoid open affine regions. These statements are Definition 1.1, Remark 1.2, Theorem 1.3, Corollary 2.8 and Lemma 2.9 of De Lellis and Pakzad, *The geometry of $C^{1,\alpha}$ flat isometric immersions*. The theorem is valid at local little Hölder regularity $c^{1,2/3}$, which includes the immersion here. [Publisher's full text](https://www.cambridge.org/core/journals/proceedings-of-the-royal-society-of-edinburgh-section-a-mathematics/article/geometry-of-c1-flat-isometric-immersions/56F028D9BB357E083E00A208675DA5AC)

At each point of either prescribed nonflat strip the zero direction of its rank-one second form is $\partial_v$. For every $x$ in either strip the whole chord of $B_R$ is therefore this vertical line. Integrating its known derivative from a point of the hard disk recovers the displayed physical sheet on that whole strip, including its position and, by differentiation of the family, its whole second form. In particular the upper point on the positive end of the $x=.4$ chord and the lower point on its negative end have distance squared at least
$$
 4\{R^2-.4^2+(47/40-.4/400)^2\}>3.4^2.
$$
The required reach of the initial closed shell exceeds $\tau_0=.102$. The curvature bound $1/\tau_0$ follows by taking the local limit in the two-sided tangent ball inequalities. On the auxiliary disk, the replacement central sheet is planar near the marks.

Consider the remaining points with nonzero second form. Their chords cannot enter the prescribed disk $r<.80$: in it they would either hit one of the known vertical rulings or enter an open affine patch. The interfaces of these patches are segments of vertical lines. A chord contained in such an interface has zero second form on that line by continuity from the adjacent forced strip. Discard these lines in the area estimate. Nor can a free chord cross either of the two entire forced vertical strips. Its endpoints therefore lie on one of the two outside circular arcs $x>\!.53$, $x<-\!.53$, each of angular length $w=2\arccos(.53/R)$, or on one of the two central arcs $|x|<.31$, each of angular length $v_0=2\arcsin(.31/R)$. A chord from the upper central arc to the lower one would meet $r<.80$ at $v=0$. All four arcs have length less than $\pi$. Avoiding the inner disk bounds the minor circular angle of each free chord by $u=2\arccos(.80/R)$.

For every free chord take the closed circular segment on the minor arc side. It includes the chord itself. Inside any of the four arcs, endpoint intervals are nested or have disjoint interiors: partially overlapping, non-nested intervals would give crossing straight chords. Include limits of intervals in their compact endpoint square. The nesting-or-disjoint property and the length bound $u$ persist. Every interval of positive length is contained in a maximal interval (maximize length among the closed set of intervals containing it). The positive-length maximal intervals have disjoint interiors, hence form a countable collection. Their circular segments cover all free points with nonzero second form. Their areas sum to at most
$$
 \mathcal A_{\rm free}
 \le {R^2\over2}\,[2f(u)+2f(w-u)+2f(v_0)],
 \qquad f(t)=t-\sin t .
 \tag{2}
$$
Indeed each circular segment of angle $t$ has area $R^2 f(t)/2$. Here $u<w<2u$ and $v_0<u$. For total interval length at most $w$ and each length at most $u$, convexity and monotonicity of $f$ give the maximum $f(u)+f(w-u)$, by transferring length toward the largest interval. Finite partial sums establish the same upper bound for a countable family. For a central arc the bound is $f(v_0)$.

## 4. A signed boundary integral bounds the available curvature

Let $b$ be the continuous second form on the Cartesian development of the auxiliary disk. The flat Codazzi equations give $b={\rm Hess}\,h$ for a $C^2$ scalar potential $h$ on the disk. For this regularity the equations hold distributionally: $F_{ij}=b_{ij}N$, third weak partials commute, and testing the resulting divergence against the $C^1$ normal cancels its first-derivative terms because $N\cdot N_i=0$. Twice applying the Poincaré lemma on the disk gives $h$. On the boundary with its unit tangent $t$, $c=Rb(t,t)$. Integration on the Euclidean circle and the divergence theorem give
$$
 \int_0^{2\pi} c(p)\,dp
   =\int_{\partial B_R} b(t,t)\,d\ell
   ={1\over R}\int_{\partial B_R}\partial_r h\,d\ell
   ={1\over R}\int_{B_R}{\rm tr}\,b\,dx\,dv .
 \tag{3}
$$
One can first integrate over smaller disks and take the limit. On the adjacent connected positive-curvature band the continuous second form is definite with a single sign, as follows from the Gauss equation. Its limit makes $c$ weakly of that sign on the whole circle. Gauss at this regularity follows as well by mollifying the immersion locally in $C^2$, taking the derivative terms of its intrinsic curvature formula in distributions, and then using continuity on both sides. Consequently $\int|c|=|\int c|$.

Flatness makes $b$ have rank at most one. Thus $|{\rm tr}\,b|\le1/\tau_0$ on the unknown annulus. The absolute integral over the forced strips is at most $2R(b_++b_-)$, and the other prescribed open regions are planar. Equations (2) and (3) give the explicit bound
$$
 A\le {b_++b_-\over\pi}
       +{R\over4\pi\tau_0}\,[2f(u)+2f(w-u)+2f(v_0)]<2 .
 \tag{4}
$$
For example $1.84<u<1.86$, $w<2.33$, $0<w-u<.49$, $v_0<.48$. Use $\sin(1.86)>.95$, $f(.49)<.49^3/6$, $f(.48)<.48^3/6$, and $\pi>3.14$. All inequalities have strict slack. In (1) take $s=.102\arctan(1/2)<.05$. Then $D(s)-R\ge .102(\sqrt5-2)>.024$, contradicting the actual $D_{\max}-R<.023$.

The obstruction uses the original marked hard end poses and the reach required at phase zero. It applies with the union of both stationary disks as the grip. The two-disk union is permitted by the problem. No unproved estimate about the distance between distinct phases, no choice of symmetry for the unknown bridge, and no quantitative near-isometry stability assertion enters the argument.
