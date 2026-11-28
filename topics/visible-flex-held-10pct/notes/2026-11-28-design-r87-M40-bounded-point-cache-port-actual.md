# R87 M40：完整原端口的有界点缓存实返

TTY 71200 已真实 exit 0。原 Node worker 完成全部 40 个线性端口模式并正常 close 0，非线性 calls = 0；owner 于 2026-11-28 22:49:50.820887 UTC 真 join 0，剩余 owned 成员为 0、未发终止信号。此次没有前缀 BVP 或非线性尾响应。

新入口在独立 scratch source 树中，仅把原 `closing_recalibrated_tail.entry.point(x)` 私有 Map 替为有界 packed 缓存。原 miss 上的 profile、分片积分和全部浮点表达式逐字不动；缓存仍保原 `has/get/set` 调用、Map 的 SameValueZero 键语义、所有 g 字段与 A/B/dA/dB。原唯一消费端 `physicalCell` 只读这些值并建立新的 profile 对象；加权 wrapper 在首次查询前安装 integrand。命中时从 Float64 存储恢复完整字段，miss 或逐出仍执行原点计算。

每 entry 最多 2048 个点，按 128 行分配块，所有 packed 数值块总量最多 64 MiB；达到上界时只逐出缓存副本。此上界不冒充完整进程内存上界。启动前只做了一次纯存储合同检查，实际涵盖 −0 键、−0 值、极小/极大有限值、完整字段、原 set 返回、miss、FIFO 与 clear；没有物理模型或 Jacobian。

完整新 M40 返回后，只读取此前已经完成的 M32 端口作兼容核：所有物理 parameters、全部 cut 字段、前 32 个模式及对应 linearSlope 均按 binary64 字节完全相同；新增 33–40 模式亦由本次原 worker 实际返回。没有重新生成旧 M32 端口。

此次实际 443177 次 miss 和 34977580 次 hit；packed 峰值 39823360 字节，FIFO/整 entry 逐出均为 0。因此本次没有因上界产生额外重算；其他输入若发生逐出，仍须支付原 miss 的重新积分成本。执行器历时 22.486010707001697 秒；内核已 join 子进程最大 RSS 300192 KiB，采样最大 RSS 307666944 字节。与此前不同源/不同资源时点的 −9 不作因果推断。

完整新端口、完整原 M32 对照与实际 source manifest 只留 scratch 引用及 SHA；相邻 JSON 不保存科学数组。原 shared-source 未改。最高前缀原全门接受锚仍为 λ = .128。后继用该真实 M40 端口显式传入已审全场 lift，源仍是 λ = .256/M32 的真实收敛但 metric 未过场，只作未接受初猜，继续严格 RMS 与原所有物理/metric 门。
