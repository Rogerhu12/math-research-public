# Complete physical angular polynomial for a factored polar carrier

Use the final phase-corrected degree-96 field and its balanced radial definition. Work on a true collar in which the fixed-type cutoff is one. Write $X=B_{11}$, $Y=B_{12}$, $C=B_{22}<0$, $p=v_\tau$, $a=v_\theta$, $F=XC-Y^2-KW$, and set
$$
 E=C^2 W^{5/2},\qquad G=2KW+3F,\qquad
 H=CW F_\theta-FW C_\theta-\tfrac32 FC W_\theta .
$$
The differential expression $-w^2E\widetilde L$ of R476, in the order $\partial_{\tau\tau},\partial_{\tau\theta},\partial_{\theta\theta},\partial_\tau,\partial_\theta,1$, has the real coefficient row
$$
 \left(-C^3W,\ 2YC^2W,\ -CW(Y^2+KW),\
       -u(X-C)C^2W-GpC^2,\
       -2uYC^2W-GaC^2+H,\ w^2GC^2\right).
$$
To verify it, expand the uncorrected potential Jacobi operator as $W^{-3/2}\operatorname{cof}B:\nabla_g^2z-V(z-\langle\nabla v,\nabla z\rangle_g)$, with $V=G/W^{5/2}$. In the positive material form the fixed-type correction adds $\partial_\theta[(F/(CW^{3/2}))z_\theta]$ to the negative of the uncorrected expression times $w^2$. Its first derivative coefficient after multiplication by $E$ is $H$, while its second derivative coefficient cancels the $F$ part of $XC-Y^2$. The only time derivatives of the scalar needed by this row are already in its two-jet and in the angular derivative of that two-jet.

In the original Möbius angle $y$ the true $v,p,v_{\tau\tau}$ are trigonometric polynomials of degree at most 96. The physical angular derivative is $\ell(y)\partial_y$ with $\ell=3(1+d^2+2d\cos y)/(1-d^2)$ and $d=.43$. Consequently $X,Y,C,W,F$ have degrees at most $96,97,98,194,194$. The six coefficient functions displayed above all have degree at most 488.

Define a trial $z=e^{in\Gamma(t,y)}A(t,y)$, with $\Gamma=y+\Gamma_1$, $\Gamma_1$ a real trigonometric polynomial of degree $M$, and $A$ a complex trigonometric polynomial of degree $P$. Both radially varying coefficient sets may be chosen by any numerical method, then held fixed as exact trial data. In the inward cap coordinate use $\partial_\tau=\sigma\partial_t$ with the appropriate sign. The complete expression
$$
 U=e^{-in\Gamma}(-w^2E\widetilde Lz)
$$
is a trigonometric polynomial of degree at most $488+2M+P+2$, independent of $n$. This follows by replacing $\partial_t$ by $\partial_t+in\Gamma_t$ and $\partial_\theta$ by $\ell(\partial_y+in\Gamma_y)$ before using the displayed row. In particular the entire squared material strong norm in R495 is
$$
 \|\mathcal R/\sqrt{a_{\rm mat}}\|_2^2
 =\frac1{2\pi}\int_0^{2\pi}
  \frac{3|U(y)|^2}{\ell(y)(-C(y))^5W(y)^{7/2}}\,dy .
$$
Thus $\|U\|_{L^2_y}^2$ at any fixed radial time is exactly the equally spaced grid average of $|U|^2$ on any grid with more than twice this degree, before floating-point rounding. The positive denominator can be bounded separately or by angular subintervals. A certificate of the material strong norm also needs directed coefficient arithmetic and coverage of the full radial intervals.

The implementation constructs $\Gamma$ and $A$ *separately* by inverting and sampling the finite transported-coordinate trial. It differentiates the inverse using $X_\phi\phi_t=-X_t$ and $X_\phi\phi_{tt}=-(X_{tt}+2X_{t\phi}\phi_t+X_{\phi\phi}\phi_t^2)$. Hence the oscillatory carrier is never fitted on a coarse angular grid. For a radial verification at $n=1120$ with $k(t)=20t+115t^2$, 64 uniform elements, and a Möbius warp of $.43$, the original transported and native material observation gave $74.72724863633$ and $74.72724863630$. This is a numerical implementation check using a coarse test, separate from the actual surface data. [Trial implementation](2026-12-06-e68bc6c3-R495-original-angle-polynomial-carrier.mjs) · [Full polar error bounds](../results/R495-all-frequency-robin-bounds-for-the-two-positive-polar-caps.md)
