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
