# Closed fixed-metric returns after releasing 52 radial spans of each R464 wing

The full fixed metric is `b11c4e1a0ca9513c389399c3e9faf554dd618ed09c8dbaa8ca9eb32c718d78db`. The two SHA-verified fine R464 tensors `ed48d7a8` and `cc67bf31` supply the first 13 original radial spans on each side of the material equator, $116/125\le v\le1$. The remaining 52 former spans belong to the moving return. The collar cutoff, six original charts, complete four-mark metric and time interval $0\le t\le1$ remain fixed through refinement.

With $P_+,P_-$ the physical rims at $v_c=116/125$ and $r_0,z_0$ the axial upper-meridian coordinates there, use
$$r e_r+ze_z+(r/r_0)^2 A+(zr/r_0)B,\qquad A=(P_++P_-)/2-r_0e_r,\quad B=(P_+-P_-)/(2z_0)-e_z.$$
Two quintic masks on each outer chart match the physical first and second derivatives to the retained wing and vanish through order two at the flat join. The flat annuli retain their original local Frenet correction minus its original exterior at zero phase. The free world-position correction uses degree-five splines of the normalized complete return arclength, periodic azimuthal Fourier and Chebyshev time bases. Its first and last three spline controls vanish. The original equator acceleration adjustment is retained. The resulting position maps are closed and $C^2$, with continuous time dependence. No global embedding conclusion is used.

## Actual fixed-metric refinements

| Radial spans / Fourier cutoff / time degree | XYZ variables | Accepted steps | Independent relative Gram peak | Independent absolute curvature peak |
|---|---:|---:|---:|---:|
| 8 / 4 / 2 | 567 | 10 | .486784844468 | 3.54693468527 |
| 16 / 6 / 3 | 2340 | 6 | .318424129385 | 3.10896783950 |

Both independent evaluations use 27 radial offset samples per chart, 61 offset angles, 11 times and the additional endpoint and marker rows. The retained wings' peak is $4.175\times10^{-11}$ on both. The complete field digests are `20f82b15b50bb7b1c96db04f4fd503c0c6febac4cfefa8743c8eaae9c60c7d90` and `c9aedfcb6feeb0a2a2c2aa4659c198c132364a13faece8282a083e0e291a62c6`. The finer solve starts by true spline knot insertion and exact zero padding in angle and time. The two fit/checking grids are 12/31/5 and 15/39/7 for the 567-dimensional solve, and 17/37/6 and 23/53/9 for the 2340-dimensional solve. All these Gram and curvature peaks are finite observations.

## Directed size and all-E(3) material witness

At equatorial labels $u_j=(2j+1)\pi/4$ put $V(t)=\sum_{j=0}^3(-1)^jX_t(u_j)/4$. Translations cancel and $|V|$ is orthogonally invariant. The reverse triangle inequality gives $\delta_{\rm mat}\ge ||V(1)|-|V(0)||$. Direct evaluation of the actual finite Fourier series at eighth roots of unity with exact dyadic temporal coefficient sums gives $\delta_{\rm mat}>.195805168956$ for both fields. Each retains these exact four positions.

The actual retained portions lie within the complete original wings' directed initial support radius 1.773208610677. For the changed complement split each of $A,B$ and the two jet jumps per side into $a_re_r+a_ze_z+R$, taking the $x$ cosine-one and constant-$z$ modes and bounding $|R|$ by the norm of three componentwise absolute Fourier sums. Keep the signed meridian components through the full combination of transport coefficients and derivative masks. At $y=v/v_c$ those masks are $-v_c y^3(1-y)(4-3y)$ and $v_c^2 y^3(1-y)^2/2$. The four analytic radial regimes each use 1024 closed directed cells, the original shooting bracket and integer arithmetic at scale $2^{112}$. The zero-time flat Frenet patch displacement satisfies $.045(.0099)^2/2+10^{-7}<3\times10^{-6}$ by the original local alignment and height bound. The complete new uncorrected return radius is at most 1.832802900560. For each actual XYZ correction, sum its temporal control coefficients as exact dyadics at $t=0$. Partition of unity and nonnegativity of the radial splines bound the entire correction by the largest Euclidean norm of the componentwise absolute Fourier sums at a radial control. The resulting bounds hold for the entire initial surface.

| Field | Initial correction upper bound | $D$ upper bound | $\delta_{\rm mat}/D$ lower bound |
|---|---:|---:|---:|
| `20f82b15` | .045900982120 | 3.757407765358 | .052111769917 |
| `c9aedfcb` | .034346355335 | 3.734298511788 | .052434257287 |

No reach or image-separation bound has been transferred from a parent. The closure's Gram, embedding, tube and image separation remain open. The observed decrease is far from one part per million.

## Reproduction

Use NumPy 2.3.5 and SciPy 1.17.0. The existing Frenet-scale quadrature reports a roundoff warning at its requested tolerance. The directed bounds above consume the actual binary64 fields. From the topic directory run

```sh
node scripts/3f95_strong_waist_closed_bearing_trace_io.cjs /tmp/rims
OPENBLAS_NUM_THREADS=1 python scripts/2f975-closure-bearing-release.py /tmp/rims/parents.json /tmp/release8 --keep 13 --steps 10
OPENBLAS_NUM_THREADS=2 python scripts/2f975-closure-bearing-release.py /tmp/rims/parents.json /tmp/release16 --keep 13 --level 16 6 3 --fit 17 37 6 --guard 23 53 9 --warm /tmp/release8/latest.npz --steps 14
python -c "import numpy as np; np.load('/tmp/release8/latest.npz')['c'].tofile('/tmp/release8.bin'); np.load('/tmp/release16/latest.npz')['c'].tofile('/tmp/release16.bin')"
node scripts/2f975-closure-bearing-size.cjs /tmp/rims /tmp/release8.bin 20f82b15b50bb7b1c96db04f4fd503c0c6febac4cfefa8743c8eaae9c60c7d90 13 8 4 2
node scripts/2f975-closure-bearing-size.cjs /tmp/rims /tmp/release16.bin c9aedfcb6feeb0a2a2c2aa4659c198c132364a13faece8282a083e0e291a62c6 13 16 6 3
```
