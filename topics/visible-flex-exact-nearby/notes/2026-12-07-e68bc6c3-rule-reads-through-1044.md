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


### 2026-12-08 04:31–05:16 实际pull及容量

各次均在真实 pull --rebase 后核双完整 README blob，仍是本文首部两值。root 独读纯规则日志；其余为协作分支已读原 job 的报告。

| UTC | 执行者 / run / job | 实际HEAD |
|---|---|---|
| 04:31:39.847458533 | amplitude 47987159212 / 147210290455 | 62d74a3b001cc96210c5ca2d700be61e10a1a3b5 |
| 04:38:30.318812159 | matching 47988068280 / 147213280337 | 8688f958a683aeccf3d397f2b76d93fa0829d3b1 |
| 04:40:24.450125 | global 47986743212 / 147214154423 | f3804caa9061639bb5fa8328e06b5e9540000dca |
| 04:57:32.743589 | root 47986743212 / 147221229089 | 8312c22a99768b7bf0bc639c09780f21f6ac1771 |
| 05:05:04.604791 | root 47986743212 / 147224341246 | 04518362369f0f31babbad3bd69333cd80ded880 |
| 05:16:10.463104293 | matching 47991328566 / 147224018995 | 3d9bb59724580ef9ea28b3050c3f5f49533eb1de |

R601曲率恒等式附录在04:57 CAS后即时native pull仍失败，纯规则真pull读后推08767eb5；05:04 amplitude CAS也即时native尝试失败并触发上表05:05纯pull。matching 05:08 CAS在其05:16实际pull后继续。05:13:22再遇共享403，统一退避，05:26:13单探恢复；期间新科学job后台继续，root完成C2消费者及真实phase二阶公式，未把失败记为成功。宿主仍无可用环境。

04:57:35.189004Z题tree9065b738bd1339d142fd02bfb30aba4bf74ad0de为199953845B/17781files。依根§9/15普通归档3份旧fourfold再生manifest共439002B，原样历史08767eb590a6ca83de96938e87057472fccb6c23、源/参数/哈希及恢复路径全见执行归档索引749f86ae；三目录已无其列出的叶文件，当前threefold原输入全保。05:05:06.281950Z实际treeb4ed91fdc0c35e98761399fca8819809d801f686为199519055B/17778files，余480945B。


### 2026-12-08 05:27–06:15 实际 pull 与新消费

以下双 README 均与首部 blob 相同；root 逐一读过自身和 pure pull 原日志。其余注明为协作分支读日志报告，不虚记成 root 独立执行。

| UTC | 执行者 / run / job | 实际 HEAD |
|---|---|---|
| 05:27:08.170087438 | amplitude 47994331285 / 147233891457 | 56262fe4c5c1eb965c902955bed3a33b71d49d1d |
| 05:27:53.065798139 | root 47994443470 / 147234264803 | 43015dcf913eda4c9ebe55c5049ee42d3df2ad97 |
| 05:27:58.759574853 | global 47992489521 / 147234285156 | f8e89d81fbf9c9e824034849d5440bb222ad0f69 |
| 05:33:10.701740515 | global 47995139535 / 147236559245 | 74d977c7a73d9a325d1c023736a3eb1e2b87c47d |
| 05:46:00.380194 | root pure 47986743212 / 147242024030 | a8d1091ae7feaa6bea283a3e8290080a634d5539 |
| 05:49:55.639363880 | global 47997305919 / 147243704585 | f96d4ecbc7f430730bcdcbeb919210b99e06c15f |
| 05:52:20.469734269 | root 47997614857 / 147244714910 | a603fc3863f32fd2de4a7ec8a43378e669f659f6 |
| 05:54:51.883082834 | amplitude 47997931151 / 147245748961 | 21f16a17cd23de46f13e4df8174e86e5cf947007 |
| 05:55:45.492501 | root pure 47986743212 / 147246152008 | 7108fc6a56231742186b6e92c6610b1216a0a7eb |
| 05:56:33.677277225 | root 47997614857 / 147246480348 | a918c0087566c36ff9dc063ac0fd42513d6e36fc |
| 05:57:24.640345495 | amplitude 47997931151 / 147246810939 | 47b970f6922de6f39175923d7dcee721305fe5a1 |
| 05:59:12.194803384 | amplitude 47998465695 / 147247518523 | 4243ea0d32b61c0923bf71c86e3cc9d7eb41ba79 |
| 06:08:37.114703442 | matching 47998905655 / 147251339484 | a3bf10d2cdf1950e3f623d2c8b976a4d166195f1 |
| 06:11:07.932065543 | amplitude 48000102749 / 147252869107 | ba67d2c18b336b16327c8b118e7510c253ee120e |
| 06:11:08.238412848 | amplitude 48000102749 / 147252868631 | ba67d2c18b336b16327c8b118e7510c253ee120e |
| 06:11:08.527239890 | amplitude 48000102749 / 147252869105 | ba67d2c18b336b16327c8b118e7510c253ee120e |
| 06:14:10.287188 | root pure 47986743212 / 147254259651 | 6851c16d638f12aa01ae408355a76eac78b78f74 |
| 06:15:22.672532617 | root 48000692641 / 147254790288 | 7964809b511917c8b2f61e0fa0e2c5d1e1844304 |

