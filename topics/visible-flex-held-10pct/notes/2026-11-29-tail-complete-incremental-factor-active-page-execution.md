# 完整即时 QR、最后读取后的页边界及真实完整 Newton 接线

日期：2026-11-29。本条范围：独立存储来源、完整资源分相位推导、实际 source-only 代码身份及模块安装／恢复。下列检查没有构造矩阵、调用原核心、求值 Jacobian、执行 QR、调用 native 或运行 BVP；没有实际 RSS 改善或新的数学验收。主数值进程由 design 独占，其后采用本源的实际运行应另登记，本条不能替代其结果。

## 1. 接续已有结论

11-28 的 `complete_incremental_factor_mmap.py`（3ef1a307…）和 `complete_adopted_incremental_factor_mmap.py`（5ec33bdc…）已证明完整记录产生后的存储插入保留所有原算术，并已付 compile/help/describe。它们没有实际矩阵或 QR 阳性。

11-29 `2026-11-29-tail-incremental-factor-current-1537-resource-review.md` 已指出：仅更换即时 factor 类，旧完整 warm CSR＋factor 诊断峰仍然主导，不能把约 600 MB 的一项 ndarray payload 差冒充整体资源收益。

本条补齐真实完整执行缺口：完整同一 CSR 的即时 factor 类、最后读取后的 clean-page 边界、完整新相位预算，以及原 ordinary ext4／全 Newton 调用链中的实际选择。原旧源一律保持。

新源及 SHA-256：

- `scripts/resume_20261128/analytic/complete_incremental_active_page_factor.py`：`7633d6864621e97cb2df968e27172f89733e4337ba7c1e7ddb11d5294b2d27fc`。
- `scripts/resume_20261128/design/incremental_complete_jacobian_memory_budget.py`：`8593fa9cb7259a6fbfdb7af13ade51138d40a695699b9e1cec2499c69e36c4f3`。
- `scripts/resume_20261128/design/prefix_incremental_complete_ext4_driver.py`：`15a42bd459b9ba1f445fc5044908827697b6cd5edcf151ea2521fd13e217d603`。

## 2. 每次真正最后读之后的边界

新存储类继承 5ec 的同一直接 CSR adoption 及完整即时记录库存。所有原未知、参数列、边界行、显式零项、奇数层剩余 edge、完整 endpoint 系统和 LU 均保留；仍只有一份完整 CSR 和一份完整 factor backing。

原构造器的新增回调只有：

1. 原完整 `np.isfinite(matrix.data)` 检查结束后释放 CSR 的 clean 页。完整布尔临时量在新预算中另计，不能漏掉这次全矩阵读取。
2. 每 16 条 interval 的原三块 edge `.toarray()` 全部完成后释放 CSR 页，并调用原 unused-allocator trim。所有已经生成的完整 edge 阵仍然持留；当前 row／valid 的实际引用仍在，未谎称它们已释放。
3. 所有原消元记录都已完整映射后、原 `matrix_inf = _absolute_row_sum_max()` 之前，明确释放 factor 和 CSR 的 clean 页。此时只是原构造器内部的真实边界，不把 backing 文件存在当作构造返回。

`_solve` 保留原每条浮点语句，只有以下存储插入：

- forward 中原 `_apply` 返回、`transformed` 两半各自 `.copy()` 和 `cursor += 2` 完成后，释放该条 record 的四阵所在页；
- endpoint 的原 `lu_solve`、除 `row_scale`、除 `col_scale` 全部完成后，释放六个 endpoint 数组所在页；
- backward 中完整 `states[item.middle,item.pivot] = value` scatter 完成后，释放该条 record 所在页。

四个 record 数组、全部 endpoint 数组和所有布局元数据始终存在，保持只读，可以在下一次原 residual correction 中原样再读。所谓释放仅为 clean-page advice，不是删数组、截方向或跳 refinement。每次完整 `_solve` 均分别核 forward／backward 的全部 m−2 条实际 record 库存，以及一次完整 endpoint pass；原零记录的小端点情形也保留。

原 `_solve` 不读 `self.matrix`；在它开始前释放完整 CSR，返回或异常后释放 factor。原 `solve`、完整 `matrix @ answer`、绝对行和、绝对 matvec、全部 residual/refinement/backward-error 公式及停止门保持原方法。因而每次 refinement 都重新进入对应读取相位，不是只在第一次 solve 切页。

