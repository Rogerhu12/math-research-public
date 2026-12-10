# Two signed quaternion cones for simultaneous physical changes of both marked endpoints

Choose weighted material marks with nonnegative weights of sum one. Subtract the weighted mean of each point configuration and of each displacement. Denote the original initial and terminal configurations by $X_i,Y_i$ and their physical increments by $U_i,V_i$. For the component of $O(3)$ with determinant $s=\pm1$, set $S_s=\operatorname{diag}(1,1,s)$. For $q=(q_0,v)\in\mathbb R^4$ write
$$
R(q)=(q_0^2-|v|^2)I+2vv^T+2q_0[v]_\times .
$$
On the unit sphere these are all proper rotations. The two sheets $R(q)S_s$ cover $O(3)$. Lists of marks and weights may differ between the sheets as long as each list compares the same material labels at the two times.

The exact weighted centered squared distance for a unit quaternion is $\sum_i w_i|Y_i+V_i-R(q)S_s(X_i+U_i)|^2$. For every unit $q$ it is at least
$$
  \sum_i w_i\left[
  |X_i|^2+|Y_i|^2+2X_i\cdot U_i+2Y_i\cdot V_i
  -2 Y_i\cdot R(q)S_s X_i-2 V_i\cdot R(q)S_s X_i-2Y_i\cdot R(q)S_s U_i\right].
$$
The omitted expression is $\sum_iw_i|V_i-R(q)S_sU_i|^2\ge0$ for this *same* $q$. Multiply the terms without $R$ by $|q|^2$ to obtain a homogeneous quadratic $q^T K_s(U,V)q$. The real symmetric $4\times4$ matrix $K_s$ is affine in any coefficients entering the actual displacements linearly. The single matrix inequality $K_s(U,V)\succeq d^2 I_4$ suffices for the whole sign component. It is valid at singular cross covariances and at repeated extremal rotations. Compute its entries by evaluation on $e_i$ and $e_i+e_j$. For final certification one can instead form $K_s$ from the changed positions with the displacements set to zero; its lowest eigenvalue is exactly the squared least marked error. Interval enclosures of the positions and a positive-definite test for $K_s-d^2 I$ give a strict lower bound without choosing an extremal rotation.

For the [odd supports on the verified torus](R940-anisotropic-affine-world-changes-and-odd-normal-supports-preserve-a-global-separation-of-all-opposite-normal-sheets.md), the two marked displacement arrays are linear in actual spherical supports at the two endpoints. The same coefficients give the two complete physical metrics. If $T_t$ is the tangent matrix and $Z_t$ its support increment, write $G'_t=(T_t+Z_t)(T_t+Z_t)^T$ and $L_t=T_tT_t^T+T_t Z_t^T+Z_tT_t^T$. For fixed $0\le\epsilon<1$ the two sufficient constraints
$$
 G'_t\preceq(1+\epsilon)L_0,\qquad (1-\epsilon)G'_0\preceq L_t
$$
are convex Schur complements in the single global initial support and all later supports. Since $L_t\preceq G'_t$, both relative bounds hold for the *same realized metric* $G'_0$. This permits simultaneous changes to the physical initial geometry and to both signed macro margins. Elliptic radius constraints, the nonlocal radius and the first diameter are still priced on the resulting actual body.

## Joint initial and later physical support test

Run 48517547142, job 149051447161, restored the verified 332-slab parent that run 48508192714 retained. The directed endpoint reconstruction and direct quaternion checks ran on both sheets. The six working defect thresholds were .829803065, .884803065, .912303065, .926053065, .932928065 and .936365565. The first stopped after one exchange. The other five used all 18 exchanges. The closest final constraint excess was $1.77723821\times10^{-6}$ at the fifth threshold, against an internal feasibility tolerance $2\times10^{-7}$. The feasibility solver saved its original zero coefficient bank. The independent original lower and upper defects were .477280078 and .951139375, with marked-period log span .138001132. The run supplies no infeasibility certificate at the five exchange limits. The existing continuous geometry belongs to the retained parent.

Source and configuration are pinned by `fe687cd48e77263a888f522129b76420be4fb4af`. Artifact 16392650855 has 2,575 bytes and ZIP SHA-256 `2b14c729f3b7fc30e86a78557e50dea22d4c6bf7779603d9d846a587560f4e2b`.

## The saved minimax bank and the exact initial diameter

Run 48527411227, job 149085684912, used head `96895474303a8d0f3232640c47c782ea3561ecc6`. Artifact 16397624591 has 27,232 bytes and ZIP SHA-256 `b4ebc0c3ecf4371da204b1b470b0b88df5a3e10ee40fb799341db3d584f449d4`. The 12 linear minimax proposals were saved before screening. The final exchange had 23,570 rows. The fourth zero-based proposal at full work gain reached .835405152 on its working grid. Both endpoints changed; each candidate uses its own realized initial metric for the entire time interval.

At gains $1/8$ and $1/16$ the independent upper spectral defects decreased from .951139375 to .936144862 and .943483356. The lower defects were .477280079, .477357968 and .477318738 respectively. Their marked-period log spans decreased from .138001132 to .137978179 and .137989649. At time zero the sufficient focal tests using the enlarged diameter bounds reached 1.003251478 and 1.000442378. Selection retained the parent. The smaller $1/32$ and $1/64$ had passed the motion and harmonic screens; neither was among the two held trials.

