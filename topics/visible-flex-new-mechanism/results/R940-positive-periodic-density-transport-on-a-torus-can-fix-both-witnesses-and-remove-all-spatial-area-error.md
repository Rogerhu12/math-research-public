# Positive periodic density transport that preserves two material witnesses

Let $H$ be a positive metric on the material torus and let $G_t$ be the induced metrics of a fixed continuous family of closed embeddings. Assume their positive area densities have the spatial regularity needed for a $C^2$ flow, for example $C^2$ in the fixed periodic coordinates with continuous second derivatives in time parameter dependence. Write $A_H,A_t$ for the respective areas and $r,s_t$ for the densities divided by their total areas. The smooth reference registration may already be a nonharmonic, marked diffeomorphism.

For $f=r-s_t$ let $\bar f(x)=\int_0^1 f(x,y)\,dy$. Take a continuous choice of periodic primitives
$$
J_x(x)=\int_0^x\bar f,\qquad J_y(x,y)=\int_0^y(f(x,z)-\bar f(x))\,dz .
$$
Then $\operatorname{div}J=f$. A constant plus a sum of fields $k^\perp\{\cos[2\pi k\cdot(x-a)]-1\}$ corrects $J$ at both distinct marks $a,b$ while preserving its divergence. Use the constant $-J(a)$ and choose coefficients so the remaining value at $b$ vanishes. The two correcting columns must be independent. Such integer directions exist for every distinct pair on the torus. If both coordinate differences are noninteger use $(1,0),(0,1)$. If exactly one coordinate difference is noninteger use its coordinate direction and $(1,1)$. The implementation uses a weighted right inverse of this two-row matrix and prices its conditioning.

For gradient notation in rows, integrate positions and the full spatial differential of the exact flow
$$
\partial_u\psi_u=J(\psi_u)/[(1-u)r+us_t](\psi_u),\qquad \psi_0=\mathrm{Id}.
$$
The usual differentiated change-of-variables identity gives $\psi_1^*(s_t\,dx\,dy)=r\,dx\,dy$. Each flow is a degree-one diffeomorphism fixing both marks exactly. Its terminal pullback of the true area density, if the exact input densities are used, has ratio $A_t/A_H$ to that of $H$ at every point. This is the smallest possible spatial supremum of the absolute log density error, since the integral ratio of any pullback is $A_t/A_H$. The anisotropy of the two eigenvalues of the full Gram tensor remains to be measured separately. No world image changes.

The actual numerical implementation uses positive periodic quintic cardinal-spline approximations to both normalized densities on complete two-dimensional grids. The periodic degree-six spline primitives are obtained by cumulative control differences. For these smooth surrogate densities the exact ordinary differential equation has the stated pullback identity. A finite Runge–Kutta integration and comparison with the actual surface tangents must separately price the flow error, density approximation and full Gram spectrum. The kernel supplies the spatial Hessian as well as the first derivative of the flow.
