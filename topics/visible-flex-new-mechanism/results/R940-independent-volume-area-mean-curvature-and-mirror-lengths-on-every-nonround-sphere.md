# Three mirror lengths, area, integrated mean curvature and volume can be varied independently at every nonround sphere

**Proved.** Consider a $C^2$ embedded sphere in three-space invariant under the three coordinate reflections, with its three marked planar mirror circles. Off an arbitrary prescribed finite set, one can choose smooth equivariant ambient fields giving an invertible response of
$$
               (L_x,L_y,L_z,A,M,V),\qquad M=\int_S H\,dA ,
$$
where $A$ is area, $V$ is enclosed volume and $H$ uses the outward normal with $dN=dX\,S$ (in formulas involving the shape operator we use $S$ for that operator). The only exception is a round sphere. The last three responses alone can be realized **away from all three mirror planes**, hence while fixing entire neighborhoods of the marked circles. A compact continuous family containing no round sphere admits a uniform construction with finitely many fields, with the control parameters continuous in the pose and in the desired nearby integral values.

In particular if exact equality of the five values other than volume has already been achieved in a thick movie, one may secure positive unmarked displacement at any noninitial nonround pose with a strict marked margin, while retaining the five equalities. This costs arbitrarily little in the Gram error and tube of the movie, and can be done on a short interval of times only. No invertibility test at a particular list of ambient coordinate polynomials is needed for this qualitative step.

## Curvature functions on a two-sphere

We first prove that $1,H,K$ are linearly independent on every nonround embedded $C^2$ sphere, where $K=\det S$. We give details including the degenerate linear Weingarten relation.

The following classical quadratic differential argument will be useful. If $Y$ is an immersed two-sphere with a $C^1$ unit normal field $N$ and $C^1$ local immersion charts, it can be written in $C^2$ graph charts: the graph gradient is a quotient of components of $N$. Suppose a $C^1$ position field $Z$ has differential tangent to $Y$ and $dZ=dY\,T$, where $T$ is continuous self-adjoint in the induced metric with constant trace. Then $T$ is scalar. Indeed taking the tangential part of $d(dZ)=0$ gives the Codazzi equation weakly for the lowered tensor. In the $C^2$ graph charts the tangent vectors and dual projections are $C^1$, so the product rule for derivatives of continuous fields applies. Equivalently one can smooth the position functions in coordinates and pass to the weak equations. In local conformal coordinates for the $C^1$ metric the trace-free part has holomorphic quadratic coefficient by the two Codazzi equations. To specify the regularity, local isothermal coordinates may be taken in $W^{2,p}$ for finite $p>2$ and $C^1$ with nonsingular derivative. One construction takes a harmonic function close in $C^1$ to the first coordinate on a small rescaled disk after linear normalization, then integrates its conjugate differential. Indeed on the unit disk the rescaled Laplacian of the metric differs from the flat Laplacian by an operator $W^{2,p}\to L^p$ of norm tending to zero. Apply the zero-boundary Dirichlet inverse by a Neumann series to correct the first coordinate, and use Sobolev embedding. The conjugate differential is closed by harmonicity. In these charts the connection is in $L^p$, and the weak calculation follows directly from $d(dZ)=0$ by pairing with the $W^{1,p}$ dual frame, using smooth approximation. In detail for the trace-free covariant entries $a,b,-a$ it gives $a_y=b_x,\ -a_x=b_y$ since the conformal connection terms cancel. Thus $(a-ib)\,dz^2$ is holomorphic. Such a differential vanishes on a sphere (the square of the canonical bundle has degree $-4$). This proves the assertion without assuming the curvature functions are differentiable.

A relation not involving $K$ would make $H$ constant, so apply this argument with $Y=X,\ Z=N$. If a relation involves $K$ write it
$$
         (\kappa_1-c)(\kappa_2-c)=d,\qquad c,d\in\mathbb R .
$$
There is at least one umbilic since otherwise the distinct eigenlines give a continuous line field on a sphere, impossible by orienting it on the simply connected sphere. Thus $d\ge0$.

Suppose $d>0$. Both $\kappa_j-c$ have the same fixed sign. Take $b$ equal to $\sqrt d$ with this sign and set $\lambda=c-b$. The immersion
$$
                 Y=N-\lambda X
$$
has differential $dX(S-\lambda I)$ everywhere nonsingular, and $N$ is still a $C^1$ unit normal. Now $Z=X$ gives the self-adjoint endomorphism $(S-\lambda I)^{-1}$ with trace
$$
      \frac1{\kappa_1-c+b}+\frac1{\kappa_2-c+b}=\frac1b .
$$
Thus $S$ is scalar. This argument includes $\lambda=0$ and does not require an offset to remain embedded.

## The degenerate case

If $d=0$ at least one curvature equals $c$ everywhere. We have $c\ne0$, since $K\equiv0$ contradicts Gauss-Bonnet. On the open set $U$ where the other curvature $k$ differs from $c$, put
$$
                    F=X-N/c .
