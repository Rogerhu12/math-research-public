# A sixth-degree potential determines the full two-component fifth work from the two reflection axes

On the compatible elliptic threefold material, the two signed axial fifth works determine the entire angular obstruction. In the normalization of the [three angular weights](R935-all-first-phases-of-the-threefold-fifth-order-compatibility-work.md), put $u=W_0$ and $v=W_{\pi/2}$, the **parallel** works in the two positively co-rotated frames. For unit first amplitude,
\[
 e^{-i\alpha}\mathcal W_5(e^{i\alpha})
 =\frac{u+v}{2}+\frac{u-v}{2}\cos(2\alpha)
     -i\frac{u-v}{6}\sin(2\alpha).
\]
In particular two strictly nonzero axial values exclude every first phase, even when the signs differ. This conclusion concerns the true common threefold first space, the fixed physical metric, and one equivariant gauge. It does not require a fourth-order solution at every first phase.

## The exact one-form and the physical first-bending stress

For a smooth oriented closed Euclidean immersion $F$ denote its metric by $g_F$, its second form by $b$, and let $H=\operatorname{tr}_{g_F} b$. Use the tensor density
\[
 C_F^{ij}=\sqrt{\det g_F}\left(H g_F^{ij}-g_F^{ia} b_{ab}g_F^{bj}\right).
\]
If the convention for $b$ is reversed, both $C$ and $H$ reverse. The smooth Schläfli formula in Euclidean space and the area variation give
\[
 d\left(2\int H\,dA_F\right)=\langle C_F,dg_F\rangle .
\]
Here brackets integrate a density paired with a covariant tensor on the material. See [Rivin and Schlenker, Theorem 1, equation (2)](https://arxiv.org/abs/math/0001176), or the [closed variation identity already used for finite material Gram paths](R938-total-mean-curvature-of-a-closed-near-isometric-motion-with-polynomial-material-gram-matrices.md). Fix $g=g_X$ and define the scalar
\[
 K(F)=2\int H\,dA_F-\langle C_F,g_F-g\rangle.
\]
Its exact differential is $dK=-\langle dC_F,g_F-g\rangle$. The closed identity also holds for a family smooth in its finite load parameters with values in spatial $C^2$. Smooth the spatial fields on the compact material in a finite atlas. Positions, the two spatial derivatives, and the load derivatives used in the identity converge uniformly. All immersions sufficiently close to the initial one retain a positive metric, so both integrated sides pass to the limit. No third spatial derivative of the immersion occurs in this extension.

Let $F(u)=X+V(u)+W(u)+U(u)$, where the three smooth fields are respectively homogeneous of degrees one, two and three in a real parameter vector and satisfy all metric equations through total degree three, as identities in the parameters. For the threefold application the common equivariant meridian inverses give homogeneous polynomials. The [all-first-phase cubic compatibility and its equivariant construction](R935-eight-regular-meridian-inverses-and-a-fourth-order-bending-of-one-exact-elliptic-sphere.md), or a separate proof for the material under consideration, is required. Vanishing of a homogeneous metric coefficient on every real ray gives the full tensor identity by polarization. Vanishing at just two isolated inputs would not suffice. A finite polynomial family is a genuine immersion for sufficiently small parameters by compactness. Along $u=tw$ its derivative in a fixed parameter direction $e$ is $H_e=V(e)+tD_eW(w)+t^2D_eU(w)$. The strain $D_e g_F$ vanishes modulo $t^3$, so the unique Darboux field gives $dH_e=Y\times dF$ to that order; its spatial derivatives have the same jet accuracy for these smooth spatial fields.

To identify $D_e C_F$ choose a positively oriented orthonormal material frame of the current metric, and let $E_1,E_2$ be its physical tangent image, $N=E_1\times E_2$. One may use geodesic coordinates at the particular point. Work modulo $t^3$. Closure of the infinitesimal bending gives $Y_1=aE_1+b_1E_2$, $Y_2=cE_1-aE_2$. With $b_{ij}=N\cdot F_{ij}$, differentiation gives $(D_e b)_{ij}=N\cdot(Y_i\times E_j)$ since the rigid angular terms from $D_eN$ and $D_e F_{ij}$ cancel. As $D_e g_F=0$ to the required order, this yields
\[
 D_e C_F=\operatorname{cof}
 \begin{pmatrix}-b_1&a\\a&c\end{pmatrix}
 =\begin{pmatrix}c&-a\\-a&-b_1\end{pmatrix}.
\]
This is precisely the contravariant density defined by $Y_2=\Sigma^{1j}E_j$, $-Y_1=\Sigma^{2j}E_j$. Both sides are densities, so the calculation applies in every positively oriented chart. Reversing a chosen sign convention introduces the same fixed factor for both stress components. In particular $D_e C_F=S_0(e)+tS_1(e)+O(t^2)$ in the stress notation of the [original fifth-work reduction, §§1–3](R935-the-fifth-compatibility-work-from-spatial-fields-through-order-three.md).

## The fifth contraction is a homogeneous gradient

Write $\mathcal L_A B=dA^TdB+dB^TdA$. The fourth and fifth coefficients of $g_F-g$ on the ray are
\[
 E_4=\mathcal L_V U+dW^TdW,\qquad E_5=\mathcal L_W U .
\]
Let $K_6$ be the homogeneous degree-six Taylor coefficient of $K(F(u))$ at the origin (including the Taylor factorial). Taking the coefficient of $t^5$ in $D_eK(F(tw))$ gives
\[
 -D_e K_6(w)=\langle S_0(e),\mathcal L_W U\rangle
 +\langle S_1(e),\mathcal L_V U+dW^TdW\rangle .
\]
By the second equilibrium identity in the original reduction,
\[
 \langle S_0(e),\mathcal L_W U\rangle+
 \langle S_1(e),\mathcal L_V U\rangle=-\langle S_2(e),\mathcal L_X U\rangle
 =\langle S_2(e),\mathcal L_V W\rangle .
\]
The final equality is the true third metric equation. Thus $-D_eK_6$ equals **exactly** the reduced fifth stress involving only fields through degree three. On any ray which admits a fourth-order field, the earlier reduction identifies it with the true fifth compatibility pairing. A ray lacking a fourth-order solution already fails fourth compatibility. In particular the existence of all fourth-order meridian inverses is unnecessary for this gradient identity. For the circular pullback of the physical positive-determinant $L$ the original meridian stress multiplies both components by the same nonzero constant, including $-k^2\det L/[2(k^2-1)]$ and the common integration normalization. Its formulas give the quarter phase by the same rotation used to define the input, so the normalized real output $\mathcal W_5$ is the gradient of one real degree-six homogeneous polynomial $\Phi$, in the stated input coordinates.

## Two axial contractions recover the perpendicular component

The angular weight calculation gives $e^{-i\alpha}\mathcal W_5(e^{i\alpha})=A+(B+C)\cos(2\alpha)+i(B-C)\sin(2\alpha)$ with real coefficients. Put $S=B+C$. Euler's identity for the degree-six potential gives $6\Phi(e^{i\alpha})=A+S\cos(2\alpha)$. The tangential component of its gradient is therefore $\partial_\alpha\Phi(e^{i\alpha})=-S\sin(2\alpha)/3$. Consequently $B-C=-S/3$, equivalently $C=2B$. Since $A=(u+v)/2$ and $S=(u-v)/2$, this proves the stated formula. It includes $q=0$ and $u=v$. At a general first amplitude $r$ the output is multiplied by $r^5$.

A direct lower estimate valid for both axial sign patterns is
\[
 |\mathcal W_5|^2=(A+Sx)^2+S^2(1-x^2)/9
 \ \ge\ (A^2+2ASx+S^2)/9\ \ge\ \min(u^2,v^2)/9,
 \qquad x=\cos2\alpha .
\]
The earlier same-sign bound $\min(|u|,|v|)$ still applies in its own range. In particular a fifth zero at a genuinely oblique phase forces $u=v=0$, in which case the complete fifth map vanishes. If only one of the two values vanishes, its reflection axis and its sign-reversed velocity are the only fifth zeros. In computations of the normalized work, the same scalar thirteenth-mode defect multiplies both components and is independent of the first phase; it may multiply $\Phi$ as well. All statements about a continuum root require directed work intervals and the compatible lower equations for that material. A finite fitted pair of axial values on independently chosen subspaces does not imply an exact obstruction.
