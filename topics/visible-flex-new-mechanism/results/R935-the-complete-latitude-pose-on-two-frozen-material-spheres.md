# The complete latitude pose on two frozen material spheres

We continue separately the twofold and sixfold-middle returns of **Two polar-regular unit tangent fields on an entire quartic sphere**. Each had twelve accepted changes. Their metric identifiers, half-turn or one-sixth-turn registration and absolute initial endpoint are preserved. On the sixfold middle the entire actual zero-load induced tensor, including its bearing dependence, stays fixed. The area or length of a held-out polygon is never substituted for its angular metric.

## A finite Euclidean field and the common rates

Let $Y(z,p)$ be the actual spatial ring primitive at a fixed load. Its angular squared speed $G=|Y_p|^2>0$ on the open annulus agrees with the target. At every load use
$$
X=R(z)Y(z,p)+c(z),\qquad R\in SO(3).
$$
Write $R^TR_z=[\omega]_\times$ and $v=R^Tc_z$. The new radial and angular tangents in that common frame are exactly $Y_z+\omega\times Y+v$ and $Y_p$. The same $\omega,v$ act on the entire closed ring. Any smooth six rates integrate to such a pose by the ordinary rigid-frame equation. No endpoint closure is required of a separately free pole, where a smooth function of $z$ has both angular derivatives zero in the polar material chart. A common rigid pose independent of $z$ can be chosen at $z=0$. Conversely the program uses real finite Euler rotation and translation functions on $[-1,1]$, so every proposed field already has its mixed and both pure second derivatives, including at the two poles.

With $g_{zz}=E,g_{zp}=F,g_{pp}=G$, set $m^2=E-F^2/G$, $T=Y_p/\sqrt G$, $U=(Y_z+\omega\times Y+v-(F/G)Y_p)/m$. In the same orthonormal material coframe the new Gram is
$$
\begin{pmatrix}|U|^2 & U\cdot T\\ U\cdot T&1\end{pmatrix}.
$$
On a single ring the shear $m\sqrt G\,U\cdot T$ is $Y_z\cdot Y_p-F+(\omega\times Y+v)\cdot Y_p$. Its distance in bearing $L^2$ from the six-column span gives the exact remaining mean-square shear for that ring and fixed $Y$. All raw columns are finite trigonometric polynomials. More than twice their maximal degree integrates their products exactly after using a sufficiently large equispaced rule (more than four times the position degree for the unnormalized shear). The implementation fits the *normalized* shear on that dense rule. When the full target varies with bearing this is a sampled weighted fit. Its singular values or residual do not certify a positive continuum obstruction to arbitrary shape changes.

For $0<\eta<1$ the two-sided relative Gram condition here is exactly
$$
|U|^2+(U\cdot T)^2/\eta\le1+\eta,\qquad
|U|^2-(U\cdot T)^2/\eta\ge1-\eta.
$$
At fixed rates replacing $|U|^2$ in the second inequality by $2U_0\cdot U-|U_0|^2$ yields a sufficient convex rate domain. These formulas describe the complete angular constraint even on the noncircular middle. Our search uses real six-rate least squares followed by integration, finite Euler fitting and separate physical checks. It can move the original spin controls and its first load speed independently. The solution on one ring alone does not establish success on its neighbors or on the closed sphere.

There is a further exact constraint on a finite-frequency space curve $Y=\sum a_k e^{ikp}$ with highest nonzero mode $N$ and constant squared angular speed. The $2N$ coefficient gives $a_N\cdot a_N=0$. On an interval with $a_N\ne0$ write $a_N=\gamma(e_1+i e_2)$ with an orthonormal frame and unit normal $n$. The component in its original two-plane of $a'_N$ is a complex multiple of $a_N$. Thus $|a'_N\cdot a'_N|=|a'_N\cdot n|^2=(|a_N|^2/2)|n'|^2$. This is the modulus of the $2N$ coefficient of the radial Gram there. A ring-dependent proper pose can rotate that plane. It preserves the angular speed identically, while a real change of ring shape is available if common poses leave too much shear.

## Embedded sixfold middle and an image witness

