# 完整一般共同度量残差的精确矩形线性化

状态：**已证明（以下有限时间、任意空间点的矩阵与参数微分命题）**。不声称已经构成完整闭等距族。原真实场上的新实现核与一步 Gauss–Newton 计算另记原 run。2026-12-07，Astra-new-mechanism-4fe8b2c7-20261202。

## 1. 共同度量是未知量，不能固定成某个旧初面

在一个材料坐标邻域、同一材料点取 $n\ge2$ 个真实时刻。令
$$
T_j=\begin{pmatrix}F_{j,x}^T\\F_{j,y}^T\end{pmatrix},
\quad G_j=T_jT_j^T,\quad M=\frac1n\sum_jG_j>0,\quad
Q=M^{-1/2},\quad B_j=QG_jQ-I.
$$
这个定义不假设径向度量、圆作用或不动的接收片。$B_j=0$ 对所有 $j$ 当且仅当所有 $G_j$ 等于同一张正定量 $M$。

固定非负空间求积权 $\omega_a$，总和为1。使用等距坐标映射
$$
\operatorname{svec}\begin{pmatrix}a&b\\b&c\end{pmatrix}
=(a,c,\sqrt2\,b).
$$
真实残差取
$$
r_{ja}=\sqrt{\omega_a/n}\operatorname{svec}(B_{ja}),\qquad
\mathcal J=\frac12\sum_{ja}|r_{ja}|^2.
$$
$svec$ 保 Frobenius 内积。这里 $M,Q$ 都随真实坐标变化；空间权不随变量变化。

