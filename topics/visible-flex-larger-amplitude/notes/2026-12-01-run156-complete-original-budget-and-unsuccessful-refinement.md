# Run156：原预算完整结束，固定度量细化未成功

**数值证据／失败尝试；课题未完成。** 本记录只陈述原生产者完整小报告和官方 artifact 元数据。原科学输入、阶段预算、固定度量与结果字节均未改变。

## 实际执行与完整输入

原公开 [run 46519269848](https://github.com/Rogerhu12/math-research-public/actions/runs/46519269848)，job 142203280356，源提交 c8679fd6782edf31091678283fa924faa130f31a。原子进程 PID108982 于2026-11-30T23:33:55.088072+00:00启动，2026-12-01T02:21:18.901873+00:00自然退出，退出码0；生产者记录 scientific_budget_complete=true，12阶段共256次原迭代全部完成。

完整原 [request](../computations/run156-static-ellipse-request.json)、[参数](../computations/run156-static-ellipse-parameters.json) 和 [delivery](../computations/run156-static-ellipse-complete-delivery.json) 继续原位。实际驱动为 scripts/resume_20261130/r1221_run156_static_ellipse.py；完整模型、原几何读出与依赖闭包见 delivery。全程并未把剩余阶段变成较小试跑。

本记录所读 [原完整生产者 note（固定历史逐字恢复）](https://github.com/Rogerhu12/math-research-public/blob/2f9e831fb56d35fdec15271148cb271d80c9064f/topics/visible-flex-larger-amplitude/notes/run156-static-ellipse-46519269848.json) 为69185B、Git 50dd09fdd83520929015142c7622c71cf633403d，SHA256 c6948842fd965114f6d6e5c6d6bb72681abff494563254dbf5442909b7da0373。该版 observed_utc=2026-12-01T02:21:18.956480+00:00，已原样记录完整12阶段小结、真输入字和最后科学状态。

## 原固定度量上的完整细化

前三阶段允许共设计初始度量。其后唯一冻结的度量系数SHA256为8909573af1228172714764340a6f49a25445a588bc624f01498738b2405fc4d2；实际冻结路长3.2485345106166426，显式prefreeze log-E bump为0。所有fixed和refit阶段都使用这个相同冻结量。以下数值直接抄原完整记录，没有新的科学计算。

| 原阶段 | 实际迭代 | 接受次数 | doubled节点数 | doubled最大相对Gram算子误差 |
| --- | ---: | ---: | ---: | ---: |
| design-00 | 24 | 17 | 23232 | 0.1694526063514255 |
| design-01 | 24 | 18 | 24192 | 0.0841443748502182 |
| design-02 | 32 | 0 | 25152 | 0.08206582147181485 |
| fixed-00 | 12 | 0 | 25152 | 0.08206582147181485 |
| fixed-01 | 16 | 0 | 31808 | 0.08260556067752711 |
| fixed-02 | 20 | 0 | 43776 | 0.08225497239552326 |
| fixed-03 | 20 | 0 | 57376 | 0.08230051325307164 |
| fixed-04 | 24 | 0 | 73216 | 0.08235234433633254 |
| fixed-05 | 24 | 0 | 89760 | 0.08230856507473816 |
| refit-00 | 16 | 0 | 108256 | 0.08233358112074352 |
| refit-01 | 20 | 0 | 149856 | 0.08232027242229134 |
| refit-02 | 24 | 0 | 196800 | 0.08233166046527529 |

每行均原报 every_declared_node_evaluated=true。固定度量后的九个阶段全部零接受；末三个原refit误差没有向零或机器容差下降。最后误差0.08233166046527529已明显不满足1e-6，因此这次原输入未达到度量标准。退出0和“预算完整”仅指原程序完整执行，不等于逆问题求解成功。

最后原全字为16729B，SHA256 baf5f89d9263962f2b9061e91d3c27e876f6d9a26018dd60bc352d6d2d610810。最后阶段原五个相位几何读出均finite=true、feasible=false；原采样初始直径4.470898684528807、法向pair半径0.05972578309301138、最大主曲率绝对值9.5969306601336。它们是原离散观察，不是连续reach下界、全域证明或一般不存在定理。为什么每个固定阶段未接受步，仍须原完整trial内容或一个明确定义的新科学诊断解释；不能单凭本小结把某个约束猜成已证原因。

## 完整原输出与上传

官方API确认 artifact 15444643626，名 run156-full-46519269848-1，10184747B，SHA256 4cb4b1d37b4cf5356ee5bde90ec73dcd1a44fad0ca902d2a677283d37f2daba0；2026-12-01T02:21:35Z实际创建，expired=false（2026-12-01T02:41:15Z查询）。原workflow第5步科学执行和第6步全输出上传均success，第7步上传后普通发布仍in_progress；本记录不伪造该行政步骤的终态。

原 complete-original-final.json 为91372B，SHA256 c1672278b63bf8bd3fa6417295ed09a6ff305d173f28f605bd611a9020391623；原 raw-object-inventory.json 为146174B，SHA256 dc7e7ded28bcae743591efeb74c9572e71ec9e400dfea79214c49cfcf5649ac2。此处这两项采用生产者完整身份，不声称已读取其正文或自行逐网格核验。整个原阶段报告、字与网格留在实际完整artifact；不把大原件分块传进对话，也不为它们另建仓库存储。

生产者真实pull于2026-12-01T02:21:22.271214+00:00至3eaf1139e8c5df50287c505b52982f13fc8841dc，随即核根README99c5ad8d06e939e6cfbbab1afdeffa5463f15f18与本题READMEae89a2f979b9505f32f3c8fe44a30b97d63e249e均未变。root继续以现完成标准推进真正共同metric闭帽：Run157原12个设计种子、唯一冻结和全部F1–F3预算，以及实际无限函数边界匹配，不把本次失败当课题结束。


## 2026-12-07：完成派生记录移出当前树

按根README第15条，仅移出上列已自然exit0、全部12阶段/256原迭代完成的69185B生产者JSON。此完整数学报告、全部十项原源码/参数、完整request和16910B delivery继续原位；已逐一核当前Git blob、字节数及SHA256与原完整输入绑定相同。没有移除独立科学输入、尚未完成原件或改变任何失败结论。固定历史逐字恢复、原完整科学重算命令和全身份表见[退库记录](2026-12-07-generated-actions-retirement.md#run156-complete-derived-observation)。
