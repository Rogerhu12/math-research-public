# All upward mirror bridges in the original larger-waist polar alignment fail across a continuous family of true endpoints

For the original physical orientation of the $S=.94,h=.47$ cap, **every** $\alpha\in[.46,.72]$ and $H\in[1.43,1.50]$ fails the common-length test on the true larger-waist mirrors at one part per million. This conclusion allows arbitrarily many reversals of the signed curvature along either meridian. The only height condition is that the two physical mirror arcs have nondecreasing $z$. The candidate surface has its two vertical spatial reflections and the horizontal reflection giving the antipode on each axis. Within the smaller cut range $\alpha\in[.56,.72]$, the conclusion also applies to arbitrary material registration of the physical annulus that takes its two boundary components to the two hard openings. The cut interval $[.35,.46]$ taken as one box was unresolved. These obstructions concern the original relative spatial orientation. A genuine quarter rotation of the entire polar cap gives six pairs of actual finite unit-speed meridians of common length.

## True shoulder endpoints

Coordinates are horizontal radius, height and heading from the upward vertical. The first true axis belongs to
$$
 [1.6206697,1.6237402]\ \times\ [.29999565,.30000001]\ \times\ [.00483515,.00537899]
$$
and the second belongs to
$$
 [.46702970,.47371148]\ \times\ [.29556064,.30000001]\ \times\ [.15397476,.17224690].
$$
The true waist semiaxes are $d+(R-d)(\pi/2)\int Q\cos\delta/\int Q$ and $d+(R-d)(\pi/2)\int Q\sin\delta/\int Q$, with $R=1.17,d=.37$. Monotonicity of $Q$ bounds both positive integrals on each angular interval. At the long axis the initial material interval $|u|<.08$ has turning angle of absolute value at most $.08/(d/R)$. Its $r_\pm$ are bounded by $d/R+(1-d/R)(.12\sin^{128}(.08R/d)+.004\sin^4(.08R/d))/\langle Q\rangle$. The local diagonal comparison of the shoulder theorem keeps both below $.32$ on the cone with sides receding at $.32$ in angular time. Its penetration is at most $.32(.066)<.08$. This is justified by the same nonincreasing mixing and scalar cubic upper comparison as for the whole strip, starting at positive time and tending to the regular waist data. Integrating $-n$ along the central mirror gives $(d/R)p'\le\theta\le .32p'$ and one more integration bounds its horizontal position. At the short axis the original circular arc has half-width $.09\rho_*$, where $\rho_*=d/R+(1-d/R)/\langle Q\rangle$. All backwards characteristic losses are strictly below $10.73(.066)<.09\rho_*$. Here $\sin\theta=\rho_*p'$ and the exact horizontal increment is $\rho_*(p-R)$. The height bounds follow from integrating $\cos\theta$. Thus both input boxes concern the smooth true shoulder. The $16384$-angle numbers are used separately to construct examples.

The actual antipode of the first mirror point gives $D/10\ge\sqrt{R_0^2+z_0^2}/5>.328$. Therefore an unsigned meridian curvature bound of $1/.328$ is necessary even when the diameter of the free annulus is unknown. Each physical reflection line is a geodesic of the induced metric. Its absolute spatial curvature is bounded by the largest absolute principal curvature.

## Complete turning ranges

At the positive cap put $b=Sh$. Before the quarter rotation its first rim point and heading are $(S E(\alpha\mid h^2),H-b(1-\cos\alpha),-\arccos(h\sin\alpha))$. The other is $(b\sin(\alpha/h),H-b(1-\cos(\alpha/h)),\alpha/h-\pi/2)$. Both are directed towards the pole. Rotating the actual cap and restoring the common material phase exchanges these assignments. For each angular minimum and maximum, the two possible visit orders and the residual circular-segment conditions come from the [complete turning-extrema theorem](../results/R938-the-range-of-two-turning-extrema-gives-all-lengths-of-an-upward-physical-mirror-with-bounded-curvature.md). Each heading has 256 cells on the entire closed half-circle. The calculation includes the limiting horizontal endpoint cells and every compatible order. Arb evaluates the hard input, cell trigonometric ranges and the exact-diameter lower bound. Interval arithmetic rounds every subsequent elementary arithmetic operation outwards. Positive residual mass must have heading between the two extrema, which supplies two additional directed half-plane tests. An infinite upper length in a returned enclosure represents a missing upper bound and carries no exclusion.

For the $.328$ budget the following lower bounds on the relative metric error are rounded towards zero. Each applies simultaneously to the full listed cut interval and the whole height interval $[1.43,1.50]$. The second column uses the two registered mirrors. The third uses the largest possible length of the short physical mirror as an arbitrary crossing curve. A point at the opposite hard end then has to cover its Euclidean distance to the entire polar rim on one material radial path. The cap satisfies $X_1\le S\alpha$ in the original orientation, and $X_z\ge H-Sh+Sh\cos\alpha\cos(\alpha/h)$ over all original angular labels.

