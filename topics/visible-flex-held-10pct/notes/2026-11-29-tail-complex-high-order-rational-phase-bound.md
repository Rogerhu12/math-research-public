# 不需 y 反射的高阶完整张量有限相位见证

2026-11-29；Astra-held10-7c4e33ee-20261128，tail_closure。

**状态：新的全阶条件命题已证明；独立有理入口及完整正弦/余弦检查实际返回 0。没有新的 λ1、own fixed 场、活动矩积分或曲面验收数值。**

## 1. 与已登记结果的精确区别

[R67](../results/R67-universal-threefold-marker-and-euclidean-noncongruence.md)已给非圆核心的某个有限阶非零矩、完整活动/固定帽分解和全谐波帽。[R93](../results/R93-finite-high-order-phase-witness-and-euclidean-bound.md)已给有限相位见证与任意秩中心张量的全欧氏群 Hausdorff 控制。本条不重证这些结论。

R93 §1 明确要求活动张量与固定帽张量**各自**具有 y 反射对称，因此其式(3)只有余弦。若尚未证明新实际活动项的 y 反射，不能直接以那个 J 点差分消掉可能存在的正弦项。本条保留全部这些项，以 2J 个明确内点提取完整最高复频率，再直接复用原 R93 距离常数。

前一份[第三阶两时点证明](2026-11-29-tail-own-fixed-two-time-full-euclidean-bound.md)在真实 Re A3 区间排零时只需原时间中点和终点，仍是那个情形的较短入口。本条不替换或修改它；本条还可消费高阶矩的虚部分量，或一个独立认证的复模长下界。

README 的量为 D=diam(F0(M)) 及

$$
\delta_E=\max_{t\in[0,1]}\inf_{Q\in O(3),\,a\in\mathbb R^3}
 d_H(QF_t(M)+a,F_0(M)).
$$

每个见证都与原初态比较，完整时间域不变。未对齐的 held 最大变化量是另一条独立验收门，本文没有要求或声称两门由同一时刻见证。

## 2. 完整张量最高权：正弦项不能删

设完整同一固定 g 相位族的有界内部为 Ωα，令 N=3J，J≥1。要求真实完整分解

$$
T_N(\alpha)=\int_{\Omega_\alpha}X^{\otimes N}\,dV
   =R_\alpha^{\otimes N}A^{(N)}+B^{(N)}.
\tag{1}
$$

所有相位保持 C3 和 z 反射；因此质心和凸包 Steiner 点都为零。I_N=||T_N||²是完整中心秩 N 张量范数，不是单个复矩范数。固定帽的最高水平权矩 B_N 实正，活动矩 A_N 允许为任意复数。这里只需帽的既有实正合同；**不假设活动项具有 y 反射**。

用归一化水平复向量 (e_x±i e_y)/sqrt(2)，最高权 ±N 的完整范数贡献为

$$
2^{1-N}|A_Ne^{iN\alpha}+B_N|^2.
$$

其余权严格低于 N；C3 只留下 3 的倍数。因此保留全部实项有

$$
I_N(\alpha)-I_N(0)
 =\sum_{h=1}^{J}\{a_h(\cos(3h\alpha)-1)+b_h\sin(3h\alpha)\},
\tag{2}
$$

且最高系数准确为

$$
a_J+i b_J=2^{2-N}B_N\,\overline{A_N}.
\tag{3}
$$

固定帽的较低权、活动项的全部较低权和所有正弦项均留在(2)。即使 N 为偶数、存在其他迹分量或 z 分量，也不影响最高权计算；它们只改变较低系数。

## 3. 原完整时间域内的有理单位圆节点

设真实相位为 α(t)=Ωt，Ω>0 是实际合同的准确数。取

$$
x_k=\frac{3\Omega k}{4J},\qquad
\theta_k=2\arctan x_k,\qquad
\alpha_k=\theta_k/3,\qquad k=0,\ldots,2J.
\tag{4}
$$

所有 xk 有理时，单位圆坐标

$$
\cos\theta_k=\frac{1-x_k^2}{1+x_k^2},\qquad
\sin\theta_k=\frac{2x_k}{1+x_k^2}
\tag{5}
$$

都是准确有理数。公式中的反正切只定义数学时刻，不由 libm 近似来证明区间。由于 atan x<x 对 x>0 成立，

$$
0=\alpha_0<\alpha_1<\cdots<\alpha_{2J}
 =\frac23\arctan(3\Omega/2)<\Omega.
\tag{6}
$$

故所有 tk=αk/Ω 严格位于原 [0,1)；原终点 Ω 和整个原时间域保留。对于 R87 的准确 Ω=4/5 直接使用(4)，不把显示浮点 .8 偷换成有理 4/5。若实际来源声明另一个正的准确字面值，应将那个值代入。

