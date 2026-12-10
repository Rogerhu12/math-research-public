# Two free radial functions in the actual cap chart

Let the [literal position](R940-a-single-literal-C2-closed-reference-from-the-propagated-waist-and-the-signed-polar-lift-without-an-FFT-seam.md) have normalized polar coordinate $y\in[0,1]$, physical scale $L$, and angular coordinate $\phi$. Assume $J=L y\,f(y^2)$ near zero, $f(0)=1$, $f>0$, with the signed radial law used in the physical solve. For real functions $l,t$ cubic splines of $y^2$, vanishing through first order in that variable at zero and through second order at one, set $\lambda=\exp l$ and
$$
 g=L^2\lambda^2\,dy^2+(J\,d\phi+L t\,dy)^2.
$$
This still gives a true rotational metric with unchanged boundary two-jet and unchanged pole curvature. Indeed put
$$
 r=\int_0^y L\lambda(z)\,dz,\qquad
 \psi=\phi+\int_1^y Lt(z)/J(z)\,dz .
$$
Then $g=dr^2+J(y(r))^2d\psi^2$. The new angle agrees with the old at the rim and the radial derivative there is $L$. The radial length can change. Near the pole $r=Ly+O(y^5)$ and $\psi-\phi$ is a constant rotation plus a smooth function of $y^2$ starting at order four in $y$. Thus the chart is regular on the physical disk and the cubic coefficient of $J$ in radius is unchanged. No positivity assumption on its interior curvature was used. Through the seam, continue the exterior meridian by translating its radial origin by the new length. The material action is still literal angular translation.

## Exact comparison and its derivatives

For any physical position write $S=X_y/L$, $T=X_\phi/J$ and $A=|S|^2$, $B=S\cdot T$, $D=|T|^2$. The two images of a $g$-orthonormal frame are $(S-tT)/\lambda,T$. Accordingly the entries to compare with the identity are
$$
 E=e^{-2l}(A-2tB+t^2D),\qquad F=e^{-l}(B-tD),\qquad G=D .
$$
For an increment of all physical coefficients, including those affecting $L,J$,
$$
 \delta E=e^{-2l}(\delta A-2t\delta B+t^2\delta D)-2E\delta l-2e^{-l}F\delta t,
 \qquad
 \delta F=e^{-l}(\delta B-t\delta D)-F\delta l-e^{-l}D\delta t .
$$
The physical shape and global reach depend on the actual position. They cannot be repaired by either chart function alone. For a convergence test freeze both functions along with the other metric parameters.
