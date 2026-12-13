# Smooth rotating end caps with a connected flat entrance and the full marked and tubular margins

**Proved.** In the [twisted shell](./R940-a-rounded-twisted-box-with-true-initial-diameter-and-two-sided-tube.md) let $r$ vary from $-.19$ to $.185$. For all sufficiently small fixed $\delta>0$ there is a family of smooth embedded spheres continuous in the spatial $C^2$ topology, carrying at each end a connected rigid patch. It contains the six marks of that end from the [twelve-mark test](./R940-twelve-rigid-end-marks-beat-all-reflections-on-a-twisted-shell.md), up to arbitrarily small errors, and a true planar entrance centered on the rotation axis at
$$
                 y=\sigma(H-T\delta),\qquad \sigma=\pm1.
$$
Here $T>0$ is any fixed number. The radius of the flat disk can be any fixed multiple of $\delta$ with $\delta$ sufficiently small. Both patches rotate rigidly through the prescribed end angles $\sigma rH$. The whole family has reach at least one, initial diameter less than $9.80310$, and simultaneous marked and unmarked changes greater than $.3054D_0$ and $.004$ respectively. Only the rigid patches are required to be isometric in this result. Below we give a local joining rule for replacing the inner part of the construction.

## Regularization of the reference shell

The signed distances $d_r$ to the reference shells, positive outside, agree with $\operatorname{dist}(\cdot,K_r)-b$ for $|d_r|<1.01$ by the normal representation. In a neighborhood with $|d_r|\le d<1.01$ they have a uniform gradient Lipschitz bound locally. For a sharp version let $p,q$ be the feet on the shell and $n,m$ their outward normals. Both normal balls of radius $b$ at each foot avoid the surface, by the tube proof. Compare the inside ball at $p$ with the outside ball at $q$ and vice versa. Their centers have distances at least $2b$. Adding the two squared inequalities yields $|n-m|\le |p-q|/b$. The two individual normal ball inequalities at the feet also give
$$
      |p-q|\le (1-d/b)^{-1}|p+s n-q-tm|,\qquad |s|,|t|\le d .
$$
Thus the gradient has Lipschitz constant at most $1/(b-d)$. The distance functions vary continuously with $r$ in the tube, by the explicit rotating core representation. Their gradients vary continuously there by the uniform Lipschitz bound and difference quotients.

Convolve in space with a fixed nonnegative radial smooth unit-mass kernel of radius $\eta=o(\delta^2)$, and use the zero level near the shell. This is a smooth embedded sphere converging uniformly in local $C^1$ graphs. Indeed along each old normal line there is a unique nearby zero, since the derivatives there tend uniformly to one. All nearby zeros lie on these lines. For fixed $\eta$ the levels depend continuously on $r$ in every finite smooth topology by convolution and the implicit function theorem. The second derivative norm of the smoothed distance is bounded by $1/(b-O(\eta))$ on the new surface, by the difference quotient bound. Principal curvatures there are therefore at most $1/b+o(1)$ in absolute value.

## A flat outer sector with a controlled second derivative

Work in the end frame at the stated entrance, using transverse tangent coordinate $x$ along $Q_{\sigma rH}(1,0)$, longitudinal coordinate $Y=\sigma y-H+T\delta$ and height in direction $Q_{\sigma rH}(0,1)$. The old upper surface passes through the center line $x=0$ at height zero for $Y\le T\delta$ near the origin, with transverse slope $\tan(\sigma r(Y-T\delta))$. Indeed the core points with horizontal coordinates $(0,-b)$ have outward normal in their rotated height direction. In particular the smoothed height graph $u$ near the origin has
$$
 |u(0)|=O(\eta),\quad |Du(0)|=O(T\delta+\eta),\qquad
                  \|D^2u\|\le 1/b+o(1)
$$
on disks of radius $C\delta$ for any fixed $C$. The slope estimate uses the uniform Lipschitz bound on the old gradients. The conversion from curvature to graph Hessian costs a factor at most $(1+|Du|^2)^{3/2}$.

For the conical transition set
$$
 V=-\sigma r\,x|x| B(-Y/|x|),\qquad
 B(q)=\begin{cases}0&q\le0,\\2q^2-q^3&0\le q\le1,\\q&q\ge1.\end{cases}
$$
It vanishes for $Y\ge0$ and equals $\sigma r xY$ for $Y\le-|x|$. On the middle sector the absolute row sums of the Hessian divided by $|r|$ are bounded by
$$
        2q^3+3q^2\le5,\qquad 3q^2+|4-6q|\le5.
$$
The one-sided first derivatives agree. Make $B$ smooth, still zero near and below zero and equal to $q$ beyond $1+o(1)$. For example convolve $B$ with an even smooth kernel of radius $\epsilon$ and evaluate at $q-2\epsilon$, then add $2\epsilon$ times a smooth cutoff from zero to one between $1/3$ and $2/3$. The row bound increases by $o(1)$, since the coefficient weights in $2B-2qB'+q^2B''$, $B'-qB''$ and $B''$ change by $O(\epsilon)$ on the bounded transition and $B''$ is bounded almost everywhere. Fix the smoothing so that $\|D^2V\|<.96$ off the apex, with the evident smooth continuation across $x=0$ away from the apex.

