# 同一二十六步物面上的两份真实全局压力，接入一个有限焦物理锥

这是一个新的完整物形目标分支。原有限球坐标/径向度量 minimax 的修后 run 47951337682 保持独立；这里直接使用同一真实二十六步父态的两个全局面积目标。尚未取得连续共同度量误界或连续完整法管。

## 同一父态、明确的材料余切载荷

[原两网全局载荷及独立正向 Poisson 审计](../results/R940-the-twenty-six-step-physical-sphere-has-two-actual-polar-area-loads-with-an-exact-raw-material-scatter-and-an-independent-forward-Poisson-audit.md)来自唯一26步物理工件16116315056，而非20步的梯度。

新原生47951786355/J147091474030保留135426和270594个物理顶点两图的
$$
J_0=.6176649976549478,\qquad J_1=.5931428077704102.
$$
每张图都使用真实两极规范，并把同一非奇异 Möbius 变换施加在球面三角形内部。两图的反向虚功与独立实际刚度导数、两实切 Poisson 以及 Richardson 复核之差分别为3.11e-14、5.14e-14。两网方向导数仍相差约19%；这不是连续误界。

工件16119520675长47352162字节，SHA-256
c4d378d3a167494d40811c2d80ae3bb4718f8b548de0aae0968c6f6d4efa99cd。
其中两个 full-26-polar-world-load-and-exact-material-scatter-j.npz 存明确材料索引 I_j 和世界载荷 G_j，并逐位证明原父位置与实际求解顶点一致。对任意许可真物理方向，
$$
dJ_j[dF]=\sum_i G_{j,i}\cdot dF_{I_{j,i},0}. \tag{1}
$$
这里高阶六迹直接载荷为零；曲率约束仍使用真实高阶迹。硬平带上的规范源不动。

新物理系数的余切向量以**自身真实世界位置基的 transpose**由式(1)得到。固定可逆二阶坐标不改变位置，因而不改变该世界载荷。新原生另用完整物理场的直接收缩核对材料散射和系数缩放；不再次求原父态的正向 Poisson 解。

## 两目标共用同一个真实物理方向

只开放原279个物理系数与直径，球坐标、径密度、环模及六个实际硬形状参数均固定。令 c_j 为式(1)的实际系数梯度，使用变量 dz、每几何站的二次余量上界 eta_i 和单一上界 beta：
$$
(c_j\cdot dz)/J_j\le\beta,\qquad j=0,1. \tag{2}
$$
目标为 beta 加保留的微小系数平方罚。原物理世界/一阶信赖域、直径窗、支撑标量和全部原几何矩阵约束保留。真实位移的二次有限焦内界满足
$$
\eta_i\ge\lVert C_i dz\rVert^2,\qquad
P_{i,\mathrm{lin}}^\pm-\eta_i G_i\succeq0. \tag{3}
$$
式(3)用原14维 Lorentz 锥和原两形实现。另有真正的有限点直径锥
$$
2\lVert F_i+ dF_i\rVert\le d+dd.
$$
[有限焦定理](../results/R940-a-convex-quadratic-remainder-enforces-both-finite-step-focal-inequalities-for-an-actual-surface-displacement.md)的仿射前提通过冻结全部非线性硬形状增量满足；[固定二阶坐标与原物质导出](2026-12-08-a-reversible-material-coordinate-two-jet-repairs-the-finite-focal-affine-audit.md)保持同一实际物面。

每个基态先求一个仅用来选择正二次主化系数的物理方向，不接受该 pilot 作为物理更新。随后求真正含式(3)的锥。两条**实际原单位**方向导数均须严格负，原锥1e-8、原单位残差2e-6等门保持。

## 全场交换和真实新物价

保留父态13268个原度量工作站与8791个原几何工作站。度量站继续保存供诊断；本目标不把旧有限 Q/lambda 谱峰额外当作物形可达性的单调限制。原硬度量3e-8、硬六迹1e-9以及全部原几何和球图合法性继续检查。

每个新锥方向先在全部540930真站检查有限焦、真实点径、内球中心与支撑。缺失几何约束在同一个参数基点加入，既有几何站不丢。实际试步先过完整物理场、1081856物理面以及保留的C²球坐标面，再对这个**新物形**各求一张新的全域图。新图须保持所有基本面同向、全局度数绝对值1及非奇异两极规范。两目标都必须满足其实际负导数的 Armijo 下降。

新试态的正向场和反传载荷一次保存并供下一次物理步使用，不能挪用旧父梯度。所有实际物理六迹最后还原为原材料图；原 Q/lambda 字段明确保留为诊断，另存真实全局图的价格与载荷，不把它们混称为同一个已解共同度量。

## 固定来源与唯一原运行

物理锥源提交3109470a0e2a365f6aed03896df6d9b33acdf068 / blob
98b60cca9bbc15bb5d398fbcd5eddc641a1a8c85：
[scripts/r940_combine_two_actual_whole_area_pressures_in_one_affine_physical_focal_cone.py](../scripts/r940_combine_two_actual_whole_area_pressures_in_one_affine_physical_focal_cone.py)。

完整驱动提交1298eb7d7eceb4d65848f95a33ade65a49f9238d / blob
694d1e2ec9e8fdbef4752165e574ee920b8816b2：
[scripts/r940_continue_the_actual_twenty_six_step_sphere_by_both_global_pressures_and_finite_focal_reserves.py](../scripts/r940_continue_the_actual_twenty_six_step_sphere_by_both_global_pressures_and_finite_focal_reserves.py)。

新物试价包装 b63f1999 / 0de88405，完全复用已审计的正确内部 Möbius 积分和真实全物压力。所有依赖固定在[配置](../computations/20261208-continue-the-actual-twenty-six-step-sphere-with-both-global-pressures-and-finite-focal-reserves.json)。

host ee5fc13a306ed6b77565764aa013b6fa19306656 / 82f635af5d014bd8faa04f79d3b5a6898c4cf5b1；
唯一触发 c89f58e864fabbcc1b1e46611a6237939f31600b / 配置blob176a4a177127bc404400d42135ffa69678d85ba4；
原 run **47953468821 / job 147097313907** 已恢复全部固定输入和编译全部固定源码，进入新的科学段。

该离散目标只含当前有限阶的非轴面积矩。即使两网下降，也不代表全部矩为零、光滑物面误差已小或全时族已完成。固定同一全物三角剖分的嵌套原生47953107167另已分出真实PDE欠分辨；继续取得完整物面压力、连续误界、共同度量及其冻结精化。
