# R3513. Two connections to the new left-hand extension

Use R3489 with the complete motion of R3473. The following choices each increase the marked half-distance drop on the left accurate interval to above $.00682767085$ while preserving the R2698 metric, the whole-time price enclosure, both endpoints, the prescribed positions and their accurate neighborhoods, reach above $.3307$, the R3082 amplitudes and spatial $C^2$ continuity.

Keep $h=.6202421361150093$ as in R3341. In each row take $e=f+3\cdot2^{-26}$ with the displayed times interpreted exactly in binary64.

Row | $x_\star$ | $f$ | $e$
---:|---:|---:|---:
0 | $21/64$ | $.6194730415555386$ | $.6194730862590222$
1 | $1$ | $.6178983112332161$ | $.6178983559366997$

From the R3341 exterior position $L(f)$ on piece 12 take the unscaled chord over $[f,e]$ to the R3489 position at $x_\star$. On $[e,h]$ use the R3489 sextic at $x=x_\star(h-t)/(h-e)$. This changes only $[f,h]$. Thus the price stays below $.01$ ppb on the whole closed interval
$$
 [h-(21/64)(h-e)/x_\star,\ .6296171888430071] .
$$
The marked half-distance at $x=21/64$ lies in $(.95354868293648,.95354868293649)$ by SEXTIC_ENDPOINT_MARK. Combine with R3301's upper bound $.94672101208$. Row 1 also retains the remaining portion up to $x=1$, whose price is below $.479$ ppb by R3489 and where the half-distance reaches $.95460974443705\ldots$.

[Run 49300297988](https://github.com/Rogerhu12/math-research-public/actions/runs/49300297988). As in R3341 include $W$ and the full paired differences at $f$, and use the actual marked chord slope after this addition. The marked decrease rates exceed $1.08845$ and $1.08953$ in row order. Use the R3257 checks on 1378 shoulder and 909 disk cells. For both rows the variance and starting price are below $.040,.240$ ppb on the shoulder and $.010,.070$ ppb on the disk. At fraction $v$ along a chord the price is therefore strictly below
$$
 .240(1-v)+Bv+.040v(1-v)
$$
in ppb, with $B=.010$ in row 0 and $B=.479$ in row 1. These quadratics attain their maxima at the first and last endpoint respectively. Consequently both options preserve the R3473 price interval since the witness and the rest of that central shoulder are unchanged.

The regular stretches and signed margins on the chords exceed $.217917,.00049301$ on the shoulder and $.817658,.43497$ on the disk. Changes in position and regular differential are below $5.747\cdot10^{-7},1.831\cdot10^{-5}$ on the shoulder and $2.365\cdot10^{-8},6.104\cdot10^{-6}$ on the disk. Thus the R3257 support comparison persists.

The replacements are disjoint from the other accurate intervals. With R3441, R3373 and R3417 the four accurate intervals have combined marked half-distance decrease greater than $.10963338$. With the shorter right accurate interval starting at R3293 and ending at R3345's $t_4$ the same sum still exceeds $.10885016$.

SHA-256 of the final two-row reports in chart order

    e4ad7194219b91d1102b13862f585a05858b1e17c2d3d29b29dcdc83e3f118f2
    f1fa8470b6d9d376e1a9412ae1c3a9df45dee4b3831b8a594d7835a2a439d565
