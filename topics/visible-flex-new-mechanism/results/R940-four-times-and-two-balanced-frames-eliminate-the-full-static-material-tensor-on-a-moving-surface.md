# Four times and two balanced frames eliminate the full static tensor

**Proved.** This is for one specified material motion. It includes shear and permits any positive definite common metric. Times need not form a discrete set. The physical shape and, if desired, its registration can both be varied using the last formula.

## Statement

In any basis at one material point write $H_t=(dF_t)^T dF_t>0$ for the continuous family of Gram matrices on compact time set $T$. The price is the least $\epsilon\ge0$ such that one $g>0$ has
$$
 (1-\epsilon)g\preceq H_t\preceq (1+\epsilon)g\qquad(t\in T).
$$
Use $P\succeq0$ with $\operatorname{tr}P=1$, and write $P:A=\operatorname{tr}(PA)$. For $A=H_a,B=H_b$ put
$$
 D_{ab}(P)=\sqrt{(P:(A-B))^2-4\det P\det(A-B)},\qquad
 Q_{ab}^{\pm}(P)=\tfrac12(P:(A+B)\pm D_{ab}(P)).
$$
Then the exact price is
$$
 \boxed{\ \max_{a,b,c,d\in T,\ P\succeq0,\ \operatorname{tr}P=1}
 \frac{Q_{ab}^+(P)-Q_{cd}^-(P)}{Q_{ab}^+(P)+Q_{cd}^-(P)}\ }. \tag{1}
$$
Repetitions are allowed. The only continuous frame variable is a closed unit disk, since one can set
$P=\tfrac12\left(\begin{smallmatrix}1+x&y\\y&1-x\end{smallmatrix}\right)$ for $x^2+y^2\le1$. Formula (1) uses arbitrary coordinates although the trace normalization chooses an auxiliary Euclidean norm.

## Proof

The price is strictly less than one by comparison with a scalar multiple of the identity using the global eigenvalue bounds. For $0\le e<1$ the equivalent linear sandwich is
$$
 (1-e)H_t\preceq Z\preceq(1+e)H_t,\qquad Z=(1-e^2)g .
$$
Thus minimize over symmetric $Z$ the maximum of the affine functions
$$
 f_{t,u,s}(Z)=s\left(1-\frac{u^T Zu}{u^T H_tu}\right),
 \qquad |u|=1,\quad s=\pm1 .
$$
The objective is coercive by any one time, so the minimum is attained. At a minimizer zero is in the convex hull of the active gradients. Indeed, otherwise a separating direction strictly decreases all active functions, uniformly on an open neighborhood of their compact index set. The complementary compact set has a strict value gap and the slopes are bounded. This contradicts minimality.

By eliminating affine dependences in the three-dimensional space of gradients, retain at most four active indices with positive weights $\lambda_i$ summing to one and weighted gradient zero. Put $v_i=(\lambda_i/(u_i^TH_{t_i}u_i))^{1/2}u_i$. Then
$$
 \sum_{s_i=+1} v_i v_i^T=\sum_{s_i=-1}v_i v_i^T=P .
$$
Both signs occur. Rescale all $v_i$ by the same factor for unit trace. Writing $U=\sum_{s_i=+1} v_i^TH_{t_i}v_i$ and $V=\sum_{s_i=-1} v_i^TH_{t_i}v_i$, the active equalities give $(1-e)U=P:Z=(1+e)V$. Conversely any such balanced directions at any times give $(1-e)U\le(1+e)V$ for every feasible price, by summing the sandwich. Hence every ratio $(U-V)/(U+V)$ is a lower bound and some such ratio is exact.

If $P$ has rank one then every $v_i$ is in its range. The largest and smallest directional values on this line suffice, using repeated times. In particular a single vector on either side forces this case. Otherwise each side has exactly two vectors. The matrix of their columns is $P^{1/2}O$ with $O$ orthogonal, separately for the two signs. Maximizing the positive sum over the first frame gives
$$
 P:B+\lambda_{\max}\big(P^{1/2}(A-B)P^{1/2}\big)=Q_{ab}^+(P).
$$
The minimum on the other frame uses the smaller eigenvalue. These expressions extend to singular $P$ by continuity. The denominator in (1) is bounded below by twice the uniform minimum eigenvalue. This proves (1).

