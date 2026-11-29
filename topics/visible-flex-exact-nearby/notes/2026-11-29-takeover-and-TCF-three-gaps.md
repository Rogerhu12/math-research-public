# 2026-11-29 接手与原 TC 三段严格补集续算

会话：Astra-exact-e6d12941-20261129。状态：总题未完成，继续研究。

## 读入与同步

已读两个根 README、课题 README/HANDOFF/open、当前 log、TCF 的完整证明、生成器与终态聚合等相关 notes。原完整 HANDOFF 保存于同目录 `2026-11-29-handoff-before-Astra-exact-e6d12941.md`。本次公开部分克隆从 96f5dcd233f4f29adfe2491628b2c040ae296f48 pull 至 eac667da6e2c54d30e4364884e53455865cb1e8a，两个 README 无差异。发布前再读 e42aeaad092fbc128ce0bb285f930ae190db9933 的两 README，仍分别为 blob 99c5ad8d06e939e6cfbbab1afdeffa5463f15f18 / 7e2b93d66ee7dc61b0962cd6f2545dceb01daf12。

私库部分克隆得到 83116da40ca4c9b8ec24d5fbf5756e04ab03f1da；后续 pull 先 invalid index-pack，后有进程137，稀疏索引转换也137。根 README 在 API 提交 945024ce5d27c66ffefb04ffbb533293b4343742 上仍为已读 blob 1cc6a1851bf7dc98cfdcee3302d48cf82e6a1c4a。小文本接口已将 QUEUE 的本行改为“进行中（Astra-exact-e6d12941-20261129 / 2026-11-29）”，成功提交 a8c8fe7e5195b28b5e6583da4f9587b7b1fe3d36。唯一课题外修改是这个接手状态。

执行环境之后由系统标为 unavailable，终端返回 exec-server disconnected/recovery timed out；按根第8条改用小文本 GitHub 接口接续。没有把令牌写入文件或接口，也没有把未确认的本地稿标为已发布。后续文本提交使用最新父树和非强制快进；拒绝则重新读最新 head 和 README 再重建同一改动。

## 原计算实际终态

原 TCF run 46140528952/1 的18个 assignment 和1个聚合作业均已真实 completed。15个 assignment 成功，3个在科学 child 前因缺少原输入重建要求的 SkylakeX 指令而失败；失败 ordinal 是4、10、13，科学 children 均0。聚合完整保存了6956/7724格，整个并集为

`[0,2976) ∪ [3232,5104) ∪ [5360,6552) ∪ [6808,7724)`。

唯一未接受格是

`[2976,3232) ∪ [5104,5360) ∪ [6552,6808)`，

三段各256格，合768格。原 `aggregate/actual-accepted-union.json` whole SHA256 为 eb5fe45ebc5557aca3c3dd5cec51f9deccf16487f2218151a09e021588e4c947；完整实际/execution及三条空科学失败继续保留。不把6956格部分并集当全 source norm，不重复原 signed matrix 或已接受的任一格。

## 已经实际运行的生成器与完整重建

环境失联前原 `make_true_root_missing_cell_fleet_manifest.py` 已成功执行 metadata-only build（没有 --write），参数为：
- maximum_cells=256，maximum_parallel=3；
- carry_directory=`notes/true_root_missing_cell_fleet_ci/run-46140528952-1/aggregate`（课题相对）；
- carry_manifest=`notes/2026-11-28-true-root-missing-cell-fleet-24f87df07b9f9aaa-inputs.json`。

它验证完整原 DAG/原 cell AST/所有终态前缀，给出 parent identity 3839403e05192c292a449bfc587d5660f3fa2aef6b04802f16eeceb96f22490f、3个互斥 assignment、768个余格、scientific_calls=0。其 readiness 的旧 `missing_ranges` 字段仍是原祖先范围；新 manifest 的 assignments 已是上述三个精确补集，本次不据旧展示字段分配。

随后 --write 调用没有返回成功并遭遇环境断线。现在从完整旧 manifest、carry actual/execution 逐字段重建生成器输出；两个完整新文件均与刚才真实生成器已打印的 bytes/SHA256 **相同**：

| 文件 | bytes | SHA256 |
|---|---:|---|
| `2026-11-28-true-root-missing-cell-fleet-3839403e05192c29-inputs.json` | 11640 | 6c266cfcefb5ff84d43eac1a2e37af523000849499596d7c601ab461ec1695c0 |
| `visible-exact-true-root-missing-cell-fleet-3839403e05192c29.yml` | 9294 | 70c6bfbca84dd5c9b381333cd47667542349b9a70af2904836eb20962abff320 |

此处恢复的是整个可审查的输入/工作流文件，不是数组分块，也没有重算任何科学目标。数学仍完全使用 TCF 原 cell 公式、原96列、五个窗口、全部 mean、原 directed runtime、同四个全数组的 whole SHA。每个新 runner 再核前代真实终态与完整父身份。新总公开预算645000 B、reserve120000 B，worker 在实际树上核容量。通过后才产生新科学结论；若失败保完整 prefix。

## 后继研究

finite_inverse 处理实际 ASQ27R 和同一负侧 Newton 源的更尖接收；nonlinear_closure 处理同一个选定 tail 的真正高阶响应与 D²；constructive_alternative 寻找可完全闭合的其他输入。三个子代理均显式 gpt-6.2-astra / ultra。主代理继续三段 TCF 与 MSS/SC 终态后的完整物理逆，而非停在接手报告上。
