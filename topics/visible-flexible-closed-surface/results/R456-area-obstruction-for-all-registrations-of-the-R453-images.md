# R456. Endpoint area bounds for every material registration of the R453 images

Every material diffeomorphism onto the terminal R453 image has relative Gram error greater than **14.48908813295 ppm** against the original initial metric. Thus preserving both physical endpoint images while changing the material registration cannot attain $10^{-6}$. Changing the position of the surface changes the area addressed by this result.

## The two endpoint images

Use the complete three-step field of [R453](R453-three-step-corrected-complete-normal-tube.md). Its saved coefficients are `6c751f8eb9be239372b9fbcdb15af6c74a0fac2b4f0509f8b5ca5459ded57a8b`, its archive is `bdd15e2baa605206c9b9285f0998a571ae6bbe490cdd6821b4118987f5634e90`, and its physical identity is `56068180b6287e7441fd8de105dd050d167ec7a41bfb9a2abecaff470f28428e`. The actual induced metric at phase zero is the fixed complete form $g_*$ with identity `03bc2d7ef056acbce66da6d86b30b187797835bc23e1ea6def54d9b08f6e43b8`. R453 proves embedding throughout this family, reach at least $.367$, initial diameter at most $3.6685086914405443$, positive Euclidean quotient separation, and material displacement for the original registration. Its complete relative Gram error for that registration lies between $.0039060547805734$ and $.0048320357126238$.

Let $A_0,A_1$ be the areas at normalized phases zero and one. Directed integration gives the outward decimal enclosure
$$
-0.0000166264208359750
\ \le\ (A_1-A_0)/A_0\
\le\ -0.0000144890881329538 .
$$
For any diffeomorphic registration of the terminal image, let $I$ be its induced form. If its relative Gram error is at most $\varepsilon<1$, both eigenvalues of $g_*^{-1}I$ belong to $[1-\varepsilon,1+\varepsilon]$. Their geometric mean is the area density relative to $g_*$. Integration gives $1-\varepsilon\le A_1/A_0\le1+\varepsilon$. This uses the absolute area density and allows either orientation. The bound at this one endpoint is necessary for any all-time error bound. Registrations in this argument may move material points between charts.

## Complete signed area integral

Each of the eight radial pieces uses 512 equal subdivisions supplemented by the exact transition locations, giving **517 radial slabs per piece**. Each slab uses 2,048 equally spaced angular nodes and a bound covering every intermediate angle. Six pieces supply the six main charts, and two additional planar pieces complete charts 1 and 4. Internal integrals are divided by $2\pi$, which cancels in the area ratio.

Work in rotating longitude at each phase. The complete angular integral is invariant under a shift of angular origin. Write $N=V\times U$ for the initial derivatives and $D_v,D_u$ for their changes. Form $dN=D_v\times U+V\times D_u+D_v\times D_u$. With $A=|N|$ and $B=|N+dN|$ for the local densities, evaluate
$$
dA=\frac{2N\cdot dN+|dN|^2}{B+A},\qquad
\partial_v dA=
\frac{(\partial_vN)\cdot dN+(N+dN)\cdot\partial_v dN-(\partial_v A)dA}{B}.
$$
The phase weights are applied to the exact binary controls before taking differences. These formulas use both physical two-jets and retain the correlation between phases.

For either phase choose one common positive scale $c$ on the slab. The angular polynomial $Q=|N|^2/c-1$ has degree at most 56. The nearest-node distance and Bernstein's second derivative inequality bound $|Q|$ by a common $q<1$ on the full slab. The angular mean of the degree-36 Taylor truncation of $\sqrt{1+Q}$ is exact on the 2,048 nodes since $36\cdot56<2048$. For one density the error between the full angular mean and the true node mean is at most $2\sqrt c\,q^{37}/(1-q)$. Both phases contribute to the signed difference. If the derivative of the signed node mean lies in $[L,U]$ on a slab of width $w$, integrating from the midpoint on each half gives the radial mean error $w(U-L)/8$. The implementation intersects this enclosure with its direct whole-slab enclosure.

The upper and lower planar pieces contain three marked disks and one marked disk, respectively. On each piece let $L$ bound the derivative operator of the bare planar field at both phases, relative to an orthonormal planar chart. R453 bounds the derivative error of the marked graphs by $\eta=.000696$. Thus the area density for a single phase changes by at most $2L\eta+\eta^2$. Each marker disk has material area at most $\pi(.0099)^2$. Each contributes once to the initial-area bound and twice to the bound on the signed difference. Summing the initial areas and their changes over all eight pieces before dividing gives the stated closed-surface result.

## Registrations preserving charts or seams

The following outward decimal intervals give $10^6(A_{1,j}/A_{0,j}-1)$ for each complete chart. A chart that maps onto itself also supplies a separate lower bound.

| Chart | Lower (ppm) | Upper (ppm) |
|---|---:|---:|
| 0 | −34.823149550 | −32.768786834 |
| 1 | −22.874712591 | −13.618073823 |
| 2 | 33.009622614 | 34.784711420 |
| 3 | 33.544695973 | 35.296897701 |
| 4 | −19.666647175 | −16.582826795 |
| 5 | −36.376466619 | −34.320825836 |

The unrounded chart-5 interval gives a lower bound greater than **34.32082583682 ppm** for every registration preserving that chart. For maps fixing the seams to first order, the positive radial Rayleigh quotient on chart 0 at local parameter $1$, rotating longitude $95/288$ turns, and phase fraction $1/3$ gives error greater than **$.0028290021729569$**. This point test includes the R453 binary phase endpoint correction and its initial-form upper comparison $1.2272717964759067$.

The actual registration search used eight radial spans, seven angular modes and three time modes. It accepted zero line steps. The independent observer measured $.004564441879379917$ at chart 5, $x=.204$, $u=4.185720893036535$, $h=\pi/3$. The zero controls have SHA-256 `dbd7e2a1e3209b7914264834f82f4463e09ad552c19280705c64a1fb97c86292`. The unrestricted area result is independent of the search outcome.

## Reproduction

[Run 46650152409, job 142651843427](https://github.com/Rogerhu12/math-research-public/actions/runs/46650152409/job/142651843427) ran `.github/workflows/3f95-r262-r453-material-registration.yml` at `f14cd7d8e91d148279b5647d50c65fb543c7ca8d`. Its complete UTF-8 job log has 302,686 bytes and SHA-256 `b37f5cde978f1cccdc34a1cbf8ac895390e04b4d778c234a3b3c8327765e74b4`. The directed consumer used `--phase 1 --radial 512 --angles 2048 --arc 16000`. Its terminal binary64 endpoints are printed as `[-0.000016626420835974954,-0.000014489088132953836]`.

| Scientific source in `scripts/` | SHA-256 |
|---|---|
| `3f95_r262_r453_registered_area_cover.py` | `287a80029ad2cb5cbadc6bf1ec5e5e2a8ae68115a37c79c11a661eb8097a70e9` |
| `3f95_r262_r453_material_registration.py` | `1d3e7b7cc33b571ea715139342473c421d8e2ea7ebf68c61b1388e2d97486f25` |
| `3f95_r262_r453_material_area.py` | `8384e16006d1006ca698aca095d3a50eaa9c2316fe7ea10d83d534337279286c` |
| `3f95_r262_r453_material_run.py` | `ee9a0109a1852b96472cb572b20c3f976848dae42a1a112013713af0766cd5c4` |

The workflow regenerates and checks the exterior, discovery archive and initial metric before running the directed proof. The [area integration derivation](../notes/2026-12-01-3f95-r453-registration-invariant-area-proof.md) includes the independent physical sign and unit check.
