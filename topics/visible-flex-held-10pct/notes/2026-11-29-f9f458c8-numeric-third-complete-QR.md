# λ=.512、M=48 第三个完整 Jacobian 的块 QR 返回

**启发式/数值证据。** 这次计算从第三个未接受 Newton 状态（pre-J 文件 SHA-256 `445dc0a1319fc609374c50c6bfd39b36dc15160795a79b758143e4a48623a883`）已经装配的 CSR 出发。它首次完成该 Jacobian 的 QR 分解。最高已接受设计阶段仍为 λ=.256。

原目录以下记作 `R=/workspace/library-files/held10-execution-7c4e33ee17de-20261129`。从仓库根运行
```sh
python -u topics/visible-flex-held-10pct/scripts/resume_f9f458c8_stream_qr.py \
  "$R/M48-lambda512-incremental-full-J-20261129-a/original-prefix/retained-complete-CSR-candidate.json" \
  "$R/f9f458c8-M48-third-QR-pairs"
```
计算进程返回 0。结果 `factor.json` SHA-256 为 `1707df3fbe488ff92417eeb49148c2539a91fb5ba782aefed0d944c4004fe4e6`。

| 对象 | 数值 |
|---|---|
| 节点、状态分量、参数 | 1717、145、48 |
| 矩阵维度及连续区间数 | 249013、1716 |
| 原压零一次后的非零项 | 78606304 |
| 完整新消元对数 | 1715，复用 0 |
| 全部行的矩阵无穷范数 | 484534.48637763446 |
| 最终缩放端点系统 LU 数组 SHA-256 | `0b03d1ba401610d50b889c655515f580dd96ac60285f8fec8e0e2952efc33c30` |

读数值前对有效只读 data、indices、indptr 全部分块计算 SHA-256，与原装配者的压零后摘要逐项一致；完整候选 SHA-256 为 `16605a70216d5d4d24f9a3ff475f6480e7b6692bb0b6a6470df6a9a1667c689d`。本次没有再次压零。

`block_qr_v2.py` 中每条父边合并两个相邻子区间；将共享内部节点的两块列叠起，带列主元 QR 后，同一正交变换作用在外部两端及所有参数列。变换上半、Householder 数组、tau 和 pivot 按对保存，下半产生下一层边，奇数余边原样传递。原排序与完整端点方程均保留，最后使用原两层尺度与 LU。流式实现仅把初始边改为按需读取，每对变换完整落盘，原有完整数组和方程数量均保持。此回执中的线性 solve 次数为 0，后向误差字段是未使用的初值，不能充作残差证据。

同一状态的外层 v2 入口已真正通过参数记录检查，从 10:48:55 UTC 启动，初始完整节点 RHS 返回，最大绝对值 24.724123765427624。owner 在 56.612 s 后真 join(-9)，remaining=0、signals=[]，最后观测为第四次完整 RHS 开始；没有返回到第一次实际 CSR 接入。第三 QR 因而使用上述独立求解器。现有记录不足以辨明 -9 原因。


## 当前后继与源码

完整流式实现内容SHA-256为 `033c7bc01e44b1d2488f21df316f34fdaa8d75ed2b2ef67f70844df8de23092e`。原冻结outer v1/v2分别归档于 `scripts/resume_f9f458c8_sources/`，wrapper为 `scripts/resume_f9f458c8_retained.py`。`scripts/resume_f9f458c8_newton.py`保完整节点/中点Hermite残差和全部BC，对原21个步长做原方向范数下降检验；真实会话55595已启动，执行宿主随后不可用，没有取得该过程的终态或方向结果。它不是整个BVP的最终验收器。

除脚本和本记录外，原CSR与本次因子/数组均未提交到Git或Release。继续时须使用原完整状态、生产者manifest和匹配的矩阵摘要，不能凭本记录虚构缺失数组。