## 4. 完整次数 2J 多项式与复 Lagrange 功能

记

$$
P(x)=(1+x^2)^J
 \{I_N((2/3)\arctan x)-I_N(0)\}.
\tag{7}
$$

由

$$
(1+x^2)^J e^{ih(2\arctan x)}
 =(1+ix)^{J+h}(1-ix)^{J-h},
\qquad -J\le h\le J,
\tag{8}
$$

P 是次数至多 2J 的实系数多项式，且 P(0)=0。这里没有截断三角级数或丢掉较低频率。

把 x=i 代入(8)：除 h=−J 外均有正次幂的 (1+ix) 因子而消失。原初态常数项也被 (1+x²)^J 消去，所以

$$
P(i)=2^{2J-1}(a_J+i b_J).
\tag{9}
$$

用全部 2J+1 个互异节点的 Lagrange 基

$$
L_k(x)=\prod_{\substack{0\le r\le2J\\r\ne k}}
       \frac{x-x_r}{x_k-x_r}
$$

准确插值。定义复有理权

$$
w_k=2^{1-2J}(1+x_k^2)^J L_k(i),\qquad 1\le k\le2J.
\tag{10}
$$

k=0 项仅因其准确差值为零才省略。由(7)—(10)，

$$
\boxed{\sum_{k=1}^{2J}w_k
        \{I_N(\alpha_k)-I_N(0)\}=a_J+i b_J.}
\tag{11}
$$

这是对每个 J 的完整恒等式。实权提取最高余弦系数并消去**所有**其他余弦和正弦；虚权提取最高正弦系数并消去其余项。它不是根据有限样本猜测相位函数的 Fourier 模型。

令

$$
L_r=\sum|\operatorname{Re}w_k|,\qquad
L_i=\sum|\operatorname{Im}w_k|,\qquad L_c=L_r+L_i.
\tag{12}
$$

Lr、Li 都严格正：否则(11)分别不能恢复单独的最高余弦/正弦基。Lc 是 sum|wk| 的准确有理上界。

## 5. 对原初态的明确全 E(3) 下界

记已认证同一完整活动矩的分量绝对值下界为

$$
a_*\le|\operatorname{Re}A_N|,\qquad
b_*\le|\operatorname{Im}A_N|,
$$

并允许另有独立证明的 m*≤|A_N|。未提供者取零；包含零的分量区间本身不得产生正下界。定义

$$
M_*=\max\{a_*/L_r,\ b_*/L_i,\ m_*/L_c\}.
\tag{13}
$$

(11)和三角不等式给

$$
\max_k|I_N(\alpha_k)-I_N(0)|
 \ge 2^{2-N}B_N M_*.
\tag{14}
$$

若同一个实际固定帽给准确 β_N=B_N/π>0，则 π>3 给完全有理的保守下界

$$
\Lambda_N=3\cdot2^{2-N}\beta_N M_*.
\tag{15}
$$

只要真实分量或模长下界之一为正，ΛN>0。若它们全为零，入口诚实返回未排零，不输出正距离。

再要求同一实际完整 C² 嵌入球面族已经付清全表面 |X|≤R、X·n≥σ>0、σ≤R，及 D≤Dbar。直接使用 R93 式(11)—(12)和原未改 Fraction 函数 euclidean_constant(N,R,σ)，其正向 π 全换为22/7所得常数记为 Kbar_N：

$$
\boxed{\delta_E\ge
 \min\{\sigma/3,\Lambda_N/\overline K_N\}>0,\qquad
 \frac{\delta_E}{D}\ge
 \frac1{\overline D}\min\{\sigma/3,\Lambda_N/\overline K_N\}.}
\tag{16}
$$

R93 已付任意平移、全部正交变换含反射、真实非凸内部体积差和中心张量。本条没有再做固定配准或有限姿态优化，也没有以材料点移动冒充整像 Hausdorff 距离。逐时共同刚体握持校正不改变全 E(3) 取商距离。

R67 的两柱长选择也无需 y 反射：|A_N(ell2)−A_N(ell1)|=|ell2−ell1||m_N|，故至少一个设计的 |A_N|≥|ell2−ell1||m_N|/2，可作为(13)的独立模长输入。**必须先选定并冻结那个柱长和其余完整 g，才进行同 g 精化**；本条没有更换现已选帽或柱。

这些通常非有理时间见证不自动属于某个均匀分段线性时间网格。前一第三阶中点/终点证书有其特有的保留性质，不能搬到本条。若要给某个时间插值本身同样的下界，须将这些时刻显式纳入其网格，或另付完整误差传递；本条只证明原完整连续时间族的定义量。

## 6. 真实来源与完整图覆盖仍须支付

