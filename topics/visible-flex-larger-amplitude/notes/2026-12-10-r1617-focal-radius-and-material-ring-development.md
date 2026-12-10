# The closed broad torus, its two normal endpoints and the transported material rings

[R1617](../results/R1617-the-broad-quarter-screw-torus-has-a-uniform-focal-radius.md) gives the continuous diameter and shape inequalities. The original geometry and marked orbit are from [R1607](../results/R1607-two-macroscopic-quarter-screw-torus-families.md). The parallel opposite-strip obstruction on that original fixed metric is [R1611](../results/R1611-an-initial-material-shortcut-for-the-opposite-ruled-strip.md).

## Reproducing the true shape and diameter

Restore the UTF-8 Python files in each source package's `files` object. The existing packages for the Frenet frame, turning-density profile and directed original material points are in scripts/r1607. The forced-strip quadrature and whole-wall material jets are in scripts/r1611. The scientific runs used Python 3.12 with numpy 2.2.6, scipy 1.15.3, numba 0.61.2 and python-flint 0.8.0. The variational solvers also used the CPU version of jax 0.5.3.

- [Directed diameter](../scripts/r1617/directed-initial-diameter.json), run 48596710308. Execute the sixteen independent words 0 through 15 and then the assembly module with their output files in a directory tree. The integer directional widths, outward radial errors and full S4 orbits give $D_0<2.974994683792$.
- [Initial shape tensor](../scripts/r1617/initial-curvature-tensor-cover.json), run 48597421489. Words 0 through 7 enclose every radial cell on each tested time/quarter-angle rectangle. The two completely certified trees were words 1 and 3. The other initial certified area fractions in word order 0, 2, 4, 5, 6, 7 were $.13232421875,.175048828125,.435791015625,.8184814453125,.5908203125,.564453125$.
- [Outstanding cells](../scripts/r1617/remaining-curvature-cells.json), run 48598681602. Each of those six pending lists was partitioned by its index modulo 6. The 36 original executions consumed the matching initial file. Five additional rectangle trees completed. The six fractions for word 0 left precisely $.00496673583984375$ of that rectangle for the final test.
- [Assembly and final bounds](../scripts/r1617/complete-curvature-certificate-tree.json), run 48600775634. Each of the eight words verified its original file and all applicable descendant archives. The last 924 tests completed word 0. In the complete tree the minimum area and both definitive matrix minors are positive on each accepted material cell. The source uses the initial curvature module directly for all tensor estimates.
- The archival downloads in the last two modules check the actual Actions ZIPs. For a local reconstruction after archival expiry, run the initial eight words, bind the `old` and `extent` inputs in the remaining-cell module to the matching local arrays, and retain its exact `start=old[part::6]` partition. In the assembly module bind `read` to the matching reconstructed initial and descendant NPZ files. The final Actions job-list request supplies administrative identities only. The physical input comparison, dyadic volume identities, matrix tests, subdivision and radial integration are the same in either reconstruction.

## The two endpoint surfaces

For a compact oriented immersed surface $F$, the two inequalities on the shape operator make $(p,t)\mapsto F(p)+tN(p)$ a local diffeomorphism on $|t|\le R$ when $R=.2985$. An outer embedded endpoint with the chosen outward orientation and an inner endpoint of nonnegative winding suffice for globally injective normal coordinates. Indeed, away from both endpoint images the signed number of inverse images of the open normal cylinder is the outer winding minus the inner winding. It is at most one and every preimage contributes positively. An interior double point would give two local inverse branches on an open ball, which contains a point off both endpoint surfaces. Compactness gives nearest points for the middle image, so its reach is then at least $R$. The two endpoint hypotheses still have to be verified for the actual family.

A continuation test removes a dimension from its first-contact problem. If the middle surfaces stay embedded and $I\pm RS$ stay positive, then starting from any embedded endpoint at one time, a first self-contact of that endpoint must be tangential. Distinct transverse patches intersect on both sides of such a time. Compactness and uniform local injectivity keep the two parameters apart at a first contact. Equal endpoint normals at a tangency would give identical middle positions, already excluded by the middle embedding. The remaining possibility is equality of the endpoint positions at opposite normals.

