# R223. The exact normalized keep rim is holomorphic on the full raw-angle strip of width .11

For the R208 arclength-normalized c434b384/3fc5c41a spatial rim, the signed Gauss–Codazzi inputs $b=-1/(16n),v=m/n,c=d\psi/d\theta$ are single-valued periodic holomorphic functions on a neighborhood of the closed strip $|\operatorname{Im}\psi|\le11/100$. There
$$
 |b|<2.246191,\quad |v|<777.005,\quad \|c\|_{.11}<1.000014282.
$$
The last estimate uses the full bilateral exponential Wiener norm. These bounds enlarge the boundary-data strip of R210. The radial endpoint certified in R221 stays separate.

## Physical inputs

Use the exact original raw curve $\Gamma(\psi)$, true mean speed $\mu=\langle |\Gamma'|\rangle$, and $E=1+w(R)^2$. With bilinear dot products on the complex domain put
$$
 P=\Gamma'\cdot\Gamma',\ h=\Gamma'\times\Gamma'',\ H=h\cdot h,\ J=h\cdot\Gamma''',\ A=3P'H-PH',\ D=E\mu^2H-P^3.
$$
The R208 formulas give
$$
 b=\frac{\sqrt E P^{3/2}}{16\sqrt D},\qquad v=\frac{E\mu P^{3/2}}{H}\left(\frac{J}{\sqrt D}-\frac{A}{2D}\right),\qquad c=\mu/\sqrt P.
$$
The real square roots are positive. The finite raw Cartesian Fourier coefficients are exact dyadic rationals. All polynomial multiplications and derivatives in these invariants are exact Laurent operations. The verifier takes the two outward rational endpoints $\mu_0,\mu_1$ of the R210 true mean enclosure and forms $D_m=E\mu_m^2H-P^3$ with exact rational $\mu_m=(\mu_0+\mu_1)/2$.

## Full complex boundary and interior

The coefficients of each $p=P,H,D_m$ are real, symmetric and supported on even raw frequencies. Consequently at either height $\pm\sigma,\sigma=.11$,
$$
 \operatorname{Re}p(x\pm i\sigma)=p_0+2\sum_{k>0}p_k\cos(kx)\cosh(k\sigma).
$$
Enclose $e^\sigma$ by the positive Taylor sum through degree 41, adding to its upper endpoint a geometric bound starting with degree 42 and ratio $\sigma/43$. Directed multiplications and positive reciprocals enclose every $e^{k\sigma},\cosh(k\sigma)$. Each exact coefficient is multiplied by its weight before rounding. Evaluate the real expression using the 8192nd roots of unity from R210's directed dyadic half-angle and rotation construction. Evenness and $\pi$-periodicity reduce the work to a closed quarter circle. The complete derivative bound is $L_p=2\sum_{k>0}k|p_k|\cosh(k\sigma)$. Every angle lies within $\pi/8192$ of a root. Subtracting $22 L_p/(7\cdot8192)$ from the smallest interval lower endpoint bounds both complete boundary lines below.

To pass to the true mean, subtract $E\max_{j=0,1}|\mu_j^2-\mu_m^2|\,\|H\|_{.11}$ from the lower bound for $\Re D_m$. The resulting certified lower bounds are
$$
 \Re P>.08702388,\qquad \Re H>.00754846,\qquad \Re D>5.12399569\,10^{-7}.
$$
Each real part is harmonic on the compact periodic strip. The minimum principle therefore gives the same inequalities everywhere inside. Strict positivity on this compact set gives a neighborhood with all three real parts positive. The holomorphic principal branches agree with the signed physical data on the real circle and are periodic in the original raw angle.

Let $P_u,H_u,J_u,A_u$ be the complete absolute Laurent coefficient sums with exponential weight .11. With $D_l,H_l$ the proved positive real-part lower bounds, the bounds for the two shape fields are
$$
 \frac{\sqrt E P_u^{3/2}}{16\sqrt{D_l}},\qquad
 \frac{E\mu_1 P_u^{3/2}}{H_l}\left(\frac{J_u}{\sqrt{D_l}}+\frac{A_u}{2D_l}\right).
$$
For the multiplier let $p_0$ be the constant Fourier coefficient of $P$ and $F=\|P-p_0\|_{.11}<p_0$. The absolutely convergent binomial series in the Wiener algebra gives $\|c\|_{.11}\le\mu_1/\sqrt{p_0-F}$. Substitution gives the displayed bounds. In particular every Fourier coefficient satisfies $|b_k|<2.246191e^{-.11|k|}, |v_k|<777.005e^{-.11|k|}$ by shifting its integral to the appropriate boundary line.

| Item | SHA-256 |
|---|---|
| keep_wide_rim_domain.py | `09bb79906f5ed9fd0f319dab3832b3b0f7af0020b65ad450a64990566d5a8794` |
| keep-wide-rim-domain.json | `1205fafe118555fb45ad8b7cce5eb4df2b7ee27d830b0757bbe7c511fc6399ba` |
| R208 raw rim | `ddd20b9ffa6c0ee9a266bb3f171a96097f0959af451ee129bf86ade1a553b0c3` |
| R210 mean and original shape bounds | `6bd677fb78821dbfd56272a8f24ab7e3b7c37375ab502f122ba81bc338e94c90` |

Run the verifier with the last two signed files as `--raw` and `--rim` and a fresh `--out` path, with the R208 and R210 helper modules on the Python path.
