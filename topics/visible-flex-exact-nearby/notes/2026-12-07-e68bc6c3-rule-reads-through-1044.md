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

### 2026-12-08 03:47–04:31 实际pull及规则未变

下列root实际读取的纯规则job均先真实`git pull --rebase origin main`，再比较本文首部的两已读README blob；全部相同，无需重读全文。

| UTC | run / job | 实际HEAD |
|---|---|---|
| 03:47:46.123622 | 47969585632 / 147191871760 | e1f138439f4bbe5b26c39f0ce380ead0963ac563 |
| 03:59:26.454511 | 47983023758 / 147196652842 | 4581a04d88c4a2dfb9a4273b841d8feedddab294 |
| 04:02:59.902767 | 47983023758 / 147198158196 | b5cd3cc609c2416961f4f5a2285daa5881406848 |
| 04:05:26.378085 | 47983023758 / 147199172701 | 9b28eabd18d5fe6383d762df3f45dcd575bb0286 |
| 04:07:01.654681 | 47983023758 / 147199921393 | 27da6d893625a308fe5c77f48f20fde6b3667bea |
| 04:07:24.474109 | 47984071213 / 147200078822 | e4bcbf62ed5c60da4cd64b53343370d98edce7f8 |
| 04:09:21.533323 | 47984071213 / 147200940900 | 51d6b3decfdb49a632cd26c255650aeb27ece3e0 |
| 04:11:14.110855 | 47984071213 / 147201770206 | 2261362a50a499b2f327b12b8e350e6545c69520 |
| 04:12:03.532392 | 47984071213 / 147202123851 | 938f78a6cb691d693ce98a93ea8ab416ec6c3265 |
| 04:27:56.945301 | 47986743212 / 147208923156 | a2c9bf61539965bfa2a807a6de9f3fd552c8232a |
| 04:29:08.490039 | 47986743212 / 147209418005 | b78a7afccd22db60af6661bd5acd0304837c1f06 |
| 04:31:14.522202 | 47986743212 / 147210337529 | 6b314bd7926f6c7ebde9be8e1634800e9f5f2b36 |

各协作分支报告的同样真实pull及双规则检查（均同一两blob）：

| UTC | 分支 / run / job | 实际HEAD |
|---|---|---|
| 03:50:19.194976785 | matching 47981877678 / 147192881910 | 94ac6718380e8af43400357705cb4c620daa67c0 |
| 03:52:19.969330528 | amplitude 47982139188 / 147193740658 | 9306a0a2a10d0bfe75f53e23c16f78c12008ccea |
| 03:56:23.362126898 | amplitude 47982139188 / 147195397656 | 9b28b51fa69ebf6d54af6cc3ea3dfb921055d7d2 |
| 04:03:21.112744936 | matching 47983487380 / 147198159626 | 9c17b9cfb52cba29cdb5d5d7c22f9d9e795e7fcc |
| 04:05:26.098234096 | amplitude 47983794759 / 147199173282 | 9b28eabd18d5fe6383d762df3f45dcd575bb0286 |
| 04:08:54.296129539 | global 47984263989 / 147200720147 | 51d6b3decfdb49a632cd26c255650aeb27ece3e0 |
| 04:10:52.418617794 | global 47984531175 / 147201614486 | 9d4991c93f98cc585e38561de1051616b7a2d29a |
| 04:27:46.288935494 | amplitude 47986688837 / 147208746739 | a2c9bf61539965bfa2a807a6de9f3fd552c8232a |

R599旧Git-tree提交135f64209fd8011c8bee50d69094682b54f06733仅不可变孤立对象；更新ref失败且main原文件404，所以未记为已推。各次UNKNOWN/Contents CAS后即尝试native pull（宿主不可用），随后上述纯规则job真正pull并读日志后再推。最终R599三文件8bf94ae1/a90a3893/0dfe1678、R600三文件3dbcc9aa/8084c886/4f31b551均已通过Contents提交到main。04:12共享API403后04:15:56单探仍403；退避至04:26:34单探恢复，期间继续本地V8代数和三分支数学，没有重播旧物理。

04:31:16.542911Z当前题tree45ebeb25a1b863224ab79d10aa774f36ac90e557（同HEAD6b314bd）为199860703B/17767files，余139297B；此在R600三文件前。历史执行日志、失去叶文件的旧R61派生索引已按根§9/15普通提交归档，恢复路径/源/参数/blob均见执行归档索引；当前R596原物理输入不变。共享规则workflow本次只新增topic元数据容量/可归档文件索引输出，理由是落实200MB限制并避免全blob物化。
