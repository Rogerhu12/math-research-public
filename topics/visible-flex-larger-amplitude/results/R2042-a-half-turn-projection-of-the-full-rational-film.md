# R2042. Projecting a rational movie onto the material half-turn and lifting the entire path

**Exact projection identity and numerical result.** On the complete sphere a projected motion with time numerator degree twelve now has all three measured maxima below 12.26 ppm. It still misses the required tolerance, even for the angular entry alone.

## The projected initial condition

For an immersion $P$ on the northern charts of [R2018](R2018-free-opposite-chords-with-the-true-initial-form-on-a-rational-sphere.md) let $JP(x,q)=\operatorname{diag}(-1,-1,1)P(x,q+\pi)$. Write $P_\pm=(P\pm JP)/2$. This is one projection of the entire rational motion, applied to its analytical part too. The half-turn commutes with every radial transition, is linear in the regular disk charts, and commutes with the waist inversion identification. It gives at each time
$$
 g(P_+)=\tfrac12\big(g(P)+g(JP)\big)-g(P_-)
$$
by the parallelogram identity on derivatives. In particular if $\Delta$ denotes the difference from time zero, the defect introduced relative to the averaged difference is exactly $-\Delta g(P_-)$. It is quadratic in the discarded derivatives. The projected metric can change and the tube of a different movie cannot simply be transferred.

Retain odd harmonics in both horizontal coordinates and even harmonics in height. The axial value at the waist then vanishes by the waist conditions. The actual marked half-chord is exactly $|P_+(0,0)|$ at the two relevant times. The two vertical mirror symmetries and horizontal half-turn allow a quarter circle during optimization. For spatial degree increases recover the polynomial coefficients of each retained harmonic before inclusion, then solve in the larger two-jet kernel. For the larger time space interpolate the old numerator and divide by the same denominator. These inclusions reproduce the entire projected trajectory in exact arithmetic before the new minimization.

## Numerical evidence

Input is R2018 section 0, including its final 88th update. Use [the expansion](../scripts/r2042/source.py), its R2018 dependencies and the same endpoint-difference residual. In the soft guards use curvature threshold 2.988 with sharpness 2200, radius 1.653 with sharpness 4200, and the same support threshold with sharpness 500. Use the actual initial diagonal normalization including its derivatives. Native run 48784541143 at ea432185032430e98d36dc81fdeebe395e6caa34, WORD 0, PART waist.

| Section | $D,M,K$ | Shoulder, disk, angle counts | $n,k$ | $\eta$ | Accepted |
|---|---|---|---|---|---|
| 0 | 20,18,10 | 45,27,29 | 8,6 | .000019 | 153 |
| 3 | 21,19,10 | 46,29,29 | 12,6 | .000010 | 118 |

Both budgets returned in full. At the centered step $10^{-7}$ the scaled directional gradient and quadratic-form errors were below $5.37\cdot10^{-8}$. Use the independent 119 shoulder, 62 disk and 288 full-circle samples with $32n+1$ time angles for the R1998 check. The last column includes the scalar time extension penalty. Values in the middle four error columns are in ppm.

| Section | Radial | Mixed | Angular | Maximum time estimate | Sampled initial diameter |
|---|---|---|---|---|---|
| 0 | 36.902 | 30.413 | 41.148 | 47.803 | 3.305739 |
| 3 | 12.258 | 8.611 | 10.797 | 60.685 | 3.305242 |

Section 0 peaks on the shoulder at $(t,x,q)=(.45710,.93886,3.46884)$. Its half-chords are 1.38844649 and .72344661. Section 3 peaks on the disk at $(t,y,q)=(.40647,.97632,1.43990)$ and has half-chords 1.36999267 and .70499267. Its signed volumes at times $0,.5,1$ by the R2018 quadrature are 12.35861, 13.01088 and 12.08413. The respective sampled peak absolute curvatures are 3.01021, 2.94223 and 3.01439.

The small first free Bernstein coefficient .04978707 in section 3 makes the global minimum-coefficient bound expensive. The R2026 phase test and the full operator are preferable for a tighter assessment. Its angular peak alone requires over 5 ppm for the corresponding two entries in the R1966 best-reference comparison. These are numerical measurements before spatial extension. The two cases have different geometry and no fixed-input convergence follows. Section 3 gives a concrete large-motion input for continuing in the intrinsic orthonormal frame, with room for exact degree elevation of the denominator. Sections 1 and 2 are distinct spatial searches.

Uncommitted archives in table order with ZIP SHA256

- 16524152923  1c61eb9acc4f71195a620098e24539afd74b724a7244680f985fcc724d6f6869
- 16522564566  e572ac868fe406e6b76b36a62458e3f48b496d7c6a77046eefe04f2f3783e916
