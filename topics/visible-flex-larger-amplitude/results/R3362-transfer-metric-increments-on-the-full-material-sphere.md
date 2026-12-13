# R3362. Transfer the whole moving metric increment between B and W13

On the R2698 material sphere, write $X$ for the original B initial position and $W$ for the added fixed W13 field. Let $g'$ be induced by $X+W$. For a map $Y$ and a field $V$ write
$$
 \Delta(Y,V)=g(Y+V)-g(Y).
$$
There is a single time-dependent material field $V$ with $V(0)=W$, continuous into spatial $C^2$, such that
$$
 10^9\|\Delta(Y_R,V)-\Delta(X,W)\|_{g'}<.591
$$
on the entire closed sphere and the whole time interval. Use $Y_R$ of R2874 with its **unaltered** physical positions and rational denominators. This is a comparison of increments.

In particular the following exterior on $g'$ satisfies
$$
 L=Y_*+V,\qquad 10^9\|g(L)-g'\|_{g'}<2.217
$$
using R3275's $Y_*$ with its eleven replacements, **before** any local position insertions. The transfer also works with other B movies as quantified below. The two-jet enclosure here concerns the displacement. Absolute curvature tests on $L$ and joins to the prescribed maps remain separate.

## Common material field

Use [run 49077256303](https://github.com/Rogerhu12/math-research-public/actions/runs/49077256303), [source](https://github.com/Rogerhu12/math-research-public/commit/3ee86befa4b66aedb53eec9575787fef3d77d3b1), **part 0** with regularization $8\cdot10^{-10}$. The solve uses the same linearized B factor twice at each of 209 times. The first right side uses the B residual, the second includes the polarization against $W$ of the derivative difference from $X$. Apply one further solve to the quadratic residual of each update including the $W$ cross term on the second side. These operations only select coefficients. Use the actual stored dyadics from artifact 16666379906, file `coupled-state.npz` with SHA-256

    8a89e1723a0018f1002cb8080bf5db231602518136b403a57fad679553c40197

The associated fit report has SHA-256

    724510c1d4a41335f660067cf52cf79c5fcfe1cfe75639aaa45a0ae00576b36a

Keep $W$ on the $(46,33,27)$ space. At each of the nine degree-eight cosine extrema on piece $i$, take the coefficient difference of the second and first solved fields at row $8i+j$, $0\le j\le8$, **subtracting exactly before evaluation**. Denote the resulting field in the $(102,69,44)$ space by $D_{ij}$, with grading $.76$ in both spaces as in R3174. Let
$$
 V=W+\sum_{j=0}^8\ell_j(u)D_{ij},
$$
where $\ell_j$ are the degree-eight cardinal polynomials on $(1-\cos(j\pi/8))/2$ in local affine time $u$. The two neighboring pieces use the same row at their common knot, the initial difference is exactly zero and the poles are regular as in R3314. This construction does not add the two solves to different movies for the comparison.

## Uniform displacement and derivative bounds

[Run 49102693593](https://github.com/Rogerhu12/math-research-public/actions/runs/49102693593), [source](https://github.com/Rogerhu12/math-research-public/commit/3583112d570ee6f93f53afc98e471408dbfd5363), MOTION_SUMMARY parts 0 and 1. SHA-256 of the two jet reports

    76e40259fa2f96fc1b00a75e977a2ea09cdbde0e628d42b9ac4a9e65a39405ad
    ed050780ff21929d07a0463af6e3d1d3d6a4bcdf87f28fe9f40f33fb60bddf4a

Chart | Position | Differential | Hessian | Knot differential | Knot Hessian
---|---:|---:|---:|---:|---:
Shoulder | .00000070 | .00000413 | .000154 | .00000253 | .000093
Disk | .00000006 | .000000314 | .0000121 | .000000314 | .0000120

Use R3314's cardinal norm bound $4$ and nodal coefficient bounds $2.745\cdot10^{-8},1.596\cdot10^{-7}$ on the shoulder and $1.10\cdot10^{-8},9.323\cdot10^{-9}$ on the disk for $W,D$ respectively. For the two jets take R3314's absolute component sums after merging knots, cancelling the polar powers and applying the time transform to the nine full fields $W+D_{ij}$. At endpoints use the actual two arrays. The same $10^{-9}$ reserve fits each column since the degree is only eight and the spatial orders are unchanged.

## Subtract before taking the norm

For each initial and moving source use a single material frame on a cell and angle, fixed by the reference $X+W$ as in R3358. For transformed differential matrices $A$ of the background and $B$ of the displacement compute
$$
 A^t B+B^t A+B^t B .
$$
Subtract the same expression at $X,W$ inside the loop. This avoids subtracting two rounded full metrics. Use the exact R2874 cardinal layers and fields in the background, including the rational bridge in pieces 8 and 13. With $d$ of R2618, old bridge degree $h=8$ or $16$, and $b=16$ on the two rational pieces, zero elsewhere, use squared-denominator phase order
$$
 n=\max(d,h)+8+2b .
$$
Indeed the old numerator after the common denominator has degree at most $\max(d,h)+b$ and the displacement numerator degree $8+b$. The two displacement factors alone need at most $16+2b$. Use $\lceil12n/5\rceil$ phase intervals, checking the roots individually with phase error below $10^{-6}$ as in R3358. The factor is bounded by $1.262$.

In space take the merged $1109+731$ cells, 80 radial and 336 angular intervals per quadrant with cleared degrees at most $34,278$ as in R3203. Use the R3358 cell quotient with $H$ the measured maximum of the subtracted matrix norm and $K$ the measured defect of the transformed reference Gram. For $r=1.62$ on the shoulder and first polar cell and $r=1.62\cdot1.266$ elsewhere on the disk, the upper price before conversion to ppb is
$$
 1.262\left(\frac{r(H+10^{-12})+4\cdot10^{-12}}{1-r(K+2\cdot10^{-7})}
 +2.01\cdot10^{-13}\right)+2.01\cdot10^{-13}.
$$
Use the denominator before taking the maximum. The R3203 spatial approximation allowances can be retained since the displacement fields themselves are cell polynomials and the matrix only uses the old background multiplied by the small displacement differential. The time replacement allowance covers both restoring the physical background and the reference as in R3358.

For the reduced arithmetic allowance use the split contractions in the source. The ten displacement rows have individual component masses below $.0000201$ and total absolute time weight below $6.01$. Only 88 angular columns are nonzero. The radial and angular contractions with exports in the R3179 convention cost at most
$$
 (3(10+6+88)+30)6.01(.0000201)2^{-53}<5.1\cdot10^{-18}.
$$
After the common frame allow $2\cdot10^{-16}$ in differential norm. For the old background use the R3358 bounds with clock mass enlarged to 40 (actual combined mass below 29), giving error below $2\cdot10^{-11}$ in the transformed differential. The computed displacement differential has Frobenius norm below $.0005$ at all tests including the reference. The old operator norm is below $1.1$ by the reference defect, the initial comparison below and R3166. Hence in each of the two polarized expressions the two products involving the old differential error cost together less than $2.1\cdot10^{-14}$ and those involving displacement error less than $10^{-15}$. Even a further $10^{-13}$ per expression for short products, sums and two-dimensional spectral norms leaves room in $10^{-12}$. The reference comparison uses the original full arithmetic allowance in $K$.

Pieces | Shoulder ppb | Disk ppb
---|---:|---:
0–12 | .409779 | .056620
13–25 | .590566 | .072322

## Apply to another B motion

If $Y$ has price $M$ in ppb against $g_B$, with differential distance $p$ from $Y_R$ on both regular charts, then
$$
 10^9\|g(Y+V)-g'\|_{g'}
 <1.00004 M+.591+\frac{2\cdot10^9 p\,(.00000413)}{.22476^2}.
$$
Indeed the change in $\Delta$ is exactly the symmetrized cross term between $d(Y-Y_R)$ and $dV$. For metric comparison the initial displacement differential is at most $.00000253$ by the knot table, and the reference stretch is at least $.22476$ by R3314, so $(1+.00000253/.22476)^2<1.00004$. R3275, R3179 and R3310 before insertions allow $M=1.348765$, $p=.00000169$ for $Y_*$. This gives the asserted $2.217$. The ordinary two derivative changes from $Y_R$ are bounded by $.00000582,.004154$. This smallness by itself does not prove the required signed curvature margins.

## Reproduction of the full comparison

[Run 49102898850](https://github.com/Rogerhu12/math-research-public/actions/runs/49102898850), [source](https://github.com/Rogerhu12/math-research-public/commit/350f04cd80ed3e024b5748a16f45ef045492449d). Use the unmodified inputs, SURFACE_SLAB parts 0 and 1 for pieces 13–25, 2 and 3 for 0–12. Each line below is the piece number and the SHA-256 values for shoulder and disk in calculation order.

    25 1c1ca7cbe3fd61851fdb52cecdc00d29ad841efee2c69ddfb84335c2eb7c1b58 b490b5f7378da12d1ea423fe5f7c42c13e71a0747f9db12b5ded638fc18d4a04
    21 82cc6d9d8debc8d9e8f87e692a578dbf011d2cefe1fb0598521ab9698a0402d0 065bd2fc372d0b56971060b6f3e80366dc58110c3957cda742e63eef35343388
    19 d641f79ae6b5020d159a9b872ad0b2eeed63726fcbe704befbe4f3aedb12380d d63fdfde4a759937aa6355f2d435fe4c153cb6e02fe41d17ffaf7c33c1c04525
    22 1dd5235bee7d7443b4a23e1d4c91da4690e7b0ea2d9bc90f9bc4428b08ea2363 524028e51ad42c9e336dc6b70241c279d02e1c10711f257b74a80aa7c1451137
    24 5b4bc47b4fd773e9aae710088333f2313f62f161c20382e2f43e6e881acc1527 38f5deba8a3be6e7f2ef550d7f0886e9bcf4c3b655aed23381c4343d8b2ed78c
    23 84521268172125f457f5a951a3d168620a3e3e02838959df01fcd251669756d4 fa9120e0f239f3e20dc1a0d571f7d3f9bb9740afe68c6fd26635b6eab2d9c619
    20 26ca4483b6d2ef016964a3561e9f7316daedf36514d6d609f9c4a3e5112ad975 c417ad741cfa5af5da278526d380686abe1fb2b30588db8ba70d1f78bc9237af
    18 aec16f80f0fb785c049798c9d45d184904f2761fa22ae4f6e5ce4a6c99ee370c 62026147b9eb93873b44f1299257c86110ce26b132b96aa8cf2f2af09bbece74
    17 260abfae67a624d92febd4ebbc8d3069e76c93df165bd1e958c132504856d43e 66fc0de4c08b62cc4810eb9be1112445042b1c73510231707c02bfd7211dd219
    16 89bb63a1e43c35126d1f430ed81545e2d85cb20597a1f9f962c6deee261509b1 32947e6264dcbfbe46a365b6b523ac9fda39964ee2f6e33f4d023b20b84a88cb
    15 7701ece35d7f6f124b68448d4107312a7a159ead32141e3e8d527dcd1fc30649 ef374509c66b83a9def33abf22942e64cfeda270f55816fd052b42833a174534
    14 b11e4b7c221fd74b9627bfc8a95bbc76e0e9e72218e258893bcbac517fbd3ae8 1a8fe4b29a4e58af269546bd5acf204e70922c46e3596eea7d9b3642562b3437
    13 a40b2688627e8696e172fe13ee673c509f0c51851319f741e0a2d6d52d3ce944 06ce4d31d514c430097dd412b0c829de8c7893b6abc04a27697b7cea9e3ff02f
    8 6b1e13f9f1a47d7623257fc203f52e04f78311278919ab10da036df87bcc664f a43f54dd04ad5eafa09a91bd0dc8a4e1e1eb112bd59b91c86df2a67e7b1ad1be
    10 4ddfed0f784d30511ef73e25fde132229a4d6e73d0f6a685986c956627e12d6c 51d027ef14e97d5dbf2b7087f9789d9c0832a15bb78d164b18be1f040091ce3f
    4 6170b7f29574e1d2cce1a576d3d23ea86f120a630cd239817b58dfb02b76620f 1a2a2ba2710c0427a1a06b1de528412316648229614cc64bfdea66ade6e8bf07
    6 2d4c7b323ac7f873c325a289dc5fb344bb642f11f4fa51fa0fbd04dd94942086 7f24acedf49a72f1bac17e3db5120bc637b2b9c978f26e6fbc9317ed784a68df
    11 57b0e2c7c05848f72c8a19edb1b97cd59dc5846fa57f01a5a8be7e34ad7415b9 5c55d5eb889127ece3d46b5823fcdde75b945058d9dd8ba18cee2640e2fef496
    5 6dbf4870219b806b4c9ce029bee409d8078f7206780ea5a5cb00adf212d90b9b bca0f7b5c171c4772828620a9222e6cd61b6132d7517273b4815cce69ccd6655
    3 110d1aff6dd044241997922233ad960d18d2cab18c34b45a5f8ff82531ed4a02 e5c5180f3ceeb4eca950bd5891784b8f4aec2f49a615e48e59c2bc36fda67701
    7 5fd84d1d8a9c403dcf31855656118ee26cf4c2add054f1aae89fe7cef75890bd cd67d7fb18b6b979c3af418c60e1471ce7c3b1759b37a06d4662d810b66fee25
    2 27632734e3ae5f0d91275ea66a1487e0367d449cc17f64d04fd9006ed501f575 88e9b57ca278405182f4a75ff21b8e21a1c8ec07792629d1f73a21bc2d28c24b
    12 bf9d4ad4f3e135c7f2009540beffb013da5d68ea92fdb3473b2a43b9ce1c4971 bd527006bc1949455b655b604ca980e70e1c07e1228b9892715ce51636c6b6e2
    9 a7dfb622454479de7dcdcdb02ad0d8ef5fc17c09de9c5a5738d597575f569792 c9459737f5c83749f6f99c26b66743ecf184ae711add239cc595dd4ef59e71cc
    0 abcd3056871764e7536ff2db650a7fbc546211c8e7c94d188178a14c41928845 3010ed51fe27c612cbc2fe9478c8f8de7eaf92e5c00aab9ee854eb314827035a
    1 a40a988bfb29a6dbcfb45cb82abf670d67fbfbb5f68ec29913e641a80e76ccff b931f891ebafc8ed8ea36a2815bb5346db3bccef5fc9407a3b848bef608c6c93
