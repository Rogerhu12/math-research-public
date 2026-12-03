# K25 原源断点恢复与追加状态

会话：Mech-q151-4f20805d-20261202。这里记录实际中断、原场复用与续算来源；不是新的临界厚度验收。

## 原生产任务保存了什么

运行46931697963的 `fold-a90-K25` 使用源码 `fa0a95e4e175de96e00964c071820d20b799863f`，H150、90°、原生网格 `(64,128,25,5)`。数值步骤在2026-12-02 23:33:43.970688 UTC达到310分钟限制；后续工件、摘要和提交步骤成功。实际保存1261个固定幅值截面、5044个原始NPY载荷，完整序号为1–1261。没有最终 `fold.json`，所以不能把最后的近零反力记录当作已经完成的折叠。

来源工件15667028418，ZIP共10616260字节，SHA-256为 `7e0837b0c2b6a863ace8156a6c4ea8e82e61409a8b14496635e0019fa9bb4f49`；原720163字节的 `run.json` 摘要为 `d8cb3f91b1f4eb47e669d4325003ec27eb0ba1e1fd79b382f8490d15db673635`。这些大数组不入Git。原工件、脚本、参数与哈希足以重新生成；本地复用时逐成员核对压缩文件及原数组载荷。

最后一个带完整切线的截面是序号1260：$h=0.018754786121$ mm、$C/C_0=0.917337216912$、径向反力 $7.8604605924\times10^{-8}$ N、消元径向刚度 $4.3575537489\times10^{-7}$ N/mm、固定幅值横向最小特征值 $0.02389921886$、投影余力 $5.4288633345\times10^{-8}$。这些量只描述已保存截面。完整小回执保留了先前的切线截面和最后一个无切线截面，见 [中断记录](../results/free_shell_fold_K25_interrupted_4f20805d.json)。64级与K21的48级还改变原生积分及离散材料环，不能据两数接近就当作纯空间收敛。

## 两种恢复回执须区分

最初只恢复并核对、不启动求解的回执为 [独立恢复核验](../results/free_shell_fold_K25_restore_audit_4f20805d.json)，SHA `8bfbe7803d2b09095016a6b720187bf2fdaea683aa045e3019bca008b9ee1a6b`，其 `restore_only=true`。

实际启动续算用的是 [启动恢复回执](../results/free_shell_fold_K25_launched_restore_4f20805d.json)，SHA `078b2782aaf2b5d55b37a7889f3dbbd4b0164ee94354b1590f5c96eb25c60bc2`，其 `restore_only=false`。两份回执核验同一原1261态；不能把只读回执冒充实际执行记录。

第一次本地续算保留了11个真实新增截面，序号1262–1272，随后进程以SIGKILL中断。原1261个成员的字节均未改变。新增NPZ和各原数组SHA、顺序、参数及实际日志身份见 [追加清单](../results/free_shell_fold_K25_local_delta_4f20805d.json)。该清单SHA为 `ef19bb5e8bf69019c91a47e2e380fa265e199cda462313f32bc33935abf3119a`，是这一段历史的固定记录，不随后续计算覆盖。

实际首次 [命令](../results/free_shell_fold_K25_attempt1_invocation_4f20805d.json)、[资源退出记录](../results/free_shell_fold_K25_attempt1_resources_4f20805d.json)及[短日志](../results/free_shell_fold_K25_attempt1_solver_4f20805d.log)一并保存。中断并不表示最后状态通过或未通过新的物理收敛门。

## 续算入口和可复现范围

从公开原工件续算，使用既有 `amplitude_fold_resume_4f20805d.py` 与 [原工件参数](../parameters/free_shell_fold_K25_resume_4f20805d.json)。它恢复原fa0a95e4源码和实际原参数；浅克隆缺失旧提交时只按该提交进行部分获取，不改用当前求解器。原缓存签名为 `e16c6686387666b29c45`。

第二次实际本地续算复用全部1272态，启动日志明确记录 `restored 1272 fixed sections on (64, 128, 25, 5)`。其 [包装脚本](../scripts/amplitude_fold_delta_resume_4f20805d.py)与真实执行的 `replay_local_delta.py` 逐字节相同，SHA `91d070d0ad7bf2ca8f14e2da736d3b070f1f07adfd27b4b8f6cc1b58522aad6b`；[精确参数](../parameters/free_shell_fold_K25_delta_resume_4f20805d.json)及[第二次启动身份](../results/free_shell_fold_K25_attempt2_invocation_4f20805d.json)列明全部前置文件。该捷径要求保有实际11个新增数组；未持有它们的复现者应从官方1261态按前一入口续算，不能捏造同名数组。

这两次都使用Python3.12.16、NumPy2.3.5、SciPy1.17.0、mpmath1.3.0、Matplotlib3.10.8，BLAS/OMP/MKL各一线程，原几何和材料不变。后续须由实际中心、厚度上下各1%的反力检查和下侧真实谷/峰给出本级判定；相邻空间和独立积分仍须另外核对。保存与恢复成功本身不构成 $h_c$ 或能垒的验收。
