# A closed C² surface with flat poles, an arithmetic family of regular modes and a global infinitesimal bend fixed on an open patch

**Proved, for a global infinitesimal bending.** There is a single closed C² embedded surface of revolution carrying a nonzero global C² infinitesimal bending which vanishes on a nonempty open set. The construction has the exact polar spectral subsequence $m=2+8j$, with regularity at both ends and zero mixed trace at the reflecting waist. It also gives an explicit high-frequency inverse on the complement of all resonant spherical harmonics. The deformation obtained in this statement is first order. The polar flattening below is logarithmic; smoothness of this example at orders above two is not asserted.

## The real embedded closed surface

Use $b>0,\ p=b_r,\ a=(1-p^2)^{1/2}$, meridian arclength $r$, $d\tau/dr=a/b^2$, and signed control $P=-b^3p_r/a^4$. The radius $b=1/w$ is recovered from $w''=Pw$, $a=(1+w'^2)^{-1/2}$, $p=-aw'$, $r_\tau=b^2/a,\ z_\tau=b^2$ (prime here is $\partial_\tau$). For positive, even $h(x)$ solving $h_{xx}=\frac14\operatorname{sech}^2x\,h,\ h(0)=1,h_x(0)=0$, introduce
$$
 \tau_x=h^{-2},\qquad \tau(0)=0,\qquad
 \alpha=5/4,\qquad P(\tau(x))=h(x)^4[1-\alpha^2\operatorname{sech}^2x].
$$
For $V=y/h$ one has $V_{\tau\tau}=h^3(y_{xx}-h_{xx}y/h)$. In particular choose $w=y_g/h$, where $y_g(0)=1,\ y_{g,x}(0)=0$ and
$$
 y_{g,xx}=[1-(\alpha^2-1/4)\operatorname{sech}^2x]y_g .
$$
Both unknowns are positive and even. For $h$, positivity and monotonicity on $x\ge0$ follow from its equation. Its Volterra equation bounds $h/(1+x)$ by Gronwall with integrable coefficient $(1+x)\operatorname{sech}^2x/4$. Consequently $h=dx+e+O((1+x)e^{-2x}),\ h_x\to d>0$. For $y_g$, compare $y_*=\operatorname{sech}x$, whose coefficient is $1-2\operatorname{sech}^2x$. The derivative of $y_*^2(y_g/y_*)_x$ equals $(2-\alpha^2+1/4)\operatorname{sech}^2x\,y_*^2(y_g/y_*)$. Positivity and then a positive lower bound on this weighted derivative for large $x$ imply $y_g\gtrsim e^x$. The coefficient differs from one by $O(e^{-2x})$; variation of constants gives $y_g,y_{g,x}=A e^x(1+o(1))$ with $A>0$ (the growing coefficient limit follows by integrating $e^{-x}(y_g+y_{g,x})$'s derivative). Thus
$$
 w\sim Ae^x/(dx),\quad w'=h y_{g,x}-h_x y_g\sim Adxe^x,\quad b\asymp xe^{-x},\quad a\asymp e^{-x}/x .
$$
The meridian has finite length at both ends. The revolving graph $(b\cos\theta,b\sin\theta,z)$ is embedded since $z_\tau>0$. At each pole its two principal curvatures $N_0=a/b,\ L_0=P(a/b)^3$ tend to zero at rate $O(x^{-2})$. In the radial graph coordinate $b$, the height slope is $a/p\to0$, its tangential Hessian is the slope divided by $b$, and its radial Hessian is the meridian curvature times a bounded factor tending to one, up to orientations. They all tend to zero. Adding the two polar points gives a genuine C² embedded sphere with zero Hessian there. Away from them it is smooth. The induced metric is the fixed rotational metric $dr^2+b^2d\theta^2$.

## Exact pole-to-pole propagation and the complement inverse

At angular frequency $m>0$ write $V=ab\,\delta N,\ Z=i b^2\,\delta M$ for the orthonormal tangential and mixed second-form variations. Linearized Gauss fixes $\delta L=-(L_0/N_0)\delta N$. The two linearized Codazzi identities $(b^2\delta M)_r=b(\delta L)_\theta,\ (b\delta N)_r=(\delta M)_\theta+p\delta L$ give $V_\tau=m Z,\ Z_\tau=mPV$. Consequently
$$
 y_{xx}+\big[(\alpha^2m^2-1/4)\operatorname{sech}^2x-m^2\big]y=0 .
$$
For $m=2+8j$, put $\ell=\alpha m-1/2=2+10j$. With $t=\tanh x$, the associated Legendre function $(1-t^2)^{m/2}\partial_t^m P_\ell(t)$ solves this equation. It is even, nonzero at zero since $\ell-m=2j$, and decays exponentially at both ends. Normalize it to $y_m(0)=1$. Then $Q_m:=b^2\delta M_m=V_\tau/(im)$ vanishes at the waist, where $V(0)=\delta N_m$.

For the scalar operator on a round auxiliary sphere with latitude coordinate $t$ and longitude $\theta$, the transformed equation has operator
$$
 {\cal L}=-\Delta_{S^2}-\alpha^2(-\partial_\theta^2)+1/4 .
$$
Its exact eigenvalues on spherical harmonics are $(\ell+1/2)^2-(5m/4)^2$. Every nonzero one has magnitude at least $(\ell+1/2)/4$, since the two factors differ from zero in quarter-integer increments. The orthogonal complement inverse therefore gains one global spherical Sobolev derivative, without small divisors, in any order. In the subspace even under $t\mapsto-t$, the resonant positive $m$'s are exactly $2+8j$. This spectral assertion concerns the scalar transformed operator; pole decay must be checked separately when recovering tensors, especially at low azimuthal frequency.

## An actual open fixed patch and convergence at the poles

Select an open longitude arc $I$ whose closure has length $<\pi/4$. Take a real smooth periodic $\psi(s)$ agreeing with $\pi/2-10\theta$ when $s=8\theta\bmod 2\pi$ on $I$, using one continuous branch there. It is the imaginary boundary value of some holomorphic $H$ smooth on the closed unit disk, by the Poisson integral and harmonic conjugation. Then
$$
 f(\theta)=\Re\!\left[e^{10i\theta}\exp H(e^{8i\theta})\right]
$$
is smooth, vanishes on $I$, and has positive frequencies only $m=10+8j$. It is nonzero, since a holomorphic function with identically zero real boundary part would be a constant and the displayed holomorphic function has a zero of order ten. It is $\pi$-periodic with zero mean and no first harmonics. Multiply each normalized regular mode above by the corresponding Fourier coefficient to obtain waist data $\delta N=f,\ \delta M=0$, with negative frequencies by real conjugacy.

Here the superposition is legitimate although $f$ need not be analytic. Write $q_m=(\alpha^2-1/(4m^2))\operatorname{sech}^2x-1$, with turning point $x_m$ in a fixed compact positive interval for $m\ge10$. On $[0,x_m]$, $y_x^2/m^2+q_m y^2$ has derivative $q_{m,x}y^2\le0$. Thus $|y_x|\le Cm,\ |y|\le Cm$. Beyond the turning point the decaying solution of $y_{xx}=m^2|q_m|y$ has one sign and decreasing absolute value, and its derivative is bounded by its value in absolute magnitude at the turn. Choose fixed $X$ so $|q_m|\ge1/4$ for $x\ge X$. Scalar comparison then gives $|y_m(x)|\le Cm e^{-m(x-X)/2}$; integrating the equation from infinity bounds $|y_{m,x}|\le Cm^2 e^{-m(x-X)/2}$. Higher derivatives on compact intervals satisfy polynomial-in-$m$ bounds from the ODE. In the tails $V=y_m/h,\ Z=(h y_{m,x}-h_x y_m)/m,\ (ab)^{-1}=O(e^{2x}),\ b^{-2}=O(e^{2x}/x^2)$ and $L_0/N_0$ is bounded. These estimates give a uniform polynomial majorant on the entire sphere for each tensor mode, which individually tends to zero at both poles. Rapid Fourier decay allows summation, giving a continuous tensor vanishing at the poles and smooth on the punctured sphere.

Near $\tau=0$, $P<0$ and the first-order real system $V_\tau=Q_\theta,\ Q_\tau=-P V_\theta$ is strictly hyperbolic. Uniqueness and finite propagation from $V=Q=0$ on $I$ give an open diamond where the entire tensor vanishes. To see the global infinitesimal embedding field without a polar holonomy assumption, write the linearized moving-frame rotation equation in the ambient trivialization of the reference immersion. Its right hand side is a continuous one-form, linear in $\delta h$, with continuous reference tangents, and vanishes at the poles. It is closed away from the poles by the linearized Gauss--Codazzi equations, and closed distributionally across them by integration around shrinking circles. On the simply connected sphere it integrates to a $C^1$ rotation field $\Omega$. The one-form $\Omega\times dF$ is then closed by the linearized torsion equation and integrates to a global $C^2$ infinitesimal bending $Y$. On the diamond $\Omega$ is constant; one ambient infinitesimal rigid motion normalizes $Y$ to zero there. Since $\delta h\ne0$, $Y$ is nontrivial.
