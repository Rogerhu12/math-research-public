# R87 M40：一次完整 RHS 真实复用与同点完整 CSR/QR 返回

唯一会话 **30122** 在实际原初域求值后，成功消费了一次严格同实例 RHS 缓存，并从同一完整 1537 点状态验证并读取已保存的完整 CSR，随后返回原完整 QR 方向。本条只记录这些实际工程与线性返回，不把它当作整个 BVP 接受。

## 一次 RHS 实际命中

原全 1537 点 initial-domain 求值真实返回，日志 elapsed 为 22.542060479 秒，max RHS 为 14.668825252089963。2026-11-29 02:48:10.464839 UTC 才形成缓存；02:48:10.619229 UTC 首个完整 solver RHS 实际命中。t/y/p 的 dtype、shape、strides、全部 C 字节以及同一对象完整状态均匹配。原缓存扫描的模型数组总量为 69,027,880 B。

原 F 和返回的独立可写副本具有同一 C 字节 SHA `5e96127649a95a9dbcb8b3f3b231ba47ca88929ee9a2700c25cf71c80ac405a6`。完整已算 F 另存为 1,488,076 B 的 NPZ，SHA `2f68a79bf181124bd08af06f1d486582f44c0f6a3cb7c84012cde7eb8761f908`。该 entry 已消费且不可再次使用；后续 RHS、BC、Jacobian 和参数更新仍调用原函数，没有伪增物理调用计数，也不授权跨进程使用这份捕获。

同一自然返回点还真实保存了现存 core 的全部积分表、40 个物理参数列和复数双分量。manifest 为 `31e21528…`，完整 NPZ 为 `a6809f75…`，复制原数组共 56,360 B；没有新增模型、积分或场求值。表值的后验误差责任由独立解析工作承担，本捕获不代替误差证明。

## 同点完整矩阵与原 QR

原资源门和新 pre-J 检查点先真实建立。reader 核实完整 x/y/p/pscale/h 的 C 字节与原状态一致、科学来源字典仅更换逐字等值的 restart archive，再对实际普通盘文件的全部有效 data/indices/indptr 逐项流式核 SHA、finite 和 zero-free。三 SHA 分别为：

- data：`d7eac968814727485b263cbf309665ddf023a180985d4fe7f1e764c0cabb4a69`。
- indices：`768ba074fc0679162773c9c5ea7ccac7f99673f9023cd0ac01114e35ce26be1e`。
- indptr：`a788d4b14832eabe8f0f9d30164fd4cb3c9f6a36c8370806df09754b80859f53`。

矩阵维数为 186,017，完整有效存储项为 49,441,823。历史原 prune 一次保留；本进程在已核 zero-free 的只读矩阵上没有再执行数值压缩。全部行、边界和参数列保留；仅这个已核相同首状态跳过重复装配。后续新的 J 仍走原完整装配。

factor 1 在记录的 elapsed 128.844808007 秒返回，首 solve 在 133.627873250 秒返回。原 normwise backward error 为 $5.468729378304105\times10^{-20}$，componentwise backward error 为 1.0，原 refinement 为 2 步。这些是原 diagnostics 的真实不同量，**不把 backward error 当绝对残差**。完整 QR 记录的 factor bytes 为 780,829,940。

两份完整存储的 solve 后清页均真实返回且 error 为 null。其后的实际 allocator trim 返回 RSS 139,689,984 B、RssAnon 119,930,880 B。首次方向记录的 HWM 为 1,741,148 KiB，只是该时已观测峰，不是最终峰；没有把文件逻辑大小当作 RAM 信用。旧 factor-only 子组件仍带其原 `complete_CSR_remains_anonymous` 标签，组合事实由独立已核的只读 CSR store 给出，不能把该旧子标签当本次组合存储结论。

首个完整事件已分别摘出成不可变小原件，没有复制运行中的整条 trace。当前目标仍是未接受的 $\lambda=.256$、$M=40$；最高全门接受保持 $\lambda=.128$。Newton、最终 RMS/BC/metric 及工程终态另记。

