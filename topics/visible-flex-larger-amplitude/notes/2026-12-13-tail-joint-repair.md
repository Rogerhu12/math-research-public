# A joint initial update for the terminal interior times

**Numerical evidence only.** The common Schur step of the thirteen-position B test was applied to the terminal interior clocks on a different input. Start at R2698 and add the three actual $(1229,768,92)$ fields at octic interior indices $4,6,7$ of $[.972,1]$, using the R2151 background and the secant of the full endpoint corrections. The starting positions at the other clocks are the fitted R2698 positions. Include the initial field among the unknowns. Each optimization therefore produces a new metric and cannot be counted as refinement of R3162.

Use grading $.76$, ten stages of spectral clipping with simultaneous initial and moving corrections, choosing the stored best trial for the largest residual. Recompute the initial Gram from those actual positions for each of the two independent grids (shifts $.317,.863$). Spectral maxima below are in units of $10^{-11}$, rounded up by column.

Moving clocks | Additional space | Training peak | Held peak 1 | Held peak 2 | Largest held clock
---|---|---:|---:|---:|---:
$.972$, three interior, $1$ | $274,180,72$ | 3.150 | 3.214 | 3.198 | 1
Thirteen and three interior | $180,114,49$ | 2.927 | 2.977 | 2.974 | 1

At the three interior clocks the second solve gives respective two-grid upper readings $1.892,2.875,1.979$ in these units. At $.972$ it gives $2.315$. Thus the lower-band common update alone misses even the old last two positions. Further joint updates need to address the endpoint loss. There is no continuous-domain inference.

[Run 49062317172 source](https://github.com/Rogerhu12/math-research-public/commit/f1625339e48160418b04d6df7d04ae51439757d8), parts 0 and 1. Use the archived row 1 input and three held states specified in the source. SHA-256 of the reports followed by the two state digests

```
6c7f346da5663cc110c790dba17af661456e7cb889b99abda189a059d5465c01
b046a16e70a8a2292ccce2719f17018be61445b8546526c46916abab8f22797c
5276876c898b162522b10321bd17e72c2e6a991c967ea3b90b1d514592233da2
2302403c76e49ddf4f7dc48524300d576275be8a4b57ad379863857644d3c694
```
