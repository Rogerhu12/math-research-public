# R1268. At one part per million every planar-section realization of the two exact transverse rows stays within .006 of its initial marked tube

**Proved.** Fix the initial metric and the material coordinates of R1263/R1265. Let a closed $C^2$ embedded candidate have each material transverse loop in a plane, with exact transverse and mixed coefficients. The planes, their centers, the section shapes, and their material clocks may all be chosen freely. If the longitudinal relative error is at most $\eta\le10^{-6}$ and the candidate has reach at least $.1D_0$, then some single Euclidean isometry aligns **all** its material points with the initial embedding within $5800\eta$. In particular the required displacement $.2D_0$ is impossible in this class. At $\eta=0$ there is exact marked congruence. The proof includes nonconvex sections, flat arcs, and reversing ambient orientations.

Thus continuing to flatten any planar profile at the two exact transverse coefficients cannot finish the finite physical decrease in R1265. The conclusion quantifies the need for genuine spatial transverse curves. It does not obstruct candidates in which the transverse or mixed coefficient still has a nonzero error. A final paragraph gives the corresponding bound for the moderate $B=1/256$ tube with the same analytic tangent and clock.

## The initial metric and its two independent physical stations

Use the original center arclength $s=\theta+(e/4)\sin4\theta$ of period $2\pi$, $e=10^{-4}$, instead of the curvature arclength $l$ of R1263. The change is common to the initial and candidate metrics. Write $\lambda=1+e\cos4\theta$, $B=2^{-128}$, $a=\sqrt{1-B^2}$, $V=\sqrt{1-a^2\cos^22\theta}$, and let $k$ be the reciprocal of the circular average of $1/V$. From R1258, $0<k<.018$. In a periodic Bishop frame the initial position and its metric are
$$
 F_0(s,v)=C_0(s)+\rho E_0(s)e_v,\quad
 g_0=h_0^2ds^2+\rho^2dv^2,\quad
 h_0=1-\rho\gamma_0(s)\cdot e_v,\quad
 e_v=(\cos v,\sin v),\quad \rho=.23.
$$
Here $C_0'=T_0$, $T_0'=E_0\gamma_0$, $E_{0,i}'=-\gamma_{0,i}T_0$, and $|\gamma_0|<2.001$. In particular $.539<h_0<1.461$. At the two stations $\theta=\pm\pi/4$, the components of $\gamma_0$ are $(j/\lambda)(\cos\chi,\pm\sin\chi)$ up to the order of the two rows, where $j=\sqrt{k^2+4a^2}>1.99$, $\lambda=1-e$, and
$$
 |\chi|=\arctan(2a/k)-|\psi|,\qquad
 |\psi|=\int_0^{\pi/4}\frac{k a\cos2\theta}{V}\,d\theta .
$$
Indeed these are the two components of the R1259 Bishop curvature vector, with the second component odd and the first even at the two stations. The heading integral without the factor $a\cos2\theta$ is $\pi/4$ by the normalization of $k$ and the quadrant reflections. As $(1-H)/\sqrt{1-H^2}\le1$ for $H=a\cos2\theta\in[0,1]$, the deficit is at most $k\pi/4<.015$. Also $\arctan(2a/k)>\pi/2-.01$. Thus both $\sin|\chi|$ and $\cos|\chi|$ exceed $.68$. For the two-row matrix $G$ having rows $\rho\gamma_0(s_\pm)^T$,
$$
 \sigma_{\min}(G)>.42.                                                   \tag{1}
$$
No estimate uses a derivative of $\gamma_0$. In particular the narrow change of its direction at other stations does not affect (1).

## Exact form forced by planar fibers and the two transverse coefficients

Let $F$ be the candidate. Assume $|F_v|=\rho$ and $F_s\cdot F_v=0$ everywhere. Its section plane is uniquely determined by any three noncollinear points on the section. Such points exist because a regular periodic curve cannot lie on a line. A fixed triple works in an open interval of $s$ and gives a $C^2$ plane normal there. Choose a continuous sign on the lifted interval, giving a $C^2$ unit normal $T(s)$. An origin with velocity parallel to $T$ can be found in these planes: writing their equation as $X\cdot T=p$, solve $O'=(p'-T'\cdot O)T$ starting from one of their points. Take a Bishop basis $E_1,E_2$ perpendicular to $T$ and write $F=O+EY$.

The hypotheses give $|Y_v|=\rho$ and $Y_s=f n$, where $n$ is the planar unit normal obtained by rotating $Y_v/\rho$ by a right angle. Differentiating $|Y_v|^2$ gives $f\kappa=0$, where $\kappa$ is the signed sectional curvature. At every point where $f\ne0$ there is an open rectangle on which $Y_{vv}=0$. Thus $Y=A(s)+vB(s)$ there and, at each fixed $s$, $f$ is affine in $v$ on each component of its nonzero set. No such component can be the whole circle, since that would make the closed regular section a line. The real lift of any other component has two zero endpoints, so its affine function vanishes. This proves $Y_s=0$ everywhere, including the flat arcs, without assuming strict convexity or spatial analyticity.

Translate the two coordinates of this fixed $Y$ so its circular average is zero and take $C(s)=\langle F(s,\cdot)\rangle$ as the new origin. The candidate is therefore
$$
 F=C+EY(v),\quad C'=cT,\quad T'=E\xi,\quad E_i'=-\xi_iT,\quad
 F_s=hT,\qquad h=c-\xi\cdot Y .
$$
We may orient $T$ to make $h$ positive everywhere, by immersion and connectedness. In particular $c=\langle h\rangle>0$. Everything below is on one entire lifted period, so no periodic Bishop frame for the candidate has been assumed.

## Uniform reconstruction from one part per million

