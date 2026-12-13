# Independent space motions and Cauchy data on whole arcs of a deep negatively curved disk

**Proved.** One smooth negatively curved metric on a disk supports the large turning motion of the [deep bend](./R940-turning-a-flat-disk-across-a-deep-bend-forces-both-displacements-under-every-isometric-return.md) with the following local freedom in the matching to the outside. Entire disjoint arcs on the boundary can be given independent small time-dependent Euclidean motions, with their neighborhoods moving rigidly relative to the reference motion at each time. One may also independently change both second-form data along each arc. The separation used here is in the projection transverse to the old generators. We give the precise conditions below. No finite angular, spatial or time bandwidth is imposed.

The disk has radius $a_*=3.65$ in material coordinates $(p,q)$. Write
$$
 (x,y)=\operatorname{Rot}(\pi t/2)(p,q),\qquad
 h_t=h\circ\operatorname{Rot}(-\pi t/2),\qquad
 g=e^{2\epsilon^2 h}(dp^2+dq^2),\qquad 0\le t\le1 .
$$
Take any fixed smooth $h$ on the radius-six disk with $\Delta h>0$ and $h=p^2+q^2$ near the origin. The example $h=p^2+q^2$ on the whole disk suffices. Fix the strictly curved preparation $\kappa(x,t)$ of the [negative collar](./R940-a-strictly-negative-collar-through-both-generator-tangencies-of-the-deep-flat-disk.md), keeping $\kappa(0,t)=(1.018+.001t)^{-1}$. Take a sufficiently small fixed $\epsilon>0$. All the realizations below are isometric on the entire disk at **every** time.

Take finitely many closed arcs of $x^2+y^2=a_*^2$, possibly moving smoothly with time, each a smooth graph over a nontrivial $x$ interval. Require these projected intervals to be pairwise disjoint throughout, with a little room to enlarge the arcs smoothly as graphs. Equivalently for our construction one may prescribe the data on slightly longer arcs and ask for matching on the original ones. In particular every finite family of separated compact arcs strictly inside the **first** material quadrant has the graph and pairwise separation property throughout the quarter turn.

There is a reference family $X_t$ and the following prescription for each arc.

1. Its starting position and oriented orthonormal frame may be changed by an arbitrary small element of $SE(3)$.
2. The $xx$ and $xy$ second form entries $L,M$ may be changed independently by small smooth functions of position and time. Take $H=h_{yy}^{\rm II}$ from Gauss. Integrate the frame and position equations on the arc with these entries and the fixed metric. This entire oriented trace, including the second jet, is attained.

The inputs can be time functions, small in a sufficiently high **finite** norm for fixed $\epsilon$. In the case of unchanged $L,M$, the prescribed motion is exact on a neighborhood of the arc, provided the data are kept on slightly extended arcs. The neighborhood reaches radially inward a fixed positive distance independent of $\epsilon$ if the enlargements are fixed. More generally a prescribed nearby local isometry with the stated data is reproduced wherever local Cauchy uniqueness applies.

If all the projected intervals avoid $0$, the center and a neighborhood can also retain their reference motion. The realized disks occur on smooth closed sphere movies with $D_0<9.95$, reach $>1$, $\delta_{\rm mat}>3.04$ and $\delta_{\rm E}>0$ at a common time. Furthermore **any** isometric closure of these disks with $D_0\le10$ and reach at least one throughout has both $\delta_{\rm mat}>3.03$ and $\delta_{\rm E}>0$ at common times arbitrarily close to the final time. These statements do not assert a common exterior metric on the geometric carriers.

## A noncharacteristic graph across the disk

Use the frame $(E_1,E_2,N)$ with $X_x=e^\lambda E_1,\ X_y=e^\lambda E_2$, $\lambda=\epsilon^2 h_t$, and choose the orientation as for the prepared cylinder. Put
$$
 b=\epsilon e^\lambda\sqrt{\Delta h_t},\quad
 V=M/(bL),\quad W=1/L,\quad H=(M^2-b^2)/L.
$$
Use equations (2),(3) of the negative collar proof. Here the signed $\epsilon$ may pass through zero in (3), since
$$
 b_y/b=\lambda_y+(\log\Delta h_t)_y/2,\qquad
 \lambda_x/b=\epsilon e^{-\lambda}h_{t,x}/\sqrt{\Delta h_t}.
$$
First take data $L=\kappa,M=0$ on $y=0$, and normalize the center position and frame as for the cylinder. This defines the reference by the construction below. With $U=(V,W)$ the principal matrix in $U_y=A U_x+S$ is
$$
                     A=b\begin{pmatrix}V&-W\\-W&V\end{pmatrix}.
