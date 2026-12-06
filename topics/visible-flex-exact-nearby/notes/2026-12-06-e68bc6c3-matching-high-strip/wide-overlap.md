# All high-strip crossing costs except the paid annular gauge

Keep the complete high material interval $-1/16\le s\le0$, $t=1$, the [wide root fields](root.md), the [translated annular trial](polar.md), and $y_1=.04000786875623167$, $y_2=.08006859925326625$. For the pressure $P_\pm=P\pm(.00012-.0011y)$ the true signed root adjustments preserve both elliptic signs and both complete rim pressures. On each branch they improve the potential crossing by at least $.17256961\,10^{-6}$. All the other signed trial and scalar costs now give the following sufficient price for the remaining annular correction,
$$
 \int_{y_1}^{y_2}a\rho p_{\rm ann}\,dy < .5062255\,10^{-6},\qquad \rho=aK/(1-v^2)^{3/2}.
$$
This is a condition on the still independent annular differential and budget computation. The two circle crossings of the sphere hold throughout the same strip.

For the root addition apply the R445 normalized radial identity to the true wide Hamilton–Jacobi solutions. The [Fourier bounds](root-margin-fields.mjs) use every material and radial Bernstein control on 500 strict cells, every angular mode through 384, the proved derivative-error caps, and $3.5137<A<3.5144$. Use the true residual lower bound $.0002986$. The [fixed-point integration](root-margin.mjs) takes the continuous affine $p_r$ from zero at $y=.005044618025759031$ using the same signed numerator as R445. Its direct certificate gives normalized signed excess above $10^{-7}$, $A_{\rm shape}-\rho p_r>.011414$, and the stated lower integral on $[y_1,y_2]$. The root correction vanishes on a neighborhood of the rim.

On a root leaf subtract the angularly constant reference interpolated from the two endpoint values at each of the three genuine metric anchors. A scalar residual interval bounds the difference between the true Hamilton–Jacobi solution and the cubic angular trial by comparison. The [tensor computation](scalar-relative.mjs) covers all 596 radial leaves and the whole closed material and angular intervals. The [sum](scalar-aggregate.mjs) uses the early lower-minus-upper interval widths on $[0,y_1]$, the appropriate signed residual on $[y_1,y_2]$, and the three quadratic Bernstein controls of the integrated radial reference. It gives true scalar gains above $.99624025\,10^{-6}$ and $.99602927\,10^{-6}$ on the minus and plus pressure branches respectively. Every earlier partial interval has angular oscillation of the scalar error below $.004635\,10^{-6}$, including the initial width.

For $\eta_i^\pm=\bar H_\pm^{\rm nonconstant}(y_i)-a^2 U(y_i-.005s,s)$, the [whole-circle calculation](overlap.mjs) gives the following outward bounds in units of $10^{-6}$.

| Physical circle | Minus-pressure lower, upper | Plus-pressure lower, upper |
|---|---|---|
| $y_1$ | $[-.162139,.087703]$ | $[-.087683,.162092]$ |
| $y_2$ | $[-.400643,.248971]$ | $[-.248927,.400554]$ |

The checker works on 32 closed parameter cells. It combines the full angular Laurent polynomials before bounding the material remainder. The translated angular trial is $C^2$ across all its physical Hermite breaks. The mean difference $M=\int a(m_{\rm root}-m_{\rm ann})$ uses the exact common radial partition at 33 parameter vertices. Between vertices, the frozen shooting-offset ODE gives $|a_s|<.00053$, $|a_{ss}|<.00031$ on $y\le.082$: use $a<1.3$, $|K|<4.1$, $|K_s|<.117$, $|K_{ss}|<.067$ in the twice integrated differentiated equation. The delay is $.005s$, the frequency is $6.1$, and the smoothed sine has first and second derivative bounds $1,19.75$ in its phase. Direct cubic differentiation of the means then gives $|M_{ss}|<.009269$. The interpolation price on intervals of width $1/512$ is below $.004420\,10^{-6}$, and $-.004438\,10^{-6}<M<.004439\,10^{-6}$. With $a<1.20$, the original mean weight costs $\int a w<.169700\,10^{-6}$. In forming the final prices the unrounded [receipt](wide-overlap-receipt.json) is used.

The total surplus before the added annular gauge is the scalar gain plus the true root gain minus $-\inf\eta_2^-+\sup\eta_1^--\inf M+\int aw$ for the upper potential, and minus $\sup\eta_2^+-\inf\eta_1^++\sup M+\int aw$ for the lower. The two surpluses exceed $.5063287\,10^{-6}$ and $.5062255\,10^{-6}$. Separately, [the exact symmetry-axis Hamiltonian difference](axis.mjs) is below $.819378\,10^{-6}$ up to the first circle and $\int_0^{y_1}a\rho p_r<.230012\,10^{-6}$. These bounds can be used for the first-circle trace after a global comparison.

The [scalar run](https://github.com/Rogerhu12/math-research-public/actions/runs/47588417561) used the registered Node 18.20.8 wide root arrays. The [radial and angular run](https://github.com/Rogerhu12/math-research-public/actions/runs/47588701322) binds the same hashes and the Node 24.22.3 annulus digest. All working radial leaves are reproducible from the small sources.

The [complete annular transfer](annulus-paid.md) now pays this area throughout the high strip. The resulting primitive and moment bounds appear in [R458](../../results/R458-a-genuine-first-moment-zero-on-a-strip-of-strictly-negative-fourth-moment-defect.md).