For the selected middle let $b\in(1/4,1/2)$, $0<\ell\le11/10$, $s=\sqrt{1-z^2}$, $\rho=\ell s\sqrt{b+(1-b)z^2}$, $a=d z s^5$ with $|d|\le1/2$. Only its sixth-frequency horizontal-axis rotation is active. Set $B=(1-\cos a)/2$ and $C=1-B$. Direct integration of its unit tangent gives
$$
Y_x+iY_y=\rho e^{ip}(C-B e^{-12ip}/11),\qquad Z=z-\rho\sin(a)\cos(6p)/6.
$$
The horizontal modulus is positive off the poles. We have $|a'|\le5/2$, $|\rho'\sin a|\le(11/10)(1/2)(5/2)$ by differentiating $\rho$ and using $R\ge1/2$, $|R'|\le3/2$ and $|\sin a|\le s^5/2$. Consequently $Z_z\ge1-(11/10)(5/2+5)/12>0.31$ and $|Z_p|\le.55$. Put $h=B/(11C)$. Since $|a|\le1/2$, $\cos(a/2)\ge31/32$ and $|\sin(a/2)|\le1/4$, we have $h<1/160$ and $|h'|<.07$. At fixed $Z$ the horizontal argument increases at a rate at least
$$
1-\frac{12h}{1-h}-\frac{|h'|\,|Z_p|}{(1-h)Z_z}>0.
$$
Its winding is one. Every interior horizontal section is therefore embedded, and $Z=\pm1$ consist of the regular poles alone. The resulting middle bounds a solid, with the prescribed smooth polar jets. Small load changes remain embeddings.

That middle has sixfold axial symmetry and central inversion. Its entire centered third volume moment vanishes. For $\zeta=x+iy$ it also has $\int\zeta^2\,dV=0$. Thus the derivative of the centered third complex moment is
$$
\int\zeta^3 V\cdot(Y_\theta\times Y_p)\,d\theta\,dp .
$$
The first shift of its centroid contributes zero. A common pose speed at a latitude transforms under sixfold rotation with weights $0,\pm1$, while a sixth-frequency change carries weight zero. Only the two fundamental third-frequency rotation speeds can contribute. The code differentiates the genuine composed rotations, integrates their zero-mean angular tangents, takes the zero Laurent coefficient of the full displayed integrand, and integrates in the rational polar parameter with outward intervals. A nonzero component proves image change at small loads relative to the middle. On the separate circular twofold input the already directed horizontal deviatoric second-moment derivative remains valid. Additional latitude poses at first order have weights $0,\pm1$ and add nothing to that component. Splitting the repeated horizontal eigenvalue proves a noncongruent small load, including when the initial full tensor is scalar. Each statement concerns genuinely embedded small loads. No lower shape-amplitude threshold is inferred.

## Finite positions, all actual parameters and accounting

The two runs restore their distinct complete coefficient arrays and charges. A first search integrates the fitted body velocities on the meridians and fits the resulting finite $R_zR_yR_x$ and translation by smooth polynomials in $z$. A second search couples these to the original complete three-dimensional spin fields, independently at three load orders. Every trial remeasures the physical body at both legs. The source records the full labels, relative matrices, actual curvature peaks and both signed contact partners on the last independent grid.

For the entire diameter, an original real Fourier coefficient $v(\theta)$ with second derivative bounded by $M$ on a meridian cell has $|v'|\le |\Delta v|/|\Delta z|+M\Delta\theta$. Here $|\Delta z|\le\Delta\theta\le\pi\sqrt{|\Delta z|/2}$. The upper inequality follows by comparing the smallest cosine change for a fixed angular width with $1-\cos\Delta\theta$. These bounds and the product rule enclose the rotated coefficients' second derivatives before reusing the bilinear position and full-direction support upper bound. The exact Euler and translation polynomials are evaluated also at every directed endpoint witness. The reported material lower ratio uses that complete initial diameter upper, and the last two-leg finite curvature and contact audit uses one tenth of the same upper. Sampled changes in the radial or mixed Gram and sampled contact do not certify continuous completion.
