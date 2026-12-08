# 实际 pull 与双 README 读号

Astra-exact-e68bc6c3-20261206。每一成功记录均在真实git pull --rebase之后检查根/题README；失败及只读API不算pull。两已读blob：根b9484a599d60e395cafa7258690df32bca330fc2、题7e2b93d66ee7dc61b0962cd6f2545dceb01daf12。

按根§9/15常规分卷：[截至02:52完整记录及递归历史](https://github.com/Rogerhu12/math-research-public/blob/88f76cd2f427e27ce5077bf3254ffc6bf1a8143e/topics/visible-flex-exact-nearby/notes/2026-12-07-e68bc6c3-rule-reads-through-1044.md)保持原样，原blob444ce8b073a4781915c166b8b300c32fb2d81e20。可用git show上述commit:path恢复；没有删除证明、原始输入或未保存的执行结果。下面保留最近读取并续记。

### 2026-12-08 02:28–02:52 原生恢复与实际规则读取

以下均实际 git pull --rebase 后查双 README；根 b9484a599d60e395cafa7258690df32bca330fc2、题 7e2b93d66ee7dc61b0962cd6f2545dceb01daf12 均未变。

| UTC | 执行者 / job | 实际 HEAD |
|---|---|---|
| 02:28:08.522274322 | matching 新完整 Rayleigh CI run47971004099/job147156790416 | 764b0fc7d86f8d269b48a1e2b7d51c0ea51a21c5 |
| 02:34:44.604267 | 纯规则+容量 run47969585632/job147159916816，global CAS后 | e67b96318e4554dcacc71d0e679bc37e4848c5e2 |
| 02:37:15.982132548 | matching 隔离 native clone | f4a5e88ec37dcffb66d6daec9b90d7367c0e8b44 |
| 02:37:39.017106 | root 部分clone native pull | 15f128e8556645b81ee7fd6ae7bb5b60048bc79c |
| 02:37:55.925316 | global native pull | 6c2398d4fa9597b132c18a13d35e4f4f2dea826f |
| 02:39:23.285847644 | amplitude native pull | c1a0fb9e40d7d8341c69ae8a0b56da3a70f1cee7 |
| 02:43:48.017148 | root 隔离 native pull | 25448c34edaea64f28151822907daf683e567f83 |
| 02:43:48.412079 | global native pull | 25448c34edaea64f28151822907daf683e567f83 |
| 02:52:50.400686 | 纯规则+容量 run47969585632/job147167948786，root R597 CAS后 | 445c05f97e030d3598e1f7708b0dc4fd12f8323d |

02:34:46.811905Z metadata为199881743B/17747files，treebb9b9490d45605570c1760ad1cdcc9b9fa7da8f2。02:52:53.141870Z最新metadata为199905948B/17753files，treecb06f5a4388fdf7d3b02c2594be166753b29e5c9，余94052B。均只统计tree，不物化全部blob。

02:41 tmpfs重置；root小workspace clone在满盘时只移走自己的可重生34MB clone，不动physical cache。02:48原生科学push进程失联，远端404确认R597两新文件未到，未声称成功。02:51:39 Contents CAS后即时原生pull仍502；02:52:37启动既有纯规则job，实际成功后补推e63abf90/e9eec9a1，主证857ef14e。被环境清走的草稿从完整会话代码及有向结果恢复，没有重播旧物理计算。

### 2026-12-08 03:37 实际pull与容量

原生03:37 probe仍无可选环境，随后运行已有纯规则job147187564675（run47969585632）。2026-12-08T03:37:30.146440Z真正git pull --rebase后HEAD为64860ce5c18400b2957a5397d2efd821e0a39315；根/题两blob均保持首部所列，无差异。此job不运行任何已成科学计算。

03:37:32.522568Z同HEAD的topic treedcb0ade4c7138be2ffb787a49792444167cc8abe：199938189B、17756files、余61811B；这是本次分卷之前的大小。

03:39 ledger写入遇main CAS冲突；立即原生pull尝试仍无可选环境，随即重启纯规则job147188457173。2026-12-08T03:39:38.073753Z实际pull后HEAD857271d470ab9396556960bb4aaf77c84d66e933，双README同；实际日志已读后才重试。03:39:40.501965Z题tree1096e8a1a94e968d544bc523aaf2cca35300b3d8：199953972B/17758files/余46028B（此分卷前）。
