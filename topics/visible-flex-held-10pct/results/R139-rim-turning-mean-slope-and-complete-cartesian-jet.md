# R139. 正则切环的总转角锁定平均径坡，Darboux 方程确定完整二 jet

2026-11-30。对同一旋转度量的非特征切环，给出从全角非零模高度和径坡匹配，到平均径坡及共同 Cartesian 二 jet 的充分条件。另有有限误差估计和两个完整肩部–正则盘联解的实测。本文没有假设有限个非零模等于全角函数，也没有将任何一个有限缝的非零残差置零。

## 切环方程

在半径 \(r>0\) 的材料圆上取 \(g=E(r)dr^2+r^2d\theta^2\)；用同一竖直方向的高度 \(f\)，本会话正规盘取盘的正向高度，等于上肩所存 Cartesian \(z\) 的负值加常数。令
\[
 e=E^{-1/2},\quad a=f_\theta/r,\quad b=f_r/\sqrt E,\quad
 D=1-a^2-b^2,\quad h=a_\theta .
\]
假定 \(D>0\)，水平投影局部正定向，且两侧投影纬线具有相同的切线绕数。对任一同度量的真实浸入，设 \(T=F_\theta/r\) 与 \(U=F_r/\sqrt E\)，取水平切向单位向量 \(t=(\cos\varphi,\sin\varphi)\) 并记平面转角 \(Jt\)。以 \(q=\sqrt{1-a^2}\)，得
\[
 T=(q t,a),\qquad U=\bigl(-ab\,t/q-\sqrt D\,Jt/q,b\bigr).
\]
度量的 Christoffel 符号给 \(\langle T_\theta,U\rangle=-e\)。代入即有
\[
 \varphi'=L(a,h,b)=\frac{e+b h/(1-a^2)}{\sqrt D},\qquad
 \partial_b L=\frac{h+e b}{D^{3/2}}.                                  \tag{1}
\]
因 \(\nabla^2_g f(\partial_\theta,\partial_\theta)=r(h+eb)\)，新区分支 [R137](R137-regular-pole-disk-continuous-metric.md) 所用的 \(A=r E c/w\)（\(c=\nabla^2_g f(\partial_\theta,\partial_\theta)/r^2\)）满足 \(h+e b=(w/E)A\)。这里使用同一高度方向，切口 \(w>0\)。

若两片在切环上高度相同至一常数，且径坡的**全部非零角模**相同，则 \(a,h\) 相同，\(b\) 的差为常数。假设两端的 \(h+e b\) 均严格为正；或者能直接在这一未知常数的受控区间支付正下界。线段上 \(h+eb\) 保持正，\(D\) 对 \(b\) 凹，故 \(D>0\) 也保留。由 (1)，\(\langle L\rangle=(2\pi)^{-1}\int_0^{2\pi}L\,d\theta\) 对该常数严格递增。两侧的 \(\langle L\rangle\) 都等于同一水平纬线切向绕数，故常数必为零。此论证只需一个相位上的整圈切线闭合，与极点的握持或全图 reach 无关。

## 从真全角标量一 jet 到共同 Cartesian 二 jet

令切环上的两片水平投影为 \(P\)。其平面拉回度量为 \(m=g-df\otimes df\)，正定且 \(\det m=Er^2D\)。高度一 jet 相同后，\(m\) 及 \(\partial_\theta m\)、\(\partial_r m_{\theta\theta}\) 都相同，因 \(f_{r\theta}\) 可由同一 \(f_r(\theta)\) 求导。沿圆有
\[
 P_{\theta\theta}=\Gamma^r_{\theta\theta}(m)P_r+
                    \Gamma^\theta_{\theta\theta}(m)P_\theta,\quad
 P_r=\frac{m_{r\theta}}{m_{\theta\theta}}P_\theta-
     \frac{\sqrt{\det m}}{m_{\theta\theta}}J P_\theta .
\]
两 Christoffel 符号只用上述已知的共同导数。经一个固定水平刚体对齐起点及切向，这一线性角向方程使两侧 \(P_\theta,P_r,P\) 在整圈相同；竖直平移校正原允许的高度常数。