$$
It has constant rank one there. Locally $F$ parametrizes a regular $C^1$ arc $C(s)$ with arclength coordinate $s$ by the constant rank theorem. Write $T=C'$. Its line is the ambient $k$-principal line, and $N$ is perpendicular to it. Along each local fiber the normal varies regularly in the unit circle in $T^\perp$, since $dN=c\,dX$ on the fiber. Choose two nearby transverse sections of the rank chart with linearly independent normals. Their normalized cross product gives $T$ up to sign, showing $T$ is $C^1$. Taking the product with $T$ after differentiating $X=C+N/c$ along a section gives
$$
              \frac1{1-k/c}=1-\frac{N\cdot C''}{c}.                   \tag{1}
$$
Indeed $dF(T_{\rm section})=T$, so the component of $dX(T_{\rm section})$ along $T$ is $1/(1-k/c)$.

Fix a connected fiber component in $U$. Its arc germ at the fixed image point is the same in overlapping rank charts, since an open overlap maps onto a relative neighborhood in both arcs. In particular the arclength curvature vector $C''$ is fixed all along this component, independently of the choice of sign of $T$. Equation (1) bounds $|1-k/c|$ below by $1/(1+|C''|/|c|)$ there. Consequently its closure stays in $U$, and it is closed in the sphere by continuity of $F$ and closedness of components in a level set. The component is compact. Its normal image is open and closed in the unit circle perpendicular to the fixed line, hence the entire circle. Therefore $|C''|<|c|$: otherwise the right side of (1) vanishes somewhere on this same component. It follows that **everywhere** on $U$ one has $|1-k/c|>1/2$. This makes $U$ closed as well. It cannot be the whole sphere because there is an umbilic. Thus $S=cI$ everywhere in this case too.

Finally an everywhere scalar shape operator is constant by weak Codazzi, and integrating $dN=c\,dX$ gives a sphere (the planar case cannot be compact). This proves independence. The fiber argument is needed because dividing by a curvature difference in the degenerate relation would lose precisely the possible junctions with umbilics.

## Realizing the six independent responses

For an ambient velocity $W$ put $f=W\cdot N$. The volume, area and total mean curvature derivatives are integrals against
$$
                             1,\quad 2H,\quad K ,
$$
respectively, by the divergence theorem, the area variation and the [mean curvature first variation](./R940-the-mixed-second-variation-of-integrated-mean-curvature-and-the-fifth-ambient-row.md). By independence choose three points where the three value vectors are independent. The points may avoid the mirrors and the prescribed marks and their reflections, by continuity. Choose small disjoint neighborhoods of their orbits. Take a constant normal at each center multiplied by a nonnegative smooth bump, and reflect the fields. The responses divided by the respective positive masses approach the three value vectors as the neighborhoods shrink. The three fields therefore give an invertible response on these three integrals and leave all three mirror curves unchanged.

For each closed planar mirror curve choose a point with nonzero curvature away from the other two mirrors and the excluded finite set. This exists since an entire regular closed curve cannot be straight. One may also see transversality at mirror points from invariance: a reflection acting nontrivially on the surface cannot fix a point and its entire tangent plane pointwise. In that case a local graph over the mirror would be pointwise fixed, and the same local graph argument at its closure would force the connected surface into the mirror. Hence at a point of a single mirror the surface normal lies in that plane and the fixed curve is regular. Intersections of two mirrors on the sphere are isolated since the tangent plane has to contain both reflected coordinate directions. Along the curve use a small bump field in the direction of its curvature vector at the chosen point, reflected into all copies. The derivative of length is minus the integral of the product of the curvature vector and the velocity. The chosen response is nonzero, and the other two length responses vanish. The complete matrix is block triangular with both diagonal blocks invertible.

On a compact $C^2$ family, take a finite union of such ambient fields by openness of rank. With moving marks one may localize the choices by continuous nonnegative parameter cutoffs supported in the corresponding neighborhoods, positive on a cover, so that the fields still vanish near each marked point where required. For the resulting matrix $J$ take $P=J^T(JJ^T)^{-1}$. The nonlinear response to a sum of the fields with coefficients $Pz$ has the form $z+E(z)$ relative to the original integrals. Its derivative in $z$ is continuous in the data, and $DE(0)=0$, so a uniform small ball has $\|DE\|\le1/2$. The iteration $z\mapsto d-E(z)$ for target change $d$ of at most half the radius gives continuous coefficients, vanishing when $d=0$. All statements about an arbitrary finite set on a compact family use fixed material marks or continuously varying finite lists. For the last three integrals the same argument using only off-mirror fields gives the relative assertion. The resulting ambient changes tend uniformly to zero in $C^2$ with $d$. The [ambient chord estimate](./R940-a-six-column-ambient-correction-with-full-time-control-of-area-and-three-mirror-lengths.md#pointwise-and-global-costs) gives vanishing tube loss, and the derivative bound gives vanishing metric loss.

To obtain the claimed unmarked test, restrict to a compact time neighborhood of a noninitial nonround pose, away from the initial time, retaining nonroundness. Vary only the target volume by a continuous small bump in this interval, zero at its ends, making the volume at the desired pose different from the initial one. Congruence is impossible and the rigid Hausdorff discrepancy is positive by compactness of bounded rigid placements. A strict marked margin persists by the uniform displacement bound, or one can fix a prescribed finite witness exactly. This argument preserves strict inequalities with some room. It gives no control of the Gram error at a rate faster than the size of the chosen changes and does not turn the integral constraints into a common metric.
