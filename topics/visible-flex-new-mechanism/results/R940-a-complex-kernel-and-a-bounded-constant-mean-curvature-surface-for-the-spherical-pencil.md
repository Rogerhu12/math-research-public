# A complex kernel and a bounded constant mean curvature surface for the spherical pencil

**Proved.** Consider the hypotheses of the [circular pencil calculation](R940-no-circular-pencil-of-second-forms-on-a-sphere-with-no-flat-points.md), now **allowing flat points**, where the whole second form may vanish. For
$$
            B(t)=A+P\cos t+Q\sin t
$$
on a smooth Riemannian sphere suppose Gauss and Codazzi hold for a time interval and one actual smooth immersion $X$ has second form $B(t_0)$. Rotate the time origin so $t_0=0$. Then on the open set of variation
$$
                 U=\{(P,Q)\ne(0,0)\}
$$
one has
$$
           A=0,\qquad B(0)=P,\qquad K=\det_g P=\det_g Q<0.         \tag{1}
$$
In particular the common real rank-one case cannot occur even at an isolated varying point or on a curve separating two open regions of full rank. All derivatives of the normal of $X$ of **first** order vanish at $\partial U$.

Moreover there is a smooth map $W:M\to\mathbb R^3$ with $dW=dX\circ JQ$, where $J$ is rotation through $\pi/2$ and endomorphism notation uses $g$. On each connected component of $U$, one choice of sign gives a constant mean curvature immersion
$$
                       Z=N\pm W                                   \tag{2}
$$
with unit normal $N$ equal to that of $X$. Both eigenvalues of $dN/dZ$ lie in $(0,1)$ and sum to one. Both $dZ$ and $dN$ vanish on the boundary of the component. This reduction leaves a possible singular continuation question there, without any rank-one varying strata inside.

## 1. Following a real kernel through complex kernels

We first give the relevant Codazzi fact on a complete oriented Riemannian surface. Let $T$ be a smooth complex symmetric Codazzi form with $\det_g T=0$. Suppose at a point $p$ it is nonzero and has a real kernel line. Then along the **entire geodesic** from $p$ in that direction, $T$ remains nonzero and has that geodesic tangent as its kernel.

Extend the metric, connection and $J$ complex linearly, using the bilinear metric. Near a nonzero point with real kernel, the complex kernel has a local unit section $V$. Indeed extend a generator smoothly using a nonzero minor and normalize by a local square root, which exists since the generator is nonisotropic at the point. Write $E=JV$ and $\lambda=T(E,E)\ne0$. The sign choice for $V$ at the initial point can be either of the two real unit vectors. On a whole open neighborhood the Codazzi equality
$$
                   (\nabla_V T)(E,V)=(\nabla_E T)(V,V)
$$
gives $\nabla_V V=0$, since its left side is $-\lambda\,g(E,\nabla_V V)$ and its right side is zero.

To see that a real integral curve exists, write $V=\cos\theta\,e_1+\sin\theta\,e_2$ in a smooth real oriented orthonormal frame with connection form $\omega$ given by $\nabla e_1=\omega e_2$. A smooth complex $\theta$ exists locally with real value at the initial point. Then
$$
                       V\theta+\omega(V)=0 .
$$
Writing $\theta=\alpha+i\beta$, the imaginary part gives
$$
              (\Re V)\beta=-(\Im V)\alpha-\omega(\Im V).
$$
The right side is a smooth multiple of $\sinh\beta$ since $\Im V=\sinh\beta(-\sin\alpha\,e_1+\cos\alpha\,e_2)$. Thus $\beta$ stays zero along the real flow of $\Re V$ starting at $p$. On that curve $V$ is the real unit tangent, and the curve is exactly the geodesic by $\nabla_V V=0$.

