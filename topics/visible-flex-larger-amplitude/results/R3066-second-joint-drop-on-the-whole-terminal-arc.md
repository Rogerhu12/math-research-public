# R3066. A second strict joint drop on the entire terminal interval

On the fixed R2698 initial sphere with its one metric $g'$ keep **all** material labels and $[.972,1]$. Use the physical terminal fits of R2918 with one further simultaneous refinement. Their true suprema in ppb now satisfy
$$
 E_{0,4}>3.471>2.15>E_{1,8}>.55384>.409>E_{2,16}.
$$
The second joint drop exceeds $.14484$ ppb. The mesh triples are $(164,107,62)$, $(244,142,69)$ and $(434,284,83)$ and the time degrees are $4,8,16$. This statement concerns the full terminal interval. It leaves open its geometric attachment and convergence down to $.01$ ppb.

**Last physical fit.** Write $P$ for R2151 and $B$ for the R2530 three-layer map including $P$. At the stored endpoints $a=.972,b=1$ take the displacements $B(a)-P(a),B(b)-P(b)$ plus the two third-grid increments Z of FixedLate part 2. Add to $P(t)$ their secant and the **fifteen** degree-sixteen interior cardinal fields C of that same part. Use $u=(t-a)/(b-a)$ and the cosine extrema of R2918. No substitution of the finer row F of R2918 is made. The common initial $g'$ uses exactly the original row 1 displacement on B.

**All spatial points.** At each of the 101 cosine extrema of order 100 rounded in $t$ (checked $u$ error below $10^{-13}$) apply the two R2698 tests on the physical Gram $G$ with multiplier $4\cdot10^9$,
$$
 g'\pm4\cdot10^9(G-g').
$$
There are 1278 shoulder and 834 disk cells at each node. The procedure is R2990 with maximum angular order 165, integer stride 331 and center 165. Indeed a pair of odd component modes adds to at most 330, and the even component needs just one index shift after squaring. The power truncation has total absolute tail below $5\cdot10^{-20}$, the integer rounding costs below $2^{-84}$ per coefficient and the component masses are below ten. Use the same $2\cdot10^{-5}$ reserve in addition to the entrywise second-derivative interpolation allowances, with coefficient mass below 1000 for each final entry. All eight parts have zero open tests and remaining margins above $.0002968$. Hence the nodal price is below $.25$ ppb.

**No time gaps.** On any fixed $g'$-unit direction take the R2990 tangent approximations $A,B_*$ of degrees $31,27$ and write $V$ for the new degree-sixteen correction tangent. The polynomial
$$
 |A+V|^2-1-|A-B_*|^2
$$
still has degree at most 58, since $31+16,2\cdot16<58$. The same R2618 and R2818 error allowances apply. Thus at each time node the displayed polynomial has absolute value below $(.25+.000201)10^{-9}$. Its norming factor is now
$$
 \sec\!\left(58(\pi/200+10^{-6})\right)<1.633 .
$$
The square restored is below $1.01\cdot10^{-18}$, so $|A+V|<1.000001$ throughout. As in R2990 the total restoration cost including the true tangent is below $.000201$ ppb. This proves the upper bound since $1.633(.25+.000201)+.000201<.409$. The other inequalities are R2918 and R2990.

[Physical source, run 48986320968](https://github.com/Rogerhu12/math-research-public/commit/7ac5903a342c514d1a695d545c57dceb0fd961b0) part 2, archive 16631548185. [Full interval verifier, run 49019997126](https://github.com/Rogerhu12/math-research-public/commit/8644666d8527bb92f11a5b90c6935e0a6f7ef2c7), level 2, degree 16, all eight residues of the node number. State SHA-256 followed by the eight report SHA-256 values

```
ac2f31a2c495da926b827cf730cc5bba4a63eae3b651a1a97eaea99daf4379fa
37f183f1ba435b25c95fe64ca0f49f2987f90ce97f2b88970f65a6eaca2c68ae
f19a7a5397f34b0e0c2c590faa95d02890b649c47ee4d4f9843dadaa70606805
df43e54cd0cb0d45f52003d3a0bf888b5e1b737ec0ceabded29477d99db7d8dd
4a1b8e2a2963cff4f560847b1690dbe5cfb3d45e03b78a554f071e6ea7089a6e
425d1beef54c052248e5abb0fbd61da984305d8806be518c54e842eed24c3f7d
568ae3aa754a4ed6baab5f527599c404567a95bf89a3373a694d31872fb73ff7
76d5c9929ac7e00683a70ccfbe86ee36709b547e1243f5cf33af207c4a0d477d
7c91ff1713a239e3339e02517450a083d1fde56758f0e8daa338f7d3ce144d8d
```