05:40–05:54 安装级 artifact API 限额使首次 R603 真脚消费者未进入科学计算；05:55 恢复后只重试该失败 job，05:56 成功。05:46 pure 的 pull/双规已通过，但其后容量 API 403，故未虚记容量成功。
06:13 root 新双侧基场源码创建 CAS409，立即 native pull 仍因失效环境失败，随后 06:14 pure 真 pull 完成双规检查，才重推 db8ca460。global 06:14:03 的 CAS 由稍后的同一真实拉取处理；两分支各读日志。
容量 05:55:47.429926Z：tree812b28425961b5225ea983247c5c6b84b94a938e，199689352B/17803files。06:14:12.116656Z：tree2236a362ac0dafaf11c28c00c12b512aacb5d6a5，199779753B/17822files，余220247B；新原场、大数组仍仅在已有可寻 artifact，当前科学没有复制旧输入。

### 2026-12-08 06:22–07:10 实际 pull 与继续消费

以下每行实际 pull 后检查两 README，仍与首部两 blob 一致。root 行均独读原日志；协作行按该分支读原日志的报告登记。

| UTC | 执行者 / run / job | 实际 HEAD |
|---|---|---|
| 06:22:14.793201581 | matching 48001598866 / 147257782699 | 1cd5480c7beb2e1ee80a5c155b0ebf3ac1b6a0ce |
| 06:30:44.339298 | root pure 47986743212 / 147261387949 | 4518892a3807eb9ba5c15ac2d274b004ab4099d6 |
| 06:33:49.500580670 | global 新消费实际拉取 | 2e04d356a3520db3c3341c9ee9188b8fa2bb1bdc |
| 06:34:04.059115271 | matching 48003258050 / 147263239328 | 2e04d356a3520db3c3341c9ee9188b8fa2bb1bdc |
| 06:45:33.382656 | root pure 47986743212 / 147268460185 | d74f6934d999fce69ee11fd43018b8d373055636 |
| 06:49:44.823732556 | amplitude 48005424485 / 147270386745 | 0e7f37a843bcfd99c38af1379cfb168f84531a5f |
| 06:55:34.834692003 | matching 48006240203 / 147273029914 | 265e464e21059c7d4cf54c52b7df6ebe1a7c61ed |
| 06:58:22.252167750 | root 48006614226 / 147274281291 | b5806898865f2025b31258f377cc4967a45a165c |
| 07:00:55.647407117 | root 48006614226 / 147275344759 | c53fee19d0aa6c8267980130325b4d46cbcb830d |
| 07:03:28.602376827 | amplitude 新完整 literal 消费实际拉取 | f989af7685db84814eb9293814d0f21d1724b5c4 |
| 07:08:14.837706398 | matching 48002615760 / 147261149843 | 643cd3a8db26a958a3620aec7bf39c7fe49c62b9 |
| 07:10:13.143237818 | root 48008280404 / 147279723854 | 6e89271f111fd3e0f120227a234e59478d939a39 |

06:24:17 共享配额403后统一退避，06:27:57单探恢复。06:30和06:45 pure均未运行已成科学，只pull/规则/容量；各CAS后先尝试native（环境仍失效），待实际pull成功且已读双规才重推。matching07:05:53 CAS在其07:08真实pull后补推。
06:58 middle新消费者首格因Ball倒除接口失败，修后07:00实际运行遇原粗跨根盒不能给截断中间的负曲率下界；没有报成通过，增加新控制范围的Q160截断细分。07:10新消费者还未入数值即遇artifact内部目录假设错误，改为递归唯一文件/hash定位。只重试这些失败的新消费，不重放既成物理计算。

