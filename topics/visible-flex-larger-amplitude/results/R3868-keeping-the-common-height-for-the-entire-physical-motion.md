# R3868. Keeping the common height for the entire physical motion

Use R3732 at $s=1$ with R3844's fixed H, now on **every** position including its initial sphere, the stationary parts and the two joining chords. Take $V=0$. Smooth the difference $HN$ as in R3840, choosing the one radius before any comparisons. This gives a complete $C^2$ motion on the common initial metric. It keeps the R3844 global and endpoint bounds, by the same uniform position and derivative charges, without going through X to begin the motion.

For the carrier use R4043, R3852 and R3860. On 37 use R3844. On 36 the R3620 patch costs at most $.000002$ extra signed margin at its $1/128$ scale. Indeed its differential is below $7\cdot10^{-10}$, its second differential below $.00000071$, and the normal changes by less than $4\cdot10^{-9}$. For either chord use the two unshifted endpoint reserves and R3532, with loss below $.0000006$ before H. The exterior endpoints at 36 and 38 have reserves above $.00302,.00089$ by the computation below, and the central endpoints above $.00113,.00011051$ by R3844's complete 1146-strip test. The $.000114$ figure from R3524 covers only the 781 pressure strips; R4140 supplies the full-support attribution and explains why this conservative correction leaves the conclusion unchanged. The H loss on a chord is below $.000082$ by the R3844 formula using R4131, so its remaining reserve exceeds $.00000336$.

[49252921257](https://github.com/Rogerhu12/math-research-public/actions/runs/49252921257) uses R3532 and R3552 with R3632 on 61 for all sixty exteriors. Apply R3844's radial H charge (field 0), including on the support outside the pressure rectangles. Of $60\cdot1146$ rows all but 22 have more than $.00000336$ left. In order on pieces $25,48,55,56,58,59,60,61$ the exceptions number $4,1,2,1,2,2,1,9$.

[49267779213](https://github.com/Rogerhu12/math-research-public/actions/runs/49267779213) repeats R3632 on these rows, with the corresponding affine or four-quarter cubic pressures where applicable. Use the same rational spline equations with $N=4$ instead of eight on the quarters. Charge H from R4131's exact Bezier extraction separately on each angular cell of the pressure mesh by taking the maximum R3844 charge over all intersecting height rectangles (overlap tolerance $10^{-12}$). Use this sum of charges on the whole one-step angular neighborhood of each test node. Thus interpolation of the unmodified curvature signs pays only their own interpolation errors. The updated reserves exceed $.0002334,.0002918,.00002169$ in part order. Apply R3840 with $L=10^4$.

In particular one can compare this motion to R3844's initial two levels. Relative to $g_X$ the extra error before smoothing has the exact expression
$$
 -2H(\mathrm{II}_Y-\mathrm{II}_X)
 +H^2(dN_YdN_Y^t-dN_XdN_X^t).
$$
The derivative square cancels. By the curvature cap, R4131 and R3848 this costs below $4.756$ ppb. Hence the true price is below $5.731$ ppb with the new metric and small fixed smoothing. This keeps two strict drops without counting another comparison against the motion that releases H.

SHA-256

    cfab5252ee373531bf5a9cb440927a6a3a092ff9e359eef9f0014ca10057274f
    925bc49a00a00c81c9c63f2b8542586e7e707d94705a8f9f33c7fd51622aab63
    b44b266e005afd9c6c7d0186a940af89ba1eb14f75e741fc5ec3095e49eb439a
    d55528332f9a32327ca9a9baef8d6a4b0c1e1e6492fbd1231d21a6a6bbed3741
