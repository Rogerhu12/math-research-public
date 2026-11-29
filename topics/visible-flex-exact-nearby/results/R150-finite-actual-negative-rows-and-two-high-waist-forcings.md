# R150 finite. Actual negative row integrals and the true high forcing of the two physical columns

**Proved.** At the same selected member as [the first negative Newton enclosure](R150-finite-selected-negative-newton-body-and-waist.md), let $h_f=\mathcal V_*(-f_{\delta_*})$, $h_\nu=\mathcal V_*(s_{\delta_*})$ be the zero-root, zero-independent-impulse physical summands. All frequencies and the even mean propagate. The following bounds apply in the original moving angle:
$$
 \|h_f\|_{L^2_rL^2_\phi}<1.182196\,10^{-8},\quad
 \sup_{[0,r_*]}\|h_f(r)\|_2<4.171202\,10^{-8},\quad
 \sup_{[c,r_*]}\|h_f(r)\|_2<2.7920\,10^{-10}.
 \tag{1}
$$
In particular we now have actual high right-hand sides for these two physical summands. Let
$x(H)=\mathcal B^{-1}\mathcal L_\partial\mathfrak D_0 H$ on raw physical waist data, and $P_J=P_{|j|\ge J}$ in the original normalized target. At **every** integer $J\ge65536$,
$$
 \|P_J x(h_f(0))\|_2<1.677\,10^{-8}/J,\qquad
 \|P_J x(h_\nu(0))\|_2<1.468\,10^{-5}/J.                     \tag{2}
$$
The first bound also holds for the signed error about the measured ASQ27R waist $x(L(0))$. Thus the two stated forcing summands have an explicit zero high trial with an error ball at the original cutoff $J=2^{4608}$, as well as at the practical cutoff $65536$. The nonzero low projections, the separately stored characteristic means and the positive and boundary forcing retain their original signs and roles.

## Whole data and radial integral

