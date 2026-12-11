# R1902. Lifting the actual coupled solution and controlling accumulated closure

**Numerical.** The higher time order improves both tested physical shoulder errors, most strongly away from the middle of the time interval. Increasing spatial order with the smaller time basis and weaker integral control gives larger physical errors. Neither choice meets the requested tolerance.

Use [R1894](R1894-joint-frame-and-free-height-solve-with-physical-position-readback.md) with its exact numerical coefficients and phase law, extending its second state (22 accepted steps, run 48755610242, archive 16507200336). The new [source](../scripts/r1902/lifted.py) fixes the original archive hash, checks every old coefficient on injection, and implements the following additional residual. Let $F_x=aT+hD$ and $V=vT$ denote the formal derivatives of R1886. At each angle compute
$$
 \mathcal I(x,q)=\frac{\gamma}{v(x,q)}
  \int_0^x \big(\partial_q F_x-\partial_x V\big)(s,q)\,ds.
$$
Since the waist is integrated from its true angular derivative, this is exactly $\gamma(F_q^{\rm actual}-V)/v$ in the continuum. In the solver the three local components are converted back to space vectors before integration. The same Chebyshev matrix integrates the differentiated residual for the normal equations. The Chebyshev integrals of the nodal interpolants are used here. Independent checks instead integrate $F_x$ to positions at other spatial nodes and apply periodic Fourier differentiation. They include the error due to any spatial aliasing.

Run 48758038327 used WORD=0, PART=waist, the R1894 dependencies and Python 3.12. These were two distinct enlargements of the same verified restart. The shape orders are the numbers of angular and radial controls in the two regions as in R1894, followed by the number of time coefficients.

| SECTION | Orders | $\gamma$ | Fit grid $(x,q,\rho,t)$ | Steps accepted / requested | Independent field grid |
|---|---|---|---|---|---|
| 0 | 16,15,14,7,5 | 1.75 | 30,43,19,9 | 20 / 20 | 51,79,23,15 |
| 1 | 20,18,16,8,3 | .40 | 37,51,22,7 | 21 / 23 | 58,83,26,13 |

Both derivative contractions at perturbation $2\cdot10^{-7}$ agree within $9\cdot10^{-11}$ in the normalization of R1894. Section 0 reduces its squared objective from .000730770 to .000147973. Section 1 reduces its own objective from .000311982 to .000255671, exhausting all 18 damping trials at step 22. It retained the 21-step solution and computed all diagnostics. The final two steps remain unaccepted.

## Actual coordinates

The physical grids were $97\times320$ and $113\times352$ at all $t=j/24$. The longitudinal error is at rounding level. Each row below is a spatial maximum at the indicated time in the original mixed and angular normalization.

| Phase | Section 0 mixed | Section 0 angular | Section 1 mixed | Section 1 angular |
|---|---:|---:|---:|---:|
| 1/24 | .004447 | .011012 | .007105 | .022216 |
| 1/8 | .003171 | .005610 | .010748 | .026645 |
| 1/2 | .002242 | .002431 | .003926 | .005456 |

The first independent field check still has a closure component above .01989, disk equation error above .01935, and a rim transverse mismatch above .000438. A lower integrated residual has not eliminated those local errors. Time degree, space degree and penalty weight changed together, so these two tests do not isolate the causal effect of any one change. For a separate test of the time restriction, one can extract individual phases of section 0, release the waist under exact inversion compatibility, and retain the same endpoints and cap metric.

The uncommitted section 0 archive 16507699219 has SHA256 694d8b83e22f4d59865982b2612b64d383f850786a98708844f591902e39048d. Section 1 archive 16506103987 has SHA256 b718a60168112bdbacfa4059f014b58e59de427ac8c66d33029ed6eeac90710c. Each contains the control state, optimization history and independent position and field diagnostics.
