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

## A test against all rotational radii and material phases

The angular test also eliminates the unknown function $p$ altogether. It uses two data from the physical surface, $T$ and a scalar measure of the variation of its conformal factor. For any real $c$ put
$$
 H_4=\left[\frac1{2\pi T}\int_X T^2|\nabla_Iv|^2
 \left|-\log(T^2|\nabla_Iv|^2)-c\right|^4\,dA\right]^{1/4}.
$$
This is the normalized flat canonical $L^4$ norm of $2h-c$. Keep $\gamma,d$ from (1) and set
$$
 b_0=2\pi^2/T^2+m^2,\qquad b_1=4\pi^3/T^3+m^2\pi/T .
$$
If any rotational metric in any boundary-preserving registration has relative error at most $\epsilon$, then
$$
 |M_m|\le \frac T2
 \left\{b_0[-\log(1-\epsilon)+d+d^2]
 +\sqrt{1+d}\,H_4
 \left[b_0d+\gamma\left(\frac{Tb_1}{\pi}
      +m b_0\max(1,(1+\gamma)T/\pi)\right)\right]\right\}. \tag{3}
$$

Indeed, $F$ has singular-value ratio at most $1+\gamma$. The inverse coordinate map from the canonical cylinder to the material cylinder has the same distortion. The pullback of the flat material metric has conductivity $(DF\,DF^{\mathsf T}/\det DF)\circ F^{-1}$ with the same eigenvalue bounds as $A$. The inverse radial coordinate and inverse angle minimize its respective Dirichlet and free degree-one energies. Thus the preceding reflection argument applies in the opposite direction, giving $\|j^{-1}-1\|_{2,\rm can}\le d$ for the inverse normalized Jacobian evaluated at the inverse image. In particular,
$$
 \mathbb E_D|\log j|\le d+d^2,\qquad
 \|2h(F)-c\|_{2,D}\le\sqrt{1+d}\,H_4 .
$$
The first estimate uses $\mathbb E_{\rm can}j^{-1}|\log j^{-1}|$. The second follows by Hölder after changing variables.

Let $B=\Delta\psi$ and write $B_0(z,u)=B(rz,u+\delta)$, choosing $\delta$ as the mean of $a-u$ on the material cylinder. The two averages satisfy
$$
 \begin{split}
 \mathbb E_{\rm can}(2h-c)B
  &= \mathbb E_D(2h(F)-c)\big[(j-1)B(F)+B(F)-B_0\big]\\
  &\quad+\mathbb E_D[\log(s/p(z)^2)-\log j]B_0 .
 \end{split}
$$
The radial summand $\log(p(z)^2/r)-c$ has zero integral against $B_0$ at each $z$. Now $|B|\le b_0$, $|B_t|\le b_1$, $|B_a|\le m b_0$. The normalized material $L^2$ errors of $t-rz$ and $a-u-\delta$ are at most $\gamma T/\pi$ and $\gamma\max(1,T_*/\pi)$ by the preceding Dirichlet and Neumann estimates. Using $T_*\le(1+\gamma)T$ proves (3). The true scalar $H_4$ concerns the physical surface. Numerical use still requires control of its true capacity field.

One can also remove the unknown material metric from (2). Take $C_-=4\pi^2/E_\alpha$, $C_+=E_w$. In the two gradient estimates use any verified Dirichlet and free Poincaré constants of the physical surface. For example, in a known parametrization on $[0,L_0]\times S^1$ suppose its area density is at most $s_0$ and its conductivity is at least $a_0\,{\rm Id}$. Then
$$
 \big||\widetilde M_m|-|M_m|\big|\le
 \frac{\|K\|_{L^2(dA)}}{2\pi}\sqrt{s_0/a_0}
 \left[L_0\sqrt{E_w-C_-}
   +m\max(1,L_0/\pi)\sqrt{E_\alpha-4\pi^2/C_+}\right] .
$$
The constants refer to the known physical parametrization independently of the unknown rotational registration.

## Computing an upper bound without a true capacity derivative

Work entirely in a known physical chart on $D_0=[0,L_0]\times S^1$. Suppose $\mu^2{\rm Id}\le I\le\Lambda^2{\rm Id}$, the conductivity eigenvalues are in $[1/\kappa,\kappa]$, and the physical area is at most $A_0$. One may take $\kappa=\Lambda/\mu$, or use sharper separate bounds on the anisotropy. Then $L_0/\kappa\le T\le\kappa L_0$. Write
$$
 q=\frac{\kappa-\kappa^{-1}}{\kappa+\kappa^{-1}}.
$$
Choose $0<\theta\le1$ with $q18^\theta<1$ and define $p_0$ by $1/p_0=(1-\theta)/2+\theta/4$. Put $a_0=p_0/2-1>0$ and $C_0=[L_0(1-q18^\theta)]^{-1}$. For every $\beta>0$, choose $c=-\log\beta$ in (3). Then
$$
 H_4^4\le(4/e)^4
 \left[\frac{\beta A_0}{2\pi T}
 +\frac{\beta^{-a_0}}{a_0^4}\frac{\Lambda^2L_0}{T}
 \left(\frac{TC_0}{\mu}\right)^{p_0}\right]. \tag{4}
$$
All constants here concern the known chart. They can be poor on a highly distorted chart. The true modulus in (3) and (4) can be bounded on the preceding interval or the narrower trial-energy interval $[2\pi/E_w,E_\alpha/(2\pi)]$.

For the proof, the gradient projection on the doubled rectangle has $L^2$ norm one. The $L^4$ bound 18 also holds on complex vector fields: the real scalar multiplier bound for each $H_\omega$ extends to complex scalars by averaging the fourth powers of its real projections over a constant phase, and the same component estimates apply. Interpolation yields $\|\Pi\|_{L^{p_0}\to L^{p_0}}\le18^\theta$. After odd reflection of $v-z/L_0$, the vector field $b=dv$ satisfies
$$
 b=dz/L_0+\Pi\bigl[{\rm Id}-2A/(\kappa+\kappa^{-1})\bigr]b.
$$
The multiplier in brackets has norm at most $q$. Its Neumann series gives $\|dv\|_{L^{p_0}(D_0),\mathrm{avg}}\le C_0$. Now let $\omega=T^2|\nabla_Iv|^2$. On $x\le1$, $x|\log x|^4\le(4/e)^4$. On $x\ge1$, $x|\log x|^4\le[4/(ea_0)]^4x^{1+a_0}$. Use these at $x=\omega/\beta$, together with $\omega\le T^2|dv|^2/\mu^2$ and $dA\le\Lambda^2 dz\,du$, in the defining integral for $H_4$. This proves (4).

Consequently (3), (4) and the two trial-energy corrections can be applied without a computed true harmonic potential. They require verified bounds in one explicit physical chart, energies and signed moments of the explicit trial fields, and a bound on the physical integral of $K^2$. All of these are integrals or pointwise inequalities on the given surface and its prescribed test functions.
