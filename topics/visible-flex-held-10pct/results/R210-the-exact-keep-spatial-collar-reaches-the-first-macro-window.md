# R210. The exact keep spatial collar reaches the first macro window

The arclength-normalized spatial curve, signed transverse field and complete Euclidean two-jet of R208 extend to an exact, periodic, embedded isometry of the original keep cap metric c9ab1417 on
$$
 57/200\le r\le R,\qquad \theta\bmod 2\pi .
$$
Here $R$ is the exact signed binary64 radius of R205. The material width $R-57/200$ exceeds .00999999999999998. This is the same spatial solution as R208, with both frame and position fixed on the actual normalized c434b384/3fc5c41a rim. All angular Fourier–Galerkin truncations of the equivalent analytic shape system below exist on the stated interval. They converge as a whole sequence. Reconstructing the second form from these truncations gives convergence in the original, unprojected Gauss and Codazzi equations. The spatial annulus still requires connection to the remaining inner cap and the opposite physical shoulder.

## Equivalent real-time shape evolution

Use R208's conventions $n=II_{\theta\theta}/r<0,\ m=II_{r\theta},\ x=\log(r/R),\ q=rE_r/(2E),\ c=d\psi/d\theta$, with raw material angle $\psi$. Set $f=\log(-16n),\ v=m/n,\ k(f)=256q e^{-2f},\ l(f,v)=(v^2+k(f))/E$. Substitution and the quotient rule in the two original Codazzi equations give
$$
 f_x=c(v f_\psi+v_\psi)+l,\qquad
 v_x=c(v v_\psi-k(f)f_\psi)+(q-1)v-vl.                         \tag{1}
$$
Conversely $n=-e^f/16,\ m=nv,\ rII_{rr}=(m^2+q)/n$ recover the exact Gauss–Codazzi system. Take increasing time $t=-x$, changing both signs on the right. All thirteen keep windows end at or below $57/200$. On the claimed real radial interval R208's unmodified regular formula applies up to the endpoint. There $0<w\le W$ since $w_x/w=(1-e^{2x})^2/(1-2e^{2x}/3+e^{4x}/5)\ge0$. The denominator is at least $8/15$; hence
$$
 E\ge1,\quad |q|\le W^2(1-(57/(200R))^2)^2/(8/15)<.000034062,\quad
 0\le t\le L=(R-57/200)/(57/200)<.035088 .
$$
The time bound uses $\log(1+x)\le x$. No angular hyperbolicity estimate or analytic continuation of a different macro coefficient is used.

## Certified infinite-frequency initial data

Let $\|u\|_s=\sum_{j\in\mathbb Z}|\hat u_j|e^{s|j|}$, $D_su=\sum |j|\,|\hat u_j|e^{s|j|}$, with raw frequencies $j$. At $s_0=.035$ the exact spatial port satisfies
$$
 \|f_0\|<.414828,\quad Df_0<.939707,\quad
 \|v_0\|<.203440,\quad Dv_0<.603508,\quad \|c\|<1.000002.       \tag{2}
$$
Here and below the functions have the full raw arclength/Frenet data of R208. In particular no finite Fourier fit of that port is substituted for its Cauchy data.

For reproducibility we give the complete norm enclosure. With R208's Laurent polynomials $P,H,Q,J$, let $A=3P'H-PH'$, $E_0=1+W^2$. The raw formulas are
$$
 f_0=\tfrac12\log(256Q/(E_0P^3)),\qquad
 v_0=E_0\mu P^{3/2}H^{-1}\big(J/\sqrt Q-A/(2Q)\big).
$$
The larger strip $s_h=.075$ has $\Re P>.0870247,\ \Re H>.0075534,\ \Re Q>9.6525\,10^{-7}$ by the exact Laurent method of R208, using the squared real interval for $\mu$ before combining the coefficients of $Q$. On it $1/4<|16n_0|<4$, and the logarithm $\log16-\frac12\log E_0+\frac12\log Q-\frac32\log P$ has imaginary part of modulus at most $\pi$, because $P,Q$ have positive real parts. Thus $|f_0|<64$. The same Laurent bounds substituted into R208's formulas give $|m_0|/\inf|n_0|<64$. Both functions are $\pi$-periodic. From the Cartesian parities $P,H,Q$ are even and $J,A$ odd, so $f_0$ uses only cosine terms and $v_0$ only sine terms.

