# R1350 · Two embedded \(C^2\) caps including the polar point

There are complete Cartesian disk charts from the marked pole to the physical cone radius for two bf5e inputs. Each chart has a continuous relative spectral Gram defect below \(3.16\,10^{-9}\). Each horizontal projection is globally injective. The cap on the local 8fcf input supplies the pole used in the reconstructed f55 boundary experiment. A second cap starts independently from the public R1347 field on a240.

| Input curve | Regular field | Sewn central disk | Annulus with the same initial frame | Whole disk | \(\sup\|DP-I\|\) |
|---|---|---:|---:|---:|---:|
| 8fcf | 5eb3623a | \(2.315041002\,10^{-9}\) | \(1.217359215\,10^{-9}\) | \(2.315041002\,10^{-9}\) | .089373197 |
| a240 | a3fb3ac7 | \(3.158701557\,10^{-9}\) | \(2.104799266\,10^{-9}\) | \(3.158701557\,10^{-9}\) | .090267367 |

The last column concerns the horizontal projection \(P=(X^1,X^2)\) in the original material Cartesian coordinates. The result covers the closed disk through the stored physical radius. R1347 gives the exact relation between this radius and the slightly larger rational end of the last cell. The physical cone and the global shoulder still require matching.

## One polar chart on the closed disk

Set \(a=9/500\), \(h=a/2\). Solve the Darboux equation in material Cartesian coordinates on \(r\le a\) using harmonic boundary data and a regular polynomial correction divisible by \(1-r^2/a^2\). The resulting Dirichlet-to-Neumann function and its derivative enter the innermost block of the same 727-cell two-point system. All 33 even Fourier height components at the inner cut are free. At the outer boundary the mean and the 32 nonconstant height words are prescribed. For the actual Cartesian center \(P_*(x,y)\in\mathbb R^3\), polynomial coefficient matching builds the two horizontal components through degree 21. Forming the three metric components from their first derivatives and summing absolute coefficients bounds their relative Gram error on the entire disk \(r\le a\).

The annular initial position and phase have 1024-node Fourier interpolants. Their real and imaginary coefficient words now define finite trigonometric functions exactly. Use the R1347 connection and exact radial integrations to obtain a single periodic exterior chart. Let \(B_j(\theta)\) be its actual radial jet of order \(j=0,1,2\) at \(a\). In \(a-h<r\le a\) define
\[
 X=P_*+\sum_{j=0}^2 h^j H_j(u)\bigl(B_j-\partial_r^jP_*(a,\theta)\bigr),\qquad
 u=(r-a+h)/h ,
\]
where \(H_0=10u^3-15u^4+6u^5\), \(H_1=-4u^3+7u^4-3u^5\), \(H_2=(u^3-2u^4+u^5)/2\). Set \(X=P_*\) for \(r\le a-h\). The value and first two radial derivatives match at both circles. Differentiating the *same angular functions* gives the tangential and mixed derivatives there. The pole lies inside the Cartesian polynomial region.

## Directed error for this specific seam

