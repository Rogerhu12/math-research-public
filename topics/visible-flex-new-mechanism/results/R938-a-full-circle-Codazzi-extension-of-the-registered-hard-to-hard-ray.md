# R938. A full-period Codazzi extension of one registered hard-to-hard Darboux ray

Use the R924 first bridge on $[0,L]\times\mathbb R/(2\pi\mathbb Z)$ with $L=47/40$, prescribed metric $ds^2+D(s)^2d\phi^2$, $U=D'$, and the two original open Enneper collars. Let $k,\omega,a$ denote the radial normal curvature, mixed curvature and angular normal curvature in the orthonormal material frame. Their two Codazzi equations are
$$
(D^2\omega)_s=D k_\phi,\qquad (D a)_s=U k+\omega_\phi .
$$
Use the previously constructed full-period solution of these two linear equations that agrees with both prescribed second forms on their open collars. The two terminal-moment corrections for that base are given in the single-field R938 construction. Gauss imposes the additional nonlinear equation $ka-\omega^2=-D''/D$.

## Prescribing one complete ray

Set $y=\phi-\pi/2$. On $y=0$ prescribe differences $(b,o,h)$ from the base values of $(k,\omega,a)$. Assume these differences vanish on both hard collars. Take $b,o\in C^1$, $h\in C^2$ and $D>0$ of class $C^2$. These hypotheses include smooth compactly supported differences. Write
$$
H(s)=\int_s^L D(v)^{-2}\,dv,\quad B_0=b,\quad
B_1=\frac{(D^2o)'}{D},\quad
B_2=\frac{\{D^2[(Dh)'-Ub]\}'}{D}.
$$
Prescribing $\delta k,\delta k_y,\delta k_{yy}$ equal to these three functions at $y=0$ gives $\delta\omega=o$ and $\delta a=h$ there by the two initial-value integrals. Integration by parts using $H'=-1/D^2$ and the two collars gives
$$
\int DB_1=\int DB_2=0,\qquad\int DH B_2=-\int U B_0 .
$$
All radial integrals without endpoints run from $0$ to $L$.

Choose an integer $m\ge1$. A smooth function $w$ supported inside the free part can be chosen with $\int D w=0,\int U w=1,\int DH w=1/(4m^2)$. To see this, restrict to the interior polynomial interval where $K=-D''/D$ is not constant. The nonconstant polynomial $D$ has degree at least two there. If $D''$ were a constant multiple of $D$ on an open subinterval, polynomial identity would force the constant to be zero and $D$ to be affine. Its prescribed nonzero endpoint acceleration rules that out. The three functions $D,U,DH$ are independent on every such subinterval. A dependence with nonzero $U$ coefficient requires $U/D=\alpha+\beta H$. Differentiating gives $DD''-U^2=-\beta$ and then $D^2(D''/D)'=0$. A relation involving only $D,DH$ contradicts $H'<0$. For a nonnegative smooth weight supported in that interval and positive on an open part, the $3\times3$ Gram matrix is therefore positive definite. Weighting the three functions by the solution of its three moment equations supplies $w$. The executable uses a compact $C^3$ weight and records the three actual singular values and the numerical moment error.

Use the following finite Fourier polynomial for the perturbation:
$$
\begin{split}
\delta k(s,y)={}&B_0+B_2(1-\cos my)/m^2+B_1\sin(my)/m\\
 &+c\,w[3-4\cos my+\cos(2my)]+d\,w[\sin(2my)-2\sin my],\\
c={}&-\tfrac13\int U(B_0+B_2/m^2),\qquad
d=\tfrac{2}{3m}\int (U-m^2 DH)B_1 .
\end{split}
$$
The last two angular factors and their first two derivatives vanish on the given ray. Integrate the two linear Codazzi equations outward with zero perturbation at the left collar. For a nonzero angular harmonic of frequency $n$ and radial coefficient $v$, both perturbations vanish at the right end provided
$$
\int Dv=0,\qquad \int (U-n^2 DH)v=0 .
$$
The constant mode requires only $\int Uv=0$. These conditions follow by exchanging the order of the two radial integrals, including the zero integration constant for $\omega$. For frequency $2m$ the two conditions for $w$ hold by construction. For the cosines of frequencies zero and $m$, the coefficients are $B_0+B_2/m^2+3cw$ and $-B_2/m^2-4cw$. Their terminal conditions follow from the displayed value of $c$ and $\int DH B_2=-\int U B_0$. For the sine of frequency $m$ the coefficient is $B_1/m-2dw$. Its terminal condition gives the displayed $d$. Thus the perturbation vanishes throughout the right open collar by the equations there, and both prescribed open second forms are retained. All three perturbed curvature components along the entire chosen ray are exactly the original prescribed components. The trigonometric polynomial makes the angular derivatives in the two equations classical. Piecewise higher radial regularity and the stated global one-sided derivatives suffice at the $C^2$ material junctions.

Any additional function $v(s)g(y)$ with $\int Dv=\int Uv=\int DHv=0$ leaves the terminal data unchanged at every frequency of a trigonometric polynomial $g$. If its first three angular values $g(0),g'(0),g''(0)$ vanish, it also leaves the entire chosen ray, including $k,\omega,a$, unchanged. These are independent directions for reducing the other angular errors.

## Geometry and actual numerical input

The raw radial frame solves the same Darboux initial-value equation with signed inputs $k,\omega$ as the prescribed ray. Equality of these two functions on $y=0$ gives equality there of its whole raw position and frame. In particular the extension preserves any actual axial endpoint error and any exact axial endpoint closure supplied by its input. Full-angle endpoint pose, the Gauss equation, and the physical reach of the completed shell remain constraints. The code measures their numerical residuals separately.

The implemented source is the finite periodic field with $m=4$. It takes the 32 coefficients of an actual public positive shooting result. It fits three compactly supported cubic-spline corrections to its $k,\omega,a$ differences from the hard-to-hard Codazzi base. It records the maximum curvature reconstruction difference in each component. This smoothing defines the axis of the new physical input, including both open hard collars. The angular extension preserves that fitted axis in the analytic moment formulas. The reference to the measured input supplies no exact closure assumption. The executable also measures the actual radial quadrature error in both terminal integrals and the three reconstructed axial quantities for the base and for all 36 perturbations.

Twenty-four free coordinates change the three axial profiles. Twelve more combine smooth zero-moment radial functions with fixed-ray-vanishing trigonometric functions. For the uncorrected full circle, integration of $P_s=T$ and the material frame gives all endpoint positions and all nine frame components. The source differentiates each measured step of its actual finite $SE(3)$ transfer. The Gauss-row derivative uses
$$
\delta(ka-\omega^2)=a\,\delta k+k\,\delta a-2\omega\,\delta\omega.
$$
Two independent radial/angular discretizations check each proposed common direction against signed finite differences. The fitted first bridge is tested on two periodic physical nets. A proposed step must also pass the complete original assessment on the two shape models and two material nets, including the other two shoulders, full fixed R910 marked stationary surface, reference motion, both signs of the sampled ball inequalities, mixed contact tests and the four phase observations. The two endpoint amplitude coordinates and actual insertion remain genuine variables. The radial endpoint pose correction used to form the physical candidate is included in its complete six jets and its three measured Gram components. Changes which only improve the uncorrected Gauss residual or the first bridge can therefore be identified separately in the public result.
