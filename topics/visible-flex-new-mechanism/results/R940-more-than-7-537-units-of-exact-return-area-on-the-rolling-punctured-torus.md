# More than 7.537 units of exact return area on the rolling punctured torus

**Proved.** In the [exactly isometric punctured torus](./R940-an-exactly-isometric-thick-punctured-torus-with-a-closed-hyperbolic-return.md) one may retain the following seven complete panels of its [constant negative curvature return](./R940-the-exact-hyperbolic-return-continues-through-a-full-width-of-3-10-with-reach-at-least-0-99.md). Their union has area above $7.537$ and contributes more than $.7537$ to the integral of the negative part of Gauss curvature. The old screw is retained with a complete positive-width annular neighborhood. This is one common two-dimensional material metric over the whole motion. Both ordered center inequalities and ordinary surface-normal balls hold at $.87$ for their union, the initial diameter stays below $8.655$, both endpoint material bounds stay above $.30D_0$, and the open screw witness still applies. There is still one free boundary curve.

The material return coordinates are $x\bmod 2\pi$ along the true closed geodesic and signed distance $y$ from it. Positive $y$ starts along $e$ at the crossing. Use the following closed rectangles.

|$90x/\pi$ range|$100y$ range|
|---|---|
|35 to 132|−155 to 0|
|35 to 137|−32 to 0|
|42 to 145|0 to 25|
|45 to 145|0 to 50|
|46 to 67|50 to 72|
|46 to 54|72 to 90|
|141 to 145|50 to 68|

Over the consecutive $100y$ intervals with breakpoints $-155,-32,0,25,50,68,72,90$, the total nonoverlapping angular counts in the table units are $97,102,103,100,25,21,8$. On each interval $[l,h]$ in actual $y$, multiply its count by
$$
        (\pi/90)\int_l^h\cosh(y/\sqrt{10})\,dy .
$$
Summing gives $7.53747$ to five decimal places. The lower bound already follows by using $1+y^2/20+y^4/2400+y^6/720000$ in the integral and $\pi>3.1415926$.

## Mixed test on the reference annulus

Run [the directed comparison](../scripts/r940_seven_angular_sectors_of_the_full_hyperbolic_return_clearing_every_original_screw_foot.js) in Node. It uses the true **old** screw and the limiting rotation surface in the frame of the original crossing. The transfer to the same changed physical object on both sides uses the strict margins below.

Write $E=e$, $O=P-N_*$ and $J=e\times N_*$ in the old notation. Set $H=\cosh(y/\sqrt{10})$, $G=H'$, $P_1=\sqrt{1-G^2}$ and $Z=\int_0^y P_1$. A reference center of sign $\sigma=\pm1$ is
$$
 O+z_\sigma E+r_\sigma(N_*\cos x+J\sin x),
 \qquad z_\sigma=Z-\sigma R G,\qquad r_\sigma=H+\sigma R P_1 .
$$
Both radial coordinates are increasing in $|y|$ and both heights are increasing in $y$. Indeed $r_\sigma'=G(1-\sigma R H''/P_1)$ and $z_\sigma'=P_1-\sigma RH''$, with $P_1>.986$ and $H''<.113$. For each panel take the interval hulls of endpoint enclosures. At positive endpoints the script sums the first seven terms of the even and odd series for $H,G$ respectively with positive remainder at most $10^{-12}$ by the successive ratios. For $0\le y\le1.55$ it uses
$$
                y-.00184 y^3\ \le Z(y)\le\ y-y^3/600 .
$$
In fact $.10y\le G\le .1041y$ by the same series and $1-P_1=G^2/(1+P_1)$. Use oddness for negative arguments.

For an old center $C$ of opposite sign take coordinates $(a,n,j)$ of $C-O$ in $(E,N_*,J)$. Use the anchor-relative screw integrals from the orthogonal circle test. Project the old midpoint values, then add the hull of projected $C'=X'-\sigma RN'$ over that latitude cell times the symmetric half-cell interval. This mean-value form preserves cancellation of the derivatives along each frame direction. Put $p=\sqrt{n^2+j^2}$. The unrestricted minimum squared distance is
$$
                (a-z_\sigma)^2+(p-r_\sigma)^2.
$$
If the direction of $(n,j)$ lies outside the angular interval, the restricted minimum is at an endpoint. For unit endpoint vectors $U,V$ in angular order and $f=(n,j)$, with a sector shorter than a half circle the test is $\det(U,f)<0$ **or** $\det(f,V)<0$. With a sector at least a half circle use both strict inequalities. The script requires directed upper bounds strictly below zero for the indicated signs, retaining the unrestricted bound if uncertain. At the endpoints evaluate the two Cartesian radial differences before squaring. For initial inward diameter use old and new negative centers, unrestricted radial maximum $p+r_-$, and test with $-f$ in place of $f$ for possible endpoint improvement.

