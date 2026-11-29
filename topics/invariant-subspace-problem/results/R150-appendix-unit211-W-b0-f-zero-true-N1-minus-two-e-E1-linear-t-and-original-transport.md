# W/b0 的整个 f=0 图：真 N1−2(u−1)E1 的 t 一次式与完整原运输

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**本文是纯原代数证明，没有执行数学源。** 在完整 N0、P1、E0 恢复后的 $(\lambda,t)$ 图，真实 dual E1 对 t 首一二次可付；完整 N1 的二次项恰为 E1 的 $2(u-1)$ 倍。相减得到准确一次式，其斜率含当前 W 的额外项 $-\lambda\Phi$。本文保留该一次头的整个零面，不借被撤回的 Bv 单位，也不重算任何既有矩阵或消元目标。

## 1. 原环、坐标与适用范围

工作于当前特征 1009 的 W/b0 原剩余图，另加 $f=0$。本篇不附加任何 NV 因子，不假设 $T+u\sigma=0$ 或 Bv=0。

记

$$
e=u-1,\quad a=1-\ell,\quad
\delta=1-Q,\quad m=u-\ell,\quad
M=\delta\ell^2-m^2,\quad bc=\frac{M}{4\delta},
$$

$$
V_2=2u-\ell Q,\quad
T_0=V_2-2u^2,\quad
P=P_{02},\quad
\theta=u-\ell Q,\quad
\Phi=T_0+4u-4+Q.
\tag{1}
$$

沿用已刊原单位 $u,Q,\delta,\ell,M,P,\Phi,A_*$；因此 $bc$ 也为单位。本文没有使用整个 W 的 $\mu=2\lambda-3$ 单位、G36 的模单位、Bv 单位或新斜率单位。

将 $\lambda,t$ 暂作为坐标，原 N0、E0 的准确恢复是

$$
S=\frac{(1-u)T_0-\lambda P}{Q},\qquad
V=S+bct,\qquad W=\frac{T_0}{2},
$$

$$
x_0=\frac{\theta S-mW}{M},\qquad
y_0=\frac{\ell W-uS}{M},
$$

$$
x=x_0+\frac{\theta}{4\delta}t,\qquad
y=y_0-\frac{u}{4\delta}t.
\tag{2}
$$

这里 $W$ 仅是本篇的常数迹 $W_1=T_0/2$，不是 W 权关系的多项式记号。

完整原 P1 恢复给

$$
T=-\ell-\frac{T_0S}{P}-\frac{bc\Phi}{P}t,
$$

$$
w=\lambda-1-T=w_0+\frac{bc\Phi}{P}t,\qquad
w_0=\lambda-1+\ell+\frac{T_0S}{P}.
\tag{3}
$$

这一步的 $-\frac{bc\Phi}{P}t$ 不能丢掉；它是下文 $-\lambda\Phi$ 斜率项的原来源。

实际 b0 图仍须附加原线性式

$$
L_b=A_*T-uQ\ell\mu.
\tag{4}
$$

本文先在 (2)–(3) 的准确原坐标图证明恒等式，再可施 (4)。这保留完整 b0 关系，而没有把一个只在 b0 商中为零的多项式当作自由环恒等式。

坐标恢复的原依据见
[f0 原均值头单位与首一二次环境](R150-appendix-unit211-W-b0-f-zero-original-mean-unit-quadratic-head-and-monic-two-environment.md)。

## 2. 原 dual 均值的完整展开

令 $\rho^2=\delta$、$p=1+\rho$、$q=1-\rho$，并取

$$
b+c=\ell,\quad bp+cq=u,\quad pq=Q,\qquad
X=x+\rho y,\quad Y=x-\rho y.
$$

原 Gram 行为

$$
g_0=(0,0,p,q),\qquad
g_1=(0,-2S,r_B,r_C),
$$

$$
g_B=(p,r_B,0,t),\quad g_C=(q,r_C,t,0),
$$

$$
r_B=X-ap-ct,\qquad r_C=Y-aq-bt.
\tag{5}
$$

用真 dual 乘法 $(vz)_1=v_0z_1+v_1z_0$、原迹
$\tau(v)=av_0+v_1+bv_B+cv_C$，令 $d=K\mathbf1$、$F_2=\tau(d)$。在准确 f0 恢复中

$$
d=(u,-V-au,X,Y),\qquad F_2=0,\qquad
\tau(dg_0)=W=T_0/2.
$$

真正第 1 均值系数是

$$
E_1=2\tau(g_0g_1)-2\tau(dg_1)-4d_0d_1+2F_2d_1.
\tag{6}
$$

