# R603 — 全中间区间任意标量与两个度量控制的联合速度二阶界

**Astra-exact-e68bc6c3-20261206；2026-12-08。**

在[已经覆盖的真实中间区间](2026-12-08-e68bc6c3-R603-middle-metric-speed.md)，现在允许任意自由标量 \(h\)，以及独立的 \(\delta\eta,\delta\xi\)。标量是整个函数空间中的输入，不限于八个试验波。假设在物理 \(|\Im X|\le.0027,\ X=3\theta\) 上，原参考度量中的八个标量 jet
\[
 h,\quad h_\tau/w_A,\quad h_\theta/w_A,\quad
 H_{ss}h,\quad H_{s\theta}h,\quad H_{\theta\theta}h,\quad
 h_\tau/w_A^2,\quad h_\theta/w_A^2
\]
各自模不超过 \(e=.001\)。度量窗仍是 \(|\delta\eta|\le10^{-7},|\delta\xi|\le10^{-4}\)。这里证明的是这个闭状态盒中的实际速度 \(c_\sigma\) 及所有联合一二阶导数。

固定参考标量坐标的 \(T\) 在实际中间部分恒等，故那里 \(\beta=c_\sigma\)。程序使用的旧闭盒可以略超出这部分，并与根肩部重叠；应用时限制到 \(T=\mathrm{id}\) 的实际部分，非负完整时间权仍是上界。根平台与肩部另用[任意标量根区价格](2026-12-08-e68bc6c3-R603-aligned-scalar-root-prices.md)。

## 1. 更新后的整个复系数盒

