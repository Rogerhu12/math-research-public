# The real sixteen-gap motion retains its images, center and all six marks under uniform gradient regularization

**Proved.** Use the fixed material sphere, time range and **actual** $C^2$ central embedding $F_{1/2}$ of the [sixteen cubic gaps](./R940-one-thick-closed-sphere-motion-on-sixteen-cubic-time-intervals-at-764-ppm.md), and keep $g=F_{1/2}^*e$ exactly. For
$$
                   0\le s\le (.0018-.000764)/69
$$
there are material diffeomorphisms $\varphi_{t,s}$, initially the identity at $s=0$, such that $Y_{t,s}=F_t\circ\varphi_{t,s}$ is jointly continuous in spatial $C^2$ and
$$
       (1-.000764-69s)g<Y_{t,s}^*e<(1+.000764+69s)g               \tag{1}
$$
for all material points and times. The middle embedding, all six axis marks at every time, each image and its reach are **unchanged**. The same witness interval and numerical lower bounds for both displacements as in the [five-mesh calculation](./R940-a-whole-late-interval-and-five-synchronized-meshes-for-the-sixteen-cubic-time-spans.md) hold. For example, $s=10^{-8}$ costs at most .69 ppm in (1).

The useful assertion is uniformity. Replace the input by **any** motion continuous in spatial $C^2$ with the same middle embedding, the same three mirror actions and quarter-time exchange, all reaches at least $.298648$, and true spectral error strictly below $.000764$ on the whole compact product. At each fixed $s>0$ the resulting positions, up to translations, have one common spatial $C^{1,1/32}$ bound independent of the input motion. The same holds on closed positive subintervals of the indicated heat range. The original six material positions are still retained for every such motion. Thus a sequence losing control of material oscillation can be regularized at any one prescribed positive spectral cost while retaining the actual physical surfaces and the original comparison metric. The estimate is not uniform as this cost tends to zero.

## Smooth the auxiliary charts, preserving the central identity

For an individual input let $\epsilon<.000764$ be a strict intermediate number above its true error. Approximate the whole path in $C_t C^2_x$ by smooth maps $X_t$, smooth also in $t$, equivariant under all the actions. This follows by extension at the endpoints, finite-chart smoothing and averaging over the finite action including time reversal. These material actions are smooth on the sphere, including in the Cartesian polar charts. Write $\bar g=X_{1/2}^*e$ and $N_t=X_t(M)$. The approximants are embeddings and, with sufficient accuracy, have all reaches at least $.297$. To check the uniform tube claim, away from the diagonal use the strict two-point normal inequality for any smaller radius and compactness, and near the diagonal use uniform $C^2$ convergence, the immersion lower bound and the strict focal margin for that smaller radius. In particular $|K_{\bar g}|$ and $|K_{N_t}|$ are bounded by $.297^{-2}$. This uses a real middle immersion; a spectral comparison alone would not justify the bound on the curvature of the reference. Also $\bar g$ is arbitrarily close to $g$ in $C^1$. The spectral error of the auxiliary path with respect to $\bar g$ is below $\epsilon$.

Apply the [two-sided heat flow](./R940-a-two-sided-parabolic-relabeling-of-thick-spheres-with-error-loss-linear-in-heat-time.md) to the initial diffeomorphism $X_t:(M,\bar g)\to N_t$ with $e_0=\epsilon$ and $C=69>6/.297^2$. The [uniform lifespan theorem](./R940-positive-heat-time-compactness-and-uniform-lifespan-for-both-sides-of-the-real-metric.md) gives smooth maps
$$
           Z_{t,s}= X_t\circ\varphi_{t,s}
$$
through the full stipulated interval, with the corresponding spectral bounds against $\bar g$. The same theorem gives the uniform positive-time derivative estimate since the auxiliary source metrics stay in a small fixed $C^1$ neighborhood of $g$.

Here the dependence on the physical time $t$ is continuous in every needed spatial norm. To verify it, pull the target metric back by $X_t$, giving a smooth family of equations for the maps $\varphi$ on one manifold with identity initial data. Around any given solution on the compact heat interval write nearby maps using the exponential chart along it. The bundle along the interval is identified with a fixed spatial bundle by parallel transport. The map taking a section to the parabolic equation residual and initial value in parabolic Hölder spaces has differential in the unknown equal to a linear strictly parabolic system with the initial trace. It is an isomorphism from $C^{2+\alpha,1+\alpha/2}$ to the residual $C^{\alpha,\alpha/2}$ and initial $C^{2+\alpha}$ spaces by Hong Huang, [The Cauchy problem for fully nonlinear parabolic systems on manifolds](https://arxiv.org/abs/1506.05030) (2015), Theorems 2.3 and 2.4. Smoothness of the coefficients on the compact solution and smooth dependence on $t$ give a continuously differentiable residual map. The implicit function theorem and uniqueness give the claimed continuity, with higher spatial orders also following by differentiation. Only continuity in $C^2$ is required here.

The equation commutes with source isometries and target isometries. Hence it preserves the three mirror actions and the combined time and quarter exchange by uniqueness. The initial middle map is an isometry for the auxiliary metric, so it is stationary. Each axis mark is one of two isolated common fixed points of a pair of material mirrors. The corresponding $\varphi_{t,s}$ commutes with those mirrors and starts at the identity, hence fixes each of the two points individually.

## Transfer the diffeomorphisms back to the original images

Use these very same material diffeomorphisms on $F_t$. Choose the auxiliary approximation so close that for a small $\delta>0$
$$
 (1-\delta)X_t^*e\le F_t^*e\le(1+\delta)X_t^*e,\qquad
                  (1-\delta)g\le\bar g\le(1+\delta)g .
$$
Thus the true pulled-back bounds are given by $(1\pm\delta)^2(1\pm(\epsilon+69s))$ times $g$. Taking $\delta$ sufficiently small relative to $.000764-\epsilon$ proves (1). These tensor comparisons are before and after **the same** relabeling, so no derivatives of the heat solution are needed to estimate this loss.

We check carefully that the derivative bound also transfers uniformly, even if the material second derivatives of different input motions are very large. For each input separately, require in addition
$$
        \| (F_t-X_t)\circ X_t^{-1}\|_{C^2(N_t)}\le1                    \tag{2}
$$
in the intrinsic covariant norm with values in the ambient vector space, for all $t$. This is possible by arbitrarily close approximation: the metric coefficients of $X_t^*e$, their first derivatives and their inverses stay bounded for the individual compact input family. The Christoffel formula applied to $F_t-X_t$ proves (2). No uniform approximation rate over inputs is needed.

Let $A_t$ denote the map in (2). Extend its first derivative on $N_t$ to a matrix on ambient vectors by first projecting onto the tangent plane. This matrix has norm at most one and covariant differentiation along any target curve, in ambient coordinates, has norm bounded by a common constant times speed. Indeed differentiate tangent projection and use (2) and the shape operator bound $1/.297$. The matrix at $Z_{t,s}(x)$ is consequently Lipschitz in material $x$ with common constant, since material curves map by $Z$ to curves of uniformly bounded length ratio. Now
$$
       dY_{t,s}=(I+dA_t(Z_{t,s}))\,dZ_{t,s}
$$
gives the common positive-time Hölder bound directly. Exact image preservation follows from using $F_t$ itself. The given time-dependent marked lower bound uses just the opposite axial pair and the unmarked test uses only volumes and initial tube data. All these tests carry over unchanged to the relabeled original path. No gain in the error of the original positions is claimed.
