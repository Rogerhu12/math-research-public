# Parallel tangent and position moments along arbitrary material paths, with a three-point reach constraint at finite tolerance

Let $X$ be a $C^2$ isometric immersion of a Riemannian surface $(M,g)$ with all principal curvatures bounded in absolute value by $B$. Fix an oriented, arclength-parametrized, piecewise smooth material path of length $l>0$, and a $g$-parallel orthonormal frame along it. Write $w(s)\in\mathbb R^2$ for the components of the tangent in that frame. Write $G(s)$ for the $3\times2$ matrix whose columns are the two spatial tangent vectors. In all endpoint differences the two frames refer to the same parallel transport; a full turn of a non-geodesic material path is allowed.

## A joint constraint on endpoints and full tangent frames

Set
$
 W=\int_0^l w,\qquad U(t)=\int_t^l w,\qquad
 m=l^{-1}\int_0^l U,\qquad
 \sigma^2=l^{-1}\int_0^l |U-m|^2.
$
Then $\sigma>0$. If $\Delta G=G(l)-G(0)$ and $D=X(l)-X(0)-G(0)W-\Delta G\,m$, then
$
 \boxed{\ \|\Delta G\|_F^2+|D|^2/\sigma^2\le B^2l^2.\ }
$
Indeed $X'=Gw$ and $G'=N b^T$ for the two components of the second fundamental form with one slot along the path. Thus $|b|\le B$. Integration and a change of order give $\Delta G=\int G'$ and $D=\int G'(U-m)$. For each row of $G'$, project in $L^2([0,l],\mathbb R^2)$ onto the two constant coordinate vectors and onto $U-m$. They are mutually orthogonal and the squared norms are $l,l,l\sigma^2$. Sum the three Bessel inequalities and use $\|G'\|_F\le B$. Along a geodesic, $w$ is constant and $\sigma=l/\sqrt{12}$.

For $A\in\mathbb R^{3\times2}$ and $v\in\mathbb R^3$ one further has
$
 \langle A,\Delta G\rangle_F+v\cdot D
 \le B\int_0^l\|A+v(U-m)^T\|_{\rm op}\,dt .
$
The right side is the exact support of the relaxation allowing an independently selected matrix $G'=nb^T$ at each time, with $|n|=1, |b|\le B$. A measurable top pair of singular vectors attains that relaxation. A physical surface supplies additional compatibility and endpoint conditions. Several position moments can use the same matrix field under the integral.

For $g=\lambda(q)^2dq^2+P(q)^2du^2$, the coframe is $(\lambda dq,Pdu)$ and the connection angle of the coordinate frame is $P_s\,du$, $s$ being meridian arclength. Starting at identity, multiply the spatial coordinate tangent frame at the far endpoint on the right by the rotation of angle $-\int P_s\,du$ to form $G(l)$. The components used in $W$ are obtained by applying the opposite rotation to the coordinate displacement along the path. Thus arbitrary material paths determine affine endpoint expressions in positions and first derivatives for one fixed metric. Multiple paths may share both domain nodes and the corresponding six Cartesian derivatives.

## A position-only constraint for a single metric tolerance

Suppose the closed embedded surface has reach at least $r>0$ and
$(1-\epsilon)g\le X^*(\text{Euclidean metric})\le(1+\epsilon)g$.
At material labels $B_0,A_1,\ldots,A_k$ choose upper bounds $L_i$ on $d_g(B_0,A_i)$ and lower bounds $d_{ij}$ on the global intrinsic distances $d_g(A_i,A_j)$. Use any nonnegative weights with $\sum p_i=1$. Put
$
 c_{ij}=2r\sin\!\left(\min\left\{\frac{\sqrt{1-\epsilon}d_{ij}}{2r},\frac{\pi}{2}\right\}\right).
$
Then
$
 \boxed{\ 
 \left|X(B_0)-\sum_i p_iX(A_i)\right|^2
 \le (1+\epsilon)\sum_i p_i L_i^2-\sum_{i<j}p_i p_j c_{ij}^2 .
 \ }
$
The upper metric inequality bounds each Euclidean distance to $B_0$ from above. The reach–intrinsic distance inequality bounds each Euclidean distance between endpoints from below by $c_{ij}$, including the cutoff when the intrinsic lower bound reaches $\pi r$. The Euclidean weighted variance identity gives the result. For a meridian segment of total length $2d$ and its central station, when global endpoint distance is $2d$, this becomes
$
 |X_- -2X_0+X_+|^2
 \le4(1+\epsilon)d^2-4r^2\sin^2\!\left(\min\{\sqrt{1-\epsilon}\,d/r,\pi/2\}\right).
$
In particular this bound uses no derivative comparison between the induced and target metrics. On a rotational two-pole surface the absolute difference of meridian arclength from a pole is a global distance lower bound. An arbitrary oblique material path supplies an upper length bound. Directed enclosures of these input lengths and of the physical positions suffice for a rigorous finite-point rejection. The first-derivative tangent-frame test above requires exact isometry or separately controlled tangential connection error.

The official numerical operator with blob 37734df122e77672ec197881c3143aae0909cfb4 joins oblique, meridian and angular paths, and samples triples with independently evaluated path moments. Its numerical quadratures and finite layouts are separate from the inequalities proved here.