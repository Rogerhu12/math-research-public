# The two integrated Codazzi equations change a complete spindle position while the held curvature remains above its budget

**Numerical result.** Eighteen shape directions reduced both the normalized metric error and the largest absolute curvature on the two complete original grids. The final values were $0.22465,\ 4.71338$ and $0.22467,\ 4.72258$. Both measured curvature–diameter products still exceed $11.50$. The resulting finite surface misses the required rolling radius and its metric error remains well above $10^{-6}$.

The computation retained the [complete world following the 38-step exchange](R938-refreshing-the-spindle-world-extrema-reduces-the-held-out-curvature-and-both-normal-ball-penetrations.md), its two hard end pieces, all preceding coefficient layers, and material metric SHA-256 `62777038c4accc6a25a8f57e6adb60521aff23dea62c9709b198e964ed26ed77`. The [directed mean bound](R938-every-positive-curvature-annulus-of-the-frozen-compatible-spindle-must-bend-towards-its-interior.md) fixes the negative sign of the outward second form throughout every positive-curvature annulus of an exact thick completion.

## The new full-circle constraints

In the outward convention $N=X_u\times X_t/|X_u\times X_t|$, the world supplies $Z=N\cdot X_{uu}/P$, $V=P N\cdot X_{tu}/\lambda$, and $n=N\cdot X_{tt}/\lambda^2$. The working residuals test
$$
 Z_t=\lambda(V/P^2)_u+P_t n,\qquad V_t=\lambda P n_u
$$
by smooth radial cutoffs times angular harmonics $0,2,4,6,8$, integrating by parts with both rim terms. Each residual and its derivative used this same Cartesian position. The two initial centered-difference checks had maximum errors $1.63\times10^{-6}$ and $1.61\times10^{-6}$ for directional slopes as large as $24.53$ and $172.66$.

The 888 new Cartesian coefficients shared the previous six homogeneous boundary conditions at each end. The two working weak quadratures had $56\times43$ and $60\times44$ nodes. Both true-shape probes included the weak stencil and individually retained 30,969 and 41,794 positions. An additional 6,745 and 9,218 positions were held out from this run's direction and amplitude selections.

All 18 directions were accepted, after 51 linear programs, 162 actual working amplitudes and 53 larger probe amplitudes. The accepted factors in order were $0.08,0.125,0.08,0.05,0.05,0.19,0.05,0.018,0.125,0.08,0.05,0.018,0.05,0.05,0.031,0.031,0.05,0.125$. No earlier optimization or Cauchy development was repeated.

| Same-position measurement | First complete grid | Second complete grid |
| --- | ---: | ---: |
| Maximum normalized metric error | 0.224651052 | 0.224666011 |
| Largest absolute principal curvature | 4.713384436 | 4.722576659 |
| Curvature times pole separation | 11.500494904 | 11.522923610 |
| Deepest sampled penetrations, both ordered directions | 0.020170013, 0.003809340 | 0.020175675, 0.003868087 |
| Minimum normalized area | 0.828764945 | 0.828764945 |
| Maximum ambient radius | 1.219982696 | 1.219982696 |
| Maximum difference of physical and target Gaussian curvature | 8.622272352 | 8.543359789 |
| Peak signed-shape deficit on positive-annulus sites | 3.443343291 | 3.352952235 |
| Opposite-sign samples | 6,817 of 20,721 | 9,121 of 27,943 |
| Largest mismatch across both retained end six-jets | 0 | 0 |

The first complete grid measured its largest curvature near $(t,u)=(.05576723,5.56317664)$, the second near $(.80017648,0)$. The outgoing Gaussian discrepancies still reached their maxima near $t=.01249538$ and $.008575845$. The two positive-annulus deficits peaked near $t=.87997148$ and $.89465675$. The reserved metric errors were $.22465105$ and $.22465319$; the reserved absolute curvatures were $4.69659919$ and $4.72257666$.

| Independent quadrature of the final world | Peak first weak residual | Peak second weak residual |
| --- | ---: | ---: |
| First grid, $74\times58$ | 0.28139860 | 0.24139687 |
| First grid, $110\times87$ | 0.22126890 | 0.21455124 |
| Second grid, $80\times73$ | 0.20508938 | 0.23271226 |
| Second grid, $118\times109$ | 0.18785822 | 0.20891963 |

Every peak in the last table occurs in harmonic six for the first equation and harmonic four for the second. The working peak over both grids changed from $.30646930$ to $.30631482$ for the first residual and from $.26890286$ to $.22432716$ for the second. The difference between quadrature levels is significant, especially for the first equation. The table therefore records sampled integral residuals without a continuous error certificate.

## Official receipt

[Run 47287249977, job 144886799739](https://github.com/Rogerhu12/math-research-public/actions/runs/47287249977/job/144886799739) succeeded at main trigger `64a5a883f1b84938357a98da3eab6ef454b14558`. The physical weak-equation kernel, entry point, configuration and workflow have Git blobs `24512c7c5fbd4a791ccf26924ed7b4865d10b20c`, `3ce5bdacda2bcfa337d8edfe3e02f48fd22d57d2`, `79617fb50f070f6c57788bf8e6f84d11e07c02f6`, `2adee8cb5ca19d3dd3c3ea0b04a024d1b981f2da`. Configuration SHA-256 is `84f2e627a438ee2c25a67585be995bf0d3bea4f37402300942d187b629cc2aa9`. The science timer was 601728462805 ns; the enclosing wrapper used 602601063019 ns. The archive `15818691236` had 18178549 bytes and SHA-256 `e4215d0af5893569ac0140e057746aabd780d6223c6510ea5ce28d8c2abec8c5`.

| Saved object | Bytes | SHA-256 |
| --- | ---: | --- |
| `nine-family-codazzi-physical-controls.npz` | 31856 | `86b339bae977a6ac18ee127e317e674c8a885da95295fc0c15238afddac6e175` |
| `summary.json` | 1222737 | `6145a599ad98a8d736f22b5d3808f4028750f678f455056938adab03e0527288` |
| `whole-spindle-after-both-codazzi-exchanges-0.npz` | 7556884 | `7320166f246dd1027a790841c5531c722320ba6f3f3ccbfad909a3066bed0cb5` |
| `whole-spindle-after-both-codazzi-exchanges-1.npz` | 10390187 | `a0a97db80345f264b6569b8f700bd8898232bfab2273de24da730cc45e948baa` |
