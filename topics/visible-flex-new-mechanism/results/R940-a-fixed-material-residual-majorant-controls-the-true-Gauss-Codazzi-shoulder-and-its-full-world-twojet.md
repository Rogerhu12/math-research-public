# A full-period residual estimate from the shared Hermite core to the true Gauss–Codazzi shoulder

The [whole-period development theorem](R940-a-curvature-mass-coordinate-develops-the-entire-nonconstant-waist-through-an-explicit-negative-area-law-shoulder.md) supplies the true classical shoulder of the actual nonconstant closed waist. The [shared-jet one-ppm certificate](R940-the-exact-shared-jet-C2-cauchy-core-has-a-directed-complete-one-ppm-Gram-and-local-geometry-certificate.md) concerns a different finite function. Its [strict positive frozen residual](R940-the-frozen-shared-jet-core-has-a-directed-positive-Gram-floor-below-its-proved-one-ppm-upper-bound.md) prevents treating subdivision of that same polynomial as convergence to exact isometry.

This theorem supplies an explicit defect-to-error bridge. No numerical bound for the new defect inputs is asserted here. Old finite refinement differences and old small Gram errors do not supply these inputs.

## Fixed material coordinates

Use physical waist arclength x with period P=2πR, and depth z. Set
$$J^2=1+\lambda^2z^4/6,\quad d=\lambda z,\quad j=J_l=\lambda^2z^3/3,\quad
\beta=J_z/J,\qquad dz/dl=J.$$
For the exact second form (k,m;m,n) in the orthonormal (x,l) frame, write
$$p=1/k,\quad q=m/k,\quad r=p+q/d,\quad s=p-q/d.$$
The exact initial trace is r=s=1/κ(x). The existing classical periodic development gives
$$1/\kappa_{\max}\le r,s\le M_0(z)=
J(z)/\sqrt{\kappa_{\min}^2-j(z)^2}$$
on every interval with j<κmin. This is the already established exact solution.

In the original material coordinate, Codazzi gives
$$p_l=(q/J)p_x-(p/J)q_x+h p(1-q^2+d^2p^2),$$
$$q_l=(q/J)q_x-(d^2p/J)p_x-hq(1+q^2-d^2p^2),\qquad h=j/J.$$
Therefore, for z>0,
$$r_z+\frac d{J^2}s\,r_x=\frac{s-r}{2z}
+\beta s(1+d^2r^2),$$
$$s_z-\frac d{J^2}r\,s_x=\frac{r-s}{2z}
+\beta r(1+d^2s^2). \tag{1}$$
There is no approximate mass-coordinate inversion or unknown numerical mass period in these equations.

## A majorant using only the approximate angular derivative

Let r̃,s̃ be continuous periodic trial functions, piecewise continuously differentiable, with no value jumps at their cell interfaces. Enclose the maximum absolute residual of the two equations (1) by an integrable function ρ(z). Let M bound both exact and approximate absolute values. Put
$$B(z)\ge\max_x(|\widetilde r_x|,|\widetilde s_x|),$$
$$C(z)=\frac d{J^2}B+\beta(1+3d^2M^2),\qquad
A(z)=\int_0^z C(v)\,dv.$$
Assume C is integrable at zero and the approximate trace error is at most e0. Then
$$\max_x(|r-\widetilde r|,|s-\widetilde s|)
\le e(z):=e^{A(z)}
\left(e_0+\int_0^z e^{-A(v)}\rho(v)\,dv\right). \tag{2}$$

Transport each error along its exact characteristic. The velocity difference multiplies only the known approximate derivative, and is bounded by (d/J²)Be. Each nonsingular source has row-sum derivative bound β(1+3d²M²). The remaining exchange matrix is
$$\frac1{2z}\begin{pmatrix}-1&1\\1&-1\end{pmatrix}.$$
At a largest signed absolute error its contribution is nonpositive. It contributes no divergent 1/z term to C. Apply the characteristic maximum inequality on [δ,z], then let δ decrease to zero using the continuous traces and integrable bounds. This proves (2). Continuous piecewise differentiable functions satisfy the same argument by absolute continuity; a value jump would need an additional jump error and is excluded.

In particular the coefficient C does not require a bound for the unknown exact angular derivative. The approximate derivative and residual must be enclosed on the full cells, not sampled on a grid.

## Cancel the incoming singular quotient before interval evaluation

One useful choice extracts positive k̃ and mixed m̃ from the actual approximate immersion and sets
$$\widetilde p=1/\widetilde k,\qquad
\widetilde r=\widetilde p+\frac{\widetilde m\widetilde p}{\lambda z},
\qquad
\widetilde s=\widetilde p-\frac{\widetilde m\widetilde p}{\lambda z}.$$
The derivative of 1/z cancels the exchange term exactly, giving
$$\rho_r=\widetilde p_z+
\frac{\widetilde m_z\widetilde p+\widetilde m\widetilde p_z}{\lambda z}
+\frac d{J^2}\widetilde s\,\widetilde r_x
-\beta\widetilde s(1+d^2\widetilde r^2),$$
$$\rho_s=\widetilde p_z-
\frac{\widetilde m_z\widetilde p+\widetilde m\widetilde p_z}{\lambda z}
-\frac d{J^2}\widetilde r\,\widetilde s_x
-\beta\widetilde r(1+d^2\widetilde s^2). \tag{3}$$

