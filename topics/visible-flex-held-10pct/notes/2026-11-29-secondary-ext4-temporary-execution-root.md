# 独立普通盘临时执行目录的真实发现与写测

2026-11-29 01:47:12.650519 UTC，root 对 design 发现的独立挂载进行了实际核验。只读取挂载与目录元数据，没有列举、读取或修改该目录下其他文件。

`/proc/mounts` 的实际记录为 `/dev/vdc /workspace/library-files ext4 rw,nosuid,nodev,relatime 0 0`；真实设备号 65056，与原工作区设备65040、tmpfs设备39不同。写入前实际可用空间为 **19,866,902,528 字节**。

root 在该挂载下创建独占新目录 `/workspace/library-files/held10-execution-7c4e33ee17de-20261129`，权限0700，保存仅本任务的895字节 `execution-root-owner.json`（权限0600），实际写入、读回逐字相同、文件与目录 fsync 均返回成功。owner SHA256 为 `af689fae7fcdf6a6f7cf21f17610c767689c968445389cf6ba45dafd5e911fbe`。创建后实际可用空间为 **19,866,894,336 字节**。

该目录仅用于本任务普通本地临时计算；没有通过任何应用发布或登记为持久文件，也没有获得或声称任何 native Library 文件身份。科学检查点和交付原件仍走已登记的实际持久保存流程。临时 CSR/factor 不进 Git/Release，旧科学场、来源与事件回执保全。

## 对执行路线的意义和范围

该普通盘能够容纳当前完整 CSR、factor 及剩余写入量；这是本次真实容量观察，不保证未来共享空闲量。每个实际分配和原阶段门仍要读实时资源。

它提供与继续 tmpfs 不同的完整存储来源：普通盘执行应依据原完整 warm/constructor/solve/nonlinear RAM 账和外部余量，不套用 tmpfs 身份，也不对同一普通盘 backing 再追加 tmpfs 专用的全常驻量。这里没有修改既有门、科学方程或活进程，也未给任何实际驻留／st_blocks／DONTNEED 信用。新的 reader、owner、location、真实迁移与完整原预算必须分别如实绑定。

当前41928的冻结来源保持。design 负责准备具体普通盘后继；在迁移或释放原文件前，用其原 nonce 协议结束唯一旧候补并读取真实终态。如果旧候补先启动数值 owner，则以真实 owner 状态处理，不另抢第二进程。

将来旧630MB CSR必须全字节复制、独立核验并保原candidate/layout/owner和三数组数学责任，才能处理旧临时bin。本条没有读取/复制大数组、迁移、删旧bin、启动数值或接受新场；只是实际新目录和小文件写测。
