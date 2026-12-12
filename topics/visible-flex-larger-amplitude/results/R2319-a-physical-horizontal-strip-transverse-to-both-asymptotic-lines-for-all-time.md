# R2319. A physical horizontal strip with two transverse asymptotic lines for the entire fixed movie

**Computer-assisted theorem.** On the R2151 fine sphere, for every $0\le t\le1$ and every material point with $0.13501\le|z(P_t)|\le0.27999$,
$$K_t<-.03,\qquad |dz(v_+)|>.01,\qquad |dz(v_-)|>.01.$$
Here $v_\pm$ are either choices of the two actual unit asymptotic tangents. On the narrower physical strip $0.136\le|z(P_t)|\le0.2502$ the stronger bounds $K_t<-.05$ and $|dz(v_\pm)|>.02$ hold. The strip is selected in world height and covers both charts, both hemispheres and the full original time interval.

**Rigid parts and the actual finite change.** The R2151 sphere has reach above $.3307$ at every time. A radius-$.32$ interior tangent ball gives total vertical span at least $.64$; equatorial reflection gives a point above $.32$ and its reflected mate. Every intermediate height in the theorem is thus attained. The nonvanishing of $dz$ makes each open height strip a union of circular cylinders on the surface. Choose any smooth $\chi$ whose derivative is supported inside the positive strong strip, $0\le\chi'<1$. Then $P-\chi(z)e_z$ acts by a rigid translation on each of the two exterior height ranges and is the restriction of an ambient diffeomorphism. Across its support the exact squared-length change on either unit asymptotic tangent is
$$-\chi'(2-\chi')dz(v_\pm)^2\le-.0004\chi'.$$
This provides the entire-time, positive-width physical support used for shortening characteristic stresses.

**Directed transverse test.** In either native regular frame put $n=P_1\times P_2$, $d=n\cdot n$ and $(A,B,C)=n\cdot(P_{11},P_{12},P_{22})$. The normalized disk frame is allowed because tangential connection terms disappear under contraction with $n$. Let $u=(-z_2,z_1)$ and $H=Az_2^2-2Bz_1z_2+Cz_1^2$. For a unit horizontal tangent $w=dP(u)/|dP(u)|$, its normal curvature is $H/(\sqrt d\,|dP(u)|^2)$. If $v$ is either unit null tangent, the difference of their unit-rank projectors has trace norm $2|\sin\angle(v,w)|$. The bound $\|S_t\|<3.024$ from the R2151/R2155 curvature certificate and $|dP(u)|=\sqrt d\,|\nabla z|\le\sqrt d$ therefore imply
$$ |dz(v)|\ge\frac{|H|}{2(3.024)d|dP(u)|}\ge\frac{|H|}{6.048d^{3/2}}.$$
A strictly positive certified $|H|$ implies $u\ne0$. The code pays $6.05$ in this denominator and uses directed arithmetic for $K=(AC-B^2)/d^2$ and the transverse bound.

**Whole-domain accounting.** The original $20,736$ native shoulder/disk space-time roots are subdivided into $331,776$ closed boxes. In roots whose position range meets the candidate height range and whose strongest test is unresolved, bisect all three dimensions again: 207 roots are replaced, leaving $354,960$ boxes. Of these, $47,869$ intersect the tested absolute-height window. The position and five native derivative slots use the pinned signed-Gauss program, R2245's old-control allowance and R2151's $.000670496$ position envelope. All positive Bernstein products retain the $8\cdot10^{-8}$ entry allowance, including the $5.2\cdot10^{-8}$ old-control bound; the extra dyadic contractions have positive normalized rows, at most 51 entries and absolute inputs below 100. The additional levels cost below $10^{-8}$ even with a $3\cdot10^{-12}$ row-sum allowance per contraction. Corrected first and second jets use their full original space-time enclosure on every child.

For each failing box subtract the *entire* outward absolute-height interval from the candidate window. The first test has zero failing boxes. For the stronger test 739 boxes remain, all outside the open surviving interval from the stored lower endpoint $.135$ to $.25021291648312083$. The theorem's rational endpoints are inside the covered binary64 intervals. The lower hemisphere is included by taking absolute heights before forming the complement.

[Immutable strip program](https://github.com/Rogerhu12/math-research-public/blob/b6d4b9addce7df2b8f5ffb0ebc73f59fa793117b/.github/workflows/larger-6b811939-full-time-true-height-strip.yml) · [Pinned native enclosure](https://github.com/Rogerhu12/math-research-public/blob/7499f2ea52d87020b6098d3a3aebd6cd301761b9/.github/workflows/larger-6b811939-spatial-four-fans-1661.yml) · [Run 48920186894](https://github.com/Rogerhu12/math-research-public/actions/runs/48920186894). Combined JSON SHA-256 `d660bee605ca3b6d86122f6a3ad30534e8bfca6c8fe8cb35e98869eb39c7bedb`. Uncompressed NPZ SHA-256, shards 0 through 7:

```
cd2167a490c58d67ba40c4f9f37ef1659305950bed2241f7514d8796fa33a705
7919e3d2782ae51d2b511798a8a52f5c6d05bef01135d7cc698a04bb9f39fa92
27058800071dad9f865ab76f585887c2ff7ffc79cb33eae0e1cb2b50e8233c89
d51f5f9bba51d1ecee2569314b3f92bfa2eefb87fa4bbd772f2fd2737992b6a0
ee735a7a5f37779d72202d9c66ec1dea91d8f105df3047fe2c8278f89e3a9559
62f0b7d555182d6937d919e3a6da5b7ed76c1d63f7e491c34b95b8b92b96ec35
50f5211e5c37f7178f5c841d25dc31598cf135257afad55393ae402b015723d0
6c16956c6a7ae2c0a0fe98a42372a001d5ea333cbed5e902f4034db98cb3e76f
```
