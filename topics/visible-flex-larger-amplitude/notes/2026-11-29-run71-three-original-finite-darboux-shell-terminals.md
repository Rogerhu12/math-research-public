# Run 71 completed three finite Darboux shell searches

Public Actions run 46208926705, attempt 1, job 141177988877, ran source `6ac52b2dbf8090320a8f6d86548c44e16a53a578`. Child 3138 exited 0 at 2026-11-29T01:19:13Z. The official job succeeded at 2026-11-29T01:19:21Z. All 18 fresh stages returned complete. The three terminal measurements each reported 69 phases, zero phase exceptions and seven complete PLY meshes. These counts belong entirely to this independent run. The first attempt on the previous source ended after three coarse returns.

The full original R780 input archive had 106371761 bytes and SHA256 `2d55cb1780e49c40b1d51605518f69d3ccd919505d0cc7d50bba3633c22de155` before and after science. Its provider identity was run 46199294994, job 141147650982, artifact 15284672601. The science used NumPy 2.2.6, SciPy 1.15.3 and Python 3.12.14 (main, Aug 13 2026, 02:45:55) [GCC 15.2.0].

| Family | Gram against the actual initial field | Gram against fixed rotational design | Maximum absolute curvature | Ordered inverse normal chord | Maximum six-jet seam jump | Finite cloud Euclidean lower bound from hull volume |
|---|---:|---:|---:|---:|---:|---:|
| mixed-kernels | 0.3124937182342872 | 0.16184624243061718 | 697.6799327174836 | 277.6804411902175 | 4.123669407862674e-12 | 2.03949152082896e-9 |
| cap-weighted | 0.3030372705325152 | 0.1543733226594975 | 603.1777635364351 | 224.37031706962657 | 3.5872125027907505e-12 | 1.5194207702276581e-9 |
| valley-local | 0.843737790602582 | 0.40171275618801117 | 830.0524765561804 | 324.7483429567585 | 4.252426125183236e-12 | 5.991044752585411e-9 |

Each closed mesh had Euler characteristic two, one component, 26,402 vertices, 52,800 triangles, no incidence or orientation exceptions, no zero-area faces and no possible extra contact from this measurement. All three shared finite initial diameter 0.9780902923855334, sampled held lower ratio 0.23988048252707325 and open-grip axial lower ratio 0.20550249968207632. These are finite mesh and cloud measurements. This run supplied no interval enclosure covering the full continuous annulus. The observed metric errors and curvatures already miss the requested tolerances.

## Independent evaluations of the same frozen field

The three radial/angular grids were 244/64, 308/96 and 340/128. Each family retained its original solved height words and radial design throughout. The table gives the discrepancy relative to the finest fixed initial metric on each grid and the maximum absolute Darboux residual. The smooth reconstruction and the rotational design remain distinct measurements.

| Family | Three metric discrepancies | Finest Darboux residual | Original whole refinement SHA256 |
|---|---|---:|---|
| mixed-kernels | 0.307470250, 0.307492992, 0.307515232 | 8.010179943975684 | `cc80cd0400457c3093022772dc8b26779e2845b6a5d4d1d8a894f1ec1e5ba762` |
| cap-weighted | 0.301920395, 0.301961195, 0.301987651 | 6.746245431150944 | `a696519fae728dad1b656f50977ebf8bd4f6033c8fd1202926d8e4bb3ffd3f6e` |
| valley-local | 0.842158508, 0.841992540, 0.841962427 | 13.503796489831954 | `a0fd306f44d972769e39203d56427482d2d84ecb82fd2d7270ed124284a448e9` |

## Whole original identities

