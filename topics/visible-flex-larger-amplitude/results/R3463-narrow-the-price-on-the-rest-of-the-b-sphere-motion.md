# R3463. Narrow the price on the rest of the B sphere motion

Take the common exterior from R3459, with the stronger early block and all shared insertions. In ppb the maximum on the complement of the open pieces 8 and 13 is below $.430192$. Excluding also the open piece 21 gives below $.406238$. The proof keeps every material map.

## Unchanged R3227 tests

Use [shoulder](https://github.com/Rogerhu12/math-research-public/actions/runs/49072471241/job/150948974900) and [disk](https://github.com/Rogerhu12/math-research-public/actions/runs/49072471241/job/150948974689) SURFACE_SLAB and PHASE_NODES. The four measured shoulder maxima of each of 14, 15, 16 are below $.288191$, $k<.013412$. The four measured disk maxima of 21 and 25 are below $.249313$, $k<.022334$. In R3459 take $L=4.54,n=27,c=.001,.0131$ in chart order with $a=1.91,7.23$ and $m=4.70,1.56$. The correcting angular contraction has at most 66 nonzero products. This still gives $.0045$ including the truncation. Thus R3227's sharper four-point formula gives respectively
$$
 1.262\left(\frac{(.288191+1.563(.0045))/.948+.002}{1-1.32(.013412+2\cdot10^{-7})}+.000201\right)+.000201<.404,
$$
$$
 1.262\left(\frac{(1.002(.249313)+1.577(.0045))/(1-.052(1.266))+.002}
 {1-1.32(1.266)(.022334+2\cdot10^{-7})}+.000201\right)+.000201<.365 .
$$
The other charts on those five pieces cost below $.318$ by R3227.

## Selected radial cells of eight shoulders

First use R3383's old tests, substituting $.0045$ by R3459. In addition to the five pieces there, use R3299 on 17, 19, 22 with the same local degree test and
$$
 (d,c_d)=(21,.000950),(34,.002284),(16,.000001)
$$
respectively from [TIME_CONVOLUTION](https://github.com/Rogerhu12/math-research-public/actions/runs/49085563994/job/150990096454). On cells R3383 rechecked take also its rechecked price minus $.010$. Indeed $L=7,n=18,c=.001,a=1.91,m=4.70$ suffice there for $.0045$ and each branch saves at least $1.036(1.32)(.012-.0045)$. Keep a cell directly if this gives at most $.405$. In the comparison at the cutoff allow an extra $.000001$ ppb for final scalar operations. Use R3383's four outward-rounded convolution tails and its separate $.003051$ allowance on 21.

Recheck all other cells using the extended-precision first contractions of R3459. Use $(N,M)=(112,480)$ for degrees $(35,294)$ on these shoulders, with ordinary and eighth-order factors $1.32,1.003$. At the cosine clocks use the price
$$
 1.020\left(
 \frac{\min\{1.32(H+d_0),\,1.003(H_8+2.22d_0)\}+.000002}
 {1-1.32(k+2\cdot10^{-7})}+.0000201\right)+.0000201
$$
for the R3459 raw and filtered measurements in ppb and its extended reserve $d_0$. Take maxima over the tested times. The time rule uses $8n$ intervals with $n=2\max(d_{14},h)$, $h=32$ on 21 and 8 elsewhere, giving $\sec(\pi/16)<1.020$.

Piece | Rechecked cells | Upper over the rechecked cells | Upper including retained cells
---:|---:|---:|---:
6 | 57 | .346976 | .405001
10 | 33 | .402966 | .405001
11 | 34 | .402968 | .405001
17 | 10 | .299777 | .405001
18 | 61 | .332996 | .405001
19 | 52 | .342770 | .405001
21 | 134 | .430192 | .430192
22 | 1 | .243009 | .385037

The rechecked cells also give genuine **lower** bounds even with insertions. Use $(H-d_0)/(1+k+2\cdot10^{-7})$ on the original point and clock. The final ACTIVE_TOTAL entry exceeds $.4005143$ on 21, $.3776964$ on 10, $.3776956$ on 11 and $.3317931$ on 6. If the witness lies in any live support, take a boundary of the component on its own piece as in R3423. Both unmodified maps are within $10^{-16}$ in regular derivatives of the same frozen position there, costing less than $.000004$. Thus after insertion the respective true maxima still exceed $.400510,.377692,.377691,.331789$.

The eight disks are covered above and by R3459. For all remaining pieces except 8 and 13 use R3299, R3307, R3334 and R3387. For the ordinary R3383 supports take
$$
 A(1-s)+.04s+.41s(1-s)+.000002
$$
with $A=.405001$. Indeed the frozen positions at the two ends of 21 are also tested at the ends of 20 and 22. This gives less than $.406238$ on each support by completing the square. At $2/3$ the exterior R3342 transition now costs below $.335$ by R3346's frozen $.334$ bound and the $.020$ variance coefficient. The early live insertions retain the R3387 estimate on 3–5 and use the price on piece 6 for its incident side. This proves the claim.

[Run 49131059568](https://github.com/Rogerhu12/math-research-public/actions/runs/49131059568), [source](https://github.com/Rogerhu12/math-research-public/commit/c3120a84678d2ffdcf928092167b3964fc24e344). Report SHA-256 in table order

    a2c0c531bc89756e89fdda82520ea5d41a243b159dd27a91714ce110044fe8c4
    e891698384d7cc75674955e7420db495d3382a04ea76fd7dfad15a2d93f2b139
    b50c8b637dc5bf57369fde8866b6b385e79c8e0cff3537dde6d379d72b5cf137
    df28740635b0774a3d158751b7452500f26fe0275e82c45e53f44e25db304e04
    1ac2cefec530dc72ab47301d5c6cb52d9dd79094072b0771acbfdbe7f870b873
    f0125c2aeaeedafd46d01c6078f6353b3cde95a7a348a94f29093eb08483d872
    130eaa61fb387c1378eb0697b05080430010bc88ae9e0f99b04e0da96e8072d3
    6c151dda58daf17b648e57a0027f9553a007729c651937c85fd1ec961e144a87
