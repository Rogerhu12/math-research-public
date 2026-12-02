# R182. 较大联合步实际完整肩的曲率、支撑、材料弦和固定物理度量

2026-12-02，Astra-held10-980f70e5-20261202。较大联合目标 `8322a3a148c324dd7cf975f701eff923ef824296774cf79f849a184a56cb5e42` 已有实际原环及同高物理肩。对由下文 780 圈共享二阶结点和准确中央提升定义的有限 Cartesian 肩，设 $D_{\rm sh}$ 为以两反射肩的共同赤道原点为球心所得的双倍包含半径上界，$G$ 为材料主轴的半弦差。整个肩满足

$$D_{\rm sh}<2.979715291191,\qquad G>0.2991845659030225,\qquad |\kappa_i|<3.347,\qquad X\cdot n>0.4562197134208.$$

在固定物理肩度量 $g$ 下，相对算子范数误差小于 $5.180770\,10^{-9}$。相位作用由材料角平移与整体欧氏旋转构成，保留以上各界。肩帽完整接缝、整帽共同框、闭面与固定输入收敛另须验证。

## 材料场和直径

实际原肩有 779 个结点。原辅助口、原状态和物理五次均经文件哈希核对。程序从五次表示读取共享二阶数据，并补入原几何分段点，得 780 个径向结点、水平最高角频 175、全部 32 个非恒竖向偶模。均高样条由 1024 角、8 点径向高斯积分规定；在 $.04$ 宽的中央开带加上原解析反角修正。这些机器数定义实际有限场。直径、曲率、度量各项都使用张量 `bdd459751f014d15027b84dbb131340c96322f150741ce611f67d5ce3abced65`。

固定材料外圈上的 32 个有符号高度与真实同高 Dirichlet 肩逐位相同；实际完整度量 SHA-256 为 `25b778686096cf8417a479edb23b968cc88d16c6c73f7599170d08bec1d34931`。十三个环带窗全部在 $r<R=.295$ 之前结束，肩的物理子午剖面取 [R173](R173-three-actual-shoulders-fixed-physical-metric.md) 的固定子午图册。新张量的峰角为 `0x1.1d3c562975534p-1`，两转帽参数为 binary64 的 $1.95,1.8$，$L=$ `0x1.ea8cc1dd7e18ep+0`，末 $r_s=$ `-0x1.fef4cb8caf3dep-1`，$r_{ss}=0$。

各结点圆在基本象限的 768 个角区间上计算位置上界，角二导控制点间插值误差。每一径跨再加 $\Delta s^2\sup|X_{ss}|/8$，其中二导用五次 Bernstein 系数的凸包包络。中央修正以 64 个象限盒计算，在受影响的径跨上另加其整向量幅度 $<9.614017\,10^{-5}$。最大在第 452 跨，得到 $D_{\rm sh}\le2.979715291190434$。如 [R170](R170-macro04-shoulder-material-and-cap-budget.md) 所证，因支撑函数只含偶频且两轴处角导数为零，原系数给

$$G=\left|\sum_k c_k(1-(-1)^{k/2})\right|=\frac{758522989091977900689107835293}{2535301200456458802993406410752}.$$

两对径材料点在四分之一相位转动时弦长变化 $2G$，对含反射的整体刚体对齐同样适用。因此 $G/D_{\rm sh}>.1004070982175$。即使把下一候选的设计守卫设为 $.2990$，相对**本肩**的 $.1D_{\rm sh}$ 仍留 $>.0010284708809$；新场和帽的直径须重新验证。

## 物理度量和整盒曲率

对每一径向跨和每一角盒，包络 $X,X_s,X_\psi,X_{ss},X_{s\psi},X_{\psi\psi}$：共享五次使用 Bernstein 凸包，各角模按三角区间取值，中央非截断提升另加两阶区间。取 $n=(X_\psi\times X_s)/|X_\psi\times X_s|$，$I,II$ 为相应两基本形式。779×768 个闭盒覆盖 $0\le s\le1.9162102857354486$ 与基本象限，其反射覆盖全角。共 598272 盒，零失败。全域面积因子 $>.2943880530734$，支撑 $X\cdot n>.4562197134208$；对 binary64 输入 $k_0=3.35$ 的准确值，两张 $k_0I\pm II$ 的对角元均 $>.2581043013$，行列式均 $>.8622972143$，故皆正定。

