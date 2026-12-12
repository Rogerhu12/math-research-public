# R2611. A physical Cauchy development on a full shoulder annulus at eight clocks

The full material annulus $0.19\le x\le0.31$, $q\in\mathbb R/2\pi\mathbb Z$, admits the following sampled Cartesian developments of the R2603 data with the same original initial metric. At every positive clock tested, the fine independent grid measures all three relative Gram components through their spectral norm with peak below **.000089 ppb** before a return to the old exterior. The corresponding original annuli range from .321687 to 1.523965 ppb in measured peak. The computation includes binary64 approximations to the three characteristic clocks of R2599. It also evaluates a complete physical cutoff, whose worst sampled peak reaches 15.556673 ppb. The R2603 theorem supplies some common positive exact analytic width for all clocks. The concrete width .06 on either side here is numerical and covers the listed clocks.

| Clock | Original fine | Developed coarse | Developed fine | Fine with exterior cutoff |
|---:|---:|---:|---:|---:|
| 0 | 0.000000 | 0.000002 | 0.00000143 | 0.000003 |
| 0.015225380246798 | 1.523965 | 0.151056 | 0.00005761 | 10.233788 |
| 0.5 | 0.410296 | 0.229837 | 0.00005631 | 3.767844 |
| 0.972 | 0.321688 | 0.340898 | 0.00007094 | 5.765195 |
| 1 | 0.545429 | 0.408053 | 0.00008849 | 12.936416 |
| 0.07050112985249479 | 0.546739 | 0.099798 | 0.00005583 | 4.770422 |
| 0.9288468826073166 | 0.454735 | 0.304374 | 0.00008044 | 10.684564 |
| 0.9857955337261094 | 0.497036 | 0.086253 | 0.00005074 | 15.556673 |

Values are sampled maxima over both sides in ppb, rounded upward. The initial exact displacement is zero. The $t=0$ row measures the floating reconstruction floor. Each field on a positive-clock row is an actual position evaluated at the original material labels.

At $x=.25$, use the length-normalized R2603 curve $\beta=\gamma P_t(\psi(q))$ and its three-equation radial derivative $W$. Hold the three Cauchy equations of R2603 with $g_0$ and integrate $D=Y-P_t,\ W_{\rm err}=Y_x-P_{t,x}$ on both sides. The frame with rows $Y_x,Y_q,Y_{qq}$ determines $Y_{xx}$ uniquely. Periodic Fourier differentiation acts on the small displacement, while the original six jets are reconstructed directly from the native body. The radius step is $.06/M$, with RK4 at each step. Use $(N_q,M)=(144,48)$ and $(224,96)$. The degree cutoff is $N_q/2-3$. Shared displacement, derivative and acceleration at each radial knot define the physical quintic Hermite interpolation. At both ends of the support the displayed cutoff is flat through order two. Its value is one through $|x-.25|\le.03$ and decreases by the quintic smooth step to zero at $|x-.25|=.06$.

Reconstruct the native jets separately at the independent shifted angles $(j+.371)2\pi/N_q$ and at every radial quarter step. Differentiate the actual Cartesian interpolant there. Compute the original Cholesky-whitened spectral Gram norm for both the complete developed layer and its physically tapered version. No cone projection or per-node choice changes the reported norm. A single interpolation estimate does not establish the continuum spatial maximum or the metric at intermediate clocks.

[Public run 48959029753](https://github.com/Rogerhu12/math-research-public/actions/runs/48959029753) · [Immutable program](https://github.com/Rogerhu12/math-research-public/blob/ac49425b01306234dcf1c848307b05980c21540d/.github/workflows/larger-6b811939-real-nonlinear-full-circle-cauchy-development-at-three-time-roots.yml). Each JSON contains the six nested radii on each side at both resolutions, the original error, taper, and actual displacement and gradient charges. SHA-256 in row order:

```
64fde404dbf549cb5532eb1a62d8255a15275b2e941602db541ba479cd8f5a53
5a3450b8f8d4eb1afb6ac9f15a8fe19af1ceb29e78ea1dfc014ae2de03e41568
8530f91632c1794a10533eeca4c9e4f61601d0b38565cdf1272a66193102946e
33f27327314f91b14465b4831901e86f86fd4d524ac1eab864c155a2a80de22e
688a6f6f110283ab0350d7582f70b85721e132fa1c18a448535c695021ce19a9
e7874808a4ac7fba39160f437faa5da4e287362127caca689796f316f8d60e57
9b844fa114d2839049c2abdfe193008abc17098114aa0e71d3aa4e3f98a976c3
a909261ec46b3cb85b5573b998466cc350005cacc104084151e3760f19675bab
```
