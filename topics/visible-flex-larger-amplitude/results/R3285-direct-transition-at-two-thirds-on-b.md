# R3285. A direct transition at two thirds on B

At $b$ equal to the binary64 rounding of $2/3$, write $X$ for the right endpoint of piece 37 of R3346 and $Z_b$ for the fourth-layer position of R3342. In the same connecting time interval use a single **unscaled chord** $(1-v)X+vZ_b$ at constant speed. The relative Gram error against the B initial form $g$ is below $.039$ ppb over that whole chord, at every point in every direction. The reach exceeds $.3307$. Both positions and the motion outside the connection are unchanged. No claim about the location of the full peak follows.

Use the [R3199 input functions](https://github.com/Rogerhu12/math-research-public/commit/9061cc693391e7b50a0cbc366ed0cdabb436084a) with stage true and late empty. The clocks include zero. The endpoint $X$ is the true R2151 map at kn[38] plus raw_layers at this time plus source()[kn[38]] in the $(434,284,83)$ basis. Indeed the verifier checks the exact clock vector of 16615491506, the vanishing first and last controls on piece 37 and the same third-layer coefficients and knots. Its third-layer row is index 2 of 16609994466. Add **only** the $(1229,768,92)$ row at index 1 in 16664401185 from [R3254](https://github.com/Rogerhu12/math-research-public/actions/runs/49062890636), with its own knots, to obtain $Z_b$. All indices are zero-based and stored entries are exact. ZIP, array file and selected row SHA-256 for each layer

    23ca7fa1bf16451b1a362e33ea5413505c72ee24784a46b1924e7d785a631cad
    561f94faacfc92a1d797dd7abb571fdbf9eff359c39ed3b66a56c0059b60c086
    674570c73c9fdea0222f580479b191bf18c2d26b2acb888c21b8d4b61b0fc197
    cafde0c9d6c544ac8b9c4f71def36910916e107f094e321b3eda8bca84299d78
    f307433c37345ea140c755f2cfd587293363912bcffd8302c6911eb676bf0b5a
    20228420d372ae10897b91c5fc1082b7ac017ff5d0b19256d55e6306702cbd3b

Use R3277's integer checks $g\pm m(g_F-g)$ and $g-m\,d(Z_b-X)^T d(Z_b-X)$ with $m=\lceil10^{12}/h\rceil$. In each pair below the minus test precedes the plus test. The table lists $h$ and the last columns use R3277's two signed curvature checks of the full chord at $3.02378$.

Chart | Cells | $X$ | $Z_b$ | Difference square | Stretch | Signed margin
---|---:|---:|---:|---:|---:|---:
Shoulder | 1234 | 35,39 | 9,9 | 8 | $.21753$ | $.00137585$
Disk | 802 | 28,28 | 8,9 | 8 | $.70740$ | $.36862$

The least Gram margin exceeds $10^{-6}$ after the $2\cdot10^{-5}$ charge. The Gram form of the chord equals the affine interpolation of the forms minus $v(1-v)d(Z_b-X)^Td(Z_b-X)$. Thus its price is below $(1-v).039+v\, .009+.008v(1-v)\le .039$ ppb.

Compared with R2151 at $b$, the position and the two regular differential norms of the changes at $Z_b$ are below $.000102,.000950,.002661$. From $Z_b$ to $X$ they are below $.000000029,.00000196,.00000728$. The R3157 normal distances are below $.005$ throughout by the reference stretches $.22777,.86250$. R2694 support slack exceeds $.11476-.000103-.005(1.987947+2\cdot.3308)>.101$.

[Verification](https://github.com/Rogerhu12/math-research-public/actions/runs/49168102007), report SHA-256 in chart order

    740900823beb84df78b258f0b8c14ef98e2922db3bca236eeecd57c66da99257
    ddd77cc59a43c92fab6f0e651dbf4ffd90a594101b3efb381c7f92ff11dd3c6d
