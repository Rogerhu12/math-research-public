# R3249. The remaining interfaces for the twenty-six prescribed positions

**Proved.** On the unchanged R2698 metric $g'$ there is a motion through all twenty-six prescribed positive positions, with full relative spectral error below $2.315$ ppb on $[0,1]$. The accurate intervals of R3241 persist. The R3245 test leaves only the isolated original positions, the left support of $.972$ and the two attachments at $3/4$. The estimates here complete the **metric** part of the attachment calculation for the new exterior of R3362. They also bound the signed curvature loss on all the chords, conditional on the exterior tests stated below.

## Exact position differences at the original knots

Let $Y=Y_R$ be the prior rational exterior and use $Q,g'$ from R3245. Write $F_i$ for the R2846 prescribed position and $e_i$ for its clock with the zero-based R2698 numbering, the initial clock being zero. At each of the nine clocks below the difference is
$$
 D_i=F_i-Y(e_i)=A_{434}Z_{434,i}+A_{553}Z_{553,i}-A_\phi Z_{\phi,i}.
$$
Indeed $F_i$ and $Y(e_i)$ have the same native, spectral and three preceding spline layers. The interior cardinal correction in $Y$ vanishes at the knots, leaving the matching $(164,107,62)$ field. Use the $434$ and $553$ layers on the two archived grids of R3181, with the same seam conversions and polar constraints, subtracting positions before any products. The initial $W$ enters $g'$ and does not enter any of these nine differences.

The tests use $g'-m(dD_i)^T dD_i>0$ with R3245's threshold conversion on 892 shoulder and 592 disk cells per position, retaining the R2698 spatial costs and $2\cdot10^{-5}$ reserve. The signed margins after these costs exceed $.000107$ and $.00854$ respectively. Every threshold is an upper bound. The order follows the reports.

$i$ | Time | Shoulder $Q$ | Disk $Q$
---|---:|---:|---:
3 | $133/256$ | $.010$ | $.010$
4 | $.622$ | $.050$ | $.010$
1 | $.015225383132953851$ | $.010$ | $.010$
2 | $81/256$ | $.010$ | $.010$
11 | $.951$ | $.010$ | $.010$
12 | $.972$ | $.010$ | $.010$
8 | $.776$ | $.010$ | $.010$
9 | $.856$ | $.010$ | $.010$
10 | $.916$ | $.010$ | $.010$

[Verifier](https://github.com/Rogerhu12/math-research-public/commit/0b9dae47cf914f26ce5f09226f563887be77036a), [run 49127693951](https://github.com/Rogerhu12/math-research-public/actions/runs/49127693951). Report SHA-256 for part 0 then part 1, shoulder before disk

    35edebe6066df199202cff6d895fac894d6a1e8f9104b2c01b2eb95812fb4b0c
    d20b46329a6ac69d29d51b44db2bba41e3a227f40fb35d6d5cea8e388ee1df11
    45896e25d15a74d67800010307d40a9b55c28b2bfe36df296e8e864eb89e2eca
    b40836482b30415cf1645581acfcfd467c02cb5d5223f9717b276cf27d5c2094

## New exterior

Take $L$ of R3362, with full price below $E=2.217$ ppb, $\|d(L-Y)\|\le .00000582$ and $\|\nabla^2(L-Y)\|\le .004154$ in the R3314 regular frames. Use R3241 with all R3245 chords replaced as specified there. Keep the R3126 terminal interval from $.972$ through $1$. At each of the nine clocks use the R3306 small support with center $e_i$, one-sided at $.972$. Thus at time $t$ on the support the two endpoint maps used with the R3314 cutoff fraction are $L(t)$ and $F_i+P(t)-P(e_i)$. At $e_i$ use fraction one toward the second. Choose the supports disjoint and avoid every other specified position and every retained interval, apart from their own endpoints.

For the live difference $D$ on the support, including the two $10^{-16}$ first-jet allowances and the R3314 reference stretch, we have
$$
 Q(D)\le\left(\sqrt{.050}+
   \sqrt{10^9}\,\frac{.00000582+2\cdot10^{-16}}{.22476}\right)^2<1.09.
$$
The live second endpoint has price below $.010002$ by R3314. Divide the linear interpolation by $\sqrt{1-.55\cdot10^{-9}v(1-v)}$, where $v$ is the fraction toward the accurate position. The R3245 bound with $c=.55$ and $.010002$ in place of $.01$ gives a price below $E$, since $E-.010002>.55(1+10^{-9}E)$. At the knot, $v=1$ and the exact prescribed map occurs. Each one has a strictly accurate neighborhood by continuity and compactness.

At $3/4$ use the two R3153 exterior times unchanged. The regular differential and Hessian differences of the center from $Y(f)$ are below $.000007661,.006109$. Thus against $L(f)$ the variance is below $10^9((.000007661+.00000582)/.22476)^2<3.60$. Use the scaled chord of R3245 with $c=1.80$. This costs below $E$ because $E-.01>1.80(1+10^{-9}E)$. The additional price over the center price is below $5(1-v)$ ppb, hence below the R3153 reserve $10^{-6}$ ppb for $1-v\le 2^{-28}$. The old $2^{-49}$ accuracy neighborhood persists.

R3245 bounds the remaining six chords by $2.315$ ppb. The original clocks $.697,.703125,.735$ and all the further prescribed maps internal to the long interval need no chord. This accounts for the twenty-six positions on one continuous motion. The unchanged R3126 interval costs below $.409$ ppb. The endpoint maps and the R3241 marked decrease are unchanged. Thus strong continuity in spatial $C^2$ and both R3082 amplitude bounds persist.

## Signed loss

For the nine frozen knots R3314 gives the bounds $.000024,.0095$ for the ordinary first and second differences from $Y$. After the change to $L$ they are below $p=.000030$ and $q=.01366$. The $3/4$ chords fit these bounds too. The relative differential difference in the unscaled chord's metric is below $r=.000083$ as in R3245. The regular stretch exceeds $.198$. Assuming the same signed tests and comparison to $P$ for $L$ as in R3245 and ordinary Hessian below $400$, R3314 gives the signed loss
$$
 (2\cdot3.02378 p^2+2rq+3\cdot401 r^2)/8+3\cdot10^{-8}
 <.0000014<.00010(.198)^2 .
$$
This includes the live cutoff allowance. The ordinary comparisons in R3314 and R3153 fit the R3245 support slack, and dilation preserves reach. Thus the exterior hypotheses would give full reach $>.3307>.1D'_0$ throughout. The exterior thickness test and full-time $.01$ ppb target are separate questions.