Here the mode with $z=a\cdot n$, $|a|=1$, is $h=z^d/[d(d-1)]$ with $d=3,5,7$. The two spherical eigenvalues of $C_h=\nabla^2_{S^2}h+hI$ are $-z^d/d$ and $z^{d-2}(1-(1+1/d)z^2)$. Both have absolute value at most $1/d$. Indeed the positive interior maximum on $[0,1]$ is $2((d-2)/(d+1))^{(d-2)/2}/d$, and $(1+3/(d-2))^{d-2}\ge4$. Thus $L=\max_j\sum_m|c_{jm}|/d_m$ bounds the operator norm uniformly for the convex interpolation of the coefficient rows $j$.

Let $R$ be any certified common reach lower bound for the original embedded movie. If $|b|L<R$, every field $X_s=X+s(hn+\nabla h)$, for $s$ between zero and $b$, is immersed: on the tangent space its derivative factor is $I-s C_h S$, where $\|S\|\le1/R$. The oriented normal at every label stays unchanged. A first self-contact of this regular homotopy must have coincident tangent planes, since a transverse intersection persists on preceding slices. Uniform local injectivity on the compact regular homotopy excludes pairs tending to the same label. At a tangency the two normals are parallel or opposite and the added vector is the same at both labels by oddness of $h$. Coincidence would therefore give a self-intersection of the original embedding. This proves embeddedness. The same even-vector cancellation preserves every nonzero doubly normal chord in either direction, including the diameter. The normal stays $C^1$ in local graph coordinates, so the shape operator there is $S(I-s C_h S)^{-1}$. Its norm is at most $1/(R-|b|L)$. The focal-radius/doubly-critical-distance characterization gives a global reach lower bound $R-|b|L$. Reaching the original required radius still requires the sharper local curvature test throughout the new movie. The discrete earlier focal scores were upper tests, not certified principal-curvature counterexamples.

[The baseline continuous certificate](R940-a-four-parameter-area-differential-and-an-adaptive-initial-diameter-bound-close-the-entire-period-informed-torus-tube.md) supplies $R=D_0/10$. The new evaluator uses the directed lower bound for the baseline diameter and the dyadic coefficient bank, and measures the shape operator by its actual new tangents and the unchanged normal derivatives.

## Regular one-eighth physical world

Run 48532695219, job 149103902613, head `680bd19ea7c36071581e0c8493935a1a7dbd3f1c`, returned artifact 16401083472 (3,929 bytes), ZIP SHA-256 `606f2fb442a8e88dfe4db5540ae2be9c0d0500c8f2a55261d7db7d120976e658`. All eight gains have global support-Hessian norm below .121133966, whereas the directed reach lower bound for the source exceeds .258503851. The preceding argument proves whole-time embeddedness, unchanged doubly normal chords and unchanged diameter throughout all eight homotopies. At the selected one-eighth gain, $D_0<2.586651419$, the all-time reach exceeds .243362105, both signed material motions exceed $.303301331D_0$ and $.571645831D_0$, and image motion exceeds .183520569 in physical length.

On the 420 by 12,850 held grid, the principal-curvature ratio was .999482256 at that gain. The two relative metric defects against its own initial metric were .477357967 and .936144861, compared with .477280078 and .951139375 against the parent’s own initial metric. The harmonic span was .137978179. Gains $1/16$, $1/32$ and $1/64$ gave upper defects .943483356, .947283363 and .949209350, with measured focal ratios .998557012, .998094957 and .997864071. The required complete focal bound for the selected field remains open. An earlier certified near-focal label was given in raw spline coordinates. Evaluating the numerically identical material coordinates after registration need not evaluate that same physical foot.

### Directed curvature on the old raw near-focal point

The displayed parameter pair of the 332-slab proof belongs to the raw pre-registration quintic surface. At exactly $t=0.0004380943670345601$, $q=(0.22961830252913165,0.5311241889233471)$, the prior certified normalized curvature exceeded 0.99982413479889. On the selected 1/8 support, the true principal-curvature ratio at this same raw point is below 0.996192. The nearby numerically selected raw point $(0.229838440561726,0.5310061567816218)$ was reevaluated with interval arithmetic and gives an upper bound of 0.996187. At the earlier half time the old-point ratio is below 0.995973. At time zero it is below 0.995753. These three results are local.

The calculation used the original first-slab tensor-product position, its two first derivatives and its three second derivatives, the exact conformal quotient and its first two derivatives, the previously integrated four-parameter area Taylor enclosure, and the true initial raw diameter interval. With raw conformal tangent matrix $T$, unchanged normal derivative $N$, support derivative $V$ and $a=A_t/A_0$, the true scaled tangent is $Z=T/\sqrt a+V/s_0$. The tested quantity is $(D_{\rm raw,0}/10)\sqrt{\lambda_{\max}((ZZ^T)^{-1}NN^T)}$. Thus a material chart or a floating quadrature for the source normalization is unnecessary at the selected raw point. The largest ratio on the earlier held registration grid occurred at a different location at time zero. Full space-time curvature at the required radius remains open.

Run 48539171764, job 149126450490, trigger 8cdacc96e2db81bd12bad700e11088dd9641f497, artifact 16401528469 (1,441 bytes), SHA-256 `f8294fbe844f54f17ec3dbd7c4b71ffbf29ebc3f9e5af6d5083bc8adcce10cb4`; source 315f96e8a8c9f6e573f420071bf78ff8ddf128a9.
