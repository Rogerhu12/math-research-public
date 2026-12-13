# A northern frame and both derivatives at a fifteen-percent planar waist

**Numerical initialization.** The [Node script](../scripts/r940_export_the_northern_sphere_frame_and_two_shape_derivatives_at_a_large_planar_waist.js) exports the upper half of the shooting calculation, including its three-dimensional positions, orthonormal frames, shape entries and material labels. It has no dependencies. The purpose is to initialize a coupled optimization, especially one that can move both the profile and the immersion. The best resolved region includes the waist. The forward continuation across the positive part of the ramp is sensitive at higher resolution. **The frozen data fail the refinement test.** The approximate displacement is about half of the target and the movement by pure angular translation has constant unmarked image.

## Parameters and use

The conventions and equations are those of the [earlier shot](R940-a-shooting-test-at-an-order-one-waist-mode-with-polar-and-two-sided-normal-checks.md). This time $b=1.458$, $q=2.13$, ramp width $.183$, $c_1=-.66275$ and $\beta=.4951621323660736$. The script includes the 18 fitted waist coefficients and this last parameter. Run it without options for the diagnostics. Use `--rows` to direct the full output to a local data file. The optional `--fit` repeats the Newton fit from a nearby eight-mode seed, then at 12 and 18 modes. The frozen coefficients are used by default for reproducibility.

Requiring the file from Node exposes `rows()` returning an array of 145 angular rows between the waist and the pole, including both. Each row carries $s,R,R_p,K$ in fields `s,R,Rp,K` and the list `samples`. Here $s$ is meridian arclength, increasing to about $2.19491236$, $R$ is intrinsic angular radius, $R_p=dR/ds$, and $K$ is Gaussian curvature. The array for each of the 49 ordered quadrant samples in a row is
$$
          [\,\theta,\ \theta_\eta,\ k,\ m,\ n,\ X(3),\ T(3),\ E(3),\ N(3)\,].
$$
The four triples are position, meridian tangent, angular tangent and exterior normal. Use $\eta=i\pi/(2\cdot48)$ for uniform auxiliary angle, $0\le i\le48$. Material angle $\theta$ is nonuniform. Its Jacobian $\theta_\eta=HW$ is transported to the end of the ramp, then frozen along each polar meridian. For material Fourier integrals use this weight in a trapezoidal rule and mirror extension. The positions in the other quadrants use the vertical coordinate reflections, and those in the lower half use the horizontal reflection. The pole row keeps the separate numerically integrated frames as angular limits.

In these conventions the registered first and second derivatives are prescribed by
$$
 \begin{aligned}
      X_s&=T,\qquad X_\theta=R E,\\
      X_{ss}&=-k N,\qquad
      X_{s\theta}=R_p E-RmN,\qquad
      X_{\theta\theta}=-R R_p T-R^2 nN .
 \end{aligned}
$$
These entries are from the integrated frame and intended shape equations. Derivatives of an interpolated position array must be checked separately. The arclength accumulation uses Simpson quadrature with the same stage speeds as the spatial integration.

## Measurements and limitation

The default grid gave sampled diameter $2.93869110$, highest absolute curvature $3.40117049$ and sampled two-sided radius $.29401643$. As before the radius comparison over pairs only uses a subsample, here 3333 representatives before reflection. The [parallel-diameter tests](../results/R940-the-whole-shift-amplitude-between-two-diameters-on-each-material-parallel.md) both selected the waist axes at the same sampled value $.44095731$. The resulting numerical ratios are $.15005228$ for the angular shift and $.10005013$ for the radius. The actual maxima on the continuous surface have not been enclosed.

With fixed coefficients the following were observed in double precision. The columns give the number of polar modes, the quadrant angular resolution, the two transport panel counts and the polar count, then the maximum joining discrepancy of $u,v/q$ and the largest component defect of the integrated position and frame at the pole.

| Modes | Quadrant | Panels | Joining discrepancy | Pole defect |
|---:|---:|---:|---:|---:|
| 18 | 48 | 78, 36, 60 | $5.75\,10^{-7}$ | $1.84\,10^{-7}$ |
| 20 | 52 | 126, 56, 88 | $8.77\,10^{-7}$ | $5.85\,10^{-8}$ |
| 24 | 72 | 140, 64, 100 | $.11323$ | $.00216$ |

On the last run even the curvature-based ratio fell to $.099964$. The ramp includes part of the elliptic region, so one candidate for improving this calculation is to impose a polar boundary condition on the whole positive region and stop forward transport closer to the sign change. The present residuals are not metric-error estimates. These data are supplied only as a nearby whole-domain initial guess.
