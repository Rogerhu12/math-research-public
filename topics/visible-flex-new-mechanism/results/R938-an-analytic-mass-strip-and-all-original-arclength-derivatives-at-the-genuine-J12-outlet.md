# A uniform analytic mass strip for the genuine J12 shoulder and derivatives in the original arclength

On the entire interval $0\le t\le T_B$, where $T_B=5882007452315891/18014398509481984+\operatorname{binary64}(0.028)<0.355$, the **genuine** J12 invariants extend analytically to $|\operatorname{Im}x|\le0.092$ in the normalized turning-mass coordinate $x$. Their weighted Fourier norm is at most $61$ there. This assertion uses the original finite J12 waist, the given quartic $p=1+t^4/64$ and its natural Cauchy solution. It applies to the continuum solution independently of any finite bridge input.

## A modewise estimate with no derivative cost from the constant transport

Write $v=p'$, $q=\sqrt{p''/p}$, $B=vp''$, $D=(\log(p^2q))'$, and $Z=Y/(p^2q)$ for $t>0$. Use $R=C+Z$, $S=C-Z$, $J=\langle C\rangle$ on the $\pi$-periodic mass circle. The true mass equations give
\[
 (\partial_t+(h+Jq)\partial_x)R=-D(R-S)/2+BRS\,R,\qquad
 (\partial_t+(h-Jq)\partial_x)S=D(R-S)/2+BRS\,S ,
\quad h=-B\partial_x^{-1}(RS-\langle RS\rangle).
\]
The primitive has zero mean. Both invariants start from the same real density
\[
 \rho(x)=9/25+(16/25)F_{12}(2x-\pi)^2/1156,\qquad
 F_{12}(\psi)=\sum_{|j|\le 11}(12-|j|)e^{ij\psi}.
\]
For $t>0$, $D=1/t+3v/(2p)>0$. For real evolving states $J$ is real. Put
\[
 N_\lambda=\sum_{k\in 2\mathbb Z}e^{\lambda|k|}
              \max(|R_k|,|S_k|),\qquad
 H_\lambda=\sum_{k\in2\mathbb Z}|k|e^{\lambda|k|}\max(|R_k|,|S_k|).
\]
First use a symmetric finite Galerkin projection. At a maximizing component for each $k$, the cooperative $D$ term has nonpositive upper radial derivative, including at a tie. If both coefficients vanish, both damping terms vanish. The multiplier $\pm ikJq$ has zero radial derivative. The remaining convolutions are bounded using $e^{\lambda|k|}\le e^{\lambda|j|}e^{\lambda|k-j|}$. Since the smallest nonzero $|k|$ is two, $\|h\|_\lambda\le BN_\lambda^2/2$. Therefore the upper Dini derivative satisfies
\[
 N_\lambda'\le BN_\lambda^3+(\lambda'+BN_\lambda^2/2)H_\lambda .
\]
The zero-mode subtraction has norm at most one in this Fourier norm. The term $Jq$ consequently consumes none of the strip even where the mass circle turns quickly.

Take $\lambda(0)=1/10$. All coefficients of $F_{12}(\psi)^2$ before the shift by $\pi$ are nonnegative and symmetric. The identity $F_{12}(-2i\lambda)=(\sinh(12\lambda)/\sinh\lambda)^2$ gives
\[
 N_{1/10}(0)\le .36+\frac{1.28}{1156}
        \left(\frac{\sinh(1.2)}{\sinh(.1)}\right)^4 <60.
\]
Indeed $\sinh(.1)>.1$ and $\sinh(1.2)<1.52$ by the first five odd Taylor terms with the remaining tail bounded by $(1.2)^{11}/[11!(1-1.2^2/(12\cdot13))]$. Set $\lambda'=-61^2 B/2$. As long as $N_\lambda\le61$ we have $N_\lambda\le60/\sqrt{1-2\cdot60^2\int_0^t B}$. Here $\int_0^tB=v(t)^2/2=t^6/512<4\cdot10^{-6}$. This gives $N_\lambda<61$ by continuation, uniformly in the truncation, with $\lambda>0.0925$.

For completeness start the finite systems at time $\delta>0$ with the projected real waist and extend them constantly to $[0,\delta]$. The bounds just proved hold with the same $\lambda$ lowered from its value at zero. On each smaller strip all angular derivatives are bounded. For $P=R-S$ the equation for $P_t+DP$ on a smaller strip has norm $O(t)$, since $q=O(t)$, $B=O(t^5)$ and both fields and their angular derivatives are uniformly bounded. Its nonnegative integrating factor gives $P=O(t^2)$ uniformly; thus $DP=O(t)$ and the time derivatives are bounded. Compactness of the weighted Fourier inclusion into each smaller strip, equicontinuity of the coefficients and a diagonal subsequence give a genuine solution up to the full $T_B$. Products and a fixed number of derivatives converge on successively smaller strips. The limit has $Z=O(t^2)$, $Y=O(t^3)$, and $R,S\to\rho$ at the waist. Fatou's lemma gives the claimed norm bound.

