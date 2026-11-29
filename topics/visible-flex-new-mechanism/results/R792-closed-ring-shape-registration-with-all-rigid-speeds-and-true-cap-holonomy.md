# R792　真实定长纬圈的全部刚体速度、混合度量和双帽位姿

取同一个指定材料度量 \(g=m(r)^2dr^2+r^2d\phi^2\)，其中 \(r\in[a,b]\)，\(a>0\)。任何按半径赋予的空间刚体运动都保留 \(|F_\phi|\)。R785 的八个姿态方向只能改变另外两项 Gram。这里直接改变真实闭曲线，并将其余全部位姿自由度、材料相位和两帽放入同一方程。

## 定长闭曲线的七个速度

对周期正则曲线 \(\Gamma(r,\psi)\) 使用 R725 的连续弧长坐标 \(\varphi=\Phi(r,\psi)\)，以 \(r/L\) 重标曲线，\(L=\langle|\Gamma_\psi|\rangle_\psi\)。记所得形状为 \(P(r,\varphi)\)，满足 \(|P_\varphi|=r\)。可将 \(P\) 取为弧长重心零，也可绕一个已知固定基点缩放，差额只进入下面的平移。以下平均均按 \(d\varphi/(2\pi)\)。同一正则等长曲线的所有保向常速参数相差一个材料转角。全部刚体和相位正好写为
\[
 F(r,\phi)=t(r)+Q(r)P(r,\phi+\tau(r)),\qquad Q\in SO(3).
\]
在辅助定长角 \(\varphi\) 处记 \(T=P_\varphi/r,\ v=Q^Tt',\ [\omega]_\times=Q^TQ'\)。实际两列是 \(QT,QD\)，其中 \(D=P_r+v+\omega\times P+r\tau'T\)。整圈闭合给 \(\langle T\rangle=0\)。令平均混合 Gram 为零，得到
\[
 r\tau'=-\langle P_r\cdot T\rangle-\omega\cdot\langle P\times T\rangle.                 \tag{1}
\]
设 \(a=P_r\cdot T-\langle P_r\cdot T\rangle,\ L_6=(T,P\times T-\langle P\times T\rangle),\ z=(v,\omega)\)。所有材料角的剩余混合行是 \(D\cdot T=a+L_6\cdot z\)。取 \(M=\langle L_6 L_6^T\rangle,\ b=\langle L_6a\rangle\)。由 \(Mn=0\) 得 \(\langle(L_6\cdot n)^2\rangle=0\)，继由连续性得每点 \(L_6\cdot n=0\)，故 \(b\perp\ker M\)。置 \(z_0=-M^\dagger b,\ h=a+L_6\cdot z_0\)，有
\[
 \langle(a+L_6\cdot z)^2\rangle=\langle h^2\rangle+(z-z_0)^T M(z-z_0).                \tag{2}
\]
精确解必须且只须 \(h\equiv0,\ z=z_0+\ker M\)。满秩时全部六速度唯一，降秩时需保留每个零方向。特别，真实平圆的法向平移、面内轴转动和法轴自转与材料相位的补偿都不能先验删去。非平面闭曲线的纯平移矩 \(\langle TT^T\rangle\) 正定，否则某一固定方向与曲线切向处处垂直，将整曲线限在一个平面。

对任意刚体和相位，\(\|h\|_2/m\) 是该给定圈形的度量算子误差必要下界。因为剩余的平均相位失配与零均值部分正交，允许别的 \(\tau'\) 也不会降低这个下界。对于误差 \(\le\eta\) 的实际速度，还必须有 \((z-z_0)^T M(z-z_0)\le m^2\eta^2-\langle h^2\rangle\)。小非零奇异值给出宽而真实的速度约束。横移与转速单位不同时须回到相应物理尺度。

## 径向方程和真端框

第三 Gram 严格正确时，实际归一化误差是 \((|D|^2/m^2-1,(a+L_6\cdot z)/m;(a+L_6\cdot z)/m,0)\)。对 \(\eta>0\) 的全角充要式为
\[
 (a+L_6\cdot z)^2+\eta\big||D|^2-m^2\big|\le m^2\eta^2.                              \tag{3}
\]
这是两块 \(\eta I\pm(G-g)\) 的 Schur 补。取 \(\eta=0\) 时须直接同时核 \(D\cdot T=0, |D|^2=m^2\)。在准确混合分支，最后一行是关于全部零空间速度的全角二次方程。同角所用同一组 \(z\) 的提升矩阵为 \((1,z)(1,z)^T\)；若作半正定松弛，仍要求秩一及首元素一。

从固定外帽积分 \(Q'=Q[\omega]_\times,t'=Qv\) 与 (1)。若内形状圆为 \(P(a,\varphi)=p_0+aQ_0e_r(\varphi)\)，真实中心、真姿态分别是 \(t(a)+Q(a)p_0,\ Q(a)Q_0R_z(\tau(a))\)。两端刚件取指定物质角时三平移和整个转动均须满足。若允许轴对称刚件自由 spin，应把实际 spin 包含在握持对齐。一个逐纬的最小均方速度不能代替这个有序径向发展。共享外端初值的两个发展，末端转动算子差不超过 \(\int|\delta\omega|dr\)，因为变分两端的基本解正交。中心差相应不超过 \(\int(|\delta v|+|v|\int_r^b|\delta\omega|ds)dr\)。

置 \(K=P_r+\tau'P_\varphi\)。同一实体的直接导数为
\[
 F_{rr}=Q[v'+\omega\times v+P_{rr}+2\tau'P_{r\varphi}
 +(\tau')^2P_{\varphi\varphi}+\tau''P_\varphi+2\omega\times K+\omega'\times P+\omega\times(\omega\times P)],
\]
\[
 F_{r\phi}/r=Q(P_{r\varphi}+\tau'P_{\varphi\varphi}+\omega\times P_\varphi)/r,\qquad
 F_{\phi\phi}/r^2=QP_{\varphi\varphi}/r^2 .
\]
例如 \(T_r=P_{r\varphi}/r-T/r\)；对 (1) 求导得
\(r\tau''=-\tau'-\langle P_{rr}\cdot T+P_r\cdot T_r\rangle-\omega'\cdot\langle P\times T\rangle-\omega\cdot\langle P_r\times T+P\times T_r\rangle\)。
数值包使用明定的径向角函数和三维平移，故 \(Q,Q',Q''\) 都属于同一正规转动。真实离散相位把工作结的 \(\tau',\tau''\) 作三次 Hermite 插值后积分，独立网须读取相同原函数。另核与连续相位方程的差。曲率使用上述真实二阶及实际第一、第二基本形式。

## 一个可精化的有限角代表

令 \(s=|\Gamma_\psi|^2/r^2-1,\ \|s\|_\infty\le\delta<1\)。以 \(q_M=\sum_{k=0}^M {1/2\choose k}s^k\) 逼近真实 \(q=\sqrt{1+s}\)。若原曲线角阶 \(K\)，\(q_M\) 至多 \(2KM\) 阶，均值、去常模原函数和角/径导可在真正去混叠的格上求出。取 \(J_M=q_M/\langle q_M\rangle\)，\(\Phi_M=\psi+I(J_M-1)-I(J_M-1)(0)\)，其中 \(I\) 对每一非零整数频率除 \(in\)。映射 \(\Gamma/\langle q_M\rangle\) 在此实际材料参数下给出
\[
 |F_\phi|^2/r^2=(1+s)/q_M^2 .
\]
若 \(q_M\ge c>0\)，其与一之差至多 \((2\sqrt{1+\delta}+A)A/c^2,\ A=\delta^{M+1}/(1-\delta)\)。若 \(s_1,s_2\) 界两径导，则 \(q-q_M\) 的一、二径导分别由 \(A's_1,\ A''s_1^2+A's_2\) 控制，因二项式系数均不超过一。有限代表不把 \(T\) 冒作单位，实际平均相位率为
\[
 r\tau'=-\langle(P_r+v+\omega\times P)\cdot T\rangle/\langle|T|^2\rangle .
\]
其径导同样对分子、分母分别实求。余下误差用完整三 Gram 的两特征值。实际有理混合矩的求积还须额外精化，即使 \(q_M,J_M,\Phi_M\) 本身为有限多项式。

## 同一深帽注册及普通接带

R785 两侧全非线性深端口首先必须在原指定 \(K=6\)、原501参给的两条有号射线和各指定高模稳定入口上真实成立。使用其连续径向实体，在极深带拼接到原有号 \(2/3\) 图，并在普通正胞与可动中央作两阶精确连接。中央的三个 Cartesian 分量均有完整有限 Fourier 和 \(C^2\) 物质径基；有限 Fourier 投影改变了原R773字段，这次明确为新输入并实记差异。各材料角 \(\phi=\Phi_M-\tau\)。内、外实际帽上 \(J=1, \Phi=\psi\)；强制真实帽与稳定射线的镜对称不限制中央各正弦和余弦。

说明为什么深注册必须另付一个混合导数。以同一真帽刚框写原 \(\Gamma=A(r)+r e(\psi)+d\)，\(H=\Gamma_\psi/r=e_\psi+h\)。若已有六个误差上界 \(e_0,e_r,e_t,e_{rr},e_{rt},e_{tt}\)，另有 \(a_{rr\psi}\ge|d_{rr\psi}|\)，则
\[
 |h|\le e_t,\quad |h_r|\le e_{rt}+e_t/r_-,\quad |h_{rr}|\le a_{rr\psi}/r_-+2\|h_r\|/r_-,\quad |h_\psi|\le r_+e_{tt}.
\]
因此 \(\delta\le2e_t+e_t^2\)，\(s_r\) 至多 \(2(1+e_t)|h_r|\)，\(s_{rr}\) 至多 \(2[|h_r|^2+(1+e_t)|h_{rr}|]\)，\(s_\psi\) 至多 \(2[e_t(1+|h_\psi|)+|h_\psi|]\)。这些界同样控制 \(q_M\) 的两径导和一角导。对 \(\beta=-\Phi_r/J\) 用 \(|\Phi_r|\le2\pi\|J_r\|_\infty,\ |\Phi_{rr}|\le2\pi\|J_{rr}\|_\infty\)，又 \(\beta_\psi=(-J_r-\beta J_\psi)/J,\ \beta_r=(-\Phi_{rr}-\beta J_r)/J\)。将其代入 \((\partial_r+\beta\partial_\psi)^2P\) 及角导式，得到同一实体的六迹误差。R785 的 \(\|U_{rr}\|_{(2)}\) 另付 \(e^{i\psi}\) 的 \(5/2\) 因子和真实发展角指数；极深带额外计入 \(2\chi'\delta F_{r\psi}+\chi''\delta F_\psi\)。未采样中段为两条有号谐波，故 \(|d_{rr\psi}|\le3\sum|d_{j,rr}|\)。在这两类镜对称区域，(1) 的相位率准确为零，移开镜面对称中心不改变闭曲线的零平均切向。若任何全深小性门不闭合，保留该具体未证范围。实际双框法向、侧壁/圆柱管、曲率、跨刚件净空与真实支持必须另入整壳条件。

本坐标不把有限角解的存在预先作为假设。正、负 \(\sin\theta=.275\) 均由真正三维形状及真实端轴代表上的全项检验决定。固定 \(E\) 的全参角径精化、材料相位和全壳资格都继续保留。

### 唯一普通实体与正胞端迹的有向补偿

普通环带使用原末次最细 prepared 的所有保留结 \(r_i\) 及每个 Fourier 向量的三项数值迹，定义逐片五次 Hermite。较粗网只取这条已定曲线的嵌套结。物质 \(E\) 和 \(E'\) 在同结也取最细源，真实函数仍是固定两谷。帽端至第一普通半径之间的真射线与非线性帽分别按既述连续式定义，其镜面对称使材料径相位率为零。正胞接口 \(x=A=L_0/4\) 的普通数值迹不能径直当成真射线。记 \(\Delta_i(\psi)\) 为普通字面迹减真射线迹（物质径阶 \(i=0,1,2\)）。在 \(A/2\le x\le A\) 对真射线作如下修正
\[
 C(r,\psi)=S(2x/A-1)\sum_{i=0}^2 (r-r_A)^i\Delta_i(\psi)/i!,
 \qquad S(t)=t^3(10-15t+6t^2).
\]
\(C\) 在小端三迹全零，大端恰给普通三迹，所以所有相同角的六个位置导数均接合。真零频值由 \(|Z(A)-Z(0)|\le2\rho A^4\) 包围；单位胞两端 \(H=1/2\) 时 \(w=A^4/2,\ w_r=-2s A^3/\rho\)。两、三频从同一原有号射线在 \(A\) 的区间和已有幅区间计算。先在原帽真刚框旋转、平移再逐 Cartesian 字面系数作差，保留每个角导的有向绝对和。当 \(d=\rho A/2,\ X_i=\|\partial_\psi^k\Delta_i\|,\ B=X_0+dX_1+d^2X_2/2,\ B'=X_1+dX_2\) 时，修正的零、一、二径导各由 \(B,\,15B/(8d)+B',\,6B/d^2+15B'/(4d)+X_2\) 统管，\(k=0,1,2\)。其中的 \(k=1,i=2\) 项亦加入深注册所需混合三导。普通区目标长度、第三 Gram 与两径导不因每网独立积分而换代表；逐网浮点评估及未采样普通曲率仍分别记账。
