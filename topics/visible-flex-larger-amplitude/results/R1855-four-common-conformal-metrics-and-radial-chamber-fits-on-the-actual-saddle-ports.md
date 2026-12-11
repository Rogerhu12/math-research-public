# Four common conformal metrics and radial chamber fits on the actual saddle ports

**Status.** All four prescribed two-level fits returned. One final word produced positive sampled spherical development data for all 13 test phases. Its scalar defect, developed inner positions, support margin and Cartesian Gram errors all missed the requirements. No continuous solution or quantitative global tube follows.

## Fixed physical data and fitted variables

The physical ports are the complete moving low saddle and the four-turn belt of R1851. Use one common scalar $C$ and one common time-independent conformal factor $\omega$ on the material quarter, $g=e^{2\omega}(dU^2+C^2dV^2)$. For each time the actual sought squared radial height is $\phi=|F|^2/2$. In the four distinct fixed material clocks the quarter angle is $\frac{\pi}{2}(V+\beta_i\sin(2\pi V)/(2\pi))$. The pairs $(\beta_0,\beta_1)$ are $(0,0),(.18,-.13),(-.19,.19),(.04,-.22)$ for the even, spread, reverse and tube words, respectively. Each prescribes the correct full boundary lengths and radial tangents; it restricts the unknown physical solution.

The common $\omega$ uses the exact edge clocks and the two signed geometric normal derivatives of R1843. All five time states of $\phi$ use actual position, first radial derivative and second radial derivative at each port, with the tangential derivatives derived from the same positions. The transverse first and second jets are locally extended with an even positive angular kernel, a finite cubic representation, and a true-trace correction on each rim. Shape variations of $\omega$ vanish quadratically and those of $\phi$ cubically at the two rims. The time coefficients are continuously interpolated. Independent native central differences of the objective agreed with the differentiated directional derivative on all four starting words; the largest absolute discrepancy was about $.000034$ on a derivative of size 1580.

The signed radial equation used the untruncated numerator
$$
 E=\det_g(g-\nabla_g^2\phi)-K_g(2\phi-|d\phi|_g^2).
$$
The optimization included penalties for this equation, failed positivity, excessive estimated curvature, the initial radius and the developed rim discrepancy. During optimization finite surrogate denominators and a mask made trials with indefinite spherical metric evaluable. The reported Cartesian test used only phases for which every sampled ray passed all positivity gates. For these phases it propagated a proper spherical frame from the true belt by a midpoint matrix exponential along every complete $U$ row and differentiated the resulting actual positions on an independent grid. The midpoint exponential does not preserve the continuous $UU$ row after spatial sampling and differencing; the residuals below are the actual numerical position derivatives. No Gram value is assigned to a rejected phase.

## Original returns

The coarse and fine iteration ceilings were 60 and 90. The fine reverse fit stopped at its native convergence condition after 67 iterations. The other three reached 90. The final independent grid used $47\times65$ material points and 13 times, with derivative step $.000025$. The original fine-node values are:

| Word | Common $C$ | Minimum $p^2$ | All-ray admissible phases | Largest radial equation defect | Worst developed Gram discrepancies on those phases |
| --- | ---: | ---: | ---: | ---: | --- |
| even | 1.62406 | -86.137 | 10/13 | $6.294\,10^8$ | 1.000, 274.9, 154901 |
| spread | 2.06698 | -9.5171 | 11/13 | $2.992\,10^7$ | 1.019, 243.2, 89040 |
| reverse | 1.79279 | -74.671 | 2/13 | $1.832\,10^9$ | 1.299, 174.9, 31486 |
| tube | 1.91934 | .031949 | 13/13 | $2.136\,10^7$ | 1.000, 88.78, 9760 |

For the tube word even the zeroth phase had developed inner-rim position error $5.53$ and the phase $t=1/3$ had error $6.21$. The inferential shape-operator formula from a formal radial solution did not give the curvature of an exact realization of these data. The common conformal factor ranged up to $7.88$ in this word, making a coarse transverse spherical development particularly inaccurate. The selected material clocks, finite unconstrained interior conformal modes, direct scalar residual and soft penalties therefore did not realize the two physical ends simultaneously. Positive $p^2$ alone is insufficient for the full geometry. The actual smooth boundary-value problem and other common metrics remain open.

For exact reproduction of run 48732973015 see [the four physical source and output identities](../notes/2026-12-11-r1855-common-metric-radial-chambers.json) and the [immutable-workflow source restorer](../scripts/r1839/restore_workflow_sources.py). Both fitted states of every original word remain identifiable from their numerical artifact.