容量06:30:46.362188Z：tree4cd79585889b357049e8a2fc34affaaabf099be2，199556398B/17829files；06:45:34.957814Z：tree21ffd47d8463028e6158fb4017568a256c70c838，199630879B/17842files，余369121B。06:28普通归档三份旧fourfold可再生manifest，完整恢复方法/源/参数/blob已在归档索引4fac75ec；当前threefold原物理输入和有效bank未删。

### 2026-12-08 07:11–07:29 继续实际 pull

双 README 均仍是首部两 blob。root 已独读下面自身日志，其余为协作分支报告已读的原日志。

| UTC | 执行者 / run / job | 实际 HEAD |
|---|---|---|
| 07:11:33.186186166 | root 48008481611 / 147280368092 | 63f481af623e49065b90a5377baee3647c72f253 |
| 07:12:42.597880218 | matching 47998180140 / 147280834462 | c275d3e3ee81cda6338ebc9b04a8d54e9155bfe6 |
| 07:21:43.153962176 | amplitude 新完整原源消费 | 789c32b58b6172a86ad02166ed9c2bb6b3e2a96d |
| 07:29:12.439338 | root pure 47986743212 / 147288691097 | 88b266860fb1eefc52178a3ae2f2990086cc152e |

07:11 原中间曲率/ηξ速度新消费者实际通过，12a9fbd1/31f71547及artifact16143803530。07:28新的任意C2 scalar根区mixed收据遇main CAS409，立刻 native pull --rebase 因当前失效环境失败，随即复用纯规则job完成07:29真pull/规则读取，才补推ea28cf92/42940625。期间继续有向代数与证明，未重跑任何旧物理producer。
07:29:14.430239Z容量 tree1213f3687d5b7b6c304c8f69cedc3ada33bc3bea：199779641B/17872files，余220359B。新大数组仍在可寻CI artifact，当前源与母bank全保。


## Continued actual rule reads, 2026-12-08 07:33–08:15 UTC

All rows below read root b9484a599d60e395cafa7258690df32bca330fc2 and topic 7e2b93d66ee7dc61b0962cd6f2545dceb01daf12 unchanged after an actual pull. Repeated jobs at one identical head are represented by the head row. Global's two early rows are its reported completed rule reads; root directly retrieved the listed later job logs.

| UTC | Actual head | Run/job or consumer |
|---|---|---|
| 07:33:56.878146674 | b1e57a359684d873db2d8e5ca5ea2178d272bd03 | global high dual |
| 07:38:37.643345647 | 9fe1402f083a7893a13fb95221fab8cf719a2118 | 48012385875 / 147293184905 |
| 07:46:22.962328476 | bfd74b9ba49d1864dc13384deb41259a13244e3b | global full sidebands |
| 07:46:52.832173071 | 83a61cdea352f79e20c893d1a66bd425ace0d48e | 48013300790 / 147296972854 |
| 07:54:30.626536281 | e394c043cd0ab7f71fd5782e4d25baeb7a0cd238 | 48014658909 / 147300670086 |
| 08:06:24.338757646 | 31283ecfb2356d2a8d90af7d7af35cf71fbfc038 | 48016439806 / 147306523542 |
| 08:07:58.587309918 | 1f86c6531d7f04c2220e864385ae4967a38835b0 | 48016627862 / 147307133333; amplitude reported |
| 08:11:03.692212 | 943b895ac100aea7c3dedd11a81b37ed80897f96 | 47986743212 / 147308901070 |
| 08:11:20.699249643 | 581b8d1cf03720a9b63a829ad2fff712512f6cbd | 48017200254; global signed null weak block |
| 08:15:27.955921 | ca5bbae8033e65706828ad096e9d8491060d0f4f | 47986743212 / 147311189503 |

Root's native git pull --rebase retry at 08:10 again failed with the selected execution environment unavailable. Matching's 08:10:40 and global's 08:14:32 contents-CAS conflicts each prompted immediate native pull attempts; the subsequent successful actual rule pulls above supplied fresh heads and both rule checks before their retries.

