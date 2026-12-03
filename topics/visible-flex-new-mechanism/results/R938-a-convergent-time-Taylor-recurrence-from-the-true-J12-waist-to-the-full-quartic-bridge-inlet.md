# A convergent time series from the finite J12 waist to its complete quartic outlet

For the physical J12 waist and \(p(t)=1+t^4/64\), the genuine mass fields \(C\) and \(Z=Y/(p^2q)\) have a convergent series in \(s=t^2\) on the complex disk \(|s|<1/5\). This includes the whole certified physical shoulder and its bridge collar, \(0\le t\le T_B<0.355\), where \(T_B=5882007452315891/18014398509481984+\operatorname{binary64}(0.028)\). Their coefficients are finite trigonometric polynomials determined algebraically from the marked waist. The following construction gives explicit angular and time truncation bounds for future comparisons to that same inlet.

Put \(p=1+s^2/64,\ a=\sqrt3/(8\sqrt p),\ b=3s^2/512,\ \gamma=3s/(64p)\), taking the square root positive at zero. On the \(\pi\)-periodic mass circle let \(\mathcal P\) be the zero-mean primitive of the nonconstant Fourier modes. Write \(R=C+Z,\ S=C-Z,\ J=\langle C\rangle,\ h=-b\mathcal P(RS)\). Changing physical time in the [true mass equations](R938-an-analytic-mass-strip-and-all-original-arclength-derivatives-at-the-genuine-J12-outlet.md) gives
\[
 C_s=-h C_x-Ja Z_x+b RS C,\qquad
 Z_s+\frac{Z}{2s}=-h Z_x-Ja C_x-\gamma Z+b RS Z .
\]
The singular term fixes the regular solution at the origin. Expand in powers of \(s\), without factorials. Start with
\[
 C_0=9/25+(16/25)F_{12}(2x-\pi)^2/1156,\qquad Z_0=0.
\]
For every \(j\ge0\) read the coefficient of order \(j\) on each right hand side. Division by \(j+1\) gives \(C_{j+1}\) from the first line; division by \(j+3/2\) gives \(Z_{j+1}\) from the second. All operations use previous coefficients, true angular derivatives and the exact mean. In a real sine/cosine basis every scalar coefficient lies in \(\mathbb Q(\sqrt3)\). The support of time coefficient \(j\) has physical mass-angle frequencies
\[
 |k|\le 44[1+2\lfloor j/3\rfloor],\qquad k\in2\mathbb Z.
\]
The waist has largest frequency 44. The scalar angular mean adds no frequencies in a transport term. Every triple angular product, including the nonconstant transport, carries an \(s^2\) factor. For \(i_1+i_2+i_3=j-2\), the three support bounds sum to at most \(132+88\lfloor(j-2)/3\rfloor=44+88\lfloor(j+1)/3\rfloor\). This proves the stated bound by induction. One may therefore compute any prescribed initial set of time coefficients without aliasing by finite exact convolutions.

## Complex-time estimate

First project the full equations on a finite symmetric set of Fourier modes, evaluating products before the final projection. The finite systems have regular holomorphic solutions at zero. To see this, for a proposed pair holomorphic on a small disk denote the two nonsingular right hand sides by \(F_C,F_Z\). Use the integral map
\[
 (C,Z)\longmapsto
 \left(\rho+s\!\int_0^1 F_C(\theta s)\,d\theta,\quad
             s\!\int_0^1\sqrt\theta\, F_Z(\theta s)\,d\theta\right).
\]
Its polynomial right hand side is locally Lipschitz at fixed spectral dimension. On a ball about \((\rho,0)\) it maps into the ball and is contractive when the time disk is small enough. The second component satisfies \(Z_s+Z/(2s)=F_Z\). This argument needs no lower cutoff in complex time.

