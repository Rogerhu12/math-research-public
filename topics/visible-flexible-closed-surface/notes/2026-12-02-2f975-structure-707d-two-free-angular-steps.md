# 707d: two physical steps in its own angular-mean Gram problem

**Finite numerical evidence.** Input $X$ is the real 256-span, 91-mode field `707d7b491b947f2e9b62bd5058b78718b06fbf4a40e5f5223625f5bfabd2a8e6` (NPZ `4c43a8515520335c075a6c41a56e00cb29ddf0faa6acbf31678e6084d6ffdc2d`). Keep all four original material marks and the complete R435 material/time domain. For each new physical field compare its active Gram to its **own** $\operatorname{diag}(\overline E(v),\overline G(v))$. Thus the direct physical solve seeks the vanishing nonzero angular Fourier coefficients. Its reference varies, so its results do not establish convergence for a single frozen metric.

The D3 symmetry makes $E,G$ even, $F$ odd, with period $2\pi/3$. Its position has degree at most 91, so $E,G$ have degree at most 182, with nonzero frequencies divisible by three. On $[0,\pi/3]$ equally spaced midpoint quadrature integrates $\cos(3ku)$ exactly for $0< k<2n$, by the cosine sum. Every used mean is exact in real arithmetic at $n\ge31$. The extra endpoints included for observation are omitted in the mean. The full-circle mean of $F$ is zero. The analytic Jacobian of $(E/\bar E-1,\sqrt2F/\sqrt{\bar E\bar G},G/\bar G-1)$ differentiates both denominators. Candidate evaluation directly recomputes the three nonlinear components. The 257 radial control rows each contribute 15 free Cartesian channels, for 3855 actual variables. All remaining angular coefficients of the parent retain their actual values.

On the upper planar chart the spline coordinate is $\ell=L-(r-1.02)$ and on the lower chart $\ell=r-1.02$, as in the complete physical factory. The active support has $0\le\ell\le L$. Every original mark has $1.007\le r\le1.013$. The native angular deformation is also zero for $1\le r\le1.02$. There is a positive collar between each mark and the changing field, so the complete static induced metric, including the four real marks, is exact there; no mark cross term is dropped. The active raw motion $R_h X(v,u-h)$ shifts each active first form through the same azimuth, so its full-time angular-mean error equals its initial full-circle error.

| Input or accepted field | Step | Fitting peaks (ppm) | Third peak (ppm) | Third RMS (ppm) | Third $\max|\kappa|$ |
|---|---:|---:|---:|---:|---:|
| 707d | — | 69.07713, 69.10268 | 69.02577 | 32.80314 | — |
| bd8dccb8 | .5 | 40.75345, 40.49499 | 41.03932 | 17.65811 | 2.598098 |
| 0da45f4c | .25 | 34.26563, 34.35067 | 34.73376 | 14.01248 | 2.699462 |

The final field has exact equator triangle bound $97982682239867746065193/(5\cdot10^{23})$; the first has $195972300444372701363239/10^{24}$. Sampled $2\max|X|$ on the third layout was 3.687525 and 3.687596. Final sampled support exceeds .42728. The third proposed direction had no acceptable line fraction. Against the separate old 53d reference, the two new *physical* fields had peak .484847 and .448916 on the third mesh. The table uses their own angular means instead. Their continuous physical geometry is not inherited from any other field.

| Step | Coefficient SHA-256 | NPZ SHA-256 |
|---|---|---|
| 1 | `bd8dccb8d54fb538b7aba8b21454ca4514efe51a6a9d764ac0a699734460d256` | `e8ec27b29eb0354adbae4fcc12490f3d4839017c8ee26e8d58988fe55b76f2dd` |
| 2 | `0da45f4ce527883339e4bcb57f9bd6b478a88446667662a510204786e9034a90` | `6e10dc6edf7e61fe8f227176a2dd79a369b1202aedeaaa0b9b592ab09ea45862` |

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -u scripts/2f975-structure-free-angular.py "$parent707d" "$reference53d" "$out" --fit 256 --angles 61 --nm 15 --steps 3
```

The fitting meshes used $(256,61),(293,75)$ and the independent mesh $(521,91)$ plus all active chart endpoints and the equator. The underlying 53d reference is used for loading the unchanged native field and for a separate geometry/old-form observer. Source SHA-256 `40747f52d7640e58cdd801ea63820564a8a93b358df5bf6be80eb3aabc81c803`; emitted JSONL SHA-256 `ab3709bfbac0e038e4e1de0efda47f69c645aa8a5d684f6fd908cfcc72477c99`. All space-time metric and geometry claims beyond these finite observations require their own continuous certification. The next physical solve must pay the active curvature site, retain the existing observers, and evaluate on a finer one.
