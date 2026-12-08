# The actual disk chart admits sharper continuous bounds by Bernstein conversion

**可信度：以下包络与全局逆推论已证明；具体第18场的数值证书须以原生返回为准。**

The first coefficient certificate on the actual eighteenth coupled field gave the sufficient upper bound 2.525280500982498 for $\|DQ-I\|$, so it did not certify invertibility. Its finite Jacobian minimum .9234946985 is also not a continuous certificate. The underlying chart and every coefficient are retained unchanged.

On a cardinal cubic cell, let $c_0,\ldots,c_3$ be the local coefficients. Its four cubic Bernstein coefficients are $Uc$, where

$$
U=\frac16
\begin{pmatrix}
1&4&1&0\\
0&4&2&0\\
0&2&4&0\\
0&1&4&1
\end{pmatrix}.
$$

This follows by expanding the four cardinal cubics and the four Bernstein basis polynomials. On each Cartesian disk cell, apply $U$ independently in both coordinates. The resulting bicubic controls describe exactly the same displacement field $V$; no fitting, projection or physical change occurs.

If $P_{ij}$ are these vector controls on a rectangle of widths $h_x,h_y$, the derivative control nets are $3(P_{i+1,j}-P_{ij})/h_x$ and $3(P_{i,j+1}-P_{ij})/h_y$. Positivity and partition of unity of the Bernstein bases give whole-rectangle bounds $M_0,M_x,M_y$ by the maximum vector norms of the three control nets. The same statements hold after exact de Casteljau subdivision.

For the actual chart $Q(z)=z+\chi(z)V(z)$, let $H$ enclose $\chi$ from above and let $L$ enclose $\|\nabla\chi\|$. Then throughout that rectangle

$$
\|DQ-I\|_{\mathrm{op}}
\le H\sqrt{M_x^2+M_y^2}+L M_0.
$$

The radial logarithmic quintic cutoff is enclosed at 192 bits. The scale interval contains both the exact mathematical $2\pi/P$ and its retained binary implementation. Exact binary coefficients and dyadic rectangle endpoints are enclosed directly. Subdivision tightens the proof without changing the function.

If every leaf has a common bound $\beta<1$, the displacement extends by zero beyond the exact open identity collar and is globally $\beta$-Lipschitz on the plane. For each $y$, the equation $x=y-(Q(x)-x)$ has a unique solution by contraction. Hence $Q$ is globally bijective, restricts to a $C^2$ diffeomorphism of the closed disk, and satisfies $\sigma_{\min}(DQ)\ge1-\beta$, $\det DQ\ge(1-\beta)^2$ and $\operatorname{Lip}(Q^{-1})\le(1-\beta)^{-1}$. Orientation follows by the homotopy $I+t(DQ-I)$.

The native checker retains every leaf even if its budget or depth limit is reached. It declares a certificate only when all resulting bounds are below one. It proves the whole material chart only. Physical immersion, the common metric error, normal-tube thickness and the complete moving family remain separate requirements.

The actual parent is run 48020305227, artifact 16159966329, SHA256 41bb2ef2a3f745a5d3d9e7b3488a44ebfa11a76988d86193fe67131796c4372a; its exact parameter file SHA256 is 67bcbcfd67d4433d6e771afcac23b9f8f037d9dc2b6a43c684cd79522f9431a1. The first inconclusive coefficient run is 48028648359 and is not rerun.
