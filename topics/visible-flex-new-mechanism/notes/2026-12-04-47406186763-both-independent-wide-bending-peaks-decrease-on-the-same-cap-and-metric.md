# The two independent wide curvature peaks decrease on the same registered surface

Run **47406186763**, job **145297242735**, completed the new spatial fit on main commit `5730dde15517f94a78ee9586f9889e89f5608323`. It used the six-step output of 47404270300, circle 50 of the original wide shoulder, the physical cap $(S,H,\mathrm{cut},h)=(1.14,1.39,.605,.945)$, its two existing material labels and its frozen rotational reference. The six derivatives of the previous surface reproduced on a subset of its independent layout to within $1.78\times10^{-15}$. Its six accepted steps were read from their final coefficients.

The new 117 shape functions use compact radial windows with zero end jets and angular functions whose images under $1+\partial_\phi^2$ are localized even Fejér forcings, together with a constant mode. Their bounded sum multiplies the actual reciprocal radius. At fixed physical height the full derivative also acts on normalized height. The resulting normalized horizontal numerator agreed with the normal curvature computed from the actual Cartesian first and second derivatives to within $3.56\times10^{-15}$ throughout the seven working layouts. Seven new linear programs produced 21 actual trial amplitudes. The seven accepted multipliers were $1,1,1,1,.37,1,1$.

| Independent layout | First | Second |
|---|---:|---:|
| Principal curvature maximum | 4.21863127 | 4.37030056 |
| Required radius times peak curvature | 1.19470160 | 1.23782287 |
| Diameter witnessed | 2.83196497 | 2.83235182 |
| Largest absolute horizontal normal curvature | 4.20899078 | 4.36341201 |
| Meridian normal curvature at the principal peak | −2.06746511 | −2.16098854 |
| Parallel normal curvature at the principal peak | −4.20849813 | −4.36443334 |
| Largest inward penetration | .00039544 | .00039099 |
| Relative metric error | .99561985 | .97439734 |
| Minimum sampled material Jacobian | .48789723 | .48743751 |

The principal peaks now both occur on the middle transverse bend, at normalized heights .29630 and .33333. The preceding independent peak curvatures were 4.61016 and 4.82274. Each new product of sampled diameter and peak curvature divided by ten still exceeds one. The other ordered ball search reached coincident distances at roundoff. The largest error in the six supplied end traces over the two layouts was below $7.64\times10^{-14}$. The native lower edge retains the earlier finite reconstruction between the supplied labels. The positional distance lower and upper values were 1.01077869 and 1.11896393. They give no exclusion. The current shape still misses both the required thickness and the metric tolerance.

## Official records

The numerical worker ran for 51.393 seconds, the wrapper for 52.079 seconds. The core blob was `ef1fbd271e09d01d23e7bfbaa61e5dcf764cb1f2`, entry `db48ab3dbd5de35e8c82c399633226267cccc5aa` and configuration `d46e0bb7b3770309e90a1e2595cfea193d87e12f`.

- Artifact 15879497858, 6,626,131 bytes, ZIP SHA-256 `3e481410f570002074e1d85dd166c4cf6c946e4e6e7d94f1add60fd90f19665f`.
- Summary 62,273 bytes, SHA-256 `85ebd749c81e9492464d864301ca435e6fe1d34fb64872fde646bc26d9c62d85`.
- First and second complete positions, material labels and derivatives, 2,326,584 and 3,997,600 bytes, SHA-256 `836870ad247817f13a66fd48cbff912363d255e6bdd3517a8cb980689c16d267` and `96dce97caa6daca3c9a000063a2ddfc9dc4211185007d0b113a1b9c81fc9810a`.
- Final 117 controls and reference, 2,812 bytes, SHA-256 `60b7ae03fd4ca5f53c19804b642b1130639972517a22c4bc3b194fa95fef493f`.
- Independent 69-by-157 distance grid, 246,579 bytes, SHA-256 `ef33dfd3f18b9f09276db3530c0af573909d9790027fb2275c2b2bb8e6aeba17`.