record 元数据仅保存对象标识整数、页 offset 和节点整数，没有 factor 或 ndarray 强回指。原 factor weak finalizer、CSR 实例拥有 backing 的生命周期和原真实终止后 cleanup 继续适用。原 cleanup 接受 `complete-qr-incremental-*`，factor owner 的 entry SHA 仍是实际委托的 14c 完整 driver；helper SHA 则明确是新存储源。

## 3. 完整资源账及其实际限制

新预算仍先调用原 65046973… 的完整预算，保留完整 mapped partial／直接 CSR 装配、原所有磁盘容量、动态剩余科学输出／checkpoint／日志余量、实际基线、至少 64 MiB miscellaneous 和 512 MiB external margin。原 1 GiB nonlinear allowance 未降低；它仍是原实测来源外推的调度余量，不是本条证明的内存硬上界。

改动依据是上节实际代码边界：

- 完整 CSR compaction 和全 finite check 各自仍付完整 CSR；finite check 再付一字节／stored entry 的布尔阵。
- interval 提取付所有完整初始 edge、每 16 interval 的 CSR 接触页、真实 slice/boolean/dense 临时及完整 endpoint 工作包络。endpoint 工作包络同时保守包含最后 endpoint CSR slice、其页和布尔量；没有把最后一段 endpoint 读取遗漏在批次之外。
- 即时 QR 付完整初始 edge 上界、额外四个 edge 的当前／前一 pair 重叠、全部当前 pair 临时、endpoint 和一个完整 record 页范围。已持久化 record 不被删除，仅依真实页回调分离当前读取相位。
- 原构造末完整 CSR 诊断额外保留尚在构造器局部作用域内的 pair／endpoint 工作包络。
- 完整 factor solve 付当前完整 record 页、全部 endpoint 页、pair 临时与原完整节点向量。原 saved 共 (m−2)n doubles、states 共 mn doubles、原 RHS／输出／残差均仍在原 16 向量＋misc／excess 账内。
- CSR residual 和 streamed absolute diagnostics 仍付完整 warm CSR 及原双诊断块；没有给予 CSR 的逻辑长度折扣。
- 回到原 nonlinear 之前仍要求原两个 store 的实际 advice 返回。

所有新增 `madvise` 调用都在相应原最后读后。写入的 record 字节先经原逐块相同检查和 flush，再走原 madvise／POSIX fadvise；后来读取的映射只读。successful advice 不是实际 RSS、cgroup 或 page-cache 减少的证明，源和回执均明确这一点。外部共享资源仍可能变化，预算仍是调度估计；原资源检查和分配错误继续真实处理。只有实际匿名 RSS 可以用于原观测信用，逻辑 mapped bytes 不参与。

对当前完整 M48 header（m=1579，n=145，k=48）的实际纯整数预算返回：

| 完整相位变量项 | 字节 |
|---|---:|
| 原全部 mapped partial 活动页与返回阵 | 231566032 |
| 原完整直接 CSR 装配 | 493718424 |
| 完整 CSR compaction／存储 | 954918008 |
| 完整 CSR finite check 加全布尔阵 | 1032321022 |
| 完整初始 edge 加分批 CSR 页与临时 | 671560688 |
| 完整即时递归 QR | 659034736 |
| 原构造末完整 CSR 诊断加仍活局部量 | 997024320 |
| 完整 factor solve 加最后读页边界 | 40613888 |
| 完整 CSR residual／streamed diagnostics | 946381952 |
| 原 nonlinear allowance | 1073741824 |

基线 189489152、misc 67108864、external 536870912 字节仍保留；无基线信用的新进程首门为 **1867210752 字节**。同 header 原完整 warm 预算为 2899943876 字节。这是两个来源明确不同的完整调度公式，不是观测到的进程峰值差，也不是保证当前窗口可以运行。

完整 backing／manifest 相位仍为 **2135879680 字节**，动态新输出余量为 **171966464 字节**，对应原内部 pre-J free-disk 公式合计 **2307846144 字节**；外层 owner 如另付元数据余量，应继续另加，不能把这个内部公式冒作外层全部支出。原工程盘门没有减少，tmpfs 不适用这个入口；新 ordinary root 必须实际 `statfs == ext4`。所有原 owner、不可变 command、完整 literal initializer 和 source hashes 门继续保留。

