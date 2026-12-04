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
