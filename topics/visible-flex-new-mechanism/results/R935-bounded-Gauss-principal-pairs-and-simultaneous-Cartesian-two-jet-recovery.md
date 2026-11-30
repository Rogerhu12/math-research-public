# A simultaneous Gauss equation and Cartesian two-jet step on the retimed wings

The open waist and clamped caps of the retimed R935 shell share the metric
$g=m(y)^2\,dy^2+D(y)^2\,dp^2$. Its descriptor is
$800ba02b033bfbff951208eb99f47e5c8c5e250292fad1b28f4d6ddecd1e89bb$.
A previous whole-shell computation changed the Cartesian bridge and the real noncircular waist seven times after its 37-step parent. On its independent grid the final three-Gram error was $0.9263344931525076$ and the largest absolute principal curvature times the required radius was $2.535674600910132$. The following step couples these two quantities through the fixed metric. It uses the previously constructed periodic cubic Cartesian basis and the published measurements of the closed body.

## The local data of an exact immersion

For a Cartesian map $Y$, write $T$ for the two rows $(Y_y/m,Y_p/D)$ and write $H$ for the three Cartesian vectors
$$
H_{11}={Y_{yy}-(m_y/m)Y_y\over m^2},\qquad
H_{12}={Y_{yp}-(D_y/D)Y_p\over mD},\qquad
H_{22}={Y_{pp}+(DD_y/m^2)Y_y\over D^2}.
$$
These are linear operators on $Y$ with coefficients belonging to the frozen material. Its intrinsic curvature is $K=-(D_{yy}m-D_y m_y)/(Dm^3)$. An exact immersion with reach at least $\tau$ therefore gives a positively oriented orthonormal triple $(e_1,e_2,n)$ and a symmetric matrix $S$ with
$$
T_i=e_i,\qquad H_{ij}=S_{ij}n,\qquad \det S=K,\qquad
-\tau^{-1}I\preceq S\preceq\tau^{-1}I .
$$
The identity for $H$ uses Gauss's formula for the Levi-Civita connection. The determinant follows from the Gauss equation, valid for a $C^2$ exact immersion of this material. Both conditions also hold by continuity at a junction at which the material Hessian and spatial two-jets have traces. The signed curvature window follows from both tangent balls. This argument uses exact isometry. The solver separately measures the three components of the actual metric of every finite proposal.

Fix a candidate bound $c>0$ on the absolute principal curvatures. For a fixed oriented orthonormal frame define $D_{ij}^{\rm obs}=\langle H_{ij},n\rangle$. The Frobenius nearest matrix $S$ to $D^{\rm obs}$ under $\det S=K$ and $-cI\preceq S\preceq cI$ can be taken in its eigenframe. Indeed, at fixed eigenvalues $a,b$ of $S$, minimizing the squared distance amounts to maximizing $\operatorname{tr}(SD^{\rm obs})$. In a principal basis the last expression interpolates between its two aligned values with weights $\cos^2\theta,\sin^2\theta$. This also covers repeated eigenvalues and both choices of normal provided its sign is used consistently.

Let $d_1,d_2$ be either assignment of the eigenvalues of $D^{\rm obs}$. For $0<|K|\le c^2$, put $S=\operatorname{diag}(x,K/x)$ in its chosen basis. Select the principal value of larger absolute magnitude for $x$ and allow both assignments. The domains are $[-c,-\sqrt{|K|}]$ and $[\sqrt{|K|},c]$. Compare their endpoints and all interior real roots in those domains of
$$
x^4-d_1 x^3+K d_2 x-K^2=0.
$$
Differentiating $(x-d_1)^2+(K/x-d_2)^2$ gives this polynomial after multiplication by $x^3/2$. For $K=0$ compare the two assignments $(\operatorname{clip}(d_1,-c,c),0)$, including the zero matrix. When $|K|>c^2$ no such pair exists for that chosen $c$. This last inequality in a floating-point sample is recorded as an unsuccessful local model. The finite implementation rescales the quartic by $c$. It reports the measured determinant residual and the largest returned principal magnitude.

