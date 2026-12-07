# Reciprocal double-spindle quarter-clock replay

The two complete polar disks use the strong spherical spindle patch with mouth radius $R=23/20$. The shoulder has a nonplanar reciprocal waist. The replay reconstructs a continuous comparison family, its frozen metric diagnostic, and three meshes with common material labels. The largest sampled relative Gram error is 0.5147169968568196. This leaves the fixed-metric requirement open.

## Surface and material clock

Put $h=\pi/2$ and $a(\tau)=27/40+\sin^2(2\tau)/4096$. The northern map at material phase $\tau$ is $F_{a(\tau)}(t,q+\tau)$. On the protected disk this is the original spindle immersion in its intrinsic polar coordinates. On the shoulder, the cap position, first radial derivative and second radial derivative enter through quintic Hermite interpolation at the mouth. The independently generated Fourier and radial spline controls are held fixed as $a$ varies.

Write $x_c$ for the mean axial coordinate of the waist and $A(x,y,z)=(2x_c-x,z,-y)$. With both polar charts parametrized outwards from their poles, the southern chart is $A F_{a(\tau)}(t,q+\tau+h)$. The radial direction reverses in a single cross-waist chart. The shoulder basis imposes the resulting positional, negative-first-jet and positive-second-jet equalities around the entire waist. Angular differentiation supplies the corresponding mixed derivatives. These conditions and the full cap mouth jets give a closed $C^2$ map in each phase. The material return is $Y_{\tau+h}=Y_\tau\circ P_h$, where $P_h(t,q)=(t,q+h)$ in both charts.

The frozen diagnostic tensor is $g=16^{-1}\sum_{j=0}^{15}Y_{2\pi j/16}^{*}e$ on the same material points. The cap tensor is exactly $ds^2+\sin^2(s)dq^2$. Finite rotation permutes the 16 summands. The same tensor is used to measure the maximum absolute generalized eigenvalue of $Y_\tau^{*}e-g$ relative to $g$ in each of the 17 reported phases. The maximum is measured on the shoulder and the cap error is zero analytically.

## Physical measurements

The measurement uses 81 radial shoulder stations and 128 azimuths per phase. The diameter proxy is twice the maximum sampled distance from the waist-axis center over the caps and shoulders. Each phase uses the analytic full-cap curvature maximum and both principal curvatures computed from the six Cartesian shoulder jets. The curvature product uses the initial centered diameter proxy throughout. The following are finite-grid measurements.

| Quantity | Measured value |
| --- | ---: |
| Initial centered diameter proxy | 2.727107406517696 |
| Maximum full curvature times the initial proxy | 9.56532343065711 |
| Minimum outward support over both complete charts | 0.4855437849388081 |
| Initial quarter-shift four-label lower bound divided by the initial proxy | 0.22715450701656636 |
| Maximum error against the single frozen reference tensor | 0.5147169968568196 |
| Vertices and triangles per mesh | 12,194 and 24,384 |

The four labels consist of two half-turn-related northern points and their two southern copies. For a comparison of two material angles on that latitude, their rigid-motion minimax is the distance between the pairs of cylindrical radii and absolute axial heights relative to the waist center. This gives a lower bound for the complete labeled surfaces. Three angular quadratures with 64, 128 and 256 nodes estimate oriented enclosed volumes of 5.379478910306827 at phase zero and 5.3819582245848085 at phase $\pi/4$ on the last grid. The corresponding surface areas are 16.63872785788565 and 16.640313654285464. The separate continuous certificate [R1375](../results/R1375-a-thick-macroscopic-s4-double-spindle-comparison.md) now proves all-time reach and positive unlabeled image displacement for this same fitted word. The all-domain common-metric bound and fixed-input convergence remain open.

## Cold replay

Use the public `generate_spindle_clock_movie.py` with SHA-256 `e0b2374b6bc348c58d5f88e236552e63cee7d6b44078ef8d05ae435a1212a3a7` alongside the three new source files. The dependency provides the spindle, its jets, the analytic and spline bases and their Cartesian reconstruction. Its previous replayed SHA-256 `4535f7ac02b7e054548731cff7f632fb5afb98379eaae3912d0d923c9c655f1c` differs only in the old movie's own reporting functions `measure` and `main`. The S4 scripts implement their measurements separately. The native identity below used Python 3.12, NumPy 2.3.5 and SciPy 1.17.0. Fitted axes and Fourier or spline coefficients are generated at runtime.

```bash
mkdir -p work
export OPENBLAS_NUM_THREADS=1
python computations/spindle_s4_axes.py --runs 4 --n 28 --m 3 --name work/axes
python computations/spindle_s4_body.py work/axes.json --J 4 --M 6 --nt 25 --nq 48 --cw .09,.45,1.2 --steps 28 --name work/body1
python computations/spindle_s4_body.py work/axes.json --resume work/body1.json --J 5 --M 8 --nt 32 --nq 52 --cw 1.6,2.7 --budget 9.05 --steps 31 --name work/body2
python computations/s4_spindle_clock.py work/body2.json --out work/movie --q 128 --t 81 --phases 17
```

| Source or generated replay artifact | SHA-256 |
| --- | --- |
| `spindle_s4_axes.py` | `c3860a71e6490604a867d8f5af0dcadee9790c27387cd68d8646b63a412bb65c` |
| `spindle_s4_body.py` | `52b2d07193712a34e013d82f38c772aba5913bbbd6a4080e00cdd5a173b14b42` |
| `s4_spindle_clock.py` | `b16e7bddbe3cac061336ce70edb9b76133bb431ef6a7d3fb97ebdec489b18a3f` |
| `work/axes.json` | `d2d168669e5f557e79ca7512ffc97a1585e3d72b109c16459d85e2890b80ba6c` |
| `work/body1.json` | `723e8cfd90ed96f5d11e3b78b37c17241a24aff4b7547a9c6a307bd90ad30246` |
| `work/body2.json` | `ae08ac4402507d1074873df7ab83eedf2fd31e7be8d5e46ec91b5383a08342a1` |
| `work/movie/phase0.obj` | `d56da3a858f27c4f9cb2712d819c2f149d0ede071cc2025c8c7da3f93160f964` |
| `work/movie/phase1.obj` | `dfc8a27be7c0fe815ab27e808aad09e263355310b37e99ed68fcd06a9025cb65` |
| `work/movie/phase2.obj` | `c2572d2766826634696e17897948ff810cef33d65b599893e869338444633038` |
| `work/movie/receipt.json` | `f93399efa39e731242a3a33f62c42f413795bf0bd2eaef5d8c5d03dda8d3204a` |


The complete source links are [spindle_s4_axes.py](../computations/spindle_s4_axes.py), [spindle_s4_body.py](../computations/spindle_s4_body.py), [s4_spindle_clock.py](../computations/s4_spindle_clock.py), [export_s4_surface.py](../computations/export_s4_surface.py), [cert_s4_global.cpp](../computations/cert_s4_global.cpp). Generated arrays and meshes are runtime artifacts, not committed inputs.
