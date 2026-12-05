# Distribution of physical area in the capacitary coordinate of a marked annulus

Let the reference annulus have metric
$$g=p(t)^2(dt^2+du^2),\qquad 0\le t\le T,\quad u\in\mathbb R/(2\pi\mathbb Z),\quad p>0.$$
For a radial parameter $q$ with metric $\lambda(q)^2dq^2+P(q)^2du^2$, one has $dt=(\lambda/P)dq$ and $p(t)=P(q(t))$. Write $A_g=2\pi\int_0^T p^2dt$. Both rims carry their original component names. Their individual phases and all interior coordinates are free in this test.

Let $h$ denote the metric of a spatial annulus. Pick any real $H^1$ function $w$ taking values $0,1$ on its two respective rims, and any rigorous lower bound $L$ on the Dirichlet energy of the $h$-harmonic function $v$ with the same boundary data. Our energy convention is $E_h(w)=\int |dw|_h^2dA_h$. Put $\bar w=\max(0,\min(1,w))$ and $D=E_h(w)-L$. The assumptions give $D\ge0$. Both $w$ and its energy are evaluated on the actual spatial surface.

Suppose there is a material registration respecting the rim components and satisfying $(1-\varepsilon)g\le h\le(1+\varepsilon)g$, with $0\le\varepsilon<1$. Define
$$k=\sqrt{\frac{1+\varepsilon}{1-\varepsilon}},\qquad
b=\frac{k-1+\sqrt{kTD/(2\pi)}}{\pi}.$$
Then the flat normalized area measure $dt\,du/(2\pi T)$ satisfies
$$\|\bar w-t/T\|_{L^2(dt\,du/(2\pi T))}\le b. \tag{1}$$
The left side uses the hypothetical registration, but the following observable uses only independently defined physical and reference data. Set $\mu=(\bar w)_\# dA_h$, $\nu=(t/T)_\# dA_g$. For every real 1-Lipschitz test $\Phi$ on $[0,1]$ with $\Phi(1/2)=0$,
$$\left|\int\Phi\,d(\mu-\nu)\right|
\le {\varepsilon A_g\over 2}
+2\pi\sqrt{T\int_0^T p^4dt}\,b. \tag{2}$$
The supremum over all these tests is the one-dimensional transport distance after balancing the mass difference at $1/2$. With $s=\mu([0,1])-\nu([0,1])$, it equals
$$\int_0^1 \left|\mu([0,z])-\nu([0,z])-s\,{\bf1}_{z\ge1/2}\right|dz. \tag{3}$$
Also let $A_f(z)=\nu([0,z])$, extended as zero below $0$ and as $A_g$ above $1$, and $M=2\pi T\|p\|_\infty^2$. For $0<d$ and $0\le z\le1$,
$$(1-\varepsilon)\big[A_f(z-d)-M b^2/d^2\big]\ \le\ \mu([0,z])\
\le(1+\varepsilon)\big[A_f(z+d)+M b^2/d^2\big]. \tag{4}$$
These conditions test the area on every side of a physical capacity level, even when the total physical area equals $A_g$. They apply separately to each proposed radial metric. One may tighten $L$ by using $\max(L,2\pi/(kT))$ under the near-isometry hypothesis. If that quantity exceeds $E_h(w)$ the capacity itself excludes the hypothesis.

## Proof and numerical use

In the unknown comparison coordinates the physical conductivity is $\mathcal A=\sqrt{\det h}\,h^{-1}$. Both its eigenvalues belong to $[1/k,k]$. Set $f=t/T$. The flat harmonicity of $f$ and the weak equation for $v$ give, for every zero-trace $\psi$,
$$\int \nabla(v-f)^T\mathcal A\nabla\psi
=-\int\nabla f^T(\mathcal A-I)\nabla\psi.$$
The operator norm of $\mathcal A^{-1/2}(\mathcal A-I)$ is at most $\sqrt k-1/\sqrt k$. Taking $\psi=v-f$ and using $\mathcal A\ge I/k$ gives $\|\nabla(v-f)\|_2\le(k-1)\|\nabla f\|_2$. Energy orthogonality similarly gives $\|\nabla(w-v)\|_2^2\le k(E_h(w)-E_h(v))\le kD$. The flat Dirichlet Poincaré inequality with constant $T/\pi$ applies to both differences. Since $E_{\rm flat}(f)=2\pi/T$ and clipping moves $w$ toward every $f\in[0,1]$, the triangle inequality proves (1).

