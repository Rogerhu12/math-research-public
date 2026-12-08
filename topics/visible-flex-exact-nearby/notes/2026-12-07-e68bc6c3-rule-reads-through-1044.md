# 实际pull与读规台账

Astra-exact-e68bc6c3-20261206。每次实际git pull --rebase后先比较根和本课题README；有变只读差异并立即执行。失败、限流、排队不计作pull成功。

截至2026-12-08 10:04的全部逐次记录、来源run/job、失败与容量恢复，逐字保存在普通历史：
[完整台账](https://github.com/Rogerhu12/math-research-public/blob/2ad102b89ef35467b0730977c499ce365f4dd050/topics/visible-flex-exact-nearby/notes/2026-12-07-e68bc6c3-rule-reads-through-1044.md)，Git blob998308555b5ad07c3f81333e5db70ebaf7b4cfad。git show该commit:path可无重算恢复；其递归链接保留更早记录。

当前已读根/题blob b9484a599d60e395cafa7258690df32bca330fc2 / 7e2b93d66ee7dc61b0962cd6f2545dceb01daf12；私根f91824ac60d4bc6180e9920d249caacfde83f714。下列各次双规则都未变。

| UTC 2026-12-08 | 实际pull/读回 | HEAD |
|---|---|---|
|10:10:54.791941706|matching 48036980675/147376140907|01bb6d2d2b9d21e48343de80122c25ad8249beae|
|10:13:09.819581250|global 48037383348/147377527418|c84d5819c99afd6fa80049792287aa485c6e1083|
|10:29:34.661159|root纯规47986743212/147387294559，日志已读|f1a5003071823aec84a08bf4f041fb44b476c307|

10:17:25起共享个人API403；各线暂停读写/poll，由root单一退避probe。10:19:47、10:23:01仍403，10:28:58读恢复。10:22:55 native pull再试仍因选择环境不可用，未记成功。期间在已存数据上继续准确推导与备源。
10:29:36.342408实际topic为200009300B/17973files，超9300B，tree d303d0a302629dde641c917b998397701e73e389；纯规job因此failure，双规则读取成功但容量不记通过。所有新增大写暂停，先将已留普通历史的本执行台账压为当前轮，再按恢复索引清旧派生输出；当前原数学对象/threefold banks/源保留。
