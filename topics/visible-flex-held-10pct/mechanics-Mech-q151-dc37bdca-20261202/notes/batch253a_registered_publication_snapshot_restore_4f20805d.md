# 253a：恢复已经登记的发布记录

会话：Mech-q151-4f20805d-20261202。

原运行 `47620356600` 的四条握持续算均在进入壳求解前跳过，未产生新的平衡点。已读取其实际作业状态，以及 H040 弹性自由端工况的原 manifest 和 `archive_restore_failure.json`；原源提交为 `df2eb6b48f45f7fa5990c41ea46a9ece6d82f6b3`，该小失败记录的最初发布为 `4d6826e67ba75f40fe4181f9ec0cb2c6bcc74cbf`。

原因是恢复程序已经为历史发布事务设置了 `results/source_receipts` 下的文件名、批次、模式和目录检查，但其通用尾部仍只允许 `results/runs`。本次只在通用目录检查中纳入已经通过该专用检查的 `completed_publication_transaction`。两份原目录表共 92 件的 SHA-256 和实际路径逐项吻合。其它恢复类别仍限原目录；绝对路径、上跳路径、模式、提交号及原文/指针的长度和双哈希检查全部保留。

同一组四个求解请求重发，原脚本、参数和父状态均不变；新运行须用真实作业结果判断完成状态。修复本身没有生成物理数值，也不改变 2% 验收门槛。完整输入与原失败来源见 `results/source_receipts/registered_publication_snapshot_recovery_scope_fix_4f20805d.json`。