## Joining and the rigid part

Use $\rho=(x^2+Y^2)^{1/2}$. Across an annulus $M\delta\le\rho\le e^J M\delta$ pass from $V$ to $u$ by a smooth cutoff $\chi(\log(\rho/(M\delta))/J)$, constant near the endpoints. Take $M>10(T+1)$ and then $J$ large. On this annulus both graphs have height $O(\rho^2)$ and gradient $O(\rho)$, with constants independent of $J$ for sufficiently small $\delta$. The cutoff derivatives are bounded by $C/(J\rho)$ and $C/(J\rho^2)$. Thus the new Hessian is the convex combination up to $O(1/J)$. Fix $J$ so its norm is below .997 for small $\delta$. One can take $M$ as large as necessary. For a smooth flat entrance use another such annulus farther in to pass from zero to $V$ outside the required flat disk. Allow a collar where $V$ alone is used between them. Choose the radii of both annuli as fixed multiples of $\delta$, making the inner choices first. The resulting modification is $O(\delta^2)$ in position and $O(\delta)$ in first derivatives for these fixed constants.

More generally the inner annulus and disk can be replaced by any smooth graph agreeing with $V$ on the collar, of height $O(\delta^2)$ and slope $O(\delta)$ and with uniformly subunit Hessian norm, retaining the chosen outward planar passage if that is needed. This statement concerns the geometric gluing only. Along a collar with $Y\le-2|x|$ the connecting formula is precisely $\sigma r xY$.

To see that there is a rigid passage through the outer annulus use $Y>0$, $|x|<Y/10$. In the annulus $Y-T\delta>.8Y$. The unsmoothed shell here is the cylindrical rounding at the upper edge of the end face. Its height is $-b+\sqrt{b^2-(Y-T\delta)^2}$. The ratio of axial to horizontal normal components exceeds $w|x|$, so this is a normal of the twisted core for all $r$. The same strict inequality holds for neighboring normal coordinates within distance $\eta$ for small $\delta$. Consequently the signed distance in the entire convolution ball is the same in the rotating frame. This follows also by writing the neighboring normal coordinates with radial length close to $b$ and the same axial edge circle center. The kernel is rotation invariant. Here $V=0$, and all the cutoffs in the fixed end frame are independent of $r$, so the joined patch is rigid. Its inner end is open to the full flat disk.

This passage continues along the arc $x=0$ round to the end face, then on that face to the six mark regions. More explicitly each chosen mark of the twelve-mark proof connects to the face at the same base corner by increasing its normal angle to $\pi/2$, always preserving the strict axial inequality. Across the face the pure outward axial normal has strict inequality everywhere. In a neighborhood of this compact system of paths off the small entrance sector, nearest-point coordinates of the rounded **untwisted** end rectangle still satisfy the strict axial inequality for the twisted core. Indeed the foot and the offset unit vector for a closed convex planar rectangle are continuous off it. The transformed foot lies in the end face and the normal cone test is open in the axial component, the transverse cone condition being automatic from projection to the rectangle. The core normal inequality in the diameter proof then makes the two distances identical after rotation. The same reasoning applies down the arc to the small sector, with normal margin bounded below by a positive multiple of $M\delta$ at its lower end. Hence convolution retains a connected rigid neighborhood reaching all the marks. Use the nearby smoothed marks on rays normal to the old shell. Their errors tend uniformly to zero. Compact connected subpatches with open margins suffice throughout.

## Uniform normal tube and labels

The modified spheres have absolute principal curvatures bounded by some $K<1$ uniformly as $\delta\to0$. They converge to the original shells in local $C^1$ graphs uniformly over the compact time interval. Their normal tubes have radius at least one for small $\delta$. To prove this, a failure of the two unit normal ball inequalities would supply points $p_j,q_j$ with
$$
      2|n(p_j)\cdot(q_j-p_j)|>|p_j-q_j|^2 .
$$
At positive limiting separation this contradicts the original radius $1.01$ after taking subsequences. At zero separation use a common tangent chart about the limiting point with slopes so small that the graph Hessian bound $K(1+\sup|Du|^2)^{3/2}$ is strictly below one. Uniform local graph convergence supplies the same smaller disk for both points. Taylor's formula contradicts the displayed inequality. The normal ball inequalities imply uniqueness of the nearest point at all distances less than one by expanding the squared distance to any other point. The local modifications are single graphs agreeing with the level surface at their boundaries, so they preserve embedding and topology.

Finally label one sphere and transport it continuously. On each sufficiently short time interval first undo the rigid motions on the two chosen patches by ambient diffeomorphisms equal to the inverse rotations near them and to the identity away from slightly larger disjoint neighborhoods. These can be made by cutting off the rotation velocity. The pulled-back surfaces agree exactly near the patches and are small normal graphs over the starting surface of the interval. The graph identification there fixes the patches. Compose these identifications with the ambient motions restored. Compactness gives a finite subdivision and the resulting embeddings vary continuously in $C^2$. All endpoint shape and mark errors can be made less than .002, so the claimed quantitative bounds follow from the twelve-mark proof. This construction provides no common metric for the as-yet free part of the spheres.
