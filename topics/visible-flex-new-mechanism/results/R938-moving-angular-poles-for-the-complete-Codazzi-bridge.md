# R938. A fixed angular pole obstructs Gauss, and a moving-pole field preserves both hard collars

Use the arclength coordinate $s\in[0,L]$ and $y=\phi-\pi/2$ on the fixed R924 annulus. Write $U=D'$, $H(s)=\int_s^L D^{-2}$ and use the components $k,\omega,a$ in its oriented orthonormal frame. The two Codazzi equations and the Gauss equation read
$$
 (D^2\omega)_s=Dk_\phi,\qquad (Da)_s=Uk+\omega_\phi,\qquad ka-\omega^2=K(s).
$$

## The fixed-pole calculation

In the previously specified field there is a simple pole in $z=e^{iy}$ present only in the planted angular factor $G$ with parameter $3/5$. At this pole the other factors, including the finite Fourier terms, are regular. Write $\xi=y-y_*$ in a local complex angular coordinate. The coefficient $g$ of $1/\xi$ in $G$ is nonzero. The planted additions, absorbing their nonzero overall scaling into $v$, have the form
$$
 k=vG,\quad \omega=D^{-2}I G',\quad a=D^{-1}(JG+EG''),\qquad
 I'=Dv,\quad J'=Uv,\quad E'=I/D^2,\quad I(0)=E(0)=0 .
$$
The pole is independent of $s$. Real-angular Gauss implies its meromorphic continuation for each fixed $s$. The fourth-order term is $g^2(2vE/D-I^2/D^4)$. Consequently $2D^2I'E=I^2$, or $2I'E=IE'$. On a component on which $I\ne0$, $E$ cannot vanish. There $I^2/E$ is a nonzero real constant $c$, whence $I'=c/(2D^2)$ throughout the component. Both its endpoints have $I=0$, since the true zero moments give $I=0$ on both hard collars. Strict monotonicity gives a contradiction. Thus $I=v=0$, whereas the planted radial profile is positive on part of the first open spline span before its moment correction starts. This excludes an exact Gauss solution for the specified raw fixed-pole curvature field. The Cartesian end correction, accuracy of numerical approximations and the admissibility of other curvature fields require their own tests.

## Angularly resolved moment projection

Let $\Phi=(D,U,DH)^T$ and let $\chi$ be the nonnegative compact window of the previous terminal moment construction. The three functions are independent on its support. Indeed, an identically vanishing linear combination there would give $a+bU/D+cH=0$. Differentiation gives $b(DD''-U^2)-c=0$. On the positive-width portion of the actual nonquadratic quintic used there, $DD''-(D')^2$ varies: its leading coefficient for degree $d\ge2$ is $-d$ times the square of the leading coefficient of $D$. Thus $b=c=a=0$. The matrix $M=\int_0^L\chi\Phi\Phi^T$ is positive definite.

Take any compactly supported smooth $Z(s,y)$ which vanishes through order two in $y$ at the registered axis. Set
$$
 V=Z-\chi\Phi^T M^{-1}\int_0^L\Phi(t)Z(t,y)\,dt .
$$
At every actual material angle the three moments of $V$ vanish, including their differentiated versions. There are no quadrature or angular cutoffs in this identity. Real linear combinations of the following additions consequently satisfy both full-period homogeneous Codazzi equations and have zero traces on both open hard collars:
$$
 \delta k=V,\quad
 \delta\omega=D^{-2}\int_0^s D(t)V_y(t,y)\,dt,\quad
 \delta a=D^{-1}\int_0^s[U(t)V(t,y)+D(t)(H(t)-H(s))V_{yy}(t,y)]\,dt.
$$
The upper-end term of the second integrand vanishes when differentiated, and $-H'=D^{-2}$. On the terminal hard collar every prefix integral equals its full integral, so all additions there vanish for every angle. Vanishing of $V,V_y,V_{yy}$ on the axis fixes all three axial values.

For the new finite set of controls take
$$
 Z(s,y)=B(s)(1-\cos y)^2\,\frac{1-p(s)^2}{1-2p(s)\cos(y-b(s))+p(s)^2}.
$$
Here $B$ is one of the same compact radial shapes and both $p$ and $b$ vary linearly with $s/L$. The planted term uses $p=0.60+0.08s/L$ and $b=\pi/11+0.31s/L$. The four variable terms have pole radii in $[0.28,0.32]$, $[0.35,0.39]$, $[0.42,0.46]$, and $[0.49,0.53]$. In the first spline span before the window $\chi$ turns on the planted modulus is separated from every other pole at each radius and its numerator is nonzero there. Thus $\delta k$ really has angular modes of arbitrarily large order on an open radial interval. Its pole travels with $s$. The integrals in $\omega$ and $a$ are over the earlier pole locations and their angular derivatives. The separable fixed-location Laurent calculation above does not apply to this construction. The remaining Gauss equation is an actual equation to solve.

## The registered whole shell

Use the same publicly measured 32-coordinate axial state, open collars, material, other two shoulders, insertion controls and stationary marked shell. In the numerical world each angular prefix integral is a fixed composite Gauss sum. The moment solve uses these same positive quadrature weights at the same angles. The code retains the largest terminal residual over the values and the first four ordinary angular derivatives. The finite quadrature and the smooth axial fit incur new approximation errors. The first 24 variable coefficients retain the axial fit directions, and the 12 existing off-axis directions remain present. Four of those 12 acquire the nonseparable moving-pole additions. The planted term acts throughout the search.

At each requested real material angle the actual Cartesian surface is evaluated by its radial rigid-motion recurrence, its endpoint correction and its quintic radial interpolation. Its first and second angular derivatives use the differentiated pole values, the same three-moment solve and the angular derivatives of the rigid motions. These operations define a periodic surface at arbitrary angles. The algorithm measures the three actual Gram entries, open-pose and Gauss residuals, all registered physical observations on both independent meshes and changes of the other two shoulders. An exact whole-shell embedding and a continuous reach estimate remain open.
