# R3349. Seven shoulder checks with the displacement included

For the R3325 motion, the true price on the 25 pieces outside piece 13 is below $.969203$ ppb. The positions do not change. This sharpens the envelope used when replacing the remaining central gap.

Use R3325's $.965860$ ppb on the fifteen shoulders and R3317's $.93$ across the disks. On pieces 3 and 5 the B price is below $.693$ by R3227. Thus $1.00004(.693)+T(.081)+.032<.88$ by R3317. Similarly use $1.00004(.317)+T(.283)+.032<.86$ on 25. R3317's live support comparison still applies because $.969203-.010002>.55(1+.969203\cdot10^{-9})$. The same inequality covers the R3297 right connection with $c=.25$. R3126 covers the terminal segment.

[Checks](https://github.com/Rogerhu12/math-research-public/actions/runs/49210687996). On the remaining shoulders use the R3317 direct Gram calculation with the ten additional columns, including on the intervals with nonzero shared corrections at $.697$ and $.703125$. The combined spectral mass is below $.008$, and the native row, correction row, and preconditioner bounds are $3,.01301,4.81$. There are at most 44 columns, with absolute clock sum below 49, so the R3179 reserve applies. On piece 8 allow $.025$ ppb. Use three times the R3179 degree in phase intervals, giving $1.155$ in place of $1.083$ in R3317. The factor includes R3179's outer-polynomial allowance on 8.

On 9 keep each R3317 cell below $.971$ ppb and recompute all others with 640 phase intervals, 160 radial intervals and 660 angular intervals per quadrant. Thus use $1.013$ for the clock and retain $1.32$ on the spatial secant products. In the second spatial estimate replace $.948$ by $.988$ since $e=3(34\pi/160)^4/128$, $f=3(294\pi/1320)^4/128$ satisfy $e+f+ef<.012$ by R3227. The grid reserve stays at $.023$.

Piece | Cells | Full price in ppb | Report SHA-256
---:|---:|---:|---
4 | 1125 | .762745 | 44062faac2a95702d6b276512426033dddb7332b7cb46927194a47f027dc4eb9
8 | 1125 | .606244 | 680271b16cfc2c0f38a9716e58edf88231c1dcde440faefb74c09011fcf12860
9 | 1125 | .969203 | f3e990926923631a5651803be057c76682dd8da24583cd34a8595ad54642a5c4
14 | 1125 | .437612 | 3fef059879169a588e78f2460090de0d077af4ad26b3bab938bd6a614b5d73d1
15 | 1125 | .450574 | 9571bd62632e9476df8adf4eb7eeda13a44ab3117ed92fb6cfed0b988c8468c4
16 | 1125 | .450574 | ce860cffc53c1766aaefa0bb4718ba42f176545ae44d03c82479046c5cb78a93
21 | 1125 | .568994 | 00b46b117a439d83c7b3bf42a18201769df8833e49165b26d9634c6913030215

Prices include $10^{-7}$ ppb for the final arithmetic as in R3317.