必须使用这两个交叉项；$\tau(g_1^2)$ 或 $d_1^2$ 不能替换它们。

设

$$
U_2=bX^2+cY^2.
$$

逐项展开给

$$
\tau(g_0g_1)=W-aV_2-2bct,
$$

$$
\tau(dg_1)=-2uS+U_2-aW-2bctx.
$$

由 $S=V-bct$、$V_2=T_0+2u^2$，得到完整普通身份

$$
\boxed{
E_1=\ell T_0+8uV-2U_2+4bct(x-u-1).
}
\tag{7}
$$

式 (7) 没有施加 E1 为零或其它均值关系。

## 3. 两个平方迹与 E1 的精确 t 二次

再记

$$
S_2=bpX^2+cqY^2.
$$

利用 $M=\ell V_2-u^2$ 和 $W=bpX+cqY$，完整二次迹有

$$
\boxed{
U_2(V)=\frac{V_2V^2-2uWV+\ell W^2}{M},
}
\tag{8}
$$

$$
\boxed{
S_2(V)=\frac{uQV^2-2\ell QWV+(2\ell-u)W^2}{M}.
}
\tag{9}
$$

可直接由 $X=\alpha+\beta p$、$Y=\alpha+\beta q$，
$\alpha=(V_2V-uW)/M$、$\beta=(\ell W-uV)/M$ 展开证明。
这里只倒旧 M；没有 $V_2$、$uQ-\ell W$ 或新头逆。

令 $U_{20}=U_2(S)$、$S_{20}=S_2(S)$。由 (2) 得

$$
U_2(S+bct)=U_{20}
+2bc(x_0-y_0)t+\frac{(bc)^2V_2}{M}t^2,
$$

$$
S_2(S+bct)=S_{20}
-2bcQy_0t+\frac{(bc)^2uQ}{M}t^2.
\tag{10}
$$

将 (10) 代入 (7)，得到

$$
\boxed{
E_1=a_Et^2+b_Et+c_E,
}
\tag{11}
$$

$$
a_E=-\frac{bc\,\ell Q}{2\delta},\qquad
b_E=4bc(y_0+e),\qquad
c_E=\ell T_0+8uS-2U_{20}.
\tag{12}
$$

关键二次系数用的是完整恒等式
$2\theta-V_2=-\ell Q$ 和 $M=4bc\delta$。
因此 $a_E$ 是当前全 f0 图的旧单位；不存在额外头零支。

$S,x_0,y_0$ 都对 $\lambda$ 仿射，所以
$\deg_\lambda b_E\le1$、$\deg_\lambda c_E\le2$。
这只是准确次数上界，不预报对应最高系数非零。

## 4. 完整 N1 的 t 系数

完整原二次形式仍是

$$
N_4(z)=2\tau(dz^2)-F_2\tau(z^2)
-4\tau(z)\tau(dz)+2F_2\tau(z)^2+\tau(zKz),
$$

$$
N_1=N_4(g_0+g_1)-N_4(g_0)-N_4(g_1)
-4\lambda wP.
\tag{13}
$$

此前新原极化给出普通恒等式

$$
\begin{aligned}
N_1=4\{&
S_2-uU_2+aQV-\tfrac12VT_0+aeT_0\\
&+bct[T_0+(2u-1)x-3\delta y-aQ-ut/2]
-\lambda wP\}.
\end{aligned}
\tag{14}
$$

完整三个 trace 及所有符号见
[新 N1 极化与八阶原范数接口](R150-appendix-unit211-W-b0-f-zero-first-NV-factor-original-N1-polarization-and-eightfold-norm-interface.md)。
式 (14) 的极化证明本来适用于全 f0；其第一 NV 因子仅在该文后面的三角环境使用。

将 (2)、(3)、(10) 代入 (14)。常数为

$$
c_N=4[S_{20}-uU_{20}+aQS-SW+aeT_0-\lambda w_0P].
\tag{15}
$$

一次系数中，平方迹的导数恰为

$$
\frac{\partial}{\partial V}(S_2-uU_2)\bigg|_{V=S}
=-2u x_0+2(u-Q)y_0.
$$

因此

$$
b_N=4bc[W-x_0+(2u+Q-3)y_0-\lambda\Phi].
\tag{16}
$$

最后一项直接来自 $-4\lambda wP$ 与
$w_t=bc\Phi/P$。它不是从 Phi 专门化迁来的系数。

二次系数完整合成为

$$
\begin{aligned}
\frac{[t^2]N_1}{4}
&=\frac{(bc)^2}{M}
 [u(Q-V_2)+(2u-1)\theta+3\delta u]-\frac{bcu}{2}\\
