# Two times on the R2106 disk constrain every material metric

**Status.** The two-time inequality is exact. Both floating-point searches on the original R2106 section-two sphere found a required error above one part per million on the polar disk. Directed evaluation of the physical jets is a separate calculation.

Let $A,B$ be the induced metrics at the same material point at two times. If both are within relative spectral error $\epsilon$ of one positive definite form $g$, every nonzero $v$ satisfies

$$
\epsilon\ \geq\ \frac{|A(v,v)-B(v,v)|}{A(v,v)+B(v,v)}.
$$

Indeed $A(v,v),B(v,v)$ lie in $[(1-\epsilon)g(v,v),(1+\epsilon)g(v,v)]$. Maximizing in $v$ gives the operator norm of $(A+B)^{-1/2}(A-B)(A+B)^{-1/2}$. For two times alone the arithmetic mean attains this error, including as a tensor bound. Any further times can only increase the required radius.

The input is the section-two analytic sphere of R2106 with $(D,M,K)=(28,25,14)$, 22 interpolation nodes, ten denominator parameters and eleven completed iterations. The supplier archive is 16539471788, SHA-256 `3b557c5ad81404635f5dda00b078f72cef66bd8ea7a102839497063e0d167053`. The search contracts the original Cartesian first jets, using the same material tangent at both times. It interpolates the degree-42 numerator of the Gram tensor after multiplication by the square of the time denominator. The largest difference of independently evaluated original Cartesian first jets in the checks was $1.34\,10^{-15}$.

| Radial base, quarter-angle, time, tangent directions | Starts per chart | Shoulder maximum found, ppm | Disk maximum found, ppm |
|---|---:|---:|---:|
| 111, 89, 253, 12 | 16 | 0.932090828 | 1.008128279 |
| 205, 133, 421, 20 | 24 | 0.932091655 | 1.008128812 |

Each search added nodes in the outer disk collar before continuous local refinement of the radius, material angle and two times. At $y=0.9970976158864073$, $q=1.2975969668230585$, the fine search compared $t=1$ and $t=0.40415133797722336$. In the same radial and angular frame as the source's disk derivatives, the common test tangent was $(-0.32310659543855413,-0.5459600362765308)$. The two initial-metric-whitened deviations, in ppm and in $E,F,G$ order, were $(-0.7869269904,-0.3307163046,-0.6752330447)$ and $(0.7837123761,0.2485572467,0.5880078911)$. The quotient above is evaluated with $A+B$ in its denominator. These data locate a conflict for this physical trajectory. They give no obstruction to changing its shapes or their material registration. The finite R2118 sphere has a different defining state.

## Reproduction

Run 48827353909 on the main-branch workflow `.github/workflows/larger-6b811939-continuous-two-time-direction-conflicts-on-the-original-motion.yml` ran `sharp_pairs.py` with `LEVEL=0,1`. The workflow pins all supplier dependencies and the literal source. The source is 7625 bytes, SHA-256 `577faec1dfe77f30642924e48557f431ed2e446b7295f9b6ec5e9609486182ee`. The two original `pairs.json` outputs are 2358 and 2842 bytes, SHA-256 `7c7eea0214460216c2ebc019954f29eed560030445a6526c2f8488d86034d635` and `d297ebe7c1955a869c4a08ae03f96a6643a6858c75df0f6da1f95462dfc871a5`, respectively.
