# R2318. Two physical characteristic waves on a complete shoulder annulus

**Finite physical test.** Use the exact-basis convention of R2151 and the R2238 double wave. At each of two early times make both phase labels single-valued modulo $2\pi$ around a complete annulus. The quarter-strength **metric** correction improves the sampled central region in all six tests. All six corresponding whole-annulus maxima get worse. The measured curvature also violates the sufficient physical gate. The cost of the full supporting taper is important even in windows on which both asymptotic families cross.

On the physical shoulder write the second form as $(a,b,c)$ and transport the longitude label in both directions from the middle radius along the two fields with
$$
 dq/dx=(-b\pm\sqrt{b^2-ac})/c.
$$
Use fourth-order Runge–Kutta stepping with endpoint slopes and linearly interpolated midpoint fields and periodic quintic interpolation. Interpolate the periodic label displacements rather than the unwrapped longitudes. At the design nodes the phase covectors are the interpolated angular derivatives times $(-dq/dx,1)$. In their dual frame let $B_{12}=\beta$, let $E=G-G_0$ and set $s=dx$, $z'=dP_3$. Use $w$ the square of the quintic smoothstep taper of width $d$ from each end. Choose
$$
 \gamma=\max\left(10^{-12},1.13\max_{i,\text{nodes}}\frac{E_{ii}}{2s_i z'_i}\right),\qquad
 H=-E+\gamma(s\otimes z'+z'\otimes s)-\gamma^2 w\,s^{\otimes2}.
$$
At every design node the two products and diagonal entries of $H$ were positive. The slow normal height is $f=-H_{12}/(2\beta)$. The two amplitudes before tapering are $C_i=\sqrt{H_{ii}}$. Store periodic quintic fields for the two label offsets, $\log|\beta|,\log C_i,f$, the unit normal and both dual tangents.

For amplitude multiplier $\alpha$ and inverse integer winding $h$, use the translation with derivative $-\gamma\alpha^2w e_3$, slow height $\alpha^2wf$, and the R2238 oscillating position with amplitudes $A_i=\alpha\sqrt w C_i/h$. The implementation multiplies both $A_i$ by $[1+(\sqrt2(A_1+A_2)/(1.06\beta))^{16}]^{-1/16}$, so the specified target need not hold even for frozen coefficients. Take 11 Newton steps for the diagonal inverse. Compute the first and second derivatives of the actual interpolated oscillations by automatic differentiation, including the guard and the slow derivatives. The translation enters through its exact derivatives. Its constant outside the annulus has no effect on these quantities. The target residual before finite-scale errors is $(1-\alpha^2w)E$.

Use the two times $a=5/256$, $b=.015225383132953851$. Designs I and II cover $[.306,1.461]$ with $d=.087$ and $(648,400),(1040,608)$ radial intervals and angular labels. III uses $[.74,1.451]$, $d=.061$, and $(760,544)$. The independent check uses 357 shifted radii with both ends added and 337 shifted longitudes around the full circle. The core omits both tapers. Errors are relative spectral maxima in ppb, curvature is the largest absolute principal value on the sampled annulus. The first correction in each row uses $\alpha=.5$. The last two columns show the core and full maxima at $\alpha=1$.

|Design and time|Original core|Winding|Core|Full|Curvature|Full-strength core|Full-strength full|
|---|---:|---:|---:|---:|---:|---:|---:|
|I a|2.46258|2090|1.93721|10.72135|3.88034|7.77731|81.90517|
|I b|2.61658|2085|1.99355|10.84739|3.88527|8.52318|81.63444|
|II a|2.46258|2076|1.86462|11.11230|3.87976|8.30423|85.44276|
|II b|2.61658|2050|1.99949|11.26797|3.88558|8.35806|89.23944|
|III a|2.46267|2669|1.85674|10.74323|4.01476|5.51939|79.25605|
|III b|2.61657|2649|1.96994|11.21278|4.03388|6.15520|84.23146|

The uncorrected whole maximum equals the original core value to the precision shown. Winding is the positive integer part of $1/(1.08\alpha L)$ with $L$ the largest nodal $\sqrt{2w}(C_1+C_2)/|\beta|$. The run also checks replacement factors $2,.54,.28$ and $\alpha=.2$. None of these comparisons is an interval enclosure over unresolved phases.

[annulus.py](../scripts/r2318/annulus.py) prints the calculation for SECTION 0–5, R2162 environment with JAX 0.4.38 CPU binary64. [Run 48920953977](https://github.com/Rogerhu12/math-research-public/actions/runs/48920953977), ZIP identifiers and SHA-256:

~~~text
Wrap2 0 16594642319 2c854a33e51b8cb517d62f857299ad26e1f1664e4c4faabeafc8ce7c16c850c3
Wrap2 1 16594293651 af6948c2bd359cf1ad2fcfffb227d7038650a51cd6e15f76baa2f15091363d7e
Wrap2 2 16594702394 0ed6d8a397b8b481f78480636c5dc3d1612b95e4625e922ae58ef9c66bd0a91c
Wrap2 3 16594233574 99d30973aed1b2f22e19a942f5a4a943833a27750e299e5a559fd2e74dfdc2a9
Wrap2 4 16593433239 590e8741602bda5a9594860888dd8e9b4bde449143b14e6f4a986f8de3e61ba6
Wrap2 5 16593832667 dff799220995343f76c24f33a93a07307f89ccc6f5ea0b6083d27d0ec1aed3b4
~~~
