# Weighted inner support works with saddle poles

**Proved.** A positive vertical weight in the [cylindrical test](./R940-a-cylindrical-radial-test-for-the-full-normal-tube-without-horizontal-convexity-or-a-bound-on-K-over-c.md) gives a different tube criterion. It allows more than two height critical points and does not require designated poles to be extrema. This distinction matters for the [free signed polar jet](../notes/R940-the-nine-mode-compatible-pole-and-the-actual-period-eight-free-angle-continuation.md#one-free-signed-gaussian-curvature-for-the-physical-and-common-polar-jets) when the actual pole is a saddle.

Let $X$ be an oriented $C^2$ immersion of a connected compact closed surface into three-space with normal $N$. Assume $|\kappa_i|\le1/R$ everywhere. Suppose there is a point $b$ and a real symmetric positive definite matrix $A$ with
$$
              N^T A(X-b-RN)\ge0
$$
everywhere. Then $X$ is an embedding with reach at least $R$.

For each $-R<s<R$, $X_s=X+sN$ is immersed with normal $N$ and $N^T A(X_s-b)>0$. In particular it misses $b$. Every trajectory $b+e^{uA}v$, $|v|=1$, runs from $b$ to infinity with strictly increasing distance, since the derivative of squared distance is twice the positive quadratic form of the displacement. Every point different from $b$ has a unique such representation: solve for the intersection of the reverse flow with the unit sphere, using the positive eigenvalues. The intersection depends smoothly on the point by the same derivative. The projection onto $v$ has kernel the line along $A(X_s-b)$ at the offset, transverse by strict positivity. Hence each projected offset is a local diffeomorphism onto the two-sphere. It is a covering by compactness and is bijective by connectedness and simple connectivity of the sphere.

At fixed $v$ the inverse depends $C^1$ on $s$. Write $u=u(s,v)$ for the parameter of its image point. Differentiation in $s$ and dotting with the moving normal give
$$
            u_s\,N^T A(X_s-b)=1
$$
because the contribution from the moving foot is tangent. Hence $u$ is strictly increasing. All offsets together are injective, and the nearest-point argument for the cylindrical criterion applies without change.

For $b=0$ and $A=\operatorname{diag}(1,1,\beta)$ define
$$
 a=X_h\cdot N_h-R|N_h|^2,\qquad d=X_3N_3-RN_3^2.
$$
The exact feasibility condition is $a\ge0$ on $d=0$ and the interval
$$
    (0,\infty)\cap
    [\sup_{d>0}(-a/d),\,\inf_{d<0}(-a/d)]
$$
nonempty, with the usual infinite endpoints for empty constraints. The weight can vary independently between instantaneous surfaces. At a pole on the axis of height $H>R$ with upward normal the margin is $\beta(H-R)>0$ even when the two principal curvatures have opposite signs. In using sampled data the interval is only a necessary test for this particular certificate. A verified positive margin for one weight and a verified focal bound on every point and clock suffice for the full tube.
