# R3019. Full metric price of the fourth left update on the unchanged B sphere

With exactly the B material metric, time interval and three endpoint positions of R2959, take the R3083 arc on the left and the R2959 arc on the right. Let $E_3,E_4$ be the true spectral maxima over **all** materials, directions and times in $[5/8,2/3]$ in ppb, at the R2959 and new stages. Then

Background | Previous | New | Strict decrease
---|---:|---:|---:
Octic | $>.55265636$ | <.5424 | >.01025
R2151 rational | $>.54822608$ | <.54684 | >.00138

The entire new interval with true background can replace the old one in R3046, at the same full-motion cost $<36.7$ ppb. The exterior joins use the unchanged two ends, the central images and jets agree at $31/48$, and R3083 and R2987 give reach above $.3307$ on the two closed pieces. The diameter and both displacements are unchanged. The decreases in the table concern the prescribed interval. They do not certify decreases at the worst time of the full extension.

**New upper bound.** Keep the R2863 convention for all dyadic data. Starting from its original seven interior fields on piece 36, use exactly R3083's additive controls, with the stored binary64 scalar, last of five states and $7\times7$ matrix from artifact 16642274738. The proof program checks the state and its held report, SHA-256

```
4620e158cb2ee7cdc9ce545529ce61954a254515be7ef8710bf4298e5d40c280
cb054236566801e80c476fcfb44bfeb827ea33c82d31ae89070d01a45ce5c4c7
```

At $u=(1-\cos\theta)/2$, $\theta=i\pi/128$, $0\le i\le128$, use the signed tests $g_B\pm M(g_u-g_B)$. As in R2863 these rebuild the two Gram matrices with 640-bit balls, integer convolution after polar cancellation and the full radial and angular interpolation charges. They pay $2\cdot10^{-5}$ in the minimum eigenvalue. The $1234$ shoulder and $802$ disk cell tests close at every clock with $M\ge 1880000000$. On each fixed unit tangent the time polynomial has trigonometric degree at most $16$, so the strong Bernstein inequality as in R2863 with distance $\le\pi/256$ gives
$$
 E_{4,\mathrm{left}}<\frac{10^9}{1880000000}\sec(\pi/16)<.5424 .
$$
The R2835 change to the true R2151 background costs less than $.00443028$ ppb on the left. Both results exceed the R2959 right-hand upper bounds $.336050,.341900$.

**Witness on the old physical field.** Take the dyadic local time $u=(.667767)_{64}$, the shoulder coordinate $x=(1.1132618680539121)_{64}-2^{-40}$ and angle $(.8930184407666835)_{64}$. The directed octic spectral prices in ppb lie in
$$
 (.55265636731,.55265636732),\qquad (.50761232202,.50761232203)
$$
respectively. In particular the fourth iterate exceeds $.503182$ even after restoring the true background.
The actual interior weights here are the degree-eight Lagrange cardinals at the exact cosine extrema. With the R2959 last state stored under SHA-256
`fc77023afc0c2f606f56b76ea752788ff03669b931c2ebe811a3dd997d9e9993`,
the same program encloses the two generalized eigenvalues through their trace and determinant with 640-bit balls. It repeats this for the new state at the same material label. The old true-background lower bound follows by subtracting $.00443028$.

