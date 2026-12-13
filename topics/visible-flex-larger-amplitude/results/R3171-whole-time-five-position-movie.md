# R3171. A single thick motion through the Schur-corrected five positions

Use the six positions $S_e$ of R3127 and R3163, including $e=0$. With their new initial metric $g_S$ there is one motion through all six positions on the original clock with
$$
 D_0<3.306939,\qquad \delta_{\rm mat}>.662889,\qquad \delta_E>.064589,
 \qquad \operatorname{reach}>.3307 .
$$
The error is below $950$ ppb at all materials and times, and below $.01$ ppb on a neighborhood of the entire R3267 inner arc and neighborhoods of all the other prescribed positive centers. This is a whole-time bound below one ppm for the changed initial metric. A sequence of whole-time decreases toward $.01$ ppb on this metric remains open.

**Static geometry.** All absolute principal curvatures are below $3.02378$. Apply R2710 at each time to the full R3127 expansion. Use all actual knots, the two scaled disk columns and all three scaled Hessian entries with the R2710 cancellations. Bound the pure second derivatives of the two signed matrices by R2710 and subtract the separate linear interpolation costs inflated by $1.000001$. Before these costs deduct $4\cdot10^{-6}$ for arithmetic and spectral tails. Relative to R2710 the angular length is increased from 184 to 264 on the first pressure. At raw tangent and Hessian masses below $25,150$ the two contractions of lengths 25 and at most 264 contribute less than $3\cdot10^{-12},2\cdot10^{-11}$ respectively by the R3111 bound. The normal error at nodes stays below $10^{-8}$, and the truncated degree-24 radial series discard less than $10^{-18}$ per mode per component. These changes still fit the new deduction.

Chart | Cells at zero | Cells at each positive time | Lower stretch | Signed margin
---|---:|---:|---:|---:
Shoulder | 1164 | 1506 | .21005 | .0002635
Disk | 764 | 987 | .82208 | .00272

At zero the R3163 signed tests with $g_B$ replacing the base Gram use multipliers $2500000,3000000$ for the plus and minus signs on the shoulder, $8000000$ on the disk. This proves
$$
 -400<10^9(g_S/g_B-1)<1000/3
$$
directionwise. Take $c=-100/3$, $M=1100/3$.

**Differences from the B movie.** For $S_e-Y_R(e)$, first omit only the R3127 Schur field and use the R3110 difference test including the negative rational interior of 13 wherever needed. At the two pressures use the R3018 third-level clock convention on the positive side, and at the left pressure keep R3070's last field. After summing signed spatial controls on each common radial interval use sums of absolute power and angular coefficients per component and combine components in quadrature. Bound the added Schur field separately by the same method.

Field | Chart | Position | Radial derivative | Regular angular derivative
---|---|---:|---:|---:
Before Schur | Shoulder | 31.85 | 117.44 | 713.62
Before Schur | Disk | 2.44 | 12.20 | 3.43
Schur | Shoulder | .226 | 1.17 | 6.97
Schur | Disk | .00033 | .049 | .262

Numbers are in millionths. At zero the two position increments are below $.138,.015$ in the same units. Adding R2742 gives positional departure from R2151 below $.000414$ and differential changes below $.00845,.00832$ in chart order. By R2159 and the normal comparison of R2694 both static normal changes are below $.038$. As
$$
 .11476-.000414-(1.987947+2\cdot.3308).038>0,
$$
these are embeddings, and the focal tests suffice up to $.3308$. Thus the six positions have reach at least $1/3.02378$. R3006 gives the same bound on $Y_R$ by its constituent focal tests. At zero the diameter changes by less than $.00000031$ from that of R3006.

**Size of the joins.** Take the same $Y_*$ as in R3275. At zero and at the left pressure, right pressure and middle clock in that order, test the difference $D_e$ before Schur against $g_B$ on the shoulder. Use R3010 for $g_B-M_0 dD_e^TdD_e\succ0$ on the joint grid. The passing multipliers in millions are $150000,300,25,15$, respectively. The Schur addition costs below $.000032$ on $g_B$-unit directions by the table and the lower stretch $.22477$. Replacing $Y_R$ by $Y_*$ costs below $.000008$ by R3179. On the disk use the raw bounds and the lower stretch $.85$. Thus the change $S_e-Y_*(e)$ costs below $.0005$ in first derivative on these unit vectors and below $34\cdot10^{-6}$ in position.

At $5/8,2/3$ use instead the first three shoulder charges for $D_e$, bounded in millionths by $(16.94,85.51,508.77)$ at both. Thus the position change costs less than $18\cdot10^{-6}$ and the first derivative costs less than $.00234$, since
$$
 \frac{\sqrt{85.51^2+508.77^2}}{.22477}+32+8<2339 .
