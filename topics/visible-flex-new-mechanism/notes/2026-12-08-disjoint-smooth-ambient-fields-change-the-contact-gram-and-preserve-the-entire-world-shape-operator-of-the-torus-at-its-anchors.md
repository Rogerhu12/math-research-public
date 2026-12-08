# Changing the Gram tensor at true moving contacts while preserving their position, normal and world shape operator

Fix a true regular point $p$ of an oriented physical surface. Write $n$ for its unit normal and $S$ for the matrix of the signed second fundamental form in an orthonormal world tangent frame. Extend tangent matrices to zero on the normal line. Choose a symmetric tangent increment $E$, $A=I+E$ with positive determinant, and a normal increment $\beta$. Define
$$
Q=A^TSA-(1+\beta)S,\qquad
V(p+w)=\chi(|w|^2/R^2)\left(Ew+\beta n(n\cdot w)+\tfrac12n\,w^TQw\right),
\quad \chi(s)=(1-s)_+^5.
$$

The map $\Phi=I+V$ fixes $p$. Its derivative sends the tangent plane to itself via $A$ and sends $n$ to $(1+\beta)n$. The unit normal at $p$ is therefore unchanged. For physical tangent vectors $v,w$, the new second form evaluated on $Av,Aw$ is $(1+\beta)v^TSw+v^TQw=(Av)^TS(Aw)$. Both principal curvatures and their actual world eigenspaces are preserved at the center. The material Gram on the same two tangent vectors becomes $v^TA^TAw$. If a finite set of centers has disjoint supports, every center, normal and rolling-ball center at those feet stays fixed. The shell between the centers still contributes to the global reach test.

Put $a=\max(\|E\|,|\beta|)$ and $b=\|Q\|$. The whole support satisfies $\|DV\|\le5a/4+Rb$ and $\|D^2V\|\le14.2a/R+10.2b$. For the first estimate, the multiplier of $a$ at $s\in[0,1]$ is $(1-s)^4(1+9s)\le2(8/9)^4<5/4$. The multiplier of $Rb$ is $\sqrt{s}(1-s)^4(1+4s)\le1$. For the Hessian, $\|\nabla\chi\|\le2.1/R$ and $\|D^2\chi\|\le10/R^2$. Substitution in the product rule gives the claimed constants. With disjoint supports, take the maximum over centers. A strict Lipschitz bound below one gives a global ambient diffeomorphism.

At moving distinct centers choose $R_i=(R_*^{-k}+\sum_{j\ne i}(\zeta|p_i-p_j|)^{-k})^{-1/k}$ with $0<\zeta<1/2$. Pairwise disjointness then holds for every time. A convenient coefficient normalization divides each tangent and normal increment by $1+R_i\sqrt{1+\|S_i\|_F^2}$. If their unscaled bounds are $e,b_0$, the full ambient Lipschitz constant is at most $1.25\max(e,b_0)+2e+e^2+b_0$ without an a priori upper bound on the center curvature. The support remains $C^4$ in space and varies continuously with the actual material frames.

This is a physical basis for the full metric search. It provides exact finite control at its centers. The rolling inequalities on the entire surrounding shells and the whole material metric still require evaluation. The accompanying source computes the nonlinear six jets and their exact control derivative, including the quadratic dependence of $Q$ on $E$.

The physical continuation restores the complete previous world and material layers, selects actual spectral extrema and signed dual loads, and prices the resulting shell. It couples all four strain controls at each moving center to the free common tensor, full signed focal matrices, both kinds of rolling-ball tests, the moving initial diameter, both periods, area, and positive Fejér density. The nonlinear line search compares actual six jets and searches new time/material extrema. This driver awaits the preceding joint field and its saved dual rows.

For a desired center tensor $H$ and the actual material tangent coefficient matrix $J$, one can choose $A=R_\omega(J^{-1}HJ^{-T})^{1/2}$ exactly. The left rotation preserves the resulting center Gram and adjusts the surrounding world field. The driver searches this angle and the normal increment to reduce the size of the compact correction, then reprices the entire shell. It also exposes the angle as a fifth independent control in each conic step. For the global Lipschitz bound it uses $\|A-I\|\le\|E\|+|\omega|$. The numerical fit of the center tensor and the continuous orientation estimate are reported separately from the measured full surface metric.