The verifier evaluates the signed Laurent coefficients on $N=2048$ true roots of unity using common integer denominators. The unit root is enclosed by successive half-angle square roots from $\cos(\pi/2)=0$ and outward interval multiplication around the circle. All point evaluations, square roots, divisions and endpoints use directed integer arithmetic on the $2^{-128}$ grid. The trapezoid for the speed gives the true mean $\mu$, with error at most $2\sqrt{\sup|P|}\,e^{-Ns_h}/(1-e^{-Ns_h})$ by exact root-of-unity summation and contour shift. This independently gives
$$
 .295000005718783228009467390775\ \le \mu\le\
 .295000005718783228009467390776 .
$$
The exact $f_0,v_0$ values use this narrow interval. For $u=256Q/(E_0P^3)$, the interval satisfies $|b|<1/2,\ b=(u-1)/(u+1)$ at every real root. Thus $\frac12\log u=\sum_{l=0}^{63}b^{2l+1}/(2l+1)+e,\ |e|<2^{-128}$. The rational enclosure includes this explicit remainder.

For every even $|j|\le K=640$, the real or imaginary part of the complex discrete Fourier coefficient is enclosed by a direct interval root sum and a further alias error $2\cdot64e^{-(N-K)s_h}/(1-e^{-Ns_h})$. Positive and negative frequency magnitudes are both counted. The remaining all-frequency contributions are bounded with $\delta=s_h-s_0,\ g=(1-e^{-\delta})^{-1}$ by
$$
 128e^{-(K+1)\delta}g,\qquad
 128e^{-(K+1)\delta}\big((K+1)g+g(g-1)\big)
$$
for the norm and derivative norm. They are respectively below $2.391\,10^{-8}$ and $1.591\,10^{-5}$. The code rounds every retained positive exponential weight upward and uses the reciprocal of a lower Taylor sum for negative exponents. Finally $c=\mu P^{-1/2}$ has Wiener norm at most $\mu_\mathrm{hi}/\sqrt{P_{\mathrm{mean}}-\|P-P_{\mathrm{mean}}\|_{s_h}}$ by the binomial series in the Banach algebra. This proves (2).

## Uniform original-equation construction

Let $P_M$ retain all raw Fourier indices $|j|\le M$. In (1) project each complete right side after exact analytic products and use initial data $P_M(f_0,v_0)$. The equational variables in this Galerkin scheme are $f,v$; a different finite nonlinear projection in $n,m$ need not give the same finite states. Each finite-dimensional ODE has local uniqueness. On the decreasing strip $s(t)=s_0-.6t$, put $\alpha=1/5$, and bootstrap
$$
 U=\alpha\|f_M-P_M f_0\|_{s(t)}+\|v_M-P_Mv_0\|_{s(t)}\le B=1/25.
$$
Use the exact outward norm endpoints of (2) and put $F=\|f_0\|_{s_0}+B/\alpha,\ V=\|v_0\|_{s_0}+B,\ C=\|c\|_{s_0}$. On this ball $F<.614829,\ V<.243441,\ \|k\|\le K_*=256\sup|q|e^{2F}<.030001,\ \|l\|\le V^2+K_*=\ell_*$. By submultiplicativity the coefficient of the weighted derivative of the unknown increments is bounded by
$$
 A_*=C\big(V+\max(\alpha,K_*/\alpha)\big)<.443441.
$$
Indeed the coefficient of the $f$-derivative is $C(\alpha V+K_*)$ and that of the $v$-derivative is $C(\alpha+V)$. The decreasing weight supplies $-.6$ times exactly the weighted derivative of the increments. The other terms are bounded by
$$
 D^+U\le C[(\alpha V+K_*)D_{s_0}f_0+(\alpha+V)D_{s_0}v_0]
 +\alpha\ell_*+(1+\sup|q|)V+V\ell_*<.624594 .
$$
The estimate holds for the upper Dini derivative at vanishing Fourier coefficients as well. Hence $U\le.021916<B$ through the entire interval; no finite projected solution can leave the ball or blow up there. This bound is simultaneous for all $M$, and $s(t)>.013947$.

For clarity, fix $\gamma=.002$ and observe differences at $s(t)-2\gamma$. The Wiener derivative of a solution at $s(t)-\gamma$ is bounded by $F/\gamma$ and $V/\gamma$ for the two components since $j e^{-\gamma j}\le1/\gamma$. The entire unprojected right side has weighted norm at that strip below $R_*=81.523$ by $A_*(\alpha F+V)/\gamma+\alpha\ell_*+(1+\sup|q|)V+V\ell_*$. Omitting modes $j>M$ in absolute value therefore leaves a residual bounded at the observation strip by $R_*e^{-\gamma(M+1)}$.

