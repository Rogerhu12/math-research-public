# A new two-ended wide metric passes its full Gauss bound and the physical shoulder junction still bends too much

Official run [47389762604](https://github.com/Rogerhu12/math-research-public/actions/runs/47389762604), job [145239654159](https://github.com/Rogerhu12/math-research-public/actions/runs/47389762604/job/145239654159), completed. The new radial metric has a directed positive lapse and radius and $|K|\le10.54$ throughout the annulus. The selected physical sphere still exceeds its focal and ordered normal-ball budgets. Its two independent material grids have maximum relative Gram errors $0.234319$ and $0.261664$.

## One new metric and one physical surface

The underlying lower-curvature physical controls are the last accepted controls of 47380115405. The two material labels come from the last accepted state of 47383325692. They were combined on the original degree-one chart with the disk parameter $h=0.9968014551$. The new graph has independent inward and outward nonnegative radius controls. The lower shoulder and the rotated nonround polar disk keep their previous physical positions. For the returned height range, the explicit radial construction gives a positive global horizontal radius and an origin ball of radius $1.523$. The largest sampled norm on the two final physical layouts was $1.505104$.

The incoming open material collar is the rotational shoulder reference from 47290542357, evaluated at the physical distance $1.68t$. The outgoing open collar has the actual spindle radius $S\sin(0.52+1.68(1-t)/S)$ with $S=1.14$. On the twelve interior spans, the lapse $\alpha=1/A$ and radius $p=\sqrt Q$ are quintic with both terminal derivatives matched to these open fields. Bernstein products enclose $\alpha p''+\alpha'p'/2$ and $p$ on every span. The selected reference has interior $\alpha\ge0.3543083$, $p\ge0.5737175$ and minimum conservative control margin greater than $0.0087669$ for $10.54p-|\alpha p''+\alpha'p'/2|$. The incoming open polynomial restriction passed the independent positivity and curvature test. The outgoing positive-radius interval has $K=1/S^2$. The reference is distinct from the empirical 71-station metric of 47380115405.

The finite lower shoulder realization has a remaining first-form discrepancy. On the two final end-circle grids the largest absolute lower-end errors in $(E,F,G)$ were $3.94\,10^{-9}$, $6.22\,10^{-9}$ and $2.19\,10^{-8}$. Every corresponding upper error was below $1.87\,10^{-14}$. Comparing the actual spatial position, both first derivatives and all three second derivatives to the hard donors gave maximum lower and upper discrepancies $1.07\,10^{-13}$ and $2.87\,10^{-13}$.

## Physical and material measurements

| Measurement | First final layout | Second final layout |
|---|---:|---:|
| Maximum absolute principal curvature | 3.681601678 | 3.573393237 |
| Native radial coordinate of this extremum | 0.03921569 | 0.04166667 |
| Minimum area density | 0.8274691 | 0.8272221 |
| Maximum relative Gram error | 0.234318586 | 0.261664478 |
| RMS relative Gram error | 0.07749130 | 0.07796656 |
| Material radial coordinate of maximum error | 0.02059808 | 0.02618364 |
| Minimum measured composite chart Jacobian | 0.4517859 | 0.4512597 |
| Normal geodesics arriving before a recorded focus | 66 of 74 | 97 of 107 |

The two final physical layouts and protected samples provided 122,208 reflected points, a witnessed diameter of $3.0101985286$, and a necessary radius of $0.3010198529$. The inward and outward penetrations on this cloud were $0.0002281926$ and $0.0000177544$ at that radius. The measured curvature-radius products were $1.108235$ and $1.075662$. The final line-search check layout had a slightly longer diameter witness, $3.0102124623$, and a lower curvature peak of $3.401784$. These layouts sampled different positions on the same accepted surface. The fixed shoulder curvature $3.2624375$ is consistent with the separate conservative upper diameter $3.046$.

The ordered-height distance lower bounds and alternative chord-chain upper bounds were $(1.326412,1.366904)$ and $(1.335189,1.366944)$. Neither layout separated the two necessary distances. All physical and material discrepancies above are finite-layout evaluations. The continuous Gauss certificate concerns the new prescribed radial metric.

## Work and retained data

Two radial bounding prescriptions and three initial inward displacements gave six new seed settings. All six allowed a certified starting metric. Zero inward displacement on the first prescription gave the lowest selection score. Each seed used three initial linear projections. Across the six seeds and six subsequent stages there were 48 alternating metric blocks, 432 scalar feasibility queries and **275** actual Schur-constrained linear programs in addition to the **18** initial projections. One proposed change of metric was accepted after the initial selection. The six physical and two-coordinate stages solved **6** joint linear programs, evaluated **24** new amplitudes on both working layouts, and accepted amplitudes $1,1,1,0.36,0.67,1$. Each line search kept its selected metric fixed. The earlier physical solves of the two parents and the 47386476448 bounding experiment were not rerun. The official scientific subprocess took 282.865365663 seconds.

The workflow trigger is `07b73f3a459cf544f14966713902bb9caac9ad2b`. The metric, physical kernel, entry, configuration and workflow blobs are `c60c606998bb0ac45b1edf1bf48436fe94677930`, `09a44dbd8eca60b989efaa9fbff991925ae34925`, `972815371fcc32548fa9d79b7dfe29575ec42ecb`, `5bb930cdf2e78ebf0d6b50512c38265dc9de2efe` and `6af46d31631fa5867df9862e176a35faeb84921e`. Configuration SHA-256 is `b94d658637a3947dcdaffb21e78153d2e7b4d6545f09385914faef4d34003f4a`. Artifact `15870760582` contains 12,303,534 bytes with ZIP SHA-256 `99e71f958316760cd6de94335234af75486e91c150ef9f4cec7cc1ab618af5d1`. The summary is 123204 bytes with SHA-256 `6d076d71b32738b581d7d5e37b2b57c240b03af360428e37fe6a61f7759a11cc`. The selected controls and frozen metric are in `wide-codesign-accepted-5.npz`, 4291 bytes with SHA-256 `a806535ae0d94eaf8ab9211a8f1407f1b7e28c95c61905392ef93d61d0defec8`.