Put $k=g(\nabla_E V,E)$, possibly complex even on the real curve. We have $\nabla_V E=0$ and $\nabla_E V=kE$. The other Codazzi equality and the curvature commutator give
$$
         V\lambda=-k\lambda,\qquad Vk+k^2=-K.
$$
For the second identity compute $R(V,E)V$ using $[V,E]=-kE$ in the complex frame. Along the real geodesic the scalar Jacobi solution
$$
         j''+Kj=0,\qquad j(0)=1,\qquad j'(0)=k(p)
$$
therefore satisfies $\lambda j=\lambda(p)$, since locally $j'=kj$. This identity continues along the real kernel curve, with frames chosen to follow the geodesic tangent. At any finite possible stopping time $j$ stays bounded by its linear equation. Consequently $T$ cannot approach zero. Continuity gives the same real kernel at the endpoint and the local argument restarts. This proves the fact in both directions. It does not require the transverse derivative of $V$ along the curve to be real.

## 2. The varying set

Pointwise Gauss and Codazzi for the pencil give
$$
 \langle A,P\rangle_d=\langle A,Q\rangle_d
     =\langle P,Q\rangle_d=0,\qquad \det_g P=\det_g Q,\qquad
                     K=\det_g A+\det_g P ,
$$
with the polarization of the two-dimensional determinant. All three coefficients are Codazzi. Thus $T=P+iQ$ has zero complex determinant. At a point of variation the determinant polarization of signature $(1,2)$ gives precisely two alternatives as in the circular pencil calculation. The pair can span a negative definite plane for this polarization, or both tensors are multiples of the same real rank-one form.

In the latter case the kernel lemma gives a complete real unit geodesic in this same alternative. At every point along it the common kernel tangent $V$ also satisfies $A(V,V)=0$ by determinant orthogonality. Thus $B(0)(V,V)=0$ and its image under $X$ is a complete unit-speed straight line, impossible on a compact immersion. In the former case the orthogonal tensor $A$ is definite or zero. The exclusion of variation on a definite component in the [earlier proof](R940-no-circular-pencil-of-second-forms-on-a-sphere-with-no-flat-points.md) did not use the hypothesis excluding flat points. It used the projective differential equation for the inverse of $A$ to prevent an exit from that component, then the negative degree of the square of the canonical line on the sphere. Therefore only $A=0$ is possible, proving (1). On the boundary $A$ vanishes by continuity, and $P=Q=0$ by definition. Hence $dN=-dX\circ B(0)$ vanishes there.

## 3. The associated immersion

The vector-valued one-form $dX\circ JQ$ is closed. Its tangential exterior derivative vanishes by Codazzi for $Q$ and parallelism of $J$. Its normal exterior derivative in an oriented orthonormal frame is the antisymmetric part of $B(0)JQ$, which vanishes by $\langle B(0),Q\rangle_d=0$. Integrate on the simply connected sphere to obtain $W$. In particular $dW=0$ everywhere off $U$.

On a component of $U$, identify the common vector plane $N^\perp$ with the tangent plane by $dX$. As an endomorphism of this plane,
$$
            dW\,(dN)^{-1}=-JQ P^{-1} .
$$
It is symmetric, since multiplying by $P$ on both sides gives the symmetric tensor $-P J Q$. Its determinant is one by (1). Choose $\epsilon=\pm1$ constant on that component to make $D=\epsilon\,dW\,(dN)^{-1}$ positive definite. Then $dZ=(I+D)dN$ in (2) with that sign, so $Z$ is a regular immersion there. The eigenvalues of $D$ are $l$ and $1/l$ for some $l>0$. Thus
$$
          (dN)(dZ)^{-1}=(I+D)^{-1}
$$
has eigenvalues $1/(1+l)$ and $1/(1+1/l)$ with the claimed bounds and sum. The derivative at the boundary vanishes by the preceding section. In particular the area and integral of squared second form of $Z$ on its whole regular component are finite, because the map in (2) itself is defined smoothly on the original compact sphere.
