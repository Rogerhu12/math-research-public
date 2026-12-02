# R226. Two signed angular refinements extend the exact keep collar to radius 1007/4000

The original c434b384/3fc5c41a arclength-normalized rim, its prescribed Cartesian two-jet and the signed c9ab1417 metric admit a single-valued embedded isometric annulus on $1007/4000\le r\le R$, where $R=\mathrm{fl}(.295)$. We certify the actual angularly analytic solution of both unprojected Gauss–Codazzi equations. Two independent Fourier references retain all positive even raw frequencies through 448 and 768 respectively, with all signed coefficients evolved at each level. The reference is an auxiliary function, whereas the annulus solves the continuous original equations. The R212 marked metric agrees with this metric on the stated annulus.

## Signed reference and initial data

Use the original R208 raw angle $\psi$, R221 variables $t=\log(R/r), b=-1/(16n), v=m/n$, and the true $c=\mu/\sqrt P,\ q=rww_r/E,\ E=1+w^2$. Regenerate each full reference using a moving complex contour $y=-\sigma(r)$, with $\sigma(.295)\simeq.063$ and $\sigma(.243)\simeq.006$. For a real trace $u$, the positive Fourier coefficients integrated along this contour are $u_k e^{k\sigma}$; the negative coefficients are their conjugates multiplied by $e^{-2k\sigma}$. Undo that scaling before saving the coefficients and the physical radial derivatives. Every radial cell interpolates the three values and three derivatives at $0,1/2,1$ by a single quintic. The 180 cells cover the full trial range from the actual $R$ to $1/4$, and the prescribed signed macro endpoints intersecting the range are cell boundaries. These numerical generation choices select dyadic trial coefficients. All the inequalities below evaluate these coefficients as exact inputs.

On the real boundary use the R223 finite Laurent $P,H,J,A$ and its true analytic domain of width .11. At all 4096 roots enclose $\sqrt P$ using 256-bit directed operations. Its mean differs from the true $\mu$ by at most $2e^{-.11(4096)}/(1-e^{-.11(4096)})$ because its modulus is below one on that strip. Retaining this same independent $\mu$ interval in all the original formulas for $b,v$, enclose each bilateral coefficient through raw frequency 1336 by a signed real discrete Fourier sum. The alias bound for each retained coefficient is $2 M e^{-.11(4096-1336)}/(1-e^{-.11(4096)})$ where the respective full-strip bounds $M=3,778$ follow from R223. Odd coefficients vanish by parity. With $s<.11$, the remaining entire bilateral Wiener tail is bounded by $2M e^{-(.11-s)1337}/(1-e^{-(.11-s)})$. The directed sums compare against each actual signed entering coefficient, counting both signs outside the mean.

## All residual coefficients

Write $\hat b,\hat v$ for the reference, $p=rww_r$, $E=1+w^2$ and $x=(r-r_{\rm hi})/(r_{\rm lo}-r_{\rm hi})$. On each cell $E,p$ are known exact radius polynomials. Let $c_3$ be the complete signed 179-coefficient Laurent multiplier of R231, with both signed frequencies supplied and largest raw frequency 356. At this retained multiplier the scaled original residuals are the signed polynomials
$$
\begin{aligned}
 R_b^3&=E^2(r\hat b_r+c_3(\hat b\hat v_\psi-\hat v\hat b_\psi))+E\hat b\hat v^2+256p\hat b^3,\\
 R_v^3&=E^2(r\hat v_r-c_3\hat v\hat v_\psi)+E\hat v^3-256Ep c_3\hat b\hat b_\psi
               +(E^2-Ep)\hat v+256p\hat v\hat b^2 .
\end{aligned}
$$
After every signed sum, the polynomial radial coefficients are bounded in absolute sum for $0\le x\le1$ and multiplied by the corresponding exponential angular weight. The integer Kronecker product packs signed coefficients in base $2^{8j}$ where each convolution coefficient is strictly less than half the base in modulus. Empty angular slots between radial powers prohibit carries between degrees; extracting balanced digits gives exact integer products. The large purely radial factors can be accumulated one angular coefficient at a time before any norm, with the same signed result.

