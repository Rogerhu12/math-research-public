# 完整恢复初猜、真实终态与理想高阶报告的增量恢复记录

本条只登记实际文件保存和校验，不改变任何数学接受状态。最高原完整接受锚仍为 λ=.128/M24；当前 M40 的 1537 节点恢复包仍未接受。独立候补 41928 的首资源观察不表示数值 owner 已启动。

## 实际保存范围

在原 89 份科学／执行原件上新增 **17 份、7,251,643 字节**：

- 完整 C-order 1537×121 初猜 `9cfe33b5…` 与完整四字段存储身份 `4726ccc3…`；原 f953 初猜已在上一增量保存。
- 实际 metadata 准备 `aec05e97…`、历史准备 command `819ce559…` 与当前唯一候补绑定 command `38e677bc…`。
- 原 28569 的真实 join 终态 `7aed2a49…`、旧 retained candidate `bb2b7279…`、原 layout/owner、真实 postjoin disposition `01244c8d…`、已结束的完整 CSR/QR trace、原 stdout 与最后未接受 run。
- 唯一候补真实不可变首观察 `d402d476…`，不是后来覆盖的 latest，也不是数值 child 的 first-start。
- 完整理想嵌套位置全部物理列报告 `b935e736…`（1,550,966 字节）和完整理想 supplied Γ³–Γ⁵ 全列报告 `dbfd8459…`（4,113,935 字节）。它们仍不是 actual binary/libm 或有限核心证书。

每份源在复制前后均实际核 SHA 和长度。上传完成后，17 份原件和17份副本又逐份实核，全部仍相同；所有源文件未写入。仓库源码通过 Git 保存，没有混入本批。所有文件均为已完成或明确不可变原件，没有把活 mutable 指针或轮转 journal 称为不可变。

## 实际结果

17 份原件副本及一份完整恢复 manifest 的 **18 个 create 全部真实成功**，每项本地关联 metadata 均实际成功；helper 工具会话 66067 真 exit 0。随后以 `expected_current_version=3` 对同一原索引身份作 replace，工具会话 34665 真 exit 0，结果明确为 **version 4**、metadata 成功。

当前索引包含 **106 份原件、42,100,954 字节**。原89映射逐字段不变；新索引保存的全部远端身份来自实际成功回执，公共仓库不公开这些私有身份。索引源文件名仍为 `visible-flex-held-10pct-R87-library-recovery-index-20261128.json`，新 SHA256 为 `f8b2e3a72e952025f12dee8fc009f673b0eed33e551987be8784a3798966ba44`。本批 manifest SHA256 为 `c8c89fb373e8cf37fe32c4cdb76a86f6d1a32f2a8743c1f33be178bf011350ce`。

## 恢复边界

630,231,040 字节的临时 CSR backing 没有复制，已清的 factor 也没有复制。保存 candidate、layout 和 owner 不能单独恢复该矩阵，也不把 `safe_for_reuse=false` 晋为 true。完整初猜已足以供未来显式绑定的新完整求解重新组装；这不意味着本条已经重新组装或验证大数组。

外部 `/tmp` 来源的原绝对路径保留为 provenance，同时索引逐份给出安全的 workspace 恢复相对路径。未来命令须明确绑定恢复位置；不得反写旧 command、假称旧执行曾发生于新路径，或覆盖任何活进程指针。旧版本与所有旧原件角色继续可识别；没有删除科学原件。
