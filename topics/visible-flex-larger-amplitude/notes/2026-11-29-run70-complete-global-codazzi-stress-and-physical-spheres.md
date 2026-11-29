# Run70：双帽完整带的真实全局应力与四个物理闭球

本任务继续[R813](../results/R813-macroscopic-shear-across-both-shoulders-and-a-two-cap-Codazzi-initializer.md)的正向全带 Codazzi 种子。原 R808 plain 与 R809 prebent 各用自己的固定初始材料度量，各有 metric / tube 两个完整求解分支；四个独立原进程依次完成自己的三个细化层。不同材料和阶段结果不相互冒充。

## 完整原输入与预算

[完整交付表](../computations/run70-complete-global-codazzi-stress-delivery.json)为42538 bytes，SHA-256 `64e5fa993ff516cb7668d1b267d873c8f91baabf77317131aff1c5bd10849d27`，Git blob `1a1514bfa7f8bf2cc052890fcf571f93754bd999`。它逐件保留全部新源、原依赖、完整原参数、请求、发布控制和整件身份。科学输入共21件，包含六件 R813 新科学源、十三件保留科学源和原 launcher / params。请求为42748 bytes，SHA-256 `737aedd7dd48fa00638067cee7f9b61fac225b6d664121c072b077bbd6d16078`，Git blob `a55007752d9cd9a12775a2d9fe9312250abd271e`。固定环境请求为 Python 3.12.14、NumPy 2.2.6、SciPy 1.15.3；实际安装与进程信息由本次原 runner 返回。

| 层 | Gauss | 周向弱元 | 每段轴向弱元 | 应力 Fourier / Chebyshev | 原周向 / 每段轴向传递 | GN轮 / 子空间方向 | 相区间 |
|---|---:|---:|---:|---|---|---|---:|
| 0 | 14 | 44 | 6 | 3 / 6 | 64 / 8 | 6 / 10 | 6 |
| 1 | 22 | 72 | 10 | 5 / 8 | 104 / 14 | 9 / 15 | 12 |
| 2 | 32 | 104 | 16 | 8 / 12 | 152 / 22 | 13 / 20 | 24 |

每层原节点及全部中点给13、25、49个真实相位，覆盖同一[0,.9]。四族各三层各有 stress、transfer、geometry、stage、meshes 五份逻辑报告及五份真正整闭球 OBJ；原总责任是60报告及60整网。传递终测同时使用原角向/轴向划分和两者各自翻倍的划分，不以同一离散弱方程替代独立物理重建。

## 真正求解和判读

全带弱应力覆盖两实际肩部及整个中央，保两个真实帽 traction、八个带符号剪切试验矩。随后联立 Gauss 残差、两个空间周期、两端真实位置/frame/六jet和物理接缝；终测直接计算已接合闭球的三项 Gram、曲率、法球与全网。八个弱矩和物理重建的八个矩分别返回，保每个最大幅度原符号及其真实相位；强 Codazzi 两分量也收费。有限离散弱解不等于连续 Codazzi 解，有限相位/网格也不等于全部时空已证收敛。

本次原入口在公开 Actions，工作流 `visible-larger-run70-global-codazzi-stress.yml`。本说明写入时尚无实际 run、PID 或数值返回，不预填成功。真实 entry、各 worker 生存/自然退出、每件报告及每件 OBJ 的整 bytes/SHA-256 由本次 observer 和 HANDOFF 实时记录。原科学输出全留本 runner；不上传 raw、artifact、release 或分片。68及其他已启动任务的完整原预算保持。

仍欠同一固定实际初始g、全部相位的目标Gram误差和真实收敛、闭球全时嵌入/厚性及完整商距条件。它们必须由这个实际有限场支付。
