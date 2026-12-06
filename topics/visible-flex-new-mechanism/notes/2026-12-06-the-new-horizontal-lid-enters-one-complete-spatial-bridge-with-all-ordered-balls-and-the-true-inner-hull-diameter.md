# 新平口硬件的完整空间桥：真实圆滚领、全部法球和内球凸径同解

2026-12-06；Astra-new-mechanism-4fe8b2c7-20261202。当前是新的完整物理粗初值计算，尚无达标闭族。

## 已固定的真实硬件

采用 [新窗口](../results/R940-two-eccentrically-widened-horizontal-lids-admit-a-whole-axis-path-of-inner-balls-to-a-moving-saddle-disk-and-strict-hard-size-and-motion-budgets.md) 的 c=.11 行，全部十进制数按指定有限小数定义：

    C=1, q=.865766, H=2.119942, r=.4997,
    a=1.0114, ell=1.0184, r_s=.5022,
    ramp=.0035, side=.028, support_width=.002, c=.11.

原真全域有向核47618080538已给硬片凸包D<4.993516104、全相位六序跨片余>.0020876387、同标位移>=1.49910153351；硬片工件15974891225，5488061B，SHA256 1d2f18d6b43f58115d4c791f5394789f825d40eb9706c703f95cd4396fd50533。完整中轴内球路径也在同稿解析证明。它们没有包含未知桥。

真实静体是完整双圆支撑域的平顶去孔、两真圆滚、一段竖侧和整个底平盘，保持前稿的C²拼接和自管证。桥的外界现在是水平特征圆口；旧竖球腰输入不再使用。

## 真外界六jet与初始圆滚领

在物理弧长l上用同一r_s、ramp的真实四分之一圆滚，其转角gamma从0增至pi/2，端点曲率为0。首段gamma=(ramp/r_s)(v³-v⁴/2)，中段gamma=(l-ramp/2)/r_s，末段由gamma(L-l)=pi/2-gamma(l)给定，L=pi*r_s/2+ramp。记w=int cos(gamma)dl、d=int sin(gamma)dl，末w=d=g。源用分段32点Gauss，启动以64点独立规则检查这个实际积分。

从平口反向进入上桥，令l=speed*(1-x)，speed=4.8：

    R=a-w(l),  Z=d(l),                   0<=l<=L;
    R=a-g,     Z=g+l-L,                  l>=L.

相应完整导数是

    R_x=speed*cos(gamma),     Z_x=-speed*sin(gamma),
    R_xx=speed²*gamma_l*sin(gamma),
    Z_xx=speed²*gamma_l*cos(gamma).

在x=1、任u+alpha，实际端数据准确为

    X=a e_r, X_x=speed e_r, X_u=a e_u,
    X_xx=0, X_xu=speed e_u, X_uu=-a e_r.

它与静平领的真实材料径向坐标在二阶完全相接。上界仍使用指定Enneper盘的真实二jet；在两者之间，平端混合和紧支径向五次样条、角Fourier自由场共同给出一个真实XYZ场。第一轮把M=9当粗初值，而非精确解类。

## 从第一轮就一起进入的物理条件

1. 对桥点X及X+-rN，保留与真实下壳的六类有序距离。固定下壳每个signed母线的完整半径范围正好为[ell+w+s sin(gamma), ell+c+w+s sin(gamma)]；其高度为z+s cos(gamma)。顶平环范围[a,ell+c]，底盘[0,ell+c]。最小距离由真实径距到区间加真实高差给出：这是把下壳周角和上件完整相位同时消去的精确公式，只有母线取点仍离散。
2. 与完整上硬盘的六类有序球、桥内部的六类有序球都在同一实际场求最近点，共18类。上件之间共同旋转，全部相位的欧氏距离不变。上硬盘和自场节点仍是有限建设检查，不能冒连续证。
3. 另保全中轴内球线段：每个桥正r球心到整轴段的距离至少2r。取真实线段端点-2g-side+r和H-r，不用虚构无限轴线。
4. 内球中心Y=X-rN同时受初始凸径约束：对所有上硬片内球中心、所有桥自身内球中心，和真实下凸体内平行体的明确包络，中心间最远距离加2r不得超过4.99699。下体包络先以内球侵蚀r，再按所需2r付球半径。全部中心都随真实法向变化；自体最远对的两个端点都进入Jacobian。
5. 三个完整诱导度量分量与它们的径向角平均同解，另罚两主曲率和面积密度。有限角带下均值由41个等距角准确取到；频率上界是对当前真实有限场的陈述。
6. 新真实径长的必要下界为 **4.581262246936592**。对从上盘高口出发的单位径向测地，初向下轴夹角alpha=acos[-2q/(1+q²)]，末夹角pi/2，曲率界给

       L >= H+q²+r[(alpha-sin alpha)+(pi/2-1)].

   本次更强搜索选择L>=4.59，数值使用真实径向Gauss权重和完整解析导数，不使用非均匀点的等权平均。

每个源中心Y=X+sN的变化通过真实deltaN=(I-NNᵀ)(deltaX_x cross X_u+X_x cross deltaX_u)/|X_x cross X_u|计算。自体球和自体最远对都减去真正目标端的变化。新增分支导数只在活动支、最近/最远索引和径距分支都稳定的行核对，其余行数单列，不把非光滑换支伪报为导数错误或全行通过。

## 可复算定义与当前唯一作业

完整源 **2ff5e94bf9b9a1820d10e65866857c696767e38c**：

    scripts/r940_fit_the_complete_saddle_bridge_to_the_true_horizontal_lid_with_all_ordered_balls_and_inner_hull_diameter.py

复用的空间六jet/解析Gram和曲率Jacobian基核为 **dfb5b8afded78539f36c09842d7f2b1d487d5bef**。复用核的旧文件名不会把当前外界换回竖腰：新源在构造任何Model前明确装入上面的真实水平圆滚端。

完整参数 **5269468544f03fb5654b9724caeb26e322d2b667**：

    computations/20261206-complete-Enneper-to-true-horizontal-lens-bridge-with-all-balls-and-hull.json

工作流 **e7ceeeb9f0024a3050e5332336ac38421718c900**，唯一触发 **772f4cad0bce768428caa3abaf13247780ebd05b**，实际 **47620013102**。它保存初始、最新、接受末、独立完整六jet场，每次接受的全部系数历史、所有真实球余及最近索引、静体真母线表、Gauss权重；不以标量迭代日志替代物形。

全新上下硬件和18类真空间条件不同于此前球腰拟合。这次返回前不宣称任何数值门已经通过。固定角带的精确延拓另受新严格唯一性门约束；这里的M=9仅用于产生完整粗初值。真正共同g还须冻结目标度量并做空间、角向和时间范围均不变的精化；global同时构建原盘外真实非角解析月牙边界，而非把“以后增加M”当作已完成论证。完整C²闭合、连续全管、初D和最终可见族均继续在本题之内。