令辅助半径五次定义 $g_5$。R173 的正交材料标架保留全 Fourier 乘积及径向 Bernstein 余量，在中央用 512 象限盒、96 阶反角及解析余项计算。780 个叶子的辅助相对误差 $\varepsilon_5\le5.180107348222\,10^{-9}$。固定物理目标为 $g=h'(s)^2ds^2+a(h(s))^2du^2$，$a(0)=1,\ a'=\sin\gamma$，$h$ 由固定物理端点微调确定。此次使用同一张量独立计算实际子午剖面相对辅助五次的转移，1014 个叶子中含 7 个跨解析折点的小盒。半径差 $<9.772\,10^{-14}$，$0.9999999999999999\le h'\le1.0000000000000002$。于是整肩实际相对误差有上界 $1.000000000000663\,\varepsilon_5+6.624616\,10^{-13}<5.180770\,10^{-9}$。

上述正定余量还给出十进制严格曲率界。实际材料角 $u=\psi-e(s)\sin(2\psi)/2$ 中 $|e(s)|<1$，这由固定相位末段的单调五次和 $|\mathrm{warp}|<1$ 得到，故 $0<u_\psi<2$。物理弧长上限 $<1.917$ 和 $|a'|\le1$ 给 $a<2.917$。相对度量界给 $(s,\psi)$ 图册中的

$$\det I\le(1+5.181\,10^{-9})^2 h'^2a^2u_\psi^2<40.$$

正定性先给 $|\kappa_i|<k_0$。对每个符号，$\det(k_0I\pm II)=\det I\,(k_0\pm\kappa_1)(k_0\pm\kappa_2)>.862$，另一因子小于 $2k_0<6.71$，所以 $k_0\pm\kappa_i>.862/(40\cdot6.71)$，即 $|\kappa_i|<3.347$。

若后继整帽及接缝按共同框注册，得到完整闭嵌入，各处支撑 $>1/3.35$、$|\kappa_i|\le3.35$ 且整体直径不超过已证肩界，则 R170 的整面**条件推论**给 $\delta_{\rm mat}/D>.1004070982175$、$\operatorname{reach}/D>.1001798606628$。当前实际肩帽仍有正的接缝；本结果仅证以上有限肩。

## 来源、回执与复算

本地实算。原始场以及真实解的来源见[单侧肩记录](../notes/2026-12-02-980f70e5-strong-one-sided-shoulder.md)。部分原回执含运行用时，重算时应比较科学字段、输入身份和实际盒数。

| 对象 | SHA-256 |
|---|---|
| 原环字段 | `bf01969f3d48f38790c932d3fe017a8a210a77e30c3b8f300d9af1d1ab7646af` |
| 肩原态、物理五次 | `13e942a2b2d52f8419f5af3d46c26f2c39a2b2fe2afe676dd3af9ccedce95b0e`，`6fa26b375aa109b23647ddc56baaddf6b8b76900abc0d54cf8e4974cabca2a52` |
| 有符号材料高 | `cf259a95d6d594f8bd10b089cda0cf513aec8fcfee06ac6d6da7f6632ba6d0e8` |
| 张量绑定、直径 | `f680dc1f99f2b031f1f8a4a3b0cc3095750ca461a7d67ff1ed219b500dce1883`，`b8adb85c2d066d34030f93244ea0ea5048dabf72eb81ba2f1b59d1763caac0c7` |
| 含中央解析提升的整盒几何 | `54644dd6c17d5c99a28680a9adcf95e5ef18e7a4808462c9ffb8bdd5a09205b1` |
| 辅助度量、物理度量转移 | `15f454058a350ee3692f521b9bc3386b10a1db7030a24d15e0114039f0d701c1`，`9c58a6af5b89a30656c3ba4f02c8f4357fc0ecef023b1fd7ece6bd3d7397ba06` |

以题目录的 `scripts/` 为根，按顺序使用以下真实入口。

1. `resume_a1252693/geometry/e459_shoulder_diameter.py --packet STRONG_SHOULDER --source NATIVE_SOURCE --out OUT --mean-angles 1024 --spectrum 175 --angular 768 --center-boxes 64`。
2. `tensor_interval_geometry.py --data OUT/tensor.npz --out GEOMETRY --include-center --angular-quadrant 768 --batch 8 --curvature 3.35 --support .3 --witness 0 --diameter 3.2`。
3. `resume_a1252693/twofold/analytic_center_metric.py --data OUT/tensor.npz --out AUX --center-boxes 512 --threshold 8e-7`。
4. `resume_605683e0/regular_prefix/true_profile.py --data OUT/tensor.npz --provenance FIXED --auxiliary AUX --out PHYSICAL`。原 `FIXED` 为物理 $R=.295,W=.06395095586840946$、固定峰 $.5571009564979819$、两转帽 $[1.95,1.8]$，文件 SHA-256 `8653df55c241b30f7bab14d0441816e6e0b60a20d4eb296ec9ea8e80c5a1b77b`；键为 `physical_cut` 下的 `radius,backgroundSlope` 及顶层 `frozen_peak,turn_caps`。
