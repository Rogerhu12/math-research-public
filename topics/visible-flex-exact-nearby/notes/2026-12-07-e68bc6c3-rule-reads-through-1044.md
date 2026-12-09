# 实际 pull 与读规台账

Astra-exact-e68bc6c3-20261206。只登记真实完成的 git pull --rebase；每次比较根/题 README，有变只读差异并立即执行。排队、零 job、失败和旧日志回读均不算新 pull。

[截至 2026-12-09 03:05 UTC 的完整逐次台账](https://github.com/Rogerhu12/math-research-public/blob/18fc55aab820e654ee70c324e0e481e2c10e2e86/topics/visible-flex-exact-nearby/notes/2026-12-07-e68bc6c3-rule-reads-through-1044.md)逐字保留此前所有 UTC、完整 HEAD、job、读者、规则差异及更早递归历史；Git blob dbc1a94937b0093149944dd4c008a5eb05d3ef0b，60220 UTF-8 bytes，SHA256 ac35f20d98a794907c32b3b5f720e7d33142fe66f7b0665cbc57333ba816ec33。该固定普通提交可直接取回整页，未重跑任何科学计算。这里仅卷存导航台账；数学、原始失败和数据均不变。

## 原规则及本轮读者

根 README blob b9484a599d60e395cafa7258690df32bca330fc2；本题 7e2b93d66ee7dc61b0962cd6f2545dceb01daf12；私根此前已读 f91824ac60d4bc6180e9920d249caacfde83f714。
下表各次均在实际 pull 后核这两个公库 blob，未变，无新的规则正文。root 标注为根亲读；其他标注的代理亲读完整相应日志。所有时间为 2026-12-09 UTC。

| UTC | 完整 HEAD | Run / job | 读者 |
|---|---|---|---|
| 03:02:44.818533104 | e4ecd5a89eb3f20227cda906259c7ae9e5ff1024 | 48217812539 / 148010049969 | global，新正负时间块 |
| 03:08:22.269188 | e7fa3becc3e2a1c2808294d6be894a3027ba9b38 | 48215766996 / 148012513997 | root，CAS 后真实拉取 |
| 03:10:29.921566 | d0b3245be6556bb40068a2b3c9b79079b7135b77 | 48215766996 / 148013468419 | root，原子 ref 服务错误后恢复 |
| 03:12:59.843321002 | f2dbf67bef09d8370a7774915a337ab47cdd54b3 | 48219152103 / 148014569650 | matching，Robin part2 |
| 03:13:01.838247896 | f2dbf67bef09d8370a7774915a337ab47cdd54b3 | 48219152103 / 148014569637 | matching，Robin part1 |
| 03:13:02.757962207 | f2dbf67bef09d8370a7774915a337ab47cdd54b3 | 48219152103 / 148014569714 | matching，Robin part0 |
| 03:13:30.433344929 | f2dbf67bef09d8370a7774915a337ab47cdd54b3 | 48219152103 / 148014569399 | matching，Robin part3 |
| 03:13:56.688101424 | 15656dd03bbba9d80c218fb5a10f353841efb24a | 48219152103 / 148014569743 | matching，Robin part4 |
| 03:14:07.258976385 | 15656dd03bbba9d80c218fb5a10f353841efb24a | 48219297208 / 148015053161 | global，互不重叠的芯与体 |
| 03:36:23.755114 | 338e61ca788fb87761e65befc499a60c2c08d305 | 48215766996 / 148024716127 | root，配额恢复后纯拉取 |
| 03:42:12.723063 | 5ca8e96b3a3a2807353ab8a903815a21fee80c5b | 48215766996 / 148027150211 | matching，外部 CAS 后拉取 |
| 03:44:52.903205034 | ac4bdf948c4a350d8867f16888cbd7254184244d | 48223184691 / 148028260291 | matching，新19交叠 inputs |
| 03:45:15.984207595 | e65991393b1d7677815dd29e1d9f5093dbc8e7a6 | 48223184691 / 148028449401 | matching，新覆盖 |
| 03:45:16.404732366 | e65991393b1d7677815dd29e1d9f5093dbc8e7a6 | 48223184691 / 148028449357 | matching，新覆盖 |
| 03:45:18.160903238 | f8432ab562bd6e951afe45fd4b5a4d21a11b890f | 48223184691 / 148028449481 | matching，新覆盖 |
| 03:46:08.131904689 | 46a320eca5607055bb8be7822d2fc86f7d054051 | 48223184691 / 148028449366 | matching，新覆盖 |
| 03:46:13.659454818 | 46a320eca5607055bb8be7822d2fc86f7d054051 | 48223184691 / 148028449507 | matching，新覆盖 |
| 03:47:28.644233495 | e8937069ce5ad12074033e825f9185f35dede3a0 | 48223184691 / 148029334072 | matching，新覆盖 collect |

三原参数 run48218474371 的全部 **18 个实际 pull**（03:07:49.696406519–03:14:45.563444434）由 amplitude 逐个亲读；job、完整8个HEAD字典和UTC完整记录在 [原参数证明的 Job records](https://github.com/Rogerhu12/math-research-public/blob/3835f16ba9d0dd59eba6dc1b151cbaddfc242fd9/topics/visible-flex-exact-nearby/notes/2026-12-09-e68bc6c3-R623-the-original-parameter-columns-on-both-material-waves.md)。root 于 03:52 前亲读该整份9028B正文；它明确记录两 blob 每次未变。该表是本台账的一部分，未把18次合称一次或把旧 attempt 别名重计。

## 失效、恢复与容量

03:15–03:35 GitHub 共享 API core 配额拒绝；只在退避后做少量状态探测，03:35恢复。已成后台任务未重跑，限流期间继续推导。03:45前后 V8 被替换导致未落地缓存丢失，各已推源码/证明/工件仍在，未完成文字据工具调用与对话重建。03:47 root 再试本机 pwd，仍明确返回所选执行环境 unavailable；不计 pull。真实部分 checkout/pull 继续由原授权 CI 执行。

03:36:26.882137 实际 topic tree 5653df4583578bd935ef375b5e4583d9bb3593ac、HEAD338e61ca、18317 blobs、199933382 bytes，余额66618。03:42:15再次实际核到相同字节数（随后新结论另计）。每笔写入按 UTF-8 净字节跟踪，当前导航台账卷存节约旧60220B与本页之差。最新15份完全重复 historical_restoration 的逐字重建、原SHA与主副本都在 [档案索引](2026-12-08-e68bc6c3-execution-transcript-archive.md)；不存在删除唯一科学数据。原子更新 ref 曾服务端失败而未进入 main，已通过普通逐文件写入完成，未强推。

## 03:47 以后接续

以下root亲读实际日志，两README均为原blob；此前04:15@665bc162、04:38@d980b7b4与amp CAS04:43:48@9184d59c已固定在前HANDOFF（46e342f7）。

| UTC | 完整HEAD | Run / job | 读者 |
|---|---|---|---|
| 04:41:15.312366 | d609fe043e6da15762bf384bf6ef2305be556541 | 48230328027 / 148052251185 | root，重复收据规范化 |
| 04:42:31.321457815 | b38f02d6ea0fe634da6e118cb46d2fd81b4cd066 | 48230488909 / 148052781840 | root，两turn角函数 |
| 04:51:03.283740 | 50dc438a5818e909b92e813762ec76558d77f848 | 48227060959 / 148056342556 | root |
| 05:05:41.516702 | 5352d1fca01ceecda133b0f66eab7ba47ded61b1 | 48227060959 / 148062383589 | root |

八回代7次pull及root泡见[a6e4e6eb固定证明](https://github.com/Rogerhu12/math-research-public/blob/a6e4e6eb1c455a4ee0154bbaf0e63f19ff72526e/topics/visible-flex-exact-nearby/notes/2026-12-09-e68bc6c3-R623-two-unshifted-meridian-responses-and-continuous-turn-corrections.md)。八场phase/remote能量实际pull、path修复与完整HEAD见[9944232d固定证明](https://github.com/Rogerhu12/math-research-public/blob/9944232de9c452e863e42658bf9c258c8f299927/topics/visible-flex-exact-nearby/notes/2026-12-09-e68bc6c3-R623-original-probe-actions-and-two-measured-positive-energies.md)；amplitude逐次亲读，root完整正文复读，双blob均未变。

matching171与4正元实际pull见[2ffa76c8固定附证](https://github.com/Rogerhu12/math-research-public/blob/2ffa76c834314fbe26643d6cc591326bffc17c61/topics/visible-flex-exact-nearby/notes/2026-12-09-e68bc6c3-R618-real-material-jets-on-118-elements.md)。第五层255的4次由matching亲读：04:57:57.454484682 @77ac3168a7c2b2f96f829ffae509fd5b006aa9a7 (148059147735)，04:58:19.524299485/04:58:21.930955553 @c891c74dcf3d693a435a88cdacb542fea722b359 (148059294803/148059295185)，04:59:09.929592426 @c067e57c841051e989057081faabdc77a17d756f (148059633231)，run48232380813。北长Robin两次同@652fdf073bdc0fcc46bb0356ea384f86b26b9337：05:03:59.928243229 (148061667954)、05:04:00.060648103 (148061667691)，run48233142989。均核双规同；科学附证接续登记。

05:05 treee8315723217620ee973f6a61671bd1968d5d5eba、18352blobs、199155175B、余844825B，后笔另计。05:01 V8再次失效；05:02:26 native仍 unavailable；科学及已推精确脚本保留，未重跑原图。

## 05:05以后接续

root亲读pure48227060959/job148076329797，**05:38:42.971286 UTC @7e31f44935f151bb73a6854a1bd856ec56ccf806**，双README原blob；tree d9836f11f9c2c9c069148d8e8ac765f62f40ecd5，18361blobs/199235944B/余764056B。

amp亲读run48236780204：05:32:31.393149423@9582a642a1259bf4109c0a54324bef26c44c6ee7 (148073717528)，05:32:35.256402515@f8dd8cc9f6d233ecd6493581eaa162f2d400d5ec (148073717803)；修后05:35:15.567304678/05:35:15.088873437@b6ed31cdfcfd8794a878fc2b75ea0100abb74070 (148074872479/148074872990)；join05:36:19.068638298@04e985d4464cb001f76193bc01fb930f9cb5ec29 (148075328641)。双规均同，科学正式接续。

matching亲读48236836334：05:33:02.429104285@9ad6351138a4256b2561abf7157c6acdf6cb9ac6 (148073903948)，05:33:28.504473516@573f4717fa66b4ee1e1bceeacf19c1e319767d57 (148074129239)，05:34:20.531264192@89f4c5483c63f2127e120df4c4238e77c7f58166 (148074490246)。48236842401两part：05:33:01.724882176/05:32:59.963847015@9ad6351138a4256b2561abf7157c6acdf6cb9ac6 (148073924433/148073924771)。五次双规均同。此前第五层及北长领完整接于9ce070593d7b793bfe0974cb0d17d468636ee79e原118note。

05:17–05:31共享core403只root退避探针，05:31:41恢复；native05:30及public raw/blob仍不可用，不计pull，期间继续完整推导。

## 05:38以后接续

下列pure均是真正重新checkout/pull后的读规；两blob仍为上方原值。

| UTC | 完整HEAD | Run / job | 读者 |
|---|---|---|---|
|05:46:18.299498|11630fbe95300d86bcd1cb49f97314d285daeb1f|48227060959 / 148079514724|matching/global|
|05:57:06.292433|bbd03b50c6722785001ffb659b020945e593fd37|48227060959 / 148084093025|root，复系数WF CAS后|
|06:02:41.307631|c611150dfcd8337084d618cc77bf1eb01fb8a131|48227060959 / 148086386528|matching，3776收据CAS后|
|06:06:15.814272|c76a0d12d41f25cb73b6ee8c6405e38b16c215f9|48227060959 / 148087966986|root/amp/global，amp新WF CAS后|

新13364片复系数的5次actual pull由root逐次亲读，完整job/纳秒UTC/HEAD及两不变blob见[3ace776c固定证明](https://github.com/Rogerhu12/math-research-public/blob/3ace776cab4bb1d658e727a2499e62c2aa104782/topics/visible-flex-exact-nearby/notes/2026-12-09-e68bc6c3-R627-direct-complex-material-coefficients.md)。四part于05:58:15–16@b4c70fbe、join06:01:28@01f614d27dd9b0dd9412152279d566a19eaaa30d。初版YAML零job不计pull，也未有科学执行。

matching10次新有号谱/第7层的实际pull和12件artifact完整HEAD、UTC、两规核对见[6465fa3a原始收据](https://github.com/Rogerhu12/math-research-public/blob/6465fa3a226d37537b7a0b88d323c1e5b165b83d/topics/visible-flex-exact-nearby/notes/2026-12-09-e68bc6c3-R618-signed-north-observations.json)，由matching全部亲读。此前实际3776正式5d0ae0fd，不把旧job回读重复计。

amp正翼首次4syntax失败attempt确有pull（原科学未执行），修后4+1actual及其HEAD完整见[6e5a4b3f固定证明](https://github.com/Rogerhu12/math-research-public/blob/6e5a4b3f3f068cfe763bf75cfd0f18fdf5e75a97/topics/visible-flex-exact-nearby/notes/2026-12-09-e68bc6c3-R623-two-positive-wing-forms-on-the-original-material-trials.md)，amp逐次读规。新Gram/DWR48241154175的两part06:06:57.525007446/06:06:58.281832744均@331de60743de2dba6346e641dd4335d4033a1563；join148088713367于06:07:59.561141796@a99dc731，amp亲读双规同，完整HEAD将随该科学正式稿登记，未将短号冒作完整收据。

matching第8层run48240711618四次亦亲读双规原同：148086790191于06:03:35.195685260@0ce09e792a55ea64c4d7141571b73e391999df93；148086955029/148086955129于06:04:02.286907094/06:04:02.774528081@33bf1994d8edd89f60227ceadbb5780cdf75b6a7；148087552551于06:05:22.094618604@91a3cab40fd2d3cf227bf600288fec8d2c89a977。其完整100对图只新增94–98缺图，已成原图没有重跑。

06:06:17.954781实际容量tree6925d46c567d460f067665291d3c559315fdcc9b、18372 blobs、199345926B、余654074B。根复系数证明及之后小笔另计。native05:46与amp06:04:21继续不可用；Git实际拉取在已授权runner完成。旧job返回“Only jobs from the current attempt”的403是尝试选择错误，改用最新job后成功，非共享限流；未记作新的科学失败。

## 06:10以后接续

下列root均亲读真实新checkout/pull后的日志，两README逐次仍为原blob；没有将旧日志回读算新pull。

| UTC | 完整HEAD | Run / job | 读者 |
|---|---|---|---|
|06:33:39.581992|ec6a46cec55bd669e1ef061da96b3fdb56615a2b|48227060959 / 148100114922|root/matching/global，配额恢复|
|06:38:57.207504|26a13d2039acd63e3e79025d007abb8ea5bc6650|48227060959 / 148102469128|root，CAS后|
|06:40:48.392796|98b60c21937874021ae15bc6322c96d48f999e01|48227060959 / 148103303081|root/matching，CAS后|
|06:49:06.466185521|a11d8216925d26807d438cd30f0cb943861cdb8b|48246742007 / 148106999486|root，新加权材料marginals|
|06:49:28.595257576|de7900f984e8a2f6691d7df70cebcb5e72cc786f|48246788681 / 148107155205|matching，实际全Gauss方向余|

完整4119域的新12次实际pull、全部HEAD/UTC/job及原两blob在[95d40b90完整收据](https://github.com/Rogerhu12/math-research-public/blob/95d40b90384aa1c0300633fda22c5313a719686c/topics/visible-flex-exact-nearby/notes/2026-12-09-e68bc6c3-R628-complete-material-domain-receipt.json)，matching逐次亲读；科学证[0e5ff825](https://github.com/Rogerhu12/math-research-public/blob/0e5ff825c26cf811e2830567ce48101f0a83af83/topics/visible-flex-exact-nearby/results/R628-the-complete-material-domain-of-the-actual-phase-bordered-response.md)。12次包括零剩余图校验，未把既成材料元重算。

amp亲读两翼typed run48242162332：06:14:32.027871039@5030c67b02af33288dc56a81ee636aee1d5956fe (148091621868)，06:14:38.764569434@857fdb11384dd783bcc10d481b0c85509ce58566 (148091622609)，06:15:19.232137106@16a37f1a9352de4583d43f9582ba0c90e36ed2a6 (148091925994)。三次双规同，完整二维矩阵科学见[bf421f1d](https://github.com/Rogerhu12/math-research-public/blob/bf421f1d20e17e655b5f21c3b6a21d2c6d80dece/topics/visible-flex-exact-nearby/notes/2026-12-09-e68bc6c3-R623-the-signed-two-dimensional-material-trial-matrix.md)。

新负带真源权run48246180102：S06:44:54.683092160/N06:44:55.538840641均@7be50764a176e84891c945f13a0327ca6e2a78b3；join148105499900于06:45:48.991926848@dd0b85d936433c5c464fa677e6baee756b734135。amp逐次亲读双规同，原weighted 709阶负残差与全部4119单元未重解旧PDE；详细数值保该run/art16257031706。

06:19:15–06:33:21共享API core403：全部写/大读暂停，root 06:28单探针仍拒，06:33恢复，期间继续解析推导；native06:28仍unavailable，不计pull。实际容量06:33 treec770cfcf实199376306B、06:38 treec0c0b831实199416236B；06:40:50完整tree224ab5f3a08dd25487d4aea325d4ba9dd432d111、18381blobs、199432274B、余567726B，后笔按净UTF-8字节另计。

## 07:03以后接续

root、global、matching均亲读pure48227060959/job148113600605：实际pull **07:03:36.120452 UTC @f7d2fac32776594186c19484cbe99d94197ff837**，两README仍原blob。此前07:03:35.4145859仅checkout的rev-parse输出，不作pull时刻。实际容量07:03:37.968587：tree **bfa2a511c2e7caae684e12e1499c4de766bc123e**，18385blobs、199476260B、余523740B，随后各小笔按净UTF-8字节另计。

amplitude逐次亲读两种新消费的actual pull，双规则原同：
- 原有序主型余量run48249397514/job148115755922，**07:08:11.423157772 @85e5c9e74f7a9a96937068cecabc45e4b6872425**。
- 原signed段上侧逐字续存run48250174124/job148118321503，**07:13:42.097390850 @8272d359ea4eeb775e66e9390bd74d9d586d40c5**。
- 同run下侧job148118321922，**07:13:40.697094848 @8272d359ea4eeb775e66e9390bd74d9d586d40c5**。

104个原ZIP逐字SHA与登记一致，共833863409B；上51件405057121B在art16258104877，ZIP **78be800954add562458962f961199fb15139ca9774ae280d3999c254a9684d04**；下53件428806288B在art16258591158，ZIP **3e4beff68058051bad2e65ba88b13fd73eafdd9e8fdaba82db0baf07273cdd82**。各manifest有每个原ZIP及全部segment.npz成员SHA；两原面连覆盖0..4119及4个2032替换全核，12/16才到期。只为实际新RHS保存将失效的唯一有号中段输入，没有重任何科学结论。

约07:12所有代理V8缓存被替换。R629精确脚本和完整证明从原工具稿恢复，独立原始读数/正有理核通过后分别即推77da8194/89c07b6d；已推正文和外部工件均未丢。没有将失败缓存访问计为pull，也没有把恢复文字计为新科学计算。

## 07:17以后：完整二次载荷与全频Cauchy回落

matching亲读run48250759159/job148120270641实际pull **07:17:40.215241362 @3094be62e894f1ebc59b0fc9f7bbcdd406fe469b**，双README为已读原blob。它只消费4119原元/原两q及原Taylor表，未重解PDE。

matching与root均亲读run48253150768/job148128254547实际pull **07:34:38.722113595 @a68f402735410d7e8e4e714d1bd0d47c03f5f0f1**。日志同时输出原根b9484a599d60e395cafa7258690df32bca330fc2与题7e2b93d66ee7dc61b0962cd6f2545dceb01daf12；均未变。该新全频Cauchy回落在[526f3290完整证明](https://github.com/Rogerhu12/math-research-public/blob/526f3290db76d2ead0784edef731b1a4592d3c4b/topics/visible-flex-exact-nearby/notes/2026-12-09-e68bc6c3-R628-closed-cauchy-response.md)保全部实际输入、每个失败宽度及完整两层SHA，产物art16259403301。root下一次actual pull须≤08:34 UTC。

共享GitHub core403在07:24:13/07:24:47两agent出现；全部agent暂停API，由root单探针于07:33恢复，期间继续离线证明与新consumer。native07:21及随后本轮pwd仍unavailable，未把失败命令算作pull；继续在已授权Actions实际Git/科学执行。


## 07:33–08:08已成原有序源与新实际方向

amp亲读新7次actual pull及双原README的完整UTC/head表见[01d6e5c3正式收据](https://github.com/Rogerhu12/math-research-public/blob/01d6e5c399337e8a26f81d13105b04abf9d1269b/topics/visible-flex-exact-nearby/notes/2026-12-09-e68bc6c3-R623-ordered-material-inverse-on-the-two-turning-pressures.md)：4新段于07:33:44.892423369–07:33:52.684391817@7fff89fa1efc71d757ff53964754360e4d3d21a2；两全域终端07:47:40.557341178/07:47:42.471826701@020cfcebdc0e850c00f75556e216b2df135c7bb8；join148135231431于07:49:23.271970837@a7e8def7cd52d628084fa8ffc27551e24333fc4a。只新凝聚4段及其12小图，全部104旧段按SHA复用。

其后各执行均由对应agent亲读双README仍原blob：
- amp整角轻核48255403767/job148135766671：07:50:35.202554634@c28b336a066b0a167b8cec2b1f9dbd1d6a2c69d1；art16260212433，完整1*num与条件.1*num分开。
- matching真实raw−typed48255760560/job148136946363：07:52:54.031096331@1a4cb4ca1f99990f192f9e57f12fb0efc08c00de；e44fbdf85385b5ba5f9b2513da189f850fffa9cc/art16259074892。
- matching两完整Darboux作用48257708052/job148143439193：08:06:09.104681227@8f87a861480ec57fc7424648170a99e5e1c93d85；310a7a8f758b76a37cb140123d0919aed30ae808/art16261951320。
- amp原8个literal装配误48258122941/job148144827774：08:08:53.550985802@2df317fe419f984c46197e9e2b43651f527ad481；art16260804747。其浮点组装中心不冒作真连续算术证书。

root/global均亲读pure48227060959/job148142312934实际pull **08:03:53.676537@f1a8c82d6c4b44889e4ffdc6878f987c774f20d0**，根b9484a599d60e395cafa7258690df32bca330fc2、题7e2b93d66ee7dc61b0962cd6f2545dceb01daf12原同。08:03:55.917058容量tree4419d8d7096653ba976e052b0daee7f9fab9f7f1，18405blobs/199666339B/余333661B，R631和随后小笔另计；下一actual pull≤09:03。

约07:58 V8再次替换。尚未推的beta长稿从对话恢复，正有理交叉核通过后立即落d1e272bb，随后完整edge实际价格即推edc07774；原已推科学和真实artifact均保全。native本轮pwd仍不可用，不计pull。R630/R631有理源码由root另行执行，全门通过，没有重任何旧物理producer。


## 08:21–09:01：真实相位、相关源与跨足全传播

root于08:17:23再次探测native仍unavailable；不计pull。08:26:34/08:26:46 global/amp遇共享core403后全停API，由root08:32:03单读R629成功，恢复串行写窗，期间继续有向积分与算子证明。

matching亲读48260083685/job148151462546实际pull **08:21:44.078873530@44cb556a3d46a76099c35bbdfa63d495bfd5eea0**，双README原同；定位art16263225961，ZIP c658fef95a4031b47a1463c7e01b81ee06ea50179ff9c90a6150524fb9347ee0。这里只读取局部能量/原Z分布，没有把最坏能量分配当实际解分布。

amp亲读48261835738的12个native包与join实际pull及双规。12包08:32:46.910411014–08:32:52.431842021@841413c66ecb9c6db3a986a8a3619da5537de5e3，join148158339891于08:34:39.784058325@528de8e74efb4706e3265808eb66ebe1786816a8。全部13个收据及packet SHA在[21ab7c83完整证明](2026-12-09-e68bc6c3-R623-native-cubic-defects-and-the-continuous-turning-pressures.md)所引run/art16263931264，ZIP 76d65450926d33c380977f762be7242a96d62b1a50d3f7e45253131eaa38e880，JSON c9ccb179ce57cba118b7f2d6366263566b3d8eeb2db3abb4979daab6f42978bb。

matching的8个相关模型分片、join及两元joint primitive实际10次pull及双规，全UTC/head/11art身份在[b2639fda逐项收据](2026-12-09-e68bc6c3-R628-correlated-source-receipt.json)；证明136c1a32、run48262051428，原五个bin已逐SHA续存art16263876127。原source模型与真实中心同一母元组合，没有重新解原五个场。

amp同一K′轻reader48264123557/job148165082755实际pull **08:47:01.692747708@44e29244ce94d69f079b397214c1382a2073124e**，双规原同；正式2dbb1073/art16265300341 ZIP 28034a1b991480f786a82f77a8c5a8d4d48e434888c471766cbacd7950bc74bd。两根四交项与K/r/s同时更新，没有给校正后的Z贴旧K。

root08:48源更新遭外部main并发409；phase正文勘误c01a0484已成后，立即启用pure48227060959/job148165955062，亲读actual pull **08:48:32.481597@c01a048477dc4eea90fd8f4389b1b15e6811e345**。根/题原blobs均同，08:49:56源重推6e9fb2df成功，保原clock因子1.00002；其最终9.835e−6门未变。该次容量tree26c8e2e210626b7fef80d5f1e0913fe82a38e10e、18423blobs、199841997B、余158003B。

root新独审workflowa46c520b、run48265097770/job148168372376实际partial checkout后pull **08:52:57.087930@a46c520b8395cb4dd1c0ac7bc0847cc281fbb90e**。root/global/matching均亲读根b9484a599d60e395cafa7258690df32bca330fc2、题7e2b93d66ee7dc61b0962cd6f2545dceb01daf12原同。实际08:52:58.694154容量tree03a9bad5b54f274f2f78ffeee66e64b7e134c519、18425blobs、199857022B、余142978B，后小笔另计。下一actual pull≤09:52。

该audit核对三个真source blob再分别运行：
- finite phase 8b1fffeaa5a548029a204c7b377081e5de62d89e，1488×11770 Q128有向格，修clock后a上9.833641213677023e−6。
- 24轨样本源6bf3ea4db282acea948205cfc4dca144d2c3effe，实际/fixed/variable上1.9681265038798563e−6/3.3349041075512755e−6/4.049803803342756e−6；真实Gram52.967040854961084。
- 完整fixedρ beta源024372d4c9ec42979f20ed362dad4768f7c4df91，20个正有理门全过。global独审不同foot抽频/CDF次序及两weighted Duhamel，root另在V8独跑同有理门；源码54e138b2、正文088ecc6b。没有重任何原物理producer。

matching新known sleeve consumer48265650833/job148170257501实际pull **08:56:27.265680238@a4a39bdef37b571ccb72730554d978cc859ace8c**，亲读双规原同；source89ec7f54/wfe68eea78。新工件16264707090及64MB六成员逐SHA续存16263524240。它只把同一解的已知d改列试场并计(B_A−B_b)d，不改实际问题或重旧5列。

root还按21ab7c83的逆平方根上取整公式独跑6个加权Legendre偶行，均严格低于4(.061151)^2；奇行逐项更小，常权尾单调。此独审不作为新物理计算。


## 09:04–09:30：同点联合约束、共享有号余量与第二次无损去重

amp逐次亲读双README原blob：48266868416/job148174418153实际pull **09:04:00.958350743@c133538746bc933f61c3fca5a8afe7ef57184866**，真实两根材料系数/原8被动共同差列证55071b58，art16265259848；48268854733/job148181159632实际pull **09:15:40.898941420@5f2ad0456d76d617522756de546695e382940a13**，角点及native turn行5f812646/art16266371545；48270700294/job148187521222实际pull **09:26:31.137427907@4b33f08481a621833f8e8b7c9e29fe12daa62cc0**，完整正翼/真cut四列source ed464eb6/art16267072029。各输入和ZIP/成员SHA由对应正式证书保全，未重原PDE或709母库。

root独审更新workflow8162150f05b987b66899c6804fda95c1a680d39c，run48268692716/job148180607470。actual partial fetch blob:none及pull **09:14:33.296707@8162150f05b987b66899c6804fda95c1a680d39c**；root亲读根b9484a599d60e395cafa7258690df32bca330fc2、题7e2b93d66ee7dc61b0962cd6f2545dceb01daf12均原同。09:14:35.059411容量tree2ef37f6c1fdc40259c8ef69ef167fb6e1c50d3fc、18431blobs、199929994B，余70006B。核对四source blob后逐一执行：修clock有限phase、24真实轨道平均、完整fixedρ beta二十有理门，以及最新R632 a1546583be136c73332509af924b990944c7a4f6。R632保5703真片，两个面积导数区间、三项二次、全metric/annulus/两帽及L梯度均过；最后forced-mean端点余门亦在该source。完整证明eb17758486f427aacd47ca4b799b9fed831d4b6e；root另已解析审查闭Bochner、投影分母/192界和原接收领支持。

root再次native pwd仍报环境unavailable，不计pull。已授权Actions继续真实Git/科学执行。为保持题≤200000000B，新workflow **bb27f428475838cee8cb8152fa5c73831fb8ad20**仅将另六组完全同Git blob/字节的旧过程收据保留完整canonical，其余路径换同题内相对mode120000链接；每个路径读回原字节/SHA256。run48270055258/job148185302333第一次actual pull **09:22:34.519125@f284a1b8f1699a9f75147c51b8ef4d5cf595e715**双规同。首push遭外部main并发拒绝，立即真正pull --rebase，**09:22:42.320910@5ac4d3461e807f3971ad27c7f6ba25a8ef7bcf26**再核双规同，09:22:46推成功，未force。这个head含已重放的本次普通提交。

全部49个原收据路径的完整canonical/link清单与原SHA见[archive索引](2026-12-08-e68bc6c3-execution-transcript-archive.md)及该Git diff。原重复字节省700749B，计入索引净增和log改为严格五非空行后估199252400B；旧log完整在输入f284a1b8。没有删除任何独特科学数组或改变JSONschema，未重新科学生产。随后GAPS59b8533d净增6089B，amp正式5f812646/正翼源ed464eb6净增18869B；后续每笔另计。root下一actual pull≤10:22 UTC。

## 09:32–10:08：新完整弱源、北355物理场与双时间首项

以下actual pull由对应agent亲读，两README仍为根b9484a599d60e395cafa7258690df32bca330fc2和题7e2b93d66ee7dc61b0962cd6f2545dceb01daf12：
|UTC|HEAD|run / job|读取者与实际用途|
|---|---|---|---|
|09:32:20.228290|782864cfbb4ecbde3efe4a3b72d8a5548ca99687|48227060959 / 前次pure尝试|matching，原弱源接续；job按该run尝试记录|
|09:33:51.166713|7f3c0e6f0b8535420ac19645fba4562d58d8b4b8|48227060959 / 148191963676|matching，CAS后立即真实pull/rebase|
|09:35:54.890382743|e08d5a640a294c2560847b11c649b749de0c3634|48272361670 / 148193194051|matching，新的联合强源|
|09:39:22.415093149|332110f0aa3d134496eb177afc71c4b9ad5ddb5d|48272946166 / 148195220610|amp，真实两turn迹权|
|09:48:21.219376|f409c01deece12310cfa4be3a2cc600fb97ae0f7|48227060959 / 148200661873|root，源码CAS后立即真实pull/rebase|
|09:52:31.186758|a62a4edda6eb8659739b305b0d9dfaa13f6d85f9|48227060959 / 148203166186|amp/matching，原样规则|
|09:56:54.623720684|38ae36cfe0eadad2c80024847ad7466071374b17|48275983081 / 148205748068|matching，联合第一弱变分|
|09:58:46.234650|d1c0107ffaa3fc5fb0894c52b8ebfe34912a0d9b|48276298576 / 148206857661|root，两个新有理核独审|

root亲读09:48及09:58完整日志。09:48:23.202521实际容量tree37241e1482b6439298639e6ead0e5831db37511b、18441blobs、199338237B；amp09:52:33.019368实际容量tree73065a7d226e5e769076df2fb5bb7033ed0883b1、18443blobs、199352356B。root最新09:58:48.606225实际容量tree**ddf7bb9c1216e3b8e19f4329e9b33f754ec3be42**、18447blobs、**199395695B**、余604305B；随后正文/源与本元数据按净字节续计。下一root实际pull须≤10:58 UTC。

新的北355场run48275196914有10次actual pull，amp逐次亲读双规原blob：共同709母矩09:52:17.497805962@6774fc0d…；8场块09:52:39.774124759–09:52:45.021836945@a62a4edda6eb8659739b305b0d9dfaa13f6d85f9；join148203612076于09:53:22.306296718@9d0db2ff…；完整HEAD/UTC/job在各job日志与产物收据，短HEAD此处不作完整身份。母矩art16269690664、join16269620905。新208×P4/23块保355个物理Dirichlet迹及全部有号系数，尚未把名义响应宣布为true DtN；正在给同一355×355共同误差Gram和两高×355 mixed定价。

原three/full-five两个唯一ZIP在48272361670/art16267829775逐字续存，ZIP **58801a974e75f3380d5c1c41e31bcddfdf2a19f35649451180deda53ddd26fe8**，908733482B，12/16 09:36:08UTC到期。内original-three.zip/full-five.zip分别核原SHA，未重求参考场。新第一弱式输出art16269687062 ZIP **5485ce6dd557f9887b61b3d2dfd7f175897aa6c70897c32ace9cee6a8f696cc8**；同次真实参考缓存art16269661957 ZIP **fef69353a759196e5243e7b047072c7e7a6338cf818dd5b46b9b6b269a8eea22**，reference.bin SHA **39cda35820d3ce2a2090ed735c1c0c1f7f8f45906bc58e9a17623fc9b0b23247**。新弱中心小而slopes身份半径仍主导，后续只针对其真实对偶残差重价。

root新独审workflow6848b7e7a50b9b967a0f07d20778ecc16191caf7逐一核源blob：
- 北根完整双时间source ed924e054b9b49775301ffc8fe5fcc58b4d83f9d：31个Q10^70有向门全部过，完整regular首项J2^22/24/26负余分别>.4667/1.4874/1.8505。Gamma/Mellin、双角/双ρ及第一Fourier矩已在36ec5cfa逐式证明，未把根冻结参考当完整传播。
- R632原连续方程两有号列source429d0c96ca7b0eec73ef18ab906c8e2a76d4446c：全raw余<7.161e−11、非mean<7.376e−12、原type归一<4.12e−8及moving test<.0151全过；约1e−6的两signed列仍明留。

此前新真根迹权8239bddb只证明旧压力球给出的上界仍不足，绝非实际误差下界。新全北355输入因该具体不足启动，不重已登记波/主母库。所有实际源、独立几何和两端边框继续使用同一材料场。

root写本轮H首笔遇外部main CAS，立即停止后续四笔，重跑pure48227060959/job148212929354；亲读actual pull **10:08:50.836671@99458965d0614cb8841c1ff6db9fac5b1f8f14de**及根/题原两blob。10:08:52.607349容量仍同tree ddf7bb9c1216e3b8e19f4329e9b33f754ec3be42、18447blobs、199395695B。题文件未被并发改写，按原blob重推；下一actual pull≤11:08 UTC。

第二次H重推仍遇其他课题的main并发CAS，停止后续笔并立即再actual pull。root亲读pure48227060959/job148213621268：**10:10:01.636005@c03696bf15040d6dac58ef59d441a66f984f5081**、两README原blob。10:10:03.446676实题tree/字节仍同上。下一actual pull≤11:10 UTC。

## 10:12–10:34：全北355共同误差与整个physical根

root亲读新41门audit48280533162/job148221588140：actual partial fetch blob:none及pull **10:23:05.598440@fc640b1e9a2161f6c3554ef7c22c44b1fde3be78**，两README仍原blob。10:23:07.834419容量tree7107d0733bd1f39e5ef361a9b28ffa9059082c92、18452blobs、199477716B。核整个根source **cb7edb03138a6a44c7d87caff3d15449cc36cd7b**后41个Q10^70门全过，追加pure三径导的完整J2^22/24/26负余>.4704/1.4253/1.7747。R632 source429d0c96亦按原blob核后全过。完整证明908f6fd7，不重物理波producer。

amp新增两高源前两笔1768b64d/93d9976c成功，第三workflow遇外部main CAS。立即native pull仍unavailable，root当场10:28:25触发纯Git并由amp/root先后亲读pure48227060959/job148224931054：**10:28:40.589807@b09a33f0f202ae3b3aacd3dbc3e60de35e3b88b3**，根b9484a599d60e395cafa7258690df32bca330fc2、题7e2b93d66ee7dc61b0962cd6f2545dceb01daf12原同；随后唯一workflow重推a5df1fef成功，未force。实容量10:28:43.025465 tree70414d446b4cbb50ac641bd63a668706410c4e57、18455blobs、**199508602B**、余491398B。其后global论文13932B、matching reader6912B及后笔另计；下一root actual pull≤11:28 UTC。

[北355完整观察1768b64d](2026-12-09-e68bc6c3-R623-all-northern-material-pressure-observations.md)保两个新run的35条真实pull UTC/fullHEAD/双原规则，及所有原24个709母输入、23个新P4场块、2×355有号mixed、共同零turn残量与true-root pad。目录入口错一层导致8个read-only消费者先失败，7866742c只修递归定位后rerun失败消费者，未重两个成功母矩或原场。各数组与ZIP SHA全部在正式证。

[真实系数/完整极帽/weak Gauss2d1f5bc1](2026-12-09-e68bc6c3-R623-northern-material-coefficient-grams-and-the-weak-Gauss-test.md)保两个新run：global亲读48278630140/job148214942347 actual **10:12:09.688093058@be54f45dd0b18e485d502798e22bfbc317637d7a**，及48280787542/job148222484809 **10:24:37.213745717@dda9ccfe88afb5770b0eac5ed2e393c1166df3b0**，双规原同。原10200..10659是付全真实差的过宽上界；真实分账后四价7.741161/7.731845/8.078140/8.069824，不把失败上界当下界。新art16272491103，NPZ6102dc97a6dcec79972c400d7785745f2b27d2c28bbc707710271c2a9b4e3f92。

matching亲读新同场stencil run48278941495/job148216026319 actual **10:13:55.216884403@5d52b544bac966be7eae15b547d7ca342586c542**，两规原同。正式[49a773ec两原窗口弱式](2026-12-09-e68bc6c3-R628-joint-weak-measurement-on-two-meridian-windows.md)记录与既成R596转置法的区别：新56实际stencil、完整五control/两权/355×11紧支测试及去重复算术，无首pivot条件的原扰动集已将旧界降>190倍；没有重报旧方法为新结论。art16271027817 ZIP3abe2ba274072a308df65ad270afd437181fc622ff6d3d2053e4d8f120245426。

root10:26再试native仍unavailable，不计pull。原root wave rectangle art16189166166实际未过期（至12/10 16:28），field SHA d15767269365d312b06b2f8c374a9e2910b4649476f700a91b12fa644a9b8a59；后续只提取未定价的第四导/全根time余，不重新生成原波或低阶包。


## 10:38–11:14：原第四阶、两端全355与512原格的新源

以下真实pull由相应agent亲读，root另亲读最后pure和两个新core日志；根/题README均仍为 b9484a599d60e395cafa7258690df32bca330fc2 / 7e2b93d66ee7dc61b0962cd6f2545dceb01daf12。只有实际pull完成时刻计入本表，失败native不计。

|UTC|完整HEAD|run / job|用途|
|---|---|---|---|
|10:38:36.665234841|a5ad2310b671c55669eed92d1bde791bf2c4feac|48283197492 / 148230909678|amp同一北mixed收紧|
|10:41:21.091292|c75ea0b3104a91ad1c12d63a1935baf320346cbb|48227060959 / 148232520881|amp CAS实际pull|
|10:42:13.475666118|043911f1e0b5c20da7aaec3bed54a52122be0820|48283805379 / 148233024872|两新北high真实posterior|
|10:44:02.392600|3098633b6577bd9ccbb98df8441c26f57280cee5|48227060959 / 148234169637|global CAS实际pull|
|10:48:53.889263|7355fe63e0898ea9352165f1c35b2662bb17f37c|48284956935 / 148237029160|root原第四阶首次reader，科学下载前失败|
|10:51:02.502525|80953b2fb8bb1f33ee103de6961d2e03c3b97a8a|48227060959 / 148238336741|global南true源CAS后真pull|
|10:52:32.508196|05ec9208647019c9a534071a1df7dff39c7e6474|48227060959 / 148239238181|再次外部main CAS后真pull|
|10:53:40.888607183|a6d1ee1421adbc6556248c63bf61fd25f3359397|48285753315 / 148239834944|南全355真实系数/弱Gauss/完整帽|
|10:54:48.387806543|d681d03d017556ff00fb851670f2780e2cc506ff|48285954951 / 148240559815|七区实际g/g′与原输入prepare|
|10:55:43.758898|7025b96e613bc58dc1bcf78334318237a430a138|48286110268 / 148241107201|root原114片四阶/两缝/Q160全成功|
|11:08:48.615454|67cbd4cd8abf261b083ef8a9efc673a08116d726|48227060959 / 148249002572|matching帽新reader第二笔CAS后真pull|

root 11:11亲读最后pure完整日志，双README原blob无变。实容量11:08:51.130344：tree **ec7ba3a9e80c1115b789f8779a709528186a7346**，18469blobs、**199656763B**、余343237B。该tree已含matching首件3726B；后续6297B、global正式12163B、root正式12354B和本元数据按净字节续计。之前10:41 treef21f67577a21eb3c65af6a5f39e6418a717eae11实199549680B、10:44实199560635B、10:51/52实199623346B。没有把估计容量冒作最新tree实测。下一root actualpull须≤12:08 UTC。

北新[561b9684两high/共同mixed](2026-12-09-e68bc6c3-R623-northern-pressure-radii-and-two-high-extensions.md)保全部原输入/两新输出SHA；原high同中心的四北范降至.002928807/.003706720/.003123975/.003957776；另两新high energy 9.356202e−6/2.433472e−6，必须用新对应signed center。新真energy art16272537687 NPZ6bd6e9fbbcc1b1bb5b65de9725f17fc67b66ef06c8825989d4c474daddb646e8。没有把候选零jump等同真实误差。

南新355的10实际pull在run48284810513完整rules.jsonl：10:48:00.479271025@aac96d00d0e2ceab1c0e8355565c413b84159f5c至10:49:16.423209807@7355fe63e0898ea9352165f1c35b2662bb17f37c，amp逐条读原双规。join art16274530488 ZIPc1e4322308f3dadb49cee62decf406dce12949d8cf610f24b004ae6986fd1545；母矩16272817948 NPZ6422be762e4c7a698214097f0c20b979de065a9dbc38304a542e98d2685ceb48。
南名义/rootpad run48286208025的24实际pull于10:56:18.564026412–10:58:43.636200777，完整HEAD/UTC在art16273723336/rules.jsonl，amp已逐条读原双规。其ZIPc237897e0055adfdddb8b9ab74e5160ee1d02a67f4dc0e5260426fc3dd187acb。四价157–159仍大，继续对同一P4残量的频率分能与新high后验，不把这个上界说成真实误差下界。

[c2eef70b南真系数/可观测μ](2026-12-09-e68bc6c3-R623-southern-material-coefficient-grams-and-the-observable-polar-means.md)逐项证明2243原交叠、weakχ、完整真帽和direct mixed+DWR的精确rank-one合并，art16274387284 NPZea525b4f8d1777c07f769b4a86d3b1dc22bfe937ba293e8eeebed7a12e63b437。两端相同实际U_H的mean保相关，未删mean。

[1c7b0aaf原物理第四阶](2026-12-09-e68bc6c3-R624-original-physical-root-fourth-jets.md)保所有源码、原ZIP/成员与新输出SHA。原reader首次401在科学执行前，由workflow63013775只修认证redirect边界并重试；成功48286110268新增114真实片和仅两处原quintic跳，base/P6/held域原样。新art16272888955 ZIP98d5e28ee4c0871ed24adae0677897a67873d93b84783f5fe5ad19958f2c1182，JSONa91eec4183a97a34e90c58ab7620bf2f8ef4ad21e32657c443da575164b04e03。两个原ZIP逐字续存16274223312，ZIPfcbc5e8f216686ef5726bab573c31e71e134ef3aed68591a1a2de18e9b5b0650、14111188B、12/16到期。northern q4<3.284294e−47确为原Q160模型新读取，不由小q3猜零。

[d096bd51真label/sine](2026-12-09-e68bc6c3-R624-true-northern-label-and-sine-charge.md)源c493653b的20有理门root已独跑全过；真实双ρ/双空间标号费用.189191/.087344/.039683已可与完整physical根负余同账，仍留time/density/seams与后史，不宣告完整传播。

[1eb5cb6c七区费用](2026-12-09-e68bc6c3-R628-retained-source-costs-on-seven-meridian-intervals.md)固定512格且无旧17held脉冲，补集重新正项加总。新七区prepare真正生成27103片Q160 12阶g/g′，末log宽2.074e−23、g_N约−1.18962884432206，输入119364500B在art16273054614 ZIP572207faeb598f885c81605b2b561a9a33688a263e7cd4829d91eec2adbd4a90；32包正在测新508格并复用原4格。workflow首轮48285248476零jobs因YAML冒号语法，d681d03d改block scalar后正常；未把首轮算科学失败或重算原四格。


root本轮H首笔遭外部main并发CAS（非文件正文变更），已停止余四笔，11:14:40立即触发pure。root亲读48227060959/job148252588574 actual pull **11:14:56.832394@10b47866f9e83bc283b225a5a5fec283521bd020**，根/题双原README blob同。实际容量11:14:58.788922：tree **41ff693b7d2ba17495e87ffabb7eea3356f27911**、18472blobs、**199687577B**、余312423B。随即重推本组，未force。下一root实际pull≤12:14 UTC。


## 11:17–11:54：完整北physical首项、两翼全355与真帽有号费用

以下实际pull的根/题README均为 b9484a599d60e395cafa7258690df32bca330fc2 / 7e2b93d66ee7dc61b0962cd6f2545dceb01daf12。对应agent逐次亲读，root另亲读两次audit和11:40pure；语法/路径失败不计科学结论，不重原PDE。

|UTC|完整HEAD|run / job|用途|
|---|---|---|---|
|11:17:33.298162|313e1f0c46b427ae92f42db6ab40f643689f9b4b|48227060959 / 148254182372|amp energy workflow CAS后真pull|
|11:24:04.621643428|51ade2206b158e6eeaec6a235f163ae6378c6936|48290676432 / 148257942572|global南剩19块频率pressure join|
|11:25:16.514894526|9ed58ddf3060d2b978b2ffa3a8000248860801c2|48291169172 / 148258700328|amp南新high同场频率后验|
|11:26:27.664341506|0a5e4e972e55adb5c795a13cb122b993133e1ae7|48290726169 / 148259351004|matching展开Db路径预检|
|11:30:15.782824146|dac2442cd42d179b3481feecee5ae984636a6af5|48290726169 / 148261594931|matching真实Db/非mean Poisson全成功|
|11:34:51.000090|a951d0c59397b6f091f741ee96ad23afced435ac|48292798097 / 148264359438|root首audit，停在容量查询、未入科学|
|11:39:35.337675|0d3006b6d6bbc2d16d8a71dc3412278f6f0f8baa|48293592909 / 148267104894|root独立47+29门全成功|
|11:40:06.725534|4d452b39b42d0cb791317213f4207bdcc342b3f3|48227060959 / 148267412881|matching附证CAS后真实pull，root亲读|

11:17:36实tree d7dbad2f8cbdf14266253e18ba94ca78a809dd1b、18472/199700974B。root独审11:39:36.386384和pure11:40:08.730348同题tree **0232a40ebc2d31416c450ebc67cfdb8b7422627d**，18482blobs、**199798712B**、余201288B。随后matching附证5594/root正文21427/GAPS净4132/amp正式13027/新帽reader5997，以及本元数据净增另计；约余151111B尚未计元数据，非新tree实测。下一root actualpull须≤12:40 UTC。

[完整北physical首插入7032d706](2026-12-09-e68bc6c3-R624-complete-physical-northern-first-insertion.md)合原root/label/114patch/D₂全部真数据，新源81650d82207a876df04fcb48e206f214157ede63/blob69943d4e19658014d7856f96ad374fccc5e2f1c6的47精确有理门root/global各独跑，Actions48293592909再核。D₂最终源4cea5296/blobfa9d030aa935e18c16a1b49418df8cedc6ef1f83的18+11门也全过。J2^22/24/26全部physical core负余>.1056/1.2547/1.6959，完整双ρ/双角、真密度/固定s缝与同一incident foot全保。
首次audit用partial-clone的git ls-tree -l查大小，触发promisor对象下载，在metadata步骤阻塞；fef469ed只改完整Git树metadata API，11:39:32仅取消自己的旧run48292798097。旧日志无科学核输出，两个source blob完全未改；成功run实际partial fetch blob:none、pull、双规/源码hash、容量和两个核全过。没有用API读tree替代actualpull。

[两翼完整有号票c36241b6](2026-12-09-e68bc6c3-R623-complete-material-pressures-on-both-positive-wings.md)保新北2097 high/原南完整4097 high各自对应center、direct mixed、全K6、真实G1和两帽。[57291e4e南全355频率压力](2026-12-09-e68bc6c3-R623-fourier-weighted-pressures-for-all-southern-material-traces.md)先四块实际成功再只续19，原P4不重解，六核17.175049/17.175049/17.431964/17.431964/.000265224495/.000265224628；art16275959308 ZIP87d659008c1731ef61d8079c21e1cb1e7c21c1a2850719fa6b22c46e69db4288，完整输入/每块SHA在证。

[405bdea6共同355 Bernstein](2026-12-09-e68bc6c3-R623-common-bernstein-bounds-for-the-complete-material-pressures.md)在全部208元5顶点测403×355真矩阵/六权/mean；run48292569137的8片和两join全成功。南148265916572/art16279652859成员ae1dad4d3a5f28b43bd005a7480dfc14d22bdff4644a8c8e724854b3ab734439，北148265916653/art16279611781成员19230805c74f639fd80fa653e3c0c2d8cbe7494db4611f1426ec836e14723654；10条真实pull完整UTC/fullHEAD在正文/各rules。转换矩阵漏一右括号先被py_compile拦住，aaed9f36净+1修后只续failedjobs，全部科学均在整源预检之后。
同原signed中心的35Σ两翼单位平方，原FFT/10档<.000059832/.000069786/.000066278/.000078645；细FFT加足额高试场插值/聚合后<.000053458/.000062368/.000059426/.000070394。未将各23块误重复付同一个source范。完整参数/相位/skew及其余finite仍另接。新南P4两种后验仍弱于旧已证南试场，保旧center和旧真energy，不把新宽上界当实际误差下界。

[固定Dirichlet帽9020eafd→6fe72e91](2026-12-09-e68bc6c3-R628-fixed-dirichlet-polar-source-prices.md)先核原数据/辅助d,A/全部R484回转，再对真实D_b与已知normal中心取24谱/完整4阶余/560谱产品，全部355输出含mean/未知传播。art16277541760 ZIP70e23565604705e26579e15a920eb0e1c8c7dfc8aea219cecbbd034fe20c6872，signed[2,355,3] SHA548171722c4f0ff40c43dd7da4da31d0024d9d539a557ed52a1c9e4aef89152f。两true primitive/两DtN/北η/原normal误全保，cut价2.430166e−14/3.141865e−14；完整G_r1.466416e−13、u H1 7.07237e−9、held H1 7.10479e−9、δξ9.00485e−9，未计七区新测收益。
Db展开同名变量与artifact多一级目录，70d1a444/c4cb9daf按全模块/真路径修复，原失败均未入科学，只续失败job。南mean主价仍是R484 qV→mean行；新的同一height段reader80f2759f/wfb832fb8b保原Dirichlet/零迹Schur。该workflow零jobs的inline pip冒号错误由7bada762仅改block修复，不计pull、不重任何图。七区32包独立运行，11:50已23片、无失败；原四格SHA复用。
