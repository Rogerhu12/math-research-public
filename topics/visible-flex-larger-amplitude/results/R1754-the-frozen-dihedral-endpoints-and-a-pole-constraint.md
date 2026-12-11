# R1754. Normalized tangent interpolation with both actual dihedral endpoints and a pole identity

All six paths use the true original material sphere and metric of [R1600](R1600-a-thick-dihedral-sphere-with-a-macroscopic-material-relabelling.md). Fix $e=.332$ and use its $B,L,P,Q,r,h,a,b,z,u$. Time $y$ runs from $1$ to $-1$. We prescribe $F_1=X+eY$ and $F_{-1}=X-eY$ on **every** material label. Consequently any continuous solution would pay the exact endpoint displacement $\ge .664$ in the original diameter $<3.28$ and have noncongruent images somewhere. Indeed a path of congruent images at the exact fixed metric would give a continuous intrinsic path after removing poses as in R1613. The original intrinsic isometry group is finite, and the endpoint correspondence is not a single ambient isometry. The endpoints alone have congruent images.

## Fixed speed and a single interpolated film

Write $S=\sin2q$, $C=\cos2q$, $\phi=\pi(1-y)/2$, $w=S\cos\phi-\sigma C\sin\phi$. Use
$$
   W=1.5eaw,\quad Z=-2ebw,\quad
   U_0=(ir-W)/\sqrt{r^2+W^2},\quad V_0=(\sqrt{r^2+W^2}+iZ)/\sqrt{r^2+W^2+Z^2}.
$$
With the horizontal complex representation take the angular derivative
$$
  F_q=(e^{iq}U_0 e^{i\eta}\Re V,\Im V),\qquad
  V=\sqrt{G_*}\,V_0 e^{i\zeta-i\theta},\quad
  \theta=\arg\langle\sqrt{G_*}\,V_0e^{i\zeta}\rangle .
$$
Here $G_*=r^2+e^2(9a^2/4+4b^2)S^2$ and the angular mean uses uniform $q$. Use the zero-mean primitive and vertical center with velocity $Lr^2(1+\mu)$ and height zero at $x=0$. The horizontal angular derivative is antiperiodic over a half-turn, the vertical derivative has zero mean, and $G=G_*$ everywhere that the mean correction is regular. The lower hemisphere uses the equatorial reflection.

All three fields have a factor $(1-y^2)$ and a single Chebyshev expansion through $T$ in $y$. For the radial variable $m=1-\operatorname{sech}(k_0 x)$ use clamped quintics on $N$ equal cells. Take cosine and sine modes $2j$ through $2J$ with the following field factors.

* The heading $\eta$ uses $r^2$.
* The tilt $\zeta$ uses $\tanh^3(d x) r$ for $j=1$ and $\tanh^3(d x) r^2$ for higher $j$.
* The center correction $\mu$ uses no angular modes.

Thus at each temporal endpoint the normalized factors exactly give the true tangent of the desired Cartesian map. At the waist the tilt has zero value and first derivative, the heading is even, and the vertical center is odd. This gives the reflection join. At a pole the longitude correction is $O(r^2)$, and the leading height perturbation is a second angular harmonic times $r^2$ plus a radial quadratic. The metric speed is $r(1+O(r^2))$. All remaining horizontal terms beyond the first-order identity are $O(r^3)$ and the vertical remainder is $o(r^2)$ with the corresponding scaled derivatives, since $1-m$ is a positive power of $r$ times a regular asymptotic factor. The physical charts have genuine spatial $C^2$ poles. These regularity statements for the formulas do not certify global immersion, embedding or reach of a numerical fit.

## A pole obstruction even without a finite angular cutoff

Let $d_\infty=\lim b/r^2>0$ as in [R1609](R1609-exact-angular-metric-and-transverse-energy-on-every-ring-of-a-thick-closed-motion.md). At the north pole the average signed Hessian eigenvalue is a polynomial $H(y)$ from the center. Its trace-free pair in fixed physical horizontal coordinates is, up to a fixed orthogonal coordinate convention,
$$
                 (A(y),B(y))+2ed_\infty(\cos\phi,\sigma\sin\phi)
$$
with $A,B$ polynomials. Indeed in the vertical angular derivative the leading term is $-2ed_\infty r^2 w$ plus the frequency-two tilt coefficients times $r^2$. Both have zero mean at this order. Taking the primitive gives the stated Hessian in the $r\cos q,r\sin q$ chart. The higher angular modes do not enter.

A common full metric would require
$$
          H^2-(A+2ed_\infty\cos\phi)^2-(B+2ed_\infty\sigma\sin\phi)^2
               =(L/B_{\rm ref})^2-4e^2d_\infty^2
