# R2188. Four physical refinements of the two remaining Gram entries on the fixed angular-isometric shoulders

On the original R2151 sphere with its actual $g_*=F_0^*e$, the full-step physical two-field corrections reduced the independently sampled largest relative Gram eigenvalue at all four successive spatial resolutions at each of three fixed times. At the two early times the finest shoulder values were 2.425832 and 2.296895 ppb. In the middle of the movie they were substantially larger. The analytic construction keeps $g_{qq}=g_{*qq}$ throughout the sphere. This test evaluates the remaining two entries on the shoulder. The cap still has the baseline R2164 angular correction.

| Radial functions | Largest half-frequency index | $t=.015225383132953851$ (ppb) | $t=5/256$ (ppb) | $t=1/2$ (ppb) |
|---:|---:|---:|---:|---:|
| 33 | 24 | 3.104587 | 3.079824 | 33.068784 |
| 65 | 36 | 2.767448 | 2.843973 | 32.673509 |
| 97 | 48 | 2.524290 | 2.602921 | 31.608467 |
| 129 | 60 | 2.425832 | 2.296895 | 30.417341 |

Use $W=\operatorname{diag}(1,1,.12)$ and the pole-aligned R2151 position $P_t=A_tF_t$. The raw shoulder is
$$
H(x,q)=\exp(u(x,q)W)\,P_t(x+b(x,q),q).
$$
The final physical map balances each parallel's perimeter by a scalar $W$-flow and registers its angular speed by a degree-one material reparametrization as in [R2164](R2164-embedded-angular-isometry-on-the-entire-physical-sphere-by-a-weighted-flow.md). Expand $u$ in $\cos(2jq)$, $1\le j\le m$, and $b$ in the same modes including $j=0$. Their radial factors are cubic B-splines times two smoothstep gates of width .15. Both fields vanish through their second jets at the waist and at the true shoulder–cap seam. The cap therefore joins the same angular-normalized shoulder at every tested level. Its meridional and shear error may exceed the tabulated shoulder values. The largest system has $129(2\cdot60+1)=15609$ independent coefficients.

At each level linearize the two equations in an initially whitened material frame, including the perimeter scale and the inverse arc registration in the derivative. Use the block-banded normal system on the active radial splines, with reweighting powers $0,2,5,11,20$. The training set consists of both radial ends and $2n+35$ offset cosine radii, evaluated on $8m+96$ full-circle longitudes. Its fitted linear residual is not used in the table. Re-evaluate $P_t$ at the displaced material points, use the exponential of the fitted height, recompute the perimeter balance and angular diffeomorphism, then form both eigenvalues of the actual relative Gram difference.

The audit uses both radial ends and 331 interior cosine radii shifted by .682 instead of .337, with $\max(384,8m+32)$ full-circle longitudes. The longitude count changes on the last two levels. The finest zero-control baselines at the three clocks were 5.001170, 4.566216 and 33.363234 ppb. The first two finest full-step angular component discrepancies were below $1.28\,10^{-15}$, and their sampled absolute principal curvatures were below 3.000476 and 2.998030. These are measurements on the specified grids. Convergence on the full annuli, caps and time interval to the required tolerance remains open. [Two-field position coordinates](R2168-two-scalar-fields-parametrize-nearby-embedded-movies-with-the-prescribed-angular-gram-entry.md)

**Reproduction.** Run sections 0, 1 and 2 of the pinned workflow. It restores the R2151 archive named `new-fit-input` from run 48899753979 and uses Python 3.12, NumPy 2.2.6, SciPy 1.15.3 and python-flint 0.8.0. The program and exact output provenance are [the pinned solver](https://github.com/Rogerhu12/math-research-public/blob/5b460c9257a98c64b67bbd22efd0b5d0cd351b60/.github/workflows/larger-6b811939-osc-frozen-metric.yml) and [public run 48921127084](https://github.com/Rogerhu12/math-research-public/actions/runs/48921127084). The output archives in the order of the table's time columns have the following IDs and SHA-256 digests, including all four coefficient arrays at that time.

| Artifact ID | ZIP SHA-256 |
|---:|---|
| 16594088776 | 2bb166a8c6a6db65eb37a1617de87537fbbbdcd03782b652d0603127c2d1e031 |
| 16593662305 | a7592cb997607420679a8df62a566fa9cbd125ebce4de2a08ae0bc97e3022edc |
| 16594447644 | c06c60a5331c257ff45f954793a4c000de8082954cb80089facd7b9a284d6c8c |