At 08:11:06.453442, tree 3ab08e06b6a669dc3b4c148c168555f3215a2aa4 had 199939926 topic bytes. Ordinary archive 8964451f plus 52eb6527/de269117/7c2472d1 preserved three obsolete generated step-5 manifests at immutable 943b895a with exact restore paths, input/source hashes and parameters, removing 226882 bytes. At 08:15:30.193694, tree 1791c5299c02684dbb4a15d3945b8e486887cb0f had 199723924 bytes and 17894 files, with 276076 bytes remaining. Original/current mathematical inputs and sources were retained.

Root's 08:21:55 ledger CAS conflict triggered an immediate native pull attempt (environment unavailable) and successful actual pull 2026-12-08T08:22:14.414558Z, run47986743212/job147314755614, head3743f2b5e9297adf1d54519a1aa5622858bf16cd. Both full README blob hashes remained the same; root read the complete job log before retrying. Capacity at 08:22:16.160360Z was 199755810 bytes, tree7d9333395f9f29b67a6a02c57900d4158079a94f, 17898 files and 244190 bytes remaining.

## Continued actual rule reads, 2026-12-08 08:14–09:17 UTC

Every row checked both unchanged README blobs stated above after an actual pull. Root independently read its own job logs and the 09:17 pure-pull log; the other rows are the executing agents' reports of their complete rule checks.

| UTC | Actual HEAD | Run/job |
|---|---|---|
| 08:14:22.597760088 | d80a1bee755def350efe1ed5dc958428dcaf2c7a | matching 48017663530/147310595108 |
| 08:25:28.413095198 | a59c500e5716f1d5e33530192e361d237f28be2f | global 48019406848 |
| 08:28:18.558583271 | 1eec63fecbb8d9fa53e21cff92cd3a5006c8f0f6 | matching 48018531793/147317875552 |
| 08:28:29.254520 | 1eec63fecbb8d9fa53e21cff92cd3a5006c8f0f6 | root pure 47986743212/147318020288 |
| 08:31:02.444704697 | 3a921a6840ab4b71b695820f5dc4697e0ed96493 | amplitude 48020252356/147319283486 |
| 08:44:09.362205905 | 6590832d5f721aab15732eb229f98ddb0989f803 | global 48022141390/147325598477 |
| 08:45:29.787047058 | 4a9b9188eb72676a3c3c03ebaa2a43e67e87f7bd | amplitude 48022191876/147325772832 |
| 08:47:52.227314384 | 62dcae03c0b170283e659034c7a245320aa94681 | global 48022573471 |
| 08:51:27.148806327 | 06eda17bf4ac0a4c6706d6d2be12edd75e287daf | global 48023428157 |
| 08:57:04.370670314 | f88d2f15a3d189034ac6e403eb1bf61a70fb7bb1 | amplitude 48024404450/147333305369 |
| 09:10:55.648671110 | 455b7289367b2079c984f80157f3ccead0723d69 | amplitude 48026691636/147341020842 |
| 09:11:24.297431 | 455b7289367b2079c984f80157f3ccead0723d69 | root pure 47986743212/147341452784 |
| 09:15:50.401396 | 989d5f3c89a72bc3f1d865db1da2a3beae6377ae | global pure 47986743212/147344016732 |
| 09:16:15.396389735 | 7b4c914ee7d4d8145f65cffe3ff5a25b79ae8e11 | amplitude 48026691636/147344229149 |
| 09:17:27.332347 | 508498b90538db88ab3a44750f391a3f415b2258 | global pure 47986743212/147344980377; root independently read |

Root's 09:11 native pull again failed because the selected execution environment was unavailable. Global's 09:15 and 09:16 contents-CAS conflicts each triggered immediate native pull attempts, then the listed successful pure pull/rule check before retry. Amplitude followed the same sequence after its 08:45 conflict. No failed native call is counted as a successful pull.

Capacity at 08:28:31.276240 was 199779363 bytes, tree7309de0a8b6c823a10bd3b7ed6e320c94eaed05a. At 09:11:27.214429 it was 199936118 bytes/17930 files, treeda44f22a46b993f4511b4dcd57d99f2c05c09bbb. Ordinary archive index19529399 and deletion3985dff8 preserve the obsolete reference419 coordinate-density manifest at immutable455b7289, with exact restore command, source/input hashes and all parameters; 66918 generated bytes were removed, with original inputs and current banks retained. At 09:17:29.315574 capacity was 199914246 bytes/17936 files, tree99c2c58f502e12d168bb371a09796dffe1f7f664, leaving85754 bytes.

