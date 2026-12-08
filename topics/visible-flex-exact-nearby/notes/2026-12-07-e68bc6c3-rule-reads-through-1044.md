# 实际 pull 与双 README 读号

Astra-exact-e68bc6c3-20261206；2026-12-07 UTC。根规则 b9484a599d60e395cafa7258690df32bca330fc2，题规则 7e2b93d66ee7dc61b0962cd6f2545dceb01daf12。以下成功拉取后均已检查两blob，未变。失败与仅API读取不冒充实际pull。

08:59至17:45的完整逐次记录及更早递归入口，原样保存在[a2fe8bb2bd0db5c6793949d80aa07e3c072bc726 的同path](https://github.com/Rogerhu12/math-research-public/blob/a2fe8bb2bd0db5c6793949d80aa07e3c072bc726/topics/visible-flex-exact-nearby/notes/2026-12-07-e68bc6c3-rule-reads-through-1044.md)，blob 606a516476e1502e7bb80577b5217cbe700369af。可用git show该commit:path原样恢复。98579870在执行器/V8换代后错误拼接undefined导致旧段落未随新内容保存；19:31已发现并以此精确历史入口修复，不重写历史、不遗漏旧真实记录。

## 17:45之后，按成功实际拉取时间

| UTC | 执行位置 | 实际拉取后读号 |
|---|---|---|
|17:55:52.2047487|global|aeaf778850004c23f4320b73012c5f64cfc110f6|
|17:57:04.328139、05.477246、06.212639、07.215730|新平均径向四CI|81a34fda57e493de61bf18b80014af3b14990310|
|17:59:26.334356418|amplitude|fcc05505c922a836e727b10570f646c5d8379d07|
|18:15:57.222243|纯规job146872134577|2a97da757ffd83b2b2d2e91ca628663e31d7d38f|
|18:18:54.145398992|matching|91bf818854ff7d7a144ad6b86a58c23cccd8f6a8|
|18:19:24.786739884|global|91bf818854ff7d7a144ad6b86a58c23cccd8f6a8|
|18:20:50.526168|root原生|91bf818854ff7d7a144ad6b86a58c23cccd8f6a8|
|18:32:15.811742|纯规job146883647512|a2fe8bb2bd0db5c6793949d80aa07e3c072bc726|
|18:34:09.740371796|新κ伴随job146884575821|412b756a6e34ab70196a499e3dc29556205bea7b|
|18:59:19.538416612|matching|0c1885fb5adcc3f28ff38454426f8e4837613d2b|
|19:07:26.007878647|amplitude|e6f4a3372868368fb084d1bdf6a1338580e06a42|
|19:10:33.064017|matching|23444f90d83f9472b19b863621e7f03ec4ca2c53|
|19:11:41.459690644|amplitude|a7a731e2112277ab99b2a944a0f058c66ae3cb6b|
|19:16:18.974471482|amplitude|57878545a2bd1509337acca02f6d6bfa20bc711d|
|19:16:56.804437805|global|1b20de1f9f594f631e56b4536a2ab99af8da04ce|
|19:18:27.230512|root新partial原生|08b8048c36afb23c5d059378121085d3075a166f|
|19:19:35.767281816|global拒推后rebase|08b8048c36afb23c5d059378121085d3075a166f|
|19:20:10.070943|root拒推后rebase|48177dba8736a21d01faeddbd85781cce7bce4e7|
|19:20:27.781477|root第二次拒推后rebase|62eb6f0cb142600ee535827ffc033102b6c9c26c|
|19:20:50.765548|matching|62eb6f0cb142600ee535827ffc033102b6c9c26c|
|19:20:58.634632506|amplitude|3ae29417badb76e308dbab99b31e313206599544|

18:32纯规run47857140955为18:31 ledger CAS后的即时native pull因exec-server缺失失败而转runner；root读全日志后98579870写成功。19:20两次root remote分别52b1600f4a0177159c166e1f8e4209b3cab02c39、60bec1d635668014a35031f2b4b4133be10f26ce；表中是rebase后实际读两规则的HEAD，19:20:34.174810最后推送成功。global19:19重推R582成功52b1600f。

19:29再次重置，终端/tmp也502，先前文件/缓存不得假定还在。19:31:07共享API单probe恢复，根与题规则同上；不是实际pull。19:32:51重启纯规run47857140955，成功日志到达后另加实际号。只跑clone/pull/规则diff，不重跑数学。

- d3c008eacb7a1be9fa4229b466530260b7441c2b（2026-12-07 19:45:06.362998 UTC，root原生root-live真实pull --no-stat --rebase；此前HEAD62eb6f0cb142600ee535827ffc033102b6c9c26c，两README blob同首部，status清洁）。19:32纯规runner尚无新pull结果，不能拿attempt9/jobs所返旧18:32 job当新拉取。

## 2026-12-07 19:45–20:53 的实际读取

以下均为实际 git pull --rebase 后检查，根/题blob仍分别b9484a599d60e395cafa7258690df32bca330fc2及7e2b93d66ee7dc61b0962cd6f2545dceb01daf12；无差异。API probe和未运行的CI不计。时间UTC。

| 时刻 | 执行者/说明 | 实际读取HEAD |
|---|---|---|
| 19:45:11.686867567 | matching | 1fc773aec333701689faba5406494cda9a45c877 |
| 19:47:14.127199 | root拒推后rebase；remote9a0afc2654707fdcdb9a059bf2ee159eb184d6c0 | 849a647aea3411daf06be7816656db5f26422e2a |
| 19:54:17.523609 | root拒推后rebase；remotebec0dde7509662284f58dc0f4800cef9320590d9 | bf06572b2a488baffee484a7d78d3edd4d89cd31 |
| 19:59:56.400050751 | amplitude | fb7613a6170b583207abe2a0b15a2b85c9e10bbc |
| 20:00:29.728132394 | amplitude | 03e66057247926cdb1b5ebf1ec85c56fb63c6e12 |
| 20:02:15.862626009 | amplitude | fba8e2e49f1f032ba5fb62e9ffdd2f0855f64910 |
| 20:03:19.190424296 | amplitude | 385633595f5e882fa9f2bf0f68e461734a98dc5d |
| 20:05:16.034626741 | global | 06900802726ea732b75bd9c7ace7f3328e612f23 |
| 20:05:46.410693740 | matching | 06900802726ea732b75bd9c7ace7f3328e612f23 |
| 20:24:59.034987425 | matching | 12f8618732eb45fa9a179beac893052ccb85b002 |
| 20:25:02.440069994 | amplitude | 12f8618732eb45fa9a179beac893052ccb85b002 |
| 20:25:25.805617060 | global | fe15adc3600f79f46f1b4db18801a09028b6f6bf |
| 20:25:41.299229257 | amplitude拒推后rebase并推 | 86c7b56234d7f83593ed7adb859232086ed2c808 |
| 20:26:36.289486 | root原生；同科学job146949232047亦在该秒读同HEAD | 8289b252a7433dfbd3b5be335b370da50c1a0189 |
| 20:37:04.058128709 | matching | 1900b70d8e098db26ddb7866e0ff9044327964ca |
| 20:37:45.696874870 | global科学run47913549635第一半 | 85543445ec58abf6710dbea7969834fa3ab2efa6 |
| 20:37:46.424546865 | global科学run47913549635第二半 | 85543445ec58abf6710dbea7969834fa3ab2efa6 |
| 20:37:58.922482555 | matching | a5360324393139230565876d54a467db72d49336 |
| 20:38:20.953789 | root原生 | de5510cd44aa3033af5005975da60c01bf594d32 |
| 20:48:47.750861706 | matching job146964765046 | 982b5556be1b32b3f59bf6aefce6bed79caf4f88 |
| 20:48:48.343136578 | matching job146964764976 | 982b5556be1b32b3f59bf6aefce6bed79caf4f88 |
| 20:48:53.111958327 | matching job146964764574 | 982b5556be1b32b3f59bf6aefce6bed79caf4f88 |
| 20:51:40.971332587 | matching | 2684f4737693afd778f969eba4331b8bd07f2e0a |
| 20:53:13.090386106 | amplitude | 1ad5ed0d3478d4be0abf384e11e13c2a0471dbb0 |

| 21:00:24.190808274 | matching实际pull，两规未变 | cd013d877a26c83f21720408be2d3897b97787d9 |

| 2026-12-07T21:09:29.707366+00:00 | root原生 before-current-cap-write；两规未变 | 06f3da1360fc191bdbd7d61a777f730a53069154 |

| 2026-12-07T21:09:48.079489+00:00 | root原生 before-push；两规未变 | 01aabffd865223bafba8c6e08537964ccb205561 |

| 2026-12-07T21:10:30.309544+00:00 | root原生 immediate-rebase-after-rejected-push；两规未变 | 83d33047fd6236f3e7e4510739c05b230076f677 |

| 2026-12-07T21:13:24.576118+00:00 | root实际pull；两规未变，随后稀疏目录尚未创建导致写入未成 | d76228775f9ee6795f76a418e4cc50dc5359de41 |

| 2026-12-07T21:18:38.578460+00:00 | root原生；R583显示公式恢复；两规未变 | 4f03387ddffd7db9737f97b5b1f363f6e7c1c6b5 |

## 2026-12-07 21:10–21:51 补齐实际读号

下列均实际git pull --rebase后核验双README；两blob仍为首部所列，无差异。API读取不算pull。

| UTC | 执行者 | 实际读取HEAD |
|---|---|---|
| 19:45:22.667707 | 纯规则job146920436592的实际日志（非21点新pull） | 1fc773aec333701689faba5406494cda9a45c877 |
| 21:10:50.782216 | root-current | 7d0085843f24968c0e92449b919a5bb977b7ada6 |
| 21:33:05.058360277 | matching | a6c21d43483cd4b6f082cc79fba68d0156abeca1 |
| 21:38:21.566476881 | amplitude | a2be3b02573806f7d74ebfad1b7b47db78f91751 |
| 21:38:36.985691845 | 真两响应run47925084955 | 6a72b4680d93b7a106ac4b01baeb0ae4728751d1 |
| 21:45:33.547628 | root-current | 4ef42c9a24eb1aafdb9c373f6176989a6b1f7cc3 |
| 21:48:42.251590 | matching拒推后rebase | 65cffc2ed1eabe561aef5201cd7b273ecb75dc31 |
| 21:51:22.365869 | root-current | f9006a0698010c77341c2bbc1d07ae0b833f4e48 |

| 21:48:49.786156727 | amplitude校正run实际pull，双规同 | babedcedecf40c2194f27f9ec96a9115b00abbfe |
| 22:01:17.762731179 | amplitude真实分离run，双规同 | ec6a040f16d39401c3b88207164267993cd59f7c |
| 22:07:50.302139 | root纯规则job147017763057实际partial clone及pull --rebase；已读日志和双README，均同 | f585cc22543d3d7525ef06fc82505a1c9a76446d |

| 2026-12-07T22:29:35.668744+00:00 | root native恢复后的实际pull；双规未变 | 568d15eef68076f29f4d5c717dc249307780fe8d |
| 22:29:30.679521335 | matching实际pull；双规未变 | 568d15eef68076f29f4d5c717dc249307780fe8d |

| 2026-12-07T22:31:38.611865+00:00 | root拒推后立刻真实pull --rebase，双规同；rebase HEAD 121ad26a7ce9ec7cfee612ee3f80fa8e8b4e9aa7 | 6b340912df5faf28fea69ed98de45c161071b42c |

| 2026-12-07T22:32:37.836407+00:00 | root拒推后立刻真实pull --rebase，双规同；rebase HEAD fb2b0f27642c085e09f8b61034a95a97c9bc383f | c2f6d75b3f78728b9669f4f03f346bb8142540e3 |

| 2026-12-07T22:33:42.645543+00:00 | root拒推后立刻真实pull --rebase，双规同；rebase HEAD 19e80395f24dd6f9f7183ebfcca44d8c4f283a9a | d082c10e62a71f8f382c321b17f86be9d04221c4 |

| 2026-12-07T22:34:39.116265+00:00 | root拒推后立刻真实pull --rebase，双规同；rebase HEAD a75e00f651131cb29feac77ca9127fded223b369 | 6a6d7125e75e362ba205f6ff34af0b47e8f42b34 |

| 2026-12-07T22:43:18.606328+00:00 | root native恢复后的真实pull --rebase，双规同 | e8c6f31947cf8323334d5e41a1ed4fb9e268f29d |
| 22:31:47.122761623 | amplitude真实pull及两规核对，均同 | 6b340912df5faf28fea69ed98de45c161071b42c |
| 22:30:26.302550270 | global真实pull及两规核对，均同 | 568d15eef68076f29f4d5c717dc249307780fe8d |
| 22:33:04.125728664 | global真实pull及两规核对，均同 | 84ff79eba8e9bf1883629c8d5567857daababa4c |
| 22:33:04.143346113 | matching真实pull及两规核对，均同 | 84ff79eba8e9bf1883629c8d5567857daababa4c |
| 22:33:27.495186 | matching真实pull及两规核对，均同 | e75d256ab7f8689a524475a865080ce82182b995 |
| 22:33:58.083706689 | amplitude真实pull及两规核对，均同 | 9d770d533a8dc430606b9c373d4495a6932bca96 |
| 22:42:28.458958188 | global；rebase HEAD ab1364f245672d1bcc5c48d3efd3247f50ceeaf4真实pull及两规核对，均同 | 3de3d0023c6ac19d9e9dd7e7167d01b02bca8f82 |

| 2026-12-07T22:44:40.283463+00:00 | root R586修正拒推后立刻真实pull --rebase；两规同；HEAD 99001f80a78a22032aa92e2ee36ccf39d2eeddea | d24160d634ecdd5f2d1757841682393c12b02970 |

| 2026-12-07T22:44:58.961695+00:00 | root R586修正拒推后立刻真实pull --rebase；两规同；HEAD 4c2b67c69f5ad4b60a706cf16cd4718654187766 | 36cd8ce1c3a0215a91f5e9bb1fc4ae49cba51424 |

| 2026-12-07T22:47:13.679431+00:00 | root R587发布前实际pull --rebase，两规同 | d89c496b58a5f4d93b5d51c1c8887eb2952e5749 |
| 22:43:29.781655155 | amplitude实际pull及双规，均同 | 7ded82465811b9741cdd8a9c2b012411cb367e6a |

| 2026-12-07T23:07:05.770067+00:00 | root R588发布前实际pull --rebase，两规同 | a9749a5140a9b0e58121e9a2cd250c00a57ce75c |
| 22:45:34.874780916 | global实际pull及双README，均同 | 920ee81c5131d9fd9308f846ab88669a0db9cd16 |
| 22:44:18.562006664 | matching实际pull及双README，均同 | 0da315930d1f13340e56a76463a5e3162e037538 |
| 22:45:51.863856 | matching实际pull及双README，均同 | 61a445b55ea3bb087cbc75d77667c7ddd0c1a906 |
| 22:57:07.124777 | matching实际pull及双README，均同 | c48be1dc89aeca1f4256b7a2bffe6f84b992be01 |
| 22:59:12.174515833 | global实际pull及双README，均同 | ad577d2ff9660e29ed8b24cffdd6b4257e889f2f |
| 23:00:57.666599625 | amplitude实际pull及双README，均同 | accebbb0f39ede0f4e4ca243f820214a13b796e9 |
| 22:44:28.038343081 | amplitude六阶实际CI实际pull及双README，均同 | 18f73cfe9148072916eadae6cfd4f37a2f58b614 |
| 23:02:34.994840165 | global实际pull及双README，均同 | 243505bb36007b27308de60e33c912373d254c8e |

| 2026-12-07T23:07:22.613650+00:00 | root R588拒推后立刻真实pull --rebase；双规同；HEAD 8425ad182222ee034f314102b6a22111ad030503 | 049d888ec26766e97eaa86803952b1886033805e |

## 2026-12-07 23:02–23:24 实际读号续记

均为实际git pull --rebase并查双README，根与课题blob均未变。特别注明本地rebase HEAD的两行不假设其远端号。

| UTC | 执行者 | 实际HEAD或明确远端 |
|---|---|---|
| 23:02:04.030 | amplitude科学CI真实pull，双规同 | 8c4f5637b62b29b90e26c696bb73608d30412f06 |
| 23:14:19.370598817 | global真实pull，双规同 | eda51b0c9aacdf69f8880fc6e7f8bf9cb0d9d97b |
| 23:15:17.143448763 | amplitude真实pull，双规同 | 9a062c13517f1725cf58b1ceee52d0348a20d7bd |
| 23:16:09.802493877 | matching真实pull，双规同 | ebfd0ff619f760198039cbbdc6ce04cf02c3cb07 |
| 23:17:12.494355835 | amplitude拒推后真实rebase，双规同；remote8c267631dd5ecb94d5c53dfaef72a263ab396468；rebase HEAD | 088290ec1c8910279cec85c6e6383d389eb1bbc5 |
| 23:17:41.189545 | matching真实pull，双规同 | f55318e3c4632a56bed67363223c6b6467fd797e |
| 23:18:25.389543485 | amplitude拒推后真实pull，双规同；rebase后4b93229acf4f1267512b7cec0ccc9fd602089a17 | be3cb64dc71693e4a5ee15ac22ec583ff0912462 |
| 23:22:38.790534611 | amplitude拒推后真实rebase，双规同；remotee83606d0b170e54cc8c023778439e8ca010c5a25；rebase HEAD | 19fa92eb155e2572f5400edb551feb2e7bf12139 |
| 23:23:24.826063275 | global真实pull，双规同 | 19fa92eb155e2572f5400edb551feb2e7bf12139 |
| 23:24:29.579887 | root原生真实pull --rebase，双规同 | 6694515be86c97c843a973d7958f19dbc4e32f37 |

| 2026-12-07T23:26:46.390735+00:00 | root R588§6拒推后立刻真实pull --rebase，两规同；本地HEAD d7bbc29443c23030f82ab52bf85c6b5968f1af6c | 18c57e416d68c9b55db2e46e567990686b03b0e2 |

| 2026-12-07T23:42:53.798409+00:00 | root R591发布前原生真实pull --rebase，双规同 | 217db372ce01cb09022696b3e7c868b4585b7095 |
| 23:29:31.574769305 | matching真实pull，双规同 | 2995ab77d26954127fb5d0bdd6a591e26428c55c |
| 23:30:39 | matching真实新科学CI实际pull，双规同 | e71a6cf1dff22816ba0e51696a8181c7c0c3ce9a |
| 23:33:16.510384020 | global真实pull，双规同 | b4d7020f4a106d218b5c2be62bbd065faeedbc3c |

| 2026-12-07T23:43:34.516594+00:00 | root R591拒推后立刻真实pull --rebase，两规同；重放HEAD fa753da6270a322fae35177c083741b2d2f7c131 | f36dfb9a8634977f35073943ec1422b3794e9613 |

## 2026-12-08 原生科学CI实际读号

| UTC | 执行者与实际命令 | 实际HEAD |
|---|---|---|
| 00:00:29.5872109 | R592新P46完整复域job147084222546，partial checkout后真pull --rebase，双README同 | 0ccb1bedf05cf4f22a405ec7fba47c2b1a6cc13c |
| 00:08:28.917101300 | P46两真root symbol job147088618938，真pull --rebase，双README同 | 3605be2cb8e8c945e04520052939aa6d4b60e864 |

23:57–23:58 root在GraphQL UNKNOWN且确认未写入后即时原生pull --rebase尝试仍502，未算新pull。R592 workflow改正常contents写cab11c2237ced871f30f7df78e85882b27e4c03b；读取API头与双规则不充实际pull。

### 2026-12-08 00:27 UTC 补记实际原生与新数学CI读取

以下均实际执行pull --rebase；两README blob仍为根b9484a599d60e395cafa7258690df32bca330fc2、题7e2b93d66ee7dc61b0962cd6f2545dceb01daf12：

- matching 2026-12-07T23:37:33.356995046Z：e29bf0187c5e377c9e928cc24ba83655a70d4d59；23:43:09.190751322Z：f36dfb9a8634977f35073943ec1422b3794e9613。
- global 23:39:53.074700556Z：41357e919b787b07cfd362a267729fc18103da64。
- matching 2026-12-08T00:16:30.474356511Z：36e32d694c9465c9823a588d54c28d42e3bb8de2；00:22:16.193264Z：cc4e3cf0ad78b4d878f393a15e5a6c286fa9134e，拒推后立即实拉并解同题add/add冲突。
- R590真实trial全角新CI run47952314966/job147093289248，00:17:18.795269690Z：201b868cbac43fe1d6beffc20247e0fccd81b09b。
- global 00:19:28.373822902Z：d9409da0042100da999674a688f65380eed0ea0c。
- root 00:22:54.940368Z恢复后重新部分克隆并实拉：53ec6030a3897697712c21d2c0bafe41506a66a5。

### 2026-12-08 00:41 UTC — R592两根与原生恢复

- 新R592两根CI run47953833028/job147098565623，2026-12-08T00:27:18Z实际pull读62d2cc5da67a7f84a0924dcb695648f56f911c8e，双README同。
- amplitude 00:35:20.842615563Z原生实际pull读94dda4deaa4ee6ab575cbec94c23bc172c7f78c9，双README同。
- global 00:38:57.060776804Z原生实际pull读a036ea9e84feb381d801f5ab669bd698294ef245，双README同。
- root 00:39:08.377241Z原生实际pull --rebase读015166bfe684f88593c0884729c4103634c81e71，双README同。

所有成功读取仍是根b9484a599d60e395cafa7258690df32bca330fc2、题7e2b93d66ee7dc61b0962cd6f2545dceb01daf12；此前主分支CAS竞争后即时原生pull尝试502未计成功，后续新CI/原生成功如上。

- matching 2026-12-08T00:40:15.410430979Z原生实际pull读7552d9392213a874043d5804040ba6a30ab5e3c9；根/题仍同上述两blob。

### R593新角列与完整正帽阶段的实际读号

- global P46 signed新CI run47957936131/job147112563708，2026-12-08T00:54:30.816427214Z实际pull读de78f858ebdc0c811b6572fdd2a73c8ced9db356。
- P46两正领新CI run47958367624/jobs147114023835、147114024772，00:57:34.053035084Z及00:57:35.502227276Z实际pull读f750a357c2156a8951f8faf9a606d1d397dcb15e。
- global 01:04:48.391590446Z CAS竞争后立即原生pull --rebase读264a1514868142c7c123c54862a167d9214df521。
- root 01:05:09.789963Z原生pull --rebase读c9d21c11cfe76c74fdb7c6a8b5c0496ec4f7a856。

以上双README均为根b9484a599d60e395cafa7258690df32bca330fc2、题7e2b93d66ee7dc61b0962cd6f2545dceb01daf12，未变。容量只读job147112136087在00:53:33.935017Z读取62ed2ca3目录元数据（199459690B），该项不记为pull。宿主reset使/tmp旧clone消失、workspace再次满后，root改用剩余/dev/shm作部分clone并已实拉；失败尝试不计成功。

- root R593拒推后即时实际pull --rebase 2026-12-08T01:09:08.308793+00:00：f110c80c502ab8580a4f23f4f33999aac4955658，重放HEAD 306c00a44bd8f4428a70d4102f808f6ed81c4f06；双README保持上述两blob。

- root R593拒推后即时实际pull --rebase 2026-12-08T01:09:31.710699+00:00：6a55fd42393c88ee311eecd91f75a2d47597fb62，重放HEAD 31c32d1c1c330cd5ec0608289f909671910ef61a；双README保持上述两blob。

### R593完整帽与R594实际无限匹配阶段

- matching 2026-12-08T00:47:20.184659Z实际pull读05920944393417a55682c8f51ee73001903f4e42；01:07:36.583124038Z实际pull读8665f3078bacd7f784923f44b5f8134c5f7361de。
- R593新全positive envelope run47960205597/job147120323606，01:10:14.1341429Z实际pull读3e9c256bf4d9734a018c9bd2bf494313a0c1043e。
- 纯规则run47962652920/job147128673032，01:27:09.412356Z实际pull读f090dce21575fb3197725f52b0d779d3edba41cd。
- 同纯规则run/job147129686938，01:29:20.088671Z实际pull读92efbe1bebcbb17be3ef269dacc00ae81623bcf1，晚于各01:27–28拒写后原生502尝试。
- 同纯规则run/job147133883774，01:38:12.020475Z实际pull读0a537da42b1daebcf73c1f517ffe704ab3c1881e，晚于此前01:30/01:36拒写。此CI仅实际pull和查双README，不重放已成科学。

全部两规仍根b9484a599d60e395cafa7258690df32bca330fc2、题7e2b93d66ee7dc61b0962cd6f2545dceb01daf12，无差异。宿主502和API限流期间继续V8定向计算，失败拉取不登记为成功。容量metadata run47919892325/job147131937076在01:34:03.780042Z读取48fc0e8c971d3aa6e1807920cddca49491dfd909的tree2674b543468bcdd1ed1ab80be53db9f70374bc17，题199639850B/17720files/余360150B；此元数据读取不是pull。

### 2026-12-08 01:45–02:17 同点非线性与纯规则读号

以下均真正执行 git pull --rebase，随后两 README 的 blob 仍是根 b9484a599d60e395cafa7258690df32bca330fc2、题 7e2b93d66ee7dc61b0962cd6f2545dceb01daf12，无差异。

| UTC | run / job 与用途 | 实际 HEAD |
|---|---|---|
| 01:45:34.149156472 | matching 新科学 run47965031583/job147137194817 | 05994c84501210b6f6175f97493b83cb5e7ce600 |
| 02:04:59.147878 | 纯规则 run47962652920/job147146154141，R595 CAS 后即时原生502尝试的后续实际pull | 089443f88a5af0d9a8c2c8b823b805f33a53635b |
| 02:11:50.981640 | 同纯规则 run/job147149290653 | 3a847014b40f5e0a7f6ebc4e71dc676cfa0beb65 |
| 02:14:08.809322 | 同纯规则 run/job147150382165 | b2e76544d4528b39d73e5eba2ee2082e2931c8d1 |
| 02:17:31.559363 | 新纯规则+容量 run47969585632/job147151973305；含02:15匹配线CAS后的实际pull | 74935ef5326b457bd004a0f6416e011c33bf4d62 |

最后一个 job 只实际拉取、读双规则并统计 Git tree 元数据，不重放科学。在 02:17:33.774841Z，它读取同一 HEAD 的 topic tree 7951dbc457a6db26c67092a27162b2f7c4109c9d：199837517 bytes、17743 files、余162483 bytes。02:19共享API限流后统一退避，02:27单探恢复；同时宿主仍502，失败尝试未登记为pull成功。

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