Write $B,V,B_1,V_1$ for the respective field and angular-derivative norm upper bounds on the complete cell. Since $E\ge1$, use the scaled residual norm as an upper bound for the original residual divided by $E^2$. For $s\le .075$ let $\delta=2.68925560\,10^{-20}$, the outward bound on $\|c-c_3\|_s$ from R231 (the checker uses its finer rational upper bound). Add $\delta(VB_1+BV_1)$ and $\delta(VV_1+256QBB_1)$ respectively, with $Q=\sup|q|$. For transport and differentiated known field terms use $C=1+\|c-1\|_s$, taking the R231 directed upper bound at the next larger multiple of $1/400$. This independently restores the entire true multiplier in every cell. Call the resulting bounds $R_b,R_v$.

## Real-moving local Taylor centers and complex characteristics

In the ordinary initial and mixed-sign bridge portions, center the Taylor series at the real flow $\dot\psi_0=c(\psi_0)\hat v(t,\psi_0)$. Its smooth periodic vector field gives a real-circle diffeomorphism at every time of the finite reference. Measure the error by $d=\beta\|\delta b\|+\|\delta v\|$ in the local Taylor algebra at each center. A Fourier Wiener norm at weight $s$ bounds every such Taylor norm at radius $s$.

For the reference let $A_k$ be the sum of absolute radial polynomial coefficients in its $k$th signed raw Fourier mode, on the current cell. Define $V_I=\sum A_k\sinh(|k|s)$ for $\hat v$, and similarly $B_I$ and $B_C=\sum A_k\cosh(|k|s)$ for $\hat b$. Write $V_{\rm in}=\sum_k|\hat v_k(r_{\rm hi})|$. The local Taylor oscillation of $\hat v$ about its current center is bounded by both $2V_I$ and $\sum A_ke^{s|k|}-V_{\rm in}$. These follow from $e^x-1\le2\sinh x$ and $V_{\rm in}\le\sum A_k$. Thus the transport relative to the moving center is bounded by
$$
 L=\min(2V_I,V-V_{\rm in})+2(C-1)V+Cd .
$$
Each of the two $c-1$ terms comes respectively from multiplying the field on the disc and at its center. With $H=16\sqrt Q$, $B_*=B+d/\beta,\ V_*=V+d$, a sufficient strip loss speed is
$$
 S_T=L+C\max(\beta,H^2/\beta)B_* .
$$
Subtract the reference in the two original equations before projecting Taylor degrees. The unknown derivative parts are absorbed by this shrinking radius; the differentiated known field parts and cubic differences yield exactly
$$
 D^+d\le\left[C\big(V_1+\max(\beta,H^2/\beta)B_1\big)+1+Q
      +V_*^2+H^2B_*^2
      +(\beta B+V)\max(V_*+V,H^2(B_*+B)/\beta)\right]d+\beta R_b+R_v .
$$
On the ordinary portion use $\beta=\max(.07,H)$ separately on each cell, paying the exact upper factor $\max(1,\beta_{\rm new}/\beta_{\rm old})$ on the preceding error. On the bridge use the stated fixed $\beta$. The R216 Taylor projection proof applies to this error equation: the reference is a prescribed analytic function, projection is contractive on local powers, the shrinking norm absorbs the unknown derivative and estimates on smaller discs bound the derivatives and the entire discarded tail. The full sequence converges uniformly on compact smaller discs. Uniqueness there glues the different real centers, whose discs cover the complete raw strip.

On each sign-definite characteristic band use the R221 variables $u_\pm=v\pm h b$, with $h=16\sqrt{-q}$ if $q<0$ and $h=16i\sqrt q$ if $q>0$. For $e=\max_\pm\|\delta u_\pm\|_\infty$, the R221 Volterra construction gives the increasing scalar comparison
$$
 D^+e\le[\max(1-q,h_t/h)+3(V+HB+e)^2+C(V_1+HB_1)]e+R_v+HR_b .
$$
The new sharp bounds for the imaginary speeds on the complex strip are
$$
 S_- = V_I+H B_I+(C-1)(V+HB)+Ce,\qquad
 S_+ = V_I+H B_C+(C-1)(V+HB)+Ce .