Additional agents' completed rule-read reports, all at the same unchanged two README blobs: matching09:10:11.6657525Z/run48025282499/job147340678337 at0baf6ef7191cfd051aff53a2be8b102ab77b511e; global09:19:18.688351113Z/run48028007965 atdf704c05cc36137be50c6823795768b27d4b3a5e; amplitude09:20:13.348262Z/pure47986743212/job147346577044 at1f9601a29f3792a393151193e5fb8c8718440d00; matching09:21:09.3196143Z/run48028427403/job147346911308 atf17ab051622b0f939cec2694165a09cf5f26b3d1. Amplitude's09:19:15 CAS prompted immediate native pull failure and the09:20 successful actual pull/check before its retry.

Shared API quota returned403 at09:25:43 UTC. All agents stopped polling and writes; existing jobs and derivations continued. Root's single read probe at09:28:51 succeeded. The prepared handoff/index/log updates were retained and then retried; no scientific producer was replayed.


## 2026-12-08 09:25–10:04 UTC：继续真实pull、容量恢复与新消费者

下列均为实际git pull --rebase后的HEAD；每次均检查根/本题README，仍为b9484a599d60e395cafa7258690df32bca330fc2 / 7e2b93d66ee7dc61b0962cd6f2545dceb01daf12。root亲读本线日志；代理线在每次运行后独立读回并报告，未将网络失败记为同步成功。

| UTC | 线/运行与job | 实际HEAD |
|---|---|---|
|09:25:52.139493416|amplitude 48029240220/147349666141|fddf5c11b1b29d5fe6e582739181ca39f837f47e|
|09:30:11.971494|matching 48030004284/147352298690|118c8a460a561fadbd8edcb1294e953fd3801569|
|09:37:42.305887|root 48031327124/147356786576|cc16acb4cf47e9aaf4f08c5d920b798d37e3ec5a|
|09:39:32.798022743|global 48031630857/147357835806|2db047fc175ef389e693a9ab63400a40e1675cc4|
|09:41:45.230042|root纯规47986743212/147359140472|e80477a684d36bbf0bd81c1e9ed98e1053f4728d|
|09:42:21.912210189|amplitude 48032047864/147359262214|991e05c8afe2dd76f87b05a61e169cdfe1bb8c10|
|09:44:54.735233|root纯规47986743212/147360983175|d5b7bc2f683d26231954c88a5bcccf314e0e5612|
|09:47:12.808529606|amplitude 48032898811/147362186877|494bdd26d5930bd186a19b65ee3efd16b49d4c7e|
|09:48:28.732675|global纯规47986743212/147363068326|98e9e90f7b15c5d99bb6f4466a1baaf6bf23b0af|
|09:49:18.322532218|matching新0..24细源|2608095625f0d0ca47e73b1c5bf640005878ed97|
|10:00:43.940314068|amplitude 48035192935/147370065032|1d92a0d79642b5a4d6cc9b7c61dd45318c90827a|
|10:01:20.541172381|matching 48035298549/147370411317|5b4d53d5d2c2fb53c43613951bb062f1a9b4a23f|
|10:02:54.498823|root纯规47986743212/147371444811|e1b9832270a84ad761eceead8a686355178e17d0|
|10:03:48.581280|root 48035759445/147371982535|f85af2f4b28ac9f59ca8dbec5797478a4acdddc7|
|10:04:26.831751158|global 48035860996/147372338515|b52ab9e964b78d6c864f6df025615b5c16f5b0da|

09:41 root CAS后立即native pull，仍因选择环境不可用失败；随后纯规真实pull成功，但09:41:47.058703容量200004371B超限4371B，job故失败，未冒称容量通过。立即按恢复索引归档旧fourfold两个无证QR诊断（81778/72215B）并将8809B当前log缩为1779B，完整历史均有固定commit/blob。09:44:54恢复检查：199857471B/17949files，余142529B，tree a30b51748b15f60306129c556271164a2cdcb92a。09:48:30.772554：199883387B/17954files，余116613B，tree126756ae261d061e084874c95034fc1c262f35da。10:02:56.698818：199926494B/17961files，余73506B，tree751c2026c6a6c6f2426527d4aa5676a079e9d51e。

10:02:06 amplitude正文Contents409；立即native失败后root10:02:39触发纯规新job147371444811，读完上述10:02:54双规后告知amplitude继续，正文f85af2f4推成。root新实际trial/L²消费者在148f327a固定源、4d0f45ec工作流后实际成功，只消费新试解与既存完整流正权，未重播旧科学生产。