The all-pitch integration uses 1152 old latitude cells with 16 integration pieces each. The pitch subdivisions are equal within each row. Both angular and latitude variables range over closed intervals including the edges. Every comparison passed without additional splitting in $y$ or pitch. There were $78\cdot1152\cdot 2\cdot7=1,257,984$ sector comparisons. These are lower bounds for the squared distances.

|Pitch times 1000|Intervals|Old minus, new plus|Old plus, new minus|
|---|---:|---:|---:|
|-245 to 0|8|3.04252|3.15094|
|0 to 300|8|3.07525|3.13805|
|300 to 600|8|3.088|3.09479|
|600 to 900|8|3.10507|3.04936|
|900 to 1100|8|3.18854|3.06974|
|1100 to 1250|8|3.25836|3.08298|
|1250 to 1350|8|3.30544|3.1079|
|1350 to 1420|4|3.27294|3.07162|
|1420 to 1470|8|3.30095|3.13868|
|1470 to 1510|4|3.26688|3.11052|
|1510 to 1540|4|3.26435|3.1256|
|1540 to 1557|2|3.2492|3.1167|

At the initial pitch, 1536 old cells with 16 pieces per cell and all seven panels gave squared inward distances below $46.99810$, hence distances below $6.85552$. Between new inward centers anywhere on the reference annulus one can even use the entire angle circle. The radial coordinates are below $.266$ and the heights have absolute value below $1.692$, so their mutual distances are below $3.43$. These estimates and the initial calculation for the limiting central circle leave the old inward diameter bound $6.914943$ controlling the union in the limit.

## Transfer and extra controls on the actual material

Take the shrinking screw and loop changes of the two cited proofs together. The screw centerline and normals converge uniformly. On the entire fixed annulus the frame and position converge uniformly by the weighted integral estimate of the continuation proof. Thus all the new mixed tests, with their fixed positive margins over $1.74$, hold on the changed objects for all sufficiently small choices. The old-to-central-circle comparisons near the crossing use the separate two-leg estimates of the exact crossing, with no reliance on a positive gap at the intersection. New-to-new comparisons throughout the return use its self bounds at $.99$, which imply strict opposite comparison at $.87$ for distinct feet. For example each smaller ball lies inside the corresponding larger one with only the surface foot in common on their boundaries. Opposite smaller balls touching at one point would require that point to be both feet.

Choose the changes once and fix them. Enlarge the narrow annular neighborhood of the return to include the seven sectors. Compactness extends the mixed strict comparisons there to a sufficient small thickening of the old line and of the retained sectors. At the very bottom one may use the slightly larger continuation interval of the preceding proof. Elsewhere along the narrow core the local chart and compactness argument of the crossing applies unchanged. This gives the same inequalities throughout a smooth domain including the listed closed rectangles. Topologically the sections at fixed $x$ of the retained return with its thin central collar are intervals containing zero. Thicken and smooth the two piecewise bounds as graphs above and below that collar using the available margins, retaining all rectangles. This changes neither the genus nor the number of free boundary components. The compression disk still has interior disjoint from the material by its inward-ball proof. Uniform convergence and thin-strip restriction give the stated initial diameter and material bounds.

There are genuine independent shape choices on the added region. For example take a compact subarc of $46<90x/\pi<66$, $y=0$. Place the six closing controls of the crossing at three distinct circle points away from this arc and the crossing. Add any sufficiently small smooth perturbations to the two input functions $c,b$ on the chosen arc before solving those six closing equations. The same inverse differential and uniform continuation apply. More explicitly, first fix a successful film with strict margins, then take the perturbations uniformly small in $C^4$, continuously in pitch. Continuous dependence on the entire fixed compact annulus follows from the transport estimates. The charts near the old screw intersection agree unchanged by the local uniqueness argument, and the opposite tests elsewhere persist by the same near-diagonal and compactness argument. One may keep both endpoint configurations exactly by using perturbations supported at interior times. The metric remains literally the same. For any prescribed finite number of independent controls, take linearly independent smooth bumps for $c$ on this arc. Their coefficients can be recovered from the actual normal curvature on that material geodesic, since the closing corrections are disjoint. At each time this separates marked surfaces up to rigid motion, including reflections by choosing the normal consistently on the unchanged open screw patch. In particular the area payment is compatible with exact control of real curvature on a positive-width part of a common moving surface. It provides no extension through the whole missing disk.