$$
For a real trace the imaginary part of the Fourier reference on $|\operatorname{Im}\psi|\le s$ is bounded by its bilateral $\sinh$ sum; its real part is bounded by its $\cosh$ sum. This follows by pairing opposite frequency coefficients, without assuming that their phases vanish. The $B_C$ term occurs only for imaginary $h$. The true $c-1$ and field errors give the remaining terms. Add the stated positive speed margin on every cell. Backwards characteristics remain in the preceding strips, and the R221 successive linear characteristic solutions converge on every compact narrower strip by the Volterra estimate with a fixed derivative gap. No sign-definite formula is used across a curvature zero.

Passing from local Taylor to characteristics costs at most $\max(1,H/\beta)$; at the other passage shrink the strip by fraction $0<\kappa<1$ and apply the circle Hardy estimate to each local Taylor series, costing $(1+\beta/\inf|h|)/\sqrt{1-\kappa^2}$. At either characteristic chart $\|\delta v\|_\infty\le e,\ \|\delta b\|_\infty\le e/\inf|h|$. All metric coefficients and the logarithmic derivative are directed enclosures of the original 13-window geometry on eight rational subintervals per cell. Full-cell comparison boxes control the strip loss; the endpoint comparison integrates inside the verified box. The signed mean lower bound minus the complete nonconstant Wiener amplitude and the true $b$ error controls $\Re b$ throughout. The initial trace and the PDE coincide with R221, hence uniqueness in the angular analytic class identifies the common branch on their overlap.

The two executed rational comparisons gave these outward inequalities. Both started at strip weight $3/50$. The four charts are indexed by successive initial cells $0,i_H,i_T,i_E$. The last column bounds $e$ at the terminal radius.

| largest raw frequency | $i_H,i_T,i_E$ | bridge $\beta$, strip fraction | last radius | final strip lower | $\Re b$ lower over all cells | terminal $e$ upper |
|---|---|---|---|---|---|---|
| 448 | 55, 113, 123 | $13/50$, $19/20$ | $507/2000$ | $.00012064466$ | $.36761314$ | $.12084725$ |
| 768 | 47, 115, 119 | $9/50$, $99/100$ | $1007/4000$ | $.00014772685$ | $.36224031$ | $.009626080$ |

A separate exact computation subtracts the signed reference polynomials before taking absolute values. For a difference $d=\sum d_{jk}x^j e^{ik\psi}$ its real Wiener field and raw-derivative upper bounds are $\sum|d_{jk}|$ and $\sum|k d_{jk}|$. The log-radial derivative is bounded by $r_{\rm hi}\sum j|d_{jk}|/(r_{\rm hi}-r_{\rm lo})$. All coefficients, radial powers, and both angular signs enter. Throughout the common certified 166 cells the two field differences are below $1.190\,10^{-8}$ and $9.244\,10^{-9}$ for $b,v$. Their raw-angle derivatives differ by below $6.359\,10^{-6},4.943\,10^{-6}$, and their log-radial derivatives by below $6.466\,10^{-6},5.056\,10^{-6}$. On the 173-cell prefix the trial field differences are below $5.491\,10^{-7},4.311\,10^{-7}$. These bounds compare the finite references. Existence and analyticity of the exact surface follow from the independent complete residual and error comparisons above.

Finally recover $n=-1/(16b),m=nv$ and the entire spatial surface and frame by the R208 genuine periodic Gauss–Weingarten initial data. The rational checker starts from the R221 all-region spatial bounds and charges the new radial distance beginning exactly at .2566, including the fractional crossing cell. The successive increments for position error, angular tangent error and loss of vertical normal are bounded by the three R219 inequalities, with the full-cell bounds above. For the 768 reference this proves $\nu_z>.79347248$, horizontal position departure from the ideal rim circle below $.04359665$ and horizontal unit tangent departure below $.00572799$. The corresponding 448 bounds are $.79364194$, $.04184314$, $.00574330$. The last two inequalities imply positive horizontal angular derivative of the position angle, so every slice is a single star-shaped circle of winding one. At fixed projected angle the horizontal radius increases strictly with $r$, by the horizontal Jacobian $r\sqrt E\,\nu_z>0$. This gives embedding on the entire displayed interval. The unused inner trial range has no certified continuation here. The full Fourier Galerkin convergence proved in R219 keeps its stated scope; the present construction uses convergent local Taylor sections and characteristic iterations for the continuous physical equations.

## Reproduction

