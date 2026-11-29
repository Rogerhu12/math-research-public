# Run71：有限Darboux余项、同一实际初始g和三个真实闭球

本公开原任务使用[R814](../results/R814-two-cap-double-kernel-with-nonzero-integrable-tilt.md)的真实双谷/双核机制与[R816](../results/R816-scalar-Darboux-inverse-design-and-two-cap-planar-development.md)的单一高度、冻结径向E和双端Cartesian发展。真实内握柄来自R655，非对称外帽为R680的距离卷积凸体和平行体；不以尖锥、torus或错误拓扑替代整闭球。固定 sin(tilt)=.22。

[R817](../results/R817-finite-angular-spectrum-rigidity-and-tilt-transfer-bound.md)已证明此有限warp-sector试空间不能给精确非径向D=0解。本任务仍是原问题的正容差Cartesian搜索，保原全部预算；只有实际同g误差、固定场细化和全几何返回能决定其数值结论，不从“角谱无限”推断存在。

## 全部源参和原已付输入

[完整交付表](../computations/run71-complete-darboux-finite-shell-delivery.json)：23858 bytes，SHA-256 `19a4b2de4726f7a385919baa4d00bf0a6cf07058c7722e0c964b7b1df2e2a968`，Git `9a382f81a2c6dbcbfc04c0080c08d026e9ef763e`。科学源参共9件（7新、2既有），所有路径、字节、SHA-256/Git及完整原参数同时保留。请求22226B、Git `917e47817188f6ee348a4678572c7c24be6b7322`。

原已付R780输入为公开run46199294994/1、job141147650982、source825d464c41b2b9d06ef8ea39c9c3b6202cf551b4的完整archive15284672601，106371761B、SHA-256 `2d55cb1780e49c40b1d51605518f69d3ccd919505d0cc7d50bba3633c22de155`。只在本公开runner直接读取原完整输入并保其身份，不在root取二进制，不重复上游昂贵计算、不上传/拆分新raw。完整输入receipt另保原作用与run身份。

## 同一有限场与全部原预算

mixed-kernels、cap-weighted、valley-local三原族各有三个粗初猜，再各取三个4/8/16区间后继，合计18个真实stage。四层参数为：

| level | 径向cells | 角基数 | 时间intervals | 原训练r/角 | 原独立probe相/r/角 | 物理发展r/角 | 原迭代/line search |
|---|---:|---:|---:|---|---|---|---|
| 0 | 4 | 4 | 3 | 15/16 | 9/19/24 | 36/32 | 15/7 |
| 1 | 8 | 6 | 4 | 19/20 | 17/23/28 | 48/40 | 18/7 |
| 2 | 16 | 8 | 8 | 27/26 | 33/29/32 | 64/52 | 23/7 |
| 3 | 32 | 10 | 16 | 39/32 | 65/37/40 | 96/64 | 28/7 |

三家各自最终冻结同一高度参数、E、倾角与材料labels后，以.5/.75/1三发展精度独立评估，不能重新拟合。随后原三家各69真实物理相和7份完整闭球mesh；所有两rim六jet、全域三Gram、实际曲率/法弦与整件身份都由同次原runner返回。主Gram直接对实际连续F0的同标g0；设计E只作为另一个独立误差项。三个不同候选/设计不混拼。

## 几何与真正未付条件

本次终端把有限点集直径差及有限凸壳体积差明确作为离散商距提示；没有连续覆盖证书时不称整个光滑面δE已证。原R680的 sinθ=.27、held=.3024、reach及净空属于另一个几何族，不能转授给当前.22倾角的独立高度/发展场。当前闭球需要自己的完整支撑/全像、D、真实固定握、reach和全phase证明。

本说明写入时尚无原run/PID或返回结论。工作流安装后由原observer记录真实entry、环境、自然退出、全部原stage/固定场精化及每份终mesh的完整身份。原请求Python3.12.14/NumPy2.2.6/SciPy1.15.3；实际版本只由该run记。全部新raw留runner，无artifact/release/分片上传。
