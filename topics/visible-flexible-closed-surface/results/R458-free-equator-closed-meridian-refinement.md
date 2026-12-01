# R458. Two closed meridian refinements with certified normal tubes

For the original R395 metric, let \(\epsilon\) be the supremum of the absolute generalized Gram eigenvalues over the closed material torus and every phase \(0\le h\le\pi/2\). The closed \(C^2\) family e7c42f satisfies
\[
 \epsilon(\mathrm{e7c42f})\le0.08460
 <0.08464286512186115<\epsilon(\mathrm{06cf}).
\]
The first inequality uses the binary64 proof threshold printed as 0.08460. An outward decimal upper bound is 0.08460000000000001. The earlier four-increment family 6ad9 has \(\epsilon\le0.09135842943457857<0.09474727699646360<\epsilon(\mathrm{5bef})\). The direct comparison of the two fully certified families also holds because \(\epsilon(\mathrm{6ad9})>0.08733332005226046\). Each family has its own embedded normal tube of radius \(0.3833\) at every phase.

| Position | Initial diameter upper bound | Reach / diameter lower bound | Full Euclidean material displacement lower bound | Change of distinguished image chord |
|---|---:|---:|---:|---:|
| 6ad9 | 3.831140546708 | 0.10004 | \(0.19300000000663\) | \(>0.10332251474\) |
| e7c42f | 3.831754215559 | 0.10003251 | \(0.19300000000663\) | \(>0.13905592924\) |

The e7c42f displacement exceeds \(0.05036857D\). The new family has its own true-point metric lower bound above \(0.08410781402047975\). The part-per-million condition remains open for this construction.

## Physical identity and the original metric

The registered retained band has SHA-256
`9ac327348a5202ed7e4d8b4f9da5cd5fdc16b34e10a05f955d6578b3f2ce2b3e`. Its original 216 Hermite pieces meet the canonical native six-chart complement `d15d78277c3980e18f72d28f51fa2220bb3fe9c5b499d6b175a98678ba48dfc2`. The common material diffeomorphism is `f0006a78fe6ce19f148d7635abef44cff50697e294295ed7c1dffc86cd4279f1`. The four base Cartesian increments, in order, are

1. `6de70ee5f0ceebfa209c343b6b94de59555401157f38ad51261e62be81ac99a1`
2. `ee6ddef003cdfcc93b7c2321c8f6061ca1d8d9903a0fea25ec7ef77abb7b4c61`
3. `5bef209f288e9576f61d9226f3be48bc7c73f2607977a532b61fa1a6c3e2d61d`
4. `6ad9a8302adf7febeca65e12626153ab18bfef1868e36ec6c8c5903db7060d62`

The field 6ad9 uses those four increments. The fifth group for e7c42f is `e7c42f27594cbe0fc8d1beafb577294f9b66c03ff2e12ae2d9c9ad9a4ff97ce7`. Its predecessor fifth group `06cfaff2b4b9ab92cc126ab493b2e04b14272cc6d4162ac81976be8a8b243e78` is replaced in full. Its two earlier revisions b921 and 06cf separately violate the required curvature–diameter product. Their spectral comparisons are valid on the same fixed metric. Both complete families stated here have been checked separately. [Earlier true curvature obstructions and spectral comparisons](../notes/2026-12-01-3f95-rim-meridian-repair-and-fifth-global-descent.md)

The 945 fifth-group coefficients use 28 cubic meridian spans and frequencies through 11. At the inner equator the coefficients occur in reflected pairs with opposite parity for the even and odd angular modes. The paired basis extends across the equator with the required two-jet. At the outer join all five displacements have vanishing two-jet. The retained cut, orientation factors and coincident Cartesian two-jet are checked against its Hermite coefficients. The material map fixes the equatorial chord labels. All increments are evaluated on the native body before this common coordinate change. Spatial rotation and the four stationary mark heights supply every phase.

## Whole fixed-metric comparison

