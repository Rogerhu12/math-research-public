# Exact signed linear-potential term at a physical Airy face

At the R516 locked physical input the [common normal chart](2026-12-07-e68bc6c3-amplitude-two-sided-turning-chart.md) has $\mathcal V(X,z)=\mathcal V(0,z)+X\mathcal V_1(z)+O(X^2)$ on both sides. The [whole-angle normal derivative enclosure](2026-12-07-e68bc6c3-amplitude-turn-normal-derivative.md) gives $\sum_e\|\mathcal V_{1,e}\|_\infty<5321$. Here we price the entire **common homogeneous term** $X\mathcal V_1(z)$ with the two actual orientation multipliers. Its Ai–Ai residual after subtracting the co-propagating integral is zero at every pair of frequencies. Its mixed residual factors as $D_{\rm raw}T_1$, and
$$
 \|T_1\|\le\frac{2}{27J^2}\sum_e\|\mathcal V_{1,e}\|_\infty
 <\frac{395}{J^2},\qquad |j|,|k|\ge J .
$$
Thus at $J=200$ this full two-root contribution to the right factor costs less than $.009875$; at $J=11700$ it costs less than $.000002886$. The bound includes all angular differences and both frequency signs, as well as the physical trace extension across each root. It is a first-variation formula; the behavior of a variable potential away from the face is a further part of the full interaction.

## Exact kernels and finite windows

Let $m,n>0$, $a=n^{2/3}$, $b=m^{2/3}$, $u(X)=\mathrm{Ai}(-aX)$, with $X>0$ oscillatory. For the first test use $v(X)=\mathrm{Ai}(-bX)$ throughout. For the second use $v(X)=\mathrm{Bi}(-bX)$ on $X\ge0$, and $\sqrt3\,\mathrm{Ai}(-bX)$ on $X<0$. Its derivative jump is $\Delta=2\sqrt3 b\,\mathrm{Ai}'(0)$, while the first test has $\Delta=0$. With $W(u,v)=uv'-u'v$,
$$
 W'(u,v)=(n^2-m^2)Xuv+u(0)\Delta\delta_0 .
$$
Hence for every ordinary window $[-d_-,d_+]$ and $m\ne n$ the **exact finite integral** is
$$
 \int_{-d_-}^{d_+}Xuv\,dX=
 \frac{W(u,v)(d_+)-W(u,v)(-d_-)-u(0)\Delta}{n^2-m^2}.
$$
For a smooth compact cutoff it is $[-\int\chi'W-\chi(0)u(0)\Delta]/(n^2-m^2)$. Thus the boundary terms can be kept when assembling adjacent regions. Dropping finite endpoints is generally unjustified.

For a whole-line coefficient define the integral on the oscillatory side by the limit of a factor $e^{-\epsilon s}$, $s=2X^{3/2}/3$. The answer for Ai–Ai is zero. For Ai–Bi it is $b/[\pi(n^2-m^2)]$. Indeed $W$ at $+\infty$ is a bounded linear combination of the nonconstant beats $e^{i(n\pm m)s}$ with a remainder $O(s^{-1})$, and it decays at $-\infty$. Its Abel endpoint average vanishes for $m\ne n$. Finally $u(0)\Delta=-b/\pi$ from the initial values and the Airy Wronskian. The corresponding co-propagating integrals, in that same order, are zero and $(mn)^{-1/6}/[2\pi(n-m)]$. In the finite window the co-propagating integrals are $(mn)^{-1/6}/(2\pi)$ times $\int_0^{2d_+^{3/2}/3}\cos((n-m)s)ds$ or $\int_0^{2d_+^{3/2}/3}\sin((n-m)s)ds$. The difference between finite and Abel prices is consequently explicit.

After applying the R518 wave normalization $(2/3)\pi(mn)^{1/6}$, the complete mixed whole-line residual is
$$
 K(m,n)=\frac1{3(m+n)}
 \left[1-2n^{1/6}\frac{m^{5/6}-n^{5/6}}{m-n}\right],\qquad
 K(n,n)=-\frac1{9n}.
$$
This formula is for $n$ the incident, $m$ the test frequency. The extra output factor is $\cos(mS)$.

The diagonal follows directly without interchanging a coincident-frequency and a large-window limit. Differentiate the test solution with respect to its own $m$ and then put $m=n$. The exact finite integral becomes
$$
 \frac{u(0)\partial_m\Delta-
 [W(u,\partial_m v)(d_+)-W(u,\partial_m v)(-d_-)]}{2n},\qquad
 \partial_m v=\frac{2X}{3m}v' .
$$
For clarity put $A(y)=\mathrm{Ai}(-y)$ and $B(y)=\mathrm{Bi}(-y)$, with $y=n^{2/3}X$. The relevant primitive is $W_y(A,y B')=AB'-y(yAB+A'B')$ and the analogous one with $B=A$. Standard Airy asymptotics with the first correction give $AB'=-1/(2\pi)$ plus a first harmonic of twice the phase and $o(1)$, and $y(yAB+A'B')$ has only twice-phase oscillation and $o(1)$. For the equal Ai test, $AA'$ has zero constant and $y(yA^2+A'^2)=y^{3/2}/\pi$ plus twice-phase oscillation and $o(1)$. These statements also follow by inserting a common oscillatory phase shift of order $y^{-3/2}$ into the leading sine and cosine and differentiating the factor $y^{-1/4}$; the common phase shift cancels from the indicated energy products to first order. Taking the Abel endpoint in the displayed finite identities subtracts the linear co-propagating integral in the equal-Ai case. For the mixed case it gives $-n^{-4/3}/(6\pi)$ before the R518 normalization. This proves the stated diagonal entries. [Airy initial values](https://dlmf.nist.gov/9.2) · [Airy asymptotics](https://dlmf.nist.gov/9.7)

## All modes by a positive-kernel Schur multiplier

Use first a finite set of signed Fourier indices; $m,n$ denote their positive absolute physical frequencies. Let $N=3J$. The matrix $C_{mn}=1/(m+n)$ is positive semidefinite as the Gram matrix of $e^{-mt}$ in $L^2(\mathbb R_+)$. For $p=5/6$, the divided difference $L_{mn}=(m^p-n^p)/(m-n)$, extended on the diagonal, is positive semidefinite by its exact integral
$$
 L_{mn}=\frac{\sin(\pi p)}{\pi}\int_0^\infty\frac{t^p}{(m+t)(n+t)}\,dt .
$$
It follows either by subtracting the two standard positive integrals for $x^p$, or by direct substitution in them. Repeated absolute indices introduce repeated vectors in these Gram matrices.

For a Gram symbol $\langle a_m,b_n\rangle$, the Schur product with any bounded matrix $D$ has norm at most $\sup_m\|a_m\|\sup_n\|b_n\|\|D\|$ by its factorization through $D\otimes I$. The symbol $C$ has cost $1/(2N)$. The product symbol $C L$ has diagonal $(p/2)n^{-7/6}$. Multiplying its column vectors by $n^{1/6}$ yields cost at most $(p/2)N^{-7/12}N^{-5/12}=p/(2N)$. Thus the entire symbol $K$ acts on each compressed Fourier multiplication by $\mathcal V_{1,e}$ with cost $(1/2+p)/(3N)=4/(9N)$. Factor the actual output as $\cos(mS)=D_{{\rm raw},k}/(2|k|)$. This gives the asserted bound on $T_1$ independently of the finite section, hence on the full tail. The angular potential is used only through its supremum norm. No angular Fourier truncation or unproved absolute norm of a differentiated label enters the price.
