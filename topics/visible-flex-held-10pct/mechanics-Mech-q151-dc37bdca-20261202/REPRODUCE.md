# q151 工程复现入口

会话 Mech-q151-4f20805d-20261202。[完整固定原件](https://github.com/Rogerhu12/math-research-public/blob/a4460e23d04dd6bca90cb9c297e4860c256e104f/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md)（13026 B，SHA256 `a74b3c27def0ba543fc969d51c6b501a7a75430e3cff4a28cd39f77efdada487`）保留截至532的全部命令、档案、环境、哈希、旧来源入口和实际运行号；[报告](REPORT.md)、[缺口](notes/global_4f20805d/GAPS.md)、[当前运行](HANDOFF.md)。

## 模型和来源

沿用H150/D150、PA12 E=1300 MPa、ν=.38、几何非线性及材料线弹性Koiter。驻定2e−5、相邻2%不变。只使用已签原场、原材料积分、原控制和原验收量。大数组仅在运行归档；Git中为生成脚本、参数和小JSON/CSV/PNG，单件小于5 MB。

每个物理计划及未来纯读模板明确记录脚本、参数SHA和实际run/job/source及ZIP的bytes/SHA256。未来执行与档案未发生时留空；实际回执到后绑定。纯读只读取已保存原数组，不新求平衡。手力、矩和应变取哪个场及是否已驻，按REPORT及源文件逐项区分。

## 已派物理与纯读

532固定提交 `a4460e23d04dd6bca90cb9c297e4860c256e104f` 的 `parameters/extension_jobs_4f20805d.json` 只有两个作业：H080同步返310°原十步和493块续算；H040软270°516实际档案纯读。真实run48231524558，两job分别148056342223与148056342160。原脚本、当前方向、材料游标及原381/K20身份均保留。详参上述固定完整复现原件，不能把归档退出当作达到验收。

H080自由50°530、H020软295°526、H080软同步657的518，以及265°522、275°519继续各自原保存状态。H040返105°未来TOTAL梯度提议仅静态审核；H060首A仍不匹配，后继输入未绑定。

## 本批533：历史源码签名

准确case为 `retain-historical-reception-source-signatures`。运行现有工作流，入口为 `scripts/measure_registered_historical_reception_source_signatures_4f20805d.py`，参数为同stem的JSON及job文件。命令参数由当前master原样给出；脚本首先核计划SHA和自身SHA，再按计划固定530提交读取164件显式源码及已签恢复器donor。

该作业不执行被读取源码，不生成平衡或材料积分，不更改工作树/index。唯一成功小输出 `registered_historical_reception_source_signatures.json` 含完整SHA向量、执行身份与拟生成定位表/恢复器三签。只有实际签名到来、root按相同格式重建并全核后才发布源码定位与恢复调用。当前两个Step6仅为这个准确非数值CASE增加早退，其他CASE仍执行原恢复。

## 完整过程文档

532的GAPS、RUN_LOG、REPRODUCE、HANDOFF及runtime原件均保留在同一工程目录的固定Git提交，当前为短入口；没有删除数值来源或改变已接受结果。读固定原件时先核其bytes/SHA256，跟随其中完整历史链接即可恢复更早过程。

原生终端仍不可用时由Actions原生Git完成真实部分克隆/main pull及计算。规则任务单独每小时内拉取两库，根README有变才读差异；不修改课题README、QUEUE或研究会话文件。

## 537补充

先按 `parameters/registered_historical_reception_source_locations_4f20805d.json` 恢复164件历史源码。现有Actions第二Step6在旧消费者之前自动调用 `scripts/restore_registered_historical_reception_sources_4f20805d.py`。独立检出可在本工程目录执行该脚本；它核当前位置/原文三签，从固定530恢复工作树原字节，索引保持定位文件。表48856 B/SHA256 `7237df4ba633d0c9e9c660d7b4052094135cddf72b448820c5dbd0adf0ba86b4`，恢复器5116 B/SHA256 `beefb52eeee9a3ca009d8fbe0a08429d8814a4a684ad0f8dfee7ef883b772204`。

本批master四项均有独立job JSON。H040新policy/helper/worker/reader及未绑定未来模板共八件来自已审1c548eb8…；实际物理起点仍527的42步和i42/1771。既有科学记录不重算，新提议的真实数组/模型证据另存完整归档，纯读按真实端点校验。H060三件来自0430de57…，先精确获取528固定Git证据，再调用原完整构造并保存A/W/H0观察；任何原矩阵hash不符仍按原检查停止。

H080软同步657的纯读计划绑定518实际档b21e1739…；软275°纯读绑定519实际档85795675…并保留original_manifest=null。均为原读取器，CLI仍为--plan/--plan-sha256/--grid-dir/--out，不新增积分或平衡。两项实际执行号将在本批工作流产生后登记。

## 538原字节交付

当前master只有两项交付任务，入口 `scripts/receive_complete_JSON_outputs_of_registered_completed_jobs_4f20805d.py`（9381 B，SHA256 `6d95206ab61bfdc66f497a287e39183982704b6636729c2dd8ba4485929ba8b4`）。两个独立plan/job明确原run/job/source/attempt、Step7/10/11/12结论与官方ZIP身份；脚本运行时重核这些条件，原ZIP解压后每件完整UTF8 JSON均须小于100000 B。输出保留原字节、路径和新交付来源单，不运行原数值读取器、不拼接文本片段。H040输出位于original_532_reader，R25位于original_R25_reader。原成员SHA在实际取回后测量，不预填。

两个准确非数值CASE可早退Step6；其他CASE及已有源码恢复次序保持。原作业失败只发生在小文件提交步骤，不据此重跑已完成的读取或物理计算。537四项实际身份见RUN_LOG；其master固定于0a525079b7afa9ec5786033477fac1d4853b0159。
