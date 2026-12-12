# R2390. Attain the entire one-wave cubic optimum directly in the physical phase

**One characteristic at a time.** Let $X(u,v)$ have second form $2b\,du\,dv$ in an asymptotic chart, with normal $n$. Work directly in the true fast angle $U=u/h$. Let $F$ be a smooth zero-mean periodic profile, even about a fixed origin in $U$, depending on both slow coordinates. Put $p=F_U$, $A^2=\langle p^2\rangle$. Use zero-mean primitives
$$
 Z_{1,U}=(A^2-p^2)/2,\qquad Z_{2,U}=-2bF .
$$
The sharp symbol denotes the metric dual lifted to the tangent plane. With arbitrary smooth slow $f$ set
$$
 Y=X+h^2(f-F)n+h^3Z^\sharp .
$$
This formula has **no angle inversion restriction**. Direct differentiation gives
$$
 g_Y=g_X+h^2(A^2du^2-2f\,\mathrm{II}_X)+h^3 R+O(h^4),\qquad
 \mathrm{II}_Y=\mathrm{II}_X-p_Udu^2+O(h).
$$
Indeed the $uu$ Gram coefficient adds $p^2+2Z_{1,U}$, the $uv$ wave terms add $2bF+Z_{2,U}$, and the only order-zero second derivative of the perturbation is $-F_{UU}n$ in the first direction. All big-O bounds are uniform for fixed smooth data on a compact chart.

**Exact periodic minimization at order three.** For *any* fixed positive reference matrix $G$ let the error norm be the supremum over phases of the relative spectral norm. The minimum after all periodic frozen linearized corrections of R2405 is exactly
$$
 \frac{\max_U|R_{22}(U)|}{G_{22}},\qquad
 R_{22}=2(\partial_v Z_2-\Gamma^1_{22}Z_1-\Gamma^2_{22}Z_2).
$$
In fact the physical $v$ derivative has no order-one term. In the linearized cell the $22$ entry of the normal coefficient is zero and the other correction in this entry is a $V$ derivative, of mean zero on each $V$ circle. This gives the lower bound. By reflection $R$ is odd, including its slow derivatives. Set
$$
 H_{ij}=R_{22}G_{i2}G_{j2}/G_{22}^2 .
$$
Then $H_{22}=R_{22}$ and $H$ has exactly the required norm. Take the zero-mean periodic $C$ with $C_{1,U}=(H_{11}-R_{11})/2$, $C_{2,U}=H_{12}-R_{12}$. Adding $h^4 C^\sharp$ to the **actual position** replaces $R$ by $H$. The construction is smooth through zero amplitudes, and changes neither the second-order metric shift nor the leading curvature.

**Physical shear.** With $\omega=(-K_X)^{1/4}$, differentiate the entry above. R2378 and Codazzi give
$$
 \partial_U R_{22}=-4b\omega^{-1}\partial_v(\omega F)+\Gamma^1_{22}(p^2-A^2).
$$
Start with any fixed smooth odd periodic slope $P_0$ of RMS one. As in R2374 set $U=r+\sigma P_0(r)$, $P(U)=P_0(r)$, $F=A F_*$ with $\partial_U F_*=P$ and zero mean. Here this shear designs the physical profile, and needs $1+\sigma P_0'>0$. It is optional for the preceding exact minimization. Since $\partial_\sigma F_*=-(P^2-1)/2$, the required physical shear law is
$$
 \sigma_v=-\Gamma^1_{22}A/(2b).
$$
This differs from the law in the two-wave inverse angles. Write $G_*$ for the zero-mean primitive of $F_*$. The full minimum just obtained becomes
$$
 \frac{4|b|}{G_{22}\omega}\,|\partial_v(\omega A)|\,\|G_*\|_\infty .
$$
This is an equality at finite profile amplitude, without a small-amplitude linearization. It gives an implementable single-branch cost in units of $h^3$, even on a taper. The unscaled slope cost for curvature in this formula is $|A|\|P_U\|_\infty$. To use this patch on the physical sphere one still needs the other characteristic component of the required deficit to vanish or to be delivered by another compatible displacement. The free height term only controls the mixed entry.
