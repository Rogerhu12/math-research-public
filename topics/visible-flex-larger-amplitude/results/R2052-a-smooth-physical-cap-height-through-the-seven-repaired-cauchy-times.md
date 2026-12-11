# R2052. A smooth physical cap height through the seven repaired Cauchy times

**Proved construction.** On the same fixed balanced polar material disk as R2040 and R2044, the seven repaired Dirichlet heights extend to a single smooth family retaining their actual boundary values at the repaired times. **Numerical evidence.** At all 65 original incoming Cauchy clocks the sampled signed capacity ratio is below .978210. The pointwise disk equation and the developed cap metric still have measurable errors.

Let $t_i=(1-\cos(i\pi/64))/2$. In the implementation these times are stored doubles, shared by all phases using that knot. Add the degree-14, 20-mode physical height correction to the original high interpolant. At even indices $26,28,\dots,38$ use the seven repaired vectors. At indices 24 and 40 and outside their window use zero corrections. The duplicate index 32 comes from two runs. The script checks their agreement and uses the copy loaded first. Its end values are those of this selected representative.

For $i=24,26,\ldots,38$, affine-rescale $[t_i,t_{i+2}]$ to $u\in[0,1]$. Write $h(u)=(1+\exp(1/u-1/(1-u)))^{-1}$, with endpoint values 0 and 1. Let $a_i,a_{i+2}$ be the even controls and let $b$ be the odd-knot fit at $t_{i+1}$ made on 35 Gauss radii and 192 angles with eight fit iterations available. Set $s=h((t_{i+1}-t_i)/(t_{i+2}-t_i))$, and put
$$
c(t)=(1-h)a_i+h a_{i+2}
+\frac{h(1-h)}{s(1-s)}\bigl[b-(1-s)a_i-s a_{i+2}\bigr].
$$
Then $c(t_i)=a_i$, $c(t_{i+1})=b$, $c(t_{i+2})=a_{i+2}$. Every derivative of the step vanishes at either end. Consequently the material height correction in the fixed smooth polar basis extends smoothly across the knots and to zero outside the window. The odd-knot adjustment vanishes on the rim because all its trace coefficients are held fixed in the fit. Within a slab the correction to the Dirichlet trace therefore interpolates only the two even traces. This is a disk height field. Obtaining the physical annular seam requires its full developed position and frame.

**Independent assays.** At each of the 65 original times the verifier evaluates the normalized Darboux residual on the two limiting radii and 45 independent Gauss radii, with 240 angles. At each of the 16 elementary intervals in the changed window it also checks three new times. The table gives rounded-up maxima over these finite grids. The last two columns are the relative Gram spectral errors of the actual Cartesian ray development on 96 radial intervals and 320 angles, using a Fourier derivative and a separate fourth-order angular difference, respectively.

| Time set | Darboux peak | Largest spatial RMS | Fourier Gram peak | Fourth-order Gram peak |
| --- | ---: | ---: | ---: | ---: |
| 65 Cauchy times | .000042444 | .000005079 | .000150282 | .000150280 |
| 48 interior test times | .000355292 | .000125894 | .000048751 | .000048775 |

The mixed signed capacity test uses the actual incoming trace at the 65 clocks on the $49\times288$ flux discretization. Its highest measured ratio is .978209749 near $t=.52453384$. The interior-time Darboux peak occurs near $t=.43881310$. The 48 intermediate times carry only the disk and Cartesian diagnostics because the incoming traces were sampled at the 65 original times. The outer mixed annulus and an exact disk with its rim data remain open. This family does not supply the fixed-input refinements in item 5 of the topic README.

**Reproduction.** Run [48884891979](https://github.com/Rogerhu12/math-research-public/actions/runs/48884891979) used `.github/workflows/larger-6b811939-osc-frozen-metric.yml` at [ed94530a86ded29c6f7c12f6c52c5c11ea465262](https://github.com/Rogerhu12/math-research-public/commit/ed94530a86ded29c6f7c12f6c52c5c11ea465262), matrix sections 0 through 3. It restores the original physical inputs and repaired vectors by hash. The output ZIP SHA-256 digests, in section order, are `01aa2156ce8d9e3bb7988aa7df9e10b4422c2a08b02a65f4db80d600db12b11d`, `f660d8166d57429cf1bd67272256a69b5e7cfd8f54168305ddade906dd684db7`, `1457f3d06b63828c78aaf1a260b35f12d4241009fcc239ef8c11e1521976e3ff`, and `88755b8e21f15a62abe82d2d52d7e1a569f61cb3a9f6dcd0468216a1607bcadc`.