- [Actual endpoint charts](../scripts/r1617/two-real-normal-endpoints.json), run 48594203553. The four original ranges combine to 49 distinct times, 160 angular nodes and 512 meridian nodes. The separately fitted inner chart had sampled support above $.02853$ and angular degree one at every time. The outer chart at $h=0$ had support $-.06480$ and sampled minimum axial distance $.01759$. At $h=1$ both actual sampled charts had degree one, with supports $.04481$ and $.40029$.
- [Opposite-normal endpoint contact](../scripts/r1617/opposite-normal-contact.json), run 48595933420. The independent 65-time, $192\times256$ screen measured the Euclidean six-coordinate distance between $(F\pm RN,.32N)$ and $(F'\pm RN',-.32N')$. On the outer endpoint the smallest local spline-refined value was $.02915623$ at $h=0$, with the two physical endpoints at almost exactly opposite normals. The inner value was $.09063345$ at $h=1$. These finite searches provide candidate worst configurations for a continuous exclusion.
- [Centers shared by whole time bands](../scripts/r1617/time-dependent-normal-centers.json), run 48600134161. Four linear-in-time middle-surface charts with one Fourier harmonic had positive independent sampled minima $.10431,.21729,.21527,.21847$ over their quarter windows. Two inner-endpoint charts had minima $.00680,.01384$. The outer windows gave $.02090$ on $[.125,.375]$ and $-.05985$ on $[.375,1]$ for these particular fitted coefficients.

## Complete fixed-metric and physical reach trials

1. [Co-designed initial surfaces](../scripts/r1617/co-designed-initial-surface.json), run 48589624453. All three physical words used their own complete initial position field to define the reference metric. Independent 21-time comparisons gave peak normalized Gram operator errors $.15659,.18557,.21198$, material/initial-diameter ratios $.20390,.20145,.19849$ and minimum sampled ordered normal radii $.00907,.02821,.19116$.
2. [Physical normal centers and all three entries](../scripts/r1617/normal-centers-and-three-metric-entries.json), run 48591278061. Each word consumed its corresponding previous coefficient archive. The changed word with time window $.9$ attained sampled material ratio $.21608$ and minimum fitted center support $.01495$; the required normal radius times maximum curvature was $1.03284$. Across the three whole material fits the Gram operator errors ranged from $.544$ to $1.492$.
3. [One initial shape in fixed world coordinates](../scripts/r1617/world-frame-initial-position-projection.json), run 48595075513. At a fixed finite displacement $U_h$, the Gram difference is affine in $dX_0$ through $2\operatorname{sym}(dX_0^t dU_h)+dU_h^tdU_h$. The finite family used one global initial field, free common-position projection and refreshed ordered pairs from both signed rolling-ball centers. Its affine midpoint checks were below $4.5\cdot10^{-17}$. Independent 19-time peak operator errors for the three fitted closed surfaces were $.14337,.16986,.18906$. Their material ratios were $.19500,.20088,.19892$.
4. [Geodesic transverse-turn controls](../scripts/r1617/geodesic-turning-and-rear-closure.json) and [even Fourier derivative correction](../scripts/r1617/even-fourier-derivative-correction.json), runs 48598328524 and 48599445987. The first three jobs stopped before any shape fit at the complex Nyquist multiplier in the interpolation matrix. The correction changes its integer-division parentheses. Each completed physical half-meridian advances $X_s=U$ and $U_s=\ell(U\times X_q)/|U\times X_q|$ at the fixed angular control points. A real quintic position correction supplies both rear jets with the required quarter symmetry. The independent 17-time checks on the three fully closed surfaces gave material ratios $.20915,.22102,.20306$, peak full-metric errors $.32233,.27007,.40174$ and curvature maxima between $6.29$ and $6.62$. Their minimum ordered normal radii lay between $.1543$ and $.1611$.
5. [Fixed metric by two ring projections](../scripts/r1617/two-projections-and-transverse-speed.json), run 48599884227. On a closed $q$-ring the transverse velocity $V$ must satisfy $|V|^2=g_{rr}$, $V\cdot X_q=g_{rq}$ and $V\cdot X_{qq}=\partial_qg_{rq}-\partial_rg_{qq}/2$. The last right side equals $X_{0r}\cdot X_{0qq}$ for the fixed initial position. The remaining velocity component comes from a signed square root. Each zero-displacement calibration returned exactly zero velocity correction across the entire original material. In two independent discretizations of the original broad word, the terminal radial march first encountered a negative radicand at $r=.0625$. A third physical input with window $.93$ first did so at $r=.08333$. These values describe the explicit finite developments and their chosen angular modes. The complete common metric remains open.

## Original numerical records

Each record is the complete returned numerical fields for the listed original jobs and the metadata of their original artifact ZIPs. The original files remain identified separately by byte length and SHA-256. The six groups of the second tensor pass partition the full 36-job return.

- Run 48589624453, numerical record `2aaf8360a697d86c2ba390689e4c65bc4ffb150521ef224e3cfcb13f89ddc193`.
  - 16426710230, 549281 bytes, `25432eca9eeba628e36c866a46439a7ac3598d7dfb648b1c9755cb741bc5e85a`
  - 16426187471, 545147 bytes, `fa7f686af753498d433bbae85240c33a2652d41d1cb000201a468a2d2569395c`
  - 16424713311, 547213 bytes, `ce08ceeaa1a105d1af0a5d27cab57015d275f8d5ff0351b4f93a15d9e7c82cb6`

- Run 48591278061, numerical record `3b169c96b0b38a3df8c57a12413d29d88d677dcf64fe5568abdd046acd447ddc`.
  - 16425388438, 308285 bytes, `5b1e6ae76ffa6b277074d758d0319e5110e0f8fa7d92d07d90553c8ddb3e78b2`
  - 16425369495, 308585 bytes, `418d996520206e781ddca8bfa804f2d3fcc4ab4bd879dfa0fe8c941d07e53e47`
  - 16424649494, 309019 bytes, `8086daa451e0470ac335add026c14766ca87c47100a2b7f8e866df24c9fdb226`

- Run 48595075513, numerical record `c73f274bef54affe9f1256a3cd2d9e24ef2eb169493e2a559e3c5a213465ba15`.
  - 16429815521, 435474 bytes, `61f321cc19c7025da25f3bcb9625097c9f7ec7f75623faf006098ca1f3e716eb`
  - 16427877031, 439647 bytes, `8d982a605a8a10630fac189cf2cda61f7c2bc1df675c1feea103a42ccd1d8c55`
  - 16426963343, 421127 bytes, `1df2e45868e3c5a431a82a3e2da457480deac4aad8f74ca154f4c6bd17cc1b86`

- Run 48594203553, numerical record `0ad4b27f37cff1ac5b7591c4bb0790ab30917d7179eaefcf47cc06a605f8086e`.
  - 16428251756, 6919 bytes, `51b668156c76079c1a0628096d3ded6b387509a41ae146763b4c1ffd7c792198`
  - 16427459422, 6953 bytes, `b93eaf086312307c92ea270dfb7d2f3f819d531159dd4929ae1f3665b15d2005`
  - 16427199356, 6960 bytes, `47d956965dced63cc700dcc5539d028bda0ed88cbcf0223025d9499b04805904`
  - 16426919752, 7005 bytes, `94667a80a29673baa88c6699e361cd0877194591e6696fbab0d045d0718102be`

- Run 48595933420, numerical record `2b84ce0a2a205a2a8f8ab373bd0a77dc778e88d98ad539c9950c296220e58de9`.
  - 16429681701, 8801 bytes, `4eaa63aed9c890b297f1ce90c36e5bdf024947362feedcc5154107e95860e5c4`
  - 16428936646, 8718 bytes, `bcbc5a0712f0d850c18dd2a4be5e7006773ca72b0b8b773c13f19c160d461744`
  - 16427993561, 9066 bytes, `d0d01a9d4e4a80748ca4f93e6ef67eb5c5d3ec6321829efdb28c6692180283d1`
  - 16426654962, 8827 bytes, `c170486fa91b21958a6d15ba89cb1b9ab2eb7c5e6e16fc43c69c541978dd780d`

- Run 48596710308, numerical record `6b986c84b398bb664fa61d0d88150cabf65bbadd38ca2ee9e58237a02d32485f`.
  - 16429970829, 448 bytes, `dc007e0609425f8850718e321ec6038727a036219ef4989894dadb62e82e1ff5`
  - 16429892333, 9459 bytes, `144be01e66b6785565049e7afcf4ec3b2b492020a9fc00a3fcaf008855206f7b`
  - 16429842170, 9064 bytes, `c7649360208ac4d7b0a7dd9a2f05d1c73fa7ad217f5ce79ae7d76b88d2b92e38`
  - 16429817325, 9434 bytes, `4fb48e635da05290611526f60c58ce702a0831142d738740ffaec0ed75c71276`
  - 16429722820, 9370 bytes, `0bd9229e1ed50882b54af68bdec5e85412c660e472a2a04cd67e17234f8f33e3`
  - 16429722813, 9426 bytes, `99b05fdfdb3161f7b8969ad6d9045df9d421eb8c1cd18b233df668e4740c2985`
  - 16429702770, 9051 bytes, `7759f5a9191b8feb259741256f692520628f4cd83d8fe7915e7b7ce7c94874da`
  - 16429667567, 9471 bytes, `8c198a7ff6752e757753994f91b7299ac857d916330861086ff3ed15bbe1f89d`
  - 16429518137, 9217 bytes, `3167dab8cff553f58bcd03c53c2c70ccf680e5c8abad65ed8405c9c45846ecae`
  - 16429334920, 9274 bytes, `05c93ae6c9a1161ac0d88dcc282ece083af8a318ccf6faf228087c24861968bd`
  - 16429152235, 9435 bytes, `532cec264f13d367df69576140abd2bdb43b46976184701d1e972bffa44d3f38`
  - 16428997357, 9464 bytes, `7e698a88c33f712e8989dc3510a52e6b7cb7897b18fdafcfc06e2a7597e28630`
  - 16428877627, 9133 bytes, `8cfd13b085be0329e9a0fa0235b737852aa9b4bf80217c2801bb04119276e0d4`
  - 16428767253, 9384 bytes, `c9429f5bf4b7cd9eb0b5a1a9549b9b3816ad19a4bd0cc102eb31a02ae77bb394`
  - 16428638639, 9502 bytes, `912ef5726ae8c85a1eee0584837d11610a17f347b6e7650f96a3c76dcd9c113b`
  - 16428183161, 9284 bytes, `04837383edeaf0abdad1c3610ec6fc7c6f4ac70788e0e62dcbd2372eef756b95`
  - 16428122748, 9114 bytes, `5adfa694da8395736c4f18e65a9075375a38789a7cc1a8a5a52fe569944a4d7a`

- Run 48597421489, numerical record `900f4fb9f5eea4075796e36adb5febf3d59d739468e8032b49c9d98185c95770`.
  - 16430480263, 20342 bytes, `bbef4045218f891ae813eea64454221de36f05c67c62fcb486966644e13b00e4`
  - 16430350005, 10076 bytes, `f2c25d9d6cac8fa62a247544403e743969999e0d2a79aaec31899ad7e0a8c4f3`
  - 16429928491, 19628 bytes, `a9fd78698a836072c4b3bf66ed16f43313d8998ab8781dd3eabeda4c76b5c281`
  - 16429878592, 24175 bytes, `df5925afd361f86ce08e2cca7e4d94450affab00e4f056c70fff2c24a1d66494`
  - 16429623876, 11834 bytes, `e4030c30eab38035fc9d3b48b6323ffdfb389ff6c09c6083d9429b6b8229b7ee`
  - 16429391950, 26084 bytes, `f4a15d28da21836af0af3c20124a4e62c9bd35308c700dc04cd54dd7c12ed610`
  - 16429282399, 31519 bytes, `b1226ec52097c936aa9627958ea3d23212b0b4cd4fce734eada2b227646db079`
  - 16427259407, 20373 bytes, `1a839509a304c120456f8cebe4d8563febcee766bc985cdcb01f4935cf1bdc4f`

- Run 48598681602, original angular-time word 0, numerical record `156fd9a155b51f71424df77e8c7b705617116e842e5e4428e40c0eb87d9f5a18`.
  - 16431255883, 70927 bytes, `087d160a7983623a437cea973a1f50f2cd5240e1d4cfe73b853ed7735cbdff16`
  - 16430606516, 68609 bytes, `61a81794f103b3fc8b000c879ed7ba9204030058c1b4bebe53359ba703bbda5b`
  - 16430601432, 68055 bytes, `328c0042c5aab55226a8d78bb0a9c172f484b71453d8898f8df51ca0d1773dd4`
  - 16429044382, 70216 bytes, `b107506687abbcdded74210fc69ae1d69ec33fba9ce3b66ed97b9a6ddd3a71fa`
  - 16428974329, 71233 bytes, `17a2d4d07fa0e751130803afc13d12f70dd59e399684675fc5275a8a85500587`
  - 16428014692, 69455 bytes, `ab021a8d3f0a19b4d258a2faeec362dc0b8217c5fe947064b5e8b9291c95da1e`

- Run 48598681602, original angular-time word 2, numerical record `4348bd80bd02d53a8c0caedbeb2aaa9e5397e6c6c75ad9cab1559e72c0f5864d`.
  - 16430525854, 21533 bytes, `cc5dffeb15a93bba15f8fc32c7835a49b752f7bfef081c292dd79b7ab7a0d9f5`
  - 16430511369, 21353 bytes, `ed0d9e1cc899267aca200f2eedabe8c6df64935535a5176f0e01ec710f154a83`
  - 16430360625, 21662 bytes, `2f915c62fbe3673560f0c82f76cde8695037424acbd96e79a4227246d4e9ff57`
  - 16430156105, 22041 bytes, `717316f7917f5a3f5c5e820d42f22836513222358e093bb1fb2fa5a982a19bf9`
  - 16430071726, 21252 bytes, `26acac272167d7294fca8df86d7909a11d1202c96584930116eefd05fab6572f`
  - 16428963620, 21710 bytes, `b42ffa488951bed57b826b366b6c45e7a1b3e8f0576c1ca54a4c9c2de6b81e3e`

- Run 48598681602, original angular-time word 4, numerical record `c25745f2c280b393deb843864194d376bb694042e8d3b8b44e7f8d7633f3741f`.
  - 16431070987, 14524 bytes, `073b2fa10778be7dd2e427d07387eb5cc40a8bcd15b3ce64ee1fd4084b09800e`
  - 16430835936, 14456 bytes, `700a681eeca708a19d93438ec4a9fcff9f9f8c57dbf549b1077bb0d84e84f759`
  - 16430290958, 14418 bytes, `ed30b8ed16a64fcce18155a6363f6cc9e949b551f3877d6bd98b84794cd97838`
  - 16429679940, 14430 bytes, `8d318e96155a209da8e88ab46ac8e520aa592a5eef9cad45cf5e11c0f05783b8`
  - 16429292963, 14495 bytes, `a99e2549eb5171e5e534d805349fe4ac92f8445ed8da85335b48b46d6fe2e62a`
  - 16428374031, 14472 bytes, `857f15498211ea63597a1cc38bb16d95f57a7474b23fab9716702f054df13359`

- Run 48598681602, original angular-time word 5, numerical record `d246c9caeaa99cb16f209a4de961c34d68a3d1cdbbc3a3a78ffb8483a8b28824`.
  - 16431335364, 6679 bytes, `6d05f517bac6245b5520a286552092eedc5c0bc8eece3f0b58994a1e15e908d1`
  - 16431255148, 6726 bytes, `096ca75087873c358e3a29acd4c20433707e823abe0d112e2c62915675908809`
  - 16429829939, 6706 bytes, `1f877b8cfa72c35940f2b49cd238a8b010bcf8d9afe97bf91c0927098b96abfd`
  - 16429392743, 6663 bytes, `d89817250f5f0a541591e2e40c5a1983af01c41b4e8fabe38e23d6ed92b83099`
  - 16429173318, 6700 bytes, `f76c17d5e9ece2c812d7758c989503113a8405595b583110c88acccea20efc03`
  - 16428049165, 6672 bytes, `92dee0ea25c65e7d67b6257e959f6c9c9d594d6b013b5c42b564fdfb00999b06`

- Run 48598681602, original angular-time word 6, numerical record `8da13bfce9520af143f61460d77f3dac742075cd76c951d3e9dc1c0d5183f201`.
  - 16430950202, 21325 bytes, `17fb7dbd8007432d1f67eb1bddea882ca473c479ae56e1d6f8326f49e07019e6`
  - 16430896015, 21505 bytes, `1c5f5364e03758d18d57d9869142d7fd482566ec31b647a5e4535ce852b8a22f`
  - 16430791269, 21369 bytes, `90215c4fd90d37e91a6ca4c1d9bd66dc5f6298a47034c99f9f986e0497288d8c`
  - 16430087895, 20821 bytes, `012c5794f0daceabeaf580c8534de9f2c91dae1050dc34a4dca5c673b2d9c228`
  - 16428963715, 20941 bytes, `2dc08aacd2c4dd8514bef3c652b6fa1e38af9639ba902a0f0b96963ad2308799`
  - 16428498901, 21150 bytes, `043867c5440c2575f89a6fd01d5d6b7f7ad02282c6b816d2013bc6780cf35ee3`

- Run 48598681602, original angular-time word 7, numerical record `06fb5024d4f330e7ee0c701284d20f3c24bb670c45f993e5911e17a519a28eb5`.
  - 16430976188, 17393 bytes, `f35f82d991a4bf35fe5fe22aabb4a0fc056c2ea54ea221185d055ab0e02ef15a`
  - 16430955200, 18126 bytes, `4497843c1eb478158291eeb98d1d354a0134d297af2bfe0f52970ac846e83d9d`
  - 16430176022, 18633 bytes, `d7b025fc4c4ca3292d3a0b91c46768707719aee177398463378472648431a8b1`
  - 16430056937, 17875 bytes, `57bb429f2cd374859436fc2539a6081bbafd3b2029a7672db6aca2a93785c9ec`
  - 16430031746, 17721 bytes, `6879af2720a9665f02f5542d7c792452c85684b7e1d3b66112ee320284577e9b`
  - 16428923871, 18320 bytes, `e59b1cc3537a839ef00386320c46ef0ebb562fd2a38fbb9e5249f543960f3a3f`

- Run 48600775634, numerical record `cff82935ee60fb965c6b8a687115e739b8d96e838dfbce39441ec36119a05347`.
  - 16432190439, 1260 bytes, `3df47a77e8e1aeed94c81aa3909cd63aff61f82281f4c60c761abe69a0c8d819`
  - 16431707109, 1261 bytes, `348e8018ccc5a35f1a1d777f38f28abe8cd3aa458182c033568ec12bd020f113`
  - 16431707103, 1261 bytes, `a29d29897e036584590f56f8ac89161bfe2f7b525361fc578721befbb25eba31`
  - 16431567406, 1259 bytes, `b60e9d39a66ae85228b6f23097913103419187f67f2218cb3cb47de0e858ff03`
  - 16431507399, 1136 bytes, `dd07f19be8541c2382d1331f54a9b2b070e929b3871cf8810776c05f5ed06304`
  - 16431367521, 1134 bytes, `f1915389873f8f011f7cab72d8020ae449b0e31e3cf81de283a87a0ba302da45`
  - 16430917111, 1257 bytes, `da4b09213aac0a23d68ffbaf8698f54e431e0ad5d6513f7d2c3f774cfe39a2ab`
  - 16430043428, 18055 bytes, `21be71989f1c11fc05ea1c5b82129ee9fab29d934b018011067db0e29c5846fd`

- Run 48598328524, numerical record `a685c01312850117a1fd9f5788d4933bd4ecdd3d650bb0df13aa7a83738869ea`.
  - 16430350584, 160 bytes, `b1c54936469eaf6ae562a7a5aa7449b57a9afc49e7c08435d0034b23d40f9be8`
  - 16428819006, 160 bytes, `b1c54936469eaf6ae562a7a5aa7449b57a9afc49e7c08435d0034b23d40f9be8`
  - 16428373764, 160 bytes, `c97dc055b47d71ef3136ca1eecb0df95ae50795e851e16417fc6b40d0088d6f4`

- Run 48599445987, numerical record `f100c52de1aa1c85cbccbbe0cdcec3d49197b01f9b000c9a047b9d636048b724`.
  - 16430660888, 273109 bytes, `90ea45cec742c94491a765b2961398c6ec4521fc7d8cc5ac4a86b4222cf35a49`
  - 16430156674, 273647 bytes, `cd98e9ce0d990746ce4a9b75bbc3e53370b01968a9ab421ec99bd244097eb881`
  - 16430002440, 267171 bytes, `e7fe9e050214105440077f108934a642b9acca8e9fef7ea4b462713a2d32c870`

- Run 48599884227, numerical record `e5161089326e067031b1491ce7e74d6492147476020ef611d8a9d13aa6cae96f`.
  - 16431696023, 754032 bytes, `572fb465f8fd087f8919b512a2041f4690e4601f197773cac22c74d481c2a00b`
  - 16430666174, 424674 bytes, `d41db9dbad7070cfa20b1bf38f5c53df70176dca0dd9be5570368efdc162fef9`
  - 16429119687, 343508 bytes, `115a7e863c543664f873bfb26ebde3cc078ee8492eb9f96b226b19c149d67fc5`

- Run 48600134161, numerical record `6fd402a433c432f630923e0dd8f6adf9e50f747c9335df0877f40ede4bf5d231`.
  - 16431676497, 2841 bytes, `8394b3fd0dfaab3d8595778ace33ba47181b6a5605cacc4475186db1b7c5bb9c`
  - 16431306995, 2641 bytes, `1f0d4658b67601106907308e2ac3d26394f0e3b427dc47572e5f20ab93e2aef2`
  - 16431020960, 2621 bytes, `15c8dbf21f35247a787406aeccd5147652dd8d0df3b0377fd670d2394c533037`
  - 16430821160, 2835 bytes, `816d9a481242a84d4e040a6805f0da76d3d03951f98353ccb2d2101922fe97e8`
  - 16430586864, 2642 bytes, `7039387a5096205327d667ccc0bd7898eafd9c8989c2c2cae7d6daf038476ba5`
  - 16430566947, 2787 bytes, `01cda991699348c63ddaa3a06784d967e0e9a5fad1653ef1c327363fe7460ba2`
  - 16430133765, 2656 bytes, `a4f9cf79cd1ce887a24597b53981b3fa0c5a367db8b153d7ae9d2ab0fdc471b6`
  - 16429219841, 2884 bytes, `0161a55fa87bb326993b30f9c639ead200380560c53eebd879c38171ed8fed9b`
