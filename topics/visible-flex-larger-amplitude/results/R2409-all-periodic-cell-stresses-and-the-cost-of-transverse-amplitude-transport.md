# R2409. All periodic cell stresses and the cost of transporting a wave amplitude across the other characteristic

Work in the frozen double-wave cell of R2405, with $y=(u,v)$, inverse phases $\xi,\eta$, $x=p'(\xi),z=q'(\eta)$, and $Q=B+D^2W$. Both waves have positive amplitude. Write $\mathcal L(A,\sigma)=2\,\mathrm{sym}\,DA-2\sigma Q$ after the change of tangential variable in R2405.

**Stress classification.** Every symmetric finite-measure stress annihilating all smooth periodic $\mathcal L(A,\sigma)$ is
$$
 \Sigma=\operatorname{cof}D_y^2[\alpha(\xi(y))+\beta(\eta(y))],
$$
where $\alpha,\beta$ are periodic one-variable functions whose second derivatives are finite signed measures. Every such stress annihilates the image.

Indeed $\operatorname{div}\Sigma=0$ gives $\Sigma=C+\operatorname{cof}D^2\phi$ by the nonzero torus Fourier modes, with $C$ a constant symmetric matrix. The second condition is $\Sigma:Q=0$. Transforming as in R2405 yields $\partial_{\xi\eta}(\phi\circ X)=J(C:Q)\circ X/(2b)$. The mean of the numerator on each $\eta$-circle is $2bC_{12}+(C_{12}-C_{11})x(\xi)$, and the other circle mean is $2bC_{12}+(C_{12}-C_{22})z(\eta)$. Their vanishing forces $C=0$. Thus $\phi\circ X=\alpha+\beta$. The periodic potential has distributional Hessian a measure, hence integrable first derivatives (for instance reconstruct them by convolution with the integrable gradient of the torus Green function). The change of variables by the smooth diffeomorphism $X$ preserves measure-valued Hessians. Taking marginals shows that $\alpha'',\beta''$ are measures. The converse follows by distributional differentiation or smooth approximation.

For any constant positive metric $G$ the uniform relative spectral distance of a continuous tensor $R$ to the closure of the image is exactly the supremum of $|\int R:d\Sigma|/\int\|G^{1/2}(d\Sigma/d|\Sigma|)G^{1/2}\|_*d|\Sigma|$ over these stresses. This is duality for continuous symmetric tensors with the spectral norm.

**A physical small-amplitude lower bound.** Freeze a slow material point, write $\ell_1,\ell_2$ for its characteristic coordinates, and use physical fast angles $y=\ell/h$. In the local R2401 wave the phase covectors are constant, the scale $h>0$ is fixed, the first and second amplitudes are $\lambda A,\lambda B_2$, and the slow normal offset is scaled by $\lambda^2$. Use the R2238 map at finite scale, with the actual unit normal and dual tangents of the carrier surface. Allow $b$, $A$, and $B_2$ to vary smoothly in the slow chart. Denote by $\Gamma^k_{ij}$ the carrier Christoffel symbols there. For the signed Gram residual, its odd part under $y\mapsto(\pi,\pi)-y$ satisfies
$$
 \liminf_{\lambda\downarrow0}
  \frac{\operatorname{dist}_G(R_{\mathrm{odd}}(\lambda),\operatorname{im}\mathcal L_\lambda)}{\lambda}
 \ \ge\ 4\sqrt2\,h^3
 \max\left\{
 \frac{|\partial_2(bA)-\Gamma^2_{22}bA|}{G_{22}},
 \frac{|\partial_1(bB_2)-\Gamma^1_{11}bB_2|}{G_{11}}\right\}.
$$

To see the first bound take $\beta=0$ and $\alpha''=(\delta_0-\delta_\pi)/2$, with point masses in normalized angular measure. Equivalently use smooth Fejér approximations before taking their limit. At $\lambda=0$ the stress is purely the $22$ entry and its dual norm is $G_{22}$. The actual odd Gram vanishes at $\lambda=0$. To first order the tangent covector of the position increment is $2\sqrt2 h^3\lambda b(B_2\cos v,A\cos u)$. Differentiation of its phases produces sines, which are even under the specified reflection. The normal displacement is a sum of sines to first order, and its signed tangential Gram contribution is also even. The odd $22$ component has coefficient $4\sqrt2 h^3[\partial_2(bA)-\Gamma^2_{22}bA]$ at $\cos u$; the remaining first-order term is proportional to $\cos v$ and has zero pairing. The limit stress tests the difference at 0 and $\pi$ with half weights. Its norm and pairing converge because $X_\lambda$ and its first two derivatives converge to those of the identity. Exchanging the coordinates proves the other bound.

For the compact R2401 cutoffs $b$ is fixed and $A=r_+\chi/h$, $B_2=r_-\chi/h$. The leading cost therefore scales as $h^2 r_+|\partial_2\chi-\Gamma^2_{22}\chi|$ and its companion. It isolates the slow transverse amplitude transport in the actual finite-wave strain. At full amplitude the exact finite-$\lambda$ stress test remains available, with both its line and absolutely continuous parts included; the asymptotic lower bound alone does not give its numerical value.