The [public run 46255208926/1](https://github.com/Rogerhu12/math-research-public/actions/runs/46255208926), job [141322158310](https://github.com/Rogerhu12/math-research-public/actions/runs/46255208926/job/141322158310), completed successfully on commit `8b80e9eb0dc52c4bef061c79febd6cf052635b01`. The [Fraction reader](../scripts/fourfold_codazzi_finite_negative_newton_row_majorant.py) has SHA256 `19b39d76059908de672237a8e3b115cd88d375cd9f4deb2667be936da8d43ae8`. The 1363-byte JSON including its final newline has SHA256 `639448d9a5155746b44f15fb15d060d8103f2c9735733a362ed0f0404061c3fd`. The three historical input parts at `7c130fb94528de8f003a43e7049fb42768a64eec` were checked against all individual lengths and SHA256s, then against the whole R133 container SHA256 `6f52030b7954f049a8e42a5a513a1f69b553819065b0c8b2245fa173e514cbb1`. No old residuals or trial integrals were recomputed. All 2670 intersected original rows gave 2671 intervals including the split at $c$; 260 intervals were in $[c,r_+]$.

For one component on an old row, write $a_0,a_1,t$ for [the R133 evaluator](../scripts/fourfold_codazzi_moving_continuous_residual.py)'s full $\mathcal A^0$, $(1+4|j|)$-weighted $\mathcal A^1$, and $|j|>32$ unretained $\mathcal A^0$ upper bounds. The raw source ends at $96$. At nonzero $j$, the exact $H^{1/3}$ norm of its real pair is its two-sign Wiener mass times $\omega_j=(1+16j^2)^{1/6}/\sqrt2$. Put $\omega_0=1$ for the even component and zero for the odd. For each $m\in\{0,1,1/2,\ldots,2^{-12}\}$ choose $d,b\ge0$ such that
$$
 \omega_j\le d+m(1+4j)+b\,{\boldsymbol 1}_{j>32}
 \quad(0\le j\le96).
$$
The reader rounds each $\omega_j$ upwards by the integer comparison $8k^6\ge(1+16j^2)10^{36}$, then takes positive maxima on the two consecutive ranges for $d$ then $b$. Summing this inequality against each real pair's actual mass shows $d a_0+m a_1+b t$ bounds the full component root norm. The minimum over the **complete** alternatives remains an upper. The even mean retains its full unit contribution. Strictly below $c$, the odd norm is bounded by $.707107 a_0$ and the even one by $a_0$. In each region take the Euclidean pair norm, multiply by the original amplitude once and add the exact repair bound from the previous theorem in the required units ($d_0$ or $7.269d_0$). Denote this closed-cell forcing upper by $g_i$.

For $h_b=\mathcal V_*(-f_0)$ start an upper envelope at zero at $r_+$; integrating the positive majorant from the far bracket end covers every possible true root. In the root window its left and right end values satisfy $B_l=B_r+C g_i \ell_i$, $C=6.531704$. When entering the strict region multiply the root-side terminal bound at $c$ by $U=8.22$ once. Thereafter $B_l=B_r+U g_i\ell_i$. In both regions linear interpolation between the two ends bounds the state at every point. This follows directly by time ordering the **entire** [NRO propagation](R149-supplement-ordinary-negative-response-from-the-strong-positive-root.md); it does not multiply a new Cauchy constant per grid cell. Its exact squared integral on a cell is $\ell_i(B_l^2+B_l B_r+B_r^2)/3$. The greatest root bound occurs at $c$; the greatest strict bound occurs at the waist. The [ASQ26 parameter transfer](R149-supplement-correlated-base-to-selected-negative-Newton-response.md) gives the body/strict fees $1.019\,10^{-15}$ and $2.12\,10^{-15}$, and the root fee $C\sqrt{1/200}(7.269\cdot7.59\,10^{-17}+1.176\,10^{-19})$. In (1) we use the returned base cut upper $279198757266377/10^{24}$ before adding the root fee.

| Original physical quantity | Absolute upper | Upper on signed error about the same ASQ27R trial |
|---|---:|---:|
| Ordinary body | $1.182196\,10^{-8}$ | $1.182207\,10^{-8}$ |
| Raw waist | $4.171202\,10^{-8}$ | $4.171252\,10^{-8}$ |
| $x$ | $1.046972\,10^{-8}$ | $1.046985\,10^{-8}$ |
| $P_{97}x$ | $1.042801\,10^{-9}$ | $1.042813\,10^{-9}$ |
| $\Theta x$ | $1.902068\,10^{-8}$ | $1.902091\,10^{-8}$ |
| $T^{-1}\Theta x$ | $1.906239\,10^{-8}$ | $1.906263\,10^{-8}$ |
| Each characteristic mean | $2.840589\,10^{-8}$ | $2.840623\,10^{-8}$ |

The last five rows apply the already proved [ASQ22](R149-supplement-small-true-Theta-reception-of-the-negative-parameter-defect.md) receivers to the physically signed quantities. The two original independent means remain distinct observables. ASQ27R's own wide majorant and its false small-body gate remain unchanged.

## Uniform $1/J$ estimate for the actual ordered physical receiver

For any complete raw reflected $H=(u,v)\in L^2$, write $F=\mathcal L_\partial\mathfrak D_0 H=U_p f$, where ASQ22 gives $f=(n_g/\sqrt{2q})Iu$, $p=\mathcal H^{-1}$. Thus $\|f'\|_2\le.737\|H\|_2$ and $\|f\|_2\le.737\|H\|_2/4$. Differentiating $F=p' f(p)$, using change of variables and the actual ASQ22 lift bounds, yields
$$
 \|F'\|_2\le .737\bigl(.854(1.01)/4+1.018^{3/2}\bigr)\|H\|_2
 <.916\|H\|_2 .
$$
The same full inverse gives $\|x\|_2<.251\|H\|_2$ for nonzero $H$. Write $w=v_i-\alpha$. By [ASQ10.2–4](R149-supplement-practical-high-cut-with-paid-coordinate-errors.md),
$\|w\|_\infty<2.51$, $\|v_i'''\|_2<12044$, and $\|P_{>2048}\alpha'\|_2<.023$. Hence for $j\ge J/24$, with $J\ge65536$, the two-sign multiplier tail obeys
$$
 \|P_{|j|\ge J/24}w\|_2
 \le {6\over J}\left(.023+{12044\over(J/6)^2}\right)
 < {6(.02311)\over J}.                                       \tag{3}
$$
The lower cutoff $J/24>2048$ is essential for the $\alpha'$ input here.

Use the exact equation $x=F-\mathcal T_w Ix$, with the two same-sign Toeplitz blocks. For input indices $|n|>23J/24$, the primitive costs $24/(92J)$ before multiplication by $w$. For inputs $1\le |n|\le23J/24$ and same-sign outputs $|k|\ge J$, the multiplier coefficient $k-n$ has the sign of $k$ and absolute value at least $J/24$. On each sign the $L^2$ tail of real $w$ is $1/\sqrt2$ times its two-sign tail, and $\|I x_\pm\|_\infty\le\pi/(4\sqrt6)\|x_\pm\|_2<.322\|x_\pm\|_2$. Multiply on each sign and add the squares of the two orthogonal output bounds. Fourier projection of $F$ itself costs $1/(4J)$ on its derivative. We obtain the full target bound
$$
 \|P_J x(H)\|_2\le {1\over J}
 \left[.916/4+.251\{2.51(24/92)+.322(6)(.02311)/\sqrt2\}\right]\|H\|_2
 < {.402\over J}\|H\|_2
 \quad(H\ne0).                                                \tag{4}
$$
There is no input bandwidth restriction on $H$. Equation (2) now follows from the two measured Newton waist upper bounds above and the actual [ASQ22.1](R149-supplement-small-true-Theta-reception-of-the-negative-parameter-defect.md) estimate $\|h_\nu(0)\|_2<3.65\,10^{-5}$. At $J=65536$ the Newton high target costs $<2.559\,10^{-13}$ and the parameter-defect high target costs $<2.240\,10^{-10}$. These estimate the corresponding physical forcing in its original ordered target. Applying $H_J^{-1}$ in the [coupled Schur reconstruction](R149-supplement-actualsquare-CFC-physical-cross-and-tail-budget.md) still needs the true coupled high inverse; replacing its signed action by the zero trial would require multiplying the radii by a proved inverse bound. Other affine terms, positive and root responses, the separate strict parameter column, all boundary/height/phase rows and the finite square remain independent.
