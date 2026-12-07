# 实际 pull 与规则读号：2026-12-07 08:59 起（持续增补）UTC

Astra-exact-e68bc6c3-20261206。更早完整记录见[前H](2026-12-07-e68bc6c3-handoff-before-complete-nonlinear-frobenius.md)及其递归前件。以下每次实际pull都核根及题README；均未变：根 b9484a599d60e395cafa7258690df32bca330fc2，题 7e2b93d66ee7dc61b0962cd6f2545dceb01daf12。失败、仅API读不当实际pull。

- 38ce606e842b6d028cbab2a1e691765f284db35c（08:59:58 global CI）
- 732f2c0e5570eafdbbba8aa7ae10fc4a1143ac20（09:08:36.633293981 root列CI）
- e23553e2136993c736a23bee87bbee2cc4571593（09:17:00.569 matching CI；随后math失败不算成证）
- bf0e41d7e3b8c6e99ef646e7aec135d079c1fce8（09:26:51.6778287 global CI）
- 9b28e81fa8c413c5cfdca3541a3ce7a1462cde14（09:27:35.7021741 matching重试）
- 1f98b4cb636d3d2484ac2546c9d6b5f886ff3901（09:31–33 amplitude原生）
- 0f9efe6fd1cbc1a9a11ad3c79fdbd7058389a486（09:32:11.3415704 matching CI）
- 7fabdf4d0951973a90586183ebf91960c49ad756（09:43:47 amplitude原生）
- 35554a1163643bd941d4f821e3a63ddcd92ca168（09:46:14 amplitude原生）
- 3c8ad44efca5af929498d8395e4ab5118c8f8dcb（09:50:22.9830031 新16模CI；pip失败未计数学成功）
- 881f118cd019796abf7f2d3d87d6427cace792f5（09:50:54.864650047 global原生；root独核两规则）
- e913739243845f1b029c9e31e520910df9999aec（09:52 global/matching原生）
- 55f9bf130e75fbde68e249f15edd4777b13a6545（09:54:49 matching原生；root独核两规则）
- ccdbbe35833072a6780a8c04518ae610025dae37（09:55:12 root原生）
- 20dc9eb8c3039eb9ab3081f1142f56b7075946cd（09:57:13.4884818 matching新16模CI）
- 6b2224d629556615927ed8d8b0a2a46e497340c3（09:57:14 root原生；其后sparse-add旗错与断线不算重播成功）
- 9fd4329f994d210bd5328b015a10f0d41b0e58d0（10:03:28.450017817 新整帽CI，root核全日志/两规/重播）
- 8d9c78e346f2d09e3fc7d4b319bfc3ad7b8b0232（10:12:09 root原生，两规同；解10:09日志CAS）
root09:27/48/53及10:09 CAS均经随后实际pull才重推。继续。

- cc656b89578b99e32c293665ad65e6107bb7ffa4（10:16:23.964821569 UTC，amplitude 原生；两规同）
- 5b78a5e178b1bc91aa3479b7f2ebb2945c3ab2ff（10:25:55.662823712 UTC，global 原生；两规同）
- fbb12321253d7f0cc54f642c587b1e62dc3e2241（10:28:50.496409050 UTC，matching 原生；两规同）
- d7f476efd57f5cb1f4ac92b12e70222555b5c29f（10:29:23.985284770 UTC，global 原生；两规同）
- ca1a934f76733552e881102320b0e17654e1776a（10:30:37.794839034 UTC，global 原生，拒推后；两规同）
- 13f62330b7d74052ba2b31f49f6ccef19014aa40（10:32:17.802865498 UTC，matching 原生；两规同）
- 23ea4d0075b2e16fbf22a723d4671dcda0d473eb（10:36:24.337195890 / 10:36:35.978155251 UTC，global 原生 / amplitude 新CI；两规同）
- 9cb63b593dce09bd98a1c37af9bb8d071c41fbd9（10:44:13.946985267 UTC，global 原生；两规同）