$$
These bounds include room for an extra $10^{-9}$ in both norms.

**The two wider derivative bounds in the signed-distance join.** Retain the speed and reach hypotheses of R3215. With $|B-A|\le18\cdot10^{-6}$ and $|d(B-A)v|\le.00234$ in that lemma, the same construction works with reach above $1/3.023804$ and price change below $270w$ ppb from the straight chord, $w=s(1-s)$.

Indeed the normals at corresponding points differ by less than $.002346$, using $.00234/(.99999-.00234)$. In the ball of radius $12\cdot10^{-9}$ at $C=C_s(p)$ the two signed distance gradients differ by less than $.002401$ by the two segment estimates with Hessian bound $3.025$. Hence $|\nabla H|>.9999992$ for their weighted average. With the same smooth $N$ the scalar derivative along its ray exceeds $.999998$, and
$$
 |H(C)|\le w\big(.002346(18\cdot10^{-6})+1.513(18\cdot10^{-6})^2\big).
$$
This gives $|h|<4.3\cdot10^{-8}w$ for the interior weights. The R3215 vectors satisfy $|b-c|<1.31\cdot10^{-7}w$, $|\nu\cdot b|<.000116w$ and $|N(C)-\nu|<3.4\cdot10^{-8}$. For the middle estimate use the cancellation there with $.002346(.00234)+2(3.025)(18\cdot10^{-6})1.00001$, adding the two changes from $h$. The distance of the resulting derivative from the orthogonal projection of $b$ is below $3.5\cdot10^{-8}(.000116)w$. Thus the squared-length cost in ppb is at most
$$
 10^9\big(2.001(1.31\cdot10^{-7}+3.5\cdot10^{-8}(.000116))+.000117^2/4\big)w<270w .
$$
The projection normals in R3215 differ by less than $.003$, still giving injectivity. The global two-point inequality there now uses signed distances smaller than $19\cdot10^{-6}$ and the new lower gradient bound, giving the stated reach.

**Insertion into one whole motion.** Write $S_e$ for the six positions just tested, including $e=0$. Use the full R3179 movie $Y_*$. In the $g_B$ unit directions write
$$
 10^9(g_S-g_B)\in[c-M,c+M],\qquad
 Q\ge10^9\|d(S_e-Y_*(t))\|_{g_B}^2
$$
on the active support of each center. Here $g_S$ is the induced metric of $S_0$, inequalities are evaluated on unit vectors, and $Q$ is chosen uniformly. Take $Q=5476$, valid by the two derivative bounds including the live allowance. Set
$$
 s=\max\left(0,1-10^6|t-e|-10^9\|Y_*(t)-Y_*(e)\|_{C^1}\right),
$$
where the norm is the maximum of the uniform position and $g_B$-derivative norms. These continuous supports are disjoint. In each active one apply R3215 with the extension just proved to $A=Y_*(t)$ and $B=S_e$ at weight $s$ using $g_B$. The speed hypotheses follow from the two metric bounds. The support adds at most $10^{-9}$ to each difference estimate at its center. Set $w=s(1-s)$ and take the actual position
$$
 F(t)=\frac{P_s}{\sqrt{1-10^{-9}((1-s)c+w Q/2)}}.
$$
Off the supports use the same formula with $s=0$ and $P_0=Y_*(t)$. At every center $F(e)=S_e$. In the distance construction of R3215 the nearest-point equations depend continuously on both inputs and so do the signed distances with their first two derivatives on the smaller common tube. This follows from the normal equation with invertible tangent Jacobian and the formula for the Hessian via the shape operator. Thus the motion is continuous in spatial $C^2$. The scale is greater than $.9999994$, so reach is above $.3307$ throughout. All positive centers remain below $.01$ ppb on their own neighborhoods by continuity and the strict margin at the center.

For the price write $\delta=10^9(g_S-g_B)$ on a $g_B$-unit test vector and $q=10^9|d(B-A)v|^2$. The linear chord loses $wq$ ppb relative to the linearly interpolated metrics. Comparing the squared differential of $P_s$ with
$$
 (1+10^{-9}\delta)\left(1-10^{-9}((1-s)c+wQ/2)\right)
$$
therefore costs, in ppb, at most
$$
 (1-s)(1.348765+M)+.01001s+(270+Q/2)w+.0011 .
$$
Here the last allowance covers the product involving $\delta$ and R3215 contributes $270w$. The denominator on division exceeds $.9999978$. In particular, for $A_0=1.348765+M$ and $B_0=270+Q/2$ a whole-time upper bound in ppb is
$$
 A_0+\frac{(B_0+.01001-A_0)_+^2}{4B_0}+.005 .