The public terminal at `topics/visible-flex-larger-amplitude/notes/run71-darboux-finite-shell-46208926705-1.json` is 47872 bytes, SHA256 `9ff6639a1682aa156b7df012afb9542ccc15c7783dd7b7294a3c15e9604fffbb`, Git `12533798b7e08b59181a264c8260cc60260fd8ba`. Original scientific stdout/stderr was 198119 bytes, SHA256 `e75ee04859b530e16093c4c37e4cf65f74fda9a0b0e6c4a91b88bdf35a168221`. The decoded combined Actions log was 360323 bytes, SHA256 `f0a1d298e5d18ead91c0c3ced1f65bb1fb8513a3f323d925e23ad3d46ebd8e12`. The summary identity is 27195 bytes, SHA256 `f7bd295d52de5b6eba3098beab80e8396211e53a518aa624624a1bf239e3f07d`. The runner inventory covered 275 entries with digest `7e6ae90aa7d46c63972671b04afc0a11f46348064fc0f34564aef1c95ee3b03e`.

### mixed-kernels

Frozen point `7241d37fa7d151e6e9d88ccd8e7d172fcede23c74ac818bf2cc1abdcb6c692f6`. Original geometry index 50587 bytes, SHA256 `59801670dfe7538f30f1cb5ac27e619b653cf7dd272ae53f0371fffb8cbdbf7a`.

| Phase radians | Gzip bytes | Gzip SHA256 | PLY bytes | PLY SHA256 |
|---:|---:|---|---:|---|
| 0 | 592583 | `ac2d204cb1dd75fc4afea5939f16b07c7acfd6d95e193fe076c3aab1c419ca3a` | 1320330 | `57b6888c85f9626180f3325f264908fde8208d78abc0080cc8a8704aebd0965d` |
| 0.5235987755982988 | 687751 | `a6f0ec96cd2325998e7b8e14d89470b884dd025a5d0ccc9e9fc65738d5411fb3` | 1320342 | `a454dcf73f460cc50703c3ea9bc601629108e2dccfe923aa9dfbf770db61a522` |
| 1.0471975511965976 | 687358 | `3f28422a458f600831540dd5cd31d9102ca7f441e10da333015f87bb4115c7bd` | 1320342 | `5bb3c718ed4cd44446d589885101e985b8806ab1e4cdb2c23142af402e86f1c2` |
| 1.5707963267948966 | 610874 | `f7debdc820f3e00b2298d9a972313e73e585164ca2fb06281c5d70e7f496723b` | 1320342 | `8ea5d7e8dd0f60f3ad6721fcbcb85162890c25c9c1683dad85a0b8ab8d11e53a` |
| 2.0943951023931953 | 687350 | `cd0f99983258ef86323ce353cb04eca9764449a732716c889e7b86638377b92c` | 1320342 | `9b2de315c9dc2d639fd649c5337af96836f3415b08f9f1c2190112811bb5f81e` |
| 2.617993877991494 | 687743 | `f22d1f0205a0cb249fcc09f23ce511c6cf04bd257b7c42945acdc1d807531cad` | 1320342 | `40430a3f7d9c5fc85731f2783cde354ec67092a6c6edbd08ab5e02985ecda2d8` |
| 3.141592653589793 | 593976 | `ac009520cdeadd5960357cce0ef97bc45f5242d705b6a27309959b0ab60a4c05` | 1320342 | `6faca8b7bdf1234fa60faa31e17bbfdc5b1c36c7ea2d233640cf9d2c91d6545e` |

### cap-weighted

Frozen point `a7f7f1ee51dff176909a0fa15dffba348c945f04282cbffda12faaa0e720f413`. Original geometry index 50477 bytes, SHA256 `9984fb1e4589747a70a25c0e53f99fc0e15d96616f304c3980a65acef4fa7495`.