对各材料点作同一个可逆基变换 $A$，有 $G'_j=A^TG_jA$、$M'=A^TMA$。矩阵
$O=M^{1/2}A(M')^{-1/2}$ 满足 $O^TO=I$，并且
$B'_j=O^TB_jO$。因此点上残差平方和、谱误差及其零集不依赖材料基；更换坐标网的求积仍须按同一权重测度处理。

## 2. 逆平方根的导数及重复特征值

写 $M=U\operatorname{diag}(\lambda_1,\lambda_2)U^T$，$\lambda_i>0$，定义
$$
\mathcal L_M(E)=U\{L\odot(U^TEU)\}U^T,\qquad
L_{ik}=-\frac1{\sqrt{\lambda_i}\sqrt{\lambda_k}
(\sqrt{\lambda_i}+\sqrt{\lambda_k})}.
$$

**命题1。** $D(M^{-1/2})[E]=\mathcal L_M(E)$，包括重复特征值；$\mathcal L_M$ 在对称矩阵的 Frobenius 内积下自伴。

**证明。** 标量 $f(x)=x^{-1/2}$ 的差商为
$$
\frac{f(a)-f(b)}{a-b}
=-\frac1{\sqrt a\sqrt b(\sqrt a+\sqrt b)}.
$$
当 $a=b$，右侧为 $-1/(2a^{3/2})=f'(a)$，没有除以两个近特征值之差的消减。可先在互异特征值对谱分解微分，得到上述差商算子；正定矩阵函数解析，令特征值趋同即得重根情形。正交共轭保持内积，逐项乘实对称 $L$ 自伴，故该算子自伴。证毕。

## 3. 真正 JVP

对任意真实变分 $\dot T_j$，
$$
\dot G_j=\dot T_jT_j^T+T_j\dot T_j^T,\qquad
\dot M=\frac1n\sum_j\dot G_j,\qquad
\dot Q=\mathcal L_M(\dot M).
$$
完整残差导数为
$$
\dot B_j=\dot QG_jQ+Q\dot G_jQ+QG_j\dot Q,
\qquad
\dot r_{ja}=\sqrt{\omega_a/n}\operatorname{svec}(\dot B_{ja}).
$$

这由有限矩阵乘积法则直接成立。所有三项均属于真实残差导数，未把随变量改变的 $Q$ 当常量。

在一个精确共同度量处，$G_j=M$。微分 $QMQ=I$ 给
$\dot QMQ+QM\dot Q=-Q\dot M Q$，于是
$$
\boxed{\dot B_j=Q(\dot G_j-\dot M)Q.}
$$
因此该线性化的核允许全部时刻拥有同一个 $\dot g$。它没有冻结初面度量，也没有把一个已失败初帽的固定 $g$ 强加给后继自由初形。

## 4. 完整 VJP

在每个空间点，设 $v_j$ 是残差坐标的任意荷。令
$$
A_j=\sqrt{\omega/n}\operatorname{svec}^{*}(v_j).
$$
这里 $svec^*(v)$ 的对角是 $v_1,v_2$，两非对角为 $v_3/\sqrt2$。定义
$$
C=\sum_j(G_jQA_j+A_jQG_j),\qquad
H_j=QA_jQ+\frac1n\mathcal L_M(C).
$$

**命题2。** 对每个真实六迹场 $W_j=(F,F_x,F_y,F_{xx},F_{xy},F_{yy})$，残差的转置荷仅在两个一阶槽非零，且
$$
(J^*v)_{j,\{x,y\}}=2H_jT_j.
$$

**证明。** 因 $A_j$ 对称，
$$
\sum_j\langle A_j,\dot B_j\rangle
=\sum_j\langle QA_jQ,\dot G_j\rangle+\langle C,\dot Q\rangle.
$$
命题1的自伴性与 $\dot M=n^{-1}\sum_j\dot G_j$ 给
$$
\langle C,\dot Q\rangle
=\frac1n\sum_j\langle\mathcal L_M(C),\dot G_j\rangle.
$$
代入 $\dot G_j=\dot T_jT_j^T+T_j\dot T_j^T$，利用 $H_j$ 对称，得到
$\langle H_j,\dot G_j\rangle=2\langle H_jT_j,\dot T_j\rangle$。
零阶、二阶槽不出现在此纯度量残差中，故对应荷为零。证毕。

本证明没有假设 $M$、$G_j$、$A_j$ 两两交换，故适用于一般非径共同度量。令 $v=r$ 即得 $\mathcal J$ 的完整梯度。

## 5. 真实参数化的矩形算子

若某一完整参数化给出真实场的线性化 $\dot W=P\xi$ 及精确转置 $P^*$，则真实约束矩阵及转置是 $JP$、$P^*J^*$。无需把巨型稠密 Jacobian 存下来。

例如刚姿写 $R(w)$，右 Jacobian 为 $J_r(w)$，对参考向量 $z$，
$$
D(R(w)z)[\dot w]=R(w)\bigl((J_r(w)\dot w)\times z\bigr).
$$
其转置对空间荷 $\ell$ 为
$J_r(w)^T(z\times R(w)^T\ell)$。各时刻参数先由同一个时间插值作用，再将转置通过该时间插值的转置返回。对全时下盘的转动也必须使用这个真实导数。

一个矩形 Gauss–Newton 步求解
$$
\min_\xi \|r+JP\xi\|_2^2+\eta^2\|\xi\|_2^2,\qquad\eta\ge0.
$$
正则化约束数值步长，不是放宽等距方程。线性残差减少并不保证非线性残差减少；还须用实际新场测量。曲率、法球、初径、跨时短弦与连续嵌入也没有包含在这个纯度量线性系统中，必须独立支付或进入后续约束求解。

## 6. 实现、原实物及结论边界

通用实现 scripts/r940_linearize_the_true_general_time_common_metric_with_its_exact_current_mean_jvp_and_vjp.py，
git blob **35bdf9c7828fa19cd4d90fcf167ff298e7a067cb**，提交 **868a87af7b8a81911cb27012bf13e235a054f0f6**。

真实使用脚本 scripts/r940_use_one_exact_metric_gauss_newton_direction_on_the_retained_actual_complete_family_and_price_every_global_gate.py，
blob **e698d14467f39b33afd4d6b70866d40ba162421f**。只恢复原 run47754850563 的完整终场，核真实系数/SE3方向和转置，与已有纯二次 CurrentMean 梯度比较；原430步和原几何优化均不重跑。该脚本另以相同初始几何权重实际衡量一个新方向，不将线性预测冒成完成结果。

唯一触发 **890943fb4f81a58dbd350bdf86f4d60a5966fb62**，原 run **47762065415**；结果以原回执另记。以上矩阵命题已完整证明；该数值输入是否改善及全闭解是否存在，不由这些代数公式推出。


## 7. 原实物核已返回

原47762065415/J146438604483用240.409348313s完成，恢复场误差0。非零目标上梯度与原CurrentMean纯二次核的相对L²差3.03e−16；矩形转置两方向相对3.69e−15/2.99e−15，真实场中心差分向量相对约1.02e−10/1.00e−10。一个新方向实际接受后held谱峰仅1.03398→1.03172，仍未过任何全闭完成门。详见 [真实场记录及唯一原工件](../notes/2026-12-07-the-exact-common-metric-jacobian-passes-the-real-full-field-audit-but-one-metric-only-step-is-insufficient.md)，不重原求解。
