# R2195. A continuous nonlinear ambient correction preserves the complete metric and reach bounds on the fixed fourth-level sphere

**Proved geometric and whole-metric bounds; separate numerical refinement.** There is a reproducible spatially $C^2$ continuous family of nonlinear ambient corrections to the R2167 movie with the same initial immersion, complete material metric and interval. Its full relative Gram error is below $.980$ ppm, its reach stays above $.330796>.1D_0$, and it retains $\delta_{\rm mat}>.6633335$ and $\delta_E>.0650335$. The spectral maximum on a common independent grid at 263 physical times decreases from $1.681712395$ to $1.635641229$ ppb. Both occur at $t=5/256$. This supplies a physical refinement outside the global affine class of R2191. It remains above the $.01$ ppb target.

## Physical positions and continuous coefficients

At each physical time let $F$ be the same R2167 selected position. Apply $x\mapsto x+U_t(x)$ to its entire Euclidean image. For output coordinate $j$ and nonnegative frequency triple $k$ with $k_j>0$, use the vector field
$$
 e_j\sin(1.5k_jx_j)\prod_{a\ne j}\cos(1.5k_ax_a).
$$
Use all distinct triples formed by multiplying a triple of sum at most four by $1,2,4,8$. Include the output index in deduplication. The first fit uses $1.5|k|\le8$, the next all modes. At each of the two frequency levels solve two regularized linear least-squares problems for the full three-component metric discrepancy in the whitened initial tangent frame. The second fit at each level increases the relative weight of large material residuals. The ridge diagonal is strictly positive, so each exact coefficient vector depends continuously on time. The immutable program gives all weights and regularizers. The training grid is $(93,69,83)$ on shoulder, disk and quadrant angle, with offset $.317$.

For a coefficient vector $c$ in units of $10^{-9}$ put $b_\ell=10^{-9}\sum_i|c_i|(1.5|k_i|)^\ell$ for $\ell=0,1,2$. The trigonometric product is a sum of plane waves with total absolute coefficient one, so throughout $\mathbb R^3$ these bound respectively $|U|,\|DU\|_{\rm op}$ and the operator norm of the bilinear differential $D^2U$. Scale each trial to $b_0\le10^{-6}$, $b_1\le55\cdot10^{-9}$, $b_2\le2\cdot10^{-5}$, with an additional factor limiting its amplitude to $1024t$ times the original trial amplitude. Thus $U_0=0$. Test quarter, half and full amplitudes of each trial. For each use the actual positive signed Gram increment, including its positive quadratic part, and bound the opposite sign by dropping that quadratic term. Form a continuous convex combination using the fifth powers of the positive gains plus a fixed positive weight on zero. The bounds on all three derivatives persist under the combination. The resulting map depends continuously on time in the spatial $C^2$ norm. [Original continuous selection](R2167-continuous-selection-restores-the-fourth-fixed-metric-refinement-on-a-separate-grid.md) · [Whole fourth-level metric](R2171-a-common-one-ppm-bound-for-all-convex-fourth-level-motions-on-the-fixed-sphere.md)

## Whole-domain transfer

The ambient map $\Phi=I+U$ is globally injective and bi-Lipschitz, with singular values between $1-d$ and $1+d$, $d=b_1$. Since R2171 gives base relative metric error $<.869$ ppm, the new squared tangent lengths relative to the unchanged initial metric lie between $(1-.869\cdot10^{-6})(1-d)^2$ and $(1+.869\cdot10^{-6})(1+d)^2$. This gives the stated $.980$ ppm over the whole material and time domain. The initial position stays fixed, so the uniform position change $10^{-6}$ subtracts at most that amount from each of the two R2175 displacement witnesses. [Certified fourth-level displacements](R2175-all-material-first-and-second-derivatives-of-the-fourth-level-convex-corrections.md)

For reach, let $r=.3308$ be the R2257 base radius, $h=b_2$, $P,Q$ any distinct base surface points and $N'$ a transformed unit normal at $\Phi(P)$. Then $D\Phi(P)^TN'$ is normal to the base at $P$ and has length at most $1+d$. The two-point tangent-ball inequality for the original surface and Taylor's formula on the ambient chord give
$$
 |N'\cdot(\Phi(Q)-\Phi(P))|\le \tfrac12\big((1+d)/r+h\big)|Q-P|^2 .
$$
Since $|\Phi(Q)-\Phi(P)|\ge(1-d)|Q-P|$, the same tangent-ball test gives transformed reach at least $r(1-d)^2/(1+d+rh)$. Even inserting the larger second trial budget $d=900\cdot10^{-9}$ gives $>.330796>.1D_0$ since $D_0<3.30795$. [Fourth-level normal tube](R2257-full-curvature-and-normal-tubes-for-the-fourth-level-convex-family.md)

## Independent readback

The independent grid uses 241 shoulder radii, 171 disk radii and 173 quadrant angles, offset $.683$. The 257 times $j/256$ and six additional registered phases all use the same corrected initial matrix and geometry. At the peak the selected strict-budget correction has global position, first- and second-derivative bounds below $2.74,9.23,41.67$ times $10^{-9}$. A second continuous choice with the $900\cdot10^{-9}$ derivative budget gives the same independent overall maximum. Individual times may regress on the held grid: at $t=7/256$, for instance, $1.40908405$ becomes $1.45757403$ ppb. The measured refinement of the maximum and the proved all-time $.980$ ppm envelope address different scales. R2265's separate spline family reached $1.560152$ ppb on its own 519-time audit. The finite observations do not prove convergence to an exactly isometric family.

[Workflow and complete source](https://github.com/Rogerhu12/math-research-public/blob/e16a1c0f873d3a21cd4b42745a579ce096ab440d/.github/workflows/larger-6b811939-continuous-spatial-fourier-updates.yml) · [Run 48892142824 and eight result bundles](https://github.com/Rogerhu12/math-research-public/actions/runs/48892142824). The noncommitted ZIPs contain the per-time readback records and the actual coefficient vectors. ZIP SHA-256 by section 0 through 7:

```
df9e245f1e4d5d7439e7d7d3e46424add0519fe5013806e53b0152715ba6af63
5e44151586c4e108dbcb7241332650c31cb6279f5fde6beb37151e9c77e6b3a2
ea87e83bdcbbb88eee0709dc052cce212e84ba865a13bff0313faa56f2ef15af
38f433b1439fe7c0b3a1bfc5367776fe11b8e650d5359cc89e953e9164e9f765
84b81ac0831e29140d131a5710f3ad804dec04cac8c0f99b4335fce95e2f45f9
652bdc633bb8497b335aeb8582b7a60efe4ed7bf7bec145fc12a2e79f1870f1f
ecd68ee832e1d4719e6ba664edee41553777789e0fdf3903f2a90162d0ce49a5
f1fdbec54af38dc790c1c42d1a9d71b6ee3fa034c36318121996e1d91bcf33d5
```
