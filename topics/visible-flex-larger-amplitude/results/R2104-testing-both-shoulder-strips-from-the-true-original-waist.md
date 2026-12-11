# R2104. Signed tests starting at the true original waist

**Proved reduction.** The flux on $x=27/16$ cancels if the test field has the same material value there from its two sides and the physical shape tensor is continuous. Therefore a weak Codazzi test on the full shoulder $0\le x\le16/5$ can use the original R2000 waist data and the true polar cap without taking a computed Cauchy trace as an input. At $x=0$ the two physical shape components needed for the flux are exactly $(1-t)(n_0,m_0)+t(n_1,m_1)$ by R2000. The calculation evaluates these from the two endpoint immersions and the material normal. The positive-curvature sign at a fixed material point is inherited from the initial physical endpoint as in R2028.

**Numerical evidence.** On this larger domain the new attained ratios are below .70 for both critical clocks. The values greater than one in R2092 and R2100 concerned the shorter domain with the separate R2016 incoming trace. The full-domain readings supply no upper bound for the optimum over all fields and no existence result for a filling.

| Clock | Restriction on the polar rim | Independent ratio after coarse training | Independent ratio after fine training | Fine field's independent centered load | Fine field's independent capacity |
| --- | --- | ---: | ---: | ---: | ---: |
| 30 | free | .690749 | .697231 | 2.123577 | 3.045729 |
| 32 | free | .675636 | .684716 | 2.188183 | 3.195755 |
| 30 | identically zero | .458864 | .459010 | 3.095127 | 6.743043 |
| 32 | identically zero | .457034 | .457272 | 3.065744 | 6.704413 |

Use a local Legendre coordinate $\zeta\in[-1,1]$ separately on $[0,27/16]$ and $[27/16,16/5]$. For each of the 26 vector/angular labels prescribe an arbitrary cubic on the first interval, then its ending value plus three terms $b_j(P_j(\zeta)-(-1)^j)$ on the second. This represents every continuous piecewise cubic with these angular labels, a space of dimension 182. Impose zero value on the outer edge to obtain dimension 156. The weak identity follows by testing on each strip and adding, so a jump in the radial derivative of a test field is allowed. Compute each strip's exact pointwise signed support using its own strain, Gaussian curvature and area element before adding its quadrature. For the free tests the polar part uses the R2076 centre, with sampled absolute conormal allowances .022976 and .019658 at fine training. For the polar-zero cases that boundary contribution vanishes identically in the constrained basis.

The two training resolutions use 27 and 49 Gauss radii *per strip* and 144 and 288 angular points. Each independent audit uses 65 new radii per strip and 512 angles, at the same curvature ceiling 3.014. The calculation uses the balanced parameter of R2004 and the R2076 cap comparison data. It does not read the R2016 numerical tensor.

[Run 48899411327](https://github.com/Rogerhu12/math-research-public/actions/runs/48899411327) used [workflow dea55a35e90e9427e667583859f509e9411bc1a7](https://github.com/Rogerhu12/math-research-public/blob/dea55a35e90e9427e667583859f509e9411bc1a7/.github/workflows/larger-6b811939-osc-frozen-metric.yml). The four archive SHA-256 digests in clock order, each free field before its polar-zero field, are `1143753c782608484c2dcb1d87f8f31d064dadf97924ac56359c2f66ecceda8f`, `8ed86e21d9ce68c9ef7ebd2e08d57f87ac084d8ce3321682418b1e8532fc8a06`, `478f147cd3428a0476557a8f6a2ff90f844a3b7b9fa8345f3803ba73dc4f794e`, `1995af852e73d869263aba0229647d21869820458aa76f43ba9f3c96bedfc845`.