There is a second explicit minimization. With $S$ fixed and with a length weight $\ell>0$, consider
$$
J(e,S)=\sum_i |T_i-e_i|^2+
  \ell^2\sum_{i,j}|H_{ij}-S_{ij}n|^2,\qquad n=e_1\times e_2 .
$$
Use the full symmetric sum, so the mixed Hessian has weight two. For fixed $S$, put
$C=(T_1,T_2,\ell^2\sum_{ij} S_{ij}H_{ij})$ as three rows. The rotation with rows $(e_1,e_2,n)$ must maximize $\langle R,C\rangle$. If $C=U\Sigma V^T$ is a singular value decomposition with decreasing singular values, an optimizer is $U\operatorname{diag}(1,1,\det(UV^T))V^T$. Orthogonal invariance reduces the assertion to maximizing the trace against diagonal nonnegative $\Sigma$ subject to the required determinant. When the determinant correction is negative, its least possible penalty is twice the smallest singular value: an orthogonal matrix of determinant $-1$ has an eigenvector of eigenvalue $-1$ and the symmetric matrix $I-\operatorname{Sym}Q$ is positive semidefinite with trace at least two. Equality is attained by reversing the least singular direction.

Start from the tangent polar factor and alternate these two minimizations. Each exact substep decreases or preserves the displayed local cost. There is no assumption of uniqueness of an eigenframe, of continuity of the pointwise selected curvature sheets, or of a joint global minimum. In particular the local normals and second forms by themselves do not construct a surface.

## Realizing one field on both entire halves

At the measured labels on two working grids freeze the selected $e_i,S_{ij}n$ and positive weights. Let $Z$ be one three-component periodic cubic tensor spline in the material coordinates with both radial traces through second order clamped to zero. At the end of its support extend $Z$ by zero. Solve the three sparse Cartesian least-squares problems for one coefficient array by minimizing
$$
\sum_j w_j\left[\sum_i |T_i(Y+Z)-e_i|^2+
 \ell^2\sum_{ik}|H_{ik}(Y+Z)-S_{ik}n|^2\right]
       +\lambda^2\|\operatorname{coeff} Z\|^2 .
$$
Every row, including $H_{12}$, differentiates the same periodic field. The linear operators use $g$ throughout. For an exact least-squares solution its fixed-frame cost including the regularizer cannot exceed that of $Z=0$. Multiplying the coefficients by one common factor in $[0,1]$ preserves this inequality by convexity. The finite linear solver separately prints its stopping records, trust factor and the actual before and after costs. Changing the weights, frames or diameter bound starts a new model.

This procedure accepts no independent tangents as Cartesian coordinates. For each finite fraction the upper wing is the actual map $Q_{-\beta}(Y+Z)(y,p+\beta)$. The lower wing uses the existing reflected registration; the true waist and the two static marked caps are unchanged. The vanishing boundary jets give the same physical joins, and periodicity includes the mixed derivative. Sampled immersion, the assembled $\chi=2$ mesh, repeated labelled positions, both orders and signs of normal-ball clearance, the initial full diameter, bidirectional whole-image comparisons and every component of the relative Gram tensor are read on the changed body. The full-phase moving–stationary normal-ball check on the actual finite samples and the prior witness labels use the same positions. The candidate curvature bound uses the current measured diameter as a proposal scale. Every trial uses its own initial diameter for the required reach and macroscopic separation. The fixed grip consists of the original two stationary disks.

The independent grid contributes no rows to the fit. A smaller jet cost, a successful finite merit comparison and a continuous all-time certificate are recorded separately. In particular, satisfying finitely many local Gauss equations supplies neither their global Codazzi compatibility nor the global ball inequalities; the actual shared Cartesian surface is remeasured for both.