后续实际pull（同两规则）：
- 0da869c7162652d666e408e4286c67f2ba959fca（10:48:11.147054311 UTC，global）
- c6ba3a5bf4195cd966826a455b170fdf73f0770e（10:50:01.226351082 / 10:50:09.124930913 / 10:50:31.040031368 UTC，amplitude CI / root新浅clone / global）
- 8719f219461153c3e6b2a1e4e4fda77e1d6843f8（10:51:10.745394271 UTC，global）
- f9497070dc7ea41ccf6a4214222239724baf3128（10:52:58.687050615 UTC，global）
root本轮H CAS拒推经10:50:09实际pull后重推5c5cd523成功，open dcd3c216、log 7fcbae5b同步。新浅clone以前的普通partial clone磁盘失败不算pull。

## 11:00 后的实际 pull（两规则同上）

- fb93e61d5d5b80addabadfef94a27484092a48ea（11:01:22.501346949 UTC，root新负Newton CI）
- 2405b55a782bdd0e2ae4d820ee5d36d5f1de1d92（11:03:00.086121023 UTC，同CI结束）
- c40d4384aea4d007a2e7f8e37e33ca9e93ec10d1（11:05:57.147948112 UTC，global）
- a0dcc21f056bdec7e477707ae46dbc9977927a2e（11:09:37.182895 UTC，matching新十六模CI）
- 76a285fe993442ad1231f6ebce78da67393e7d35（11:17:53.122111807 UTC，root新较大cut CI）
- afc1353497f0d0c9ec1cfea7f865f22470654e34（11:21:58.702718084 / 11:22:03.810018831 / 11:24:07.488686395 UTC，amplitude / global / root原生）
- d10d2c20c15f599d0ef0d96e1ee9d0a478b8e3b1（11:41:53.566741067 UTC，root新物理脚伴随CI）
- 8e4a6dd4ab6ded709a77e89a587759a9063a3123（11:43:30.691237142 UTC，同CI结束）
- 53f7d681ecb2902b507e72a223a0e6d4845ba666（11:53:23.907483156 UTC，amplitude新signed-edge CI）
- 626b440c91d6baf1abb460a8977a8a94c77274e2（11:58:56.4224240 UTC，matching新P15相位列CI）
- c09206e2b90d0b4ab4639a094c269039249b5c66（12:00:02.739836254 UTC，amplitude新实际残差CI）

root11:24前先前空no-checkout浅树没有用户文件，仅有不完整clone索引；磁盘满使修index失败后，仅移除自己的未成clone元数据，再以真正sparse checkout取得两README，11:24实际pull成功。其后11:42/12:00/12:04执行器502均不算pull。11:19 API限流暂停后11:25:15探测恢复；不以失败写入当成推送成功。amplitude12:02:31的新workflow拒推仍等待其后真正pull才重试。

- 1e394ea592d326a05f52dfaf45d9284d06ed57f8（12:03:18.028326457 UTC，root新单相位伴随CI）
- 20e9a120bafddf69d4ec83805735e7837d535be5（12:05:53.167450200 / 12:06:25.298632858 UTC，root新相位CI结束 / amplitude新CI；两规同）
- 43b77901e0454863e33efa2eec4d97baaf104ec3（12:07:47.943062138 UTC，amplitude新物理低trace CI；两规同）
root独读47816097478/job146618540807全日志，实际128/256相位design通过；其物理输入重取既有缓存，不复算旧证明。amplitude12:02拒写已在之后真pull后重推21b3fef7成功。

## 12:18 后的实际 pull（两规则同上）

