# Signed curvature moments forced by a prescribed material metric tolerance

Let $I$ be the metric of the actual annulus and let $g=p(z)^2(dz^2+du^2)$ be a prescribed rotational metric on the material cylinder $D=[0,T_*]\times(\mathbb R/2\pi\mathbb Z)$. Suppose some registration, matching the boundary components, satisfies $(1-\epsilon)g\le I\le(1+\epsilon)g$. Write $F=(t,a)$ for the actual capacity coordinates in this material chart. Here $v=t/T$ has boundary values 0 and 1, $C$ is its Dirichlet energy and $T=2\pi/C$. Choose the sign of $da=*dt$ to give degree one for the chosen orientation. Additive angular origins are free.

For $m\ge1$, define
$$
 M_m=\frac1{2\pi}\int_X \sin^2(\pi v)\,e^{ima}K\,dA .
$$
Let $\gamma=\sqrt{(1+\epsilon)/(1-\epsilon)}-1$, $L=\|(\log p^2)'\|_\infty$. If $18\gamma<1$, set
$$
 d=2\gamma+\left(\frac{18\gamma}{1-18\gamma}\right)^2,\qquad
 b=-\log(1-\epsilon)+ L\frac{T_*}{\pi}(1+d)\gamma+d+d^2 .
$$
Then
$$
 |M_m|\le \frac T2\left(\frac{2\pi^2}{T^2}+m^2\right)b,\qquad
 \frac{T_*}{1+\gamma}\le T\le (1+\gamma)T_* . \tag{1}
$$
One can maximize the right side at the two ends of the modulus interval. The bound uses no curvature derivative or pointwise capacity-gradient bound. It applies to a fixed positive metric tolerance, with either sign of $K$ in any portion of the annulus. The signed geodesic curvatures of the rims are unrestricted.

## Controlling the coordinate Jacobian

Use the flat material measure on $D$ and normalize $L^p$ norms in this section by its area. Put $r=T/T_*$ and $A=\sqrt{\det I}\,I^{-1}$ in the material coordinates. Its eigenvalues belong to $[1/(1+\gamma),1+\gamma]$. Dirichlet minimization on both sides gives the stated range of $T$. The two scalar differences $w=t/r-z$ and $w=a-u$ have single-valued lifts. The first has zero values on both boundary circles. The second has natural zero total normal flux for the angle being minimized, pointwise in the weak Neumann sense. For the corresponding constant covector $e=dz$ or $du$, respectively,
$$
 \int_D dw\cdot A(e+dw)=0,\qquad \int_D dw\cdot e=0 .
$$
The second equality follows from the boundary values in the first case and angular periodicity in the second. The spectral bound $\|A^{-1/2}(A-1)\|\le\gamma/\sqrt{1+\gamma}$ gives $\|dw\|_2\le\gamma$.

For the stronger integrability used below, double the flat rectangle periodically in $z$. Reflect $w=t/r-z$ oddly at both ends and $w=a-u$ evenly. Reflect the matrix as $SAS$ with $S=\mathrm{diag}(-1,1)$. The Dirichlet and natural Neumann conditions give the extended weak equation $\mathrm{div}(A(e+dw))=0$. Its mean-zero gradient solves $dw=\Pi(1-A)(e+dw)$, where $\Pi$ is the projection onto periodic gradients. The norm of this operator on real vector fields in $L^4$ is at most $12\sqrt2<18$, independently of the rectangular aspect ratio. Here are details of the constant. For almost every unit direction $\omega$ the scalar Fourier multiplier $H_\omega$ with symbol $-i\,\mathrm{sign}(\omega\cdot\xi)$ has no nonconstant resonant mode. For a real trigonometric polynomial $f$, all nonconstant frequencies of $f+iH_\omega f$ lie in a single open half-plane. Therefore the mean of its fourth power is $(\mathrm{mean}\,f)^4$. Taking real parts and using Hölder gives $\|H_\omega f\|_4^4\le6\|f\|_4^2\|H_\omega f\|_4^2$. The normalized directional average $(\pi/2)\int\omega_j H_\omega\,d\omega$ has multiplier $-i\xi_j/|\xi|$, and its $L^4$ norm is at most $\sqrt6$ since the mean of $|\omega_j|$ is $2/\pi$. Each component of $\Pi$ is a sum of two such pairs of multipliers. The two vector components together give the claimed bound by Minkowski. Density extends the estimate to $L^4$. For $18\gamma<1$ the Neumann series for the weak equation converges in $L^4$. Uniqueness of its $L^2$ gradient identifies that solution with the actual derivative. Thus both scalar rows satisfy $\|dw\|_4\le18\gamma/(1-18\gamma)$.