The material-coordinate evaluator compares both signs of the Gram difference. On each meridian cell it encloses the true arclength and first radial variation and uses the finite angular degree 160 for the signed comparison matrices. A separate Taylor remainder covers the translated target. The four stationary marks and their pullbacks enter the bound on every interval which can meet their support. The true meridian support band lies in \([1.517744568519204,1.523745363496448]\). The chart displacement is bounded by \(0.002572685846081484\). Overlap tests use closed intervals. They charge 10 terminal leaves at the tighter threshold \(0.08424262329138381\). The subdivision pays 16, 122, 41, 321, 742 and 72 leaves, in that order. Their total width is exactly \(W=13273736040497248972947137341947904/2^{112}\). No leaf remains. The retained band has its own bound below \(5.98751\,10^{-7}\).

At chart 5, native radius 0.20469652109548486, angle \(2\pi 4433/16384\) and phase zero, the actual parent Rayleigh vector \((1,-0.375)\) gives the strict lower bound for 06cf. The e7c42f lower bound above uses chart 5, radius 0.5182006543075246, angle \(2\pi 12109/16384\), phase zero and \((1,0.064453125)\). The Gram and second point receipts are `c34f56a3da501ae2a4c361cd83c0b380d39fff73d02b0280dcdef61eb5e88eec` and `9fdf9bf3afa5e66fd44ce0a6055d077bb585572606b3b3fd51f62d41ff05d3ea`. [Complete e7c42f metric proof](../notes/2026-12-01-3f95-e7c42f-sixth-closed-meridian-descent.md) · [6ad9 metric proof](../notes/2026-12-01-3f95-6ad9-third-closed-meridian-strict-decrease.md)

## Normal coordinates and the terminal partitions

