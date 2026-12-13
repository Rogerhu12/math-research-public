# R3383. All sixteen intervals of R3299 cost less than .495 ppb

**Proved.** On the unchanged motion there, the complete material sphere and time union now have price in $(.364248,.495)$ ppb. This improves the bound on the same maps. The lower witness and eleven remaining shoulders are covered by R3299.

## Five remaining shoulder checks

For 6, 10, 11, 18 retain the cells already below $.485$ by the R3299 rule, using respectively
$$
 (d,c_d)=(34,.001606),(22,.000235),(32,.000811),(25,.001563)
$$
from its TIME_CONVOLUTION outputs, rounded upward. On 21 apply the same cutoff using R3299's last calculation cell by cell with $.003051$ combined time allowance, using the R3231 cubic improvement with $.953$ and $.012$ in place of $.948$ and $.013$.

On every other cell of those five shoulders take $6n$ ordinary cosine intervals with $n=2\max(d_{13},h)$, $h=32$ on 21 and 8 elsewhere. Apply R2618 with $.000201$ before and after multiplying by $1.036$. At each of those clocks use 112 radial and 480 quadrant intervals with degrees $32,294$. With the $H_{.31}$ convention of R3279 use
$$
 \frac{\min\{1.32(m+.012),1.002(m_8+2.22\cdot.012)\}+.002}
 {1-1.32(k+2\cdot10^{-7})}.
$$
Indeed the eighth-order quantities there satisfy $e_1+e_2+e_1e_2<.0015$. Both on 21 and on the retained intervals the new measurements have correcting mass below $.001$ and clock mass below seven, preconditioner below $4.70$ and native mass below $1.91$. For the correcting contractions replace $3(10+6+124)7(.0008)$ in R3203 by $3(18+6+132)7(.001)$. The raw entry error remains below $1.2\cdot10^{-13}$, enough for $.012$ on this chart. The old shoulder data on 21 also satisfy these bounds by R3227.

On the disk of 21 use R3227's own four maxima below $.249313$ and initial defect $.022334$ in its sharper cubic estimate. This gives
$$
 1.262\left(\frac{(1.002(.249313)+1.577(.055))/(1-.052(1.266))+.002}
 {1-1.32(1.266)(.022334+2\cdot10^{-7})}+.000201\right)+.000201<.477.
$$
The other four disks are below $.49$ as before.

[Run 49106820118](https://github.com/Rogerhu12/math-research-public/actions/runs/49106820118), [source](https://github.com/Rogerhu12/math-research-public/commit/6919b245e81f0d0f73c7e8ef24f026a79fda3665). Report SHA-256 in execution order.

Piece | Cells repeated | Final shoulder | SHA-256
---:|---:|---:|---
10 | 20 | .480929 | adaf8642f7b267f0984c3e325ee8e6fd81955b8f31c02a5f3c35d130568adb76
11 | 17 | .482243 | 371d7dad3a3b9035d561a70d3b033c81cf49cebc7e7909a8365af5fb412c7d7e
21 | 78 | .484107 | 71da5adf30cf290fcf37458177e8f98fce863c73fc7f8f03b718264f2a579005
6 | 35 | .484586 | 2e8a3021de62372192dc57c6922f2d919877a2cdd6f05cc4bc261fa0448a65e6
18 | 6 | .484155 | 92679de39105960ba15136b0e5ac2a40defd4457966c7ba11175156cb33ae4c1

## Fourteen live supports

Thus for $Y_*$ and its later refinements on 8, 9 and 13 the fourteen original R3306 supports now cost below $.495002$. Only the first line of its table of incident pieces needs improvement, since at the stored $.622$ piece 12 suffices for the common center. All the relevant frozen prices are below $.495$, so take
$$
 .495(1-s)+.04s+.41s(1-s)+.000002\le .495002
$$
on these supports as in R3306. Keep the same cutoff or include the later parents with these common frozen positions in its defining maximum. This concerns the fourteen original supports, excluding the later $5/8$, $19/48$ and $2/3$ insertions.


