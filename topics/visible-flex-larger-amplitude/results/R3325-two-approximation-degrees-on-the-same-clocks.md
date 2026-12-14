# R3325. Use two approximation degrees on the same clocks

On the R3317 movie the 25 pieces outside 13 have full price below **1.060 ppb** against the same R2698 metric, with no change of maps or geometrical claims.

Let $d,e$ be the degrees for $k=9,13$ in R2618 and $A_k$ its surrogate for the physical tangent along a material unit direction. For each of R3203's fifteen pieces, $d\ge8$. From the squared length of $A_{13}+U$, with $U$ the correction differential up to $Y_R$, subtract $|A_{13}-A_9|^2$. This costs less than $2\cdot10^{-9}$ ppb, bringing the time allowance to $.000202$ ppb each way. Expansion around $A_9+U$ leaves degree at most $d+e$. In the R3203 formula use $\sec((d+e)\pi/(8e))$ instead of $1.415$. Use the cell degree $L$ of R3275, replacing both occurrences of $1.48$ by
$$
 f=\sec(L\pi/168)\sec(278\pi/1536).
$$
Take $m,k$ directly from columns 7,8 of each R3111 shoulder cell in the same units.

In the R3317 transfer formula for these fifteen pieces and 21 the largest frequency of $Y_R$ is 123, so use $\sec(24\pi/160)\sec(242\pi/1344)<1.332$ instead of $1.35$. In R3362's mixed term use $A_9$. This costs below $2\cdot10^9(1.002\cdot10^{-9})(2.1\cdot10^{-6})<.000201$ ppb each way by R3305. This term and the entire sum now have degree at most $d+8$. Replace $1.262$ by $\sec((d+8)\pi/(2N))$, $N=\lceil12(e+8)/5\rceil$.

[Check](https://github.com/Rogerhu12/math-research-public/actions/runs/49203747847) in 192-bit arithmetic. In R3111 order use R3362 column 7 rounded up to
$$
 (.165,.250,.187,.239,.242,.195,.107,.108,.254,.274,.279,.279,.007,.007,.009)
$$
in ppb. Combining as in R3317 gives below $.965860$ ppb on the 15 retained shoulders.

On 21 job 150948974900 of R3227 gives $m,m_r<.399225$, $m_q,m_{rq}<.408622$, $k<.013412$ and clock mass below $4.173$. Use its sharper bound with $A'<.406275$ and $.013$ reserve. For the transfer use $H<.2735$ and for R3305's cross term $S<1.331\cdot10^{-6}$ in job 151044841857. The B, transfer and cross terms before the $1.00004$ multiplier on B are below $.581152,.443024,.028937$ ppb respectively. Report SHA-256

    baa8681a22f91eefe0646483a8ff358b58c558b5c928cff7df610a4a20dcb25f

On 3–5 take $.827$ by the final piece 4 sharpening of R3227 and its table. Thus $1.00004(.827)+T(.081)+.032<1.004$. On the remaining shoulders keep R3317, separating 14–16 from 25 with R3227's B bounds $.480,.317$. The disk, live support, terminal and chord estimates there apply with the new limit.
