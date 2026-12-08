# Run116 修复版：已完成派生报告的根15退件与完整恢复

本条只退出当前树中的一份派生观测报告 `topics/visible-flex-larger-amplitude/notes/run116-signed-area-normal-spheres-46255233533-1.json`。原完成结果仍然是不达标；源码、完整参数、原失败版、实际结论、历史完整原件和任何实际恢复父均保留。没有执行科学、重算、导入、AST、fixture，或以新的数值门槛决定资格。

## 实际完成及保留结论

原公开运行 [46255233533](https://github.com/Rogerhu12/math-research-public/actions/runs/46255233533)、attempt1、job141322234973，源提交 `db4bac3027e797730b23ecc8b96e46d49ff136c3`。实际API再次确认 completed/success。原科学 PID2757 与其观察入口 PID2733 都返回0，原记录返回时刻为2026-11-29T12:45:48Z，job12:45:53Z结束。

三个族各完成六个原阶段、全部17/33/65冻结评估、69终相和七整网格，共18阶段、9冻结层、207终相、21带族标签整网格。真实 rim-transfer 在末两级各有两条原分支因单调法坐标图 ValueError 失败，报告保留其余十支返回及完整相位测量；不将阶段的 complete 标记冒称所有内部优化分支成功。

三个终场最大相对Gram依次为3.132926483367919、4.700139773380416、3.410896943734098，均远超本题阈值；曲率和逆法弦也失败。缝后的闭网格不能抹去有符号面积、真实cap修补和原标量方程误差。原 [完整终态说明](2026-11-29-run116-repaired-signed-sphere-natural-terminal.json) 保持 4711B / Git f9e067651e9d3d91a18fed871e63ac39d4388163 / SHA256 34e27e8d40e7f30d579b81d0d10c934228e308f997b9efaa9c030f170feb1698，其所有JSON Pointers以原历史报告为根。

## 完整生成输入

完整原请求仍在 [run116-signed-area-normal-spheres-request.json](../computations/run116-signed-area-normal-spheres-request.json)，14387B / Git 8e92ae1ef0869310ff91aba497c70f7c1adc6db4 / SHA256 1da602746ca55e55b0c6d0114fc09ab87e2a19a3d2db2cc16ad5de6ac50cdb9d；完整原参数为2650B / Git 38d1023fea08229587901669beb43822a1656371 / SHA256 5db2c090796fbf1c2a543407812f81c46466b3e8e468775aaa51408fb5bfb8f2。九份原科学Python模块及参数的十个角色、十件控制/工作流文件，再加原完整request，共21件均已在当前和实际原源逐path核Git/bytes，完整小原件下载后核SHA256。

真实入口与完整solver、原参数已读；全部科学模块的完整文本导入及文件操作清单已核。唯一外部文件读入是原参数，观察器只取本次生成结果；解析初始几何、seed、全部12支、网格和冻结词由原源码与参数给出。没有此前坐标、报告、ZIP或未知状态输入。request中的 old failure 和未安装三步版本是保留的历史，不冒作本次active source。

原数值环境Python3.12.14、NumPy2.2.6、SciPy1.15.3、BLAS单线程，完整原预算和实际参数不减。需要重新生成时，仅可在公共Actions使用完整原源码/参数，命令由manifest逐字给出；新真实PID、时间与数值报告必须另记。恢复旧报告无需重算。

## 两个原整件

| 表示 | 完整commit | bytes | Git | SHA256 |
|---|---|---:|---|---|
| 当前副本 | 2ee9bcf69325287bda1882074b876ff67cac082e | 50007 | bbf1068c5a150671dfd913919ff13345ff006f7b | a0c325d15dbcbaff4e9cf8b6f266499bad59f6af63a30c93da9482211288a3a2 |
| 原终刊 | ec5a9c4b640cc135627df7ae8e726a73cdc873e6 | 52554 | 8894f6c2184ede917ff723f5d299c6ffa13aea38 | fb1cc815c759b95efd001127140713672921ba6a15edb3c0c65c152fe1041079 |

两整件均已完整取得核SHA。当前整件全读，原/current完整语义差异仅十件源码身份的同值引用归并；科学结果字段无差异。

[完整manifest](https://github.com/Rogerhu12/math-research-public/blob/22f392c6e4de87db596f8e09644a37ed92f8c047/topics/visible-flex-larger-amplitude/notes/2026-12-01-run116-repaired-completed-report-manifest.json) 7957B / Git c3504faef4fecae471292d3c626ace3d7fc8b05d / SHA256 8961ad517ddcc1d6a170f507b9d5750fa11e1aae10836961d8a49f3d175ef501，绑定全部原生成输入和两个完整历史表示。[完整恢复器](../scripts/restore_run116_repaired_completed_report.py) 仅执行小整Git对象身份核验和独占新文件写出：

```sh
git fetch --filter=blob:none --depth=1 origin 22f392c6e4de87db596f8e09644a37ed92f8c047
git show 22f392c6e4de87db596f8e09644a37ed92f8c047:topics/visible-flex-larger-amplitude/notes/2026-12-01-run116-repaired-completed-report-manifest.json > /tmp/run116-manifest.json
git fetch --filter=blob:none origin ec5a9c4b640cc135627df7ae8e726a73cdc873e6
python topics/visible-flex-larger-amplitude/scripts/restore_run116_repaired_completed_report.py --manifest /tmp/run116-manifest.json --repo <independent-checkout> --index 0 --variant original --output <new-report-file>
```

选择current时先fetch表中的current commit。恢复器先核manifest完整SHA，再核固定commit:path、size、整bytes/SHA/Git；输出必须为不存在的新文件。其默认original正是保留终态指针的原根。这不是凭hash恢复未保存的数据。

## 现有消费者与实际计数

根对122件完整且已核SHA的小版本作了新的选定路径/basename/原current Git和SHA及run ID字面扫描，无匹配；它涵盖40个旧request、154/155准备26原版本、157–164的24 request/config、新165全原源/admin及163 A2恢复/首启。99版本当前path同身份，23是明确未安装/历史准备版本，不冒称current。旧完整执行源的动态父分析另保范围：现159/163/164/165只用各自原输入/设计/冻结/精化与明列Python依赖，160只用实际158完整父与本身ledger；该Run116报告不是其数值父。此为有界实际/准备消费者审阅，不声明任意未来代码不可引用历史。

完整资格审阅 48458B / Git eb5f5828747d1189d7975e4ef1811d3c77d00a22 / SHA256 055eb04bd6efa680460357e2075fb68e889447a4fc7581bea62f4ff323d02b81 位于root控制包。原失败116、Run76未闭合的R780父链、118取消未知后缀、98/110/112/121等未完记录以及全部活父都未退。

普通发布器会真实pull并立即核双README、重新核21完整源/参和两个历史path，写本次真实receipt，再只移除此50007B副本并普通commit/push；NFF立即pull --rebase再推。净量必须取实际receipt和成功main census，不提前计入、不重计旧退件。本课题未完成，随后继续完整数学和科学工作。

## 2026-12-08: complete administrative manifest in immutable history

The ended administrative manifest is preserved whole at the fixed link and by the revised recovery commands: 7957 bytes, Git `c3504faef4fecae471292d3c626ace3d7fc8b05d`, SHA256 `8961ad517ddcc1d6a170f507b9d5750fa11e1aae10836961d8a49f3d175ef501`. Its exact fixed-commit content was read and matches the unchanged reader's embedded full-manifest hash; the reader remains Git `29660cd6dc551e61b3c583c268045cbc78eeddb1`. Only this administrative duplicate is removed now. The earlier scientific report saving is not counted again. Full source, independent inputs, scientific conclusions, all raw/recovery objects and unresolved branches remain. In particular the independent pre-repair Run116 failure and all unfinished parents remain protected.