## 4. 真正接到原完整执行链

新 entry 保持现有 ordinary full-stage 的全部 CLI：

- `--core-rule-command-record`、`--execution-root`、`--numerical-root`、`--stage-command-record`、原 owner SHA；
- 唯一 `--` 后的全部原 scientific 参数；
- 原严格 tol、所有完整 literal nodes／states／p／pscale、mean／profile／chart／port／gauge；
- 原 eef64、c56、c3 一次 initial RHS 匹配，以及 a6/fa8 现有对象只读观察。

原 c9 ordinary 主体、ad313 一次 RHS／现表 capture 主体及原 13c observer 主体均按明确可逆来源选择重用。新的 provider API view 定义就在本 entry，其 `__file__` 指向实际本源，未造假路径或复制假模块。其前驱仍是实际 b231。

进入 ef490 原完整调用之前，只临时选择三个实际模块引用：

- 14c 的 `assembly` → 新完整 active-page factor provider；
- 14c 的 `budget` → 新完整相位预算；
- 3fa 的 `budget` → 同一新完整相位预算。

因此每个新 mesh／实际 pre-J 和原 QR resource gate 都执行该来源，不是只修改最外 prelaunch 数字。完整 partial／CSR install、所有 Jacobian、原 Newton 和原数学门仍是原调用。退出后按真实对象身份逆序恢复；失败时明确记录异常，不无条件写 restored=true。实际 field/run 的原科学来源不重贴，另有新 resource schema `ordinary-ext4-original-full-J-incremental-active-pages-v1`。

原 14c 在调用数值入口之前已无条件写起始 trace；所以合法的原零 J 返回仍可核 trace 并接受零 returned factor，不人为要求构造矩阵。实际返回的每个 factor／solve 只读核其完整记录／页 pass 回执，不重算任何原 audit。

这个入口针对当前完整 material design prefix，拒绝 retained-CSR／tmpfs／tail-config 参数，未宣称覆盖并发 native full-tail RAM，也未将未接受 λ=.256 场作为 DN 或 own-fixed 输入。

## 5. 本次实际执行证据

所有回执在独占普通盘：

`/workspace/library-files/held10-execution-7c4e33ee17de-20261129/dn-work-20261129-a/incremental-complete-storage-source-preparation-20261129-a/`

- `first-two-source-only.json`：SHA `b31243269624e818654443180f931967b32b7bc3e3e3125265ee16fe197d5a3e`。两源内存 compile、完整构造／solve 插入的逆变换、原所有方法身份与当前 header 整数预算实际返回 0；0.6244129440 s，61780 KiB。没有矩阵或模型调用。
- `outer-source-only.json`：SHA `d671b3198b1714ebcce6bdc6ad24ad82b4acd159e953ce1775345a764488f4b1`。外层 compile、全部原执行正文逆变换、三个真实模块选择及逆序恢复、help／describe 均实际返回 0；2.1078187120 s，62892 KiB。
- `outer-command-1.json`：SHA `7bb436e615c515bc0c39ee5f70283efe934413ef32c80536041e02dbef182051`；help 真实 0。
- `outer-command-2.json`：SHA `693b42fadf23eb6ceec2c1986d6688f431c07249a94af6df80164be50a6b808b`；describe 真实 0。
- `additional-source-dependencies.json`：SHA `5e791e3c19a9113527f4bcef5d5ff1764d058404e2b02e2374c361f2a6b221f7`。19 个实际新／父依赖完整 SHA 逐项核同，仅补充完整原 command 来源集合，不能替代旧全部依赖。

预算源的首 apply 在环境 unavailable 时曾无返回；恢复后原 cell 真正完成，并实际读到源 SHA。以上执行均发生在确认真实文件之后，未把未知写入或待启动候补当成功。

本条回执尚未执行此新分支的矩阵、完整方向、原 residual/backward gate 或 BVP。因此不迁移旧 mapper 的小矩阵阳性，也不宣称新实际回收／RSS 峰或数学验收；第一次真实执行必须按这些新源和全部原门另行记录。

