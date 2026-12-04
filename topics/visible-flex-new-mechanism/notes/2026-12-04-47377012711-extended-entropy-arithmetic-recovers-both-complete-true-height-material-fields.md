# Extended entropy arithmetic recovers both complete material fields

Run **47377012711**, job **145194684478**, restored all 31 complete material rows, all 373 saved boundary-angle rows, the calibration and the completed left cut from run 47374356860. It evaluated **75 unfinished rows** and the unfinished right cut. Both complete material fields are now retained. No old anchor root, completed row, physical section or support definition was recomputed.

## What was recovered

| Quantity | First complete field | Second complete field |
| --- | ---: | ---: |
| Radial rows by original angles | $45\times109$ | $61\times167$ |
| Peak absolute principal curvature | 3.946501747 | 3.990176579 |
| Maximum norm from origin | 1.146780401 | 1.147073138 |
| Least metric eigenvalue in the provisional radial reference | .002171149 | .002045872 |
| Relative error against that provisional reference | 32.36027651 | 33.79857834 |
| Relative error against the row's angular-average Gram matrix | 15.96468291 | 18.29608335 |
| Minimum height-angle coordinate Jacobian | .19250877 | .18021165 |
| Minimum old-normal-coordinate Jacobian | $5.66092\cdot10^{-7}$ | $5.50947\cdot10^{-7}$ |

The reconstructed physical cuts lie at inward distances at least .06577294242 and **.15784675906**, beyond the .008 physical collar return on both sides. Therefore the new global material chart actually reaches the unmodified support before it stops using either collar graph. The original open donor bands retain their original material labels. The positive Jacobians in the table are finite complete-layout readings.

The unmodified support remains the same analytic function of the same finite center set. The two collar graphs also retain their prior spatial definitions. Reading the first and second complete fields together with the original core, lower mouth, poles and their reflections gave maximum inward/outward signed ball defects at radius .249 of $(-2.05877\cdot10^{-9},-9.88821\cdot10^{-11})$ and $(-2.05801\cdot10^{-9},-9.88811\cdot10^{-11})$, respectively. These 1232-point and 1616-point tests remain finite necessary checks; they do not certify the entire normal tube.

The recovery report for the left physical collar contains its unused initial sentinels because all its material rows were restored. Its actual earlier readings are in the retained prior run and the independent [two-physical-collar record](2026-12-04-47369990167-both-true-collars-of-the-fixed-smooth-support-are-retained-with-their-actual-boundary-maps.md). Those sentinels must not be presented as new lower bounds.

## Arithmetic and the underlying object

The largest sampled derivative of actual height with respect to the old raw radial variable was **580941.63493**. That scale explains why sub-ulp perturbations of a double-precision normal can become much larger physical-height residuals. The new worker used extended floating arithmetic with machine epsilon $1.92593\cdot10^{-34}$ for the unfinished monotone roots and their analytic support derivatives. The largest final height residual was **$7.98550\cdot10^{-14}$** over 10824 root evaluations; none remained unresolved.

For efficiency each extended evaluation centered the dot products at a retained extremal center and kept every center within a 200-logit band, with a conservative absolute preselection margin. At most 344 centers were needed for any call. The least reported discarded logit gap, after the margin charge, was 200.00001254; the corresponding largest total discarded Gibbs mass bound was $3.40103\cdot10^{-83}$. These are evaluation diagnostics for the same full analytic center sum. They do not redefine the surface by a changing active-center list, and the mass estimate alone is not being asserted as a complete directed two-jet error bound.

The two-jet of the new chart comes from the same solved height root, differentiating its equation twice. This removes the old normal-coordinate parameter spikes from the radial clock without declaring the angular clock to be arclength. The latter distinction matters: the large relative metric errors persist after the height correction.

## One actual periodic action; the metric still fails