$$
where $B_{\rm ref}=.5704$. The functions $e^{ij\phi}$, $-2\le j\le2$, are independent over polynomials in $y$, by complex continuation and successive exponential dominance on an imaginary ray. The order-two coefficient requires $\sigma^2=1$. The first orders then give $A=B=0$ and the constant one forces $H$ to be the original constant. This uses only the finite time dependence of the leading free pole data. Independently [R1750](R1750-the-fourth-transverse-jet-of-the-dihedral-longitude.md) excludes the finite heading corrections at the moving waist for all the six clocks. In applying that result a common metric would force the waist center speed $L$ since the angular tangent has zero transverse derivative there and the endpoint sign is positive.

## Numerical effects in the actual two missing rows

Use [the complete source](../scripts/r1754-frozen-ends-and-normalized-tangents.py) with HIGHER_POWER from zero to five. Both original Cartesian maps and their three metric rows are checked independently at 507 meridian levels through $x=14$ and 96 nodes per half-turn before fitting. At all indices the largest position difference is below $7\cdot10^{-16}$ and the normalized metric error below $1.5\cdot10^{-15}$ in this check.

|index|$\sigma$|$k_0$|$N$|$J$|$T$|focal weight|$d$|
|---:|---:|---:|---:|---:|---:|---:|---:|
|0|0|.56|13|5|6|.0003|.6|
|1|1|.47|14|5|7|.0002|.75|
|2|.29|.51|15|5|7|.002|.8|
|3|-.65|.43|16|6|7|.0008|1.2|
|4|.12|.37|16|6|8|.00007|1.1|
|5|1|.61|15|6|8|.005|.9|

The reference scalar equations use DOP853 through $x=19$ with maximum step $.022$. The normalized errors are $(E-E_*)/E_*$ and $(F-F_*)/\sqrt{E_*G_*}$ with
$$
 E_*=r^2(u^2+L^2r^2)+e^2[(a')^2(1-3S^2/4)+(b')^2 C^2],
 \qquad F_*=-e^2(1.5a'a+2b'b)SC .
$$
Angular primitives and their differentiated versions use periodic Fourier quadrature. The three limited-memory BFGS stages use $350,750,1200$ steps with coefficient costs $10^{-5},3\cdot10^{-7},10^{-8}$, a curvature barrier at $3.03$ with factors $.1,1,1$, and determinant, mean-modulus and velocity penalties. The first order and second order spatial derivatives come from differentiating the fields, including the mean phase. The training grid has $2T+5$ times, 56 levels as specified in the source and $8J+8$ nodes per half-turn.

Use two independent grids, respectively $2(T+2)+1$ and $4(T+2)+1$ time samples, 245 and 361 levels through $x=12$, 68 and 112 angular nodes per half-turn. The table gives the coarse larger metric error in the two free entries separately and then all fine-grid quantities. The curvature column is the maximum absolute principal curvature. The determinant ratio uses the true initial determinant. The support column tests the minimum of $W(F)\cdot n-.329W(n)\cdot n$ with $W=\operatorname{diag}(1,1,.12)$ after cumulative Simpson integration of the center, and size is twice the largest norm over the entire film. The mean is divided by $r$. The location refers to the worst of the three Gram entries.

|row|coarse $E$|coarse $F$|$E$|$F$|$G$|curvature|min det ratio|support|size|min mean|$y$|$x$|$q$|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|0|0.009093243834522532|0.01133444475655741|0.009128262391388772|0.01135441078071506|1.92355261074147e-15|3.1339142883954976|0.9908717376083277|0.13286925558915183|3.223950377448984|0.999999943260162|0.3125|2.1333333333333333|2.6927937030769655|
|1|0.009290760355002193|0.010914938757637486|0.009283394495275004|0.011204534394583349|1.865240840774484e-15|3.197379471869306|0.9907166001120429|0.13260520544219634|3.224777619366778|0.9999620924220942|-0.38888888888888895|2.1333333333333333|1.121997376282069|
|2|0.00967442880937811|0.01115414230332478|0.009673302500845542|0.011487307239756939|2.1660219217633503e-15|3.0443707616890476|0.9903266939985306|0.1325951731949873|3.224908627812063|0.9999575127306374|0.38888888888888884|2.1333333333333333|0.4487989505128276|
|3|0.008418899458197607|0.010509002987540303|0.008426983365402941|0.010809934556322405|1.9779562899910636e-15|3.0757665960533442|0.9915730127944512|0.13256487639458162|3.224962075098651|0.9999401151350876|-0.38888888888888895|2.1333333333333333|1.9915453429006724|
|4|0.008077352049434234|0.009380531906154666|0.008352113329037417|0.009649314751409352|1.8940989949706338e-15|3.1185155450491346|0.9920961198862865|0.1327364253881469|3.224296928132581|0.9999799595956634|0.3500000000000001|2.0666666666666664|2.8049934407051724|
|5|0.008887593584188364|0.011171695237835578|0.008923283177207952|0.011223508244242932|1.939752321540845e-15|3.1516913891269254|0.991092415309496|0.1327323169486142|3.224138173646905|0.999978215116837|-0.29999999999999993|2.1333333333333333|1.1780972450961724|

The second table compares both actual endpoint errors to the middle of the physical film. At the two ends the waist half-chord pairs are $(1.332,.668)$ and $(.668,1.332)$ within rounding.

