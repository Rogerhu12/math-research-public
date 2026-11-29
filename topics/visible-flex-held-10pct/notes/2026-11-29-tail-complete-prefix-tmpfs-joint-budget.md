# 完整前缀的独立 tmpfs 联合资源入口

本条是资源入口的真实源码检查，不是新的设计场、尾场或数学验收。没有创建核心、部分导数张量、CSR、QR 因子，没有调用 native 或 BVP，也没有重算旧证书。数值启动由设计代理唯一负责。

## 原始输入与实际执行范围

独立入口 `scripts/resume_20261128/tail/prefix_tmpfs_complete_jacobian_driver.py` 在同一进程委托已冻结的 `design/prefix_complete_jacobian_integral_driver.py`（ef4906f66d024aefcabce211d2d4ba5333e64dd3fe99b0e638957401fe89dbad）。其后的 b231/event、898f/lifetime、14c/完整 QR、3fa/完整部分导数与直接 CSR、eef/独立积分行分组及原全部科学门保持原样。原源和旧记录没有修改。

此次准备的实际科学命令文件为 `/tmp/held10-design-7c4e33ee17de-20261128/M40-original-scientific-argv-for-tmpfs.json`，SHA256 为 `5d245391ef279c4491024a0379b63fc79e89811769fa30880c74abd4b8a94cda`。新入口按如下形式接受该文件中原 `command[3:]` 的完整参数，实际系统命令与进程内委托命令分列记录：

```text
python -u scripts/resume_20261128/tail/prefix_tmpfs_complete_jacobian_driver.py
  --tmpfs-root /tmp/held10-M40-complete-J-7c4e33ee17de-20261128-a
  -- [原 command[3:] 全部参数，逐字保留]
```

`--outdir` 必须是该全新私有根的直接子目录。外层只建立私有根和自己的有界资源日志；原 portable 仍自行创建真正输出目录。原 trace 有位于 `out.with_name(...)` 的同级文件，因此整个私有根均属这次实际 tmpfs 布局，不能只给 `out` 内部预算。根、输出和三个存储根的所有已有路径分量均拒绝符号链接；每次新增资源门都重新读取真实 mountinfo、设备号、statvfs 和原 memory 观察。实际最长匹配挂载必须是 tmpfs，工具不改变挂载、swap 或内存限制。

原完整升模初猜 `initial.npz` 的 SHA256 是 `d63168e59b7a5230d61c626e2f9a0adadc02193ec598491ec1fba5fd77be81d5`，大小 1098246 bytes。入口流式哈希并仅读取 NPY 头，实际维数为 $n=121,m=1347,k=40$，全网格、全状态、全参数及 39 个 pscale 均保留。原 `--nodes 401` 没有被拿来截断这份 1347 节点初猜。初猜依然未接受；它不构成 $\lambda=1$ 输入。

## 联合预算的准确含义

令原当前网格预算给出 $P$（进程峰估计）、$E$（原外部 RAM 余量）、$A_0$（非雅可比基线），$B$ 为原已验证生命周期下“完整部分导数加 CSR”与“同一个完整 CSR 加全部因子”两阶段的总 backing/manifest 上界之最大值，$W$ 为该真实网格所有剩余科学输出、下一网格检查点和原有界日志的动态写入余量。新增资源日志与元数据单独付 $J=8\,\mathrm{MiB}$。

每次真实观察令 $R_{\rm anon}$ 为原函数读到的当前进程匿名 RSS。新门要求

$$
\operatorname{MemAvailable}
\ge P-\min(R_{\rm anon},A_0)+E+B+W+J.
$$

完整 tmpfs 数据全部按可能常驻 RAM 计入。映射文件的逻辑字节、`DONTNEED`、干净页提示和新读到的 backing 文件块都不抵扣 RAM；没有推断内核立刻回收或 cgroup charge 下降。原 RAM 门继续独立执行，原函数的返回对象和值没有改写。

磁盘只对这三个原实际 owner 下的已分配 backing 给已付容量信用 $D$：`mapped-complete-J-partials`、`complete-jacobian-storage`、`mapped-factor-storage`。逐文件核同一设备、普通文件、无 hardlink 重计、原 owner 的 outdir/kind/真实源 SHA、文件名和各类完整长度上界，再读取 `st_blocks*512`。其他字段、检查点、日志和外部文件一律不给信用。要求

$$
0\le D\le B,\qquad
\operatorname{tmpfsFree}\ge B-D+W+J.
$$

这只是已占用空间不再重复要求为空闲；同一 $D$ 在 RAM 式中准确不出现。完整部分导数与完整因子若同时仍有 backing，直接报原生命周期合同违背，不能以两阶段最大值掩盖三者同时存活。每类 backing 还有独立的原完整长度上界。所有原分配前磁盘检查仍运行，没有用新门代替它们。

