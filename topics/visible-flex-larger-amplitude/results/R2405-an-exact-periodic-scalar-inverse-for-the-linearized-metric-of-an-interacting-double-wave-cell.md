# R2405. Exact periodic scalar inverse for the linearized metric of one interacting two-wave cell

Use the phase torus of R2238 with coordinates $y=(u,v)$, constant mixed form $B=\left(\begin{smallmatrix}0&b\\b&0\end{smallmatrix}\right)$, and $\xi,\eta$ the two inverse phases. Write $p=p(\xi)$, $q=q(\eta)$ for the slopes, set $x=p'(\xi),\,z=q'(\eta)$, and put
$$
 X(\xi,\eta)=(\xi,\eta)+\tfrac{p+q}{2b}(1,1),\quad d=2b+x+z,\quad J=\det DX=d/(2b)>0.
$$
The periodic slope functions have mean-zero derivatives and $b\ne0$. Assume both derivatives are nonconstant in the sense $\langle x^2\rangle,\langle z^2\rangle>0$. For sinusoidal waves this means both amplitudes are nonzero.

Let $W$ be the R2238 normal wave and let $\sigma$ be a scalar normal change and $U$ a tangential covector change. For any smooth periodic material tensor $R$, consider the frozen linearization
$$
 L(U,\sigma)=2\,\mathrm{sym}\,DU-2\sigma B+
     DW\otimes D\sigma+D\sigma\otimes DW=R.
$$
Use $\mathcal C R=\partial_{uu}R_{22}-2\partial_{uv}R_{12}+\partial_{vv}R_{11}$.
There is a smooth periodic solution precisely when the function $H=J(\mathcal C R)\circ X$ has zero integral along every horizontal and every vertical phase circle.

**Proof.** Set $A=U+\sigma DW$ and $Q=B+D^2W$. Then $L=2\,\mathrm{sym}\,DA-2\sigma Q$. The two columns of $DX$ are the null vectors of $Q$. More explicitly,
$$
 Q\circ X=B-\operatorname{diag}(x,z)+d^{-1}(x,z)^T(x,z),\qquad
 DX^T(Q\circ X)DX=\begin{pmatrix}0&d/2\\d/2&0\end{pmatrix}.
$$
Consequently $\det Q=-b^2$ and $JDX^{-1}(\operatorname{cof}Q\circ X)DX^{-T}=-b\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)$. The cofactor is divergence free because $B$ is constant and $D^2W$ is a Hessian. Direct differentiation gives $\mathcal C(\sigma Q)=(\operatorname{cof}Q):D^2\sigma$. Transforming this divergence in the test-function integral therefore gives the exact scalar equation
$$
 \partial_{\xi\eta}(\sigma\circ X)=H/(4b).
$$
This proves necessity. Under the stated two line-integral conditions take the Fourier coefficients of $\sigma_m\circ X$ equal to $-\widehat H(k,l)/(4bkl)$ for $kl\ne0$, and zero on the axes. This solves compatibility, with no small divisor.

It remains to cancel all three torus means of $E=R+2\sigma_m Q$. Write $M=\langle E\rangle_y$, $X_2=\langle x^2\rangle_\xi$, $Z_2=\langle z^2\rangle_\eta$. In inverse phases add $c+\alpha x+\beta z$ to $\sigma_m\circ X$. From the displayed formula for $Q$, its contribution to the mean of $\sigma Q$ equals
$$
 cB+\alpha X_2
   \begin{pmatrix}-1&1/2\\1/2&0\end{pmatrix}
 +\beta Z_2
   \begin{pmatrix}0&1/2\\1/2&-1\end{pmatrix}.
$$
Thus choose $\alpha=M_{11}/(2X_2)$, $\beta=M_{22}/(2Z_2)$, and $c=-(M_{12}+\alpha X_2+\beta Z_2)/(2b)$. Recompute $E=R+2\sigma Q$. Now $\langle E\rangle_y=0$ and $\mathcal C E=0$. Its periodic displacement has, for $k\in\mathbb Z^2\setminus\{0\}$, coefficients
$$
 \widehat A(k)=\frac{1}{i|k|^2}
 \left(\widehat E(k)k-\frac{k^T\widehat E(k)k}{2|k|^2}k\right).
$$
Indeed $\mathcal CE=0$ forces $k^\perp{}^T\widehat E(k)k^\perp=0$, and substitution yields $2\,\mathrm{sym}\,DA=E$. Set $U=A-\sigma DW$.

**A scalar residual for arbitrary inputs.** Given any constant positive-definite $G$, let $H_a$ be the sum of the two line means of $H$ minus its total mean. The total mean is zero by change of variables and integration by parts. Solve the periodic constant-coefficient equation
$$
 (\operatorname{cof}G):D^2\psi=(H_a/J)\circ X^{-1},\qquad \langle\psi\rangle_y=0 .
$$
The right side has mean zero. Since $\mathcal C(\psi G)=(\operatorname{cof}G):D^2\psi$, the theorem gives an explicit solution of $L(U,\sigma)=R-\psi G$. With $G$ equal to the frozen material metric, the remaining relative spectral norm is exactly $|\psi|$. The formula is linear in $R$ and smooth in slow parameters while $J$, $|b|$, $X_2$, and $Z_2$ remain bounded away from zero. Vanishing taper amplitudes require a separate transition.

For a physical fast coordinate $y=\ell/h$, the leading displacement scales as $hU^\sharp+\sigma n$. At finite $h$ the full pullback metric also contains slow derivatives and squares of the actual tangent increment. Those terms and curvature require evaluation on the updated position.
