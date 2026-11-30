# R939. An outward exclusion on the previously fitted R935 material

The R939 separating-loop theorem applies to the fixed material with descriptor SHA-256 `9e0eb7d35e71d02cf6f656c9581b149d3a3c0180416c166e5a0f45fb8f684630`. It excludes an embedding of this spherical material with the prescribed hard disks and reach even at relative Gram tolerance $1/64$. This particular material includes the earlier two-marginal chart and the fixed determinant disk selection. The later circumference-protected material has a different definition.

Public Actions run 46326552175, job 141546570998 reproduced the archived field at
$$
 y_*=\frac{8812247538401173}{18446744073709551616}
$$
and evaluated its defining formula on the complete calibration interval and at all 27 prescribed material angles. At the final level the eight consecutive intervals in $z=(2+\lambda)^{-1}$ partition $[0,1]$. On each interval the full original angular circle was partitioned into 576 cells. The reported upper bounds for the angular coefficient $G_*$ on the eight intervals are as follows.

| Interval in calibration order | Upper numerator | Upper denominator |
| --- | ---: | ---: |
| 1 | 393788817371205736679 | 127503895037480420769792 |
| 2 | 6306449370531753784237 | 2040062320599686732316672 |
| 3 | 351055130437169509177 | 113336795588871485128704 |
| 4 | 6334802308942508116963 | 2040062320599686732316672 |
| 5 | 6361374087259140584585 | 2040062320599686732316672 |
| 6 | 1067004858436450573339 | 340010386766614455386112 |
| 7 | 239359619508423003393 | 75557863725914323419136 |
| 8 | 3188993788782364941185 | 1020031160299843366158336 |

Each row satisfies $10000\,\mathrm{numerator}<33\,\mathrm{denominator}$. The verifier writes an upper fraction only after every angular cell has been processed without an unresolved error and all 27 labels have received an enclosure. The eight fractions therefore certify $G_*<33/10000$ throughout $[0,1]$. The original run recorded `complete False` because its requested threshold was $3/1000$. Its flags and underlying integrals are retained as produced.

Any candidate satisfying $g_X\preceq(1+\eta)M$ would have a simple separating latitude of length $L\le2\pi\sqrt{(1+\eta)G_*}$. The two stationary disks have diameters $61/100$, and the fixed points give the required reach $\tau\ge141/2000$. For $\eta\le1/64$, using $\pi^2<10$ gives
$$
 L^2<40\frac{65}{64}\frac{33}{10000}
 =\frac{429}{3200}
 <27\left(\frac{141}{2000}\right)^2 .
$$
For the last strict inequality, putting the two quantities over $4{,}000{,}000$ gives $536{,}250<536{,}787$. In particular $L/(3\sqrt3)<\tau$ and $L<37/100$. The diameter bound for the projected spanning disk is at most $(1/2+2/(3\sqrt3))L<L<37/100<61/100$. R939 then gives the contradiction. This argument uses the outward continuous upper bounds on the intended material and covers the stated $10^{-6}$ tolerance. It does not require the earlier rounded matrix entry to coincide with the exact target.

[Public verification run](https://github.com/Rogerhu12/math-research-public/actions/runs/46326552175)
