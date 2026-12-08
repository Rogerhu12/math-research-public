# q151 力学计算记录

会话：Mech-q151-4f20805d-20261202。模型、几何、材料与验收门保持 REPORT 的定义。已通过数值直接沿用；受理试步、工作流完成与物理收敛分别记录。

## 完整历史

[截至440的完整运行记录](https://github.com/Rogerhu12/math-research-public/blob/18f73cfe9148072916eadae6cfd4f37a2f58b614/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md)，20169 B，SHA-256 `3a71a9b9ce3af389d50984b81f65f359fa25dae57f73d777797b75c40c72b61d`。该固定版本保留更早399及1–227批的原始记录链接、失败、修复和各批来源。本次将历史移至上述不可变版本，未删除数值结果。[当前缺口](notes/global_4f20805d/GAPS.md) · [报告](REPORT.md) · [复现](REPRODUCE.md)

## 440：接收438原JSON

运行47937256271／job147041178769直接从438物理读回ZIP16105928985（25340 B；SHA-256 `29076abf9929996f00e03dc086db851083911e9576642ce7799a9117632ce688`）取四个原JSON成员。它不做新材料积分或平衡。四个成员与索引登记逐字节一致，三案均完整读档，旧受理历史为新历史的精确前缀。[接收原件及来源](results/runs/47937256271/extension-1-receive-four-original-438-held-field-json-members/output/)

| 原395物理案 | 当前已受步／主残差 | 当前未判试点 |
| --- | --- | --- |
| H150 .2 mm，软指／自由295° | 4／2.0692869072×10⁻⁵ | i4两短步，192/2218均匀块，余2026 |
| H150 .4 mm，固定／自由75° | 32／正权8阶7.7677411593×10⁻⁵ | i32整步，219/2218，余1999及30矩形 |
| H150 .8 mm，固定／自由50° | 13／正权8阶7.4241930574×10⁻⁵ | i13整步，2175/2218，余43及51矩形 |

三案都未过2×10⁻⁵，没有新增独立源或公共面网比较。原物理运行仍是47872223732，源码fc5b9b185a183d7d149b618a6ce1859316ca4aed；源/脚本/参数及ZIP身份见各当前JSON与441参数。旧3／20／9步、672／813／360块只作历史，不再作为新续算起点。

## 441：实际断点续算与411邻角纯读

三个具体作业分别为 [H2](parameters/contact_H020_soft_free295_paired_material_work_and_measured_projected_residual_directions_4f20805d_job.json)、[H4](parameters/contact_H040_fixed_free75_positive_steps_from_measured_projected_residual_secants_4f20805d_job.json)、[H8](parameters/contact_H080_fixed_free50_positive_steps_from_measured_projected_residual_secants_4f20805d_job.json)。400先完成H2原i4的两个短步；之后使用已登记的成对材料功。407先完成H4/H8原方向及原Armijo判断；后续方向才使用同积分规则、同算子、两端实测总投影梯度割线，最多近四个样本，不将旧shell-only secant_y冒作总梯度。空间、约束、材料、接触和验收门均不改。

[411两邻角纯读作业](parameters/read_H080_soft_free_two_local_neighbour_fields_after_the_411_continuations_4f20805d_job.json)读取实际275°／265°原档16112836014／16111977113，477108／477303 B，固定源661bde743a4a539f6dc70f454660de14e2bdf351、运行47884930542。两个原数值步均失败，ZIP和清单已保留；先核保存场、当前试点和停止原因，不据失败推断没有可用状态。265°是同一已验270°母场的局部卸载，不作整圈返程。

本批恢复冻结400、407、414脚本的原字节。已完成启动来源307–310及313改为不可变原件指针，由现有恢复器逐字节复原；313两项科学作业成功，其内部可选引用审计仍未核实，314原件保持。440运行检查点也保留完整固定原件。另将八份已完成操作／运输恢复目录改为固定原件指针；恢复器先按大小、SHA-256及Git blob恢复这八份目录，再执行原有记录校验。数值JSON、CSV和PNG不因容量整理删减。新恢复入口已作静态审查，实际八件恢复待本批CI验证。

## 仍在各自断点计算的其他局部场

| 工况 | 运行／job | 已绑定起点 |
| --- | --- | --- |
| .8 mm软指同步90° | 47907403362／146935583633 | 7步，i7的1915/2218块，之后细自然Gram |
| .6 mm固定自由80° | 47914206687／146959627476 | 原step0，8192成对功和梯度3333/4436块 |
| .8 mm固定同步返310° | 47917888063／146972788952 | 2步，i2的2011/2218块，之后三列细Gram |
| .4 mm固定同步返105° | 47929301429／147013192377 | 13步，i13的1135/2218块，保持原自然度量 |
| .4 mm软指自由270° | 47937256271／147041178806 | 1步，i1的759/2218块，之后细自然Gram |

它们独立续算，本批不重复启动。新结果必须先读真实档案，核同场主余力、独立源和公共物理面，不能由已受步数或工作流成功推定收敛。604控制峰值图、30°M15及90°M17同厚净垒均沿用已接受结果。

## R132规则核对

实际双仓部分检出与main拉取：公开2026-12-07 22:38:27.970736 UTC，私库22:38:36.399208 UTC。公开根/课题/私库根README与上次全部相同。[原始回执](results/runs/47761635857/extension-29-rules-refresh/output/rules.json)，1548 B／`9b036cd096568d3b202df54a2b42b562afae5d3ef7db5cb105ebe2fff0b115fa`。每次真实pull后核README；按不超过一小时继续拉取。

## 442：两邻角原生续算与下一轮纯读准备

441纯读完整核验物理411两ZIP及实际成员：275°当前五候选1184/4436、局卸265°3616/4436，均因270分钟到时保存，主残差约1.77477未驻。实际纯读来源固定ab123bcb3bf62b284c897526260e2738b2145af6、run47945496889／job147069936468，输出见[results/runs/47945496889/extension-1-read-H080-soft-free-local-neighbour-fields-and-current-material-trials/output/](results/runs/47945496889/extension-1-read-H080-soft-free-local-neighbour-fields-and-current-material-trials/output/)。原物理plan路径、SHA和worker不改，仅追加各自恢复回执及SHA；当前积分G5/4096、2环/块，剩余3252／820块。无新驻点、终场源或面峰，604图和已接受数字不变。

本次同时保存400（19773 B）及407（13816 B）纯读脚本和未绑定模板，425（8825 B）沿用固定原文；均不在本次计算矩阵中启动。400读取成对材料功、旧短候选及已受场；407读取总梯度割线来源，并从实际measured成员辨认此前已完成的候选，不能把小表省略误判为丢失游标。静态契约已核，运行验证待真实新归档。

441实际恢复日志记录8份旧目录、7804份登记原文、514个所需固定来源、当次取回3个，数值重算0；四个恢复准备步骤均成功。

## R133规则核对

公开／私库实际main pull分别于2026-12-07 23:37:47.142688／23:37:53.210418 UTC完成，三份README均未变。[1548 B原件](results/runs/47761635857/extension-30-rules-refresh/output/rules.json)，SHA256 `8337b26a83692b262a3a11c7bf048405517773d9d5ff6a0fc6ad0a3b02eeabbf`。下次实际pull截止2026-12-08 00:37:47 UTC。

439返105°纯读取器也已由固定390原文恢复，源码4783 B／`538c9a8b6981ffbb101b9658b627649edecbdf595cae4288a69937c16491fba2`；仅把前置已受6步／方向i6／游标954改为实际13步／i13／1135。对应模板1773 B／`4c6f5ad7336070d0446b3b401b299f5c985f7e1a49d041999a592ff40c82cc88`，归档仍为空，未启动。

## 443：保留固定原文，扩展小目录恢复

为十个在算局部场预留结果空间，再将八份已完成的进度／材料块索引／计时／原生环境／绘图与坐标传输目录改为精确固定版本入口。八份原文共449426 B，全部位于固定1256228ff0ef0bd5dffff5566b4d5afb287d76b3，整读后字节、SHA256及Git blob均与442主线对应原件相同。原八份恢复名单保留，新加八条固定白名单；路径、父目录、文件模式和三项摘要的核对逻辑及原数值记录校验器均不变。主线不提交恢复出的重复原文。新十六文件流程尚待下一作业实际验证；441的执行证据只覆盖原八份。

442两邻角续算运行47949211849，265°／275°作业147082632152／147082632315。00:02:35 UTC前275°恢复步骤已成功并进入计算，265°仍在恢复准备；没有新场结果。R134已提前触发（原规则运行47761635857的下一次尝试），实际pull回执待读。

本批唯一作业只编译六份固定纯读Python源码，不导入或执行模块、不读取物理归档、不积分或求平衡；其准备步骤实际运行新的16目录恢复。编译通过只能说明语法可编译，不能代替后续真实归档的来源和数值核验。

## 444：443实际恢复、编译与R134规则回执

443运行47950665660／作业147087679309、源码提交d55fc50ddfbc378d604e223346b1d7d6e5a34e35，准备与执行、发布步骤均成功。00:15:36.5186502 UTC实际恢复16份目录，验证7807份登记原文，所需固定来源516个、本次取回5个，数值重算0。六份指定纯读源码逐个SHA匹配并成功编译；物理归档读取、积分和求平衡次数均0。[1867 B实际编译报告](results/runs/47950665660/extension-1-compile-six-pure-archive-readers-after-sixteen-catalog-recovery/output/pure_archive_reader_source_compilation.json)，SHA256 `ec04b4e83b5adea14b78c630b4319e357023a5a2e7a6c4199a126174a8c66f6a`，固定38fbb289bbcedf327f7dcf2815bc0b7fe1e0bcd0。这里只验语法，实际新归档运行仍按各自读档作业验收。

R134的较早源码作业发布后，以及443发布后，主线16份目录均逐一按字节／Git blob／文件模式核验为小入口，总9176 B，恢复的原文没有回写主线。记录数的新增按本次实数报告，不套用441的7804／514。

R134为run47761635857、attempt31、job147085046948；公开与私库真实pull分别于2026-12-08 00:07:33.115513／00:09:27.460832 UTC完成，三份README均未变。[1548 B实际规则原件](results/runs/47761635857/extension-31-rules-refresh/output/rules.json)，SHA256 `9c0959283be8fd1d2fc557bcda6e9b0a40697c587ba3252f6a1b115482b3481f`，固定f2b570a9782a0a47d415ba0207f46efa1693f231。下一次真实pull早于01:07:33 UTC；计划00:35 UTC提前触发，为实际恢复和网络退避留出时间。

00:19:37 UTC核对：原八个局部场及442两邻角均已通过恢复、数值步骤仍运行；尚无新终场数字。本次不改计算矩阵，不重启这些作业。

## 445：读取432软指同步90°实际归档

物理run47907403362／job146935583633、源码b7c76a2eb4d9e24f40982cadca655e49e7c7d980于2026-12-08 00:41:41 UTC到时，实际异常为`TimeoutError: Saved chronological field or unfinished same-control candidate`。数组保存、回执记录和发布均成功；ZIP16119479621、1003497 B、SHA256 `a854aac7b304da49935e22c0f0d09054bb9b4d1ca0f5ff793109a2c686f3235d`。本批[纯读入口](parameters/read_H080_soft_sync90_actual_field_and_fine_gram_search_after_the_432_continuation_4f20805d_job.json)以已经编译并核源码的425 reader读取该真实档；绑定原432参数与作业身份，旧7步／1915块仅是输入基线，下一场及剩余游标以实际纯读为准。

若实际primary已驻定，先核四源和三面是否已齐；425的无需新方向早退不能替代未完后处理。原H8 native可用原plan和新签名恢复回执续材料源，前提是精确原REPORT已可用且同场身份全匹配；已有面按同场同网格复用。现在未据假定状态派发物理续算。

R135为run47761635857／attempt32／job147102885956，公开／私库实际pull于00:39:30.534782／00:39:33.941234 UTC完成，公开根、课题与私库根README均未变。[1548 B回执](results/runs/47761635857/extension-32-rules-refresh/output/rules.json)，SHA256 `3845808c60faea65061f4f262182b9f48b8db85f515a349a5a1ffa1d9559dda4`，固定7eb03c81dd6a9e18e0a7adce4c2bb6ffc1383423。下次实际pull早于01:39:30 UTC；计划01:05 UTC先触发。

## 446：H080软指／同步90°接续12步实场与1979块试点

445纯读运行47956759518/job147108633208成功，固定回执提交a42af70331bd5f57ad3a39b3487a2d9e66f69cbb。真实432 ZIP 16119479621（1003497 B，SHA256 a854aac7b304da49935e22c0f0d09054bb9b4d1ca0f5ff793109a2c686f3235d）在270分钟到时保存，原件与恢复清单逐字核验。当前读数：28596 B/5561a715e7f67ac2542d857c2e2679eff75945c3eb08c058955b8320694a3ed5；恢复7046 B/862d40e9792f7a04dfc8f613501c564386a2799b2e79cfc84c2509b6374742bb。

受理前缀从7步续至12步；主源g5t512_rect8余力0.0007706353492259397，未过2e-5。当前膜／弯／总势为0.0010436769938851338／0.08972574342807503／0.19070508124882793 J；每指9.980996835028341／9.981206038136657 N，幅比0.11076779091076264。这些是未驻迭代响应，不替换已受整圈峰。i12整步已实测，短步alpha=0.3586090584958998的均匀积分1979/2218，尚余239块及原矩形源；终端、独立源和新面峰均未产生。

446保持425代码21840 B/184a1ac6161fd9bc39219b08fdd496f4e2269482cf46dccfe111ab4040f40f75、原基底和材料算子；参数只更新continued_archive、continued_receipt、continued_restore三个字段。只重启此已完成任务的剩余搜索，其他九项仍在运行。R135两仓实际pull与根规矩核验已完成；下一次实际pull须早于01:39:30 UTC。

## 447：读取434成对8192与435三列方向两份真实归档

GitHub REST于01:14:09 UTC限流，01:24:48单次退避重试仍受限，01:35:43恢复。其间没有取消或重启物理作业；公开页面无可取信息，终端一次只读探测仍不可用。R136两仓实际pull分别01:06:16.676115／01:06:20.976817 UTC，根README均未变；原回执固定5f03353ca00a34622c1918a9e6c4b998a3d2149b，1548 B/f636f3e406646b9d5d854473360ae04619c228a4c556b67501ebbca5715a9109。R137已只重跑规则job，不涉及物理重算。

434（run47914206687/job146959627476/sourcec80d46380b2a0b19d3800e6a66326ec8d31bc46a）于01:16:23到时保存；实际ZIP16123084372为6391056 B，SHA256 9422a52f5f996f295d2d3785c17cfbe8d0f1efd2c21463c96986f5cc42a91967。435（run47917888063/job146972788952/sourcecd013d877a26c83f21720408be2d3897b97787d9）于01:37:07到时保存；ZIP16124282255为1718866 B，SHA256 1f992a5e9aa4cf0fba13a2797b0ce47a44f4ea899a943765e6b9eb98bd10bf04。两者归档与回执发布步骤均成功，大小和摘要由API与上传日志交叉核验。

447分别用已编译的379与435纯读代码验证外层job/参数、已受前缀、当前场和材料累加器。未从超时或调用栈猜测新增受理步、驻定或面网通过；REPORT等待实际读数再更新。H6若有新受理步，下一次物理接续用6524恢复accepted.json与NPZ成对指针；源、面已完成时直接核验，避免重复积分。H8软同步仍在446原425作业中，422的H4专用采样器不移用。

为保持根规则要求，HANDOFF精简到10KB内，细节均留当前及固定提交的checkpoint。442、446两份已发布的纯调度checkpoint转为精确不可变引用；不变更数值、图、源码或物理阈值。

R137实际两仓pull已于01:40:18.254779／01:41:59.043304 UTC完成，规则未变，回执1548 B/06b32f6e41cde4006543cb2ebd48d39e07cc34f80dae83c067f41120dc96dc6a。另将四个已逐字核验的旧记账目录（共318263 B、580原登记）改为精确Git位置指针，净回收315972 B；恢复器只加四静态签件及16→20说明，原校验逻辑不变。20目录的实际恢复由447两项准备步骤验证，当前未预称成功。


## 448：实际场接收、独立源接续与恢复一致性定位

447两项纯读已成功（run47965379183，source9100747d01d40fadc4b83288c7e5270352b5a05a）；H6 job147137870406、H8返回310 job147137870514。准备实测恢复20份目录、7817件登记原文，526所需固定来源、本次取回15件，数值重算0。

H6的434归档已接受成对功首步，x=d83ef1e81d1b85f29f07a8bcced6c62e5e06d5624a0c4287d5db08ccb9bd3671，G5/8192余力8.124101155847779e-6通过主门槛。膜／弯能.005989796193929178／.1394842430272665 J，每指8.33378250167／8.33378250186 N，上矩+.12900328147754586 N·m。独立G5/4096只完成3040/4436，G3和面网未出。实际纯读13450 B/6baa76d7aa137119587c8e10de71e432ef415aae3743cb28d57f9fc5ad6056be，固定83a90f1194fc1df4c95382dbfab2c9440c18a7de。448用原6524入口恢复accepted.json及NPZ，只接原场源与面。

H8返回310°的435归档已受四步，余力2.1515516839623058e-4仍未驻；每指13.2707663066／13.2656087856 N，合矩−.40436521575 N·m。i4为已保存细三列方向，α1候选已1997/2218块。纯读21575 B/bebb52074884eaf388340f584c2ce0580d7c4d9fa5fe8aefbeed87fbd6dad5a4。448只更换435参数continued_archive，保留原marker；后续纯读增加447的previous_receipt核四步前缀。

H4固定／自由75°的441数值步骤成功，ZIP16124265088完整11302318 B/2b66c5694ccf3b19b45dd55eb66665a401baad89e4b6f40c2aa33b607dcb0eaf，但原发布因树200198649 B被拒。448用既有407纯读单案直接接收实际档，不重算；在实际接收前不推断收敛。

446的H8软／同步90°于01:12提前失败，错误为Different restored fine proposal model。432与446的W/A/H0及新三列Gram块哈希一致，首次可见差异在WᵀH0W及保留壳块；后续BFGS不会反改先记的哈希。旧12受理步及1979块仍采用432/445原件。先做真实方向NPZ及冻结矩阵预检，不放宽哈希、不替换旧方向；尚无新受理步。REST限流已恢复，按已知run合并读jobs；不使用被拒绝的每workflow列表URL。


## 449：预留后续实测回执空间

448已推10dc568f5f8e3d37cfcf138b37355ecabe0bdead，实际run47967771270；H4纯读job147145854933，H6源/面job147145854943，H8返回310接续job147145854972。02:04 UTC均在环境准备，未提前写数值结果。另八件固定原文目录已由独立读取核原字节、SHA256、Git blob；根在当前a1d0b86dd01bd2a3b676d0f39c3be0b7104fba2c复核元数据。目录替换回收471182 B，新增恢复源码2796 B；正文验证逻辑未变。28目录实际启动核验尚待下一作业。448完整checkpoint保留在其固定提交。


## 450：H8原方向与冻结模型预检；H4实场接收

448的H4纯读成功，当前回执固定877504a4999b6f36a8ca120ed2db9c7594b6dd4b，29217 B/50808ec10da8034ff5c34a7d225c3ed9051099c9912a4ef679a9762c3912170b。末34步四个正权材料源均驻，最大余力1.9910899976801966e-5；两张面网完整，尚待纯算术汇总空间及逐量门槛。没有重复441数值计算。

448的H6物理job147145854943于02:11:13结束：已到恢复链的physical_parent读取原母档15670344876，HTTP404；没有新增材料工作。当前434已受理场及3040/4436独立源仍保留。448上传ZIP16125619413，6388990 B/491deea9d9ca0137da3f1450874dc14b28da76ebbb1e2a92b3c514e5232c4547。将核旧cycle.json/states.npz的精确保存副本，不变更原场。H8返回310的448物理作业仍运行。

450预检源码18091 B/4f40e89041674a4abec1bb4ff12e7895b5afe2aaaffd3a3d21b621ef5c3fcbb8，参数1001 B/70b564f7e6645bb04b5e1d30f8c98b95412fa5bd5b3feea9cb9e8cf8de3b41fa。先逐件核真实432 i12方向、原alpha和1979游标；再将原native.next_space截于frame/operator校验后、材料measure前。缓存未命中、材料积分、求平衡入口阻断并记录原因；不放宽旧四矩阵哈希。最多比较默认/Zen、1/2线程和四种C/F布局，子进程在导入NumPy前设置环境；只有四hash齐中才保存P、对称H与原未对称H，保存前重复核P和H的raw。实际workflow已核线程1、未设CORETYPE，候选配置不是失败原因结论。当前只做静态审阅与哈希核验，实际解析/捕获结果待读。

R138已于02:10:23只触发规则job重跑，新job147148800157（run47761635857/attempt35）；实际pull及README结果待读，R137到02:40:18.254的期限仍作为当前约束。


## 451：H4末场三比较、H6归档清点与返105°实际读档

H4固定/自由75°末34步的四源16量×4条相邻边，最大相对差0.00006960266171312115%；同场48×512→96×512的11个面网量最大0.31404533319661426%；原1821与末1824空间在共同96×512网格的内面峰差0.00007107005214120583%，三项均低于2%。当前内峰0.006152313624414043，旧值0.006152309251961542；q相同、u相差π，比较各场全局峰。16个零分母全部两端精确零，仍记null比值。独立JavaScript已实际逐量计算；本批标准库Python重放须读真实输出再记运行成功，不做新积分。脚本12735 B/7bee13036f734acc99ffb727351964e5e3d29619782659c340a15f0cec52eaf1，参数1642 B/f551fd81cb010474736b750712413d3cf3eb02b0c4f760454b2ee06ffdf954f2，预期JSON14666 B/989e2187925ecf804f27712d240ff8e21dc84b870df0d63e6dd6128dc07738d9。本点结论不替代整圈各门槛。

H6原145状态归档15670344876已不在原run列表，原Git目录无states.npz；cycle.json的原564003 B/Git blob01c51db7231cae922d9a84bf112f753d18a8a567仍在。451只读三份实存ZIP：434、448失败恢复档及378；以11数组原hash、145×627与145×2形状和完整cycle内容区分精确NPZ、不同容器同数组及未找到。源码9359 B/26080e6663fb070c4c39c55b39c5b8af1ca45f24eef3ea6ab386a14af13dc647，参数1704 B/3a0704ec9d9eb170a098af6f5a78b72f8275d1b5a803d2b52ef959c56a173b48。没有把129步父档当145步原件，也未改旧恢复合同。

439固定/同步返105°于02:37:07 UTC到时保存，异常为TimeoutError: Accepted penalty field and gradient saved；归档及发布成功。run47929301429/job147013192377/source1256228ff0ef0bd5dffff5566b4d5afb287d76b3，ZIP16128219213、2751523 B/1321abe7cae61b5bd281a45925f1fc2f59c56c1d9357836c9faf7fb0560e6657。本批既有4783 B纯读取器核13步前缀及原i13/1135试点，真实新状态待读，不由日志文件名推断已受步或收敛。

450实际run47969790894/job147152749042成功，源码aae9ad1ddf1813f3dea31e1b63bdc318dcf8448a。实际预检10378 B/07f4d8b1e533b11c491c53959b5637b499d0b0fc3559b1827995289d610c771b，固定858aa363366ceb07a7dfff00b3d31efecb8bcd13；原i12方向x/d/g/delta、proposal_model与1979/2218游标均核真。432入口在旧面网read_level调用前被禁止新评估的保护拦下；446入口因同进程已清理临时模块路径而FileNotFound。profiles为空，exact_old_projection_recovered=false；没有新平衡或材料源。下一修复保持旧矩阵精确哈希，并隔离入口环境。

450准备实测恢复28份目录、7822件登记原文、531所需固定来源、本次取回20个，数值重算0。此前449的静态恢复待验已由本次真实准备记录闭合。

## R138规则回执

run47761635857/attempt35/job147148800157的双仓真实pull分别为2026-12-08 02:14:42.262747与02:14:47.049905 UTC，公开根、课题与私库根README全部未变。回执固定dfc06d0f932f12f5e8c54e0cfaf2aef73d015437，1548 B/73b4a7362ab10ab46244ad229b8dea1b90e8e77f62748b42b3489598eaf851d9。R139已提前触发，实际pull须早于03:14:42.262 UTC；仅重跑规则job，不重算物理。


## 452：451实际结果，H6同场后处理与返105°原试点接续

451 run47973766151/source9bd923519df2dbc1dd6700a853cb13e739ed0830的三项准备、执行、发布均成功，实际原件固定96c4edf0585c3e733ee836a0160da1ef18506a56。

H4固定/自由75° job147166084137输出14754 B/64ad195df415df40ce130ccaa1f8637c2dfcc40211f66af835abfaf7051dfb0a。三门four_sources、same_field_48_to_96、adjacent_space_inner_1821_to_1824均true，Python重放与独立预期的解析对象一致。积分和平衡新增均0；0.61523136%是本点当前表面峰，不是新增整圈峰。本项闭合，不重算。

H6清点job147166084098输出9245 B/512b0b0149130722e981b3118daa253d95cef216e7eb8d1b8aa7541b272d9fdf。434/448/378三ZIP全部验真，分别62/61/58个文件、35/35/32个NPZ；既无精确原145状态容器，也无11数组原hash全部相同的其他容器。检查范围限这三档及此前原路径，未声称全仓穷尽。

新的[H6单场后处理](parameters/contact_H060_fixed_free80_finish_the_independent_rules_on_the_committed_8192_field_4f20805d_job.json)不改旧恢复合同。原physical_parent解包后的两组原生数组未参与本案M28模型；改以同一Git cycle的564003 B、SHA256与Git blob核原工况及80°角点，仍由原构造器恢复4119→4191→4203物理坐标。当前4203/4197的A/W/H0/operator、初始纠正源身份、434接受场和原3040/4436累加器须精确相符。主8192场用原已签梯度，禁止重积分；只续1396个G5/4096块、G3/4096及原96×512面网。旧搜索warm start无数值用途，独立入口跳过；不再走旧成对方向求解。源码20236 B/b1cdb0aa6f95121a0f68495584ec9bb3c408b9a92555bb7f7e0135850113e8e1，参数1772 B/f294eda648416d0a7646fcbab439ec4146d15844d64d13b1e209f6131b67ed56。其他模型原档是否仍可取以实际执行为准，当前不预报成功。

返105°纯读job147166084114输出46551 B/9be4738ea250f263fde3d4005b71a16c1277ea06198db5b372f0968e8cd09ab0，13→21接受前缀全匹配。当前x9578105fe51d1c4a611ae581029331ddf0a98912fa409c0649b15ce994d130f0，主正权8余力.016504419030085746仍超门；膜/弯/总势.00044352562521376694/.04219836978089673/.04267341422518205 J。原i13整步已2218均匀+30矩形完成并实受，当前i21 alpha1试点08a2d599…c728仅2009/2218均匀块。452只更新原14586 B worker的later_archive到439实际ZIP，先接原方向/原判据，参数931 B/892e452858441e93e4c80ec7663c883fc9bad46d73a9fc8bb5f35c13fc4d9ae7；旧源、空间和物理门槛不改。未来纯读模板改为21步/i21/2009基线，本批不执行该模板。

为后续回执留空间，另八件已完成目录共273441 B均在固定1256228ff0ef0bd5dffff5566b4d5afb287d76b3整读、核SHA及Git blob，与451主线元数据相同。指针4583 B；恢复器只新增八静态tuple及28→36说明，增加2765 B，合计净回收266093 B（不含文档）。新源码91305 B/49810969b481d89cbe9078dce6b0d9d4afca0861ba7c658ff78c79df063ea099，原各目录校验器不改。36目录实际恢复由本批准备步骤验证，当前仅记静态核对。

## R139规则核对

run47761635857/attempt36/job147164488486，公开及私库实际pull于02:50:47.972196／02:50:51.504454 UTC完成，三份README均未变。回执1548 B/9be623fe290879219ae408899256bfb628e1b0298fc4fc44c5f137c1cc6e2e3d，固定96c4edf0585c3e733ee836a0160da1ef18506a56。R140计划03:20 UTC提前触发，实际pull须早于03:50:47.972 UTC。终端02:52一次只读探测仍不可用，当前Git发布与CI读回可用，继续执行。


## 453：原639面峰复用及隔离矩阵预检

[新预检](parameters/read_H080_soft_sync90_signed_original_face_and_isolated_frozen_shell_models_4f20805d_job.json)只包装450原诊断。原639同场面网就在已签28090 B/a48bd380a08f55c500fedb192bdcade6c4e5076bd9c496469081efb594293e05报告的original_face；其x/d、原算子、七字段origin与48×512网格逐项核。仅将上游两行read_level/envelope改为复用此真实记录，原peak_windows与四个材料窗口装配继续执行；没有以651的面峰代用639。编译函数绑定原模块live globals，保留REPLAY稍后对correct的补丁。

432和446各用新Python进程、独立工作目录，数值模块导入前继承workflow环境，避免450第二入口引用已删除临时模块。每项1800秒预算只用于恢复诊断；超时写blocked。附件搬至父输出前后均核bytes/SHA。旧450.run/capture/products/try_profiles、材料积分保护及四个原矩阵hash要求不改。新脚本12466 B/6d45ffa3875367c5f87a0af1a2115c2a33b98c2e6afa52f1345aea8bdc2aeac3；参数1241 B/81a9d55eac355e8183892218030a79298e6aed06bf6f4cb0dd43a9ff89dd2c32。根与独立审阅均完成静态核对；真实是否captured、是否命中旧四hash仍待执行。原i12方向与1979块不会重算。

452两物理接续已经启动，run47975698215/source4b1e344a12c12bf376d372ae55c4c578024f531f，H6源/面和H4返105互不重复启动；36目录准备的实际记录待读。R139双仓实际pull已完成，R140仍计划03:20 UTC提前触发。


## 454：八件已完成恢复目录的精确归档

八件旧目录在固定1256228ff0ef0bd5dffff5566b4d5afb287d76b3完整读回并核SHA256和Git blob，发布前又在main aabdc9bb1af53023d6a97ce1ad402b1369d7bd8b逐件核元数据。原185177 B变为八个签名位置指针4573 B；恢复器仅增八个静态tuple及36→44说明，增加2757 B，净回收177847 B（不含文档）。反向删除这八tuple并复原说明，逐字节等于452的91305 B恢复器。新源码94062 B/b159c0073b3364070b5a924db2ff25c9d11eb3b6c54e34f097b3880ec37e5a3c；所有原校验函数未改，原件仍在固定提交，不改科学结果或数组。

本次仅归档与记录，不改数值作业清单；44目录的实际恢复待下一次正常准备步骤验证。452、453准备步骤均已成功，但36目录计数尚待读实际日志，不能用450的28目录证据代替。453 job147175569197于03:17核为数值运行中；452 H6后处理和H4返105接续均不重复启动。R140已于03:18:15 UTC提前触发，仍须读实际双仓pull回执。


## 455：440真实归档、原发布索引兼容恢复

440 run47937256271/job147041178806/source18f73cfe9148072916eadae6cfd4f37a2f58b614于03:20:44 UTC到数值预算，报Saved accepted state and any completed reference border are retained。ZIP16130824571已真实上传，907245 B/62ee9a52d94d779e8a829f75a1d8ecc703b717d98c3a86944552107ddd9c996a。接受步数、当前主余力和新游标尚未读，不能推断为已驻。

03:20:53发布步骤在archive_prior_phase_summaries的旧格式检查报Different phase-summary registry；454把这份仍由发布器读取的25603 B目录改成554 B位置指针所致。现将该文件完整精确恢复为固定1256228的8baaaaee8a15cc064dc9a19d346d9399d4c3db19252e7a3b8b27085b89178daf/Git77200eaeb15c6a6bc950d8aca6df09668cfaf8fd，移除恢复器对应tuple及44→43说明，其他校验不改。新恢复器93736 B/519ee53a4c9e7d6770b48a3bc637adb69d68420dd3822511389fff12f3b7eff7。该发布失败没有损失ZIP中的场或积分；不重跑物理440。

[纯读440](parameters/read_H040_soft_free270_original_trial_and_fine_gram_field_after_the_440_continuation_4f20805d_job.json)沿用8825 B/7ce77b5be3b3f9f6f3b43a211ac1c1cf7620edb4b238df098eb2c25bd92ba832的原425读取器，参数1639 B/01732c1991407fd6dd3939e387086f80571ce0aa5f9ab9f1282154ce3b1252c1绑定本次实际ZIP及原440 job/source。检查完整原frame成员、旧接受前缀、原试点和材料块游标，只读原数值。本批也是43目录准备和发布兼容的真实核验，不预报成功。

03:25终端恢复，原函数缓存失效；已从454与335固定提交重新整读checkpoint，并独立核字节、SHA256与Git blob，随后按454签名恢复五文档和代码。未发布的455补丁重建后计划及恢复器SHA与失效前完全一致。现有两本地main仍旧，工作区磁盘紧，继续使用可用API与CI并准备在临时盘同步；没有丢失已发布科学结果。


## 456：455真实场、453精确矩阵及H6主源诊断

455实际run47979009406/job147183550677/source f9f5ea9b081c66ff0b4b933a3be681089ca857cd，纯读和发布均成功，原件固定64860ce5c18400b2957a5397d2efd821e0a39315。实际24722 B／SHA256 `93fa963425fd5860466d9167888d0beb2809fb4756ab7dac4e6ad447ff4a5634`，恢复9761 B／`2305e232d9905d7944d6f6ad7f35338be5eb34716d3dc5f613854edcb06edf5c`。[实际原件](results/runs/47979009406/extension-1-read-H040-soft-free270-original-trial-and-fine-Gram-field-after440/output/actual_held_curvature_field_and_fine_gram_search_registration.json)

H040软指／自由270°原一受理步是当前两步的精确前缀，原i1缩步已完。现x=b7ee6d21…，2457物理／2453允许方向，主余力.014065823961968702，未驻；膜／弯／总势分别.0008604445138496703／.036662108466544295／.04239381340685364 J，每指2.201075575033184／2.201075575065873 N，幅比.7401544421265883。当前i2第一细自然Gram整步1630/2218，余588；trial x=d5c61172…，delta=42a7165f…。这些为未驻迭代响应，无新独立源或物理面峰。[456物理接续](parameters/H040_soft_free270_curvature_direction_continue_two_accepted_steps_and_1630_trial_tiles_4f20805d_job.json)只更新continued_archive/receipt/restore三项，原425源码、原marker、步接受准则和数值门不改。

H060固定／自由80°的452 job147172464222在03:20:20 UTC退出。原模型、约束A、W、H0及当前x/d/g身份已通过；失败行是高阶积分次数为零、投影数组原始哈希相等、总势差<1e-12 J、ctrl.allowed四条件的原复合检查。因为原输出未逐项保存，不能推断其中哪项失败。当前434的一步8192驻定结果保留；本次新增8192／独立源积分、求解、面网均为0，4096游标仍3040/4436。原ZIP16131272538为151931 B／`94af31a3219c26eba55fdb7a48d95cf8529055ec3e4b34b957083e803339ae37`。

[456诊断](parameters/read_H060_fixed_free80_primary_8192_replay_checks_before_independent_tiles_4f20805d_job.json)使用原452参数及20236 B源，6937 B包装器只在原检查前保存各条件、实际投影／总势／约束／反力与环境来源。原复合check逐字保留：失败如实记录，成功也立刻在独立积分前停止；不改判据，不积分8192，不求平衡。实际投影数组只入CI归档，JSON记录容器和原始数组哈希。现有2.048938%中面空间差的两端为同G5/4096积分峰.00312345466956与.00318879103590；新4197同源峰才能与旧4185比，96×512面峰不是同一量。

453实际run47976631940/job147175569197/source2c24fb9f2ee87d4d940070bbbc7114ce142550d5，原件固定f00570f95d6cb0b1c40e1a0258795a0b4d716633：[17918 B预检](results/runs/47976631940/extension-1-read-H080-soft-sync90-signed-original-face-isolated-shell-models/output/H080_signed_i12_direction_and_isolated_projected_shell_model_preflight.json)，SHA256 `9002fa4461149035167a7c3d6fb3ded34f818339606f5a2b4fce52fdf2bb7068`。两个原入口均复用原639签名face、保留原窗口且新face次数0；W/A/H0/局部块/Gram与旧值相同。独立Zen、1线程、C/C布局且NPY_DISABLE_CPU_FEATURES未设时，P、保留块、细三列块与对称模型四哈希全中原432值；精确矩阵NPZ8590077 B／`b0bc3403df7397a393235b4529a2fdf27f4aaf77e0e661f2218074c231eced8f`只在ZIP16132088882。原i12方向、12步前缀及1979/2218块均验真，exact_old_projection_recovered=true。此结果只恢复续算条件，没有新平衡或积分；原446/450失败保留，也不能把差异原因单归于导入时机。

455准备实际43目录恢复于03:34:23.6600771 UTC完成：7828件原文，537所需固定来源，当次26，数值重算0。452实际36目录也为7828／537／26／0。44目录只曾静态登记；活动phase-summary原件恢复后455发布成功，修复已实际验证。

### R140、R141与停止回执原件

[R140及H6原件接收](results/received_452_and_R140_actual_receipts_4f20805d/import.json)由2868 B脚本、1996 B签名参数直接从整ZIP抽取四份原JSON，字节/SHA均同；没有重新生成规则或原失败记录。R140双仓真实pull为03:22:53.058000／03:22:59.131198 UTC，三README均未变；该次发布仍受活动phase-summary指针问题阻断，455已修复。

[R141原生实际回执](results/rules_refresh_native_R141_4f20805d.json)1548 B／`81dd837c69646f7bbb9d2560c3993961bc109455482a30549296dd18508211dd`，双仓main pull分别03:35:10.634774／03:36:40.632920 UTC。公开blob:none部分克隆、私库tree:0稀疏索引，沿用5128 B／b815923d…规则脚本；公开根、课题和私根README均未变。旧本地两份克隆未改。下一双仓实际pull须早于04:35:10 UTC，计划04:05。公开工程克隆03:45:10又实际pull并核README未变，不以此延长私库时限。


## 457：精确原投影接续H080软指／同步90°

[物理包装器](scripts/contact_H080_soft_sync90_resume_the_signed_i12_with_the_exact_recovered_projection_4f20805d.py)19930 B／SHA256 `73d695c589678bcc69791ddef4879ba57784ec8548e335c8602f7847e97055f7`，参数2431 B／`2803a4dd1053eb06d2ec0f39f9f9674db45db49dd5605b03b9f007b07dcfcd74`，[真实外层作业](parameters/H080_soft_sync90_continue_i12_with_the_453_exact_projection_4f20805d_job.json)593 B／`ec23b241d1e33b8d838976100082a6122779d18c6367793d11b3ae2c4998df88`。它读取453整签名ZIP中的原矩阵，给原425.model_matrix传P_exact；原W/H0/局部块/Gram等验证及原非对称H返回均保留，再由原solver对称化。四原哈希、实际非对称H和对称结果必须同时吻合，原verify_current先成功返回才写验证通过。

当前仍是432十二受理步、i12短步1979/2218（余239及95跨），余力7.70635349×10⁻⁴未驻。本批只接原未完搜索；方向、步长、Armijo、半径、梯度割线、材料源和2×10⁻⁵驻定门不改。453结果只解决原投影重建，不代表该场已收敛。

外层entry/plan/job与原425 inner marker分开登记。未来从本包装归档继续时，构造器只对两个来源条件展开真实外层和inner计划，原其余恢复检查不改。[纯读适配器](scripts/read_H080_soft_sync90_material_field_after_the_exact_432_projection_4f20805d.py)11611 B／`30cb9bed8a74c5ef994b69b93a8133599498faab02e23523e7f203072a8dd490`，仍执行原H8数组／源／方向／游标读取和旧前缀比较；只有四哈希、当前初始checkpoint及原verify_current均实过才可restorable。784 B模板仅未来execution/archive为空，没有派未绑定读档。

静态核验包括源码编译、原构造器两处唯一锚编译、真实453报告/run/job/命中摘要，以及445旧接受场与新纯读接口核对。大NPZ不入Git。457是此包装的首次物理执行，实际是否通过恢复或推进必须查自身回执，不能用静态核验替代。

456已原生提交18aaa4fa1696516bf8d81d64b845279c228e04ae，run47983050557：H4softfree270 job147196806340、H6诊断job147196806426。第一次push非快进后立即pull --rebase，再推成功；03:58:57／03:59:16两次pull后公开根及课题README均未变。04:02两job均仍准备，未据此报新数值。456 checkpoint头的04:01 UTC是整理时间标记；实际提交与pull时刻以上述真实回执为准。

### R142原生双仓拉取

[R142原件](results/rules_refresh_native_R142_4f20805d.json)1548 B／SHA256 `23cb8cb599bd110e829b71197d19750dcceea91cdeffdea767fd9fe9fdb15c61`；沿原5128 B规则脚本，双仓实际pull于04:02:18.651969／04:02:26.757564 UTC完成，三README均未变。下一实际双pull早于05:02:18 UTC，计划04:35。规则克隆独立于工程发布克隆，私库正文未导出。


## 458：实际主投影诊断与441两档纯读

456诊断run47983050557/job147196806426/source18aaa4fa1696516bf8d81d64b845279c228e04ae已成功发布，04:15:53 UTC原生pull取得固定458789b0e817c86412792e24a5c2835018345404。实际[6988 B JSON](results/runs/47983050557/extension-1-read-H060-primary-8192-replay-checks-before-independent-material-tiles/output/H060_primary_8192_signed_replay_comparison.json)，SHA256 `d236ebf73625122feb39628fbd45677c4143998c0e74539db85dec915dc6ec5d`；run.json5066 B/`679bc4b9e5bad434abbdacce374b9ca7c37c231d4574eae98eab6c3ad1236a02`签明原6937 B诊断源码与452请求。

四条件实值为zero_traversals=true、projected_hash=false、energy_within_original_tolerance=true、allowed=true。当前投影hash为6b98ffec…92bd8，原accepted及计划均为037efb22…cffd1；真实向量NPZ32450 B／`a674d63d64b9975a7ce85d80e3ce2b79c29fcfbf7d12c09b91f2da01626dd48e`只在CI归档。实测／原inf为8.124101155642809×10⁻⁶／8.124101155847779×10⁻⁶，L2为2.3137772166585184×10⁻⁵／2.3137772166109345×10⁻⁵；总势均.14560444182291932 J，所列指力、上矩、姿态与约束逐值相同。只由范数末位差不能推断完整向量逐元素误差，差异原因仍待下项实测。原434驻定结果保留；本诊断新增8192块、独立源、面与平衡均0。

[458顺序诊断](parameters/read_H060_fixed_free80_original_contact_anchor_sequence_and_projected_force_4f20805d_job.json)源码12778 B／`3ac3c2f0de74b4bb945dde6a08b6bb97ff1c9313ec88668d0b5a7a2a488599b5`。从相同初始Band缓存分别执行直接x1与原z→x0→x1；各先运行原ctrl.read，再复位追踪有序候选索引和接触梯度。两个真实序列均未命中才检查同一W、同一实测g+gc的C/F和0/16/32/48模64布局。离线GEMV命中不能冒作原ctrl.read通过；原四条件实际执行且检查后即停止。原框架Koiter HVP校验保留，不新积8192或独立源块，不新算平衡和面。

441两物理job于04:10:26／04:11:15触发原270分钟保存；数值step7为failure，数组保留、回执及Git发布均success。两档来源统一571cecc13ea0f86b4e64930579ba12e27a49419e、run47945496889。H2softfree295 job147069936534：ZIP16134501075、1613107 B、SHA256 `6271835470d225f404362c8f75318eae85d58b2ff539c1dbb025d664655b3abd`；H8fixedfree50 job147069936602：ZIP16132964608、5978516 B、`fd421fd23c4fb03bd788061487dd0f6765b0a75f243e0663ed1d5814f2940eed`。API与实际上传日志的ID、大小、digest、源码逐项相同。[原执行与上传证据](results/source_receipts/actual_441_execution_and_archive_metadata_4f20805d.json)

本批[H2纯读](parameters/read_H020_soft_free295_paired_work_from_the_441_archive_4f20805d_job.json)、[H8纯读](parameters/read_H080_fixed_free50_total_gradient_field_from_the_completed_441_archive_4f20805d_job.json)沿用400/407已签读器。旧4/i4/192与13/i13/2175只是输入基线，新受理前缀、剩余试点和材料块以实际完整ZIP为准。Git小JSON已出现H2六步和H8十七步，均仍未驻；不能把小表省略当作游标丢失，也不能提前称整档可续。

04:12:30 GitHub REST限流；04:13:21一次CLI配额读取实测remaining=0、reset04:25:40。暂停REST期间继续本地代码核对，04:15:53真实Git pull后根及课题README均未变并取回456诊断。04:26恢复后只查已知441两job与归档，没有重启计算。04:28实际457 H8精确P续算job147199539676及456 H4续算147196806340均在数值步骤；没有新终场回执。下一双仓pull计划04:35、截止05:02:18 UTC。


## 459：原接触顺序恢复、两实际续档及环境恢复

458来源a6ec49e98c0d408bab791b1a4f1370a95ee2ca2a、run47987588547的三个纯读job均完成并发布。H6 job147211778309回执7834 B/SHA-256 `2d580bda839dfdd1a32328be33c5dbf3429deba6474ef5600de9fb05dc4714b8`，固定04b648cc1800c66cb7d14a7683ea2933019e5820。未插桩的原z→x0→x1序列直接得到原投影037efb…，原四条件实际通过；直接x1仍得6b98…，候选集/接触梯度均不同。未作布局试验，零新8192、独立源、平衡与面点。[实际顺序](results/runs/47987588547/extension-1-read-H060-original-contact-anchor-sequence-and-exact-8192-projection/output/H060_original_contact_anchor_sequence_and_exact_8192_projected_force.json)

H2 job147211778259实读23077 B/`87a9499d2810afe547e4ba1042a74097b8755c7349be6301d5428ff7aff9a1bd`；H8 job147211778258实读25101 B/`b5cd42c9f59801f369b0f846ba9a35d828606a1f862846007a580c62426cc6b7`，固定a42bdaa86a586e5ab742b8ca5fac91686f9c0673。H2六步x1e78d780…，r2.0697196333312162×10⁻⁵，i6的work10/2218；H8十七步x27510f8c…，r2.5118839475648804×10⁻⁵，i17活动试点2168/2218。两档旧前缀精确保留，均无新独立源/面。H2 i6的预测改善7.917×10⁻¹²、H8 i17方向功−2.8163×10⁻²³ N·mm，不能作为有效下降或驻定证据。已决定后续用单独优化阶段保留旧未完候选并登记新方向；旧接受步、所有原材料数据、原2×10⁻⁵与Armijo门不改，下一批另列真实入口。

本批H6新物理入口保留原452程序、434主场和原四条件，在同一个Band对象先访问原z与x0，再真实ctrl.read(x1)，通过后才补原G5/4096剩余1396块、G3及96×512面。新生产者/参数/完整job有独立来源，未来纯读模板archive=null，不能冒作已运行。接口检查实际编译注入函数并断言warm→ctrl.read→原检查→通过回执→独立源次序，验证原记录JSON的真实LF和源参数归属；未运行大材料积分。

442两个邻角档由原411读器绑定实际run47949211849、source04000b7ebd7cce60b33692348c87b9b677691574。265 ZIP16135840887/670311 B/`42ad1a4b49dbc77192c95c36653ad02f5c26016320a7b65de8278716c22e0c02`；275 ZIP16135531246/478005 B/`b110562fb5893010d40577049bc3d7828bdce918040714b2355cf4d5ad2136bd`。两数值步骤到时保存，实际归档/发布成功；本批仅整档读取，未更换原物理参数。

本地04:42断开；GitHub读取继续，04:50终端恢复而/tmp已清空，已推代码/报告不受影响。工具内存保留458、三个实际回执和发布源，442计划按实读模板及实际绑定重建，3814 B/d9d405…与447 B/a480275…精确命中断开前签名。重建两个部分克隆并真实pull。R143原双pull04:36:22/04:36:30，1548 B/`60e5eb60a96a3675bfa6b55b55c46ef5a43ba60faea4988be737c02e6281c03d`；R144双pull04:51:58/04:52:03，1548 B/`b6f25df89372ce6ec9850ad388e613c6fbe1ec26278ea9cba5b560902192efc6`。公共根/课题及私库根README均不变。新工程克隆04:53:07再pull到04b648cc…，规则仍同。下次双仓pull计划05:25，最晚05:51:58 UTC。

151个已完成receive程序合1,165,525 B改为固定458位置记录；指针、新表、恢复器、审查记录合161,877 B，净回收1,003,648 B。全部151件在隔离Git检出逐字恢复成功，第二次幂等，外来修改拒覆盖；0程序执行、0重算。排除所有实际incoming、604及现行load-bound入口。旧43项catalog恢复器、活动phase-summary原件和科学JSON/CSV/PNG不变。[独立位置表](parameters/completed_reception_program_locations_4f20805d.json) · [审查](notes/completed_reception_program_location_audit_459_4f20805d.json)

05:04终端再次断开，当前完整172文件已保留于工具内存；改用仍可用的已授权GitHub小文本发布，按最新main构造提交、非强制条件更新并逐文件读回。PAT REST另一次实测remaining=0、reset05:25:53 UTC，暂停该入口；App已成功读取H8原ZIP的文件引用，尚因终端断开未落盘，不能把它当本地验证完成。


## 460：真实停点恢复、独立优化阶段与两个邻角续算

459已由小文本条件更新成功发布为faa2c34aeb677c73e2f04f2aa4a4b2d7f92d6a47，172件逐一读回匹配；首次条件更新遇瞬态错误后重新读取main并以新父提交发布，没有强推。run47991702953的H6 job147225323544在数值步退出，两邻角纯读job147225323510成功，二者小回执与数组归档均保存。

H6真实stop为TypeError: 'str' object is not callable，2769 B/SHA256 a0a7fa818a38e4615d68fea777e65d3a231fc2a8aa940ebefc3ab714ed3135ac。按照实际trace和已签编译体定位，post第104行调用after位于warm、原ctrl.read和原四条件之后；外层native.run已把after绑定为用于原源码替换的字符串。459未写验证通过回执，也未增加独立材料块。460只将四处回调名改为record_verified_primary；8298 B/SHA256 62d2436ff3eee7166d261ccaffd5fb4e999f8324b5fd3a7a413eaab5eb7e8617，反向更名精确命中旧8226 B/45781cc4…原件。计划、完整CLI、原434场、3040/4436游标、原四检查及2%门不变；纯读模板只改producer SHA。作用域核对不是修后物理成功证据。

H2从实际441的六步场建立新的paired_295_scaled_gradient_epoch；旧i6的direction、choice、points和10/2218 work逐字保留并标abandoned_unfinished。原search的13组分别编号80–92，旧64–76不动，避免共享材料目录同名覆盖；纯读对旧／新真实namespace分别解释组号与accepted决策。方向委托原diagonal(matrix,g,2.)，原last-four割线、两弹簧、成对材料功、Armijo和驻定条件均沿用。

H8从实际441的十七步场建立held_scaled_gradient_search_since_accepted_17；原accepted、17步s/y、原i17完整日志、2168/2218当前材料游标与较早2060/2218游标均保存。方向从原395 Search.choose提取既有缩放梯度分支，实际实例的目录和来源独立登记，core407物理过程沿用。原内层标记与真实外层script/request/job分列，futurepure模板不预填未知归档。两个新入口均须在实际旧ZIP恢复及新材料计算后才报告进展；H2完整Python运行尚未进行，H8原方向片段编译曾通过，完整安装尚待实际作业。

459两邻角实读固定02e32821bd4a9cacbdf6532d9e0ec39647c2122e：265实际16520 B/746885b6460ba812ba2dd723f405d77fe88729a4d2afcd01ade9f1d7c7693b68；275实际16661 B/03c6499f701c5afc670e6a7b042b421ffcde0f2db2c7f6edbe6503bab5ee9506。两者已跨入新场，r=.8484678188047247／1.7874642390567463，均未驻。265新五候选2592/4436、余1844；275新五候选544/4436、余3892。当前x/d、能量、力矩、指力、方向及材料游标签名完整记录在[小汇总](results/source_receipts/actual_459_replay_stop_and_current_two_neighbour_fields_4f20805d.json)。460保持原411 worker和两个物理参数，只将实际459 restore路径/SHA传给原--resume，不重算已接受状态。

05:19工具存储也被重置，05:04起终端仍不可用；已发布459和335检查点逐字复核后恢复helper、文档和实际回执。H2/H8源码从完整原稿重建到不可变审阅提交，再由root逐件核bytes/SHA；修正旧i6文件碰撞的初稿未上main。05:29 GitHub API已恢复，继续通过授权小文本入口发布，终端恢复后接回原生git。

R145在Actions run47761635857/attempt38/job147235393373实际双pull于05:36:12.227286／05:36:17.923826 UTC完成；公开根、课题README和私库根均未变。[原收执](results/runs/47761635857/extension-38-rules-refresh/output/rules.json)1548 B/52ff5424954edde270d0180e04a2b618fb82597fd102d43f287c5bfa9d4e3fd7；run.json1701 B/ba7051d975b54bd406ea050502863ea45f30dc11df0cd0e240979c134c77064f签明原规则脚本b815923d…。下次双pull计划06:10，最晚06:36:12 UTC。05:38四个原数值作业448/452/456/457仍在运行，不重复派发。


## 461：五次准备403后的原输入退避

460提交2f4b5040b9552cb7e2384833d8124a28facf2fc9已一次条件更新成功，23文件逐一读回，发布时工程树199022399 B。真实run47996570085五job：H8free50 147241314083、275 147241314113、H2free295 147241314130、H6 147241314154、265 147241314277。均为准备Step5失败、数值Step7跳过、Step12发布成功。实际decoded日志分别69284／65698／73180／73435／61910 B，签名和原HTTP错误时刻见[五项原执行证据](results/source_receipts/actual_460_five_input_recovery_failures_before_numerical_work_4f20805d.json)。每项在artifact15391678210的metadata请求上原1/2/4/8/16秒重试后403；没有响应头，原因种类仍未知。原workflow109–113使用github.token，不能归因为用户PAT。

新增recover_artifacts_with_official_rate_limit_wait_4f20805d.py，8436 B/SHA256 3f4871a046ed8c278993fe8c53ac014bf0152dedff678831e0c95441e07b7819；仍运行原topic下载程序4056 B/e00dc492192dabf4816ccf776523b4083595dd2ea5a4be23c0a6b98368eaf51a。只对api.github.com HTTPS GET/HEAD的429或有明确限流头的403暂缓，取实际Retry-After与已知reset中较晚的时间、向上取整并加2秒；其余403及302和存储URL行为不变。两个下载子进程共用父recover建立的3600秒截止，单次sleep≤60秒，预算不足直接退出，不提前再请求。日志只留状态和限流数值，不记录URL/令牌。[官方错误处理](https://docs.github.com/en/rest/using-the-rest-api/troubleshooting-the-rest-api) · [官方退避指引](https://docs.github.com/en/rest/using-the-rest-api/best-practices-for-using-the-rest-api)

recover_inputs.py新5451 B/7fe6e9739023e0696520ff16fab3edd4a844236ea1cdfb1b44b13b275c78c71a，仅替换两处下载入口并传共享截止。archived_basis的第三参数可省略，原接口仍有效；反向删除这些I/O变更逐字恢复原5079 B/e9cb9f69c43a87bd2dcb61337b6f9e073ce20167a3541229de373eab51035598。源字段/ZIP/SHA、缓存、最终替换及非归档数值拟合分支均不改。14条零网络策略断言将在真实包装启动时执行；本机尚不可用，未冒称编译或测试已运行。

461矩阵只含原H6续算与R146规则拉取，避免五个新物理准备同时重试。H6仍从434已受理场和3040/4436开始，原主检查、控制源、同源中面比较不变；剩余四个460入口保持已发布脚本/参数，恢复输入后另派，不换其旧母场。四个较长物理作业的后续纯读参数已依据真实448/452/456/457源逐件核好、archive为空，未运行空模板。

459与460完整runtime检查点分别保留在固定faa2c34aeb677c73e2f04f2aa4a4b2d7f92d6a47、2f4b5040b9552cb7e2384833d8124a28facf2fc9，现路径采用既有q151-immutable-full-checkpoint-location-v1定位格式，净回收121964 B。科学JSON/CSV/PNG、活动目录与所有接受数组不变。461最新检查点沿固定335+459恢复helpers，完整460另有指针，未把定位JSON当完整原件读取。


## 462：原输入实际恢复后接续四项原作业

461提交38505603724742a9de445ca124e214da7aea2666、run47999128853的H6 job147249716262已实际通过Step5原字段恢复和Step6归档恢复，Step7正在计算；不重复派发H6。R146 job147249716215已完成，公开／私库实际pull为06:08:19.495998／06:09:43.211260 UTC，三份README blob均与此前相同。原rules.json1548 B/4a29da1b18bb62fb8c952d007de20d2c87ad59d190421cd496e96d4d2dd401af、run.json1700 B/cbd25bf2723a88deaaa9e91d09855650be5a32a0c74057fc14825ba948bcf171固定在17d4c8c11d84fd05d31872338c79e2cc95d60508。下次双pull完成截止07:08:19 UTC，计划06:45触发。

462仅重新派发460中没有进入数值步的H2新方向、H8固定自由50新方向及265／275两个原续算。四项job完整CLI和脚本／参数／restore签名不变；不重新测旧接受场。H2原400 worker20992 B/3867619f…和原pure19773 B/be99bb0b…已逐字按SHA读取：choice只保存和包装，下降量取g@delta，未索引旧c或predicted_inf；因此新方向无需伪造旧LP字段。这是静态接口核对，不是新数值成功。详见[恢复与派发证据](results/source_receipts/actual_461_input_recovery_and_462_deferred_jobs_4f20805d.json)。未读取461完整准备日志，不声称实际触发过服务器限流等待或把它当科学结果。


## 463：实际恢复后的执行登记与报告边界修正

462通过最新main条件更新发布为a9cd4ded055a561fa23a153c42a919915b0c88f1，8件逐项读回；首次瞬态GraphQL错误后读取新父提交重试，没有强推。实际run48000530125：H2新方向job147254321362、H8固定自由50新方向147254321530、265续算147254321304、275续算147254321238。06:27 UTC前已实际通过原字段及归档恢复并进入Step7；H6的461 job147249716262也仍在原数值步。本轮尚未接收这些作业的新数值场，不改变七个原手持门。448 H8同步返310在06:30:14实际仍为Step7，后续只在真实归档出现后绑定原纯读。

REPORT按固定原表27398df2202ee722f802f2ffcf6bbb94e663281d校正：六个近零幅场到B的RMS采用自然A面积权重。六个RMS原数不变；同表的实测反力支持释放两谐波后的一阶下降方向，分类保留数值精度限定。开头明确0.6 mm只控瓣方位的往返会经过近零幅段；既有细步37点平台、42.5°时.7568 mm写入相应方位历程。临界厚度仍指松弛井鞍并合，h/h³的包络斜率限自由壳内能。新正文99822 B/545e1c0550a59a9dc845c4666a882cf57cef0bf368319052e2e430ed288078aa，原60820 B前缀、4754 B末段和25图保持。[修订逐字依据](notes/report_actual_area_weight_and_phase_only_scope_463_4f20805d.json)

H6的F27→F51条件几何模块经作者、独立审查和root全文核对：31339 B/642e676bbf3fc9a13886b62b7052dec7f7771001c28424345cc2226123976bd7，空模板2763 B/34e6c393686f0288dc09b3d30cc221d02dad1be01f9327a84b7a893b5a05c937。三个真实来源槽仍为null，没有执行job。只有当前已签8192主场及完整4436块G5同场中面原比较>2%才可构造新24列。旧x/d与A/W/H0嵌入块逐字保留，新24材料功须实际计算；8192两环是新累加器的分块选择，不冒充原434游标。此处未运行编译、积分或新平衡。[审查边界](notes/H060_F51_conditional_geometry_source_review_4f20805d.json)

463矩阵含R147规则pull和448归档纯读；下一次实际双仓完成截止07:08:19 UTC。现有物理作业不重复派发。提交前的GitHub分支读取遇一次Transport closed，保留全部改动后退避重试。

GitHub连接06:47恢复。448真实artifact16141913140于06:41:30 UTC生成，2425249 B，GitHub digest 8c4b5e49cfe9723c0c6ac0253a47c471a61c4bb95fd4874bdb3198666cfdb165；实际Step7为failure、8–12均success，停止记录4675 B/ec7ae35b60f120ed3351057cbf7fda3325c94cede5cf0da0f6ef4dd980f5a881为保存游标后的TimeoutError。纯读计划只将已核prebound的archive=null替换为该真实身份，其他字段逐字结构相同；原9809 B读器不变。run.json35883 B/fcd3a41330f61dbe6d42db06b67cc28785dda27bff25899d6dace59c54944fe7核明源10dc568f…与原物理CLI；完整ZIP的内容校核由本次纯读执行，尚不预报新场。

06:41:57 R147旧job重跑请求先遇App HTTP503；恢复后实查没有新attempt，再请求得到GitHub明确403：同一run内H6仍在运行，不能重跑其中规则job。因此本批从新矩阵启动规则pull，不中断H6。该403不是新的权限判定或科学失败。


## 464：310°六步实场接续与F51条件修正入口

463已条件更新为32d796ff3243ab70908c284b07f4d5e956398ef7，15件逐件读回。实际run48006481377的纯读job147273906634与规则job147273906729均success。R147公开／私库真实pull于07:03:58.098690／07:04:01.211451 UTC完成，三份README均未变；rules.json1548 B/4544fc7a42acbdba43c7245732e9adc937cfe62991d196ee75966e4a872c006e，固定a7d39332cad89f9941c5defb62b18c7c099eb823。R148计划07:40触发，实际公开pull最晚08:03:58 UTC；只重跑已结束463中的规则job，不重复数值作业。

310°纯读22345 B/1dc01950e70049021cfbc8f4ec7e4cc73e727360a27ba54455901d22160102d1确认448归档六个受理步，前四步保持。x=d6bd6774…、d=374708ff…，原G5/4096 r=.00017291757153942757未达2e−5；膜.009940266273674395 J、弯.09246685309887455 J、总势.10269960189408094 J。每指13.270772908356458／13.265628167577232 N、合矩−.4043656178909634 N·m仍是未驻迭代读数，不替换604峰。i6方向64df6ed5…全步试场749878ec…已277/2218块，余1941；没有终场源和面网。接受NPZ383314 B/29cb9ffe…、割线与所有真实材料游标签名见[小收执](results/source_receipts/actual_463_H080_sync310_six_steps_and_R147_4f20805d.json)。

464物理参数3067 B/6058cf370ec07f8c50c7bbf7067354788dabb9bf312b51d94fed5a039aa80d24，job676 B/695e67f4e139e8dddd951b80035f00faf60ff5559ae05fc0c8103d8a1b207b70，只把原448参数continued_archive换为真实448 ZIP16141913140/2425249/8c4b5e49…。原14979 B/11c966f9…三列worker、381 current_receipt和origin不动，恢复六步与i6游标接算；不能把新463 pure回执替换旧origin。新作业实际ID待发布后记录。

F51 V2源码38650 B/1b738e8e733c2d1d87adc8f6a0a045e7c567a93467c9c9a33de097c9e50981b7与空模板2565 B/fd61f2fc681ffa3a2efe49fbdef6e2748293a5f4511ff794c3c3cc8ddd701eb1经作者、独立与root全文核对，尚未编译或运行。V2补上初始已签源在LRU淘汰后的直接恢复、实际trial材料成员登记和完成96×512面的owner核验复用；不改积分或阈值。只有当前4197场完整4436块G5共同中面与4185原量差仍>2%才绑定三项真实来源并运行一个V2 job。无需单独重复派stage1，不另加G3或面网触发门。[条件入口审查](notes/H060_F51_conditional_driver_v2_source_review_4f20805d.json)

完整461／462／463 runtime检查点保持各自不可变已发布提交，当前路径改用既有小定位格式；科学原始结果与已接受数值不变。REPORT只更新当前310°行，原60820 B前缀、4754 B尾段与25图逐字保留。


## 465：105°真实归档接收与F51纯读恢复合同

464已发布b2dc5cc9e0ee0642387ef2bb05ab044fc584f383，18件逐项读回。实际run48009637808/job147284225756为H8固定同步返310六步续算；07:29:22 UTC两准备已成功、Step7运行。其末场仍以463实读为准，没有提前登记新受理步。其余七个物理job也仍在算，唯452按下列真实归档转入纯读。

452 run47975698215/job147172464533的真实ZIP16145967520于07:41:51 UTC生成，3266804 B，官方digest7e0644c9d4ef93361a88afc734a978d1709ada50bbb01e517c9fdf3172b2c0a0。Step7 failure、8–12success；小stop5156 B/1cbe96440a87c590a28308384804f18773aa9f3a5d40110922eb96d0b6e73c03固定e2c05e9f458e8b099fca5cf6361e36879697b9c9，原type=TimeoutError、error=Accepted penalty field and gradient saved。run.json元数据175502 B，未读这个大原件。参数2220 B/52b7972ba4b52e6d9270b828f186bc45353d0e4f5ed589973793dbcd20dfb331只将已核prebound的archive=null填成真实身份，job494 B/6d164dc34bb3dea6cd9477c12753b95a9caf90365e70b0cead8514785e7b79e9，原4783 B/2bf41eed…读器不变。21步/i21/2009为上次基线，新场待实际465纯读。 [真实归档与绑定](results/source_receipts/actual_452_H040_sync105_archive_and_465_read_binding_4f20805d.json)

为定位105°收敛速度，按原worker、原纯读和完整451实场46551 B/9be4738e…核源码：实际rect8投影梯度不能被uniform-only余力替代，Nmm与J转换及曲率缩步单位相符。i17–20的原受理降能仍可分辨，i21没有决定；未发现具体停滞缺陷，因此保留原数值入口和全部材料工作，没有另起方向或验收门。

F51专用纯读49323 B/130abd9c439a454d68547523f27da640605a1c96f5b8aea176f42e5d648c7edf，空模板810 B/ab641cad1bbc44b848624e3f29a2152b9c9209b0dfd59e1b7a8aa18038e9e651，已通过作者、独立与root源码审查，尚未编译或运行。修复纯读对continued的恢复判定：必有上一真实读回，旧F51成员须覆盖，游标owner与已受链保持、done不倒退、同done的payload相同；缺失或退化时保留上代来源。新accepted g直接核到对应真实trial的gradient SHA。物理V2、4197→4221条件和2%门不变。 [审查](notes/H060_F51_pure_reader_recovery_contract_review_465_4f20805d.json)

R148于07:37:20只请求重跑已完成463的rules-refresh；实际attempt2/job147292681076双pull07:46:47.878607／07:46:52.293289 UTC完成，三份规则未变。rules1548 B/5513e7e8222b3534209a05c430142dbaeb5d32c68b33b9058ba8d5879ae445b4、run1700 B/5cfb292a0ae6dcdc2f1f8ea399a968be78e97e0155ed8b314bafd830033d7e6c固定a583f4878757b0bd6a61adad0e4183f247e2bea2。R149计划08:10触发，公开实际pull最晚08:46:47 UTC；以下次真实收执为准。 [R148原证据](results/source_receipts/actual_R148_rules_pulls_before_batch465_4f20805d.json)

当前旧changed-file清单和其他mjs候选没有可确认的安全回收池，未修改科学文件、活动catalog或459恢复器；容量继续按真实树差量计。完整464 runtime保留在其已发布固定提交，现路径转小定位；REPORT/GAPS数值与图本批不改。
