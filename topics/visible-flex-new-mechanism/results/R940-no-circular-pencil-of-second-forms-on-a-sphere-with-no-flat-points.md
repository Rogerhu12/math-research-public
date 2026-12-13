# No circular pencil of second forms on a sphere with no flat points

**Proved.** Fix a smooth Riemannian two-sphere $(M,g)$ with a smooth isometric immersion $X$ in Euclidean three-space whose second form vanishes nowhere as a tensor. This condition allows parabolic points and follows in particular if zero is a regular value of $K$. Suppose that
$$
               B(t)=A+P\cos t+Q\sin t
$$
is a pencil of smooth real symmetric two-tensors satisfying Gauss and Codazzi for $g$ on any open time interval, with $B(t_0)$ the oriented second form of $X$. Then $P=Q=0$. Only one actual immersion is needed.

All three tensors are Codazzi, and with the polarization $\langle\cdot,\cdot\rangle_d$ of $\det_g$,
$$
 \langle A,P\rangle_d=\langle A,Q\rangle_d
 =\langle P,Q\rangle_d=0,\qquad
     \det_g P=\det_g Q,\qquad K=\det_g A+\det_g P.                      \tag{1}
$$
This scalar product on symmetric two-tensors has signature $(1,2)$. At points of nonzero variation either $P,Q$ span a negative definite plane or they are multiples of the same real rank-one form. In the first case $A$ is definite or zero. In the second, $A$ vanishes on the square of the common kernel direction, so $K\le0$.

## A varying definite component cannot end

Work on a connected component where $A$ is definite, reversing the sign of $A$ on this component for the argument if necessary. By (1), $P,Q$ are trace-free with respect to the positive metric $A$. If either is nontrivial, $P$ is nontrivial by the determinant equality. In oriented conformal coordinates $z$ for $A$ the complex coefficient $p=P_{zz}$ obeys
$$
                      \partial_{\bar z}p=a p+b\bar p
$$
for smooth coefficients, by writing the Codazzi equation with the original connection of $g$, using $P_{z\bar z}=0$. Thus it has isolated zeros, all of positive local winding. Indeed locally put $c=a+b\bar p/p$ off the zeros and zero on them. Solve $\partial_{\bar z}h=c$ on a smaller disk by convolution of the cutoff right side with $1/(\pi z)$. This gives continuous $h$ with local square-integrable first derivatives, by the integrable kernel, translation continuity in local $L^1$ of that kernel, and the modulus-one Fourier multiplier for its other derivative. Then $e^{-h}p$ is distributionally holomorphic and hence holomorphic. The alternative of open vanishing propagates by the same local representation.

In such coordinates off the zeros, (1) makes $P+iQ$ or $P-iQ$ a nonzero multiple of $dz^2$ on a neighborhood. Apply Codazzi to this complex form at indices $(z,\bar z,\bar z)$. This gives $\Gamma^z_{\bar z\bar z}(g)=0$, and likewise the conjugate condition. Thus $\nabla^g A$ is a symmetric cubic by Codazzi with both pure terms zero. Equivalently, with $D=\det_g A$,
$$
       \nabla_k A_{ij}=\theta_k A_{ij}+\theta_i A_{jk}+\theta_j A_{ki},
       \qquad \theta=\tfrac14 d\log D .
$$
Indeed the two mixed components determine the one-form in this expression and taking the $A$ trace gives its stated value. By continuity it holds at the isolated zeros as well.

Let $L^{ij}=D^{1/4}(A^{-1})^{ij}$. Differentiating gives
$$
                   \nabla_k L^{ij}=\delta_k^i u^j+\delta_k^j u^i ,
                   \qquad u^j=-L^{ji}\theta_i .                        \tag{2}
$$
These equations bound $L$ along any finite unit-speed segment in the component starting at a fixed point. For detail, commute derivatives $p,k$ in (2) and contract $i=k$ to get
$$
            2\nabla_p u^j-\delta_p^j\nabla_i u^i=\mathcal R_p{}^j(L),
$$
where the right side is the corresponding contraction of the curvature commutator on $L$. Put $v=\nabla_i u^i/2$. In $\nabla_p u^j=\delta_p^j v+\mathcal R_p{}^j(L)/2$ commute derivatives again, now contracting $j=p$. The derivative of the scalar contributes $(2-1)\nabla v$ and the other terms are linear in $u,L$ by (2), with coefficients from curvature and its first derivative. We have a closed linear system for $(L,u,v)$ with bounded coefficients in parallel frames. Gronwall gives the claimed bound. No lower bound for $D$ has been used in this system.

But $\det_g L=D^{-1/2}$, computing the contravariant determinant in a $g$-orthonormal frame. At a first exit from the definite component $D$ would tend to zero, contradicting the bound. If the component were proper we could join an interior point to the complement by a minimizing geodesic and use its first exit.

On the entire sphere the varying definite alternative is impossible. The coefficients $P_{zz}$ define a smooth section of the complex square of the canonical bundle of the metric $A$. Its degree is $-4$ since the oriented tangent bundle has Euler number two and taking the dual and then the square multiplies the degree by $-2$. The sum of local windings would therefore be $-4$, inconsistent with the positive windings or with a nowhere vanishing section. This proves that variation vanishes on every definite component.

## A maximum on the remaining support

Let $S$ be the closure of the set of nonzero variation. We have $K\le0$ there by (1) and the preceding argument. If nonempty, take a maximum of $|X|^2$ on $S$. An interior maximum would force definite second form by the ordinary Hessian test, contradicting $K\le0$. At the boundary maximum $p$ we have $P(p)=Q(p)=0$, hence $A(p)=B(t_0)(p)\ne0$ by hypothesis.

Take a metric ball of radius $2r$ about $p$ on which $A$ is nonzero. Wherever the pencil varies in this ball it must now be of the common rank-one type, with unit kernel direction $v$ satisfying $A(v,v)=0$. At each varying point within distance $r$ of $p$, take one of $P,Q$ nonzero there. Its kernel geodesic stays in its nonzero set for arclength $r$ in both directions within the larger ball. Indeed as in the [complete kernel calculation](./R940-curvature-coefficients-stay-bounded-in-every-fixed-finite-dimensional-space-on-a-closed-surface.md), the product of its sole nonzero eigenvalue and the transverse Jacobi scalar is constant. The Jacobi scalar is bounded for finite lengths, so the eigenvalue cannot tend to zero. Throughout these segments $B(t_0)(v,v)=0$ and the image under $X$ is a unit-speed straight line.

Approach $p$ by such points and take a converging subsequence of directions. Geodesic continuity and closedness of $S$ give a straight segment in $X(S)$ of positive length with midpoint $X(p)$. Squared distance cannot be maximal there. This proves $S$ empty.

The no-flat-point condition acted only at the boundary maximum. The proof does not rule out support terminating where the full second form vanishes.
