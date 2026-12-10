# Four broad polar annuli with exact regular endpoint data and spatial coframe development

**Status: computed.** Four new physical input words completed their original native budgets. Each word uses the actual two-ended mode-two first field on its own annulus. The complete rotation field preserves each initial Gram matrix at a point before development. The developed position, its actual three Gram entries and the prescribed outer receiver are independently checked. The residuals are above the requested tolerance. These annuli have different metrics from the polynomial disk in [R1558](../results/R1558-two-thick-isometric-spheres-in-different-components.md).

## Physical input

The literal [program](../scripts/r1558/broad_frame.py) is Git `bd419d1a4ad08e0199a4d5bfb2cbf69c5052e3f7`, 9653 B, SHA256 `b69957b01b5b5d8ab2007aa5b06ed9549d5df4a7c1757cf9ea76b9aeba2d4b32`. Native control `.github/workflows/larger-6b811939-broad-frame.yml` at `2f60e135774ec2c21dff5c1f0c215e1c3d38b526` pins NumPy 2.2.6, SciPy 1.15.3 and the full source. Set the input name in `SCIENCE_INPUT`. Each run writes `full-return.json`, including both independent complete coefficient paths, their independent world audits, any failed endpoint checks, and the source SHA256.

For inner radius $u>0$, outer radius 1, $L=1-u$, $x=(r-u)/L$, put $J=r^4\exp(-cx)x(1-x)(1+kx(1-x))$. Define $F$ by $F'-4F/r=J$ and choose at each end $F(r_i)=-3r_i^2J'(r_i)/12$. After the initial value is set, the final one is one linear equation in $k$ because the two endpoint derivatives of $J$ are independent of $k$. In the units of the code,
$$
 k=\frac{(u^2+e^{-c})/(4L^2)-\int_0^1 e^{-cx}x(1-x)\,dx}{\int_0^1 e^{-cx}x^2(1-x)^2\,dx}.
$$
All four evaluated values have $k>0$. Hence $J$ is nonzero in the interior. Set $a'(r)=C\exp\int^r -F''/J$ and normalize its integral to one. At both simple zeros of $J$, the residue of $-F''/J$ equals 2 by the endpoint choices. Thus $a'$ has a positive analytic factor times $(r-u)^2(1-r)^2$, and $a'F''+a''J=0$ on the entire annulus. This analytical construction removes the earlier need to infer a field from a small two-sided shooting discrepancy.

The physical midpoint graph is $X=(r e_r,\sigma F\cos 2q)$ in horizontal–vertical notation. The relief in the table sets $\sigma$ relative to the fixed radial word, using the program's prescribed maximum sample. The exact axial first height is $a$, with its horizontal component specified in the code; $dY=W\times dX$. The separate endpoints $F_\pm=X\pm eY$ have the same metric. At each intermediate phase an actual Cayley rotation independently acts on the complete $F_+$ coframe. The radial component is integrated and the angular derivative of that world is compared to the rotated angular component. The outer rim is prescribed its true axial shift. No scalar Darboux height is imposed. All three local rotation components have spatially variable coefficients respecting the input's reflection symmetry.

The two configurations are $(n_r,n_q,j,k,\text{iterations})=(33,24,4,2,9)$ and $(49,36,7,4,11)$. Each contains the initial endpoint, all seven interior phases $1/8,\ldots,7/8$, and the other known endpoint. Each held grid has $(2n_r+1)\times2n_q$ samples. The exact first-field identity was separately evaluated using the spectral radial factor. Its observed residual was below $1.1\,10^{-11}$ for all words. This is not the accuracy of a developed intermediate movie.

| Word | $(u,c,e,\mathrm{relief})$ | $k$ | Finer endpoint sampled curvature | Max finer intermediate three-Gram error | Finer endpoint position guard |
|---|---|---:|---:|---:|---|
|wide-flat|.29, 0, .475, .035|11.12924|284.79|1.51917|failed, .002068|
|wide-balanced|.29, 4, .475, .075|2.99450|42.6555|.468549|passed|
|wide-inward|.34, 8, .49, .075|32.12086|665.06|.209371|passed|
|wide-tilted|.25, 10, .475, .105|19.03883|247.78|.221089|passed|

The positive and negative coarse endpoint checks failed the .002 position guard for flat, inward and tilted. The flat word also failed it on the finer grid. Its coarse discrepancy was .005033. Every failure and all later phases remain in the original return. For the balanced word, finer intermediate Gram errors were .018951, .058404, .102293, .119694, .164688, .301953 and .468549, with outer rim errors up to .0426. The actual finer endpoint Gram error was about $1.09\,10^{-5}$ on this word. These are finite sampled metrics, not continuous lower bounds against arbitrary rotations. Their high curvatures and nonzero developed residuals supply no complete geometry.

## All original returns

Native run 48485622985 completed all four jobs. Each actually pulled `2f60e135774ec2c21dff5c1f0c215e1c3d38b526` on 2026-12-10 with all three governing README comparisons empty. No scientific evaluation was repeated for this registration.