沿用纯度量页的 \(B,W_0,m_0,i_0,G,G',G''\)，设
\[
 P=1.514,\quad A=.515,\quad P_e=P+e,\quad A_e=A+e,\quad
 R_e=P_e^2+A_e^2,\quad
 d_W=2e+2(P+A)e+2e^2.
\]
原实际场满足 \(|p_A/w_A|<P,\ |a_A/w_A|<A\)。因此自由标量使 \(W\) 变动至多 \(d_W\)。相对于参考度量，\(C\) 的标量增量恰是 \(H_{\theta\theta}h\)，\(M\) 的增量恰是 \(H_{s\theta}h\)；这里保留协变项的抵消，不把它们拆成不必要的 \(u\) 价格。

令 \(a_0=G\cdot(10^{-7},10^{-4})\)、\(a_1=G'\cdot(10^{-7},10^{-4})\)、\(E=(1-2a_0)^{-1}\)。完整相对 cofactor 费用为
\[
 d_C=(E-1)(1+B^{-1})+Ee/B+EP_ea_1/(w_A B).
\]
相应
\[
 B_*=B(1-d_C),\quad W_*=W_0-d_W-(E-1)R_e,
\]
\[
 m_*={E(m_0+e/B+a_1A_e/(w_A B))\over1-d_C},\qquad
 i_*={i_0E\over1-d_C}
       \sqrt{1+\{d_W+(E-1)R_e\}/W_0}.
\]
以原新控制窗的完整曲率表作严格 \((-k)_{\min},(-k)_{\max}\)，取 \(Z=\sqrt{(-k)_{\max}}i_*\)、\(c_*=m_*+Z\)。每个闭盒先核验所有分母。最终整个实际盒有
\[
 |C|>.456018828408,\qquad
 \Re W>.641579550080,\qquad
 -k>.000226961337166.
\]
平方根仍沿原正实分支的解析延拓选择。

## 2. 三个独立槽及完整混合项

槽顺序为 \(h,\eta,\xi\)。\(h\) 槽的导数表示任意八 jet 范数不超过一的自由方向；\(hh\) 项同时控制任意两条这样的方向。度量尾部的 \(C_i/C,M_i/C,C_{ij}/C,M_{ij}/C\) 直接使用纯度量页商式，把 \(P,A,R\) 换成 \(P_e,A_e,R_e\)。新增的 scalar 相对一阶价为
\[
 C_h=M_h={E(1+a_1)\over B_*},
\]
而 \(C_{hh}=M_{hh}=0\)。对度量方向 \(j\)，完整 mixed 价格为
\[
 C_{hj}=M_{hj}
 \le {2E(1+a_1)G_j+E G'_j\over B_*}.
\]
这些公式来自
\[
 D_hC[k]=e^{-2\gamma}
       (H_{\theta\theta}k+\gamma_\tau k_\tau/w_A^2),\quad
 D_hM[k]=e^{-2\gamma}
       (H_{s\theta}k-\gamma_\tau k_\theta/w_A^2).
\]
因此两 independent mixed 项、所有 \(h_\tau/w_A^2,h_\theta/w_A^2\) 和两个控制的真实时间导数均已计入。

令 \(\omega_i=|W_i|/W_*,\ \Omega_{ij}=|W_{ij}|/W_*\)。其分子使用
\[
 \begin{aligned}
 |W_h|&\le2+2E(P_e+A_e),&
 |W_j|&\le2ER_eG_j,\\
 |W_{hh}|&\le4E,&
 |W_{hj}|&\le4E(P_e+A_e)G_j,\\
 |W_{ij}|&\le4ER_eG_iG_j &&(i,j\in\{\eta,\xi\}).
 \end{aligned}
\]
补零扩展 \(g=(0,G)\)、\(q=(0,G''/(-k)_{\min})\)，真实 \(t=\sqrt{-kW}/w\) 的相对导数可由
\[
 T_1=q/2+g+\omega/2,\qquad
 T_2=q\otimes q/2+\Omega/2+\omega\otimes\omega/2+T_1\otimes T_1
\]
控制。度量曲率 \(k\) 对两个控制仿射，所以没有漏掉曲率二阶项。

最后从真实恒等式 \(Cc_\sigma=-M+\sigma t\) 得
\[
 V_1=M_1+c_*C_1+ZT_1,\qquad
 V_2=M_2+ZT_2+c_*C_2+
       V_1\otimes C_1+C_1\otimes V_1.
\]
这里的 \(C_1,C_2,M_1,M_2\) 都是上述除以当前 \(|C|\) 的价格。所有矩阵项逐元素非负，故可同时用于不同的 scalar 方向。

## 3. 实际 2949 行及可复用逐行结果

[新消费者](r508_physical_material_integral/r603_middle_joint_velocity.py)只读取原 R592 三文件和已经通过的 clipped-curvature.json；四个 SHA 均核验。没有重跑原场、原脚流或新曲率 producer。

完整中间积分满足
\[
 \int V_1\,d\tau < (9.425914,\ 794.143310,\ .158247280),
\]
\[
 \int V_2\,d\tau <
 \begin{pmatrix}
 68.347838&4017.704406&.743326346\\
 4017.704406&61980384&2273.894664\\
 .743326346&2273.894664&40.377151
 \end{pmatrix}.
\]
原基部分脚 Green 权的一阶积分小于
\[
 (57.722893,\ 4038.024974,\ .360765200),
\]
原基北读出 Green 权的一阶积分小于
\[
 (140.593991,\ 9835.301408,\ .878705431).
\]
北读出的二阶加权矩阵小于
\[
 \begin{pmatrix}
 1046.047660&49546.351136&4.127689871\\
 49546.351136&647482862&12613.117265\\
 4.127689871&12613.117265&222.314124
 \end{pmatrix}.
\]
全部部分脚矩阵及未舍粗数值在[收据](2026-12-08-e68bc6c3-R603-middle-joint-velocity-receipt.json)。

实际 [run48012385875](https://github.com/Rogerhu12/math-research-public/actions/runs/48012385875)/job147293184905 成功；artifact16144769178，ZIP SHA256 0ff48c56f22b24c66af098b48e7e1443855e447e9ddfb88589bdd6ea34273433。其逐行文件 middle-joint-velocity-jets.json 的 SHA256 为 d42426828b55685aa7fd0c0d905265fd3b704e97b2a7e2d5835622cd26d7a915，包含每个原行的实际区间、完整 \(V_1,V_2\)、时间权及两个基 Green 权。

使用实际完整 Newton 修正时，应把各原闭行真实的八 jet 界代入相应 scalar 槽。这样允许局部不同半径；不必把一个窄单元的最大二阶导数乘整个带。尚未得到的全逆像不能用 R602 八个试验波代替。

最后，这些仍是速度及基 Green 加权数据。完整脚点 Hessian 还保留 \(\beta_i(G_j)_\theta+\beta_j(G_i)_\theta\)，新实际轨线须有一致共同域，两未知标签和根区价格也须合并。没有把本页当成完整非线性零或全时精确族。