| Polar cuts | True mirror error lower bound | Any registration error lower bound |
|---|---:|---:|
| .46–.56 | .01929 | unresolved |
| .56–.62 | .22778 | .08155 |
| .62–.65 | .33030 | .17530 |
| .65–.68 | .36011 | .19489 |
| .68–.70 | .39979 | .23140 |
| .70–.72 | .41787 | .24301 |

At the physical graph previously selected, $\alpha=.69,H=1.45$, the strong mirror length is at least $1.45451$ and the weak mirror length is at most $.85484$. The squared metric error must exceed $.48654$ for registered mirrors and $.34308$ even at arbitrary registration. At the design radius $.339$ the same bounds exceed $.49077$ and $.34758$. At $\alpha=.72,H=1.50$, the diameter-implied budget gives $.47229$ and $.31702$ respectively. The star-shaped $C^2$ existence theorem remains valid for its stated spatial, support and diameter conclusions. It never asserted a rotational material metric or the required curvature. Portions of the possible free surface that fold in height or release the physical mirror hypotheses are outside the present obstruction.

## Quarter-rotated polar cap

The cap was rotated rigidly through $\pi/2$ in the world about its vertical axis, with material phase adjusted so the two material axes land on the corresponding physical mirror planes. The shoulder was fixed. At $r=.345$, a finite pair of physical endpoints and frames from the earlier native $16384$-angle shoulder admits each following common-length pair at the displayed actual cap. Each path traverses its two extrema with signed curvature of magnitude $1/.345$ on the turning pieces and has three positive straight dwells. The endpoint positions close within $4.6\,10^{-16}$ in floating point. The maximum of these six minimum dwell lengths is not used to claim a uniform bound between the selected poses.

| $\alpha$ | $H$ | Common length | Smallest dwell | Actual pair file | SHA-256 |
|---:|---:|---:|---:|---|---|
| 0.35 | 1.43 | 2.072226348 | 0.0924672 | actual-two-reversing-mirrors-01.json | `8380b6d29de05c7672fb53dbb4bd7aa126e5ffd4ac9c683c6baeffd687f5c624` |
| 0.46 | 1.45 | 1.869176478 | 0.0902498 | actual-two-reversing-mirrors-03.json | `8b7eb97def6b68abb037536184bb8a2670a89c9616bdd52eddefe3cd47facaa7` |
| 0.56 | 1.465 | 1.717206949 | 0.0832658 | actual-two-reversing-mirrors-05.json | `9b7cc5f1505859ffc503d64a7661dea987943266df37b34811f3368d7e5dcb0d` |
| 0.62 | 1.5 | 1.678194455 | 0.0974187 | actual-two-reversing-mirrors-07.json | `3e98f2af1682249557bc684d1b80a2596236bccda5434f3afe431a84c651066a` |
| 0.69 | 1.45 | 1.597986536 | 0.0468758 | actual-two-reversing-mirrors-09.json | `9356242f56e49557346e964817d73eca7054800d1a9591b2a351d0319fb087e5` |
| 0.72 | 1.5 | 1.616431799 | 0.0468225 | actual-two-reversing-mirrors-11.json | `e196dedbcf6023e30b4328d884cfdbfdc82cb797d3433ea28d5d05a0abafb344` |

These are $C^{1,1}$ physical curves. Positive radius along every interior segment, a complete diameter and normal-tube bound, smooth attachment of the true second jets, and an angularly registered complete material annulus require additional checks. The pair files store start/end positions for every piece, signed turn order, lengths, dwell angles and closure residuals. They give new initial data for the rotated hard geometry.

Run 47389807244, job 145239815676, attempt 1, completed at main trigger `5ffdcf94120c1fc1b607776c3b6f519db1b9cbe6`. The source blob is `db62beae2a2c651bf686e00cc5c24765ebb2b6b5`, configuration `ee2f053b04ff7bbc8da1e4da2d14390152f36b7c`, workflow `1f2ed9da56e620a41a552ef20544b44aa48ee333`. Source SHA-256 is `0011609544194e9036396896d26e09fcdcbfdf4e7b508fadd148e8891614d002` and config SHA-256 is `64cfb6f9fbaa99596b740fd9d2bd292af3239d95493cc2ec806c824cb354b333`. Scientific time was 5258967605 ns and elapsed time including imports was 5596523395 ns. Summary 33710 bytes has SHA-256 `c1243a668354ada913530ee2d351ebda88c873b3e26d8f428a066321df4fb039`. The 11262-byte archive 15869582107 has SHA-256 `ec703694d2f37be08f959219e78831c65f76a836c8de797422a599114e2d35e6`. The frozen finite shoulder inputs are the two exact official JSON rows from run 47382021578, job 145212399980. No shoulder development, spatial fitting or earlier mirror solver was rerun.
