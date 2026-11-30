# Two noncommuting tangent rotations and a single Cartesian position field at each time

Let $X$ be the fixed $C^2$ immersed material sphere, with $g=X^*e$. A proper frame rotation $R(s,p)$ defines the vector one-form $E_s=R(s,p)dX$. Its pointwise Gram tensor is $g$. Its obstruction to being a tangent map is the vector two-form
$$
 (dE_s)_{ij}=(\partial_iR)X_j-(\partial_jR)X_i .
$$
On the sphere, for a $C^1$ rotation field, $dE_s=0$ is sufficient to integrate a globally single-valued $C^2$ map, unique up to translation. For this equivalence the integral over each closed curve vanishes by simple connectivity. Immersion follows from the positive definite Gram tensor. Embeddedness, reach and material displacement are further conditions on the resulting positions.

## Proper relative frames from measured physical states

The construction uses the actual midpoint and endpoint of a previous continuous trajectory, with all three maps written in the same material chart. Let $Y$ be either measured state and $N_X,N_Y$ their compatible unit normals. The linear map on ambient vectors
$$
 M(z)=dY\big(g^{-1}(dX)^\mathsf{T}z\big)+N_Y(N_X\cdot z)
$$
sends the tangent vectors of $X$ to the corresponding tangent vectors of $Y$ and the normal to the normal. It is independent of the chosen material coordinates. It has positive determinant, since the two tangent bases and the chosen normals have matching orientation. The proper polar rotation $P=M(M^\mathsf{T}M)^{-1/2}$ is therefore defined over the entire regular surface. When $Y$ has exactly the original metric, $P\,dX=dY$.

Write $H=(M^\mathsf{T}M)^{1/2}$ and $\Omega=P^\mathsf{T}\partial_iP$. Differentiating $M=P H$ and taking the skew part gives
$$
 H\Omega+\Omega H=P^\mathsf{T}\partial_iM-(\partial_iM)^\mathsf{T}P .
$$
In an orthonormal eigenbasis of $H$ the entrywise divisor is $h_j+h_k>0$. Each $\partial_i M$ uses only the two full spatial jets of $X,Y$, including the derivatives of their normals and of $g^{-1}$. The solution gives $\partial_iP=P\Omega$ and works also at a repeated positive eigenvalue.

Let $P_m,P_e$ be the two actual rotations, with angle less than $\pi$ for both $P_m$ and $P_e P_m^\mathsf T$. Set $[w]=\log P_m$, $[z]=\log(P_eP_m^\mathsf T)$, where $[w]u=w\times u$. The fields and their material derivatives have a common unambiguous logarithm through a strict margin from $\pi$. Define
$$
 f_1(s)=3s-2s^2,\qquad f_2(s)=2s^2-s,\qquad
 R(s)=\exp\big(f_2(s)[z]\big)\exp\big(f_1(s)[w]\big).
$$
At $s=0,1/2,1$ this recovers $I,P_m,P_e$ respectively. Both angular rates vary on the interval. They need not commute or have constant magnitude in the material coordinates. Large spatial proposals can also vary $w,z$ by specified smooth material vector fields before this formula is evaluated. Only the unmodified, unit-scaled choice is asserted to recover the two measured proper frames.

## Integrating into one physical representation

At every $s$ the symmetric covariant derivative of $E_s$ is
$$
 H^R_{ij}=R\,\nabla_i\nabla_j X+
 \tfrac12\big((\partial_iR)X_j+(\partial_jR)X_i\big).
$$
When $E_s=dF_s$, this is the true Hessian of $F_s$. Its antisymmetric complement is the curl written above. Thus both targets use the spatial derivatives of the same rotation that provided the tangent data. They can be formed for $C^2$ physical anchors, without taking third derivatives of the anchors.

For an existing physical path $Y_s$ and globally defined $C^2$ spatial scalar fields $b_a$, seek one actual correction $V=\sum c_a b_a$ in each Cartesian component. A sample of the weighted quadratic objective is
$$
 \|dV-(E_s-dY_s)\|_g^2+
 \ell^2\|\operatorname{Hess}_g V-(H^R-\operatorname{Hess}_gY_s)\|_g^2
 +\varepsilon\|c\|^2 .
$$
Use positive quadrature at the chosen material points and $\varepsilon>0$ on the retained scalar coefficient space. The positive definite normal matrix is independent of time at fixed $g$, sampling and basis. Only its right hand side changes. Consequently one may evaluate $F_s=Y_s+\gamma V_s$ at any real time, including between stored observations. The coefficients are generally nonpolynomial in time, even when the two phase factors $f_1,f_2$ are polynomial. For a $C^2$ parent path the fitted coefficients depend $C^2$ on time, including at joins with flat endpoint clocks. If $Y_0=X$, the initial right hand side vanishes and $F_0=X$ exactly.

Write $L=dF_s-E_s$. On any domain with a bound $\|L\|_{g\to e}\le h$, pointwise expansion gives
$$
 \|F_s^*e-g\|_{g,\mathrm{op}}\le2h+h^2.
$$
A least-squares average does not give this uniform bound. Evaluating the true first and second spatial derivatives of the fitted Cartesian position supplies the metric, normal, principal curvatures, all ordered normal partners and both poses used for material alignment. The target frame itself is insufficient to assert any of those physical checks. The original stationary sphere, the most recent parent motion, and the physical time-dependent projection have separate coefficients.
