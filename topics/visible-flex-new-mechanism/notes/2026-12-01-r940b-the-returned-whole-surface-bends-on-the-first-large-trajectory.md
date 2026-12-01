# R940B0. Whole-surface bends on the returned first large trajectory

The public run [46596933758](https://github.com/Rogerhu12/math-research-public/actions/runs/46596933758), job [142468253939](https://github.com/Rogerhu12/math-research-public/actions/runs/46596933758/job/142468253939), completed successfully at 07:20:57 UTC on 2026-12-01 using commit `e0bdff379759d4b56e5715e63c65e47dff80fdf3`. It read the coefficients of the original first-trajectory large trial and evaluated physical bends defined by a single scalar field on the whole material sphere. The selection retained the original B0 trajectory. New accepted physical changes and new material registrations both numbered zero.

| Physical trajectory | Largest sampled relative Gram error | Largest sampled $0.1D_{\rm sample}\lvert\kappa_i\rvert$ | Largest signed normal-ball defect | Finite-label displacement lower bound divided by sampled initial diameter |
|---|---:|---:|---:|---:|
| Retained B0, union of the three new rules | 0.050541939984722006 | 0.9891793072428969 | $-1.0449881968532451\,10^{-10}$ | 0.008138622291720504 |
| Exploratory large body, original index $-1$, zero additional repairs | 33.49905251577424 | 11.685995908568291 | 1.0501155876952233 | 0.3099416442934861 |

The positive normal-ball defect on the large trial identifies a penetration on the measured labels at the test radius. The angular and temporal rules sample a finite set. The smaller negative value on the retained body records the maximum over that set. The denominators in the amplitude column are sample diameters.

On the unchanged initial body the run also constructed a 6,074-vertex, 12,144-triangle oriented cycle. The rational ray in direction $(1,1,1)$ crossed it once at the proposed inner point. Assuming initial reach at least $1$, the stated identification of the inner normal ball and uniform absolute vertex-position evaluation error at most $10^{-3}$, the returned conditional initial-diameter upper bound was $6128282012958718470694799/590295810358705651712000$ (about $10.381714$). The run did not establish those geometric and evaluation hypotheses.

The new exclusive scientific cost was $279382922981$ ns. The [official artifact](https://github.com/Rogerhu12/math-research-public/actions/runs/46596933758/artifacts/15461992088) has 53,335 bytes and SHA-256 `a4c7606a2748cc30edcaab91f56e8f44cf1983eb9bbd6884254b61be24b6838e`.