The chart now defines the genuine material circle action $u\mapsto u+\tau$ modulo $2\pi$ on the complete annulus, with its two original donor registrations. At a given radial coordinate the angular-average Gram matrix is independent of phase and is a concrete finite candidate for a shared rotational reference. The measured discrepancies **15.96** and **18.30** are far above $10^{-6}$. They are not lower bounds against every possible reference metric or every possible material action, and the two finite averages have not been identified with one continuously certified metric.

The next coordinate work must use the actual angular arclength and a true periodic map, with the hard registrations held. If this object cannot supply the common metric, an actual change of its spatial surface or hard inputs remains necessary. This result supplies two complete reusable spatial fields and removes the unresolved-root interruption; it does not satisfy the task's common-metric criterion.

## Reproduction

- Trigger 9c14ba1fa9df30da3cb0f59c71a76486779824cb.
- Extended kernel 163f0e70a3751f4726a34b475c81c1fb8f9b910e; recovery entry 9a0fe715815091dada802271a9f16c6009c687e7.
- Config 4fc0949b844e0f2a6f540d1ba9a04eb198f36383; workflow 0d31137b9932b5271adb232c42a478197faafad5.
- Source SHA-256 f882a130e32f5ceb57cf6c5c038c08a827a8866ae9c49cf3b209bfad02bb0837.
- Config SHA-256 f896b460eb77d5e8a2984c7be1945a8e61832fade8645f98d832beeb1198fb9b.
- Scientific interval 132471146014 ns; outer interval 133428585920 ns.
- Summary 28947 bytes, SHA-256 85b9e1b9809bd5cd8fee46a6d103b50fe99e625f22f03a2e997059dc8856506c.
- Artifact **15860754590**, **3831080 bytes**, SHA-256 **a095d2f1242bafd80a56a8774cd9d58ed04f06cdafdc4996cf35b3d923cc5b56**.
- [Official run](https://github.com/Rogerhu12/math-research-public/actions/runs/47377012711).
- Earlier 31 rows and all boundary maps remain in artifact 15859253978, with their identities in [the interruption record](2026-12-04-47374356860-thirty-one-complete-material-rows-survive-the-actual-height-inversion.md).

| Complete file | Bytes | SHA-256 |
| --- | ---: | --- |
| extended-height-complete-material-world-0.npz | 729584 | 3e6f22e9e18194fae7280565a116c1eeb08d6d93d9336668d588cf9d1b09852b |
| extended-height-complete-material-world-1.npz | 1494186 | c53b9e9f1012b195de4476999aff55d10c564c56a55c43ac26c2e6398c64fd6d |
| true-height-material-cut-1.npz | 23715 | 69ce75badfbf96e4d9bdff20d576e6c3fa87431dd337cacc13b60f54174b1536 |

The new per-row checkpoints are independently retained:

| New row file | Bytes | SHA-256 |
| --- | ---: | --- |
| extended-height-layout-0-row-14.npz | 16132 | 2ececc14bc95259d56dd80c5f307a2cc027527a34317c74524ae0cc3caeb64b0 |
| extended-height-layout-0-row-15.npz | 16091 | 01f9e5fd30eea9ce26e951c48f9565e7fc1698c3dd877866564ab94495b26e77 |
| extended-height-layout-0-row-16.npz | 16080 | ed07b344ae0fd801742ddb143b395ec381e2fd985e3687f9f97e0095f702935f |
| extended-height-layout-0-row-17.npz | 16064 | 322fc918eb576560196b56397597877f5753030ddae84a27ce5c56dce136ef1e |
| extended-height-layout-0-row-18.npz | 16069 | d89452f8e1bde8b7d306f404aacb0b94f53cde71d7287f1722b8b37dbbab48e7 |
| extended-height-layout-0-row-19.npz | 16083 | 98af1577ac0a8745194545de96c71b6633ebc70794a8bb926d84baad7f9be04e |
| extended-height-layout-0-row-20.npz | 16082 | 535d8f67371efd9e6f1da0c762cb2639194cd13229ec1415b64166d0fd034ffb |
| extended-height-layout-0-row-21.npz | 16165 | ca6865ac958571a43615323c8a117e10840a0949dcf301b89c399f688f2308e1 |
| extended-height-layout-0-row-22.npz | 16310 | 11aa5fd02e39db4bf2d5815112c465ff279d38c7e5d95e5232d0f5c155d5a5b6 |
| extended-height-layout-0-row-23.npz | 16199 | 7c7053120efbb4b284a8ea7ab1ef191196846ce4616b591b221aa923751be584 |
| extended-height-layout-0-row-24.npz | 16138 | f1c28670ac543c4519083c6b5d235dc80b09fe1ab5138dd12e634dd9135f7f44 |
| extended-height-layout-0-row-25.npz | 16092 | 40eaedc24098f111f71292e6d1f48863ea3a4329cb4207b2570e0fca1c56de60 |
| extended-height-layout-0-row-26.npz | 16098 | 202f9605ad3c59bed115418400b6c11458639da82f5963c507995466a7aace57 |
| extended-height-layout-0-row-27.npz | 16031 | 065c6b00a476b2cbac62b5ed30a1f7bddd0baa00868b60aea3bff04290808091 |
| extended-height-layout-0-row-28.npz | 16059 | 71dca0b00e7676e2a5be3fdc2d78c9728523af1ed4a9900b5285b0b382ffc3bc |
| extended-height-layout-0-row-29.npz | 16015 | 291262b83e435ccb74e1c158554d1b69cd3c45bc428f4d9a71992cd02842c2f2 |
| extended-height-layout-0-row-30.npz | 15989 | bd776e5e3bf2e5f02d4e8d51204393a4776a16b5521ca51ecbe03de66386bd29 |
| extended-height-layout-0-row-31.npz | 16004 | 92452acfb44eed47c3c25e496a3fec78f65838988e1fef711b1754afdf4834a6 |
| extended-height-layout-0-row-32.npz | 16044 | a98e96c41f85b4580315d983642d72261d2f769516ec0c7e1b4e4e057558a0ed |
| extended-height-layout-0-row-33.npz | 16092 | 4a5204a41c71661e896527ef1c24b46c4e549485e175798316cda981eebf5681 |
| extended-height-layout-0-row-34.npz | 16126 | 89211ea4b663677b7da18c3e828783e841696ceddd21c745071464d1e679e2d0 |
| extended-height-layout-0-row-35.npz | 16138 | 61eb400999344eaa45cf1d0dd82086897cc336b1293546f1b499173f258214be |
| extended-height-layout-0-row-36.npz | 16204 | 74d55133d06e7bef08d6a6143f85f0dfe41a7817ee1175fe9f8520c7fbea01c7 |
| extended-height-layout-0-row-37.npz | 16276 | 86978c14f004707dc13e5cedd18967ac56fbbe90e466bc266e865925cfaa339b |
| extended-height-layout-0-row-38.npz | 16510 | f013de953a0d78648eeb0a5f38b18726070fdd6d2f0ef27669073c1aece78532 |
| extended-height-layout-0-row-39.npz | 16517 | d3aadefbc1ed70e1dd38cf2983d91bf74246575b5cee052a9e2528bfcd0734b7 |
| extended-height-layout-0-row-40.npz | 16492 | b6b5e3d5b5d26b47366c7446cb634a834f3fce3514ffabe439fc4b09cd318960 |
| extended-height-layout-0-row-41.npz | 16510 | 25ba6f6700b75bc25e490e0d3c3f0f230e0886e4f83160a171d27000f27a06f7 |
| extended-height-layout-0-row-42.npz | 16509 | 503f7e41ee622f991ccc364405651d97a2a51b5498fda484e31f1891a43fa4d6 |
| extended-height-layout-0-row-43.npz | 16497 | cd00c64becfcea13770eb7b0e1a958d607dcb7b70e53ce4db5ebefe4e2035a94 |
| extended-height-layout-0-row-44.npz | 16400 | a54098af1f59027e1198f80fba11b3d98fd8d8416811fc531b192a7bfeac1930 |
| extended-height-layout-1-row-17.npz | 24297 | eb0c866d9ba9c659952186948ce8881fda8485172e09112f8add8b12088bafce |
| extended-height-layout-1-row-18.npz | 24232 | 8b2582405a8789ffd276664e5ffe41bd9606ae3f35c8551b57e5a59ebcfaf34c |
| extended-height-layout-1-row-19.npz | 24219 | 9bf65a3c781e0c53b7f8df4c44e3ef45eb590eff014a513ef833dd2c03b1a21e |
| extended-height-layout-1-row-20.npz | 24208 | fb59f0e2271ca57d13a44fb060fde5724ab6373553fe58725fd46e9bc1bb4642 |
| extended-height-layout-1-row-21.npz | 24198 | c3218cc68b55ee07312bd96c176c9200244d382d01138443730a89859b1da94d |
| extended-height-layout-1-row-22.npz | 24194 | 59f594cb7efe5f0df23ed61c5fe92aa08bbd50235fb1fe2c20fc3edf93cc348e |
| extended-height-layout-1-row-23.npz | 24169 | 3c330ad98c0ed36da8a11263b334d472b0116abc3132e1e4df22dbc8791fc552 |
| extended-height-layout-1-row-24.npz | 24132 | 049ba3de6df02391576d560ba6504c8e77776be4da2c7dd3f1bf920fc0eb8eb8 |
| extended-height-layout-1-row-25.npz | 24187 | 959a6b699c67c9cfce813818caaf7ae55ca869c0c987e24735eaf2259f5ba65d |
| extended-height-layout-1-row-26.npz | 24165 | 5e3e8d8fcd4513adf5e27b6413b14fa88039fdedc05e801e94dbc5083cbdcdc1 |
| extended-height-layout-1-row-27.npz | 24192 | b7d162e77cf4321384d35805e7c1923370cb6a0e061b8db381d0618cccb063ec |
| extended-height-layout-1-row-28.npz | 24218 | 06ddd001ecbf11e47b875b3887399d9945b22390d28efcac3c8f3cefd23063dc |
| extended-height-layout-1-row-29.npz | 24310 | 2a44b5188a19d7ceb0addef3185e67016ecb111ffc13a395a40bd11da0a2ce81 |
| extended-height-layout-1-row-30.npz | 24557 | 4b0ecac3e90b6e73ca623d599b3df3cfd62aa5ddd56ca94963c05be8fbf00e38 |
| extended-height-layout-1-row-31.npz | 24353 | 171d3f8cb19ea23a969ce0c6add07d4c5d719809de2e6a90d58a3848fd47f71e |
| extended-height-layout-1-row-32.npz | 24315 | 8a63ca6986b228c51997119ced1a494040ac4ebc5c79cc75bf64fc1e1e134394 |
| extended-height-layout-1-row-33.npz | 24272 | d183b19b802a38b12463c64a8470125f11db0f1450fba0f3dbfbeb37a55c5eea |
| extended-height-layout-1-row-34.npz | 24222 | adf6df192c30134e0efd18d3711b16ec25cb24aab3f77782d510c2cd688332b6 |
| extended-height-layout-1-row-35.npz | 24183 | 15b7ce5b8e91482e3f970783f1380bedb9b421677e87993c77b838b92c7f3c1c |
| extended-height-layout-1-row-36.npz | 24192 | 8a8a8a523e147346fa45cca8d79a01a29fadf52e872cb3ad01981f84fb3595a2 |
| extended-height-layout-1-row-37.npz | 24121 | b714e4ee9dd1d79e760722a815814b5e8de46ab1f80366264a6778064d095bc2 |
| extended-height-layout-1-row-38.npz | 24123 | 758e7fc36921b80a08d225d2c71cc9b012f0de4f271c3414fbf0e3b7e8e51bab |
| extended-height-layout-1-row-39.npz | 24119 | 5bc7147a51f359c3da2e8a325bc781f8f6a9ea8b1fe1ef8f12a1b7dc4383d24b |
| extended-height-layout-1-row-40.npz | 24081 | a1d0e6dc41dda04b4ff6a4b0090189ac488a3699e353e55cfd7a1d41f07482da |
| extended-height-layout-1-row-41.npz | 24106 | c211246c5b328ddcc932739038280914feff56d32040b14a9c02950434b2fdf3 |
| extended-height-layout-1-row-42.npz | 24029 | d48472cf2a6b44372c93c6873a999daaaa3d7ec91706319eeb275170cda7c1b5 |
| extended-height-layout-1-row-43.npz | 24009 | 15ccbc8ef52628fc4c71bdffadbdef48a04ee20b592b2bd0a1f5c20c266a5a47 |
| extended-height-layout-1-row-44.npz | 24061 | 4fe8e97205f755f79eddb71e9e628acfde26d0fcf391124f784b847aae9155e7 |
| extended-height-layout-1-row-45.npz | 24095 | 4707a189caac2d4de96b80fc099c521959b36984d0eb60fad7dc43403219b230 |
| extended-height-layout-1-row-46.npz | 24151 | 83a9c59eaf2a25f89b7c4fd915989819069aa50f25a84e22be00b03104a1e53f |
| extended-height-layout-1-row-47.npz | 24239 | 75897c1f68b2a0c1888c981e401f0e2a221627c292c5c8c6f45ecd944342c81d |
| extended-height-layout-1-row-48.npz | 24221 | 11a77a4a6ee71dd3b939b2b7456d862c51b88fba8813c00dc46b482f62437902 |
| extended-height-layout-1-row-49.npz | 24257 | 401b3f5d3fd11178b74a9d92ab0e34c50cd466f06f9ea4981768e0289c5261f8 |
| extended-height-layout-1-row-50.npz | 24326 | 5a319f8ca6c25eae95abcb62978d9ac3489bc56673e6cebbb21ca55a538505ca |
| extended-height-layout-1-row-51.npz | 24372 | de6f3231f6780d587f928108c6114b5b8e0f3df1dabb9fc08897f7d7bb00eeed |
| extended-height-layout-1-row-52.npz | 24427 | e6c891216d5b50f011b5daa603ed0e40afc2107166328d20339b9b20ed5ac5ae |
| extended-height-layout-1-row-53.npz | 24539 | cc5ac369e6bdf722af8d73235e1d58457528ffa1f835544dd6ef70789246ec27 |
| extended-height-layout-1-row-54.npz | 24874 | f719da558202dc895d29db857c6d1ee0c97eb7b8d9ce5e85309a78ecd45c81c2 |
| extended-height-layout-1-row-55.npz | 24899 | b420763f07cc6147c6046819bda2406a69301457d0249493a5f9df05f2c1c1d0 |
| extended-height-layout-1-row-56.npz | 24844 | 024cc37914f894dff9ddee9a0b6bf5dcd4a7b333924fce8ab13b8ae4d00711b1 |
| extended-height-layout-1-row-57.npz | 24864 | 02e848a38afdb5459be866471dd184c79b03800bdc0ab3d063d333c25369e3f0 |
| extended-height-layout-1-row-58.npz | 24866 | 4a0700c6df1857df8f01237b6aa19418420561cf9c518201303e863123ab0ec6 |
| extended-height-layout-1-row-59.npz | 24883 | 999980628d1073ccdd54d26802b8a4543bfb07562e39b30c26bc0732c4fccddf |
| extended-height-layout-1-row-60.npz | 24717 | bead59f297b519aae23d5ffe7b37f693263c14734b0c2e10bcabf80a682948b8 |
