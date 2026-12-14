# No single strictly convex meridian profile can close the enlarged spindle by changing its angular speed

**Extension beyond constant curvature.** Use the [enlarged hard disk, initial and terminal marks, and initial positive normal restriction (1)](./R940-the-entire-inclined-hard-disk-cannot-close-against-a-single-second-spindle-through-a-nonpositive-region.md) of the preceding result. Assume as there $D_0\le2.002$, initial reach at least $.2$ and $G_1\le(1.000002)^2G_0$ everywhere on the two $C^2$ embedded closed surfaces. Write
$$
                  H=\{n\in S^2:n_x\ge-.158+.29|n_z|\}.
$$
Suppose the entire open locus of positive initial curvature with initial outward normal outside $H$ lies in one second piece as follows. For the same material coordinates $(r,t)$, up to separate rigid motions, require the two placements
$$
 \begin{split}
       X_0&=(P(r)\cos t,\ P(r)\sin t,\ Z(r)),\\
       X_1&=(bP(r)\cos(t/b),\ bP(r)\sin(t/b),\ W(r)),\\
       Z'&=\sqrt{1-P'^2},\qquad W'=\sqrt{1-b^2P'^2}.
 \end{split}                                                     \tag{4}
$$
Here $b>0$ is constant and $P$ is any $C^2$ function on a common interval with $P>0,\ P''<0,\ |P'|<1,\ |bP'|<1$. The same height primitives and the same ambient poses apply to the entire piece. Material coordinates are regular local coordinates. The chosen domains need not span entire parallels and the description allows arbitrary turns of longitude. These conditions are impossible.

In particular, this covers a general two-profile design with all other initial curvatures nonpositive and the additional positive piece obtained by a uniform change of angular speed in a surface of revolution. Only that piece is required to have the exact metric in (4). The first disk still has the true terminal coefficient $.66$. The proof leaves other positive pieces, varying phase or shape laws beyond (4), and additional independent motions open.

## A full circle would prevent the change of angular speed

Let $u$ be the positive initial axis of the additional piece, and denote by $T=F_1\circ F_0^{-1}$ the map of the initial embedded surface to the terminal one. At any external supporting point of (4) the outward normal has axial component
$$
                            p=-P'(r) .
$$
The radial component is positive since the point maximizes height in the normal direction and the circular radius is positive. Moreover $p$ is strictly increasing. The case $b=1$ keeps all distances within the piece fixed, in conflict with the two forced support sets of [estimate (3)](./R940-the-entire-inclined-hard-disk-cannot-close-against-a-single-second-spindle-through-a-nonpositive-region.md). Thus $b\ne1$.

Assume one of $u,-u$ lies outside $H$. The corresponding small spherical cap also lies outside. For almost every $p$ in that cap, almost every direction on the complete normal parallel at $p$ is a regular value of the initial Gauss map. This follows from Sard in equal dimensions and spherical area $dp\,d\theta$. Choose such a $p$ strictly between $-1$ and $1$. In each of these regular directions every supporting point has strictly positive curvature, hence lies in (4). All have exactly the same $r$ by monotonicity. Their locations fill a dense subset of the circle of radius $P(r)$ and height $Z(r)$, since the angular part of the normal determines the radial unit vector. The entire circle belongs to the initial surface by compactness.

The map $T$ takes this circle into the terminal circle of radius $bP(r)$ and height $W(r)$ by continuity, and onto it by injectivity and compactness. It preserves tangential speed on the dense set and hence everywhere by continuity of its derivative. Comparing the two circumferences forces $b=1$, a contradiction. This uses no smooth extension of the meridian through a pole. Therefore both polar directions belong to $H$ and
$$
                 |u_x|+.29|u_z|\le.158,\qquad |u_y|>.838.          \tag{5}
$$

## Bounding the change in axial speed

A direction outside $H$ can be chosen with $|n\cdot u|>.986$. Indeed start at whichever of $u,-u$ has nonpositive first component, and decrease the first component to $-.16$ keeping the direction of the last two components. The turning angle is at most $\arcsin(.16)$, and $\sqrt{1-.16^2}>.987$. Approximate by a regular direction. Its support is in (4), whence $|bp|<1$ gives $b<1/.986$. In particular throughout $|p|\le.901$,
$$
 \frac{W'}{Z'}=\sqrt{\frac{1-b^2p^2}{1-p^2}}
 \ge\sqrt{\frac{1-(.901/.986)^2}{1-.901^2}}>.93 .                \tag{6}
$$

Take the two original regular support directions of estimate (3) sufficiently close to latitude zero and longitudes $\pm1.733$. Write $U=|u_y|$. By (5) their two axial components have opposite signs with magnitudes greater than $.90U+.001$, since $.986U-.165(.158)>.90U+.001$. We next bound the axial span of a smaller meridian interval located between them.

## Two intermediate supporting points near the actual inclined boundary

For either sign of the second coordinate choose the third coordinate with sign so that $u_z z$ opposes $u_y y$ when nonzero. Run along the following unit vectors with $\tau$ increasing:
$$
  |z|=\tau,\quad x=-.159+.29\tau,\quad
  |y|=\sqrt{1-x^2-\tau^2},\qquad 0\le\tau\le.535 .
$$
They are outside $H$. At zero the signed dot product with $u$, with sign chosen to make $u_y y$ positive, exceeds $.90U$. At the other end it is at most $.846U+.004(.158)<.90U$. Thus on each side a direction can be chosen giving the signed dot product $.90U$.

These directions have their antipodes in the actual hard disk since $-.157+.29\tau<0$ on the entire range. They also lie within $.0021$ of points of the initial hard disk. Indeed increase $x$ by $.002$ and adjust $y$ on the same latitude, keeping its sign. The hard boundary is then attained, and $|dy/dx|<.2$ along that adjustment. Passing to sufficiently close regular directions preserves the antipodal inclusion, gives distance below $.003$ to the hard disk and retains dot products within $.001$ of the selected values.

For each of these new directions $n$ a support $q$ satisfies
$$
    |q-n|^2\le 2.002^2-4q\cdot n
          \le 2.002^2-4+2(.003)^2<.09^2 .
$$
Their two axial positions differ by more than $1.8U-.002-.18>1.32$. The two meridian parameters therefore enclose initial height variation greater than $1.32$ entirely within $|p|\le.901$. By (6) the same interval contributes more than $1.22$ to terminal height. The original two supporting points bracket this interval by the strict monotonicity of $p$, so their terminal separation is greater than $1.22$. This contradicts its upper bound $.871$ from (3).
