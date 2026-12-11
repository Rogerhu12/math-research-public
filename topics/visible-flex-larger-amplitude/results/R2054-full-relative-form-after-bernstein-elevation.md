# R2054. Fit the full relative form after exact denominator elevation

**Identity and numerical evidence.** Lift the actual section 3 motion of [R2042](R2042-a-half-turn-projection-of-the-full-rational-film.md) after 118 accepted steps. Its initial metric is allowed to vary during the solve. The second of four different lifts gives sampled relative operator norm under five ppm for the first time in this sequence. It still violates one ppm on the finite test. Its curvature also leaves no reliable room for extending the tube bound.

## Objective on a moving reference

Use the seed diagonal to normalize coordinates first. Write the normalized Gram at zero as $(E,F,G)$ and subtract it from the Gram at the evaluation time to obtain $(d,w,z)$. With $c=F/E$ and $h=G-Fc$, use
$$
 b=\left(\frac dE,\frac{\sqrt2(w-cd)}{\sqrt{Eh}},\frac{z-2cw+c^2d}{h}\right).
$$
Indeed the two columns $(1,0)/\sqrt E$ and $(-c,1)/\sqrt h$ are orthonormal for the reference, so $|b|$ is precisely the Frobenius norm of the difference in that frame. Use $b\sqrt{1+|b|^2/\eta^2}$ as the residual. Both the perturbed and initial matrices contribute derivatives, including those of $c,h,E$. For the final check the largest absolute eigenvalue of the relative difference is $|m|+\sqrt{m^2-\det(\Delta g)/\det(g_0)}$, with $m$ half its relative trace. This is the full operator test.

In the old denominator representation increase degree $k$ by replacing internal Bernstein coefficients by
$$
 a'_i=\frac i{k+1}a_{i-1}+\left(1-\frac i{k+1}\right)a_i .
$$
The extreme coefficients persist. Multiplication by $(1-t)+t$ proves this reproduces exactly the denominator. The numerator is included by interpolating it at the larger nodes. These degree choices have $k+1\le n$ so even the affine background times the denominator has degree at most $n$. The full position and spatial derivatives therefore persist before the first new update.

## Full sphere calculations

Use [the producer](../scripts/r2054/source.py) with R2042's environment and input ZIP, WORD 0, PART waist. Run 48788700504 at 2c61415f327a0202e0c79ef32ba914a2353793bb. Each iteration couples the $2n+1$ time evaluations. Retain the .665 end difference, tighten the soft curvature transition at 2.988 to sharpness 6200 and the initial radius transition at 1.6528 to 13000. The scaled directional errors at step $10^{-9}$ were below $1.11\cdot10^{-7}$ for both the gradient and the normal form.

| Section | $D,M,K$ | Radial and angular counts | $n,k$ | $\eta$ in ppm | Steps |
|---|---|---|---|---|---|
| 0 | 21,19,10 | 47,29,31 | 12,10 | 4 | 185 |
| 1 | 25,21,12 | 53,32,33 | 12,9 | 5 | 126 |
| 2 | 23,20,11 | 49,31,31 | 15,12 | 4 | 131 |
| 3 | 23,25,10 | 49,29,37 | 12,11 | 6 | 125 |

All returned in full. Check 119 shoulder radii, 62 disk radii and 288 angles on the entire circle with $32n+1$ cosine times and $8n+1$ equally spaced times. Curvature and chords use the latter grid. On the cosine grid section 1 peaks on the shoulder at $(t,x,q)=(.9693782,1.6851555,5.0178216)$. The three individual maxima are 4.936, 3.279 and 4.354 ppm. Its uniform grid peak occurs near the same time. The end curvature reaches 3.025469. A weighted support sample above .131 cannot by itself certify the required curvature. Different sections have different metrics and no convergence assertion follows.

| Section | Operator ppm, cosine grid | Operator ppm, uniform grid | Initial diameter | First and last half-chord | Largest curvature |
|---|---|---|---|---|---|
| 0 | 10.36986 | 10.36986 | 3.3058166 | 1.37513239, 0.71013241 | 3.000781 |
| 1 | 4.94082 | 4.94305 | 3.3054593 | 1.37203688, 0.70703688 | 3.025469 |
| 2 | 7.20194 | 7.20196 | 3.3056157 | 1.37803085, 0.71303086 | 3.040432 |
| 3 | 9.06223 | 9.06186 | 3.3061519 | 1.37087348, 0.70587348 | 3.001638 |

Uncommitted output archives in table order. Each line gives the Actions artifact, accepted updates and ZIP SHA256.

- 16529905182  185  1e25302a0862e4daffd89938375b3b9cdfbd344632fb522f28086e3f7d416c27
- 16535141936  126  4ac4db66cbcf077a236850768ad2ad0d6d8c67f3087a0ad846069d7062b7e2d3
- 16534925383  131  a7972a36ddf41e5fda2f5c89749151d4c410bc58f5036decc8bb5d2f7513e47a
- 16534877511  125  f1720371191d946cd10a903b7627ec4f0ce2b1e97019f2037bf36d79b8d72bae