First suppose $0<\eta\le10^{-6}$ and $|h^2/h_0^2-1|\le\eta$. At zero all the non-strict estimates follow by applying them for arbitrarily small positive error bounds to the same candidate. Then $|h-h_0|\le1.461\eta/(1+\sqrt{1-\eta})<\eta$, so $|c-1|\le\eta$ and $|\xi\cdot Y-\rho\gamma_0\cdot e_v|\le2\eta$. Write the real first harmonic of $Y$ as $Me_v$, and $R=Y-Me_v$. Here $M$ is a constant real two-by-two matrix for this candidate. Parseval applied to $|Y'|=\rho$ gives $\|M\|_{\mathrm{op}}\le\|M\|_{\mathrm F}\le\sqrt2\rho<.326$. By testing the first harmonic of $h-h_0$ against every unit sinusoid, whose mean absolute value is $2/\pi$, one gets
$$
 |\xi^T M-\rho\gamma_0^T|\le 4\eta/\pi<2\eta\qquad\text{at every }s.     \tag{2}
$$
For $A$ with the two rows $\xi(s_\pm)^T$, (2) gives $\|AM-G\|<3\eta$. In particular $\sigma_{\min}(AM)>.419$. Hence $A$ is invertible and $\|A^{-1}\|\le\|M\|/\sigma_{\min}(AM)<.79$. At both rows of $A$, subtract the first harmonic from the full scalar relation. This gives $\|AR\|_\infty\le (2\sqrt2+3)\eta$, whence $\|R\|_\infty<5\eta$ (with equality zero if $\eta=0$).

The initial opposite points of a section are $2\rho$ apart, so $D_0\ge .46$. The candidate reach is therefore at least $.046$. Any principal curvature of a closed $C^2$ surface of reach $r$ has magnitude at most $1/r$, by local normal sections or the two-sided tangent ball inequality. The transverse curve is a surface geodesic: its acceleration lies in its plane and perpendicular to $F_v$, hence is normal to both tangents. Thus $|Y''|\le\rho^2/.046\le1.15$ and $|R''|<1.5$. Circular integration by parts yields $\langle |R'|^2\rangle\le7.5\eta$.

Set $d(v)=\rho^2-|Me'_v|^2=2Me'_v\cdot R'+|R'|^2$. This has only frequencies $0,\pm2$. For each complex Fourier coefficient, another integration by parts bounds the first term by $2(1+|n|)\|M\|\|R\|_\infty$. Consequently $|\widehat d(0)|<10.8\eta$ and $|\widehat d(2)|<17.3\eta$ when $\eta>0$, and $\|d\|_\infty\le46\eta$ also for $\eta=0$. The singular values of $M$ differ from $\rho$ by at most
$$
 \frac{46\eta}{\rho+\sqrt{\rho^2-46\eta}}<110\eta
$$
for $\eta>0$. Its polar factor $Q\in O(2)$ therefore satisfies $\|M-\rho Q\|\le110\eta$ and $\|Y-\rho Qe_v\|_\infty\le115\eta$. In particular (2) gives $|\xi|\le(\rho\,2.001+2\eta)/(\rho-110\eta)<2.01$, and then
$$
 |\xi-Q\gamma_0|\le (2+2.01\cdot110)\eta/\rho<980\eta                 \tag{3}
$$
for $\eta>0$, with the same non-strict estimate valid at zero.

Choose an ambient isometry aligning $C_0$ with $C$ and the frame $[T_0,E_0]$ with $[T,EQ]$ at the middle of the full interval. The Bishop equations for these orthogonal frames have skew generators whose operator-norm difference is precisely $|Q^T\xi-\gamma_0|$. Variation of constants between two orthogonal propagators bounds their frame difference at arclength separation $x$ by $980\eta |x|$. Integrating $cT$ and using $|c-1|\le\eta$ bounds the center difference by $\eta|x|+490\eta x^2$. Including the actual section positions gives, for every label in the complete period,
$$
 |F-\mathcal R F_0|
 \le [\pi+490\pi^2+.23\cdot980\pi+115]\eta<5800\eta
$$
for $\eta>0$. The constructed alignment $\mathcal R$ can be orientation reversing. At zero, the fixed polar factor and middle alignment are independent of the upper error bound, so all discrepancies vanish identically. A separate such alignment can be chosen at every movie phase, as required by the material quotient. In particular $5800\cdot10^{-6}<.006<.2D_0$.

## Moderate smoothing

The same reasoning applies to the moderate-smoothing analytic initial tangent of R1267, with $B=1/256$ and $k<.24$. It needs no transfer of a previous world-tube certificate. Now $|\gamma_0|<2.016$, $h_0<1.464$, the deficit in $|\psi|$ is at most $.24\pi/4<.189$, and $\arctan(2a/k)>\pi/2-.121$. This gives $\min(\sin|\chi|,\cos|\chi|)>.55$ and $\sigma_{\min}G>.35$. The preceding proof now gives $\|A^{-1}\|<.94$, $\|R\|_\infty<6\eta$, $\langle|R'|^2\rangle\le9\eta$, $\|d\|_\infty\le55\eta$, $\|M-\rho Q\|\le125\eta$, $|\xi|<2.02$, and $|\xi-Q\gamma_0|\le1110\eta$. The final whole-position bound is $6600\eta$. If desired, the bound $k<.24$ follows directly from $\int_0^{\pi/2}dw/\sqrt{\sin^2w+B^2\cos^2w}\ge\operatorname{arsinh}(\pi/(2B))>\pi/.48$ and the definition of $k$. Both versions concern the exact two transverse coefficients and genuinely planar transverse fibers. The estimates do not use rigidity of an arbitrary common-metric embedding of the torus.