The physical raw rim is `ddd20b9ffa6c0ee9a266bb3f171a96097f0959af451ee129bf86ade1a553b0c3`. Its radial metric is the member `annulus/geometry-001.json` of `checkpoint-columns.tgz` in artifact 15604015282, SHA `80c24803e6f149743bd1f71e247acb3478ae9266e8fd1cc58f1984fb87ad3f30`. Use the R223 wide-domain output `1205fafe118555fb45ad8b7cce5eb4df2b7ee27d830b0757bbe7c511fc6399ba`, the R210 rim `6bd677fb78821dbfd56272a8f24ab7e3b7c37375ab502f122ba81bc338e94c90`, R221 output `93658436f1620ebc100f3bde04d4342997f652bc60baaa626ac49e988f004b8e`, and R231 multiplier output `547de1aabaf8c332e9d3fb306a989948924135254bda860f63773b01b049dc99`.

| new source in `scripts/resume_980f70e5/` | SHA-256 |
|---|---|
| `keep_shifted_reference.py` | `d31b88aed92de5ac6a04780083d32d825bd4a6bf86460cecd34e4828cc9963f8` |
| `keep_wide_signed_reference.py` | `dd7436cebc9d18cfb2f8c7564f723051280983c06103e59b680a151edb61e752` |
| `keep_quintic_residual.py` | `77016e33a872eb8afed317ab10c2977a5ea769a0aa71ace121e10596afa208e5` |
| `keep_kronecker_product.c` | `bb812e5bcf0681c647338680d81bd6e53c1e2db6cad92c34160067c92fd7f6af` |
| `keep_shifted_barrier.py` | `ea85d16a1e730f3e770d3086bc29fa8cbd778cb70bce67360428e342bb29b2c5` |
| `keep_shifted_trial_difference.py` | `3ca9f2969be8e14998b20277d15288137c7d5a15019569dcc34f0f971ea73f21` |

Generate the two trial NPZs with `keep_shifted_reference.py --modes 224` and `--modes 384`, supplying the raw rim, signed geometry and R223 domain as `--wide`. The generator uses SciPy DOP853 and NumPy FFT; the subsequent directed proofs treat the saved words as given. Recalculate the signed initial comparison with `keep_wide_signed_reference.py` for each input. Run `keep_quintic_residual.py` with `--multiplier` set to the regenerated R231 JSON for all 180 cells. Cell ranges can be concatenated once in increasing cell order. For the last comparison use `keep_shifted_barrier.py --signed-cubic --start .06` with the respective `--h --bridge --elliptic --beta --fraction --count` values in the table (counts 166 and 173). The last verifier checks both the full reference and the full 180-cell bank SHA for each retained multiplier. Finally run `keep_shifted_trial_difference.py --lower ... --higher ... --out ...` using the same two NPZs. Set `PYTHONPATH` to the topic's `scripts`, `scripts/resume_980f70e5`, and `scripts/resume_a1252693/geometry`. The exact integer product uses the C compiler and GMP.

| output | 448 SHA-256 | 768 SHA-256 |
|---|---|---|
| complete signed quintics | `5e7d424777fc4e1fe0127b13021532d006b84be6d8b0e676faed9e333887e9bf` | `ae0553d6f098196afbfd6f0441ab1c3e064ff88db8ee1dfbd7eccf2bd897d1fd` |
| full signed initial input | `b03fa5cfb30e9d8cfe3043e6f5e987a0933ca520d8638d3b702f9a4b69d6cdc2` | `51b123f88d4525de5fa02df95dcb2d6e0e87de9f6768f89f704d1a6b6acaeee5` |
| complete signed residual bank | `ad88f5089c961b21af97f250301fee22554d721947391123517104d91be42a6e` | `ac50901566ceec6f694e206138542de9db96b52609c13cba79de36dd12398c45` |
| continuous annulus comparison | `bfb8b3e2220e4e934c802501163bcc1c430e28e08b0316d4da175443dc29f9b1` | `f655588e33645f2834f1753851cadd738abc6c52aa3afc1827788413d5463f10` |

The exact three-prefix mutual-difference output is `7d477ec278db3a8f050426548bda8ab19343c3e6b02315a47bacca3e1effd456`. The larger NPZs and generated JSONL/JSON outputs are reconstructible from the listed sources, inputs and parameters.
