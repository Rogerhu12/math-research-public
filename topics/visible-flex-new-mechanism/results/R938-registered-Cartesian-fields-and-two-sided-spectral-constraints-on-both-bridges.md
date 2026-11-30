# R938. Convex tensor inequalities for Cartesian corrections in the two true material charts

Keep the two-buffer metric, the full positive constant-amplitude orbit at $\gamma=.08$, and the two complete hard-end Cartesian fields of R938. The starting six jets are those of one actual retained spatial state. All corrections below are added **after** evaluation at the original material angle. In particular a perturbation varies a physical point while the material label and the target tensor stay fixed. This is a different set of spatial controls from perturbing the curve before equidistribution. The finite convex viewpoint of R935 applies; here the coordinate fields, their complete closed-shell action, and the two-sided strain tests refer to the R938 bridge data.

## The same correction at every phase and on both physical grids

On the free arclength interval $l<s<r$ of each bridge use four cardinal cubic B-splines $B((s-l)/h-j)$, $0\le j<4$, with $h=(r-l)/7$ and support $0<x<4$ for $B$. Add four local cubics of step $h_0=1/128$, with left support edges $h_0,3h_0,L-7h_0,L-5h_0$, where $L$ is the arclength of the corresponding whole bridge. In particular the original radial error at $L_1-1/32$ lies inside the last two supports. Extend them by zero. Both their first two derivatives vanish on the two external sides. On the first bridge $[l,r]=[1/2048,47/40-1/2048]$ and on the second $[l,r]=[1/2048,13/20]$. Multiply each radial function by $1,\cos(k\phi),\sin(k\phi)$, $1\le k\le4$, at the registered material angle. Give each product its own three Cartesian coefficients. The result $H_c$ has 432 scalar coefficients for the pair of bridges. At each interface the extension by zero is $C^2$. The three radial zeros as full periodic functions also preserve every mixed and pure angular hard-end trace. The two Enneper collars on the first bridge, the tilted collar on the second, its right cone and the entire remaining material therefore retain their physical fields.

Put $Y_c=Y+H_c$ and extend in time by $F_{c,\beta}(s,\phi)=R_\beta Y_c(s,\phi-\beta)$ on the original moving part, keeping the actual stationary completion. At fixed $s,\phi$ the target-orthonormal Cartesian matrix is
$$
 A_c=[\,Y_s+H_{c,s},(Y_\phi+H_{c,\phi})/D\,].
$$
Both columns depend affinely on the *finite* coefficients, without an inverse-chart linearization. In another regular radial label $t$ the added derivatives are $H_t=s_t H_s$, $H_{tt}=s_t^2H_{ss}+s_{tt}H_s$, $H_{t\phi}=s_tH_{s\phi}$. Angular differentiation acts on the original material Fourier modes. The numerical world uses its represented radial clock and actual radial target $m$; at its nodes the first variation of the normalized radial column is $(s_t/m)H_{c,s}$. The resulting six jets provide the tangents, second fundamental form and normals for a real test of every new closed shell.

## Upper and lower constraints for the two eigenvalues

Let $A_0=Q S$ denote a thin polar decomposition of the current $3\times2$ matrix at a mark. Choose any orthonormal completion for a deficient $A_0$. For $u\ge l_0\ge0$ impose
$$
 \|A_c\|_{\rm op}\le u,\qquad
 {Q^tA_c+A_c^tQ\over2}\succeq l_0 I .
$$
For every unit $v\in\mathbb R^2$, the second inequality implies $|A_c v|\ge (Qv)\cdot A_c v\ge l_0$. Squaring yields $l_0^2 I\preceq A_c^t A_c\preceq u^2 I$. The upper condition is necessary and sufficient for the upper eigenvalue. The lower one is sufficient and depends on the chosen polar frame. It is exact at the current field. A small displacement that rotates the frame can be tested again with its actual singular values. The sets above are convex in the spatial coefficients for each material mark; arbitrary intersections are convex too.