$$

For the stated $c,M,Q$ the last bound is below $950$ ppb. At time zero the initial change is below $.000000153$. At time one only the small dilation remains. After a translation putting a marked point at the origin, it changes positions by less than $10^{-7}$ by the R3006 size bound. Both displacement tests therefore retain the stated lower bounds. The diameter estimate follows from the initial change alone.

**Keeping a whole closed accurate interval.** Retain the joins just built outside the closed interval from the stored $31/48$ to $.650625$. Use the actual R3267 position throughout that interval. At its ends the two constructions agree exactly as maps of the material sphere, by the R3163 endpoint convention. Hence the joined motion remains continuous in spatial $C^2$ with exactly the same initial surface, metric and displacement bounds. On this replacement interval it has reach above $.3307$ and error below $.009999$ ppb. The strict bound $.01$ ppb therefore holds on a relatively open neighborhood of that closed interval as well as on neighborhoods of the other three prescribed positive times.

[Difference fields](https://github.com/Rogerhu12/math-research-public/actions/runs/49048019779), [their derivative prices](https://github.com/Rogerhu12/math-research-public/actions/runs/49048046671), [curvatures, Schur fields and reference comparison](https://github.com/Rogerhu12/math-research-public/actions/runs/49061655235) and [source for the last](https://github.com/Rogerhu12/math-research-public/commit/7cc080c74ccdf162a881dfdef0a104d2b2546d07). SHA-256 by group and by time $0,.6378843750000001,.650625,31/48,5/8,2/3$, shoulder before disk at each time except for the middle group which uses only the shoulder at the first four times

```
240848d1c139bc51657832271bae4d7a5f8fa905c7927cd54b1aa5be60fd25a3
55c40f6c6135cacd587ab3fcd355aeca141a106ca4118439a3e1658ebed7c8ac
900bd1ac10e95882cbd9ff19e44b3b3af25382a34f41f9cc524014df8bad56af
84c9b1cb33cdcf744b9c663e0ac108fb268f09669d8a938c92cfc7a85dd86dbe
26222ad0d9521a8aa5c126e53c2abd055e33a2b4d7de2f2d2bfdfede25986d8e
ad3c186126e6d9002bb4a8cff200e2c80ecb97649310f02e26d303b6520f510a
d44583978ec55a4af5f2080d21580bbb7dd964e94cf999772c910993d865120b
010e79194d69a248420d1a25564fe0e381aa7891ec3265bd2d9ea183faf13b11
15220dbc64cfa83fb862394c5d0804ec6544da072c15e8be7f3193d753abac3c
e16521b03aaba4b6f18dc867528f7479e98ba4d8979af78ebefc2def77064a61
44d077e14327756f9f5f41c1fae05efdf936e36fe17102a694f448480d8b4804
630cbedcc08b79817b8b3ede27e3a3314249a29a75b97852ece7484ff0cb70fd
c622b715008f5d426d99a2f2e794a7a78d753a86b533af4716360838972725a2
fb4a27634c1ca8e6bb9c1a2dfe1b333a5d869b21f4ba927fc64c2db985681c8f
755cb7a86e4a94e6717a397b8e8af2eb2d2233138137febf29483fd7b5a4aaa1
9e4d1555d6da62895691387a5adc2f6f3214f2db21fd619703461a2b1e45ff8c
51adafb98bff076ee08b4c0b440ab64b478428079729e738d93ad8e8822a04a5
cdb61ff1f31df733cd8b583b87034f5f69527d40eb0a3a9e5dac3ed8dfb539f7
1012499599b1bc5744e31803f5fe93df48ee84552e3d866486c3eeb9327492a0
04e564917d19271092b4b8b91087a4cb0c6ae9a31a2136e8b8618395d9208d0b
b249a031da0d1b91a535051e6b8b578d1c2784880286f2cf0f5f1f77ac2db6e0
96cc1843e58dc6e61c53ecbea550d484dec244157c83359e5b65eb4affaa533c
bc22ae6c16def8492e126ff08770c35e7f1548cce989fcf99c2dcfb4e9586923
58a2ceaf76775a4a7484313ab4b32886ce79ccb4a9bd5f2c294cd6ed26cc2aa6
d3fb07fa83abb290f93b9f6eae5db0121502c9c321c46f0665e1d750cc84de0a
b9d919f86273737fdb1221b990a0f7d3aa722e7ff0c80bc0379791ae44097b54
1686d76ee108cf2066f6c5471172443fa9622f667bf8d4d686a98541cbe3c0b3
bfa888c9b9b4a801103289028f57454ca138d9e0711d31643d51a218f2e230cf
```
