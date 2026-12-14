# R3433. A displacement supported on the shoulder of piece 9

On the R3389 motion, set $u=(t-a)/(b-a)$ between $a=.4166666666666667$ and $b=.5$ in binary64. For the estimate first add
$$
 \beta(u)A,\qquad \beta(u)=3125u(1-u)^4/256
$$
to the shoulder here and leave the rest of the motion unchanged. For the motion multiply the added term by an additional continuous piecewise linear factor equal to zero at distance $\le2^{-36}$ from either endpoint in $u$, and one at distance $\ge2^{-35}$. The scalar factor $\beta$ is in $[0,1]$, attaining its maximum at $1/5$. With the original R2698 metric the true peak on piece 9 falls from above $.87928050386469$ to below $.875010$ ppb. This does not change the central maximum.

[Field](https://github.com/Rogerhu12/math-research-public/actions/runs/49252922977), artifact 16733403896. Apply R3353's exact convention to the original shoulder knots and seventeen harmonics per component, including the waist identities and zero last six rows. In the shoulder coordinate $x$ the Cartesian field obeys $A(-x,\phi)=(A_1,A_2,-A_3)(x,\phi)$. Its angular columns are $\cos((2j+1)\phi),\sin((2j+1)\phi),\cos(2j\phi)$ respectively. The first two components have equal first two controls, and the third uses $c_0=0$, $c_1=c_2 x_1/(x_1+x_2)$, giving zero value and zero second derivative at the waist. For the search, the first two components take even pairs of shifted cubic splines and the third takes odd pairs, with the central cubic multiplied by $x/.10$ on that third component. The parity refers to the third Cartesian component of a displacement. A scalar factor multiplying the normal would instead use even parity. All radial endpoints and midpoints on the retained sample are included. Reconstruct the certificate from the exact array.

**Geometry.** In the piece 9 shoulder report of R3458, job 151074473825, the stretch and signed margin exceed $.20829,2.5153\cdot10^{-6}$. Restoring the rational term gives tangent and Hessian bounds of $41,301$. Report SHA-256

    b429d47ad00ca07d7434a10bf13241a380c04518f8a8ffe021a00d3a882359b6

Summing each local power expansion in absolute value after differentiation as in R3353 gives position, differential and Hessian bounds $2.190\cdot10^{-11},1.667\cdot10^{-10},1.639\cdot10^{-8}$. For $0\le s\le1$, use $s\beta A$. With first and second derivative bounds $d,h$ the normal rotation is at most $4.81d$ by R3157, preserving the R2694 support slack. For $k=3.02378$ the signed test loss is bounded by
$$
 k(82+d)d+301(4.81)d+h<3.1\cdot10^{-7}.
$$
Thus reach stays above $.3307$. The same marks throughout, both endpoint maps, all prescribed maps and their retained neighborhoods, R3082 amplitudes, accurate intervals and spatial $C^2$ continuity persist.

**Price.** [Verification](https://github.com/Rogerhu12/math-research-public/actions/runs/49267778037). Use R3429 with the new column appended. The clock and spatial degrees are unchanged. Keep any R3349 cell below $.76$ ppb after adding $10^9(2.000002+e)e$ with $e=d_j/.22476$ for the differential bound on the containing native knot interval. This gives a direct comparison by Cauchy–Schwarz. On the other cells use R3429 with spatial secant product bounded by
$$
 \sec(34\pi/384)\sec(294\pi/3168)<1.087.
$$
The 29 columns have clock sum below $8.442$, and the native, spectral, correcting and frame bounds are $1.79,.008,.00070,4.67$, with measured reference defect below $.014$ and measured difference below $10^{-8}$. On the three residue classes among the 1125 cells the estimates with R3429's grid and return reserves $.006,.00015$ are below $.877399052,.872540214,.873936261$ ppb. Hence the sharpened R3465 grid reserve $.0038$ applies. In a directly recomputed cell this reduces the price by at least $1.087(.0022)>.00239$ ppb, since the two spatial gains are $1.087(.0022)$ and $1.563(.0022)/.994$ and the denominator and time factor only increase this saving. Keep the direct shortcut below $.76$ when used. The cutoff changes the multiplier by less than $13\cdot2^{-35}$. Since $10^9(2.000002+d/.22476)d/.22476<1.484$, allow another $10^{-7}$ ppb for this change in addition to $10^{-7}$ for final arithmetic. This proves the assertion on the shoulder. Apply R3429 on the disk.

For the interpolated path, polarization gives for the true piece-9 peak
$$
 P_s\le (1-s)P_0+sP_1+10^9 s(1-s)(d/.22476)^2<P_0-s\cdot .00427050
$$
for $0<s\le1$. Use the lower witness of R3429. Combine with R3461 on the other 24 pieces.

**New witness.** [Run 49269230510](https://github.com/Rogerhu12/math-research-public/actions/runs/49269230510) evaluates the true physical positions by R3429 at time $.4319002798265148$, angle $.7189256625890705$, and local coordinate $.5$ on shoulder cell 26 in the R3349 numbering. All three are binary64 inputs with the radial coordinate in $[-1,1]$. Include $\beta A$ exactly, since the extra factor equals one. In R3421 notation the 640-bit balls give
$$
 -.22357193502212720<m<-.22357193502212719,\qquad
 .62097080814106141<r<.62097080814106142.
$$
Hence the new true peak is at least $r-m>.84454274316318$ ppb, without the ranking discount. Its exterior maximum is still on piece 9.

Witness report SHA-256

    afb51eecf8e0671f1de2f87ddde96972b75440c42cd6b75ce1aee11251ebb761

ZIP, array, then verification reports in residue order, SHA-256

    3feb960bf5e7e816de0d7810305ad405b9905061c189f6ad618fc0d253695fe3
    4107b3a4b6e2e245bb87fb7f84d986f2cb5e20cc9cb6f52007076f7734298b67
    53283b1352679dec2d1b396095b8c89dc3381e671c22377c38f8c7da2b0a32c6
    d09ba1688701ddfc7a2bef96b6feaaea3045f69078a034bbcc9c2f2ff29c9815
    cb468718af4eec21616da5558704b333c0347221271d1d1f8d34d30ac7c99c9f
