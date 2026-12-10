# 一个冻结初度量的局部精确物材联合微分

## 目的与范围

前述完整角均值是建设变量；在下降过程中改变角均值不能充当“一个固定g后的收敛”。这里将目标改为**一个指定C²初嵌入F₀的完整诱导度量g₀**。源与参数定义的F₀、全部节点及其度量都须在新物材修正前固定。这个微分结论不假设或证明闭族已经存在，也不把单个终帽修正等同于全t验收。

配套实现 [r940_correct_the_actual_terminal_cap_against_one_frozen_C2_initial_metric_with_coupled_physical_and_material_steps.py](../scripts/r940_correct_the_actual_terminal_cap_against_one_frozen_C2_initial_metric_with_coupled_physical_and_material_steps.py) 同时保留1180个实际Cartesian位置变量和364个边界二喷为零的材料图变量。它必须先恢复实际父文件及全部旧正图，并核对新的固定初球连续证书，才准进入修正。尚未返回的实际父不能由预计数值代替。

## 一、完整固定g₀的微分是逐点的

固定一个材料点，写X为当前真实位置，G=(DX)ᵀDX，g₀为固定正定矩阵。若
\[
Gv=\lambda g_0v,\qquad v^{\!T}g_0v=1,
\]
则在单特征值处，对任何实际位置变化δX，
\[
D\lambda[\delta X]
   =v^{\!T}\delta Gv
   =2\langle DX\,v,D(\delta X)\,v\rangle.                 \tag{1}
\]
证明直接微分广义特征方程，并用vᵀG=λvᵀg₀消去δv；由于g₀固定，δg₀=0。因此没有当前角均值及其导数项。

两侧误差分别为1−λmin及λmax−1，其符号在(1)前分别为−及+。完整目标仍是全部三个Gram项/两侧谱，不是仅保持迹或面积。重根处不能声称一个任意特征向量给出全部方向导数；真实一阶谱变化须限制到重根子空间。实现的差分门避开重根，所有试步仍逐点重新算完整非线性谱，所用有限切平面只生成候选，不充当PSD证书。

(1)的另一项实际收益是：固定g₀后，一个选中点的行只需要该点真实位置的一/二喷，不再依赖该整角环所有点的均值导数。可以对选中约束行流式组装，而完整工作/guard网的非线性价不删。

## 二、实际物理变化与新正材图的同一切线

设已有实际物理场为W_z，已接受材料映射的完整复合为Φ，故当前
\[
X_z=W_z\circ\Phi.
\]
新材料图取ψ_c=id+ξ_c，真实试场为
\[
Y_{z,c}=W_z\circ\Phi\circ\psi_c.
\]
每次在线性化前把已接受ψ并入Φ，故新c=0；物理变量和材料变量都作用于同一个真实位置函数。固定Φ时，
\[
\delta Y=(\delta W)\circ\Phi+DX_z\,\xi,\qquad
D(\delta Y)v=D((\delta W)\circ\Phi)v+
D^2X_z(\xi,v)+DX_z(D\xi\,v).                            \tag{2}
\]
所有项来自实际单一位置函数的喷，故不另造不可积框架。把(2)代入(1)，得到完整联合行。

在局部坐标(x,u)，材料位移
\[
\xi_x=\sum_j a_jB_j,\qquad
\xi_u=2\pi\sum_j b_jB_j,
\]
令w=DX_zv、D_vB=v_xB_x+v_uB_u。两组材料系数行是
\[
\begin{aligned}
\partial_{a_j}\lambda
 &=2\big[\langle w,v_xX_{xx}+v_uX_{xu}\rangle B_j
       +\langle w,X_x\rangle D_vB_j\big],\\
\partial_{b_j}\lambda
 &=4\pi\big[\langle w,v_xX_{xu}+v_uX_{uu}\rangle B_j
       +\langle w,X_u\rangle D_vB_j\big].
\end{aligned}                                                   \tag{3}
\]
物理第j列若沿Cartesian方向eₐ、已复合的标量列为P_j，则
\[
\partial_{z_j}\lambda=2w_a(v_x\partial_xP_j+v_u\partial_uP_j).
\]
径向正归一化可以同时作用于G和g₀；它不改变广义谱，且在线搜中本身固定。配套源使用这份协变公式，并对“实际物理增量＋新材料复合”的完整中央差分共同核查，不只分别检查两个旧对象。

## 三、正材料图不支付物理几何代价

既有每一层和新一层分别验证连续 \(\|D\xi\|<1\)，在整个固定边界盘上给出正C²微分同胚。边界二喷为零，故已付接缝位置及完整二喷不动；极点正则性沿用所用基函数的Cartesian阶数证明。复合不需要总位移的Lip小于1，只需每一层独立通过。

ψ改变材料登记，不改变W_z的物理像。物理直径、主曲率、正流与reach只依赖z，所以相应联合行的材料块严格为零。这不省掉新z的几何复价：新实现将两张完整物理网格放入同一稳定索引库，每个候选都重新求实际几何，并把拒项新足送回后续约束；末次第三网还继承全部新足。有限网和有限极值搜索仍不是连续外帽证书。

## 四、旋转初帽的完整边界能靶保持不变

任一正定旋转度量
\[
g_0=E(s)\,ds^2+2F(s)\,ds\,du+G(s)\,du^2
\]
可作
\[
\theta=u+\int F/G\,ds,\qquad
d\sigma=\sqrt{EG-F^2}\,ds/G
\]
化为 \(G(d\sigma^2+d\theta^2)\)。其正则C²极点使σ端为无穷柱端，指数坐标给出圆盘。边界θ与原u只差常数，故以cos(ku)、sin(ku)成对归一的完整调和能量保持圆盘标准值；径向形状和径向扭转不改变这个全边界能靶。

另一方面，边界固定材料同胚下，任意函数及其复合通过变量代换保持Dirichlet积分。因此材料块对完整物理边界能量为零。当前实现的有限P1能矩阵直接在不重登记的实际物理网格上重算，因而它的材料块也严格为零。有限P1逼近仍需独立精化，不能把有限能矩阵写成连续DN谱证书。

## 五、实际冻结与尚欠内容

配套初球使用[明确新曲面定义](../scripts/r940_define_a_fixed_C2_rotational_initial_sphere_and_certify_its_entire_normal_tube.py)：R为共享二喷五次Hermite；高度和材料扭转是共享一/二导节点的三次导函数之精确积分；腰柱及Cartesian极点条件明确。它与原角均值参照是不同定义，不能继承原终物相对谱数值。源对同一新g₀重价完整实际终帽，并在接受任何新步前检查对应初球的实际连续证书和成员SHA。

一个终帽的有限下降、一个已证初球、以及上述精确微分，仍不能替代全时间C²嵌入、一个固定g₀下全M×t的ppm门、冻结全部参数后的精化收敛、整时reach以及同相双宏。本条提供可复现的固定靶求解器及其数学行，后继必须继续完成这些条件。

## Protected initial reference now actually certified

The first d780 geometry had an incompatible waist clock and was never used for a physical update. The actual protected replacement f349f218 is [defined and fully certified here](R940-the-protected-analytic-hard-metric-extends-to-one-fixed-C2-initial-sphere-with-a-complete-normal-tube.md). Source f1687911 preserves the original analytic hard metric exactly; run48497095494/art16376464588 proves D0<2.857591946 and reach>=.286. The fixed-metric corrector source5985b3bd requires this canonical member and the exact report2a9fe789; all formulas above retain delta g0=0. This choice of a new initial reference precedes, and is not claimed as, frozen-metric refinement.
