# One tensor heat flow for the lower area and the upper speed, including a planar equality case

**Proved.** Let $(M,g)$ be a fixed smooth closed Riemannian two-sphere, $Y:M\to\mathbb R^3$ a smooth embedding of reach at least $R>0$, and $S$ its image with its surface metric. Write $\lambda\ge\mu>0$ for singular values, $J=\lambda\mu$ for relative area. Suppose
$$
                    \sup\lambda^2\le 1.00032,\qquad \inf J\ge1.
$$
There is a flow $U:M\to S$ of smooth diffeomorphisms onto that same image, starting at $Y$, with
$$
 \sup\lambda_s^2\le\sup\lambda_0^2+Cs,\quad
 \inf J_s\ge\inf J_0-Cs,\quad
 \|U_s-Y\|_\infty\le C\sqrt s                              \tag{1}
$$
for $0\le s\le s_0$. The constants depend only on $g,R$. The flow is continuous in smooth families, respects isometries and has the uniform positive-time gradient estimates and planar blow-up compactness stated below. In particular the first two estimates use no bound on derivatives of curvature.

## Equation

Let $P=g^{-1}U^*g_S$ and
$$
             A=(I+P/J)^{-1},\qquad
             \partial_s U=2 A^{ij}\nabla_i\partial_j U,               \tag{2}
