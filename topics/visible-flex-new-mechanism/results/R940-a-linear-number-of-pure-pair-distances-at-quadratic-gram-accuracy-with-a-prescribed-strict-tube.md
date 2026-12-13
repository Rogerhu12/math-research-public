# A linear number of pure pair distances at quadratic Gram accuracy with a prescribed strict tube

**Proved.** Fix a smooth connected closed material surface, a positive $C^{1,1}$ metric $g$ and $R>0$. For every $0<R'<R$ there is a linear reconstruction with the following properties, for all sufficiently small label spacings $h$.

* Use any $h$-net in material distance with separation at least $c h$ for fixed $c>0$. At a pose the variables are its $\asymp h^{-2}$ positions in three-space. Only $O_{R'}(h^{-2})$ **pair distance** tests are needed. All restrictions of exact isometric embeddings with reach at least $R$ pass, including $C^{1,1}$ ones.
* A finite chain of passing arrays with maximum corresponding point jump at most $B h^2$ gives a motion of closed $C^2$ embeddings continuous in spatial $C^2$, with **one fixed** $g$, whole Gram error $O_{R'}(h^2)$ and reach at least $R'$ everywhere. The reconstruction moves the positions from their linear time interpolants by $O_{R'}(h^2)$ at the labels. There is no bound on the number of links and no accumulation of losses.
* One can take $R'$ above the desired tube threshold when designing a search with geometric slack. The reconstructed diameter and optimal material displacement differ from their finite-array versions by $O_{R'}(h^2)$. For unmarked Hausdorff displacement the error is $O_{R'}(h)$. The estimates also apply to arbitrary continuous paths of passing arrays.

The [earlier linear construction](./R940-a-linear-number-of-constraints-for-a-thick-material-motion-at-quadratic-strain-accuracy.md) imposes a separate second-derivative constraint per cubic cell. The [distance-only construction](./R940-constructing-a-thick-C2-motion-from-finite-three-dimensional-distance-inequalities-with-no-derivative-data.md) uses a much finer net and all pairs. The [connected limit test](./R940-exact-motions-and-exact-connected-sets-from-two-different-finite-position-tests.md) uses only sparse distances for eventual limits. Here the finite array itself yields the actual thick motion at the stated accuracy. The principal step is to recover the sharp curvature coefficient by a continuous velocity variance on the **slices of the smoothing kernel**, even with no derivative data or grid structure.

## Tests and quantitative version

Take a smoothing scale $H$ with $H$ and $h/H$ sufficiently small, and put
$$
   \delta=H^2+(h/H)^2,\qquad
   c_R(d)=2R\sin(\min(d/(2R),\pi/2)).
$$
Use fixed $B\ge0$ and a sufficiently large fixed $K$. For label positions $x_i$ at $p_i$ write $d=d_g(p_i,p_j)$. Require
$$
 \begin{array}{ll}
 |x_i-x_j|^2\le d^2+B h^4 & (d\le K h),\\
 |x_i-x_j|^2\ge c_R(d)^2-B h^4 & (d\le K H).
 \end{array}                                                        \tag{1}
$$
Also select from the labels a $\sqrt\delta$-net of size $O(\delta^{-1})$, by greedy separation at half this size, and impose
$$
 |x_i-x_j|^2\ge c_R(d)^2-B\delta
         \quad\text{on its pairs with }d\ge\pi R/2.                  \tag{2}
$$
In particular no distances at intermediate scales between $KH$ and $\pi R/2$ are needed. Exact positions pass by the metric distortion theorem of Jean-Daniel Boissonnat, André Lieutier and Mathijs Wintraecken, [The reach, metric distortion, geodesic convexity and the variation of tangent spaces](https://doi.org/10.1007/s41468-019-00029-8), 2019, Theorem 1. The $C^2$ case also follows from the elementary [chord argument](./R940-a-quadratic-reach-budget-for-straight-interpolation-of-material-positions.md). On the line segment of any passing pair of arrays the upper tests persist, and the lower losses grow by at most $B^2 h^4$ by the squared-length variance identity. We work below with enlarged fixed constants.

There are $O(H^2 h^{-4}+\delta^{-2})$ tests by packing. We obtain
$$
  \|F^*e-g\|_{g,\mathrm{op}}+\max_i |F(p_i)-x_i|\le C H^2,\qquad
    \operatorname{reach}F\ \ge R-C\delta .                          \tag{3}
$$
Constants here are independent of the two scales. Taking $H=m h$ with a sufficiently large **constant** $m$ gives the assertion with $R'$. To keep a vanishing tube loss with pure distances one may for instance take $H=\sqrt h$, obtaining $O(h)$ for both losses with $O(h^{-3})$ tests.

## A preliminary local map

Construct a linear $C^\infty$ map $Y$ from the array by signed local weights supported in balls of radius $C_0 h$, with uniformly bounded sums of absolute values of derivatives after scaling by $h$. Use weights reproducing coordinate quadratics in the respective charts. For example in a finite atlas with fixed interior cutoffs use a partition by bumps on square lattices of step $h$, normalized by their sum and multiplied by the atlas partition. About each lattice center take six labels near the pattern
$$
              0,\ e_1,\ e_2,\ 2e_1,\ e_1+e_2,\ 2e_2
$$
scaled by $Lh$ in that chart. Choose $L$ fixed so large that perturbations from the net, bounded by a fixed multiple of $1/L$ in pattern units, preserve uniform quadratic unisolvence. The unperturbed pattern determines a quadratic first on both axes and then its mixed coefficient. Use its perturbed interpolant on the bump. The supports lie in enlarged charts, have bounded overlap and have derivative bounds $C_j h^{-j}$. These choices depend only on the material labels. For any smooth coordinate polynomial of degree at most two in a different chart, Taylor expansion on each bump gives errors $O(h^{3-j})$ for derivatives of order $0\le j\le2$.

At a point use coordinates $z$ centered there with $g(0)=I$, $Dg(0)=0$ by a uniformly controlled quadratic change. Take all the labels involved there and within a further fixed multiple of $h$, including three labels forming a uniformly nondegenerate triangle on scale $h$, as furnished by the same net construction. Take $K$ to cover their pair distances. As $g=I+O(h^2)$ here, the squared distances in (1) differ from coordinate squared distances by $O(h^4)$. The two image differences from the first anchor have Gram matrix equal to their coordinate Gram up to $O(h^4)$. Orthonormalizing after multiplication by the inverse coordinate basis gives a plane isometry $A$ up to error $O(h^2)$ in this differential. Subtracting squared distances to the anchors then gives, for a unit perpendicular $n$,
$$
               x_i=b+A z_i+A\,O(h^3)+n\,O(h^2).
$$
Indeed one divides the squared-distance errors by order $h$ in the plane and takes a square root in the perpendicular direction. Applying the local weights and their derivatives proves, uniformly,
$$
 \begin{split}
 Y^*e &=g+O(h^2),\quad |D^2Y|\le C,\\
 |\Pi_Y\,\nabla^g dY|&\le C h,\qquad
 |x_i-Y(p_i)|\le C h^2,\quad
 |\Pi_{Y(p_i)}(x_i-Y(p_i))|\le C h^3 .                              \tag{4}
 \end{split}
$$
Here $\Pi$ projects to the tangent plane of $Y$ and $\nabla^g dY$ subtracts the source Christoffel term. In the chosen coordinates $DY=A+A\,O(h^2)+n\,O(h)$ and the second derivative has planar part $O(h)$ at the center. Changing from the anchor plane to the true tangent plane costs $O(h)$ in the projection operator. This proves (4) including its tangential orders. No second-derivative inequality was imposed on the arrays.

## The mesoscopic chord survives between arbitrary feet

In coordinates centered as above, on a ball of radius $C_1H$ we have $g=I+O(H^2)$, $Dg=O(H)$ and bounded weak second derivatives. For points $p,q$ there, write $d=d_g(p,q)$. We claim
$$
               |Y(q)-Y(p)|^2\ \ge c_R(d)^2-C H^2 h^2 .             \tag{5}
$$
All fixed enlargements needed for kernels and shortest paths can be covered by the choice of $K$. Choose random labels $i,j$ within $C h$ of the two feet with coordinate means $p,q$. Such nonnegative weights exist by taking labels near the four corners of sufficiently large squares of size comparable to $h$ centered at the feet, whose convex hulls contain them. Write $\xi=p_i-p,\ \zeta=p_j-q$ in these coordinates. Expectations below are over this finite choice.

First,
$$
  \mathbb E d_g(p_i,p_j)^2
     \ge d^2+\mathbb E|\zeta-\xi|^2-C H^2h^2.                        \tag{6}
$$
Indeed take constant-speed minimizing paths on $[0,1]$ with these random ends. Their coordinate mean $\gamma$ joins $p$ to $q$ and all velocities are $O(H)$. Write the paths as $\gamma+w$. In the energies the terms linear in $w,w'$ average to zero. The remainder other than $\int|w'|^2$ is bounded by
$$
 C H^2\int (|w|^2+|w'|^2),
$$
by the three displayed metric orders, Taylor's inequality and the velocity bound. Use $\int |w|^2\le C(h^2+\int |w'|^2)$, then use $\int |w'|^2\ge|\zeta-\xi|^2$ in the remaining positive term. For the upper estimate take one minimizer for $p,q$ plus $(1-t)\xi+t\zeta$, giving $\mathbb E(d_g(p_i,p_j)^2-d^2)\le C h^2$. The absolute difference is $O(H h)$ individually by the triangle inequality. The smooth function $s\mapsto c_R(\sqrt{s})^2-s$ has first derivative $O(H^2)$ here and bounded second derivative, so (6) holds also for the squared lower chord functions on both sides in place of the squared intrinsic distances.

For the image, the displacement $x_i-Y(p)$ is $DY(p)\xi$ plus an error of size $O(h^2)$, with component in the tangent plane at $p$ of size $O(H h^2)$. This follows from (4), since the coordinate Christoffels are $O(H)$ and the tangent planes vary by $O(h)$ on this short segment. The same estimates apply at $q$. The common chord has length $O(H)$ and normal components $O(H^2)$ at both ends. Hence its scalar product with either remainder is $O(H^2 h^2)$. For the variance of the linear terms one has
$$
   DY(p)^T DY(q)=I+O(H^2).
$$
For this last assertion integrate $D^2Y$ from $p$ to $q$, projecting to the plane at $p$. Its projection is $O(H)$ all along the segment by (4) and the bounded turn. Thus
$$
       \mathbb E|x_j-x_i|^2
       \le |Y(q)-Y(p)|^2+\mathbb E|\zeta-\xi|^2+C H^2h^2.
$$
The cross products of the linear terms with the remainders obey the same error bound because $h\le H$ and the tangent planes differ by $O(H)$. Combining with (1) and (6) proves (5).

## A radial average with matched center and fiber derivatives

Smooth $g$ at scale $H$ in the fixed atlas using even kernels and the partition. The result $\bar g$ satisfies
$$
    |\bar g-g|\le CH^2,\quad |D(\bar g-g)|\le CH,\quad
      |D^2\bar g|\le C,\quad |D^3\bar g|\le C/H .
$$
This follows by Taylor expansion through first order and transferring one derivative onto the kernel for the last estimate. In $T_pM$ use $\bar g(p)$-orthonormal coordinates and put
$$
 F(p)=\int_{\mathbb R^2}Y(\exp^{\bar g}_p z)\,P_H(z)\,dz,\qquad
            P_H(z)=\frac{2}{\pi H^4}(H^2-|z|^2)_+ .                 \tag{7}
$$
The mass is one. The definition is frame independent and gives a smooth map by differentiation in a local smooth frame. It is linear on the original positions.

Here are details of the derivatives needed in (7). At a fixed $p$ make the same uniformly controlled quadratic coordinate normalization, now for $\bar g$, and take $p=0$. The estimates on $g$ used in (5) still hold. Extend the orthonormal frame by the positive inverse square root of the coordinate matrix $\bar g$ in this chart. Its first derivative vanishes at zero and its second derivative is bounded. For $\Phi(x,z)=\exp_x^{\bar g}(E(x)z)$, at $x=0$ and $|z|\le H$,
$$
 \begin{split}
 \Phi(0,z)&=z+O(H^3),\\
 D_x\Phi,\ D_z\Phi&=I+O(H^2),\\
 D^2_{xx}\Phi,\ D^2_{zz}\Phi&=O(H).                                  \tag{8}
 \end{split}
$$
Indeed the unit-time geodesic has velocity $O(H)$, acceleration $O(H^3)$ and along it $\bar\Gamma,D\bar\Gamma,D^2\bar\Gamma$ have orders $H,1,H^{-1}$. In the first variation equation the coefficients of the position and velocity variations are both $O(H^2)$. The initial position and velocity derivatives are $I,0$ for $x$ and $0,I$ for $z$. This gives the first derivative bounds by integration. All inhomogeneous terms in the second variation are $O(H)$ by the same three connection orders, and its initial derivatives are $O(H)$ as well.

By evenness and (4), $F(p)-Y(p)=O(H^2)$. As in the proof of (5), $DY(\Phi(0,z))-DY(p)$ is $O(H)$ with tangential projection at $p$ of order $H^2$. The gradient in (7) therefore gives $F^*e=g+O(H^2)$ and a tangent plane within $O(H)$ of that of $Y$ throughout the averaging patch. Also $D^2F$ is uniformly bounded. Write $n$ for a unit normal of $F$ at $p$. For any Euclidean unit $v$ at this chart origin we have
$$
 n\cdot D^2 F(p)[v,v]=
    \int n\cdot\partial^2_{z_v z_v} (Y\circ\Phi)(0,z)P_H(z)\,dz
                       +O(H^2).                                    \tag{9}
$$
In the Hessian terms containing $D^2Y$ the two first derivatives of $\Phi$ can be exchanged at cost $O(H^2)$. The terms with second derivatives of $\Phi$ cost $O(H^2)$ after projection, since $n\cdot DY$ is $O(H)$ there. The matching in (8) avoids a first-order loss to a change of chart or to partition gradients.

## A slice recovers the sharp normal acceleration

Write $z=b v^\perp+t v$ and $l=2\sqrt{H^2-b^2}$. On $[-l/2,l/2]$ consider $\gamma(t)=\Phi(0,z)$, $W(t)=Y(\gamma(t))$. Use angular brackets for uniform averages over the interval. For endpoint distance $d$ in $g$ we have
$$
 |\gamma'|_g=1+O(H^2),\qquad
    \langle|\gamma'|_g^2\rangle-d^2/l^2\le C H^2 l^2 .              \tag{10}
$$
The acceleration in the chart is $O(H)$ by (8), and the constant-speed minimizer has bounded velocity and acceleration $O(H)$ since the Christoffels are $O(H)$. Their difference has zero boundary values, so its value and derivative are $O(Hl^2)$ and $O(Hl)$. The energy variation at the minimizer vanishes. Taylor's inequality with the bounded $C^{1,1}$ metric gives (10).

From (4), (5) and (10), using $c_R(d)^2=d^2-d^4/(12R^2)+O(d^6)$,
$$
 \big\langle |W'-\langle W'\rangle|^2\big\rangle
    \le \frac{l^2}{12R^2}(1+C H^2)+C\left(h^2+\frac{H^2h^2}{l^2}\right).
$$
On this slice the weight in (7) is proportional to $l^2/4-t^2$. Its normalized average of $W''$ is **exactly**
$$
       \frac{12}{l^2}\langle t(W'-\langle W'\rangle)\rangle .
$$
This follows by integration by parts, with no endpoint term. Since $\langle t^2\rangle=l^2/12$, Cauchy–Schwarz bounds its norm by
$$
          \frac1R+C\left(H^2+\frac{h^2}{l^2}+
                                      \frac{H^2h^2}{l^4}\right).
$$
Here the square root was bounded by its tangent at $1/R^2$. Small slices cause no loss of order. The marginal density of $b$ is proportional to $l^3/H^4$, and $\int_{-H}^H db/l$ is a fixed finite constant. Thus averaging this last bound gives $1/R+C\delta$. By (9) and the $O(H^2)$ metric comparison, both absolute principal curvatures of $F$ are at most $1/R+C\delta$.

## Whole tube, diameter and time

Take $r=R-C_2\delta$ so that absolute curvature is at most $1/r$. Apply the [short chord argument](./R940-a-quadratic-reach-budget-for-straight-interpolation-of-material-positions.md) to intrinsic distances in $F^*e$ up to $\pi r$, on the abstract immersion before injectivity is known. It gives nonzero chords between distinct such points, length at least $2r$ at the threshold, and the two signed normal inequalities of radius $r$ throughout this range.

If there are pairs at distance at least $\pi r$, minimize squared chord on this compact set. Only an interior minimum needs attention. Its derivatives in both feet vanish, so moving to nearby coarse labels changes squared chord by $O(\delta)$ by the second derivative bound and bounded diameter. The initial pair has $g$-distance at least $\pi R-O(\delta)$ and the chosen labels have distance at least $\pi R-O(\sqrt\delta)$. Thus $c_R$ on the latter distance is at least $2R-O(\delta)$ by the horizontal tangent at the threshold. By (2) and the approximation at the labels the minimizing chord is at least $2R-O(\delta)$. The resulting lower bound, together with $2r$ at the boundary, excludes coincidences. The immersion is an embedding. Every long chord automatically satisfies both signed normal inequalities for a radius $R-O(\delta)$ using its length alone. This proves (3).

The construction is a finite linear combination of the label positions with fixed smooth weights, so it preserves continuity into spatial $C^2$. For the diameter, take a maximizing pair. Its first derivatives vanish and moving to labels costs $O(h^2)$ in squared distance, with diameter bounded away from zero by the short chord test. For any fixed rigid alignment of two reconstructed poses compare the supremum of their pointwise difference with its maximum over labels. At a positive maximum, project onto the unit direction of that difference there. This scalar function has the same maximum and uniformly bounded Hessian independent of the translation. Hence the loss is $O(h^2)$ even for small maxima. Include the label approximation and take the infimum in the alignment. For unmarked Hausdorff distance the label sets have fill distance $O(h+H^2)$ in the images, including reconstruction error. These prove the stated endpoint estimates. In particular strict positive margins of the two displacement tests pass from sufficiently fine arrays.

The proof provides sufficient tests for **one actual motion at a time**, with the same prescribed $g$ at every resolution. Passing the tests at a single label spacing does not produce a refining sequence. The remaining constructive issue is finding the chains on the same input with both displacement margins. For a search that already has exact $C^{1,1}$ controls or pieces one can substitute their sampled points directly on the corresponding subsets. The tests involving other labels still have to be solved.