$$
At $\epsilon=0$ the solution is $(0,1/\kappa)$. Use the smooth coefficient extensions in a larger periodic $x$ interval as in that proof, extending $\log\Delta h_t$ as a smooth function independently of $h_t$ outside the physical square. We need physical coefficients only on $|x|,|y|\le4$. Extend them smoothly and boundedly in $y$ as well. The solutions exist on a fixed enlarged strip for all sufficiently small $\epsilon$ and depend smoothly on space, time and $\epsilon$. Oddness of $b$ gives odd $V$ and even $W$, so $(L,M,H)=(\kappa,0,0)+O(\epsilon^2)$ in each required fixed norm. The frame integration of that proof gives $X_t$.

Now use a smooth graph $y=Y(x,t)$, agreeing with all the enlarged arcs and horizontal at height zero on a subinterval of every gap, including both end gaps in $(-4,4)$,, on which we prescribe new data. Build it by cutoffs in the disjoint enlarged intervals, keeping $|Y|<3.9$. In coordinates $z=y-Y(x,t)$ the system is
$$
                (I+Y_x A)U_z=A U_x+S
$$
where the derivative on the right keeps $z$ fixed. The left matrix is positive definite on any fixed bounded set of fields for small $\epsilon$. Both matrices are diagonal in $V+W,V-W$, and the two speeds are $O(\epsilon)$. Data on the graph close to the reference in $(V,W)$ have solutions on $|z|\le8$. For example one may take increments of size $\epsilon$ in $M$ and small increments in $L$, controlling their respective scaled derivatives. At zero the equations are $W_z=0$, $V_z=-(\log\Delta h_t)_y V/2$. They have smooth bounded solutions with $W$ positive on the full strip. For clarity, on a bounded set of $C^1$ values around this limiting solution, compare the two diagonal transports with the limiting solution along the new characteristics. The field differences satisfy an integral bound by a fixed constant times their initial difference, $|\epsilon|$ and the integrated differences. Differentiating once in $x$ gives the same bound including first derivatives, since the limiting second derivatives are bounded and the differentiated speeds and sources are smooth in fields and first derivatives on the set. Gronwall and continuation give the strip in both directions. Higher differentiated equations are linear in top derivatives with bounded lower terms. This proves smoothness, also with respect to the passive parameters by differentiating the transports (or by taking difference quotients and using the same bound one order lower). Local construction by diagonal transport is detailed in the collar proof. Finite propagation follows directly by comparing along the two characteristic families inside a backward cone with slope bound $C|\epsilon|$. The fields on the physical square satisfy Gauss and Codazzi there, and the compatible frame and position can be integrated from any chosen base point.

## Six directions on every intervening interval

At the left end of the graph start with the reference position and frame. If the projections avoid $0$, insert an additional short horizontal protected interval about $0$, with unchanged data and unchanged starting frame and position. For the other intervals extend the desired $L,M$ increments smoothly a little beyond each end and cut off to the reference values before the intervening horizontal subintervals. A prescribed starting frame at an interior point of an enlarged interval is equivalent by backward integration to a prescribed starting frame and position at its left end. Thus it suffices to attain successive starting placements by corrections supported strictly inside horizontal subintervals of the preceding gaps.

Here is the endpoint differential of a horizontal subinterval. For fixed positive $\epsilon$ the control increments in $L,M$ are unscaled for computing this differential. The map from the entering pose to the outgoing pose is integration of the frame and position on that line alone. Neither $H$ nor spatial derivatives of $L,M$ occur in these horizontal equations. In particular the differential extends continuously to $\epsilon=0$. Write a rigid velocity at $P$ as $\Omega\times P+v$. A change of the two coefficients by a pulse of unit integrated strength at $x$ gives the two rotational velocities about lines through $P=X(x,0)$ with directions $-e^{-\lambda} E_2$ and $e^{-\lambda}E_1$. Indeed the normal components of $(E_1)_x,(E_2)_x$ are $e^{-\lambda}L,e^{-\lambda}M$, and the positional derivative has no instantaneous control term. The remaining evolution takes the changed entering frame and position by the same rigid motion. Equivalently, differentiating the matrix ordinary differential equation gives the integral of the screws
$$
                         (\Omega,P\times\Omega)
$$
against the two increments, with the stated angular velocities. This uses spatial rigid velocities, so no propagation matrix after the pulse is needed.