&=\frac{(bc)^2}{M}[2u\delta-e\ell Q]-\frac{bcu}{2}\\
&=-\frac{(bc)^2e\ell Q}{M}.
\end{aligned}
$$

故

$$
\boxed{
N_1=2e\,a_Et^2+b_Nt+c_N.
}
\tag{17}
$$

这一步没有倒 $e$、$\lambda$、$b_N$ 或任何几何首项；原 T 已按 (3) 完整代入，而没有擅自固定它的 t 一次部分。

## 5. 全零头保留的准确一次关系

由 (11)、(17) 得

$$
\boxed{
L_N:=N_1-2eE_1=A_N+B_Nt,
}
\tag{18}
$$

$$
A_N=c_N-2ec_E,
$$

$$
\boxed{
B_N=4bc[W-x_0-\delta y_0-2e^2-\lambda\Phi].
}
\tag{19}
$$

$\deg_\lambda A_N\le2$、$\deg_\lambda B_N\le1$。

式 (18) 是带两个原式乘子的普通身份。令

$$
q_t=E_1/a_E=t^2+q_1t+q_0,\qquad
q_1=b_E/a_E,\quad q_0=c_E/a_E.
\tag{20}
$$

因为 $a_E$ 是已付单位，有准确双向理想等式

$$
(E_1,N_1)=(q_t,L_N)
\tag{21}
$$

及显示的反向原运输

$$
E_1=a_Eq_t,\qquad N_1=L_N+2ea_Eq_t.
$$

本文不反演 $B_N$。其零曲线、$\lambda$ 首项下降和
$A_N=B_N=0$ 整面全部保留。未付斜率为零时，(20) 仍是真首一 t 二次；不能以“通常可解 t”删除这个纤维。

这个斜率还可准确写成纯权系数的 $\lambda$ 仿射式：
$
\boxed{\delta B_N=(mP-M\Phi)\lambda+
\frac{[ue+(1-\ell)\ell Q]T_0}{2}-2e^2M.}
\tag{19a}
$
事实上 $4bc=M/\delta$，且
$\theta-\delta u=Qm$，所以代入 (2) 后，
$
\delta B_N=(M+m-\delta\ell)W-QmS-2e^2M-\lambda M\Phi.
$
再用 $QS=-eT_0-\lambda P$、$W=T_0/2$ 与
$M-\delta\ell+m(2u-1)=ue+(1-\ell)\ell Q$，即得 (19a)。
这里仍不反演其 $\lambda$ 头 $mP-M\Phi$，它的完整零曲线保持。

在额外满足 $\Phi=0$ 的不同权图，(19) 的最后项才消失；本文的当前 W 图则必须保留它。该说明不把任何 Phi 分支的原单位移入 W。

## 6. 一个普通必要范数身份，不替代同根条件

在 (20) 的真实自由二代数中，线性式 $L_N=A_N+B_Nt$ 的乘法范数为

$$
\mathcal R_N=A_N^2-q_1A_NB_N+q_0B_N^2.
$$

它有完整普通原身份

$$
\boxed{
\mathcal R_N
=(A_N-q_1B_N-B_Nt)(N_1-2eE_1)
+\frac{B_N^2}{a_E}E_1.
}
\tag{22}
$$

因此 $\mathcal R_N$ 是一个真正原必要式，
$\deg_\lambda\mathcal R_N\le4$。
该最高系数没有被付成单位，本文也没有计算它、因式分解它或用它替换已冻结目标。

范数为零只给必要条件；完整同根商仍是 (20)–(21)，并须保留原 b0、其它两均值及完整剩余 N/P 条件。式 (22) 不把几个各自为零的范数拼成同一个 t 根的充分性。

## 7. 与当前执行和旧冻结范围的关系

本篇没有数学运行、矩阵秩、投影、因子或排空结论。新 N1 八阶源 3efcd 已独立完成其唯一首次执行，见[整个第一 NV 因子原排除](R150-appendix-unit211-W-b0-f-zero-entire-first-NV-factor-original-N1-norm-exclusion.md)；本篇不改变其字节、目标或 120 秒预算，也未重跑它。

此前四均值的 32 列与未返回 C63 域、旧 f0 的 36 核及其未完成投影、旧 q2/R6 尾都不由本文恢复。Bv 上含错误 E1 的 e207 泛覆盖仍撤回；其条件性正确返回仅按既刊纠正范围使用。

本文新增的可用内容是全 f0 的完整原一次式 (18)–(19)、整个未知头零范围及普通原运输 (21)–(22)。后继输入须另行准确规定真正新原目标，不能把本篇当作续跑旧门的许可。