已逐段读取的实际 own 活动入口 qr_fixed_activity_entry.py 只处理三阶。其 prefix 经同场 true reader/physical-H/完整 Fourier/mean/公共两jet/cut 源门，core 与完整尾投影/位置界最后再组合。它不能仅改字段名或 J 标签后成为高阶认证。

对于未来同一完整图，正确的复 N 阶散度密度是

$$
2z(x+iy)^N
 \{X_{\psi,x}X_{s,y}-X_{\psi,y}X_{s,x}\},
\tag{17}
$$

两反射因子已包括在2中。复核心面积矩为

$$
m_N=\frac1{N+2}\oint (x+iy)^N(xy_\psi-yx_\psi)\,d\psi.
\tag{18}
$$

若真正整尾/deep/平盘的投影单射、物理R恒等和同源高度/水平半径界已经支付，既有三阶投影估计直接给

$$
|A_{N,\mathrm{tail}}|
 \le \frac{4\pi Z\,r_*^{N+2}}{N+2}.
\tag{19}
$$

(17)—(19)仅是此处新阶数的精确数学责任，**尚未作为新场高阶积分执行**。旧 D2 密度中点/角积分的原理无需提高导数阶数，但系数和区间余项必须用新的完整多项式实际重算；旧三阶积分数字不能继承为高阶。

完整来源合同须覆盖上/下 prefix+cut、中心柱、上/下有限尾、上/下 deep collar、上/下旋转内环及上/下带帽 Cartesian 盘这11个图域，使用同一真实 primitive/mean、物理高度和公共两jet。固定帽从活动项排除，仅以自己的准确 BN加入(3)；遗漏、重计帽或混用另一场的尾界都不合法。

源码对应关系：

- qr_fixed_activity_entry.py 的原 prefix/tail/combine 是三阶实际来源门，未改；
- qr_cartesian_third_activity_moment.py 的 complete_field_evaluator/density/MomentVerifier 保全部真实位置及一jet，并以完整 D2 包围密度；未贴高阶标签；
- tail_third_activity_flux_bound.py 核完整投影、所有stage、同源deep/平盘及r=R后才取Z、r*，未改变；
- universal_threefold_marker.py 的 moment_coefficient(J) 已给完整 R67 全谐波 BN/π，无截断，也没有在这里重算或改帽；
- R93 高阶距离函数原源码 SHA 完全保持。

本条的新 helper 是明确的**条件代数 API**，不是完整场 reader。实际新 λ1/own 输入尚不存在；没有把旧 q=.06/λ=.002 的活动矩、几何或帽选择代入新 R87 场。

## 7. 实际执行与可复核记录

新增：

- scripts/resume_20261128/tail/complex_high_order_phase_bound.py：
  SHA-256 db01b9365af311b7e48f56b819a1eff5b23a80cb89bd80d380ea7ba97119c85c；
- scripts/resume_20261128/tail/check_complex_high_order_phase_bound.py：
  SHA-256 9e1d83710f68c92d38779e3473984742859e2d4cad9730887af53cecbeab1d3d。

真实 tool chunk95006c 返回0：2份源内存compile、4次help/describe/check子调用全部0；新检查为4个完整纯三角多项式情形，共31项。对 J=1,2,4 采用原 R87 声明的准确Ω=4/5，并对 J=2采用另一个纯有理Ω，核全部余弦与正弦基、含所有非零低频系数的完整形式多项式、两项l1界和输入门。没有运行旧 R93 余弦差分suite，也没有创建实际曲面或自由填入几何验收值。

墙钟0.5504321359985624秒，已join子进程核记峰11392KiB；这是该小检查的真实执行数，非未来数值场资源保证。完整case/节点/权重数组只留本会话外部执行目录，不入Git。

完整记录：

- /workspace/library-files/held10-execution-7c4e33ee17de-20261129/dn-work-20261129-a/complex-high-order-phase-source-check-20261129-a/execution.json，
  SHA-256 926511136834d43d1cf93ca821d218d8a97aceffbb068cb6461315374e76f4c1；
- 同目录 algebra.json，
  SHA-256 ec0197d087d3d433d665c4d24a6e9fdf38416d4e89ee75074aab92e88774c299；
- 同目录 command-1.json 至 command-4.json 记录真实命令、返回码和原输出。

只需复核新代数时可执行：

~~~bash
python -B scripts/resume_20261128/tail/complex_high_order_phase_bound.py --describe
python -B scripts/resume_20261128/tail/check_complex_high_order_phase_bound.py --out NEW_OWNED_SCRATCH/algebra.json
~~~

实际原31项已付，无需为登记再跑。全阶证明是(7)—(11)，不是把有限检查当成无限阶证明。尚欠新完整图真实活动矩/几何/同g精化，不宣称本课题完成。

