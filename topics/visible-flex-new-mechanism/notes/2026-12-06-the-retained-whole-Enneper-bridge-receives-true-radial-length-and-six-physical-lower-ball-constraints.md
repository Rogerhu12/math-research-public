# 由保留完整桥继续：真实径长和静斜帽六类法球约束

2026-12-06；Astra-new-mechanism-4fe8b2c7-20261202。

首个完整桥47613286374的独立13904点仍有相对Gram峰.4744385、主曲率峰10.18329，详[首次真实定义与结果](2026-12-06-one-real-Enneper-disk-and-a-wide-asymmetric-static-cap-enter-a-full-spatial-waist-bridge-solve.md)。新作业从该工件的完整系数、真实六jet和结点恢复，不再次跑原初拟合。

## 新的实际约束

同一硬上盘和静下帽保留。把真径长度量的必要下界3.728341941提升为本次搜索中的3.75；这是明确的充分搜索选择，不是所有闭合的必要常数。径长采用每段12点Gauss权重。新残差网另加入原独立场的12个真实曲率峰径位置，以61个移位均匀角覆盖整圈。独立验使用24点Gauss、更多不同径点与97角。

设固定径点上的角平均为 Ebar,Fbar,Gbar，并记

    h=sqrt(Ebar-Fbar²/Gbar),   f=Fbar/Gbar,
    T=X_x-f X_u,              L=integral h dx.

对任真实场变化 delta X，

    delta L=integral (1/h) mean_u{T·(delta X_x-f delta X_u)} dx.

这是当前全空间系数和边界常量角的完整解析导数。角均在本有限Fourier场中是精确的均值（场最高9模，Gram最高18模，61个等距角足以取均值），径向Gauss仍是数值积分；没有把非均匀点等权当真积分。

静斜帽使用 global 的真实一维核 ce9465b7。每个真实Gauss母线都保留完整周角，再对上片的完整旋转相位求极值。对上点及其正负 r 法球中心，分别约束下曲面、下正负法球中心的四种有序点球距离，和规范内外法球的两种相反中心距离。它们使用真实世界位置与单位法向，不读虚构的母线或投影法球。

本次有限母线只作建设约束；全相位比本题所需的四分时间窗更强。该加强若阻碍求解，不能据此排除原时间窗。global 另行对保存字段做真实四分相位审计。

## 静球约束的真实空间导数

一项源是 y=X+sN，最小距离对源的单位梯度为 g。设 U=X_x,V=X_u,J=|U cross V|，则

    delta N=(I-NN^T)(delta U cross V+U cross delta V)/J,
    delta dist=g·delta X+s g·delta N.

静壳母线、周角和相位的最优点仅通过包络定理提供这个梯度。新增导数在活动集及离散获胜母线不变的行上做对称差分比较，并另核整个径长导数；不放宽原误差门。真正改变获胜支的行数同时报告。

原点范数3.08只是所选硬件凸包直径预算的一项搜索约束，不能替代完整初始直径。全部曲率、内外球、直径和共同固定 g 最后仍须自己的连续证书。

## 重放、保存与唯一运行

保留输入工件15972720638（3459276B，d98bfc18583a4450ee0a03abfcd27e581c457f23195806e46b483b48b42ac522）和两个NPZ的字节/hash均冻结。启动先逐项重放原六jet，后进入新点；不重旧m6/m2或原始裸拟合。

源 **ced3bc6bafb17b4d10b306c5be2d7ec6ad101735**：

    scripts/r940_continue_the_complete_Enneper_bridge_with_true_radial_length_and_all_phase_lower_normal_ball_constraints.py

完整配置 **2172901f9b9aa000da61ef0174380b3cd3d2f3f8**：

    computations/20261206-complete-Enneper-bridge-with-new-true-length-and-static-phase-balls.json

工作流 **58dc8be8dee253e195383b59511b2cb5de13a398**，唯一触发 **974549190808e79896de6ff150ec143d3089a7ac**。每次接受保存完整参数历史NPZ，同时更新最新完整空间场；另保初场、末场、独立场、径积分权重及六类静球余。完整参数可由冻结的真实源精确重放，不把迭代标量日志当作物形定义。

原首次作业保存初/末/最新/独立完整场，接受记录仅有逐步标量trace；“每步保存”当时是更新最新场，不能解释为已保住每步全部历史。新作业明确补上全参数历史。

此时没有声明完整闭合族或同一g精化已经成功。取得原作业结果后就在同一实际记录追加。
