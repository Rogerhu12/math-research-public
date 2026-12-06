# Transferring the reverse material equation to the complete odd-label defect

Use the final physical R487 field with SHA-256 `27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203`, the normalized material angle $x=3\theta$ and the odd Möbius angle $y$. Let $Y(\sigma,y)=y+U(\sigma,y)$ be a real degree-one analytic trial on the main negative band in the arccos time $0\le\sigma\le\pi$. Orient its physical foot forward from the southern turning circle. This note gives explicit sufficient prices for the complete even-defect test, using the terminal material coordinate and the already chosen physical odd label.

## The complex transport price

Let $d=.035$. On this strip the exact band velocity $b$ is holomorphic in $y$ and continuous up to both turns, by the [directed chart](2026-12-06-e68bc6c3-R487-low-schur-root-bridge-strip.md). Define
$$
 E_{\rm tr}=\int_0^\pi\sup_{|\Im y|\le d}|Y_\sigma+bY_y|\,d\sigma .
$$
If $Y$ is continuous and piecewise differentiable in time, the integral with its piecewise derivative applies unchanged. The [rational square-root price](2026-12-06-e68bc6c3-amplitude-final-optical-square-root.md) allows an extra $2.22\cdot10^{-34}\sup |Y_y|$ when using its seventh rational iterate. At $\sigma=\pi$ the exact outgoing material coordinate is the holomorphic lift
$$
 X(y)= y+i\big[\log(1+ae^{iy})-\log(1+ae^{-iy})\big],\qquad a=.43.
$$
Keeping its first 160 harmonics incurs $E_{\rm top}\le 2(ae^d)^{161}/[161(1-ae^d)]<10^{-58}$ on that entire strip. Set $e=E_{\rm tr}+E_{\rm top}$.

Write $L(z)=z+3\sum h_j\sin(jz)$ for the original 96-mode odd output label, $b_0$ for three times its stored physical translation and $s=\pi(-1114+3\sqrt3)/1693$. With $G_0(y)=L(Y(0,y)+b_0)$ set
$$
 t_0(y)=\tfrac12[G_0(y)-G_0(-y)],\qquad D_0(y)=\tfrac12[G_0(y)+G_0(-y)]-s .
$$
The following sufficient inequalities are for this trial:
* $3\sum j|h_j|<.138$, and $\Re Y_y$ exceeds $.00073/d$ everywhere on the transported strip.
* On the southern circle, $\Re t_0'>.16$ and $|D_0|\le d_0$ throughout $|\Im y|\le.004$.
* $d_0+1.17e<6.10\cdot10^{-13}$.

Then the true foot and the same label satisfy the full even-defect bound $6.10\cdot10^{-13}$ on $|\Im t|\le .0005$ in the true odd input coordinate $t$.

Indeed $t_0$ is injective on the indicated input strip by integrating its derivative along each line segment. Its degree-one image contains $|\Im t_0|\le.0006$, since its top and bottom imaginary parts exceed $\pm.00064$ with the appropriate signs. Take the preimage of this closed substrip. There $|\Im G_0|\le .0006+d_0$. On $|\Im z|\le.001$, $\Re L'(z)\ge1-.138 e^{96(.001)}>.848$. Moving from a real point within the preimage, $|\Im(Y(0,y)+b_0)|$ cannot first attain $.00072$, since $|\Im L|$ would then exceed $.848(.00072)>.0006+d_0$.

Follow the true complex characteristic from each such initial point. Until it reaches the edge of the strip, its trial label $Y$ changes by at most $E_{\rm tr}$. Its imaginary part therefore stays below $.00073$. At either edge, $|\Im Y(\sigma,x\pm id)|> .00073$ by integrating $\Re Y_y$ vertically from the real axis. Continuation gives the whole foot, with outgoing material value differing from $Y(0,y)$ by at most $e$. This uses the time integral of the signed transport equation on a single true trajectory. Since $|L'|\le1+.138 e^{96(.002)}<1.17$ on $|\Im z|\le.002$, the true even output changes by at most $1.17e$. The same price controls $t-t_0$. On the two boundary components $\Im t_0=\pm.0006$, the homotopy $t_0+\xi(t-t_0)$ avoids every value $|\Im t|\le.0005$. The argument principle on the periodic cylinder gives one preimage counting multiplicity, hence a holomorphic inverse throughout that strip. This yields the stated estimate in the required coordinate.

## All-angle evaluation for a finite input

The [128-bit checker](2026-12-06-e68bc6c3-amplitude-finite-odd-map-full-contour.mjs) takes the real and imaginary Fourier coefficients of a finite southern $U$, the physical $h_j$, and its physical translation. It encloses each input dyadic value, uses Machin's formula for $\pi$ and an integer square root for the quadratic target. On the complex upper line $y=x+ir$ it evaluates $G_0(y)$ with directed circular and hyperbolic functions. Reflection and complex conjugation give $G_0(-y)$ without another approximate return. For trig multiples, binary angle doubling bounds the width after at most $2\lceil\log_2(1+N)\rceil$ ordinary complex multiplications along each dependency chain.

Let $M$ be the finite analytic majorant of the complete composition on $|\Im y|\le R$, obtained from the coefficient sums for $U$ and $L$. Each discarded mode above $n$ costs in total at most $A=2Me^{-(n+1)(R-r)}/(1-e^{-(R-r)})$. If $E_N$ is the rigorous largest upper bound on $|D_0|$ on the $N$ equidistant upper-line points, then
$$
 \sup_{|\Im y|\le r}|D_0|\le \frac{m+n}{m-n}E_N+
 \left(1+\frac{m+n}{m-n}\right)A,\qquad n<m,\quad N>m+n.
$$
In fact, with $F_k$ the mass-one Fejér kernel, $(mF_{m-1}-nF_{n-1})/(m-n)$ reproduces all modes through $n$ on this finite grid, by discrete orthogonality. Positivity and the exact sampled mass of each kernel bound the absolute discrete operator norm by $(m+n)/(m-n)$. Subtract the tail on the grid and restore it on the line. Reality then gives the lower line and the maximum principle gives the strip interior. The method also gives a lower bound for $\Re t_0'$ by the real minimum followed by the second-order imaginary displacement $r^2\sup |G_0'''|/2$.

The actual transported-field residual in the first section must still be bounded on every radial panel of the same trial. A check only at selected radial times does not supply $E_{\rm tr}$.