For states $Y,Z$ on the same ball, write $d=\alpha\|Y_f-Z_f\|+\|Y_v-Z_v\|$. Differences of derivatives on the right of (1) cost at most $A_*$ times the weighted derivative of the difference, and are absorbed by the shrinking strip. For the remaining terms use $\|k(Y_f)-k(Z_f)\|\le 2K_*d/\alpha$ from the exponential integral identity. Coefficient differences times the differentiated comparison state and all zeroth-order differences contribute at most
$$
 B_*d=\left[
 C\{(\alpha+2K_*/\alpha)F/\gamma+V/\gamma\}
 +(\alpha+V)(2V+2K_*/\alpha)+1+\sup|q|+\ell_*
 \right]d,\qquad B_*<276.865.
$$
Taking $M\le M'$, the initial difference costs at most $2(\alpha\|f_0\|+\|v_0\|)e^{-\gamma(M+1)}$. Integrating the resulting scalar inequality, including both omitted right sides, proves for all times
$$
 \alpha\|f_M-f_{M'}\|_{s(t)-2\gamma}+
 \|v_M-v_{M'}\|_{s(t)-2\gamma}
 \le 153663\,e^{-.002(M+1)}.
$$
In particular the complete sequence converges uniformly on a fixed strip of width .009947. On every slightly smaller strip its derivatives and right sides converge uniformly, using the positive strip gap. The projected ODE integral identity passes to its limit. The same difference estimate with zero residual gives uniqueness among solutions in the bounded analytic class. At the rim this limit also agrees with R208: on a common smaller angular strip two analytic solutions with the same data are unique by the local derivative-loss difference estimate (or its identical short-time version where the derivative bounds and strip are those of the two solutions). Restarting local analytic Cauchy uniqueness at each radius shows analyticity in radius through the open interval, and up to the endpoint from its cap side using the continuing regular formula.

The projection residual for $f_M,v_M$ tends to zero. In the identities for $n_M,m_M$, the two residuals are multiplied and combined by the Jacobian of $(f,v)\mapsto(n,nv)$, whose Wiener norm is bounded uniformly by the same ball. Their two complete **unprojected Codazzi residuals** tend to zero on the smaller strip, and the Gauss identity for $II_{rr,M}$ holds exactly there. This establishes actual full-angle convergence for the Cauchy extension. The construction leaves the inner boundary value and the remote polar continuation free.

## The actual periodic spatial annulus

The real limiting fields satisfy $.033745<|n|<.115756,\ |m|<.028181$. The exact original Gauss and Codazzi identities give the periodic spatial frame and position by radial Gauss–Weingarten integration from the genuine R208 data, as proved there. In particular $n$ never changes sign. Cap-side derivatives of position through total order two at $R$ are exactly the R208 jets.

For the entire interval, R208's rim bounds, $|X_r|=\sqrt E,\ T_x=m\nu$, and $|\nu_x|\le |m|+(|m|^2+|q|)/(|n|\sqrt E)$ give
$$
 |X_h-R(\cos\psi,\sin\psi)|<.010279,\quad
 |T_h-(-\sin\psi,\cos\psi)|<.002312,\quad \nu_z>.804231 .
$$
Thus every angular slice winds once with strictly increasing horizontal polar angle. At fixed horizontal polar angle its radius increases strictly with $r$, by the positive Jacobian $r\sqrt E\,\nu_z$. The entire stated periodic spatial annulus is embedded.

The two standalone checks are keep_wiener_rim.py (exact all-frequency boundary data, with --rim, --domain, --collar, --out) and keep_wiener_cauchy.py (the uniform Cauchy, difference and spatial bounds, with --rim for the first receipt, --raw, --geometry, --collar, --out). Use the signed R208 inputs; the Fourier code uses the existing R206 directed integer interval primitives. The two machine receipts retain the original geometry and spatial port identities.

## Published source and reproduction identities

- [keep_wiener_rim.py](../scripts/resume_980f70e5/keep_wiener_rim.py): SHA256 `b4d8ee45b78299540ad3f7663a2fbd367c952a22b53eb7c7b0f41993cc53b879`.
- [keep_wiener_cauchy.py](../scripts/resume_980f70e5/keep_wiener_cauchy.py): SHA256 `a2311622a67c072884ba369bb4b261c24256dc9348ec771abe321cf4aa436d7f`.

The generated receipts are reproduced from the R208 inputs and are not repository inputs:

- `keep-wiener-rim.json`: SHA256 `6bd677fb78821dbfd56272a8f24ab7e3b7c37375ab502f122ba81bc338e94c90`.
- `keep-wiener-cauchy.json`: SHA256 `b83386ca61ea7ce5627e9923e7bf73ebc68620be30abea32c64817fdb8d4542d`.
