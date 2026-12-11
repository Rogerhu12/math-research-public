# A cubic bound on changes of total mean curvature between two nearby isometric configurations

**Status: proved within the stated scope.** Let $M$ be an oriented closed surface. For nearby $C^2$ immersions $F_0,F_1$ with the same material metric, set $W=F_1-F_0$. Their signed total mean curvatures satisfy
$$
 |\mathscr H(F_1)-\mathscr H(F_0)|
 \le C\int_M |dW|^2\big(|dW|+|\nabla^2W|\big)\,dA_\gamma.
 \tag{1}
$$
Here $\gamma$ is any fixed smooth background metric. The constant is uniform in a small $C^2$ neighborhood of an immersion and along a compact family. In particular, the total mean curvature is constant along an isometric path that is continuous in $C^2$ and has finite quadratic variation in the $C^1$ norm in the bounded-variation-power sense specified below. A separate sufficient condition is vanishing cubic variation in $C^2$. The distinction matters because the project allows continuity in time in the strong spatial $C^2$ topology.

## Finite material chords

For the chosen oriented normal $n$, use $D_{ij}=\partial_i n\cdot F_j$ and $H=\operatorname{tr}_g(D)/2$. Thus a round sphere with outward normal has positive $H$. Put $\mathscr H(F)=\int H\,dA_g$. Define the symmetric contravariant tensor
$$
 A_F^{ij}=\frac{dA_g}{dA_\gamma}\big[(\operatorname{tr}_gD)g^{ij}-g^{ia}g^{jb}D_{ab}\big].
$$
Along a smooth family,
$$
 4\frac{d\mathscr H}{ds}=\int_M A_F^{ij}\,\partial_s g_{ij}\,dA_\gamma. \tag{2}
$$
Indeed, for normal speed $v$ one has $\partial_s g=2vD$, $\partial_s dA=2Hv\,dA$ and $2\partial_s H=-\Delta_g v-v|D|_g^2$. The integral of the Laplacian vanishes. Contracting the displayed tensor with $2vD$ gives $4vK$ in an orthonormal frame. For a tangential velocity the left side is invariant by reparametrization and the right side vanishes by integration by parts and contracted Codazzi. These two contributions prove (2). Its integrated form holds for the straight chord of two $C^2$ immersions that stays immersed. Approximate the two maps in $C^2$ by smooth maps, integrate (2) on each interpolating smooth chord, and take the uniform limit. Approximation only serves to establish the variation identity and places no condition on the approximating metrics.

If the two original metrics coincide, the chord $F_s=F_0+sW$ has
$$
 g_s=g_0-s(1-s)T,\qquad T_{ij}=\partial_iW\cdot\partial_jW.
$$
A sufficiently short $C^1$ chord is immersed throughout. Therefore
$$
 4(\mathscr H(F_1)-\mathscr H(F_0))=
 \int_0^1(2s-1)\int_M (A_{F_s}-A_{F_{1/2}}):T\,dA_\gamma\,ds. \tag{3}
$$
The cancellation is exact. The tensor $A_F$ is a smooth pointwise function of the first and second spatial jets on the open set of immersed first jets. A uniform injectivity bound on $dF_s$ and upper bounds on those two jets give
$$
 |A_{F_s}-A_{F_{1/2}}|_\gamma\le C|s-1/2|\,(|dW|_\gamma+|\nabla^2W|_\gamma).
$$
Substitution into (3) proves (1). A finite cover of a compact set of configurations supplies the stated uniform constants.

## Time regularity and approximate metrics

For partitions $\Pi$ of a time interval write $W_i=F(t_{i+1})-F(t_i)$. Summing (1) bounds the absolute difference between endpoint totals by
$$
 C\sum_{i}\|W_i\|_{C^1}^2\|W_i\|_{C^2}.
$$
Thus it is enough that $\sup_\Pi\sum_i\|W_i\|_{C^1}^2$ be finite. The maximum $C^2$ increment tends to zero by compact-time continuity. In particular time $1/2$-Hölder regularity into $C^1$ suffices. It also suffices that the sums of cubed $C^2$ increments tend to zero along refining partitions on every subinterval. This holds for time Hölder exponent greater than $1/3$ into $C^2$ and for little Hölder exponent $1/3$. Spatial interpolation on compact $M$ gives $\|dW\|_\infty^2\le C\|W\|_\infty\|W\|_{C^2}$, by bounding first derivatives with centered differences in a finite system of coordinate charts. Finite length in the uniform position norm is consequently another sufficient time condition. Strong spatial $C^2$ continuity by itself gives uniform smallness of individual increments. Estimate (3) requires control of their sum to conclude constancy.

For a time-smooth film with equal endpoint metrics $g_*=g(0)=g(1)$, integration of (2) by parts yields the error test
$$
 4|\mathscr H(F_1)-\mathscr H(F_0)|\le
 \sup_t\|g(t)-g_*\|_{L^\infty(\gamma)}
 \int_0^1\|\partial_t A_{F(t)}\|_{L^1(\gamma)}\,dt. \tag{4}
$$
Use Frobenius norms on the two dual symmetric tensors. For $\gamma=g_*$, entrywise errors at most $\epsilon$ in an orthonormal material frame give Frobenius error at most $2\epsilon$. In a coordinate frame normalized separately by its two lengths one must retain its actual correlation when converting to an orthonormal frame. Formula (4) supplies an obstruction for a candidate having a bounded change of cofactor, with the actual bound and frame specified.

## Application to the frozen thick nonrotational endpoints

On the first R1736 mother use the rank-one physical boost of R1796 with $S=e_1(d e_1+b e_3)^T$, $b=.004$, and $0\le d\le .000008$. Write $J(d)=\mathscr H(P_S)-\mathscr H(M_S)$ with the outward-positive convention. The five directed meridian integrals of $J'(d)$ and common polar-tail bound in the accompanying R1808 calculation give uniformly
$$
 -.357 < J'(d)<-.113.
$$
For direct audit, outward decimal intervals for the five finite portions are $(1.05175,1.14921)$, $(.67064,.74664)$, $(-1.94027,-1.88928)$, $(-.13754,-.12101)$, $(-.00001453,-.00000911)$. The two remaining polar regions in total have absolute contribution below $.001072$. Each differentiated quantity is evaluated with the same physical $b$ and the same material parameter $d$ on the whole surface. Native run 48725266452 used the R1600 directed ODE and R1736 frozen coefficients. The original five finite jobs were 149781128668, 149781128790, 149781128636, 149781128655, 149781128385, and the polar job was 149781128877.

In particular $|J(.000008)-J(0)|>9.04\cdot10^{-7}$. At least one of these two actual endpoint pairs has $|J|>4.52\cdot10^{-7}$. For that pair any isometric film satisfying one of the time regularity conditions above is excluded. A smooth film between those endpoints whose orthonormal three Gram errors all stay within one ppm must have the cofactor variation integral in (4) greater than $.904$ in the original units. The signed moment comparison selects between endpoint pairs whose individual material metrics agree exactly. It imposes no condition on the pair chosen at a zero of $J$ or on an arbitrary continuous-time path without a variation estimate.
