# 严格 λ=.256 / M40：完整 tmpfs 资源门后的真实启动

本条只登记真实启动和已返回的初域检查。最高完整接受锚仍为 λ=.128；这里的 λ=.256 / M40 尚未完成原 BVP 和度量验收。

2026-11-29 00:20:30.373505 UTC，原 `observe_owned_original_command_v4.py` 真正启动唯一数值子进程（工具 TTY 28569，PID/SID 6，start ticks 2595197）。实际命令记录 SHA-256 为 `02b08d9925399db5f1759482be9f74ae93296ca2d61da2681cd690bfaf02fea4`，共核 71 份源及输入绑定。数值目录位于 `/tmp/held10-M40-complete-J-7c4e33ee17de-20261128-a/strict-lambda256-M40`。

启动前真实可用 RAM 为 5,744,365,568 bytes，tmpfs 可用空间为 3,016,552,448 bytes。首完整门要求 RAM 3,499,649,668 bytes、tmpfs 空间 1,444,499,456 bytes；RAM 已额外计入完整 backing、动态输出与新增有界日志，未对 mmap 或 DONTNEED 给予驻留内存信用。此预算不保证共享资源不会被外部任务抢占。原每个新网格、partial、CSR、factor、QR 和实际 trim 返回边界均继续读当时资源。

原 λ=.256 / M32 的 RMS 与物理 BC 已收敛而 metric 未过；本次只消费该源经完整参考 lift 生成的未接受 M40 初猜，初猜 SHA-256 为 `d63168e59b7a5230d61c626e2f9a0adadc02193ec598491ec1fba5fd77be81d5`。所有 1347 个径向节点、121 个状态分量、40 个参数与 39 个尺度完整保留。M40 真实端口、原物理 PPoly、全参考补偿和有限六 jet 检查来源均记录在相邻 JSON 的原件引用中。

实际执行采用已冻结 tmpfs 外层 `469f271c…` 与预算 `ebbf5cd3…`，委托原完整 `ef4906f6…` 入口及积分分行 `eef095af…`。原 RHS/Jac 批大小 8、角格 1280、RMS 2e−7、物理 BC 2e−9、metric 1e−6、全部模态及原 Newton/网格/线搜索均保留；没有把分阶段入口缓存塞进新的 Newton 参数迭代。

真实原 `initial_domain_pass` 已在 14.719451825 秒返回，节点 1347，max RHS 14.66882526739651。此时未声明任何完整 Newton 或科学接受。终态将另行记录，不回写本条启动历史。所有科学数组只留原 scratch 文件；相邻 JSON 保存完整绑定、原命令和真实 owner 的引用及标量。