记 \(N=f_{\theta\theta}+(r/E)f_r>0\)，\(M=f_{r\theta}-f_\theta/r\)。真实等距浸入的 Darboux 方程为 \(\det\nabla^2_g f=K Er^2D\)，所以
\[
 f_{rr}=\frac{E'}{2E}f_r+\frac{M^2+K Er^2 D}{N}.                    \tag{2}
\]
它可由 \(\nabla^2_g f=\langle n,e_z\rangle\,II\) 和 Gauss 方程直接推出。其中 \(\langle n,e_z\rangle^2=D\)。于是全标量二 jet 相同，因而 \(m\) 的全部一阶导数相同。正定水平发展满足 \(P_{ij}=\Gamma^k_{ij}(m)P_k\)，故三个 Cartesian 二阶导数在同一对齐后也逐角相同。对本题正则极点帽切口，\(w'=0\)，故 \(E'=K=0\)，(2) 特化为 \(f_{rr}=M^2/N\)。结论对有限离散场需要重新核全角、推导方程的误差及 \(N\) 正下界。

## 残差对平均径坡的控制

下文 \(\langle\cdot\rangle\) 为全角平均。先用共同角数据 \(a,h\)，令
\(d=\langle b_s-b_c\rangle\)、\(v=b_s-b_c-d\)，并在两侧线段上有 \(\partial_b L\ge m_*>0\)。可取 \(m_*\) 为 \(\min_{\theta,i}(h+e b_i)\) 的已证正下界，因为 \(D\le1\)。记
\[
 W(\theta)=\int_0^1\partial_b L(a,h,b_c+t(b_s-b_c))\,dt .
\]
则精确地
\[
 d=\frac{\langle L_s-L_c\rangle-\langle Wv\rangle}{\langle W\rangle},
 \qquad |d|\le\|v\|_\infty+\frac{|\langle L_s-L_c\rangle|}{m_*}.       \tag{3}
\]
对实际 \(f_r\) 的平均差再乘 \(\sqrt E\)。公式保留所有未表示的高频余项。

若肩盘 \((a,h)\) 也不同，选择盘的角数据作共同参照。设所比较线段上 \(1-a^2\ge c_0>0,\ D\ge d_0>0,\ |a|\le P,\ |b|\le Q,\ |h|\le U\)。由 (1) 可用
\[
 C_h=Q/(c_0\sqrt{d_0}),\quad
 C_a=2PQU/(c_0^2\sqrt{d_0})+(e+QU/c_0)P/d_0^{3/2}.
\]
在 (3) 的分子，把转角平均差上界换为两侧各自 \(|\langle L_i\rangle-n|\) 之和，再加 \(C_a\|a_s-a_c\|_\infty+C_h\|h_s-h_c\|_\infty\) 即可，\(n\) 为公共绕数。对径向二阶，(2) 还须控制 \(\partial_\theta f_r\) 和 Darboux 残差。正则切口可逐点准确分解
\[
 f_{rr,s}-f_{rr,c}=(f_{rr,s}-M_s^2/N_s)-(f_{rr,c}-M_c^2/N_c)
                      +(M_s^2/N_s-M_c^2/N_c).                         \tag{4}
\]
这说明径向二阶误差不能由首批一阶傅里叶模态的匹配独自界定。

## 两个已返回的真实非线性肩盘联解

两例均以同一个 \(r=.295,\ w=.06395095586840946\) 的正则盘（规范物理文件 SHA-256 `5458177c31c8ef1fb522b349ec4c27723be15da036ed19292850b141bc38a17b`）和各自冻结的真实双转角肩求解。每例肩部完整物理五次样条与独立 4096 材料角 Cartesian 切环相绑定。下表是有限网格和数值积分的实测，没有将可见小数解释成连续区间证书。

| 已接受实际肩/帽阶数 | q120，肩 M12、帽 M48×24 | q145，肩 M11、帽 M32×16 |
|---|---:|---:|
| 同角 \(a,h\) 读回最大差 | \(1.39\,10^{-17}\) | \(2.09\,10^{-17}\) |
| \(D\) 线段样本下界 | .99432022 | .99389385 |
| \(h+eb\) 线段样本下界 | .04708605 | .04003130 |
| 共角 \(\langle L_s-L_c\rangle\) | \(-1.65830\,10^{-12}\) | \(+8.40164\,10^{-9}\) |
| 去均值的全角竖直径坡差上确界样本 | \(4.76490\,10^{-8}\) | \(7.11915\,10^{-6}\) |
| 真实平均竖直径坡差 | \(-2.54755\,10^{-11}\) | \(+1.28430\,10^{-7}\) |
| (3) 重建平均差，与真值的误差 | \(<5\,10^{-17}\) | \(<5\,10^{-17}\) |

两实际水平纬圈切线的采样转角均值均为一。独立全角差表明，去均值径坡误差最大未付模分别为 \(m=26\) 和 \(m=24\)，均是各自肩模型截断后的首模。完整三维径一余约 \(4.99\,10^{-8}\) 与 \(7.61\,10^{-6}\)，径二余约 \(4.31\,10^{-4}\) 与 \(.06013\)；所以这些完全可复算的返回仍有真实的六 jet 缝差。R138 的准确保护核心是另一条正在求解的新输入。

另按 (4) 用两完整环的真实二 jet 分解，q120 与 q145 的竖直径二差峰值皆在反射轴 \(\theta=\pi/2\)，分别为 \(.0004301032\)、\(.0599627845\)。肩侧解出 \(f_{rr}\) 的 Darboux 缺陷峰值分别为 \(.0004301032\)、\(.0599628097\)；帽侧同量仅 \(1.43\,10^{-13}\)、\(3.04\,10^{-8}\)。仅由两侧混合导数和一 jet 推算的 \(M^2/N\) 差峰值为 \(8.57\,10^{-7}\)、\(.00013489\)。因此这两份真实返回的径二主误差均发生在肩端点的 Darboux 方程。该归因由全部 4096 材料角逐点恒等式核验，最大分解误差 \(1.39\,10^{-17}\)；在反射轴又有 \(M=0\)，此切口恰要求 \(f_{rr}=0\)。[二阶核验 run 46407721374](https://github.com/Rogerhu12/math-research-public/actions/runs/46407721374)，q120/q145 的回执分别为 `15373006717`、`15372312482`。

复现脚本为 [turning_cut.py](../scripts/geometry_605683e0_cone/soft_turns/turning_cut.py)。完整肩盘原始状态取自 [run 46404846129](https://github.com/Rogerhu12/math-research-public/actions/runs/46404846129) 的 `15370794055`、`15370719165`；两独立切环取自 [q120](https://github.com/Rogerhu12/math-research-public/actions/runs/46406887770) 的 `15372366600` 和 [q145](https://github.com/Rogerhu12/math-research-public/actions/runs/46406351160) 的 `15372029246`。转角回执在 [run 46407489386](https://github.com/Rogerhu12/math-research-public/actions/runs/46407489386)，q120 为 `15373710873`，ZIP SHA-256 `286b376e9f673ab64da3b5c1187ebf6a37cb4b0990395bfe15e61368603f70f1`，q145 为 `15373845827`，ZIP SHA-256 `c02e1f563e703a9d4f085dacf1b0cad0fe639e1e756457d684030c23b917e2be`。[独立六 jet 核验](https://github.com/Rogerhu12/math-research-public/actions/runs/46407380323)保存全部 4096 材料角分量。