| Word, job, UTC read | Original JSON bytes and SHA256 | ZIP ID and SHA256 |
|---|---|---|
|flat, 148943642399, 06:13:40|25375, `1306058e5146fe85ec21dc9b875203ffd54c8e2c186b64f887143c32eb10a5c3`|16372666474, `3117fec41bae7e5171d647dca88bd6153ffdb84c2f87cdcebf26a3618b097d0e`|
|balanced, 148943642875, 06:13:36|25254, `d2be625cc893e940e217553eded857dc9a4fc7cf79e1ffca5d54f7c929ecb0df`|16373205298, `85f3e0d8ed9b439357d4fa2f4250361ac5d308b09d9e376fad0fb87bb24236b5`|
|inward, 148943642809, 06:13:38|25186, `c5e9cbb0ef2f910bd9eff69f9bc4585a9b3cdf8db98c5febbf2cfc359cd689a0`|16371208739, `b7dbdd0d4c3528c638f2cbaa4b43ccb38b039ca09fd3155bddc118b04a38511b`|
|tilted, 148943642848, 06:13:37|25144, `cc6383007673f9eb584f9cf48224e50a2208af9992fe13c46d5acfff555c9db5`|16372316490, `3759e50bfebd05a169a893813c552f50a929037d47de8083a7f2f05cdbdd96c4`|

## Separate regular-pole pressure and sign tests

A new physical disk includes the pole, uses $n=2$, and has quadratic exterior onset. Let $x=r^2$, $Q=(1-x)h(x)$ and $J=-2rQ$, where $h$ is positive in Bernstein form with $h(0)=h'(0)=1$. For $P=r^2\sum a_kx^k$, the identity $P'-4P/r=J$ determines $a_k=-Q_k/(k-1)$ for $k\ne1$; choose $a_1$ so $P(1)=-h(1)$. This enforces the true two-endpoint radial condition. The normalized $a'=Cr(1-x)^2\exp S(x)$ uses $S'=(P''-2Q+8xh)/(4x(1-x)h)$, with removable endpoint factors. All evaluations use both exact oriented shape operators $L II_X\pm(e/L)B$, with no presumption of finite continuation.

The [original source](../scripts/r1558/pole_bernstein_signs.py), 6701 B, Git `e791455bdf75106124487c029adc46c72c5c0f50`, SHA256 `5c282b38bb3f741259cc5a4b9936336b4b5d290ddf76c82988e609574f8a50b3`, freezes the three initial coefficient vectors, all geometric criteria and the budget of 140 evaluations per optimizer. The [original workflow](https://github.com/Rogerhu12/math-research-public/blob/7ab0a085638b4fa291a1d6863c4d96c4e2bdcb4f/.github/workflows/larger-6b811939-pole-signs.yml) ran all nine seeds and held each choice fixed from the $65\times13$ train to the $321\times65$ independent audit. Run 48490356674 returned completely. All three actual README pulls were at `d5db3b1b55307cad2ba43d653df81765cfa825e3` on 2026-12-10, with empty differences. Some words reached the evaluation limit; all their returns were retained. These are sampled sign and curvature values, not directed certificates or a whole-world path.

| Input and three evaluations | Held maximum principal curvature in absolute value | Held maximum new positive Gaussian curvature with opposite endpoint signs | Job, UTC read and JSON |
|---|---|---|---|
|degree 5, $e=.54$, 107/111/107|156.9604 / 156.9590 / 156.9605|3.05715 / 3.05712 / 3.05715|148959459447, 06:48:38, 3999 B, `324d0576b572e7a649661fa25912d6ef97dc054896150a6191b795bbaf1d10c2`|
|degree 7, $e=.54$, 140/140/140|9.86423 / 129.7432 / 126.0008|3.89609 / 2.16403 / 3.43228|148959459450, 06:48:39, 4541 B, `22399c49d10c2b7cb65ad3418f28d283d5c7d81a19d0659167f212e2da6b6585`|
|degree 7, $e=.48$, 140/140/140|104.0591 / 100.4787 / 111.1041|2.35149 / 1.45293 / 1.89398|148959459056, 06:48:39, 4547 B, `5089382897aebe63c86b7e8bd3c1bbe87e0b78a0826f3d8667c3066fb3181f3d`|

Original ZIP artifacts in table order are 16374262265 (SHA256 `d986e8f41083de8fea4850572e7b9feb5f6901a81aee3274195321dcf1622b75`), 16373828159 (`e226ff9a39f63cae84f7c99323ac79744cef866b9bc58d9a1076ca68662604d7`), and 16373933199 (`6e2f7e089b7e467112abb018770ceff04ba5c9e17bdca8dfe20c604b8a5d7a2f`). The local Git input branch prepared before this successful main-native run was never pushed. No second scientific execution used it. None of the nine fixed words qualifies for a macroscopic continuation from these screens.