For each sample take $u=1+\delta$ with $\delta\ge0$ and impose both
$
\operatorname{Sym}(Q^tA_c)\succeq(1-\delta)I,\qquad
\operatorname{Sym}(Q^tA_c)\succeq l_{\rm floor}I .
$
Initially the nonnegative floor is no greater than the current regional minimum singular value; the later lifting step specifies its proposed increase. Thus the effective lower bound is $l_0=\max(1-\delta,l_{\rm floor})\ge0$. The variable $\delta$ measures a singular-value slack, not the relative Gram error. The resulting relative Gram bound is $\max(u^2-1,1-l_0^2)$ whenever the two constraints hold. In particular when $0\le\delta\le1$ and the extra floor is inactive, it is at most $2\delta+\delta^2$. For an upper violation let $w,v$ be a maximizing left and right singular-vector pair. Its affine halfspace is $w^tA_c v\le1+\delta$. For a violated lower inequality take a minimizing eigenvector $v$ of the displayed symmetric matrix and the halfspace $(Qv)^t A_c v\ge l_0$. The signed derivative of each such row includes both physical columns. These are valid supporting inequalities at every coefficient vector. Finite cutting rounds furnish proposals. Actual singular values on *all* selected labels are recomputed before retention, whether or not the cutting planes close the relaxation. This is a measured sampled inequality. A uniform smooth metric claim needs a separate all-material enclosure.

## The physical comparison uses the same surface

The initial finite coefficient vector is zero over a genuine retained two-bridge candidate. The spline patch keeps angular periodicity and preserves all positions and tangents of the authentic boundary curves. At both mesh resolutions the attained orbit source is compared to the entire opposite triangulated shell. In forming a search direction the previously attaining face and its three barycentric weights are fixed, and so are the two endpoints of the reference diameter. Every backtracked trial measures the full opposite faces and reselects both addresses. Attainment and smooth Hausdorff bounds remain distinct.

For a current source normal $n$ and displacement $d=X_j-X_i$, use the signed ball excess $b=2\epsilon\tau n\cdot d-|d|^2$, $\epsilon=\pm1$. Put $T=Y_t$, $C=Y_\phi$ and fix the actual orientation at that vertex. Then
$$
 \delta n={\pm(I-nn^t)(\delta T\times C+T\times\delta C)\over|T\times C|},\qquad
 \delta b=2\epsilon\tau(d\cdot\delta n+n\cdot\delta d)-2d\cdot\delta d .
$$
The source and target may each belong to either the rotating or stationary part. Apply their own rotation, and only a moving corrected mark has a nonzero shape column. For each selected yaw the implementation visits both ordered choices and both signs for all close pairs involving a movable material vertex, retaining the most violated rows per group for the local search. The distance cutoff is $2\tau$, beyond which $b\le0$. New violations and previously inactive pairs are tested by the full original shell observers. A frozen-row decrease alone confers no ball certificate. Distinct material labels with identical binary positions are recorded. They do not authorize division by zero, nor do they on their own decide smooth injectivity.

All four original marked shell measurements and their actual reported qualifiers determine whether a global proposal is accepted. The physical box, polar frame, solver outcome, sampled values and any budget stop accompany a retained state. This construction changes the two spatial bridges in their registered labels and preserves the fixed material. It does not assume a qualifying immersion already exists.

## Principal curvature at the actual closed-shell marks

On each of the two original labeled geometry meshes, use the actual four phase angles. Save the coordinates, material labels, all six Cartesian jets of each attained moving mark, fundamental forms, physical and target-normalized area, both target-normalized squared stretches, and both signed principal curvatures. These measurements distinguish a small area from a large second fundamental form. At a simple principal curvature take the generalized eigenvector normalized by $v^t I v=1$. Then
$$
 \delta k=v^t(\delta II-k\delta I)v,\qquad
 v^t\delta IIv=\delta n\cdot X_{vv}+n\cdot\delta X_{vv},\quad
 v^t\delta Iv=2X_v\cdot\delta X_v .
$$
Both signs and both principal directions are inspected. At a repeated principal curvature these rows constrain the selected directions; a bound on all eigen-directions in its eigenspace would be needed for a directional certificate. The complete nonlinear mesh reevaluates the actual extremum. For a resolved ball witness with positive squared length the signed rate of $2\epsilon\tau n\cdot d/|d|^2$, multiplied by the original $|d|^2$, is $2\epsilon\tau(d\cdot\delta n+n\cdot\delta d)-2b_0d\cdot\delta d$, where $b_0$ is the original signed ratio. Both ordered signed extrema enter the trial direction with their own source normals.

The solver imposes a positive lower singular-value target separately from its upper bound. For each physical mesh and bridge it starts at $0.98$ times its current minimum singular value capped at one, and requests the next of $0.05,0.2,0.5,1$. A common variable in $[0,1]$ measures how much of this proposed lift fits inside the trial box. A second independent bounded variable rewards simultaneous reduction of the attained curvature and ball excess. The selected tensor candidate must pass the lower-floor measurement before backtracking. These intermediate targets do not certify the required strain tolerance. All reports retain the nonlinear shell observations.