The literal shared correction has zero z-jets of orders zero, one and two at the incoming boundary. On its first cell it factors exactly as δX=z³A(x,z). Hence δXxz is divisible by z² and δXxzz by z. For
$$\widetilde k=\langle\widetilde X_{xx},\widetilde N\rangle/J^2,\qquad
\widetilde m=\langle\widetilde X_{xz},\widetilde N\rangle/J,$$
the quotients m̃/z and m̃z/z have continuous extensions and can be enclosed after factoring the known polynomials. An interval containing zero is never divided by z. Positivity of r̃,s̃ and the lower k̃ bound remain actual interval gates.

This exact cancellation removes the singular expression. It does not assert that a coarse natural interval evaluation of the remaining nonlinear residual is sharp.

## Transfer to the actual world two-jet

Suppose both exact and approximate r,s are at least a(z)>0 and at most M(z). Their Gauss-compatible second forms are
$$k=2/(r+s),\quad m=d(r-s)/(r+s),\quad n=-2d^2rs/(r+s).$$
The mean value theorem on the positive rectangle gives
$$|k-\widetilde k|\le e/a^2,\qquad
|m-\widetilde m|\le de/a,\qquad
|n-\widetilde n|\le2d^2e. \tag{4}$$
For the last estimate, the sum of absolute derivatives is
2d²(r²+s²)/(r+s)²≤2d².

Let U=(T,V,N) be the exact orthonormal frame and Ũ=(T̃,Ṽ,Ñ) a genuinely orthonormal continuous frame constructed from the approximate immersion. Define
$$\Omega(m,n)=
\begin{pmatrix}0&0&-m\\0&0&-n\\m&n&0\end{pmatrix},
\qquad U_z=U\Omega/J.$$
Enclose
$$b_U(z)\ge\sup_x\|\widetilde U_z-
\widetilde U\Omega(\widetilde m,\widetilde n)/J\|_F.$$
Skew propagation is orthogonal, so it introduces no exponential amplification in the frame difference. If f0 bounds the initial Frobenius error, then
$$f(z)=f_0+\int_0^z\left[
\frac{\sqrt2}{J}\sqrt{(d/a)^2+4d^4}\ e+b_U\right]\,dv,
\qquad \|U-\widetilde U\|_F\le f. \tag{5}$$
Indeed the error equation is
$(U-\widetilde U)_z=(U-\widetilde U)\Omega/J+
\widetilde U(\Omega-\widetilde\Omega)/J-\mathrm{residual}$.
The Frobenius norm of the middle term equals that of the skew difference; (4) gives (5).

Enclose the actual first-derivative defects
$$b_z\ge\|\widetilde X_z-\widetilde V/J\|,\qquad
b_x\ge\|\widetilde X_x-J\widetilde T\|.$$
Position error is at most its initial error plus ∫(f/J+bz)dz. First-derivative errors are bounded by Jf+bx and f/J+bz.

Finally enclose the three actual algebraic defects
$$b_{xx}\ge\|\widetilde X_{xx}-
(J^2\widetilde k\widetilde N-Jj\widetilde V)\|,$$
$$b_{xz}\ge\|\widetilde X_{xz}-
(J_z\widetilde T+\widetilde m\widetilde N)\|,$$
$$b_{zz}\ge\|\widetilde X_{zz}-
(\widetilde n\widetilde N/J^2-j\widetilde V/J^3)\|.$$
Then the full second-derivative errors are at most
$$b_{xx}+J^2e/a^2+(J^2/a+J|j|)f,$$
$$b_{xz}+de/a+(|J_z|+d)f,$$
$$b_{zz}+2d^2e/J^2+(d^2M/J^2+|j|/J^3)f. \tag{6}$$
These follow from (4), (5) and the exact Gauss equations. For the saved angular variable u=x/R, multiply x, xx and xz derivatives by R, R² and R respectively. A later material pullback or positional blend needs its ordinary chain and product bounds as well.

## New inputs still to measure

Equations (2)–(6) distinguish the fixed finite shared Hermite surface, the already existing exact GC surface, and numerical evaluation of either. The exact surface has the prescribed metric exactly. Vanishing residual and frame/jet defects would certify convergence to that same fixed exact surface; they do not make the residual of an unchanged polynomial tend to zero.

The paid 4096-cell Gram certificate and strict point residual are not repeated. The new inputs are full-cell third jets, the factored incoming quotients, both nonlinear PDE residuals and the actual orthonormal frame/algebraic defects. A first actual measurement must determine whether their majorants are useful. This theorem asserts no numerical upper bound for those inputs, no change of the running world, no outer-cap completion and no whole closed normal tube.
