# R3050. Whole-sphere bounds through all 38 intervals and an uncut joint refinement

**Whole paths on one fixed B metric.** Let $Y_8$ be the first 26-interval motion of R2874 at degree eight, $V$ the full 38-interval motion in R2794, and $V_R$ its R2866 refinement. On every one of their pieces retain the specified physical positions, including the interiors. With no time cutoff, over all real times in $[0,1]$, all material points and all unit directions,
$$
 931>E(Y_8)>566.448>520>E(V)>321.785>31>E(V_R)
$$
in ppb. The first step simultaneously refines the spatial and temporal meshes. The second refines the time law on two pieces. In particular every one of the other 36 pieces of $V$ costs below 31 ppb. R2794 and R2858 give embedding and reduction to focal radius on the whole domain. The remaining curvature and solver-level tests for this grid are separate.

Use R2874, R2838 and R2866. It remains to prove the 36-piece bound. Use R2654's $H,K,W$, retaining the signed correction after subtracting the background drift. On each piece set $l=\max(8,d_9)+8$ from R2618. Use the $N_t+1$ cosine extrema with $N_t=2\lceil7l/10\rceil$. The script checks $\sec(l\pi/(2N_t))<2.31$.

**Adaptive space degrees.** At each time node use $1044+669$ radial cells. Let $c,h$ be center and half-width in the global polynomial variable of R2654. In addition to the fallback degree 26, allow a local degree $p$ when a local ellipse of parameter $r$ maps into a global one of parameter $R$, with
$$
 \left(\frac{2|c|+h(r+1/r)}{R+1/R}\right)^2+
 \left(\frac{h(r-1/r)}{R-1/R}\right)^2<1,\qquad
 \frac{4R^{120}}{r^p(r-1)}<3\cdot10^{-13}.
$$
The first inequality encloses the entire image by its bounding rectangle. The second bounds the discarded Chebyshev tail from the mass 2 of R2654. On each chart use $N_r=2\lceil13(p+1)/10\rceil$ cosine subdivisions and $240$ equal angular subdivisions per quadrant. With the same denominator clearing, degrees in radius are at most $2p+2,p+7$ for $K,H$. The common angular bound is $2(137+16)=306$. The product of secants at the radial and angular half-spacings, as in R2654, is checked below $5.4,3.25$ respectively. The disk multiplier is at most $1.266$.

**Arithmetic and observed bounds.** Use R2706 with the actual measured row mass below $.013$, test-frame mass below $4.8$ and sampled $\|d(V-P)W\|_F<.0018$. The absolute interior cardinal sum is below six, in addition to the unit secant. Thus for correction contraction lengths $10,6,138$ the R2706 entry estimate still holds, since $7(10+6+138)<26(18+6+124)$. The transformed errors remain below $4\cdot10^{-9}$ and $4\cdot10^{-12}$ for background and correction. The enlarged frame defect, using $2\cdot10^{-7}$ before extension, is below $.08,.16$ in chart order. The R2654 and R2706 arguments for returning from the polynomial use the same transformed tail $3\cdot10^{-11}$ and now $\|d(V-P)W\|_F<1.266(3.25)(.00181)<.0075$ by scalar projections. Thus $.5$ ppb covers both propagated product errors, the kernel and the return. Use the raw $H$ maxima below $2.7,1.4$ ppb, discarding the diagnostic last column. At the time nodes the correction price in ppb on unit B directions is below
$$
 \max\left\{\frac{3.25(2.7+.5)}{.92},
 \frac{1.266(3.25)(1.4+.5)}{.84}\right\}<11.31.
$$
**Transfer in time.** The correction tangent on a unit B direction costs below $2.31(.0075)/\sqrt{.84}<.020$ throughout. Replacing $dP$ only in the cross term by the R2618 polynomial costs below $.041$ ppb each way. Apply time extension to the resulting degree-$l$ form. With R2874's original drift the bound is $2.31(11.31+.041)+.041+4.51<31$ ppb.

[Run 48980356348 source](https://github.com/Rogerhu12/math-research-public/commit/b5c23d0911d16cc974501ff49f017583086eab19) parts 0–17, all input hashes pinned. The two charts for each of two pieces accumulate in one report per part. Final coupled-report.json SHA-256 in order

```
12012cc040bba8161bbc672019563b02e0ebd20f479fda526c2074185e5369ed
75052536e0b33a5753e34d21396441b95e90d0f993334f2bdcf65ef2a9dbbc19
c68ffce2809e976ebab7855003cab2b8b3f3146a05ff587eecb649f3a9f04855
85e88ddbd2be1ce330a4d1aa31dcf2bc4f1749e1a581c442fc4f913b4bc992a5
0a0d4ca88d01eb9969e26598651fb543fb2b7c1c79d415c680bd501459ad1e03
86d1d6587b5d97af8b698aa977cefac8c52b24e9f2645b16d69fd8ee73bbfc79
896ac65f0636b76d541c18aa2e13fe42f694f2ae7ce767d6ac079d7e0aa79e31
a389ff7923ea8e7a28ead4e3f4543467dc0b7aaaa820c9871d6dc36d3930a66f
31dd61669159024942f513709afe4645b58100588714902a27f3368a72f33280
75d4e443fc0dc6d7a468cd6a7fadb6a4cd23e21346389adcb7834fa360dc7fe9
a85116188bcb6845ca2bea11cc06020eb475676476192abb1a08ed8aa7da3589
a635ee60fc711928ddc62d4a401b43f652b802b2ca34d98d035d3574ff99b47f
ecafa392799302402302ff31150a92dcf51a6e937776cfd36008363586e497a5
6beab5824ca59630635e8569414319dea630f9eadf54ddae56e1ee72618873a9
a9456bfeb4320232a261a11105090f83c76daad314757793d929f7d886629fba
7f8851fa5ac14084d43fabd72eedf611775d26203154d97cd734c2c7a7cc1641
db160e4b5ada5aeffbbef1d7c09e841b43b3c2395582cb734af003d877f7c9e5
3bdc2a5e2684d08b0638668680981a1887f212d289f8198aacfc9570beb739cb
```