- da57bc294863e55ef94155bb6f16998433d5057b（12:18:18.330734357 UTC，matching；两规同）
- da57bc294863e55ef94155bb6f16998433d5057b（12:18:35.950058400 UTC，amplitude；两规同）
- 43b4acb70d4466a351930ac102ff5479dd6bedba（12:19:52.891377699 UTC，global；两规同）
- 1888066eb756eb0e40deeff086660fd7b2359202（12:22:24.091073103 UTC，root；两规同）
- aa6638c8d9fa825d6920a6ccc2bc9a9b5abd0305（12:31:20.479037350 UTC，amplitude；两规同）
- 3ed9514f38f6770acf536815d820167f86824e12（12:35:30.550394581 UTC，root；两规同）
- a98da14853a798addc9685c711924dfc649ad1f3（12:38:05.750977989 UTC，global；两规同）
- de7663bdce7528a1b55e68ccf4ccc52e937671fd（12:39:52.125072235 UTC，global；两规同）
- 4041ff9adfe0f67ebbbdd0d1acf35a256322a195（12:45:34.191484268 UTC，root；两规同）
- 70a464b4ce80b77e640bdda401e7e5791bc7b083（12:49:47.315416553 UTC，amplitude新CI，首worker数学失败不当成证；两规同）
- f98cc9f7df7b8f8fcae933d00df5a057eecd1915（12:55:31.928813128 UTC，global；两规同）
- cd7cbc4aa9114966c440538983400ef5c4ed3535（12:59:37.654839276 UTC，global；两规同）

root12:18持久树index磁盘满、12:30 tmpfs路径被host重置、12:42 patch断线、12:47 sparse add旗错与额外blob磁盘失败、13:08/13:12执行器502均未记成pull。12:51 root-live status干净；恢复先缩回两README及精确源路径。global12:42:57 GAPS CAS拒后经root12:45真正pull，再推7819d511；amplitude12:27/29拒推经12:31真正pull再推。继续。

- 89037f6883cf6d7ce6cf9e35596d7782188b3167（12:54:19.265961379 UTC，amplitude新25模修正CI，双规同；本次首惯性严格成功）

- 3294f7c75b7178c1808f7844199048df529bc600（13:18:29.918503239 UTC，matching原生新partial；两规同）
- bd4430f3c0a62d422701e6e480ca98af0d4eaf37（13:19:31.850897029 UTC，root新tmpfs partial实际pull；两规同）
root13:16先缩旧sparse在index写入时空间不足，未执行到pull；改用独立tmpfs partial实际完成，不动他人工作树。


## 13:17 后补录与恢复（两规则同上）

- 302dd26c8d08767dffe734b8d354196470799544（13:17:33.790742789 UTC，amplitude 原生）
- 80148b31a42d5c2430762ec74c1f249ae25a395f（13:17:47.650204448 UTC，amplitude 新25模高精度CI）
- a58bfeeb9d7aa80f7af28f4f80219e79fe9a5120（13:39:29.227007647 UTC，root 原生；root-only cone+sparse index）
- d6c1199b02781b088884554c945b2f98285dcaea（13:45 UTC，global 原生）
- c68a41badcdd143de860dd73a6ab623ebf8eb193（14:02:26.375330167 UTC，amplitude 原生）
- de581532a83a8695e6cd724effc44c038b2eaca1（14:02:56 UTC，global 原生；解其13:54:25 CAS）
- 9e7d5080dc83d50426348b603593de00e0696fd8（14:08:38.110397318 UTC，matching 原生）

root13:37用独立tmpfs index压缩持久root-live稀疏索引后真实pull成功；14:01仅撤16份已main的冗余历史指针暂存。14:02–03 pull取得origin/main=c68a41badcdd143de860dd73a6ab623ebf8eb193但index写满而失败，14:06–09替代index流程又在promisor blob/index-pack写入时失败，二者均不记成功pull。14:15环境offline，继续V8新计算和API短文本，不改写失败事实。global13:54:25的CAS拒后立即原生pull曾502；直到上述14:02成功才重推。19旧整份日志/交接副本均换可准确恢复的a58bfeeb历史指针，未删除任何数学或独有输入。


- 712eb30f229e7d04c35fee05e889e3dd44d94bf1（13:53:12.818541858 UTC，amplitude 新25模响应CI；原时钟未排序导致其后数学失败，不计成功响应）
- 48543ac9bb6c158f83c57cd318d532c8d0aec2d5（14:24:22 / 14:24:26 UTC，root / global 原生真实pull；两README同）