| Phase radians | Gzip bytes | Gzip SHA256 | PLY bytes | PLY SHA256 |
|---:|---:|---|---:|---|
| 0 | 592660 | `7cae3eba3811f282e3f729da80263f87d7981bea87da18d6b5eb71bd4cb84edf` | 1320330 | `6b4c7d3f10982f6caa75de767827519e0a6363cc7621e9b40e4eaf13f2d25de1` |
| 0.5235987755982988 | 687932 | `2c01db56c362d5b8240b2fa708cd58986586eef6d2b2d831f7ddf77fb3b73b67` | 1320342 | `e28f2a3219b5324ad591c0e710f3e350a4ddcb6fad8c498dab60131d43355080` |
| 1.0471975511965976 | 687565 | `5c44f8283df2859676a353bee1336f8c8b66dc93d8d69ad0cef6362720f9d798` | 1320342 | `fee35f6b580c467a495f554a65317f00c47a1232b4526de663a6680d0db8fe92` |
| 1.5707963267948966 | 610577 | `dcccbe3ed385cb7134cfc3259beacc626a09045c8cedf5075e31f506e1a1d96f` | 1320342 | `f8f74d553810ef96b54bcdf8fe86675a0f2fcfca5bf8aeb3647d9de52c07cefd` |
| 2.0943951023931953 | 687601 | `5d41353aef1830fa6207ddb4bb923aeaa57189d6e22bd08b07b7f6ef810af102` | 1320342 | `7462922eed67021fe48598fccd99c5bb31c1ec4fd006ffc47776c8b07d947de9` |
| 2.617993877991494 | 688014 | `a91a6209f8c1e23ed93909d1a31b983178c7a1d0df5dffcc6051cdddc0ff730c` | 1320342 | `a8b3ca42ba991a77424507b93e857bfa983b60fbf3e91bb9da881edba3187822` |
| 3.141592653589793 | 593855 | `09d3653f202b12e547646e2a36cbd4c901efe4bbeabeec9ecfcc0aad1c978524` | 1320342 | `1bd8152a34a1ecf7a4ba288ba619c2760956727ba5632512508a6f6284c09560` |

### valley-local

Frozen point `396478b3ff1899bca31c8a57582abf66e5ac273afc4c27a0a210f7845c0d2a10`. Original geometry index 50296 bytes, SHA256 `25430e88a065912c935ee3f6b33ba2bd0f0536115e471b590375212c5c53efa1`.

| Phase radians | Gzip bytes | Gzip SHA256 | PLY bytes | PLY SHA256 |
|---:|---:|---|---:|---|
| 0 | 592803 | `fbd5d415c5137645d8ef6b9ea1bef30241904c2b0263f036cbf55ca76d5c60fc` | 1320330 | `7c16a57a90b2e8c2389e6d5dc57f04053b2138b01ba03c8695b2a8104bf8e4ce` |
| 0.5235987755982988 | 688469 | `a91e0b136fac0bb7d84ed68299d8c2c294b50c58ffb5b7db34fa569b6cc3fc23` | 1320342 | `a2e382289667f62743435caf06672e97a65841ecb425b2312a66fd30e4683e34` |
| 1.0471975511965976 | 688075 | `1af9e3cfee0f81fdba66809bc8af917861dcad9c9e493e1839a9ca18ebfb5b6e` | 1320342 | `68ba3577cc3523a2c89baa28de1deacf2b8a259bd653c21b90b7b64d5b47a796` |
| 1.5707963267948966 | 610955 | `14a8a2952cddc67fd2673e426a963bed533567d097853e15360e29a1f62a6159` | 1320342 | `00313c2bc4f426cbc6b41cacef11bab928c389c79edca86881d1d7b54e7f1031` |
| 2.0943951023931953 | 688055 | `5858dfe050d5f4210c67b98bed10f304df44bf012f7bfe865fd780d10ede258a` | 1320342 | `49f57503c66611554905849175777aafc5465cb23bc68a2b3767c8a0dd38deca` |
| 2.617993877991494 | 688426 | `ef0e46e0432fc56a1c3215ab38a1085e1721eb0bcb973e435adf3c17cf1beb13` | 1320342 | `253da82a6603b47ff62f8b6707e5c4377aa5d14e1cfcbab960019f958bcedfd7` |
| 3.141592653589793 | 594465 | `17fdd9cb2f2ac82c01d1cf0ffdd1b45c8d5266d18fb43236b93c2b4edd6a0151` | 1320342 | `584027b8484b79b6ce35fcde8de3d3deddc6d31112ea37caf77601f292200876` |
