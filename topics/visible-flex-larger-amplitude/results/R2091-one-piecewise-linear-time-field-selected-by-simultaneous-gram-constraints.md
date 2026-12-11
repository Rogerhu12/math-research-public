# One piecewise linear time field selected by simultaneous Gram constraints

On the finite closed sphere of R2118, the same initial metric, material charts and initial position are retained. Two continuous corrections in the R2087 displacement spans give smaller maximum spectral defects than the original motion on the same independent space-time grids. The coarser correction has the smaller maximum. These computations establish a full-time improvement on the tested material points. A bound on the intervening spatial points and a sequence converging to zero are still needed.

| Spatial panels | Nonlinear fit grid before and after (ppm) | Independent grid before and after (ppm) | Time envelope at the separate spatial nodes (ppm) | Largest sampled position change | Largest sampled whitened gradient change |
|---|---|---|---:|---:|---:|
| 60, 38, 27 | .8021644 to .7152942 | .7842478 to .7140632 | .713363 | .000002402 | .00006401 |
| 84, 54, 37 | .7852001 to .7295249 | .7804902 to .7579252 | .749878 | .000000876 | .00001989 |

The independent space grid uses four offset samples per spline panel and both axes and rims. Its 65 equally spaced times include the control times, with those controls added separately when necessary. The poles use the true Cartesian jet. At these positions and times the respective largest absolute principal curvatures are 3.01511 and 3.01551, both attained initially. No geometric inequality on the changed sphere is inferred just from these sampled values.

## One correction over the entire interval

Let $V_i$ be the nonzero returned Cartesian displacement fields of R2087. For one row, use
$$
  F_t=P_t+\sum_i c_i(t)V_i,\qquad c_i(0)=0,
$$
where $P$ is the fixed R2118 motion and the coefficient vector is continuous and piecewise linear on a fixed dyadic partition containing the original spline times. Bound each coefficient by 1.25 in absolute value and their sum of absolute values by two at all knots. The same bounds hold between knots. The spatial two-jet and the material identifications are inherited from the basis. The displacement at every time is evaluated on the common material domain.

Use the full initial-metric orthonormal derivative frame $A$ at each sampled point and the derivative frames $B_i$ of all $V_i$. The linearized Gram difference is
$$
 E_{\rm lin}=AA^T-I+\sum_i c_i(B_iA^T+AB_i^T).
$$
At each joint iterate, choose the extreme signed directions both globally and from six meridian blocks, including points suggested by the actual quadratic residual. A linear program imposes their inequalities jointly across the time mesh, with a small coefficient penalty. Eight rounds use 97 or 193 evenly spaced times together with all control knots and their midpoints. Compare the eight returned trajectories at four global scales with the zero correction by evaluating the full nonlinear Gram at every fit point. The retained scale was one half for the first row and one for the second. This selects a single trajectory on the whole interval.

For the time envelope use the R2087 cosine-coefficient bound at two offset samples per spatial panel. With a piecewise linear field the derivative numerator has time degree at most 26, its Gram numerator at most 52, and the positive squared denominator degree at most 50. The 57-node transform and 384 cosine-angle subintervals therefore include the full degree. The enclosure evaluates exact polynomial bounds with floating-point coefficients. Spatial enclosure and directed rounding are separate tasks.

## Reproduction

Run 48839765030. The complete span.py source and both upstream file paths are in .github/workflows/larger-6b811939-simultaneous-loewner-exchange-on-the-frozen-spline-displacement-span.yml at commit 4040d5dfe0b5ded7d243f987d257cfcd21f42c1b. Use NumPy 2.2.6 and SciPy 1.15.3. The original R2118 state and both independently completed displacement inputs are pinned in R2087. The program reads the completed controls and does not repeat their fits.

| Job | Actions archive and bytes | Archive SHA-256 | phase-span.npz SHA-256 | loewner.json SHA-256 |
|---|---|---|---|---|
| 150176218436 | 16553571161, 520317 | 62db828cce569db0e1aa5c6fd49d4e3b0834a7bd3a688f92c66f19243c17189b | 65ab160af23204dce93ef93a44ed52a1086a1d1d8655448bf585180f6076ac27 | 15d5c0b0a8ba53a8a3d79bfdf1fedbbf667fea4a423afaf6987e6dd7650b222d |
| 150176219452 | 16552736910, 1713245 | cab61f56323b1605fa10881d8652b621a6614b0e012287b12a8b96882d431a1d | 0d28d61605e783a665c5b26c3101f1c067a27578458f3efdc8d40c4047ca6dfa | 702abfa1b276af52496c62a03e45912e464f63d2435de2972a8b3210c2f83734 |

## Subsequent archive check

The first run of the common-displacement reader, 48841980536, downloaded archive 16553571161 and verified its outer SHA-256 shown above. Both jobs stopped at the inner file checksum before starting the scientific solve. An independent read in run 48843651665, job 150190044210, found a 508301-byte phase-span.npz whose SHA-256 was 0d28d61605e783a665c5b26c3101f1c067a27578458f3efdc8d40c4047ca6dfa. The included report gave the same inner digest. The shapes in this downloaded file are the 60, 38, 27 panel signature, 21 time knots, a 21 by 8 coefficient matrix, and an 8 by 8259 spatial basis. Applying the original endpoint evaluation directly to those arrays gives 0.7412068852172781 ppm.

This conflicts with the inner byte identity and numerical endpoint reported by the original coarse job. The table above records that job's output. The later downloaded state is separately identified by the following SHA-256 values on contiguous array bytes: knots 1376dc522a2314d5d86e8ab83b3119fa91a6b0f9e5ddb364c23ad44c8070bca9, coefficients c86bb18abda8bf07b0fcebbedfb354c83094dd36c0378c80233ae894dad4dd06, basis 818246bc8cb1dd98b1169233d135593f432c823ac074dce2060e394a408d8ec0. A continuation reading these arrays uses the newly evaluated physical input. The original R2118 delivery has an independently verified ZIP and state checksum.
