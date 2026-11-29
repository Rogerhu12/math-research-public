# R87 M40：完整状态表示与保留 CSR 恢复入口的实际准备

这次准备消费的是原进程真实退出后保存的 **1537 点 f953 完整未接受状态**。原最高全门接受值仍为 λ=.128。没有将该状态送入 `accepted_original` 或同 M 的接受锚预测器，也没有调用新的模型、RHS、Jacobian、QR 或 BVP。

## 已实际执行

原 f953 文件的完整 Y 数组使用 Fortran 存储顺序，而已冻结的 tmpfs 入口要求 C-order binary64。此次只调用已冻 `prepare_complete_same_mode_stage_v2.c_order_complete_initializer` 工具函数，完整复制 $x,Y,p,\mathrm{pscale}$。四字段的全部 C-order 字节、形状和 dtype 均与原保留矩阵候选绑定逐项一致。没有节点删增、参数重算、缩放或 cubic 拟合；原 f953、saved cubic、physical 及保留 CSR 均未改动。

新的四字段文件 SHA 为 `9cfe33b527756f93cda3afa5e2400d38b217901eab1fc93b8b7564e265878601`；身份回执为 `4726ccc3836cc5bef1991005ca943339bd87024b3165b8ef556b042e72367b3e`。后继两个 restart 选项明确指向这一完整副本。此次实际用到了同 M v2 的通用存储函数，**没有调用该模块的接受源 main 或割线预测过程**。

随后唯一 `--prepare-only` 在 TTY `95254` 实际返回 **0**，耗时 **1.310873 秒**，joined-child 最大 RSS **69,992 KiB**。它核过完整状态、原真实 owner 终态、旧候选与新四字段身份、88 项源／输入绑定以及原科学参数一致性；没有创建新的数值 root，也没有读取 630 MB CSR 的当前数组。

## 新入口的范围

`prefix_retained_csr_tmpfs_driver.py` 独立包住已冻 phase 入口。它先核真实旧 owner 的 join／remaining=0，并保留实际 OS argv 与委托原 ef490 argv 两层来源。原 pre-J／nodal／资源门之后，只允许第一个完全匹配的完整状态进入保留矩阵读取器；读取器届时仍须支付有效 postprune 三数组的完整哈希、有限值、无显式零和来源检查。其后的 Jacobian 一律回到原完整装配。旧 backing 不移动、不改写、不重标签。

可选 `prefix_retained_csr_core_rule_driver.py` 只在原 portable 的真实 build 返回与 exact-lift 包装之间接入已付的规则观察器。首次原 unlifted initial 真返回后，读取现成 core 的实际二进制 Gauss 节点、权与参数来源；没有额外 core／积分／RHS／Jacobian 求值。普通元数据错误只记录并继续原求解。该实际观察尚未发生，本次仅有 source compile/help 和只读时点检查。

## 实际资源状态

已准备的旧完整 phase 命令仍要求首次 RAM **3,859,300,276 字节**、tmpfs free **1,629,609,984 字节**。01:10:23 UTC 的真实样本分别只有 **2,449,113,088** 和 **1,004,335,104 字节**，两个门均未过。没有启动数值子进程或轻等待器。

这份命令和实际预检作为明确历史保留。下一步单独处理“首个 Jacobian 借用既已分配的原 CSR”的磁盘计账；不会伪造空闲空间或把旧文件当作新 owner 的数组，也不会用逻辑 mmap 字节抵扣 RAM。原方程、全部未知、严格容差、完整物理与 metric 验收门保持。

配套 JSON 仅存标量、原命令和精确文件引用／SHA；科学数组保持在 scratch。