|row|both ends max|mid radius 0|mid radius $\pi/2$|mid $E$|mid $F$|mid $G$|mid curvature|
|---:|---:|---:|---:|---:|---:|---:|---:|
|0|1.2903267798674045e-15|0.9589125825546528|0.9589035291570865|0.004608768692908894|0.0038416062422995012|1.4045764500382094e-15|2.5474371612434235|
|1|1.2903267798674045e-15|0.9563793205412782|0.956381699976863|0.00328923509510647|0.0030762864258105033|1.5253155510698965e-15|2.5461964179396945|
|2|1.4870961065859516e-15|0.9567134019421863|0.9567136723650518|0.0035901325400848395|0.0026535022539181516|1.6132891564237569e-15|2.5460738797354345|
|3|1.4870961065859516e-15|0.9588334665354211|0.9588377103760912|0.0027471868482987606|0.002491449983766973|1.6513391975931772e-15|2.549887235617259|
|4|1.4870961065859516e-15|0.9657823446054571|0.965782552878067|0.0033917892200998525|0.0023722348344603406|1.5732947972100081e-15|2.5374751019998385|
|5|1.2903267798674045e-15|0.9615293880424045|0.9615080694010054|0.004020288249808329|0.003721178815168064|1.5229800229864248e-15|2.551520561376334|

All six maxima lie between $x=2.06$ and $2.14$ in the fine-grid locations. The best worst entry is still $.0096493$ to $.0096494$ on row 4. Keeping the exact registered endpoints does not solve the annulus equations. The samples do not certify the full signed tube.

## Reproduction and a discarded angular normalization

[Six actual endpoint jobs](https://github.com/Rogerhu12/math-research-public/actions/runs/48698909974) used Python 3.12, NumPy 2.2.6, SciPy 1.15.3, CPU PyTorch 2.7.1 and single-threaded BLAS and torch. The untracked true-vertical-quadratic.npz contains case, coefficients, knots, stage histories and both time grids with per-time audit, peak locations and waist radii.

|row|job|stage evaluation counts|bytes|SHA-256|
|---:|---:|---:|---:|---|
|0|149693183912|368/781/1248|27507|fdb4da786f92cef10c581d959309fb6176a08dc1353aa2316569364913b9acd1|
|1|149693183782|361/775/1250|32313|766d8d0a95539ca2f8e1367ac5b0e58ca9b7f84b0f3e0c4dcc6b4104b73549d6|
|2|149693183772|364/775/1247|33600|7eb7823f38c1d326803559f496ba64c8551e232c27ced4a9c0ec6a75b9c0c55e|
|3|149693183744|369/783/1250|40216|286e9e20f7e59e51aa0c56cdd70264dc0d08c3dc04dd80603046664ecbdff062|
|4|149693183495|363/775/1240|44841|cb4e807c8ea06decaec4abce66da251433e9852f010ee8d41545675510518e15|
|5|149693183799|362/778/1240|43032|fe59d601e42b5acbdc87fb04e9e22f4550f203db8c57410031d13d60497c919a|

The [earlier six jobs](https://github.com/Rogerhu12/math-research-public/actions/runs/48698493654) used an erroneous angular input. In the squared angular speed the coefficient of $b^2$ was one instead of four. Since the vertical shape is $b\cos 2q$, its derivative contributes $4b^2\sin^2 2q$. The uncorrected primitive is therefore different even at the two endpoints, despite the correct waist radii. All six reported endpoint errors near $.01619981$ at the fine grid. Their angular errors are measured against the wrong entry and they provide no valid full-metric test of the original input. No numbers from these solves are used in the analysis above.

To reproduce that discarded source exactly from the linked script, replace the unique 'A*A*2.25+V*V*4' by 'A*A*2.25+V*V', remove the lines starting with the definition of exact_end_check through its top-level call inclusive, and replace 'true-vertical-quadratic.npz' by 'mixed-pole-clock.npz'. All other instructions are identical. The untracked arrays have the same fields.

|row|job|stage evaluation counts|bytes|SHA-256|
|---:|---:|---:|---:|---|
|0|149691787114|370/783/1256|27491|3c603b39619f35692b5624816890e4b76da46a314b8952f2cfbb3b35f3a2bfd1|
|1|149691787112|364/777/1251|32359|dcbe8045e49afc2b0a1fbbe1b3fb8a90952952ad23ef16ec422354b347ea673a|
|2|149691786705|366/775/1238|33623|d2172331f7625342cc5a9f088839e29e3dd22352f288f014d0770bb247c6b3b3|
|3|149691787187|365/787/1247|40292|cf28cfa8b9ea4c92e45b1266742ab58265d87178f2c3f51d73fceb0f99175839|
|4|149691787349|363/774/1236|44885|3ab4c27508afc458522350ab2e88f25b138a81f2dfa1b7f63bdc4afa35c8727d|
|5|149691787157|361/775/1234|43006|118e57c9187bcdb371fe00cf3b59c02dc22a0d99a4cab77ce20275426587ffc9|
