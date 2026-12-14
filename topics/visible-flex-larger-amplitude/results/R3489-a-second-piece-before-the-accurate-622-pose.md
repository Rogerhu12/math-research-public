# R3489. A second piece before the accurate .622 pose

Take R3341, retaining its first sextic and the time $h=.6202421361150093$ at its earlier endpoint. Extend that accurate path backwards by a new sextic through the first $21/64$ of its unit parameter. Against the fixed R2698 metric the resulting closed arc has spectral price below $.01$ ppb, marked half-distance drop greater than $.00682763$ and reach above $.3307$. The first new portion contributes more than $.0005180412$ to the drop. This gives a local path into spatial $C^2$. Replacing the earlier connecting chord in a complete motion requires a separate test.

**Curve.** In R3341 notation let
$$
 B_{j,k}=\sum_{i=0}^2 W_{j,k-1,i}X_i+A Z_{j,k-1}.
$$
Use the same artifact 16714888178, taking all sums exactly on the dyadic inputs. Measure $x$ backwards from $h$. For $0\le x\le1$ use
$$
 X_0+\sum_{k=1}^6 B_{0,k}+\sum_{k=1}^6 x^k B_{1,k}.
$$
At $x=0$ this coincides with R3341. The original fit on the entire $0\le x\le1$ had held prices above $.01070$ ppb on both grids. Restrict by the following continuum test.

[Run 49272258763](https://github.com/Rogerhu12/math-research-public/actions/runs/49272258763). Apply the degree-12 signed Gram test of R3441 on all 1278 shoulder and 834 disk cells, with subdivision depth at most eight. Each cell's list covers the unit interval in $x$ by closed dyadic leaves. The first leaves with nonpositive bounds start at $84/256$ on shoulder cell 561 and at or beyond $97/256$ on all other shoulder cells with nonpositive bounds. In total 240 shoulder cells have such leaves. The disk has strictly positive bounds throughout. Thus through $x=(21/64)$ use only strictly positive leaves, using the closed preceding leaf at the boundary. The six Bernstein derivative coefficients of the marked half-distance exceed $.00157879237555$ in increasing $x$. At $x=0$ the value exceeds $.95303060423966$, so at $x=21/64$ it exceeds $.95354864547$, while R3301 gives below $.94672101208$ at the other end of the combined interval.

For regularity use the complete sextic. Regular stretches and signed margins exceed $.216883,.00035495$ and $.707401,.425457$ for shoulder and disk. On eight equal subintervals of the unit interval in $x$ compare to $P$ at $q-(a-q)(3/4+x)/32$ rounded to binary64 at their respective midpoints. The position and differential errors are below $.000188053,.00100541$ and $.000105759,.00268026$. R3157 gives normal distances below $.0047$. Hence the R2694 support surplus exceeds
$$
 .11476-.000188053-.0047(1.987947+2\cdot.3308)>.102.
$$
The two charts match by R3341. On the full sextic the smallest signed Gram bound is above $-2.364054$ even on the unused leaves. Therefore R3441's general estimate gives an upper bound $.01(1+2.364054/.22476^2)<.479$ ppb there.

Report SHA-256, shoulder before disk

    d5eaf64712faf7caf2125c76e258f32d250913b715c7d2d57af341aa6d4d3be5
    de8b602f66dca0af769355f1d00475efebce8ae086a00b2db91118955f2a9fd0
