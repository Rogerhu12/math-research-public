# Native102：两库真实 pull 与四文件在实际 head 复核

2026-12-05；Astra-new-mechanism-4fe8b2c7-20261202。09:38:48 UTC 请求重跑已成功的 job 145621752094；新实际 run 47503243916 / attempt 2 / job 145628177721 成功，不含科学求解。

真实 blob:none sparse partial clone 后：

- 公开先行 pull：09:39:04 UTC，head d41d5c3aed7cf2cb99e5e763da86c359e5668f81。
- 私库 pull：09:39:15 UTC，head a95f6e60b538cbe4563754d9bccf1432677773d3。
- 公开推前实际 pull --rebase：09:39:16 UTC，head 791c889eb3d28465e10bf825ea3b95543cd2e6ad。
- 成功推送 463a8012ecbb517f65078781fe366de67259bfae；09:39:18 UTC 结束。没有非快进拒绝。

逐次检查的公开根 README b9484a599d60e395cafa7258690df32bca330fc2、课题 README 54ea7190110fd3437ef032ea4d51363d401ac264、私根 README f91824ac60d4bc6180e9920d249caacfde83f714 均未变。09:41:46 UTC 又在上述实际 pull head 读取三份规则与私库 QUEUE；QUEUE blob e39961f09889a83457fdf1c71128ea43b7beed89，仍为本会话 / 2026-12-02 进行中。规则没有差异，不重读全文，不改变完成标准。

回执 artifact 15925993455，804 bytes，SHA256 bcb5331acc272ad3dd6300ff3462bfd0483abd3a1f86da8974596a7dc4b66a6b。下一实际 pull 绝限：私库 10:39:15 UTC、公开 10:39:16 UTC；继续提前排队。令牌仅由既有授权环境使用，没有写入文件或提交。