For just two matrices $A,B$ the arithmetic mean $g=(A+B)/2$ attains the price. This follows by testing any one direction with both times, since the mean attains the scalar optimum in every direction simultaneously. Equivalently, take the largest absolute generalized eigenvalue of $(A-B,A+B)$. For more times the two-time formula can be strictly optimistic.

## Sharpness of four times, even on a smooth path

Choose $0<\eta<1$ and two orthonormal bases $(u_1,u_2)$ and $(v_1,v_2)$ rotated by $\pi/4$ relative to one another. Take
$$
 H_i=I+\eta u_i u_i^T,\qquad H_{2+i}=I-\eta v_i v_i^T,\qquad i=1,2 .
$$
The identity as $g$ attains $\eta$, and the two frames in (1), scaled by $1/\sqrt2$, force this price. At $Z=(1-\eta^2)I$ the only active constraints are the four listed rank-one directions with the displayed signs, modulo reversing a vector. No three can balance, since no two opposite signs are parallel and one sign would have just one vector. Thus every triple has strictly smaller price by the separating-direction argument. A smooth path can visit the four matrices in sequence by convex interpolation with flat endpoint jets on each interval. In each open interpolating segment all inequalities are strict at that same $Z$: equality would require the same signed direction at consecutive ends. Every triple of times on the path therefore also has smaller price. Compactness and continuity give a strict gap even for the worst triple. The example concerns one material point and is realized there by the planar linear maps with positive square roots of these matrices.

## Evaluation and recovery

At any proposed threshold $e<1$ the separate four-time tests ask whether the maximum of
$$
 (1-e)Q_{ab}^+(P)-(1+e)Q_{cd}^-(P)
$$
is positive. If one of the two matrices of a pair dominates the other, replace that pair by the larger repeated for the positive sum or the smaller repeated for the negative sum. These are valid choices in the maximization over times, dominate the old tests and have linear scores. For every other pair the discriminant has the form
$$
 D_{ab}^2=(\alpha+\beta x+\gamma y)^2+
     (\beta^2+\gamma^2-\alpha^2)(1-x^2-y^2),
$$
where $A-B=\left(\begin{smallmatrix}\alpha+\beta&\gamma\\\gamma&\alpha-\beta\end{smallmatrix}\right)$ and $\beta^2+\gamma^2>\alpha^2$. Rotate the disk so $\gamma=0$ and $\beta>0$. Then $D_{ab}^2=(\beta+\alpha x)^2-(\beta^2-\alpha^2)y^2$. Consequently $0\le z\le D_{ab}$ is the convex constraint
$$
 \|(z,\sqrt{\beta^2-\alpha^2}\,y)\|_2\le\beta+\alpha x .
$$
Use a separate rotated projection of the *same* disk for the other pair. Each test is thus a linear maximization with at most three second-order cone constraints.

For continuous positive $H$ on the compact surface times $T$, the infimum over smooth common metrics of the global price is the maximum of (1) over material points. Necessity is pointwise. At a strictly larger threshold below one, extend each point's strictly feasible constant matrix in a smooth coordinate frame to a neighborhood. Compactness of $T$ guarantees strict inequalities there after shrinking. A smooth partition of unity combines finitely many such tensors by the convex inequalities. This argument claims smooth recovery with slack. It need not give a smooth optimizer at equality. If common symmetries are required under a compact group preserving the family as a set, one may average the resulting metric.

Finally let a variation of the physical map have velocity $W_t$ with uniform first-order expansion in the spatial $C^1$ norm over time. For fixed balanced frames and times the exact derivative is
$$
 \frac{2(V\dot U-U\dot V)}{(U+V)^2},\qquad
 \dot U=2\sum_{s_i=+1}\langle dF_{t_i}v_i,dW_{t_i}v_i\rangle
$$
and analogously for $\dot V$. The right derivative of the price is the maximum of these expressions over **all** maximizing frames and times. Indeed a fixed maximizer gives the lower bound, and maximizing indices at vanishing positive steps have a convergent subsequence limiting to a maximizer, with uniform first-order remainder. This argument uses the compact uneliminated frames, avoiding any eigenvector choices at ties. With a fixed smooth background metric for trace normalization the same compactness proof includes maximization over the entire closed surface.

The price only tests the specified registrations. Neither an optimal tensor for changing registrations nor an exact flex follows from a finite evaluation.
