# A position-dependent conormal change of a complete torus

Let $X$ be an oriented immersion, $n$ its unit normal, and $a$ a fixed unit world vector. For positions $x$ and nonzero conormals $P$, set

$$S(x,P)=x\cdot P+\sum_j b_j\chi_j(a\cdot x)\widetilde f_j(P),\qquad
\widetilde f_j(P)=|P|(e_j\cdot P/|P|)^{d_j}/[d_j(d_j-1)].$$

Here $e_j$ are unit vectors, $d_j\in\{3,5,7\}$, and $\chi_j(s)=(1-((s-z_j)/w_j)^2)_+^4$ with $w_j>0$. At each time the coefficients are global scalars. The formulas below also hold for other smooth functions homogeneous of degree one off zero. Since $|\chi'_j|<2/w_j$ and $\|\nabla\widetilde f_j\|\le1/(d_j-1)$, the bound $L=\sum_j2|b_j|/[w_j(d_j-1)]<1$ makes the equation $S_x(X,P)=n$ uniquely solvable. Indeed $P=n-a\gamma$ with $\gamma=\sum b_j\chi'_j\widetilde f_j(n-a\gamma)$. The right side is an $L$-contraction on the real line after continuous extension at $P=0$. Its solution satisfies $1/(1+L)\le|P|\le1/(1-L)$. Thus the selected conormal avoids zero and depends smoothly on the data up to their available regularity. The changed point and normal direction are $Y=S_P(X,P)$ and $\nu=P/|P|$. Initially a regular branch chooses this normal continuously. One must verify that the spatial projection stays immersed and embedded.

Write $V_j=\nabla\widetilde f_j(P)$, $C_j=D^2\widetilde f_j(P)$, $g=\sum b_j\chi'_j V_j$, $h=\sum b_j\chi''_j\widetilde f_j(P)$, $l_i=a\cdot X_i$. Direct differentiation gives

$$\gamma_i=\frac{g\cdot n_i+h l_i}{1+g\cdot a},\qquad P_i=n_i-a\gamma_i,\qquad
Y_i=X_i+l_i g+\sum b_j\chi_j C_jP_i,\qquad
\nu_i=\frac{(I-\nu\nu^\top)P_i}{|P|}.$$

Euler's identity gives $P\cdot C_j=0$ and $g\cdot P=\gamma$. Hence $P\cdot Y_i=n\cdot X_i=0$. These equations recover $G_{ij}=Y_i\cdot Y_j$, $II_{ij}=-\nu_i\cdot Y_j$, and $III_{ij}=\nu_i\cdot\nu_j$ from the original second jet. For a raw spatially $C^3$ torus $Y$ is $C^2$; a subsequent $C^2$ material diffeomorphism preserves this. The formulas alone on general $C^2$ raw data only guarantee $C^1$ in the given parameterization.

With $D=I+a g^\top$ we have $n=DP$, $n_i-hl_i a=DP_i$, and $\det D=1+g\cdot a>0$. In particular the signed Gauss area is

$$\det(\nu,\nu_1,\nu_2)=\frac{\det(n,n_1-hl_1a,n_2-hl_2a)}{(1+g\cdot a)|P|^3}.$$

The numerator is affine in $h$. At a parabolic point a nonvanishing $h$ can therefore change the sign or zero of $K$ when the coefficient of $h$ there is nonzero. A constant positional cutoff recovers an ordinary support change. An angular function linear in $P$ recovers a position shear. Nonconstant positional and angular factors give a way to vary the physical normal, including on material sheets sharing an original normal. A new spatial image requires its own diameter, endpoint displacement and whole-time reach assessment.

For coefficient $\beta$ of one factor, its zero-state normal velocity is $w=-\chi' f(n)(a-(a\cdot n)n)$. Against any fixed smooth material test $\psi$, the derivative of signed Gaussian curvature is $-\int d\psi\wedge n^*(\iota_w\omega)$ on a closed torus. This includes sheet-specific changes even when two material normals coincide. When the parabolic set has zero material area, the derivative of total positive curvature is $\int_{\{K>0\}}\dot J\,dq$ with $J=\det(n,n_1,n_2)$ in a positive material chart. A finite sign-weighted quadrature is a control input, and needs an independent error bound for a continuous obstruction.

The estimate $|Y-X|\le\sum_j|b_j|/(d_j-1)$ holds without a lower bound on the principal curvature since the gradient of a homogeneous function of degree one is homogeneous of degree zero. For zero initial coefficients the initial diameter and its bound survive exactly. Subtracting this terminal displacement estimate from each absolute two-sign landmark bound and each Hausdorff motion bound gives corresponding lower bounds on the changed material movie. These estimates use the same material registration as the input.

A global embedding check for these contact changes needs only the old reach $R>0$ and three coefficient bounds. Define $d=\sum |b_j|/(d_j-1)$, $C_*=(1+L)\sum |b_j|/d_j$ and $H_*=\sum 8|b_j|/[w_j^2 d_j(d_j-1)(1-L)]$. In fact the two spherical principal entries of $|P| D^2\widetilde f_j$ are $-z^{d_j}/d_j$ and $z^{d_j-2}(1-(1+1/d_j)z^2)$ for $z=e_j\cdot P/|P|$, and both have absolute value at most $1/d_j$ for the three listed odd degrees. Also $|\chi''|\le8/w^2$. For a raw unit material length, $|dP|\le(R^{-1}+H_*)/(1-L)$. The differential of the new position has least stretch at least

$$u_*=1-L-C_*(R^{-1}+H_*)/(1-L).$$

If $u_*>0$, $d<R$, and $\arcsin L+2\arcsin(d/R)<\pi/2$, then the new whole closed surface is embedded. Indeed the nearest projection of its position to the old surface is single-valued. The old foot and the original position differ by at most $2d$, so their intrinsic distance is at most $2R\arcsin(d/R)$ and the old normals differ by at most $2\arcsin(d/R)$. The new conormal differs from the original normal by at most $\arcsin L$ in angle since $|n-P|\le L|P|$ and $n\cdot P>0$. The nearest projection of the new immersion is therefore locally invertible. The straight homotopy in the old $R$-tube gives degree one, hence the projection covers the old surface once. The new immersion is embedded. This certificate tests spatial embedding and can also give the conservative principal curvature bound $(1+L)(R^{-1}+H_*)/[(1-L)u_*]$. Achieving the target two-sided reach requires another estimate.