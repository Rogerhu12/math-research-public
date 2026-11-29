# 已分配的旧完整 CSR：显式盘账与消费后的受控退休

本条是新的资源入口准备事实，不是新的 BVP、full-H、metric 或数学验收。最高已接受设计参数不因本条改变。已冻结的 `469f271c…`、`ebbf5cd3…`、`f3ebb493…`、`7dc36a14…`、`ee65a76e…`、`9ae00b86…` 和 `13c0bc0d…` 均未修改。

## 来源和问题

原 M40 进程于 2026-11-29 00:45:04.251285 UTC 真正 join，child −9、remaining 0、signals 空；原因未知。它留下完整第二个 CSR，candidate 为 `bb2b727983a75f516ca82c8e3be6ae3c60223cd897956ba5b38ac03ebd450e83`，原 layout 为 `1f74e11b45b83373710028687aa748f4d8cfd368fd4e1b2ba121427f87e0d696`，完整 1537 节点 C-order 初猜为 `9cfe33b527756f93cda3afa5e2400d38b217901eab1fc93b8b7564e265878601`。这些仍是未接受求解的恢复资料。

原只读 replay 已严格要求第一个真实 pre-J 的全部状态、来源和完整 postprune 三数组一致。它在任何新完整 partial/CSR 分配之前验证并借用原文件；验证失败直接拒绝，不回退到新建第一个 Jacobian。后来每个 Jacobian 仍用原完整 `sys_jac`。原 first-J replay 的完整哈希验证并未在本条 source-only 检查中执行。

旧文件在真实 tmpfs 上，普通文件、单硬链接、当前用户所有；实读 `st_dev=39`、`st_ino=60988`，字节长度及 `512 st_blocks` 均为 630,231,040。其 owner 明示 `temporary_reproducible_execution_storage=true`、`scientific_checkpoint_or_accepted_field=false`。旧 owner、terminal、layout、candidate 及准确 inode/mtime/ctime/块数在新增入口独立绑定。旧文件不能成为新输出目录的 owned 文件，也不产生 RAM 信用。

## 完整盘账

令 $B$ 是原当前完整阶段 backing 上界，$W$ 是原动态剩余写入量，$J=8$ MiB 是原 joint 元数据预算，$A$ 是当前新 owner 已真实分配的 backing 块数，$C$ 是旧 CSR 的实际已分配块数，$L$ 是其完整容量。

第一个严格 replay（初始 header 阶段及第一个真实 pre-J）要求：

$$
\operatorname{free}_{\rm disk}\ge B-A-C+W+J.
$$

新增入口核 $A+C\le B$，旧 $C$ 只能付同一完整维数下的那一个 CSR；所有 RAM 项及完整 $B+W+J$ 的驻留账保持原值。不会以 `st_blocks`、只读映射、逻辑字节或 `DONTNEED` 推测 RAM 已释放。

到下一个原 pre-J，原 partial-release 回调先于原 trim 和预算序号递增。新入口在这个真实边界永久取消第一阶段抵扣。若旧文件仍保留，则盘需求恢复为 $B_{\rm new}-A+W+J$；旧文件已经减少实际 free，不能再把它当作未来需要分配一次的盘量。与此同时，RAM 和总 tmpfs 容量额外完整加 $L$，明确支付它与新矩阵并存的范围。

原 `3fa5cdd8…` 内层盘条件也必须诚实接此账，否则只改外层仍会重复收取旧 CSR。新薄入口在已冻结的 event/replay 派生之后，仅新增三处可逆资源编辑：每次真实盘观察前取得具名旧分配账；原 row 保留未减的完整 $B+W$ 并另记实际剩余盘需求；总容量条件独立支付仍保留的旧文件。`shutil.disk_usage`、原预算返回、原 RAM 条件、科学方程和验收阈值不替换。所有六处组合编辑（包含原 event 两处和 replay 一处）已实际逆变换，逐字回到原 main。

## 独立外层的可选退休

`--retire-borrowed-after-use` 只授权新增外层处理这一旧临时 CSR。已冻结只读 replay 的 never-deletes 承诺不变。

新外层在第一个完整验证的真实 matrix 返回后，仅捕获 matrix、store、完整 backing、data/indices/indptr 及其 base 链的弱引用。在下一个真实 pre-J 的释放边界，只有以下事实同时成立才 unlink 唯一 `all-arrays.bin`：原 replay 已实际消费；原 `_store_weak()` 为 `None`；全部捕获弱引用都已死亡；旧 owner/terminal/candidate/layout 和准确 inode 仍同。原 factor 未退休、任一视图尚存或弱引用无法完整建立，均保留旧文件并全额计 $L$。若原 trim 后才真正消失，可在其已返回后的快照再次核验；不添加释放动作或推测 RSS。

unlink 前后分别 fsync 保存独立小文件 `borrowed-original-CSR-lifecycle.json`，不依赖会轮转的 journal。只删除该临时 backing；原 layout、candidate、全部 producer SHA、已付回执、完整 f953/9cfe 初猜和源码保留。任何准备检查均不执行此退休。

新增外层另核真实 restore 返回及最后 event、私有 callback namespace、phase/adoption/constructor 身份；不把旧 `9ae` finally 中无条件的成功布尔值当恢复证据。

## 本次实际检查

`check_borrowed_csr_tmpfs_source.py` 真 exit 0：检查主体 0.27697355299824267 秒（不含解释器和导入启动），进程峰 RSS 70,380 KiB。三源 compile、六处完整逆变换、原 main code object、八个原数学 code identity、实际 hook 安装及逆序恢复均通过；实际新 CLI 的 `--prepare-only` 也返回 0，数值 root 未创建。

完整回执只留 scratch，SHA `37996afac336fd4c6878e6676fc5a466dca0ce3ca8a087e2b1b488fa7d6ab8bc`。检查读取真实小 nodal archives 及元数据，没有读取/哈希完整 630 MB CSR，没有创建 model、matrix、factor、J、native 或 BVP，没有实际捕获生产弱引用、没有删除任何旧 backing。

对该真实 1537 节点 header 的纯整数首账，未用观测 RSS 信用的 RAM 需求仍为 3,859,300,276 字节；首盘需求为 999,378,944 字节，原值为 1,629,609,984。后继仍保留旧文件时，总容量及 RAM 额外加 630,231,040 字节。这些是条件资源量，不是当前共享窗口必过的承诺，也不是一次实际生命周期执行。

## 执行入口

以 `tail/prefix_borrowed_csr_tmpfs_driver.py` 替换已准备 command 的 entry，保留全部冻结 retained-CSR/core-rule 参数和原科学参数。需要消费后退休时显式添加 `--retire-borrowed-after-use`，新的 `--core-rule-command-record` 绑定实际新 command。数值启动与 owned session 由 design 代理独占；本条没有启动数值后继。
