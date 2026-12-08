# q151 力学计算记录

会话：Mech-q151-4f20805d-20261202。迭代接受、作业退出和物理收敛分别记录。

## 固定完整历史

[截至468的完整记录](https://github.com/Rogerhu12/math-research-public/blob/7b4c914ee7d4d8145f65cffe3ff5a25b79ae8e11/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md)，5653 B，SHA-256 `fc7ef9870ad29b8e67d408119154ff6615f6735f2986a446f467000533932556`。保留467–468及所有更早历史入口，模型、数值、原验收门和图不变。[报告](REPORT.md) · [缺口](notes/global_4f20805d/GAPS.md) · [复现](REPRODUCE.md)

## 469：恢复实测、规则拉取与只读引用核查

468 run48027660136/job147344422241隔离测试已完成，固定52c455ca72f6937afef49fd3c960965d826859a2的verified原件1962 B/77974b8b1173bf13858b3dc4dbd617c3a9a24db71992375992d658400156d199。33件169631 B原文逐字恢复、重复执行幂等、Git index不变；错误位置或原件均拒绝且不写入，窄发布保留定位文件。466因稀疏workflow缺失而在测试前失败的记录保留；本次只修同签名HEAD blob读取。零新增材料积分和平衡计算。

R151首次请求09:26:02 UTC遇API限流403，09:28:34退避重试获接受。实际attempt5/job147351579038公开/私库pull于09:35:36.404262／09:35:39.848842 UTC完成，根及课题README未变；下一公开pull须早于10:35:36 UTC。终端09:53仍不可用，继续用既有Actions和连接器。[原件与执行号](results/source_receipts/actual_468_isolated_restoration_and_R151_after_backoff_4f20805d.json)。

本批只派一个只读引用核查，以执行HEAD内Git原文检查172项明确候选、原151件固定原文及scripts/parameters/workflows入边；未解析动态引用一律保留。实际结果待生成，300000 B只是目标；不替换候选、不执行接收程序。小报告≤25000 B，完整生成覆盖数据仅留Actions归档。REPORT科学正文不变；旧运行说明与runtime原文均留固定提交，当前改小入口。

468 H4软自由270°job147344422116已退出，Step7与12失败、8–11成功，数组归档已留。实际原因与新增有效步待读取，不能作收敛判断或重算起点。H6 F51的147344422693、462四项、464同步返310于09:54仍运行；先核实际归档，再沿原游标接续。
