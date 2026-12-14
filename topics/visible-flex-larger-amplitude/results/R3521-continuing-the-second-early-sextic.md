# R3521. Continuing the second early sextic beyond the first obstruction

Use row 1 of R3513 with $h=.6202421361150093$ and $e=.6178983559366997$. Keep its joining chord and the original map at $h$. Write $x=(h-t)/(h-e)$. On $0\le x\le1$ replace the R3489 position by
$$
 F(x)+4x(1-x)A_{553}V,
$$
where $V$ is the field of [run 49350524846](https://github.com/Rogerhu12/math-research-public/actions/runs/49350524846), artifact 16793010102. Use its exact binary64 rows on the R3341 shoulder knots, zero outside the recorded indices and identically zero on the disk. The unchanged endpoints also preserve the two neighboring positions and the R3513 chord estimates. The new R2698 spectral price is below $.01$ ppb throughout $[h-(127/256)(h-e),.6296171888430071]$.

**Selection.** The R3489 leaves with nonpositive test and left endpoint below $1/2$ occur on precisely the following zero-based shoulder cells
$$
 54,71,72,561,566,567,573,575 .
$$
In the original shoulder knot grid of the $A_{553}$ field let $j$ denote the knot interval containing the midpoint of such a cell. Use control rows $j-4$ through $j+9$ restricted to indices $6,\ldots,N-4$ in an array of $N$ rows. The actual selected intervals are $43$ through $56$, $60$ through $73$, and $544$ through $575$, interior to the shoulder. Thus the marked positions and both chart seams remain exactly unchanged. A changed row $i$ only affects spans $i-5,\ldots,i$. Recheck every cell meeting these spans in its interior, a total of $76$ consisting of $43$ through $82$ and $551$ through $586$. Elsewhere retain the R3489 leaves.

**Closure.** At degree-six control $j$ add $4j(6-j)A_{553}V/30$. Repeat the R3489 degree-12 test on the changed cells. The printed COVERED_PREFIX gives $127/256$ on cell 566 after taking the minimum start of every nonpositive leaf over these cells, capped at one. Taking the smaller of this value and $1/2$ proves the indicated closure. At the boundary use the preceding closed positive leaf. The stretch and signed margin exceed $.22220998,.05244524$ on the changed cells. The position and differential losses in comparison with R3489's eight fixed maps are below $.000187849,.000987644$ there. This keeps the R3157 and R2694 tests and reach above $.3307$. Of the $76$ cells, $39$ have at least one nonpositive test somewhere on $[0,1]$. These tests concern only the $.01$ threshold. No geometric test failed.

**Full second arc.** Repeat the same signed test with multiplier $5\cdot 10^{10}$ in place of $10^{11}$ for every touched cell with a nonpositive test somewhere and every untouched cell with a nonpositive test in R3489. The result FURTHER_CLOCK_PRICE gives 240 cells, minimum multiplier $5\cdot10^{10}$ and signed margin above $.00000903747$ over all their leaves. This is the first fallback level and hence none required the two weaker levels. All other cells pass the original stronger test. Thus the whole sextic has price below $.020$ ppb. On the joining chord of R3513 use $.020$ for the endpoint and the unchanged variance $.040$, so the price is bounded by $.240(1-v)+.020v+.040v(1-v)\le .240$ ppb. The rest of the movie, its prescribed maps, accurate neighborhoods, amplitude and continuity into spatial $C^2$ persist.

At $x=0$ the marked half-distance exceeds $.95303060423966$ and its $x$-derivative exceeds $.00157879237555$ throughout by R3489. At the opposite end of the full left accurate interval it is below $.94672101208$ by R3301. Hence this interval alone has marked drop greater than $.00709282118$. With R3417, R3373 and the portion starting at R3293's $.6597413646832804$ and ending at R3345's $t_4$, the combined drop exceeds $.1091153199$.

**Same full movie with the central bridge.** Start with R3485 and replace its R3513 row 0 by row 1 with the present correction. All changes lie in $[.6178983112332161,.6202421361150093]$, disjoint from the R3469 degree-sixteen bridge on $[l,r]=[.6296171888430071,.6597413646832804]$ and from piece 9. Both the upper bound and the lower witness of R3485 therefore persist, with true whole price in $(.77033049602996,.797103)$ ppb. The four closed accurate intervals and lower bounds on their marked drops are

Interval | Lower bound
---|---:
$[0,.015225383132953851/64]$ | $.00015627929$
$[h-(127/256)(h-e),l]$ | $.00709282118$
$[r,14495586000629837/18014398509481984]$ | $.92652729944-.83175164$
$[3804040485252279/4503599627370496,7710162562058289/9007199254740992]$ | $.00709056$

The sum exceeds $.1091153199$ on this one motion. This extension leaves the global maximum unchanged.

SHA-256 of ZIP, array and verification report

    a2833efd3d25672d605f5002b06c2ff3c3ee7479393d00880e4d21bffde8a468
    424e7a97e51f34a4ab033aa03ece718ff6ff236bb42dd3720425e2f725b5f135
    aa62c0a6e09dd1ab8cafec4d2bba3c360b101f366894909763f94e078a577eb8