Let $j=\det DF/r$. In oriented capacity coordinates it is positive with mean one. Expanding the determinant around the identity and applying both row estimates gives $\|j-1\|_2\le d$. Consequently $\|j\|_2\le1+d$ and $\mathrm{mean}(j|\log j|)\le d+d^2$. The latter follows from $x|\log x|\le |x-1|+(x-1)^2$ for $x>0$.

## Integrating signed Gauss curvature

In actual conformal coordinates write $I=e^{2h}(dt^2+da^2)$. In the material chart its area density $s$ lies between $(1-\epsilon)p(z)^2$ and $(1+\epsilon)p(z)^2$. Put $h_0(t)=\tfrac12\log(p(t/r)^2/r)$. The identity $e^{2h(F)}rj=s$ gives
$$
 2(h(F)-h_0(t))=\log(s/p(z)^2)+\log(p(z)^2/p(t/r)^2)-\log j .
$$
The actual flat cylinder average is the material average weighted by $j$. The zero boundary Poincaré inequality gives $\|t/r-z\|_2\le(T_*/\pi)\gamma$. Therefore the average of $|2h-2h_0|$ in $(t,a)$ is at most $b$. The test $\psi=\sin^2(\pi t/T)e^{ima}$ has both value and first normal derivative zero at both rims. Integrating $K\,dA=-\Delta h\,dt\,da$ twice against $\psi$ leaves $-\int (h-h_0)\Delta\psi$. The radial term integrates to zero over each full angular circle. The bound $\|\Delta\psi\|_\infty\le2\pi^2/T^2+m^2$ proves (1). The same argument applies weakly to a $C^2$ immersion with regular collars, by relative $C^2$ smoothing and convergence of the capacitance fields.

## Two actual trial fields

There is also a test using a real trial $w$ equal to 0 and 1 pointwise on the two rims and a degree-one trial angle $\alpha$. Let their actual Dirichlet energies be $E_w,E_\alpha$. Under the metric hypothesis put $k=1+\gamma$ and
$$
 C_-=\max\{4\pi^2/E_\alpha,\,2\pi/(kT_*)\},\qquad
 C_+=\min\{E_w,\,2\pi k/T_*\}.
$$
The true capacity is in this interval. If it is empty, the energy bounds already contradict the hypothesis. Otherwise define $\widetilde M_m$ by replacing $(v,a)$ with $(w,\alpha)$ in $M_m$. Then
$$
 \big||\widetilde M_m|-|M_m|\big|
 \le \frac{\|K\|_{L^2(dA)}\sqrt{(1+\epsilon)k}\,\max p}{2\pi}
 \left[\pi\frac{T_*}{\pi}\sqrt{E_w-C_-}
 +m\max(1,T_*/\pi)\sqrt{E_\alpha-4\pi^2/C_+}\right]. \tag{2}
$$
The energy excesses bound the squared $I$-Dirichlet norms of the differences from the true minimizers. Compare these norms to the flat material gradients using $A\ge 1/k$. For the angle choose a constant phase so its difference has mean zero. The Dirichlet and mean-zero Neumann Poincaré constants are $T_*/\pi$ and $\max(1,T_*/\pi)$. Finally use $dA\le(1+\epsilon)(\max p)^2 dz\,du$, Cauchy–Schwarz with the true curvature, and the Lipschitz constants $\pi,m$ of the two factors of the test. The chosen constant phase preserves its modulus. Formula (2) permits the use of any certified upper bound on $\int K^2dA$, for example from a true reach and area bound. Rigorous application to a numerical witness requires bounds on the actual trial energies, moment, and curvature integral on the same physical surface.
