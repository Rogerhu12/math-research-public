# R2238. Two interacting asymptotic waves with a pointwise Gram identity

**Theorem.** On a regular smooth saddle patch use asymptotic coordinates $(u,v)$ so the second form has matrix $B=\left(\begin{smallmatrix}0&b\\ b&0\end{smallmatrix}\right)$ with $b\ne0$. For two smooth compactly supported amplitudes $A,D$ satisfying
$$
 \sqrt2(|A|+|D|)<2|b|,
$$
there are explicit physical perturbations $P_h$ with the following uniform expansions as $h\downarrow0$:
$$
 G(P_h)=G(P)+h^2(A^2\,du^2+D^2\,dv^2)+O(h^3),\qquad
 B(P_h)=B+D^2_{\rm fast}W+O(h).
$$
Both waves use the same period $2\pi h$. They may overlap on the entire support. Position costs $O(h^2)$ and first derivatives $O(h)$. The leading change of second form has operator norm in the coordinate plane at most
$$
 \ell+\frac{\ell^2}{2|b|-\ell},\qquad \ell=\sqrt2(|A|+|D|).
$$
Divide by the least coordinate Gram eigenvalue for the intrinsic form bound. Smooth time dependence on a compact family of regular patches with strict margins gives a continuous spatial-$C^2$ perturbation at each fixed $h$. If the amplitudes vanish at zero time the physical initial metric is unchanged.

### Exact periodic cell

Freeze the slow parameters and put $F(\xi)=\sqrt2 A\sin\xi$, $H(\eta)=\sqrt2 D\sin\eta$. Write $p=F'$, $q=H'$, $L=p+q$. Define the fast variables by
$$
 U=\xi+L/(2b),\qquad V=\eta+L/(2b).
$$
This is a smooth equivariant diffeomorphism of the covering plane. The difference $\xi-\eta$ is known, and the equation on each diagonal line has positive derivative $1+(p'+q')/(2b)$ and bounded displacement. All functions below are pulled back by its inverse. Define
$$
 W=-F-H-\frac{L^2+A^2+D^2}{4b}.
$$
Then $dW=-p\,dU-q\,dV$, and the derivative of the inverse gives
$$
 D^2_{\rm fast}W=-\operatorname{diag}(p',q')
  +\frac{(p',q')^T(p',q')}{2b+p'+q'}.
$$
This proves the claimed matrix bound and also gives $\det(B+D^2_{\rm fast}W)=-b^2$ by direct substitution.

Take periodic primitives $I_F'=(A^2-p^2)/2$ and $I_H'=(D^2-q^2)/2$, and $J_F'=F,\ J_H'=H$, each with zero mean in its own argument. Define the two covariant components
$$
 Z_1=I_F-I_H-2bJ_H+\frac{A^2-D^2}{4b}L-HL-\frac{L^3}{12b},
$$
$$
 Z_2=I_H-I_F-2bJ_F+\frac{D^2-A^2}{4b}L-FL-\frac{L^3}{12b}.
$$
For example substituting $d\xi=dU-dL/(2b)$, $d\eta=dV-dL/(2b)$ gives
$$
 dZ_1=\tfrac12(A^2-p^2)\,dU+
 (-D^2/2-2bH-q^2/2-pq)\,dV .
$$
Interchanging the two arguments gives $dZ_2$. Thus the exact, pointwise cell identity is
$$
 D_{\rm fast} Z+(D_{\rm fast} Z)^T+d_{\rm fast}W\otimes d_{\rm fast}W-2WB
 =\operatorname{diag}(A^2,D^2).
$$
The mixed product of the two oscillating derivatives is canceled at every fast phase. No weak averaging step is involved.

### Position formula

Restore the slow dependence of $A,D,b$. With the chosen unit normal $n$, set $P^i=\sum_j G^{ij}P_j$ and
$$
 P_h=P+h^2 W n+h^3\sum_i Z_i P^i,\qquad
 (U,V)=(u/h,v/h).
$$
Outside the amplitude support every term of the correction vanishes. Differentiation gives a leading $h W_i^{\rm fast}n$ and next terms
$$
 h^2\big((\partial_i^{\rm slow} W)n+W n_i+
              \sum_j(\partial_i^{\rm fast} Z_j)P^j\big).
$$
Here $n_i\cdot P_j=-B_{ij}$. Taking dot products proves the first expansion by the exact identity. Two derivatives of the position have leading perturbation $W^{\rm fast}_{ij} n$ with the remaining terms uniformly $O(h)$. The normal changes by $O(h)$, proving the second expansion. All bounds follow from smoothness on the compact support times the phase torus and the positive inverse denominator.

This gives a way to use two nonnegative characteristic metric corrections at once. The leading curvature oscillation generally persists as $h$ shrinks. To use the formula on a fixed-input sphere one must choose an actual scale, cover the selected saddle portions in regular coordinates, control slow derivatives and verify the resulting curvature and metric on the whole movie. Taking the scale to zero also removes the prescribed metric gain. The theorem alone gives no refinement sequence on the required input.
