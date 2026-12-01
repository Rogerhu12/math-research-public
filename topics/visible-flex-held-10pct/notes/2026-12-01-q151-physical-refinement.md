# q151 的同物理度量、全闭面与全时精化

**数值证据。** 每级从相同的两转物理背景和正规帽求完整肩部 Galerkin/BVP 与真的非线性帽 Dirichlet-to-Neumann 边界。冻结值和共同材料图册见 R153。随后各级分别进行完整 Cartesian 公共二 jet 重建、完整帽接缝和固定材料半径 $10^{-9},10^{-5}$ 下的对数平极。标记图固定且局部度量误差恒为零。原非线性盘的边条件在外环，所解的 BVP 没有把平化对数带内部的点误差纳入原残差。

三个原始 manifest 在 `scripts/prefix_recovery_manifest.json`、`scripts/smallcut_manifest_patch.json`、`scripts/nonlinear_tail/adaptive_coupled_seed_deliverable/sources_manifest.json`。以下示例从课题目录运行；$A,O$ 分别为解压的原件和本次工作的绝对路径。恢复工具按每个版本、源路径、字节长度和 SHA 校验。M14、16、18、20 来自 run 46445950602 / artifact 15391683052（ZIP SHA-256 `72f3cb373f9d6e7773c38f1aaa88a5275e611aac630b3b8a2382cf9f1f049caf`）。

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
T=scripts/resume_a1252693/twofold
mkdir -p "$O"
python "$T/restore_sources.py" --repo "$(git rev-parse --show-toplevel)" --out "$O/native"
S="$O/native/bundle/topics/visible-flexible-closed-surface"
python scripts/resume_a1252693/recover_artifacts.py --out "$A" 15391683052
python "$T/refine_q151.py" solve --source "$S" --packet "$A/15391683052/frozen-020" --out "$O/new-022" --modes 22 --cap-modes 64 --radial 32 --tol 4e-8 --max-nodes 1900
python "$T/refine_q151.py" solve --source "$S" --packet "$O/new-022" --out "$O/new-024" --modes 24 --cap-modes 72 --radial 36 --tol 2e-8 --max-nodes 2250
python "$T/refine_q151.py" solve --source "$S" --packet "$O/new-024" --out "$O/new-028" --modes 28 --cap-modes 76 --radial 38 --tol 6e-9 --max-nodes 2800
```

下表的“肩”是完整有限 Cartesian 场的相对算子范数样本，包含赤道准确提升和共享均高。“帽”和“平极”均为连续上界。径向取每个真实分段的均匀内点；对各级再真取固定的 255 个材料角标签，对 11 条纬线用各自的角反解和时间网格复算。第 11 条纬线包含该级空间最大样本所在径向。未标记域全时最大值与单态最大值相等，来自 R153 的相位协变性。每层各时刻采样是对该恒等的交叉检查。

| M | BVP结点 | 肩径×角 | 时间数 | 整肩实测 op | 整帽上界 | 固定平极上界 |
|---:|---:|---:|---:|---:|---:|---:|
|14|815|1645×640|3|2.212466e−5|1.086313e−5|6.2410e−11|
|16|815|2467×768|5|9.675851e−7|4.279494e−7|6.2411e−11|
|18|822|3317×896|9|5.505737e−7|9.677996e−9|6.2396e−11|
|20|848|4276×1024|17|3.069263e−7|4.117295e−10|6.2398e−11|
|22|955|5773×1152|33|1.576806e−7|2.225144e−11|6.2396e−11|
|24|1101|8865×1280|65|7.367958e−8|1.197261e−11|6.2394e−11|

整肩 M24 最坏样本在 $s=.44507637577950326,\psi=\pi/2$，同物理环上原生场 op 为 $2.933550\,10^{-8}$。原先先在 BVP 旧网格积均高，再把真实转点插入最终张量；这会跨越背景的分段。此次另在原物理转点及每个分段中点先行划分，再以同一个物理均值速度计算反导和二 jet。该 M24 的 2217 个张量结点给所有子段五分、1280 角的真肩最大样本 $2.776343\,10^{-8}$；帽与平极界分别为 $1.197261\,10^{-11}$、$6.2394\,10^{-11}$。只改变积分/表示的网格。高频原始边界端口只有 24 个线性斜率；超过 24 时保留原 24 个数逐位，附加正则盘 Jacobi 方程的物理高模斜率以初始化；每一个真正 BVP 边界值和导数调用均使用重新求解的全非线性帽场和其全 Jacobian。

```bash
python "$T/refine_q151.py" reconstruct --source "$S" --packet "$O/new-024" --out "$O/whole-024-dense" --spectrum 159 --angles 2048 --samples 3073 --cap-samples 1281 --cap-angles 1280 --fit-degree 28 --splits 2
python "$T/phase_metric.py" --source "$S" --packet "$O/new-024" --tensor "$O/whole-024-dense/shoulder/tensor.npz" --out "$O/metric-dense-024.json" --angles 1280 --subspans 5 --times 17
```

| M | 原状态 SHA-256 | 原帽 SHA-256 |
|---:|---|---|
|22|`1a4c0881e983da6a3bfe82934921a889e8a3c5c2d815f179adc52f97e666d030`|`28ba873ea8429526c669548f7cebd6785e94db720145dc27327c22194a5de40d`|
|24|`b569c5c33dc0a27d5d07dfb3eb143437cd709f832793731b2bcb142d2cfd099d`|`3d8c0135a3f9299c3b9c1860fa9a4cd74471d70b1134734313b94dc9a9a7fbb2`|
|28|`a06ef96725656f0a98d139bc06e25d8eb719f729950f5e91048db272b254b7b7`|`655495a92200baa0b36ce210add000770c3d26bdcb1e428dc2e0a98e3b8fec32`|

M24 与 M28 在原肩采样共同最坏点 $s=.4457467564936247, u=\pi/2$ 上，主误差约 $1.49425\,10^{-8}$，其中二频 Fourier 系数约 $1.40554\,10^{-8}$，而两层 BVP 容差从 $2\,10^{-8}$ 降至 $6\,10^{-9}$。因此不能用原 BVP 的残差或频率加深代替全闭面度量的下降。

## M32 按原物理转点对齐 BVP 网格

M28 原肩在每个区间取七个内部点、256 角，真实最大样本为 $2.8193065438\,10^{-8}$，位于跨 $[.44480384235476583,.44668967063248355]$。这个跨把两转真实分段端 $s=.44484590508622035$ 放在内部。以 $10^{-9}$ 作为初值网格诊断目标，对超门跨二至四分；再反解相同的单调材料图，把七个未对齐的真实物理/角图分段端插入 BVP 本身。初网从 1354 到 1366 点。独立的真正 Newton 仍收敛于原始方程组、实际非线性盘及原边界容差。目标参数、真实物理积分、$\widetilde g$、$[0,L]$、时间区间和极带均固定。

32 模包含97个肩未知量、32个边界控制、129个实边界条件，配套盘为80角模、40径阶。最终1838节点、相对RMS $1.99485365978747\,10^{-9}$，小于预定 $2\,10^{-9}$；最大归一 BC $6.67\,10^{-16}$。实主赤道系数 $.15098508004527164$，轴向支撑差 $.30169213980850934$。原肩3909径点、1024角的相对算子实测 $8.122836\,10^{-12}$，最坏在 $s=.3174382609716959$；原M28同指标 $1.494249\,10^{-8}$。全非线性盘原 Darboux 网格 $1.111\,10^{-16}$，原一/二阶投影接缝差 $3.949\,10^{-19}/6.312\,10^{-10}$。这里的 $8.123\,10^{-12}$ 仅属于原肩读回，不能以它替代完整 Cartesian 共享二 jet 场的全域误差。

原整阵 SuperLU 被宿主 137 杀死；整个 CSC 再复制成 CSR 的磁盘 QR 在1359、1833节点得到原方向，1835节点被杀。改为每16个径跨直接计算原 Lobatto 条件的所有97状态、32参列，把原实块分批写盘；短块与 SciPy 完整原 Jacobian 逐系数比对，全部端点行不变。原分块正交 QR 的每次解均回到原张量乘法核对。准确插转点后进入1838节点的保存状态，未分批 RHS 的试探再次被137杀死。将 RHS 按16径点求值，从该实际状态重入同一求解器，最终原线性回代相对误差在 $10^{-12}$ 内。外部复现时只需用最后的统一分块命令；原生 BLAS 及恢复路线可影响最低位，必须按实际返回的 SHA 绑定所报证书。

```bash
python "$T/refine_q151.py" solve --source "$S" --packet "$O/new-028" --out "$O/new-032" --modes 32 --cap-modes 80 --radial 40 --tol 2e-9 --max-nodes 3300 --mesh-target 1e-9 --physical-breaks --paged-storage "$O/qr-storage"
# 如有同一物理父包和同一容差写出的真实待求节点，可在新 out 路径重入：
# python "$T/refine_q151.py" solve --source "$S" --packet "$O/new-028" --out "$O/new-032-restored" --modes 32 --cap-modes 80 --radial 40 --tol 2e-9 --max-nodes 3300 --pending "$O/new-032.pending.npz" --paged-storage "$O/qr-storage"
```

| 本次 M32 对象 | SHA-256 |
|---|---|
| 48 项初始化端口，前 24 项保持原值 | `3b6df0e3333cb2b710b12f07a84f47fd2901e5a70bce86bb265d6976142127ad` |
| 真实径网选择和断点回执 | `813e46335d05e66cee9a19b4e33d321b5c7b46d21f2e2583709b95eb7dbf784e` |
| 原 1838 节点待求包 | `3e7815047e5cc4f4620e442bdff2fa336b01c51b96a95e40e0f2e6e6e9da44e6` |
| 接受状态 | `ebc120ae23afbd054ef6d3489007da8eea7c3e2c8c46abe2eb62061bd5bac948` |
| 接受物理五次场 | `cc9b71e20caa7d92813b8f6580259ceb16dfbde32dff28990a0824be693a3060` |
| 接受原帽场 | `f79c1fe333473a1b44742de87805a7e1fbf464a3b2c4d1fad7cd5b8e3666a749` |
| 接受场原肩物理算子审计 | `a54572701bbd47f8e999e1037e4cf2d2922293b9d52620a64a4d428c1a965704` |

补充：M28 整肩转点分段后16333径点、1536角、129时刻的实测算子最大2.918369e−8。M32完整Cartesian共二jet重建、整帽与全域证书继续计算；原肩的8.123e−12不得当作整面结果。

内存有上限时，`reconstruct --bounded-development` 仅将同一均高Gauss积分分成8径点一批、同一Cartesian积分分成32角一批；物理公式、网格与保留角谱不变，支持代码为 `bounded_development.py`。
