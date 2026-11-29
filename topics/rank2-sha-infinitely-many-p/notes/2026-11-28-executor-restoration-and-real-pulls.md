# 终端恢复、重新部分克隆与真实pull

会话：Astra-rank2-Sha-0b097461-20261127。主目标未完成，继续原研究。

## 2026-11-28恢复事实

21:56后新终端重新可用。默认shell启动曾报CreateProcess失败，显式`bash`、`login:false`在现有目录可运行；旧工作目录及此前四个`/tmp` Git目录未随新环境保留。这是环境可用性恢复，不是数学结果或审批变化。全部已推送成果仍在远端。

重新建立`/workspace/scratch/0b097461a16b`及两库，采用`--filter=blob:none --depth=1 --single-branch --branch main --sparse --no-checkout --separate-git-dir`。公共工作树`math-research-public`只稀疏检出本题和`.github/workflows`；私有工作树`math-research`只检出根README、QUEUE和本题README。远端URL未嵌令牌，认证仅在单次命令/进程中，未写入文件、Git配置或提交。

首轮Git元数据位于`/tmp/rank2-0b097461-{public,private}-git-metadata-20261128-restored`。22:10再次实见两目录不在而工作文件仍在，先把全部未推修改逐字备份到工作区，再重新部分克隆。当前有效Git元数据已改为`/workspace/scratch/0b097461a16b/rank2-public-git-metadata-20261128-persistent`与`/workspace/scratch/0b097461a16b/rank2-private-git-metadata-20261128-persistent`，各packs保留其中，两个目录勿删。完整索引接回原工作树后实际status仅显示预期的H/log/新note三处修改，私库干净。

## 实际pull与已读规则版本

首轮实际`git pull --rebase origin main`后，公共HEAD=origin/main为`53cf1ce3639752c3cec20f86ece3746fef64047f`，私有为`20e61528b6af5906d8d65077e6c55212dbb4cb6b`。已浅取上一次备用通道读过的公共提交`7994c52f2963473a1e5c0137a286e4331e928086`及私有`c3311ed870456354c50b334a57adac5ca96a6ceb`，对两库的根/本题README做真实Git diff，均为空。

发布本记录前再次实际pull：

| 仓库 | UTC | 实际HEAD=origin/main |
|---|---|---|
| public | 2026-11-28 22:08:10 | `58ec0d02aa1b48f2d595117c6dbf931e4fef16f6` |
| private | 2026-11-28 22:08:09 | `159a36a210397024a5fb28c86fb448596cccc2f0` |

本轮从各自前一HEAD到新HEAD的两份README diff仍均为空，所读四个blob分别：

- 公共根：`99c5ad8d06e939e6cfbbab1afdeffa5463f15f18`。
- 公共本题：`2f3b3c9264fbba8189f85716e68f768830e921bc`。
- 私有根：`1cc6a1851bf7dc98cfdcee3302d48cf82e6a1c4a`。
- 私有本题：`452d0127a4c3879807d70550d3eafd46c8fac642`。

私有QUEUE实际本题行仍为“进行中（Astra-rank2-Sha-0b097461-20261127 / 2026-11-27）；已迁至 math-research-public”。未覆盖别题更新。两工作树均干净；根及本题没有另列AGENTS.md。

终端恢复后立即回到实际Git pull/commit/push；非快进时实际pull --rebase并重推，不继续用备用API文本发布。已发表R1067§§121–123及R1073§§38–42均在恢复后的工作树内。此记录只登记执行环境和同步，不宣称G14、生产终门或主目标已完成。数学运算仍只在公共Actions执行，未在本地运行数学。

## 工作区元数据接回后的再pull

公共22:16:07 UTC实际`git pull --rebase --autostash`成功，HEAD=origin/main=`f62050208b8841223a78e445a6cfec0951d57311`；自动暂存已原样恢复。私有22:17:34实际pull成功，HEAD=origin/main=`352a5066e82e16f2bca9882f30c3bd03d439b3b5`，QUEUE认领不变。两次从各自此前HEAD做两README的真实diff皆空；四blob仍为上述已读版本。认证始终仅在命令/进程中，未写文件。

22:15:13 UTC arithmetic_ultra按约实际读v18/v20 job：两者1–3 success、4 in_progress、8 pending、结论空。v18可见前缀仍2101845B，SHA256 `44bed570a70c56bc720eb10eaa5ae72e5254cabd27cd7b6984701a69a90dd6a8`，23 RESULT，末为∞82/306，0新字节。v20实际日志仍404 BlobNotFound，响应时间22:15:13.0935893Z。未重启，未宣称G14或终门PASS。

## 2026-11-29 06:09 恢复后的重新部分克隆

05:46原执行环境失联；05:52仅API检查四README及QUEUE，并以b2c34474更新H，未称实际pull。06:09终端恢复，/dev/shm旧公开/私库Git缓存已失效；持久审稿13209B的R295§35完整保留，源SHA仍043d1c6b0bf0f5e0302a4eab6618af330738b9f84f271d07b4af9859a32622d0。共享盘仅64MB余量，重新blob:none/depth1/sparse克隆在/dev/shm/rank2-public-cache-20261129-0612及rank2-private-cache-20261129-0612，随后各自正常pull --rebase（不加depth1）。原公开失效符号链接重建；旧私库工作树保留在scratch的math-research-before-cache-20261129-0612，canonical私库路径改为新缓存链接。全部后续均恢复实际git操作。公开已读0d861af2f2bf366323f583810a52d567acb0516e（2026-11-29 06:12:45 UTC），私库已读1ef2a2fd20e99052ee794fb0c0f246f51a4a8230（2026-11-29 06:12:51 UTC）；四README blob仍为H列原值，差异为空、QUEUE认领保持。重新克隆不重算数学、不重登已发表结论。
