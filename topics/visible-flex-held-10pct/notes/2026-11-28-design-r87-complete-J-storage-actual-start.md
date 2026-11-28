# R87：从真实 97ec 完整状态启动全 Jacobian 映射存储续算

2026-11-28 20:27:04.295585 UTC，owned observer 已真实启动唯一的 $\lambda=.256/M32$ 原 BVP 续算，工具 TTY 为 1310。来源仍是 `97ec9d07c25d18cd7da7dbade7d5f0902fc1c48b3bbad2ee5b22abe432ed4279` 的全部 1185 个节点、97 个状态分量、32 个参数；既有两步 Newton 和完整升模割线没有重算。此时最高真正接受锚仍为 $.128/M24$，本记录只登记真实启动。

## 数值入口与实际启动证据

入口 `prefix_complete_jacobian_qr_driver.py` 继续原 positive-$\lambda$ V5 参数列、完整 nodal 和 accepted-step 检查点、原 metric observer；全部 RHS、BC、域、Newton、mesh 和科学接受门保留。原 RHS/Jacobian 批仍为 8，完整装配批为 16。已核的新存储 provider 将节点及中点四个完整偏导张量直接落到磁盘映射，再直接写完整 CSR，QR 采用同一个矩阵并在原完整 constructor 返回后映射全部因子。

首次准备记录的 RAM 门确实未过，没有据先前较好的快照宣称启动。独立轻 gate 后来在 20:27:04.208658 UTC 读得 RAM 可用 1969180672 B、磁盘可用 1391108096 B，分别超过 1867210752 B 和 879505408 B 的当次预算，随后 v4 owner 给出真实 child start。命令记录 SHA 为 `bda6fd2fc3cb9b815cc7793dcc9cccff808b03c8fddb23d36e1e25383c796edf`，50 项来源及输入已核。

owner 内部记录 PID/PGID/SID 均为 6、start ticks 为 1194589；它们只属于这个实际 observer 的命名空间，不构成在其他工具进程里按 PID 发送信号的依据。完整命令、不可变 first-start、实际 gate、来源和哈希见[同名 JSON](2026-11-28-design-r87-complete-J-storage-actual-start.json)。

## 显式改变的工程磁盘策略

此前 512 MiB 的磁盘余量是工程默认值。本独立入口明确把最低值改为 128 MiB，并按每个真实新 mesh 的剩余输出上界自动增加；没有把这一改变说成“资源门完全没变”。RAM 的 512 MiB 外部余量保留，全部 warm CSR、QR、完整残差及原非线性回评相位仍计入。

对本次 1185 点：原每 mesh 至多 8 个 full J、24 个 accepted step。连同下一 mesh 首份完整检查点、原 raw cubic 和 physical quintic 输出，未预分配科学输出的保守上界为 45174218 B；全部相位日志及有界 owner 记录预算为 50331648 B，再留 33554432 B 外部写入余量。合计 129060298 B，低于当次实际采用的 134217728 B reserve。更大 mesh 会重新计算，不能把本次数字搬到 6000 点。

完整四个偏导文件含页对齐为 237154304 B；CSR backing 为 312283136 B；全部 QR 因子按完整数组形状逐页计得 398401536 B。包含各自 manifest/journal 预算，partial+CSR 相位为 567263232 B，CSR+factor 相位为 745287680 B；最大相位加本次 reserve 得 879505408 B。这个较低磁盘峰只有在真实 registry 已无活 partial、对应目录已删除，且旧 factor/CSR backing 已消失时才允许使用。所有实际文件仍先完整 fallocate，再按真磁盘 free 核查。

资源等待只原子覆盖 latest，并保存首次及放行记录。owner 的样本日志改为两个 4 MiB 段，保存累计完整事件摘要、计数以及独立 first-start、first-member-limits、实际终态；原进程身份、请求控制、wait/join 和后代清理语句保持。外部共享进程仍可能消费磁盘或内存，预算不是资源保证或信号原因证明。

真实终态后才会按三个独立 owner 分别清理 partial、完整 CSR 和 factor backing。完整字段、最高 accepted 锚、原 97ec、所有新科学检查点都保留。若本次终止或接受，另写新的实际终态记录，不回改本启动事实。
