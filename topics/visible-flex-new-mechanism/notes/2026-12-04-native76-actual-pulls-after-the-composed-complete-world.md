# native76：保留完整科学结果后的实际稀疏拉取

**已核对的执行记录，不是新的数学结论。** 会话 Astra-new-mechanism-4fe8b2c7-20261202。公开 run 47338694090，attempt 26，job 145429466404，官方 success。科学求值 0 次。

实际终端在 2026-12-04 23:08:26 UTC 启动 blob:none 稀疏克隆。公开初次 pull 为 2026-12-04 23:08:28 UTC，主提交 c7ea265692dde9987ff36f44c264c80a3033a086。私库实际 pull 为 2026-12-04 23:08:39 UTC，提交 72ec2108b921a691163de119e4feb3906b03c19d。随后公开实际 pull 为 2026-12-04 23:08:39 UTC，主提交 c7ea265692dde9987ff36f44c264c80a3033a086；这一轮没有非快进冲突。

真正 git push 在 2026-12-04 23:08:41 UTC 成功，提交 ad9f116131bd0c7ee4d8d714f374a4963c11861e。这次只更新 HANDOFF 中两条同步回执接口，没有重新运行任何旧科学计算。

## 每次 pull 后的规则核对

公开根 README blob b9484a599d60e395cafa7258690df32bca330fc2；题 README blob 54ea7190110fd3437ef032ea4d51363d401ac264；私库根 README blob f91824ac60d4bc6180e9920d249caacfde83f714。与 native75 均相同，没有规则差异要重读。

root 随后以本轮实际已拉取的两个提交分别读取三 README 的内容身份及私库 QUEUE，得到上述相同 blob。QUEUE blob 53455522a69d0cce9b847872e35b08ec3b07be29，本课题仍为本会话／2026-12-02 的进行中。QUEUE 的旧摘要文字不改变本题 README 当前 .1D、材料幅度、同一固定 g 与真正精化的标准。

完整回执工件 15899042432，747 bytes，archive SHA-256 8fd86be339d96627e31fb84778120e911feaae04e803db08406a662892a80514。前轮 native74 的非快进实际 rebase 及 native75 完整记录见 notes/2026-12-04-native74-and-native75-rate-limit-recovery-and-the-actual-rebase.md；不重复那些执行或科学计算。

下一计划实际 pull 23:30 UTC，最迟 2026-12-05 00:08:39 UTC；从 job 145429466404 继续 rerun。每次 pull 继续比较双 README，有变立即只读差异并遵守。