The physical area density relative to $g$ belongs to $[1-\varepsilon,1+\varepsilon]$. Split the integral in (2) into a density change tested against $\Phi(\bar w)$ and the pointwise change of test under $dA_g$. The first term is bounded by $\varepsilon A_g/2$. The second uses (1) and Cauchy–Schwarz applied to $p^2|\bar w-f|$. Integrating by parts on the interval gives (3) because the signed measure after adding the atom has total mass zero. For (4), the flat measure of $|\bar w-f|\ge d$ is at most $2\pi T b^2/d^2$. Off this set the reference sublevels at $z-d,z+d$ sandwich the physical sublevel. Multiplying by the area comparisons gives both bounds.

With exact $h$-harmonic $w$ and its true energy as $L$, (1)–(4) retain first-order control as $\varepsilon$ decreases. A conforming trial $w$ and a dual lower energy with outward bounds give a conservative substitute without proving a pointwise approximation to the harmonic coordinate. For numerical design one can compare the full area distribution, or a few fixed smooth functions of that coordinate. In a Galerkin basis of zero-trace interior functions let $K$ be the stiffness matrix and $V$ the matrix of interior values. For a test $\Phi$, solve $Kz=V^T(\Phi'(w)dA)$, with physical quadrature understood in this finite formula. The derivative of its optimized moment is
$$\delta \int\Phi(w)dA=\int \Phi(w)\,\delta dA-\int \nabla z^T\,\delta\mathcal A\,\nabla w.$$
This formula supplies spatial directions on an existing surface. An ordinary quadrature evaluation is a finite diagnostic. A rigorous application of (1)–(4) requires bounded physical moments or sublevels, an upper energy for the chosen trial and a lower capacity on that same continuous surface.

## A mixed area test for every positive radial metric and every terminal phase

Now the conformal modulus $T$ and the full function $p$ are unknown. Both trial fields below live on the same actual spatial annulus. Let $w$ have pointwise Dirichlet traces $0,1$ on its two rims, and let $a$ be a circle angle of degree one. Thus a local real lift of $a$ can change by $2\pi$ in a circuit; $da$ is a globally defined closed one-form. There is no imposed boundary value for $a$. Write
$$
U=E_h(w),\quad 0<L\le C=\operatorname{Cap}(h),\quad E_a=E_h(a).
$$
The natural choices $U\ge C$ and $E_a\ge 4\pi^2/C$ always give $D_r=U-L\ge0$ and $D_a=E_a-4\pi^2/U\ge0$. Under comparison with any rotational metric at tolerance $\varepsilon$, necessarily
$$
T_-=2\pi/(kU)\le T\le T_+=2\pi k/L .
$$
Set
$$
b_r=\tfrac12\left[k-1+\sqrt{kT_+D_r/(2\pi)}\right],\qquad
b_a=\sqrt{1+T_+^2}\left[(2k+1)(k-1)+\sqrt{kD_a/(2\pi T_-)}\right].
$$
For every nonzero integer $m$ and bounded Lipschitz $\Phi:[0,1]\to\mathbb C$,
$$
\frac{\left|\int\Phi(\bar w)\exp(ima)\,dA_h\right|}{A_h}
\le
\frac{\varepsilon\|\Phi\|_\infty+
 {\rm Lip}(\Phi)b_r+\|\Phi\|_\infty\min(2,|m|b_a)}
 {1-\varepsilon}. \tag{5}
$$
This is a necessary condition on the actual body even if the radial metric, both interior labels, either angular orientation and the relative terminal phase may all be selected afterward. Higher harmonics or several radial tests may be used on the same physical integrals. Taking $L=4\pi^2/E_a$ works with only the two trial fields. For a certified test one needs appropriately directed integrals of the physical areas, complex moments and trial energies or independently proved substitutes. A finite Ritz calculation can motivate a candidate or a deformation.

To see why $p$ disappears, return temporarily to the hypothetical comparison cylinder and use normalized angular RMS at each fixed $t$. A zero-trace real $d$ satisfies
$$
\|d(t,\cdot)\|_{L^2(du)}^2
\le \frac{t(T-t)}{T}\|\partial_t d\|_{L^2(dt\,du)}^2 .
$$
Indeed write the evaluation as the integral of the derivative against the indicator of $[0,t]$ minus $t/T$. Apply this inequality to $w-f$, using the two gradient bounds in the preceding proof and $f=t/T$. This gives $\sup_t\|\bar w-f\|_{\rm RMS(u)}\le b_r$ for almost every level, with the usual continuous-in-$t$ trace for $H^1$ functions.

Let $v$ be the physical capacity minimizer and $T_h=2\pi/C$. With an angular orientation chosen once, $da_*=T_h *_h dv$ has period $2\pi$. It minimizes energy among closed one-forms of that period. Its orthogonality to all exact differentials follows from the weak harmonic equation for the conjugate and zero conormal derivative on both rims, since $v$ is constant there. Equivalently the cross term integrates to the boundary integral of a periodic test function against $dv$, which vanishes. Its energy is $T_h^2C=4\pi^2/C$. In the flat comparison coordinates the coefficient vector of $*_h dv$ is $J\mathcal A\nabla v$, where $J$ rotates a column $(1,0)$ to $(0,1)$. From the weighted estimate in the first proof,
$$
\|\mathcal A\nabla(v-f)\|_2\le(k-1)\|\nabla f\|_2,\qquad
\|(\mathcal A-I)\nabla f\|_2\le(k-1)\|\nabla f\|_2 .
$$
The infimum characterization of $C$ gives $1/k\le T_h/T\le k$. As the comparison angle has derivative $T J\nabla f$, the flat area-normalized gradient norm of $a_*-u$ is at most $(2k+1)(k-1)$. The difference $a-a_*$ has a single-valued lift. Energy orthogonality and $\mathcal A\ge I/k$ bound its flat area-normalized gradient norm by $\sqrt{kD_a/(2\pi T)}$.

Write $\beta=a-u$ using a consistent periodic lift. Subtract its angular average on every latitude to obtain $b(t,u)$. Circle Poincaré gives $\|b\|_2\le\|\beta_u\|_2$ on the whole flat cylinder, and angular projection gives $\|b_t\|_2\le\|\beta_t\|_2$. The fundamental theorem in $t$ followed by averaging the starting latitude gives
$$
\|b(t,\cdot)\|_{L^2(du)}
\le T^{-1/2}\|\beta_u\|_{L^2(dt\,du)}
 +T^{1/2}\|\beta_t\|_{L^2(dt\,du)} .
$$
Cauchy–Schwarz in these two terms proves $\sup_t\|b(t,\cdot)\|_{\rm RMS(u)}\le b_a$. The mean $\delta(t)$ that was removed can be arbitrary. On each reference latitude the mean of $\Phi(f)\exp(im[u+\delta(t)])$ is zero. The two uniform RMS estimates bound the difference between the true test and this zero-mean test before multiplication by the unknown radial area density $p(t)^2$. Integrate, pay at most $\varepsilon A_g\|\Phi\|_\infty$ for the density change and use $A_h\ge(1-\varepsilon)A_g$. This proves (5). Reversing orientation changes the ideal angular frequency to $-m$, whose mean also vanishes.

At exact equality, assume the capacity potential has regular level circles. Its natural coordinates $(T_h v,a_*)$ are globally conformal: $|da_*|_h=T_h|dv|_h$ and the two one-forms are orthogonal. Along every level the angular coordinate has degree one and strictly positive angular derivative for the chosen orientation. Thus this is a single coordinate cylinder. For $A(s)=\operatorname{area}_h\{v\le s\}$ a rotational reference in these coordinates would be uniquely specified by
$$p(T_hs)^2=\frac{A'(s)}{2\pi T_h}.$$
It gives the actual metric precisely when $(T_h|dv|_h)^{-2}$ is constant along each capacity level. The prescribed material angles at the two physical rims must also equal the natural angle up to the allowed constant phases. On an already rotational hard collar, constant Dirichlet data and constant radial flux per original material angle force the harmonic function to be affine in the conformal radial coordinate throughout the collar: every nonzero angular Fourier coefficient has zero value and zero first derivative on its boundary.