Put \(A=69/80\). Each complementary cell encloses the physical first and second derivatives and the four stationary mark contributions. The directed tests give positive definiteness of both \(I/r\pm II\), positive cylindrical radius for \(p_s=p+sn\), and \(C_s=n\cdot(p_s-Ae_\rho(p_s))>0\) throughout \(|s|\le r\). Here \(n\) denotes the outward normal. With \(J=p_xn_y-p_yn_x\), the identity \(C_s'=1-AJ^2/\rho_s^3\) supplies its variation in the normal direction. The initial positive reference ray is excluded on the complement. On the identical retained band, R443 supplies \(C_s>0.04097827\) throughout this radius, positive cylindrical radius, and the unique positively oriented equator over every azimuth. The joined angular projection has degree one. Its local Jacobian is nonzero on every offset; compactness makes each a single graph. The graph distance along any fixed meridian ray has derivative \(1/(n\cdot e_{\rm ray})>0\) in \(s\). The signed offsets are therefore disjoint. The resulting global normal injection proves embeddedness and the stated reach. [Normal-coordinate and interval test derivation](R457-canonical-meridian-ee6d-complete-normal-tube.md)

The e7c42f proof used 4,096 reference panels per meridian regime. Every unpaid angular cell and radial interval was bisected at the next level. Intervals related by the proven angular symmetry cover both half-circles.

| Angular count | Radial rows | Paid cells | Unpaid cells |
|---:|---:|---:|---:|
| 128 | 176 | 3136 | 8128 |
| 256 | 254 | 1354 | 31158 |
| 512 | 502 | 32009 | 92623 |
| 1024 | 990 | 264311 | 106181 |
| 2048 | 1138 | 358595 | 66129 |
| 4096 | 866 | 177025 | 87491 |
| 8192 | 880 | 307675 | 42289 |
| 16384 | 540 | 167687 | 1469 |
| 32768 | 50 | 5876 | 0 |

The terminal complementary mass is \(217476891287506927172765898210474459136/(16384\cdot2^{112})=W\). The four positive lower margins on the paid cells are \(9.89324612\,10^{-8}\) for the curvature test, \(1.45563479\,10^{-7}\) for transversality, \(0.04257328600\) for the radial test and \(0.41064986339\) for the reference ray. The complete receipt is `fd7d36afd785c372515de9cb5b9e9f2614ca0ef0f6148fce3349ad976617736b`.

For 6ad9, the separately identified 8,192-angular partial forest `44675be10b2a7ebec63b96a7bc896b7294718374bd40abc84595ba49385fb0a8` was continued at the same 8,192 reference panels using sparse, merged reference intervals. Its last three angular levels 32,768, 65,536 and 131,072 left 30,513, 250 and zero unpaid cells. The last eight radial rows paid 1,000 cells. Its terminal complementary mass equals \(869907565150027708691063592841897836544/(65536\cdot2^{112})=W\). Its four lower margins exceed \(2.91569623\,10^{-9},7.36304853\,10^{-8},0.04304219,0.41048923\), respectively. The complete 6ad9 receipt is `5bd02f7fb9cf7d68ba7e00d40964216dc1b8c2db0b018c2ad6617d675c942311`. Its Gram receipt is `57c14d5f990ea5e736b4279459bdb706ce64f0cacc62a4abdd22d0f5e1a910b9`.

## Material displacement, image congruence and actual meshes

At the common equator the two lengths of one material chord at the endpoint phases are enclosed in \([2.769623102888856,2.769623102888917]\) and \([3.155623102902196,3.155623102902259]\). Half of their difference bounds the displacement after any Euclidean isometry, including a reflection. The initial diameter bounds use the actual Cartesian position of each family. The four isolated regularity exponents distinguish four image points on the embedded endpoint tori. The lower vertical transversality at these centers for e7c42f is \(0.11713059811\). The positive change of chord 2–3 in the table rules out any endpoint congruence. Its full size and mark receipt is `c213449959b57191d2aeef4bb449149c08707c7d41f890ae46e63f15127e9e21`.

At phases \(0,\pi/4,\pi/2\) each ASCII mesh has 6,120 vertices, 18,360 edges and 12,240 faces. Exact integer tests on its decimal vertices verified a closed consistently oriented manifold, positive facet transversality and one positive regular-ray hit. These give a degree-one embedded mesh with Euler characteristic zero in every case.

| Family | Phase | Bytes | Signed volume | STL SHA-256 |
|---|---:|---:|---:|---|
| 6ad9 | 0 π | 3736856 | 15.721997597 | `9ee9cfc4f7b7dcca6e9c9ecefef3e17e19e5c2f0a5ddb4e6145ce0d3e3a90af5` |
| 6ad9 | 1/4 π | 3733356 | 15.721994220 | `b47123429cfbd7af79a0d913b7a92d46dc06354d244b00241be36f5ada6745a1` |
| 6ad9 | 1/2 π | 3742350 | 15.722045478 | `c98ec280efe85140bbeacc47213201f15b62ff822980aebc3a15e501758175f8` |
| e7c42f | 0 π | 3744458 | 15.716936401 | `a1f892e704fd98c5cd02470c3b892c7f907bf1cf2bee6f9bbc130286c9dda9ec` |
| e7c42f | 1/4 π | 3741778 | 15.716935603 | `91d5f1eb0199b25b8468dad38d274e37b637b8e97a6f5f440fccdef818d40305` |
| e7c42f | 1/2 π | 3750271 | 15.716986063 | `0be2f1c4955f56fdb3a5d59235027fa409948d2dbb32a35ce25097339fe7cf34` |

The integer verification receipts are `7d2f27a78c761e42355c6c2aa1cd184792b1e045e2b6408d64c26147a456d77f` and `9ef8dc607ed6450ed83604c9b865e4d2cb1715ee264946ce66ba75117ecb023a`. The three-frame archives are distributed separately from the repository.

```sh
node scripts/3f95_short_waist_d2_localized_mark_certificate.cjs INPUT e7c-gram.json
node scripts/3f95_short_waist_d2_complete_free_equator_tube.cjs INPUT e7c42f tube e7c-tube.json
node scripts/3f95_short_waist_d2_complete_free_equator_tube.cjs INPUT e7c42f size e7c-size.json
node scripts/3f95_short_waist_d2_streamed_6ad9_tube.cjs INPUT 6ad9-before-streaming.json 6ad9-final.json 18 4
python scripts/3f95_short_waist_d2_later_canonical_meshes.py INPUT meshes-6ad9 6ad9
python scripts/3f95_short_waist_d2_later_canonical_meshes.py INPUT meshes-e7c42f e7c42f
```