In the limiting cylinder translate the origin into the directrix plane, orthogonal to the fixed $E_2$. The $L$ columns span the rotation about $E_2$ and two translations in the plane, since a strictly curved arc contains three noncollinear positions. In the complementary three coordinates the $M$ columns are the two components of the planar unit tangent $T$ and the signed moment $\det(C,T)$ of the tangent at the planar position $C$. No nonzero linear relation holds on an open subinterval. A relation with zero moment coefficient would make all tangents parallel. One with nonzero moment coefficient would give $\det(C-C_*,T)=0$ for a fixed point $C_*$. Differentiating and using the nonzero curvature forces $C=C_*$ throughout. Thus all six coordinates are spanned.

For smooth time dependence one can avoid selecting six separate points. Let $B(x,t)$ be the limiting six by two matrix of these columns, and let $\chi$ be a smooth nonnegative bump in the chosen horizontal gap, strictly positive on an open subinterval and transported with the gap. Use the six controls $\chi B^{\mathsf T}w$, $w\in\mathbb R^6$. Their limiting differential $\int\chi BB^{\mathsf T}dx$ is positive definite uniformly on the compact time interval. Hence the differential stays invertible on the reference at fixed sufficiently small positive $\epsilon$. For the joint map to all starting poses the matrix is block triangular with these perturbed diagonal blocks, because a later correction has no effect on any earlier starting pose. Local coordinates on $SE(3)$ about the reference give a smooth inverse for small prescribed changes. Uniformity in $t$ follows from compactness and uniqueness in a uniform small ball. The preliminary modifications of arc data enter this finite-dimensional problem by smooth frame integration. At fixed $\epsilon$ we can make the corrections arbitrarily small in any required fixed finite norm by decreasing the inputs in an appropriate finite norm. This ensures the scaled smallness in $M$ required for the preceding Cauchy construction. No lower bound for the input neighborhood uniform as $\epsilon\to0$ is used.

The resulting immersion realizes the trace by uniqueness along the graph. Where data agree on a larger interval with the reference, their two forms agree in every cone of dependence from that interval, including a fixed inward neighborhood of the smaller arc by the speed estimate. Their frames and positions therefore differ there by exactly the chosen rigid motion. This also proves the protected center assertion.

## The closed geometry and the two displacements

Place the reference center as for the prepared cylinder, and use the rotation from material to physical coordinates. The resulting disk and its extension to radius $3.66$ are uniformly close in the required finite norms to the prepared cylinder. First take $\epsilon$ sufficiently small and then reduce the input neighborhood. In the closed movie of the deep bend proof use exactly the same radial cutoff as in the collar proof, keeping the full new patch through $a_*$ and blending to the old chart by $3.66$. The strict normal-layer, diameter and exterior marked-pair estimates in those proofs give reach $>1$, $D_0<9.95$ and marked discrepancy $>3.04$ on a terminal interval.

For any isometric return use the two fixed material labels $(p,q)=(\pm3.64,0)$ and continue outward with the unit initial tangents in the signed radial directions. Only the outward continuations of length $\ell=\pi/4$ need be geodesics. The metric in the interior need not be radial. In the initial pose the starting half-separation is below $1.020$ and the tangents make angles less than $.001$ with the same upward direction by making the preparation and changes sufficiently small. In the final pose the starting half-separation in the old $y$ direction and the two outward velocities are arbitrarily close to $3.64$ and the two signed unit $y$ vectors. Material geodesics on a closed isometric extension give the same two labels in both poses after continuation. As in the collar proof, bounded normal curvature gives a final minus initial half-separation at least
$$
          3.64+\sin\ell-1.020-(1-\cos\ell)-.001\ell-o(1)>3.03
$$
for small changes. The error here can be made arbitrarily small from the preparation and patch, independently of the return. A rigid motion preserves the chord, proving the marked claim by the triangle inequality and continuity.

Finally the center is a strict local minimum of intrinsic curvature since near it $K=-4\epsilon^2 e^{-2\epsilon^2(p^2+q^2)}$. At the reference center the trace of the shape operator is
$$
                  \kappa(0,t)-4\epsilon^2/\kappa(0,t).
$$
It is positive with derivative strictly negative, bounded away from zero in magnitude. Preserve this by the finite-norm smallness, also when no center interval was protected. Any congruence with the initial closed image sends this point to a strict local curvature minimum there and preserves the absolute trace. There are only countably many such minima, since each is the unique minimizer in some member of a countable basis. Thus at most countably many times give congruence. Zero unmarked distance for compact images would give congruence by compactness of bounded rigid motions. The positive unmarked change therefore holds together with the marked bounds in either setting.

This gives actual independent boundary data on separated arcs of a single strictly negative disk with a common metric and both required macroscopic effects. It leaves the rest of the boundary, in particular the data on opposite sides of each near-generator, coupled. A closed isometric exterior or a converging full-surface numerical construction is still needed.