首个实际初猜头对应的整数界为：

| 项 | bytes |
| --- | ---: |
| 完整部分导数 backing（含页对齐） | 419704832 |
| 完整 CSR backing | 552345600 |
| 全部原 QR 因子 backing 上界 | 701313024 |
| 部分导数与 CSR 阶段（含原元数据） | 989876224 |
| CSR 与因子阶段（含原元数据） | 1288261632 |
| $B$ | 1288261632 |
| $W$ | 147849216 |
| 新增 $J$ | 8388608 |
| $B+W+J$ | 1444499456 |
| $P+E+B+W+J$（未扣任何实际匿名基线） | 3499649668 |

这不是未来网格的常数。每个原真实 pre-J 重新产生原预算，新外层原样观察并更新全部维数与整数界。当前文件占用已反映在每次真实空闲空间观察中；旧字段与检查点不删除。

## 钩子与释放顺序

新增阻塞检查位于：初次进入原主函数前、原实际当前网格预算返回之后、完整部分导数/CSR/因子分配前后、原递归 QR 资源 callback 前后，以及原 allocator 释放函数真正返回之后。QR callback 原样调用一次。部分导数、CSR、因子与求解的完整原数学函数仍执行。

原 `memory()` 的包装只计观察次数，既不等待也不写日志；它把原观察对象直接返回。因为原调用先读 memory 再 `collect_and_trim`，在那次读取上等待会阻止必要的释放。新增外层不采用这种顺序。三个实际 `collect_and_trim` 别名均先执行原释放再进入新门。原构造、部分导数 allocate/install、QR constructor/solve、cleanup 的八项代码身份在安装期间仍逐项为真。

所有改动只在这个独占进程内安装。异常路径和正常返回都按所持函数身份恢复临时方法与全局别名；若另一 owner 改过钩子则报告冲突，不悄悄覆盖。外层不保留任何科学矩阵、核心、因子、状态或异常对象来做日志。两个 1 MiB 环形日志、一个有界 latest 和有界 owner/execution 元数据共同小于另付的 8 MiB。环形覆盖仅涉及明确自有的资源观察，不改原 trace 或科学文件。

## 真正已执行的准备检查

独立 checker 为 `tail/check_tmpfs_complete_prefix_source.py`。第一轮在补强 owner 源 SHA 之前实际 exit 0，报告 SHA256 `f4a23fd5d8a0b0489e9071dfe3bae0a6b8414094e208bef22d3975d035368a29`；该历史报告保留。补充三个实际存储 owner 的明确源 SHA 后，最终检查 TTY11729 实际 exit 0，墙钟 1.8302792750000663 秒、峰 RSS 63960 KiB，完整报告为：

`/workspace/scratch/7c4e33ee17de/held10-tail-preparation/tmpfs-complete-prefix-source-owner-check-20261129.json`

SHA256：`66a865406dcf360c00ce5c5cd25ea213b1f1af2daa342d9e9f7affa22877cb93`。

实际付清三源内存 compile、两条 `--help/--describe` 子命令 exit 0、39 个来源引用、原保护代码身份、纯整数预算在包装前后完全相同、真实非阻塞 memory、真实 allocator 返回先于额外探针、六个全局别名和三个存储边界方法完整恢复。另以明确反事实的整数 $D=0$ 与 $D=B$ 核磁盘信用不会流入 RAM 式。没有构造任何 backing 数组或测试矩阵；旧科学及矩阵等价测试没有重跑。

这次只读 tmpfs 观察的可用 RAM 为 5789380608 bytes，tmpfs free 为 3065712640 bytes、容量为 5225709568 bytes。它只说明该次源级观察；真正启动与每阶段都须读取当时资源，不能继承这些快照数值。一次早期命令行读取 NPY 头曾误用本环境不存在的私有 `_read_array_header` 而 exit 1；正式源使用实际可用的公开 1.0/2.0 头读取器，未因此创建核心或修改原件。

## 范围边界

此入口不宣称解决未知 cgroup/共享外部竞争，也不把 source-only 正常退出说成 M40 求解已返回。它不赋予原初猜 accepted 身份，不改变任何 metric/RMS/BC、完整 Jacobian、几何或尾部门。真实数值进展由原 run、原完整输出及 owned child 终态另行判断。

未来 actual-DN coordinator 的 source_run/work 祖先约束仍独立存在；一个位于 `/tmp` 的新设计 run 不能被无说明地当成旧 workspace 下的 run。需要消费真实新结果时应显式准备合法来源范围，而不能改路径标签冒充旧输入。本条不为尚不存在的 $\lambda=1$ 提供阳性。

Linux tmpfs 的容量与 RAM/可选 swap 语义见内核官方文档：<https://docs.kernel.org/filesystems/tmpfs.html>。本实现不依靠 swap 信用，按全常驻上界付账。
