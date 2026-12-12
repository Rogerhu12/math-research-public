# R2333. Three new physical spline fits at ten times on the fixed R2151 sphere

**Numerical evidence on independent materials.** Starting from the R2301 second selected position at ten times, fit independent spatial displacement coefficients against the unchanged R2151 initial metric. The worst held relative spectral errors at the three resolutions were respectively $1.137824$, $1.088157$ and $.902025$ parts per billion, against an incoming peak of $1.467576$ ppb. All thirty fitted slices improved on their own corresponding input when evaluated on the held material grid. These are ten fixed time sections.

Shoulder, disk, angular intervals|Position unknowns|Worst held ppb|Time of worst fit|Held ppb at the old peak $t=.0199404296875$
-|-:|-:|-:|-:
$(68,46,33)$|11,671|1.137824|.0199404296875|1.137824
$(92,62,45)$|21,311|1.088157|.0166015625|1.052478
$(112,76,56)$|32,227|.902025|.0166015625|.710095

Partition the 1,734 R2301 audit times by the eleven edges $0,.01,.018,.023,.05,.125,.25,.5,.75,.95,1$. Within each interval take the worst reported R2301 second-update phase. Use its saved full twelve-direction coefficients as the starting position; jets are recovered from the actual spectra and spatial splines, with the original waist normalization. The first two new spaces use the last two R2225 knot words. The third bisects the longest intervals in each middle-sized knot list until reaching the stated counts. The tied quintic atlas preserves the waist and the actual disk conditions. These fields add new spatial directions outside the previous simplex.

In each space use three fitting samples per material interval with offset $.371$. Run two regularized position updates followed by three reweighted Gram fits with exponents $3,7,14$, keeping the fixed linear waist marker. Compare zero and six step fractions using the actual nonlinear fitting spectral maximum, and require a sampled absolute curvature below $3.015$ for nonzero steps. After each update evaluate the physical position on the separate $(289,193,211,.127)$ grid. The maximum sampled absolute principal curvature over all thirty final held grids was below $3.004165$. The tabulated maxima decrease across resolutions, although some individual sections regress; for example at $t=.443359375$ the middle and final held readings are $.858791$ and $.886961$ ppb. The error and curvature of a continuous movie through these sections require their own evaluation.

[Fixed input and incoming positions](R2301-direct-continuous-time-selection-of-twelve-physical-directions.md) · [Complete solver and parameters](https://github.com/Rogerhu12/math-research-public/blob/cd814ed24499951fb3373b7c208637af441374da/.github/workflows/larger-6b811939-spatial-four-fans-1661.yml) · [Public run 48899753979](https://github.com/Rogerhu12/math-research-public/actions/runs/48899753979). The thirty ordered per-section reports have combined SHA-256 `ae04abd325f125bf9a8de35e3b994a6fe24b9b8b0423f008361ba311155dd9e2`.
