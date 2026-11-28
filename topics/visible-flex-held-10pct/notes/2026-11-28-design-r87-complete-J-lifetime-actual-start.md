# R87：同一完整未接受状态的生存期续算已真实启动

这是 [准备记录](2026-11-28-design-r87-complete-J-lifetime-prepared.md) 之后的独立启动回执；不回写旧准备或旧终态。环境恢复后，原完整 `97ec…` 检查点及 $\lambda=.064/.128$ 的已接受 run/raw/physical 均实读、实核原 SHA，未重生任何数学输入。

## 真实启动

新两入口按此前精确文本落盘，分别通过 `py_compile` 与实际 `--help`，回执 SHA 为 `42eff520fa73a540c71048eb47f5d0a928b469735fdc8c62d229a3e1c1633f21`。这些检查没有执行模型 RHS、Jacobian 或 BVP。

在公共分支协调完成后，唯一数值会话 **TTY 88776** 于 **2026-11-28 21:08:40.975575 UTC** 由原 owned observer 真实启动。启动前实际可用 RAM 为 **5,985,193,984 bytes**、磁盘为 **1,844,400,128 bytes**，分别通过保留的 **1,867,210,752 bytes** RAM 门与 **879,505,408 bytes** 盘门。54 个 source/input SHA 在原 launcher 中真实核过。完整实际命令记录 SHA 为 `5011547a942d065925d31cdd79ede3004cf4ec6be5c0064dfcd137899fa1b6c0`。

执行目录：

`held10-design-work/R87-strict-lambda256-M32-lifetime-complete-J-recovery-20261128`。

这不是仅建立等待 watcher；owner 的不可变 `first-original-command-started.json` 已记录实际子进程及其会话身份。该身份只能用于原 owner 命名空间，不能作为跨工具进程控制标识。

## 完整输入与唯一改动

输入仍为 $\lambda=.256/M32$ 的 **1185×97** 完整未接受 nodal 状态及 **32** 参数，SHA 为 `97ec9d07c25d18cd7da7dbade7d5f0902fc1c48b3bbad2ee5b22abe432ed4279`。原 $q=\mathrm{warp}=.012$、R87 单级 profile、材料核心设置、全部参数列、RHS/Jacobian 原分组 8 和完整存储路径保持。原 RMS $2\times10^{-7}$、物理 BC $2\times10^{-9}$、metric $10^{-6}$、最大 6000 节点及原域门均保留。

本次新入口在实际材料 factory 加载后、新 core 构造前装独立已核的两处死引用释放；其全部原运算次序不变。它在原来就执行的完整 RHS/BC 调用前后记录资源，返回后仅归还已释放 allocator 页。额外相位日志有固定 2 MiB 分段上界，不删除活物理缓存、不增加 RHS/J 求值。

新 launcher 修正真实 `remaining_live_members` 字段；若未来真 join 后确有完整 CSR 回执，则只保留待核候选。任何这样的候选仍须另核当前字节、全量状态/源与 prune 一次性语义，本条不声称已有候选。

## 接受边界

本条只证明新的实际启动和保留的来源/资源合同。启动不等于 Newton 方向、RMS、BC、metric 或整 BVP 已通过。最高真正接受锚仍为 $\lambda=.128/M24$。真实数值返回或终态另记，不回写本启动历史。

相邻 [小 JSON](2026-11-28-design-r87-complete-J-lifetime-actual-start.json) 保存完整 argv、54 个来源哈希、原完整输入、实际 prelaunch/start 回执和真实编译/help 记录。