[Run 49036927316](https://github.com/Rogerhu12/math-research-public/actions/runs/49036927316) and [source](https://github.com/Rogerhu12/math-research-public/commit/00514cf1d07e03968784f20b309a632200936152). Parts 0 through 7 cover the 129 consecutive clocks, first 17 then 16 at a time. Part 8 is the directed point calculation. SHA-256 of reports in order

```
bf118b38b097656b1cd224b7872df08fefdbb4ac230109547ef9a2f5917d0c41
1f9cf87d6fbd9a1723d703b1f9d853e7b8559a12ccb51c339552ea6dc1104476
2d8402a3133b8ee2806f529843eb7802dda69fee58bc5732ea7330ed7096ada2
456f8dd07ffdfe9b0d19216e2b2b2e505a7fda7f7a94f0cfeb8022b9c8f077f9
560cdacd8334d8999b27f2ca37a77479501040be44a5699fb6dc0b7624a25522
f6ca9ee3a0ade8834a99a67d78cb3f6e2e4d0ead45c855563b60fc59bcdc384d
844aa549796770f1a6d031dd241c8d7252d157157a2db8c01df0cb669bc2a6e9
25acf4ef224000a852d95ff70724e934144311cd410890121c179cc2d9c13a69
4a974ac2d286579a067ea3df1e8f8ed9757c9dda2af069f3e069aa0e79a07d96
```

**A continuous family of strict improvements.** This comparison also holds for arbitrary continuous mixing of the two real motions with strictly positive fourth weight. More precisely let $X_3,X_4$ denote the two paths, using the same background convention. On the prescribed interval take $X=(1-s(t))X_3+s(t)X_4$ with $s$ continuous and $0\le s\le1$. Its true maximum satisfies
$$
 E(X)\le E_3-.000599\min_t s(t).
$$
The entire family has reach above $.3307$ there. The endpoints never change, so in the rational case the same R3046 exterior applies.

For $D=X_4-X_3$ the following bounds on position, tangent and Hessian hold in the regular unscaled frames. The mixed Hessian enters the squared norm twice. On the right $D=0$.

Chart | Position | Tangent | Hessian
---|---:|---:|---:
Shoulder | $5.353\cdot10^{-9}$ | $1.943\cdot10^{-7}$ | $8.076\cdot10^{-5}$
Disk | $5.794\cdot10^{-10}$ | $1.086\cdot10^{-8}$ | $7.925\cdot10^{-5}$

Subtract the two $TZ$ contributions with their common scalar before applying the R2987 transforms. Keep all nine time coefficients and take absolute sums over time degree, local radial power and angular frequency in each Cartesian component. On a positive disk cell form $rf'-f$ and $rf'-m^2 f$ (frequency $m$) before taking absolute values, then use the lower endpoint for both powers in the denominator. Use the R2987 pole cancellations on the first cell. The seven-term cosine contraction pays $2\cdot10^{-14}$ times the absolute product sum plus $10^{-67}$ per entry, covering the checked $2\cdot10^{-15}$ relative plus $10^{-70}$ absolute input exports and the rounded cosine weights. The radial numerator calculation pays the propagated error and $4\cdot10^{-15}$ times the absolute operands at each step. The positive sums have at most $9\cdot6\cdot83$ terms per component. The final $1+2\cdot10^{-10}$ factor and $10^{-14}$ addition cover the remaining arithmetic.

By R2159 and R2506 the B initial singular value exceeds $.22$. Thus $10^9\|dD\|_{g_B}^2<.000781$. The exact convex Gram identity gives a directional price at most
$$
 (1-s)E_3+sE_4+.000781s(1-s).
$$
Using $E_3-E_4>.00138$ proves the claim. R2742's interior allowances persist under the convex combination. To check curvature apply R3046's normal argument to this segment at $k=3.02378$. By R2987 and R3083 the signed margins are nonnegative at weight zero and above $6\cdot10^{-5}$ at weight one, allowing for disk unscaling and background restoration. The segment has singular value above $.20$ and Hessian norm below $400$ by R3083 and the difference bounds. For the table bounds $p,q$ on tangent and Hessian, the deduction from the interpolated signed margin is at most
$$
 s(1-s)\big(kp^2+pq/.20+600(p/.20)^2\big)<10^{-9}
$$
and the parenthesis itself is below $10^{-9}$. This proves the focal test even as $s$ tends to zero.

[Difference run 49058699360](https://github.com/Rogerhu12/math-research-public/actions/runs/49058699360), [source](https://github.com/Rogerhu12/math-research-public/commit/40a6e5cf81db37c909d2112538ed0b5791e7b1da), 1234 shoulder and 812 disk cells. Report SHA-256
`5a50ded1e96f12dc307401eebb57c1d030ae1417aba3d22efaaca954f6cdaa1d`.
