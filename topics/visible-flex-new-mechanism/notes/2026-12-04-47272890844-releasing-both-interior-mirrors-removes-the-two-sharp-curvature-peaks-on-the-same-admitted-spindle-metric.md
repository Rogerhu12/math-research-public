# Releasing both interior mirrors reduces the measured principal curvature on the fixed spindle metric

Run [47272890844](https://github.com/Rogerhu12/math-research-public/actions/runs/47272890844), job 144839533539, completed on `1eb39dd320c59d0cff975e92c19e41fcb23c48e9`. It used the same meridian metric, original angular register, two physical boundary jets and pole placement as run 47270735022. The two interior mirror lines could now change their spatial positions and transverse derivatives. The shoulder and the ruled spindle cap retained their previous definitions. The bridge length was 0.9015276440355579, the receiving radius 0.5455024611671766 and pole height 1.219982696097145.

| Independent full grid | Normalized Gram error | Largest absolute principal curvature | Curvature times the attained pole distance | Inward / outward sampled ball clearance |
| --- | ---: | ---: | ---: | ---: |
| 216 × 172 | 0.479806327 | 7.26213436 | 17.71935650 | -0.07491462 / -0.00368417 |
| 234 × 212 | 0.479937396 | 7.26751901 | 17.73249488 | -0.06493729 / -0.00348081 |

The two grids located the curvature peaks at $(s,u)=(0.209497,5.828256)$ and $(0.205624,3.569099)$. At the two previous failure sites $(0.7134676268657328,0.00883202462990338)$ and $(0.8544353953199282,1.565575088300198)$ the two principal values were respectively $(-0.951235,1.105469)$ and $(-1.494430,-1.406673)$. At these same sites the preceding surface attained absolute curvatures 142.45 and 108.05. The current whole grids both give maxima of approximately 0.452, 0.363 and 0.102 in the normalized $E,F,G$ errors. The current physical curvature exceeds $10/(2H)$ and both signs of the sampled normal ball have witnesses inside. These are floating-point evaluations on the registered finite surface. The curvature of any exact solution for this metric remains open.

The whole map was formed from the two raw physical rim traces, the fitted residual of the paid position and a new reflection-compatible Cartesian correction. In the order $X,X_s,X_u,X_{ss},X_{su},X_{uu}$ the largest changes at the old mirrors were 0.0182769, 0.150363, 0.0291342, 3.81550, 0.189651, 4.38888. The maximum physical seam difference across both ends and grids was $4.00\,10^{-15}$. The selected shape therefore differs from the earlier certified two mirror curves in its interior. The recorded exact-donor comparison on the 512 spindle labels still gives six upper bounds below $1.604\,10^{-9}$. The 32k shoulder retains its earlier numerical accuracy and independent analytic existence statement.

Six new seed profiles had working merits 4.386546, 3.198049, 2.854849, 2.932753, 2.576553, 2.529772. The winning two smoothing parameters were $(0.24,0.088)$. Four new HiGHS programs used 210 Cartesian variables plus the optimization auxiliaries. Each program used both the 77 × 102 working register and the 126 × 124 guard register, each supplying 144 metric, 144 curvature, 136 signed ball and 28 centered ball rows. Four amplitudes of each direction were evaluated on the actual map. The accepted amplitudes were 0.105, 0.105, 0 and 0. This accounted for 16 new trials and two final independent grids. The pole separation was 2.43996539219429. Minimum sampled normalized areas were 0.726110 and 0.726336. The diagnostic three- and five-point Codazzi differences and signed Gauss residuals compare the six actual derivatives to the target intrinsic metric on the specified grids.

The source blobs were `8145991ed1e842e46da97c7fe7648e51ff52f728` and `b7435cff201b6a2a1328c9eb0935fcd7e9ba9462`, config `7b1a84e2352d3e545bdd4bd43b5491aa329bb5ed` and workflow `fcf879e305dbb82106b427eb23d80f1a9d7f1735`. The checked configuration SHA-256 was `dae6d941917a6d11d2603eedb5e8aa46151b54f729c5ee24399e4c1919fad7f4`. The receipt under `RELEASED_MIRROR_RECEIPT` reported 298009272207 ns internal and 298821387180 ns external inclusive. Counts for repeated old LPs, amplitudes and donor solves were zero. The artifact was 15811054363, 8,127,622 bytes, SHA-256 `d567615132ba5c356256fca148f10e40a116faaabd04e2234f0eabc95ee881e7`.

| Archived object | Bytes | SHA-256 |
| --- | ---: | --- |
| last-released-controls.npz | 1229 | `301371dd209b692cd23ff25a36bf452ce119c84f01c538199196b6d3ab09196a` |
| new-released-complete-spindle-0.npz | 3502233 | `92e4e5e4bad21156fb503084533073f06a9f0598cd5ca6174f5a8af445c8d8d6` |
| new-released-complete-spindle-1.npz | 4715560 | `7b839ed8ada89a2c7df0e7bdb8cf29c5b7ddcb93bdd0d2923ebabf88170b3479` |
| summary.json | 105563 | `a928edf2e371d19f99fa2d033475dfdcf5efb87fb09bf03973b66af83dfc78bd` |
