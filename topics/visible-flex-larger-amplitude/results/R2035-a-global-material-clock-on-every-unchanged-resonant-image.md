# A global material clock on every unchanged resonant image

Status: proved material diffeomorphism for the specified coefficient bound; complete native five-job experiment, with whole-film sampled errors above the required threshold.

Keep every physical image in the section-three rational motion of [R2042](R2042-a-half-turn-projection-of-the-full-rational-film.md). The target is the entire original analytic initial metric. Change the common material coordinates by a time-dependent diffeomorphism of the unit sphere. This preserves all image-level geometric properties of that particular motion and its initial material embedding at time zero. It does not import certificates from R2074's different finite-element replacement.

Let $n$ be the unit spherical coordinate. For a tangent field $V$ set $\psi=(n+V)/|n+V|$. Its derivative on a tangent vector $X$ vanishes only if
$$
X+\nabla_X V+\langle V,X\rangle V=0.
$$
Indeed the ambient derivative of $n+V$ is $X+\nabla_XV-\langle V,X\rangle n$; compare its normal and tangential pieces when it is parallel to $n+V$. Thus $\|\nabla V\|_\infty<1$ gives a local diffeomorphism. The homotopy using $sV$ fixes the degree at one, so it is a global orientation-preserving diffeomorphism.

Use the real $L^2$-normalized scalar spherical harmonics of degree $l$ and eigenvalue $\lambda=l(l+1)$. Gradients and rotated gradients, divided by $\sqrt\lambda$, give physical tangent fields. The scalar addition theorem and rotational invariance give a uniform norm bound $\sqrt{(2l+1)/(4\pi)}$ for each such field. For its covariant derivative multiply by $\sqrt{\lambda-1}$. To see the latter, the sum over an orthonormal degree-$l$ basis of squared Hessian norms is constant and Bochner integration on the unit sphere gives the integral $\lambda(\lambda-1)(2l+1)$. The absolute weighted coefficient sum therefore bounds the derivative on the whole sphere. The producer rescales at .94 if necessary; for the four final words the largest reported sum was below $.000161$. Using the convex quintic clock $s^3(10-15s+6s^2)$ between neighboring coefficient vectors preserves the bound and gives one $C^2$-continuous motion. Reflection parities fix the equatorial waist and its cardinal labels. In the original two spatial charts the auxiliary colatitude has matching first two jets and is linear at both the equator and the pole in the regular radial variables.

The incremental first form for a tangential field is its Lie derivative. Two resolutions fit symmetric gradients up to degrees 18 and 30 with four peak-weighted least-squares passes each. True pullback checks evaluate the original physical first jets at each transformed material point, using its exact radial input and the angle Fourier expansion with 48 nodes for a reference of angular order 19, and multiply by the full spherical clock Jacobian. The zero-clock scattered interpolation check is in each native JSON. A separate formal test projects the relative tensor onto the orthogonal complement of the actual second form, eliminating an unconstrained pointwise normal height *at first order*. It supplies no integrated normal graph or lower bound on other choices of control.

| Time | Original degree-30 training grid | True re-registration on that grid | 110-angle check | 149-angle check | Projected linear diagnostic |
|---:|---:|---:|---:|---:|---:|
| 0.25 | 12.062 | 10.441 | 10.550 | 12.271 | 13.661 |
| 0.5 | 19.338 | 11.151 | 11.493 | 15.670 | 16.683 |
| 0.75 | 11.558 | 9.421 | 9.465 | 9.464 | 10.310 |
| 1 | 16.169 | 12.362 | 14.676 | 14.735 | 19.747 |

Values are sampled spectral maxima in ppm. The assembled continuous material clock attained sampled full-film maxima $27.031$ ppm on nine times and $28.827$ ppm on seventeen times. Both peaks occurred at $t=.375$, between the four fitted sections. The latter grid used 53 cap and 84 shoulder intervals and 113 angles. A fixed global smooth material re-registration was therefore built and checked through the joint time interval, but the remaining tensor error is substantial. Four independently fitted high-order spatial sections in R2082 use different physical images.

## Reproduction

Run 48807783067. The workflow `.github/workflows/larger-6b811939-resonant-geometry-preserving-material-clock.yml` at that run includes both complete producers, the original source and data locators, the versions, and all fixed budgets. Each phase reads the same 118-update R2042 input without rerunning its fit. `intrinsic_clock.py` has 10264 bytes and SHA-256 6d02ab321be7fad0bce8980fba97b180e7e042b74b2b3c9850c30d458666ba5a. `timeline.py` has 1512 bytes and SHA-256 460c0a67cc53b8306ee54a94e515cb2112d3fef2dd19ebddeeb5ec3c75d88b2e.

| Phase | Native job | Output | Bytes | SHA-256 |
|---|---:|---|---:|---|
| 0.25 | 150062736020 | clock-report.json | 3070 | 80988d995ebf833919d9b8ccf689ab096b529addf3efbe671180044a69000e2c |
| 0.25 | 150062736020 | clock-controls.npz | 4733 | 590ee8c2d9bfdce1c07e0caa1f702a39a2d60b3f0b8a62f19f035fd6872ae0a0 |
| 0.5 | 150062736059 | clock-report.json | 3081 | 88c691d199f22a183ed72005da022216df2196b0739583cea8725cd9d017cbe3 |
| 0.5 | 150062736059 | clock-controls.npz | 4724 | bfa57c2df81010b134cee1f267bec35ed398b47ecd083ac12b58130a6b65863c |
| 0.75 | 150062736128 | clock-report.json | 3067 | e312be62d0cda5030951c5c616fbaa49bd9b0dcb23e87d6b715daf05151b4378 |
| 0.75 | 150062736128 | clock-controls.npz | 4733 | b5b03fbfc0fbe12008affaf0db44e7a408dd920a7733915fc7e909d8ac48633e |
| 1 | 150062735495 | clock-report.json | 3075 | 101dc2162eb6fa3ae5d1b5a9220ac32b90c708b018817c253dec413f2fe890a9 |
| 1 | 150062735495 | clock-controls.npz | 4732 | 2e75f00fa59062f599911dfafffcd14323e845841ab336dd0a1a59d26a41a3e1 |
| film | 150064031693 | clock-report.json | 12397 | a328833e4cf075ab34f76fc1ae78771e5b869460b73e16018015156e2ba8971f |
| film | 150064031693 | common-clock.npz | 7818 | 46caf5b7447969d82c5ab126b28a412f8ae83456131f4fc229f4bbf10e39b4de |
