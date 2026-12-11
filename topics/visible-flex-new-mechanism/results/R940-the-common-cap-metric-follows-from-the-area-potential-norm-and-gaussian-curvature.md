# The common cap metric from the norm of an area potential and Gaussian curvature

**Proved.** Let an embedded $C^2$ cap be a topological disk with boundary $\Gamma$ and one specified regular pole $o$. Let $\Phi$ be $C^2$, equal to zero on $\Gamma$ and to $A$ only at $o$, with $0<\Phi<A$ and no critical points elsewhere in the cap. Suppose the boundary is a geodesic of length $2\pi C$.

Let $W$ be $C^3$ on $[0,A]$ and satisfy
$$
 W(0)=C^2,\quad W'(0)=0,\quad
 W>0\text{ on }[0,A),\quad W(A)=0,\quad W'(A)=-2.
$$
Assume the two scalar equations
$$
 |\nabla\Phi|^2=W(\Phi),\qquad
 K=-\frac12W''(\Phi).
$$
Assume also the regular pole normalization
$$
 \Phi=A-\frac12|q|^2+o(|q|^2)
$$
in orthonormal Cartesian tangent coordinates at $o$. Then marking $\Gamma$ by arclength and extending that marking along the gradient trajectories gives
$$
 g=\frac{d\Phi^2}{W(\Phi)}+W(\Phi)\,d\theta^2,\qquad
 \theta\in\mathbb R/(2\pi\mathbb Z).
$$
Consequently two such caps with the same $A,W,C$ carry the same entire metric after this specified material registration.

## Geodesic coordinates from the first scalar equation

Put
$$
 s(\Phi)=\int_0^\Phi\frac{dv}{\sqrt{W(v)}}.
$$
Away from the pole the vector field $e_1=\nabla s$ is $C^1$ and has unit length. Differentiating $|\nabla s|^2=1$ and using symmetry of the covariant Hessian gives $\nabla_{e_1}e_1=0$. Its flow is a unique $C^1$ flow. It starts normally from the true waist, since $\Phi$ is constant there.

Choose the direction of $\theta$ so that $e_2=N\times e_1$ agrees with the oriented waist tangent. Extend $\theta$ by the $e_1$ flow. On every compact subannulus the flow gives coordinates with
$$
 X_s=e_1,\qquad X_\theta=a(s,\theta)e_2,\qquad
 g=ds^2+a(s,\theta)^2d\theta^2.
$$
The variation equation of a $C^1$ flow gives the continuous derivative $a_s$. At the waist,
$$
 a(0,\theta)=C,\qquad a_s(0,\theta)=0.
$$
The second identity is exactly the geodesic boundary condition.

## The Jacobi equation at the stated regularity

The orthonormal ambient frame $(e_1,e_2,N)$ is $C^1$. Its connection one-form $\omega=\langle de_1,e_2\rangle$ satisfies
$$
 \omega_s=0,\qquad \omega_\theta=a_s.
$$
The moving-frame identity gives, in distributions,
$$
 d\omega=-K\,a\,ds\wedge d\theta.
$$
For completeness this follows by differentiating the inner product in distributions. The second derivatives cancel, and the surviving expression is $-\langle de_1\wedge de_2\rangle$. The normal components of $de_1,de_2$ have wedge product $K\,dA$ by the Gauss equation. This argument uses continuous first derivatives of the frame and the continuous Gaussian curvature of the $C^2$ immersion.

Thus $a_{ss}=-Ka$ in distributions. The right-hand side is continuous. For each fixed $\theta$ the identity is therefore the classical second-order equation. One may first obtain this for almost every $\theta$, then extend it to every $\theta$ using the continuous integral identity.

Let $b(s)=\sqrt{W(\Phi(s))}$. The norm equation gives
$$
 \Phi_s=b,\qquad b_s=\frac12W'(\Phi),\qquad
 b_{ss}=\frac12W''(\Phi)b=-K(s)b.
$$
It has the same initial data $b(0)=C$, $b_s(0)=0$. Uniqueness for this linear equation with continuous coefficients gives $a(s,\theta)=b(s)$.

## The whole disk and its pole

Each gradient trajectory crosses every level below $A$. On every compact interval of levels this follows from the nonvanishing gradient and compactness. The only endpoint at level $A$ is the specified pole. The angular period is inherited from the single waist circle. There is no angular covering factor because the gradient flow is a diffeomorphism between the level circles.

Writing $r=s(A)-s$, the conditions $W(A)=0$ and $W'(A)=-2$ give $b(r)=r+O(r^3)$. The tangent normalization of $\Phi$ identifies the regular disk end. The resulting metric isometry extends over its single pole as a distance isometry.

Its $C^2$ regularity follows in ordinary regular surface charts. A distance isometry of $C^1$ metrics is locally Lipschitz. The weak harmonic-coordinate equation for its coordinate functions has bounded right-hand side and $C^1$ uniformly elliptic principal coefficients. Interior $W^{2,p}$ regularity for every finite $p$ first yields $C^{1,\alpha}$. The isometry connection identity then expresses its second derivatives using the two continuous Christoffel symbols and its first derivatives, yielding $C^2$. This argument also applies across the filled pole.

For families with uniform regular pole data and continuous $C^2$ physical fields and potentials, the gradient-flow registrations depend continuously on time away from the pole. The same local estimates and connection identity extend the dependence in $C^2$ through the pole. Reflection across the common geodesic waist therefore gives the full closed-surface material metric.

## Consequence for the actual solve

The earlier [Hessian formulation](R940-a-shared-area-potential-gives-the-common-metric-and-a-direct-cartesian-hessian-solver-on-the-entire-cap.md) remains equivalent at an exact solution. The present formulation fits the norm and Gauss equations directly on the actual Cartesian two-jets. Its curvature derivative uses the adjugate of the second fundamental form, so zero Gaussian curvature introduces no matrix inversion.

The statement concerns exact equations. Finite norm and Gauss residuals require quantitative reconstruction of the material chart and its actual Gram tensor. They cannot alone be reported as a maximum relative metric-error bound.
