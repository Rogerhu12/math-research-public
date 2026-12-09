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