This is the original marked solution. Indeed, comparing two real $C^1_x$ solutions with bounded first derivatives and the same continuous waist values, the speed difference is bounded by $c(B+q)\max(\|\Delta R\|_\infty,\|\Delta S\|_\infty)$. The reaction other than the nonexpanding $D$ coupling is locally Lipschitz with constant $cB$. The maximum principle and Grönwall from $\delta$ followed by $\delta\downarrow0$ imply uniqueness in this class. The regular natural J12 solution belongs to it. Thus the strip estimate concerns the same solution used for the certified [original-material outlet](R938-a-certified-full-original-material-J12-rim-after-the-quartic-bridge-collar.md).

## A true strip for the original-material shape and the role of the finite reference

Both real invariants stay in $[.36,12.01]$ by the constant lower comparison and the upper scalar equation $M'=BM^3$, using $\max\rho<12$. The real mean solves $J'=B\langle RS\rangle J$, $J(0)=1$, so $1\le J<1.001$. Define $U(0)=0,\ U_x=C/J$ and $U(x+\pi)=U(x)+\pi$. On the line $x-is$, $s=1/100$, Taylor's theorem along the vertical segment gives
\[
 -\operatorname{Im}U(x-is)
 \ \ge\ \frac{s}{J}\left(.36-\frac{s^2}{6}
           \sup_{|\operatorname{Im}z|\le s}|C''(z)|\right)>1/384.
\]
In fact the second derivative is bounded by $61\cdot4/[e^2(.092-s)^2]<5200$, by the Fourier estimate above. The corresponding upper contour follows by reflection.

For $(\ell,m,n)=(1/(pC),q Z/C,p''(Z^2/C-C))$ at original material $u=U(x)$, change variables in each genuine Fourier coefficient first. The complete numerator in the integral, including the real Jacobian, is
\[
 (G_\ell,G_m,G_n)=\frac1J(1/p,\ qZ,\ p''(Z^2-C^2)).
\]
No inverse material map or $1/C$ at complex $x$ is needed. The vertical side integrals cancel by periodicity and analyticity. With $b=1/384$, the coefficients at physical frequencies $2j$ satisfy $|\widehat f_j|\le M_f e^{-2|j|b}$, with $M_\ell=1/(pJ)$, $M_m=61q/J$, $M_n=2\cdot61^2p''/J$. The real values and every finite-order original-material derivative therefore have absolutely and uniformly convergent Fourier representations. In particular the true endpoint is a smooth full-circle input in the $C^2_u$ norm used by the free-meridian equations.

For a more quantitative comparison let bars denote a single saved finite mass field at a fixed time. Suppose the already certified $V,d$ give $|\Delta R|,|\Delta S|\le V$ on the real mass circle and $|\log(J/\bar J)|\le d$. Then $|\Delta C|,|\Delta Z|\le V$ there. At $|\operatorname{Im}x|=s<\lambda=.092$, the three-lines theorem gives
\[
 E_H(s)=V^{1-s/\lambda}
 \left(61+\sum_k|\bar H_k|e^{\lambda|k|}\right)^{s/\lambda},
 \qquad H=C,Z .
\]
Apply it to each half-strip of the periodic function $H-\bar H$; the real-axis case $V=0$ gives identical analytic functions. All finite coefficient sums here are at this single terminal time. Write $M_{\bar C}(s)=\sum|\bar C_k|e^{s|k|}$. Define
\[
 \epsilon_{\rm height}(s)=
 \frac{s}{\bar J}\left[e^dE_C(s)+(e^d-1)M_{\bar C}(s)\right],
\]
or replace $sE_C(s)$ by $\int_0^s E_C(y)\,dy$ when $E_C$ is increasing. This bounds the difference of imaginary parts of the two primitive maps, since each map is real at $y=0$. A certified lower height $\bar b(s)$ of the finite primitive gives the genuine contour height $b_s=\bar b(s)-\epsilon_{\rm height}(s)$ wherever positive. The proof uses only the stored contour heights, the final true comparison budget and endpoint coefficients.

Finally let $P$ be any one released explicit polynomial and $e=\|f-P\|_{\infty,\mathbb R}$ an available directed upper bound. For any $0<r<b_s$ a boundary bound on the complex physical strip $|\operatorname{Im}u|\le r$ is
\[
 A_f(r)=M_f\!\left(1+\frac{2}{e^{2(b_s-r)}-1}\right)
          + |P_0|+\sum_{j=1}^K |P^{\mathrm{one}}_j|e^{2jr}.
\]
One can use the fixed universal $b$ when the sharper certified heights are unavailable. These sums prove actual analyticity of $f$ in the original complex material coordinate, via its coefficients. Three lines in this second strip followed by Cauchy's estimate on a disk centered on a real original label gives, for every $0<y<r$ and positive integer $h$,
\[
 \|\partial_u^h(f-P)\|_\infty
       \le h!\,y^{-h}\,e^{\,1-y/r} A_f(r)^{\,y/r}.
\]
Here $e$ in the last expression denotes the stated error, not Euler's number. For positive $e$, one may minimize over $y$, or take $y=h r/\log(A_f(r)/e)$ when this lies strictly between $0$ and $r$. This converts a uniform value certificate into a first- and second-derivative **error** for precisely the same physical polynomial. Its numerical size must be evaluated before using it as a junction allowance. The result pays no new Cauchy or earlier Fourier evolution and makes no assertion about closure of the remaining positive cap.