$$
raising the second index by $g$. The Hessian is covariant for the domain and target metrics. For $J=1$ this coefficient is the inverse graph metric, with the time factor two displayed in (2). For background on the area-preserving graph problem see Mu-Tao Wang, [Deforming Area Preserving Diffeomorphism of Surfaces by Mean Curvature Flow](https://arxiv.org/abs/math/0110020), 2001. Here the factor $1/J$ inside the coefficient is important away from the unit level. We verify the two barriers directly for general bounded curvature, including unequal and varying Gaussian curvatures.

Work on the open jets with singular values between $.9$ and $1.1$. There the coefficient is smooth and uniformly positive. For each individual smooth target, short-time existence and uniqueness follow from the quasilinear parabolic map theorem, Anthony Carapetis, [Geometric Flows of Diffeomorphisms](https://a.carapetis.com/math-files/thesis.pdf), 2017, Proposition 6.1.5. One can equally work with the fixed underlying target manifold and metric $Y^*e$.

## The two cancellations

At one point choose orthonormal normal coordinates and singular frames making the derivative $\operatorname{diag}(\lambda,\mu)$. Use oriented frames so the positive Jacobian is the determinant. Write
$$
 \nabla dU^1=\begin{pmatrix}p&q\\q&r\end{pmatrix},
 \qquad
 \nabla dU^2=\begin{pmatrix}d&e\\e&f\end{pmatrix},\qquad
 w=\lambda+\mu .
$$
Write $A_{11}=a$, $A_{22}=b$, $A_{12}=c$ in these coordinates. At the point,
$$
 a=\mu/w,\quad b=\lambda/w,\quad c=0.
$$
For a matrix increment $V$ in $dU$ (target index first), direct differentiation of (2) gives
$$
 da(V)=(\lambda V_{22}-\mu V_{11})/w^2,\quad db(V)=-da(V),
 \quad dc(V)=-(\lambda V_{12}+\mu V_{21})/w^2 .
$$
These hold also when the speeds coincide. Use $a_i,c_i$ for the derivatives in the two coordinate directions. For scalars put $\mathcal L=\tfrac12\partial_s-A^{ij}\nabla_{ij}$. Differentiating (2) once and commuting the second derivatives of $dU$ gives
$$
 \begin{aligned}
 \mathcal L J={}&
 \mu\big[a_1(p-r)+2c_1q\big]
 +\lambda\big[a_2(d-f)+2c_2e\big]\\
 &-2a(pe-qd)-2b(qf-re)+O_{g,R}(1).
 \end{aligned}                                                       \tag{3}
$$
The two determinants on the second line are the second differential of the determinant applied in directions $1,2$. All commutators involve a domain or target curvature with bounded powers of $dU$, and $|K_S|\le R^{-2}$. At $\nabla J=0$ one has $e=-\mu p/\lambda$ and $f=-\mu q/\lambda$. Substitution makes the first line
$$
      -\frac{2\mu^2}{\lambda w}p^2-\frac{2\mu}{w}q^2
                +\frac{2\mu}{w}pr-\frac{2\mu}{w}qd .
$$
This cancels the two determinants exactly. It yields the lower barrier in (1).

For a simple largest singular value, a stationary point of $\lambda$ has $p=q=0$. The second differential in direction $V$ is
$$
 \frac{\lambda(V_{12}^2+V_{21}^2)+2\mu V_{12}V_{21}}{\lambda^2-\mu^2},
$$
by the eigenvalue formula for $(dU)^\top dU$. The coefficient derivative contributes $b_1r=-\lambda er/w^2$. Consequently
$$
 \mathcal L\lambda=
 -\frac{a\lambda d^2+
        b\lambda\big(r^2+e^2+(1+\mu/\lambda)re\big)}
       {\lambda^2-\mu^2}
       +O_{g,R}(1).                                                   \tag{4}
$$
The quadratic form in parentheses is positive definite since $\mu<\lambda$. At a coincident-speed upper contact all directions attain the bound. Differentiating the pullback in each direction gives $\nabla(U^*g_S)=0$ there. Invertibility and symmetry of the Hessian then give $\nabla dU=0$ by the connection formula. Use the squared length in any fixed unit direction extended by radial parallel translation. At the point its first covariant derivative and symmetric second covariant derivative as a vector field vanish. Only the bounded commutators remain. This proves the other speed barrier. In both arguments take initially strict barriers with sufficiently large $C$ and remove the initial excess. Since $\mu=J/\lambda$, the barriers prevent exit from the indicated open jets in sufficiently short uniform time. Degree then gives a global diffeomorphism.

## Uniform regularization

Decrease the uniform time so $\lambda^2\le1.00033$, $J\ge .99999$. The operator $2A$ has eigenvalues $1\pm(\lambda-\mu)/(\lambda+\mu)$. In orthonormal coordinates its Frobenius distance to the identity is therefore at most
$$
           \sqrt{2}\frac{\lambda^2-J}{\lambda^2+J}<.00025 .
$$
In ambient coordinates the added normal term in (2) is bounded by the focal bound. Thus fixed small domain charts give
$$
        |(\partial_s-\Delta)U|\le .0005|D^2U|+C_{g,R}
$$
for the Euclidean Laplacian, exactly the hypothesis (5) of the [uniform material heat estimate](./R940-a-uniform-short-time-material-heat-flow-for-all-the-nearly-isometric-thick-spheres.md#a-small-coefficient-estimate-independent-of-the-higher-target-geometry). The same scalar maximum principle applied componentwise relative to the initial map mollified on scale $\sqrt s$ gives the displacement bound in (1). The quoted estimate uses only this small coefficient inequality, the uniform gradient and displacement estimates, and the ordinary constant heat equation. It gives $\|D^2U\|_{L^2(Q_r)}\le Cr$ on interior backward cylinders with twice the radius available, and a parabolic Hölder estimate of exponent $1/10$ on gradients on positive-time scales $\sqrt s$. In continuing each individual smooth solution the principal part is a scalar uniformly parabolic operator on every target component with Hölder coefficients. The same interior Schauder continuation, uniqueness and smooth-family dependence as in that proof apply. This completes the uniform assertion.

## The planar equality case

At scales $h_j\downarrow0$ with the two initial bounds, rescale domain distance and image distance by $h_j^{-1}$ and time by $h_j^{-2}$. Center at arbitrary material feet and their original images. On a fixed positive rescaled time interval the [planar compactness argument](./R940-every-chosen-scale-has-saturated-parallel-line-profiles-in-the-position-limit-set.md#proof) gives, after a subsequence, locally uniform convergence through time zero and locally uniform spatial gradient convergence away from time zero. Indeed the target normal term is multiplied by $h_j$, the bound on the rescaled Hessian permits weak passage on compact positive-time cylinders, and the tensor coefficients converge locally uniformly there. The limiting image lies in a plane by the common chord estimate. Equation (2) holds in the plane with the same matrix formula. Interior regularity, including on a final time slice from below, follows from scalar linear parabolic estimates with Hölder coefficients and then differentiation.

Suppose the planar limit on $\mathbb R^2\times(0,T]$ has
$$
           J\ge1,\quad\lambda\le u,\quad u>1 .
$$
If $J=1$ and $\lambda=u$ occur somewhere at time $T$, possibly **at different points**, the solution is affine in space and constant in time, with singular values $u,1/u$ throughout.

To see this, the non-curvature expression in (3) vanishes whenever $\nabla J=0$. In fixed coordinates it is a quadratic polynomial in the Hessian with smooth coefficients in the invertible gradient. The linear map from the Hessian to $\nabla J$ is onto, with a smooth local right inverse, as is explicit in the two formulas for $e,f$. Subtracting the polynomial on its kernel expresses the right side of (3) as a locally bounded drift times $\nabla J$. This works through equal singular values using fixed coordinates and the determinant. The strong parabolic minimum principle gives $J=1$ throughout.

Near any $\lambda=u$ contact the eigenvalue is now simple. The formula for $\mathcal L\lambda$ away from stationary points differs from the displayed quadratic expression in (4) by a locally bounded drift times $\nabla\lambda$, by the same subtraction with $p,q$. There is no curvature term. Thus the strong maximum principle gives $\lambda=u$ locally backwards, including an open spatial neighborhood on the contact slice. The times up to $T$ and the entire plane are reached by continuation. The set on each slice attaining $u$ is closed and open if nonempty, and a first positive lower endpoint of the resulting interval of full slices could be extended backwards. Hence both speeds are constant throughout. In (4) this forces $d=r=e=0$. The derivative constraints on $\lambda,J$ give the other three Hessian entries zero. Equation (2) gives zero time derivative, proving the claim.