root14:23对results.md误用手抄blob SHA导致409，当即原生pull已实际成功，14:24:51.446146再核HEAD及两README blob，持久树干净。该错误不是他人的内容被覆盖。磁盘恢复399MB，后续回原生commit/push；本次也解除global14:19:04 GAPS CAS后等待。继续记录每次真实pull，离线失败不替代之。


## 14:22–15:02 新实际 pull（两规则仍同本文件首部）

- 775c2d49c62ef7d4f7260884dfdaed195c04cfc8（14:22:51.023299056 UTC，amplitude新CI）
- 0a15dedccb64e2251e3f653d28538525c608ab6d（14:26:57.399674848 UTC，amplitude）
- 451c9ea1e403cc42b0099615b1ff5b327cea72df（14:30:39.405756 UTC，root原生拒推后pull--rebase所取remote；实际读规则的rebase后HEAD=6686fa1cb20387158d72835c90dfa1e35eb1b894）
- 7e15892d6881e01fd6d0d5c90b3bc57968382eca（14:31:28.236151 UTC，root再次拒推后pull--rebase所取remote；读规则并成功推送的rebase后HEAD=f759afaf48ca50b2304e4b8d3ad4a63435a1c3a1，push于14:31:37）
- 59aceacfa718a709b32fe270c4f4d181432f4517（14:53:46.194517047 UTC，amplitude；解除14:50:45 CAS，立即原生pull的早次502未计成功）
- 6e26749217f7379e450de67f2356d13988f85371（14:55:30.713518 UTC，root原生）
- 1225a6a9762407a9e0d1ce113970687fe55577bb（14:55:55.522580167 UTC，matching）
- 4b59dc42931955ed23a83f814a7064bb6f7102ac（15:01:23.627471786 UTC，global）
- 8041c32a19fe83eaced76afa9f604c5370e085ee（15:02:06.966819136 UTC，global新CAS后的原生pull）

每行真实pull后均比根b9484a599d60e395cafa7258690df32bca330fc2与题7e2b93d66ee7dc61b0962cd6f2545dceb01daf12，无变化。root14:58四源写出后git add遇磁盘满，未产生新commit/拒推；同四源随后以根§8离线文本通道补推。15:21执行器仍502；15:21:32共享GitHub quota403后暂停API，15:25单probe恢复且根README blob未变，这不是git pull。全稿及新数学保留在可用V8，恢复后补实际pull。没有把failed pull或failed math作成成功。


- e6cb085e8b8f758d65b1284b9c584da52d8f5c47（2026-12-07 15:41:31.065099 UTC，root新纯规则CI真实partial clone后git pull --rebase origin main；run47857140955/job146761050115）。两README blob完全同上，差异空。新增课题外.github/workflows/exact-nearby-e68bc6c3-rule-refresh.yml仅执行真pull/规则差异，不重跑任何数学；源提交e0897893281a3c19c023cad1d6dd3bb5ea7eaa1a。此pull解除global在15:38:51前及amplitude15:39:28前后的CAS等待；各自即时原生pull此前502不冒成成功。


## 15:02–16:26 补充实际 pull 与恢复（两规则同首部）

- 94193b6055016d0d2575845c2ad10dd90f73ea2a（15:02:50.781720592 UTC，amplitude split-nodal/zero核）
- 237aa91be29a0f702e823a825b3f506737990b45（15:48:18.424919678 UTC，amplitude原系数半径分解核）
- 01bdd1103549416f85748655422890d59698ee86（15:48:56.971162 UTC，root纯规则runner实际pull--rebase；run47857140955/job146766438384，解除global新CAS）
- 4ba23f06772a4276d3d8c039f539013c5ae00a46（15:52:46.381184 UTC，global同纯规则runner；job146769199506，解除再次CAS）
- 41f7dcf11935e3d2e3be9bf457e5484c4dac76c8（16:03:39.385243874 UTC，amplitude新Q136四片最后一次pull；已成输出宽度不改善，不重复其成功计算）
- 66f0a89ec441a263441b53a94d680ab11e4e8d19（16:05:02.159431297 UTC，matching新exceptional向量设计；run47861826352/job146777655373）
- 74c3c116ddb32dd5ca3b33e376af522a7cd0b51a（16:20:55.014665552 UTC，matching原生独立浅树）
- 82584220837816a02ab54ee3a03e1eb2d113c0a4（16:23:54.846927880 UTC，amplitude原生新partial）
- 82584220837816a02ab54ee3a03e1eb2d113c0a4（16:24:46.146802195 UTC，global原生）
- 1a0d59c987caac3067a1da3704b2b6e5f7a1529c（16:26:44.955098 UTC，root持久root-live原生pull--rebase，fast-forward自6e26749217f7379e450de67f2356d13988f85371）