Use the submultiplicative Laurent norm \(\sum_k(|\Re c_k|+|\Im c_k|)(129/128)^{|k|}\). The implementation propagates a fixed-point center with 148 fractional bits and an upper bound on the discarded norm. It retains frequencies through 72, encloses all higher input harmonics, and uses a geometric bound for the tails of the exponential, square root, and reciprocal expansions. The derivative bound \(\|f'\|_\infty\le128\|f\|\) follows from \(k\le128(129/128)^k\). This calculation encloses each \(B_j-\partial_r^jP_*\) and its angular derivative before using the displayed Hermite formula. The central-disk column in the table includes this entire correction.

Write \(\tau=z_\theta/r,\ l=\sqrt{1-\tau^2},\ L=rl\), and use \(T,U,A,b,c,\omega\) from the two-dimensional Cartan frame in R1347. Here \(A=-z_r\tau/l\) denotes the horizontal coefficient of \(T\) in \(P_r\). For the finite initial words, bound \(d_0=\|P_\theta-LT\|_\infty\) and \(e_0=\|\phi_\theta-\omega\|_\infty\) at \(a\). They satisfy

| Input | \(d_0\) | \(e_0\) | Uncorrected annular certificate \(S\) |
|---|---:|---:|---:|
| 8fcf | \(9.542074\,10^{-13}\) | \(2.532388\,10^{-14}\) | \(1.058248459\,10^{-9}\) |
| a240 | \(1.358140\,10^{-12}\) | \(2.431107\,10^{-14}\) | \(1.878369480\,10^{-9}\) |

The additional initial data propagate by \(D_r=(bT-AU)\eta\), with \(\|\partial_rP\|\le1.003\). Thus the normalized displacement defect is at most \(x=S/3+d_0/a+1.003e_0\). The old term \(S/3\) is an upper bound because the previous guard returned \(3x_{\rm old}+x_{\rm old}^2\). Using the exact integer upper endpoints in \(3x+x^2\) gives the corrected annular column. All 727 cells have positive signed tangential support, with minimum exceeding .08958007096 and .08521138752, respectively.

## Global injectivity

The connection formula simplifies exactly to \(c=z_r(z_{r\theta}-\tau)/(rbl^3)\). Absolute coefficient bounds for each cell and integration over its full radial interval bound the frame rotation relative to the material angular frame. The upper bounds are .030813709 and .031168318 radians. The graph gradient is below .095 on both annuli, \(b\ge .99\), and \(l^3\ge .98\). These bounds control both Cartesian derivative columns of the projected map. On the central disk the estimate instead uses the exact polynomial coefficients and the bounded seam correction. This gives the last column of the first table.

For two material points \(p,q\), integrate \(DP-I\) along their straight segment in the disk. Hence \(|P(p)-P(q)|\ge(1-\sup\|DP-I\|)|p-q|\). The entire spatial cap is an embedded \(C^2\) graph. This is a statement about this disk chart. A tube for a completed closed surface, a nonconstant movie and its global material displacement still require separate evidence.

## Input and output identities

The public replay uses the R1347 field `96c6468c490334d98d943d89860c7dbe0cdff5036e97b91dee213ec982c1685e` from [run 47575409845](https://github.com/Rogerhu12/math-research-public/actions/runs/47575409845), artifact 15956281584, together with control artifact 15952201452 from run 47566135873. The files `199e704e_regular_polar_cap.py`, `199e704e_regular_rim_words.cjs`, and `199e704e_regular_cap_proof.py` implement the coupled solve, initial Fourier definition and directed disk proof. The workflow `larger-199e704e-regular-polar.yml` also runs the R1347 full annulus guard on the newly computed field.

| Output | Independent 8fcf return | Local replay of the public a240 input |
|---|---|---|
| Regular field | `5eb3623a2a25d926b442c0624062538ac8b1b2353617c31103a9089b5fffb60d` | `a3fb3ac79a2e08324408ff5904f28e5aa5d34a0e69aa4e91ab097db5bc63d950` |
| Cartesian terms | `b1fd465248822ce46b60b1d1441ba4b3575f65681ccfb73dbeac6e93eb2a33a5` | `e2238ce19336165c4a2b4edb4f182d7aa550c344cd098a40ba6725efe0204898` |
| All annular rows | `15c9244c0c50e4a2fff5f86d3c9f4b945913a5defdec70893ea868fa81cf2060` | `c4f4dc7ea195365098767ca9d3477f24a40de1df6a483c058ded61c0e116b284` |
| Direct annular bound | `316bb971e49f322b50fe2b1eed367731bd6e5266b69d00459e6785d9f0834055` | `04b3bfb9ae0e1d7fbb0d101b79aa37323c52865159991b11aa4d802d2290f8b8` |

The public workflow completed the coupled solve and both directed guards in [run 47583648821, job 145873583531](https://github.com/Rogerhu12/math-research-public/actions/runs/47583648821/job/145873583531). Its log reports the same regular field and the same 727-row SHA as the right column above. The public spin SHA is `232302197fcc1db76bfcad54ae1a2931607160819698e0add52557cd1f54d3c6` and its minimum signed tangential support is \(0.0852113875295948\). The workflow passed the full-cap spectral gate \(<10^{-6}\) and the projected-derivative gate \(<1\). Public artifact 15959756718 has ZIP SHA `cbad00d0630f8fdaed6f979192ff4a5e10a26eee0ffa72e756198075076e2105`. The detailed component bounds in the right column use the local replay of those same field words.