Along any ray \(s=r e^{i\psi}\) use
\[
 N=\sum_{k\in2\mathbb Z}e^{\lambda|k|}\max(|R_k|,|S_k|),\qquad
 H=\sum |k|e^{\lambda|k|}\max(|R_k|,|S_k|).
\]
The singular terms for the two invariants are \(\mp(R-S)/(4r)\) along this ray. They are a real cooperative pair for every \(\psi\), and have nonpositive upper radial derivative of the maximum of the two moduli for each mode. At a tie this holds for both active components. At a jointly zero mode the singular terms vanish. The regular coupling is estimated by \(|\gamma|N\). Complex angular advection costs strip width, including the mean speed \(Ja\); the smallest nonzero \(|k|\) equals two. The submultiplicative weights and componentwise triangle inequality give
\[
 D_r^+ N\le |\gamma|N+|b| N^3+
       \big[\lambda'(r)+|J||a|+|b|N^2/2\big]H .
\]
Taking the zero mode in the first equation and integrating the transport term in \(x\) gives \(J_s=b\langle RS\rangle J,\ J(0)=1\), also in the finite projections.

Use \(\lambda(0)=.1\) and
\[
 \lambda(r)=.1-.235r-\frac{65^2 r^3}{1024}.
\]
The finite-waist estimate gives \(N(0)<60\); a spectral projection can only decrease it. For \(r\le1/5\) we have \(|p|\ge1-r^2/64\), \(|a|<.217\), \(\int_0^r|\gamma|\,d\tau\le 3r^2/[128(1-r^2/64)]<.001\), and \(\int_0^r |b|\,d\tau=r^3/512\le1/64000\). Bootstrap \(N\le65\). The mean identity gives \(|J|\le\exp(65^2/64000)<1.07\), so \(|J||a|<.235\). The coefficient of \(H\) is nonpositive. Integrating the scalar cubic inequality after removing the linear factor now gives
\[
 N\le \frac{60e^{.001}}{\sqrt{1-2\cdot60^2 e^{.002}/64000}}<65 .
\]
Since \(\lambda(1/5)>.019\), this strict improvement holds up to \(r=1/5\), independently of the ray and mode cutoff. The finite-dimensional holomorphic ODE continues at nonzero radii as long as the coefficients stay bounded. Continuing its germ from zero on successively larger disks therefore gives the stated uniform bounds on every closed subdisk. The coefficient support recursion stabilizes at each order. Alternatively, compactness on smaller space and time disks and passage to the products gives the unique regular analytic solution. On real \(s=t^2\) its continuous marked data and bounded angular derivatives identify it with the genuine natural solution by real uniqueness in the cited mass theorem.

## Explicit endpoint accuracy of the time expansion

Let \(\|f\|_\sigma=\sum_{k\in2\mathbb Z}|\widehat f_k| e^{\sigma |k|}\) at \(\sigma=.019\). For \(H=C,Z\), Cauchy's integral formula at radii tending to \(1/5\) gives \(\|H_j\|_\sigma\le65\cdot 5^j\). Indeed one may sum the coefficientwise Cauchy estimate *after* integrating the absolute values around a common time circle, since their weighted sum is bounded there by 65. Hence for \(0\le t\le T_B\), \(\tau=5t^2<.631\),
\[
 \left\|H(t^2)-\sum_{j=0}^d H_j t^{2j}\right\|_\sigma
 \le \frac{65\,\tau^{d+1}}{1-\tau}.
\]
For any prescribed order \(h\ge1\), the corresponding uniform real mass-angle derivative error is at most this same right hand side multiplied by \([h/(e\sigma)]^h\). This bounds truncation of the genuine fields. A numerical implementation must additionally enclose its finite coefficient arithmetic. The derivative variable in this estimate is \(x\); comparison with a released polynomial at fixed physical \(u\) must still carry the coordinate primitive, its inverse or an independently certified physical contour, and the normalized component formulas. The time estimate by itself does not validate an attached annulus or disk.