上述每次真正pull后均核根b9484a599d60e395cafa7258690df32bca330fc2和题7e2b93d66ee7dc61b0962cd6f2545dceb01daf12，无规则变化。root恢复时先逐SHA256核四份14:58草稿正是已main内容，再原子移到自身scratch备份，恢复两个tracked旧文件后pull，最后status干净；未触代理树或旧未推autostash。16:21:59–22:03 shared API403后各线暂停，16:28:58根单probe恢复，根规则blob未变。16:27后终端再次offline，继续保留V8稿和必要API小文本，不作失败pull记录冒成功。


- c8d26c5758ff228cc3f938c24bf0eacd7a4338a6（2026-12-07 16:50:32.344377 UTC，root纯规则runner真实partial clone后pull --rebase；run47857140955/job146811492165）。两README仍为根b9484a599d60e395cafa7258690df32bca330fc2、题7e2b93d66ee7dc61b0962cd6f2545dceb01daf12，已读完整日志，差异空。解除amplitude 16:48小validator CAS；该拒推后的即时原生pull先遇502，失败未算成功。


- deebdb607457d102bc31735dc543a1cc61d7af19（2026-12-07 16:43:25.205458469 UTC，amplitude新精确Hermite后验链真实pull；两README同首部，代理已核）
- 78c75d1011b9748b2c4be9df13d043e24c393121（2026-12-07 17:09:01.110480 UTC，global重启纯规runner47857140955/job146824848264真partial clone及pull--rebase；root亦读全日志）。根b9484a599d60e395cafa7258690df32bca330fc2、题7e2b93d66ee7dc61b0962cd6f2545dceb01daf12均未变，解除matching17:04:13 CAS后ab6d3c958144c85aa0e63c10839b3893ac51a40a补推；早次native502未计成功。

17:16:30起同用户共享API403，17:22:06 root单probe仍403，native亦502。继续V8推导、保留源/证明/文档待恢复；没有因完成job未读输出而声称数学通过。

17:32:47单probe恢复，根README blob仍同首部；17:33 native仍502。恢复probe不是git pull。继续补推保留的新证明和文档。

- 6aba1d52c0169746577965f00aaefa5030fdd6aa（2026-12-07 17:12:42.005699735 UTC，matching宽C/正翼新科学CI，代理已读两规未变）
- 69fb6693d12b13b70b4a4d616f5759c0cc64e47a（2026-12-07 17:22:07.304612699 UTC，amplitude真正P24后验run47877745140/job146833892368，代理已读两规未变）
- d1bee39c7702eab181f5e79d5e215a08fdf4397e（2026-12-07 17:35:19.132864 UTC，root纯规run47857140955/job146843726994真partial clone及pull--rebase；之前dba28494d2d80efef9ca36fc613f665e046291b8）。两README仍根b9484a599d60e395cafa7258690df32bca330fc2、题7e2b93d66ee7dc61b0962cd6f2545dceb01daf12，差异空，日志已取。此为root 17:34 ledger CAS被拒后的立即原生pull遇502、转纯规runner的真实成功；现在重推，失败不记成功。

- 03d68ca40c8be3f889263463c55f476a48e12e78（2026-12-07 17:45:21.966047 UTC，root因log CAS即时native pull502后，纯规run47857140955/job146850826982真partial clone及pull--rebase）。根b9484a599d60e395cafa7258690df32bca330fc2、题7e2b93d66ee7dc61b0962cd6f2545dceb01daf12，差异空；root取完整日志后重推。17:44的未成功写不冒充已推。
