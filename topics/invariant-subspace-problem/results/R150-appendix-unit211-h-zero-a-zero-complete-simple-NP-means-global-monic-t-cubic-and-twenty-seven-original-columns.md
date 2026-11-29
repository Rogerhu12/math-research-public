# unit211 的 a=h=0 图：四个完整原值支付全局首一 t³ 与九原理想的二十七列呈示

日期：2026-11-29（UTC）。会话：Astra-ISP-8542378f-20261127。

**状态：完整纯证明，没有数学程序执行。** 本篇在真实 $a=h=0$ 同点仿射恢复中，使用完整 $P_B,N_B,E_B,P_C-k^3P_0$，直接构造一个首一 $t^3$。其四个最高系数以显示的普通身份生成单位理想；不反其中任何一个头，不分选根，不删除降头或幂零厚度。

随后全部九个剩余原值都在同一个自由三元环境中作普通首一除法，保留全部二十七个乘法列。最终原商只是该环境的商及实际物理单位像的局部化，**没有被假设为自由三元**。本篇不证明整个 $a=h=0$ 图或完整 ISP 已闭，也没有运行或续算任何旧冻结目标。

## 1. 同一原恢复与真实系数基环

引用：

- [完整原 NV 真头及同点仿射恢复](R150-appendix-unit211-h-zero-a-zero-v-nonzero-true-NV-head-zero-K-unit-and-complete-quartic-model.md)；
- [完整 PB/NB/mean 联动与原二次模型](R150-appendix-unit211-h-zero-a-zero-original-NB-PB-mean-joint-head-unit-and-two-quadratic-model.md)；
- [完整八值、十六原来源的整 v 零面排除](R150-appendix-unit211-h-zero-a-zero-entire-v-zero-complete-eight-value-sixteen-original-unit-exclusion.md)；
- [NV 头零面有限同点核心](R150-appendix-unit211-h-zero-a-zero-true-NV-head-zero-nonzero-weight-support-and-PB-four-coefficient-finite-core.md)。

原 trace 与 Gram 是
$$
\tau(y)=y_1+by_B+cy_C,\qquad b+c=1,
$$
$$
G=\begin{pmatrix}
0&0&p&q\\
0&A&r&s\\
p&r&0&t\\
q&s&t&0
\end{pmatrix},\qquad A=A_1.
\tag{1}
$$
保持原 dual 乘法，$g_0=(0,0,p,q)$、$g_1=(0,A,r,s)$、$g_B=(p,r,0,t)$、$g_C=(q,s,t,0)$。用旧单位 $p-q$ 同次规范全部 Gram 坐标，取 $p-q=1$；不取 $t=1$。

记
$$
B=bc,\quad d=c-b,\quad u=bp+cq,\quad
p=u+c,\quad q=u-b,\quad
T=B-u^2,\quad v=u+d,\quad P_0=\frac{Bd}{2}.
\tag{2}
$$
原 $b,c,d,u,T,p,q$ 等已支付；当前剩余物理图也已支付 $v$。下面的新首一证明本身不使用 $v^{-1}$，不借任何 $NV$ 新头的逆。

原三矩仍为
$$
M_1=w+ck-\lambda,\quad
M_2=2w+ck^2-2\lambda^2,\quad
M_3=3w+ck^3-4\lambda^3.
\tag{3}
$$
可按已刊普通 DAG 恢复它们，也可先保留为基环中的原关系；本篇没有重新计算三矩或用泛域根替换它们。

置 $C=ck$、$z=r-s$、$H=ps-qr$。完整原恢复式是
$$
A_*(t)=\frac{2Bd(C-vt)}T,\quad
z_*(t)=\lambda+C-2vt,
$$
$$
H_*(t)=udt-A_*(t)-\frac{T(1-2z_*(t)-2dt)}{2u},
$$
$$
r_*(t)=p z_*(t)+H_*(t),\qquad
s_*(t)=q z_*(t)+H_*(t).
\tag{4}
$$
设 $F_N=N(g_0)-\lambda P_0$、$F_P=P_1-3wP_0$。其未取商来源准确为
$$
R_A=A-A_*=\frac{4F_N-\frac43F_P-2BdM_1}{T},
$$
$$
R_z=z-z_*=\frac{4F_N-\frac23F_P}{Bd}-M_1,
$$
$$
R_H=H-H_*=\frac{E_0}{2u}-R_A+\frac TuR_z.
\tag{5}
$$
故任一原值与其 (4) 代入值之差，都能按 $A,z,H$ 的普通差商返回 (5)，没有自由化 Gram 或遗留一个未付分母。

以下 $\mathcal R$ 指保留这些原权关系和旧基单位的系数环。它可以非约化，也不要求为域。先构造 $\mathcal R[t]$ 中的首一环境，再处理依赖 $t$ 的原物理单位像。

## 2. 只用于最高系数的三个斜率

本节的 $m,n,\varphi$ **仅是斜率**，不是原节点均值、原 $m=\tau U$ 或实际 $f$。定义
$$
m=[t]\{r_*(t)+ct\},\qquad
n=[t]\{s_*(t)+bt\},\qquad
\varphi=[t]F_*(t),\quad F=2f.
\tag{6}
$$
具体地，若
$$
a_1=-\frac{2Bdv}{T},\qquad
h_1=2uv-2B-\frac{Bd}{u}+\frac{2Bdv}{T},
$$
$$
r_1=-2vp+h_1,\qquad s_1=-2vq+h_1,
$$
则
$$
m=r_1+c,\qquad n=s_1+b,\qquad
\varphi=a_1+2br_1+2cs_1+2B
=\frac{2Bvpq}{uT}.
\tag{7}
$$
这三斜率都在 $\mathcal R$ 中；其分母只用已付 $u,T$。本篇不反 $m,n,\varphi$，尤其不因某斜率为零另删分量。

横线表示把原值按 (4) 在同一个 $t$ 上代入。四个需要对齐到三次的完整原多项式是
$$
2\overline P_B,\qquad
4\overline N_B,\qquad
t\overline E_B,\qquad
2(\overline P_C-k^3P_0).
\tag{8}
$$
它们均至多三次。注意最后一个值保留完整原目标 $k^3P_0$；没有换成裸 $P_C$ 的零条件。

## 3. 从完整原 trace 逐项得到四个最高系数

原式固定为
$$
P(y)=\frac12\{\tau(y^3)-3\tau(y)\tau(y^2)+2\tau(y)^3\},
$$
$$
N(y)=\frac12\tau((\mathbf d-f\mathbf1)y^2)
-\tau(y)\tau(\mathbf d y)+f\tau(y)^2+\frac14\tau(yD_Gy),
$$
$$
E_B=\tau(g_B^2)-2\tau(\mathbf d g_B)-2d_B^2+2F d_B.
\tag{9}
$$
在 (4) 中 $d_B=r_*+ct$ 的斜率为 $m$，$d_C=s_*+bt$ 的斜率为 $n$；$p,q,u$ 与 $t$ 无关。

简单行的真实 trace 给
$$
\tau(g_B^2)=2pr+ct^2,\qquad
\tau(g_B^3)=3p^2r+ct^3,
$$
$$
\tau(\mathbf d g_B)=p d_1+ur+c d_Ct,
$$
$$
\tau(\mathbf d g_B^2)=p^2d_1+2pru+ct^2d_C,
$$
$$
\tau(g_BD_Gg_B)=p^2A+2ct(ps+qr).
\tag{10}
$$
最后一项在当前仿射线至多二次，所以它在 $[t^3]4N_B$ 中精确为零，不能误把低次完整项从原 $N_B$ 删除。

由 (9)、(10) 得
$$
\boxed{\begin{aligned}
\pi_B&=[t^3](2\overline P_B)=2m^3-3cm+c,\\
\pi_C&=[t^3]\,2(\overline P_C-k^3P_0)=2n^3-3bn+b,\\
\varepsilon_B&=[t^2]\overline E_B
=c-2cn-2m^2+2\varphi m,\\
\nu_B&=[t^3](4\overline N_B)
=2cn(1-2m)+\varphi(2m^2-c).
\end{aligned}}
\tag{11}
$$
特别 $\nu_B$ 中两个完整 $F$ 项分别给 $-\varphi c$ 与 $2\varphi m^2$。此处没有把 $N$ 的两个 $F$ 项合错系数，也没有把 true-dual $E_1$ 换成简单行平方。

式 (11) 是四个实际多项式的最高系数；**这些系数没有被另添为原方程**。下一节只证明它们的普通单位组合，以构造一个真正首一原多项式。

## 4. 最高系数的关键普通恒等式

记
$$
D_s=2m-1,\qquad E_s=2n-1,\qquad
R_s=2(m+n-mn)-1-\varphi.
$$
由 (11) 直接相减，
$$
\boxed{
\nu_B-\pi_B-m\varepsilon_B=cR_s.
}
\tag{12}
$$
同时
$$
\varepsilon_B
=-E_s\{c+2m(m-1)\}-2mR_s,
$$
$$
(3m-1)\{c+2m(m-1)\}=2mD_s^2-\pi_B.
\tag{13}
$$
将 (12) 代入 (13)，得到全部原系数的显示普通关系
$$
\boxed{\begin{aligned}
2cmD_s^2E_s={}&
\{cE_s+2m(3m-1)\}\pi_B\\
&+(3m-1)(2m^2-c)\varepsilon_B
-2m(3m-1)\nu_B .
\end{aligned}}
\tag{14}
$$
所有变量仍普通，尤其没有反 $m,D_s,E_s$。

原 $d=c-b=2c-1$ 已付。展开两个三次还给
$$
D_s(D_s^2+3D_s-3d)=d+4\pi_B,
$$
$$
E_s(E_s^2+3E_s+3d)=-d+4\pi_C,
$$
$$
m(3c-2m^2)=c-\pi_B.
\tag{15}
$$
因此定义以下普通系数函数：
$$
B_m=\frac{3c-2m^2}{c},\qquad
B_D=\frac{D_s^2+3D_s-3d}{d},\qquad
B_E=-\frac{E_s^2+3E_s+3d}{d}.
$$
有完整乘积身份
$$
\boxed{
B_mB_D^2B_E\,mD_s^2E_s
=\left(1-\frac{\pi_B}{c}\right)
 \left(1+\frac{4\pi_B}{d}\right)^2
 \left(1-\frac{4\pi_C}{d}\right).
}
\tag{16}
$$
这只是普通乘法，不将左边的任一因子单独宣布为单位。它在 $m=0$、$D_s=0$、$E_s=0$ 及这些面的任意增厚上都有效。

## 5. 完全显示四个乘子，得到 ordinary 1

置
$$
W_s=\frac{B_mB_D^2B_E}{2c},
$$
$$
A_s=\left(1-\frac{\pi_B}{c}\right)
       \left(1+\frac{4\pi_B}{d}\right)^2,
$$
$$
\Lambda_s=
\left(\frac8d-\frac1c\right)
+\left(\frac{16}{d^2}-\frac8{cd}\right)\pi_B
-\frac{16}{cd^2}\pi_B^2.
\tag{17}
$$
完整展开即
$$
A_s=1+\pi_B\Lambda_s.
$$
把 (14) 乘 $W_s$，并用 (16)，得到
$$
\boxed{
1=\Omega_B\pi_B+\Omega_N\nu_B+
\Omega_E\varepsilon_B+\Omega_C\pi_C,
}
\tag{18}
$$
其中四个乘子明确为
$$
\boxed{\begin{aligned}
\Omega_B&=
W_s\{cE_s+2m(3m-1)\}-\Lambda_s,\\
\Omega_N&=-2W_s m(3m-1),\\
\Omega_E&=W_s(3m-1)(2m^2-c),\\
\Omega_C&=\frac{4A_s}{d}.
\end{aligned}}
\tag{19}
$$
验证的最后一步只是
$$
W_s(2cmD_s^2E_s)
=A_s\left(1-\frac{4\pi_C}{d}\right)
=1+\pi_B\Lambda_s-\frac{4A_s}{d}\pi_C.
$$
因此 (18) 是完整系数恒等式，不是从“四头没有公共几何零点”援引的存在性结论。

新乘子的分母只有旧 $c,d$ 和非零有理常数；把 (7) 代入之后再出现的分母仍只有旧 $u,T$。没有任何最高系数、resultant、norm、$m$、$D_s$ 或 $E_s$ 的逆。清这些旧分母即得到一个真实旧单位正幂的普通返回。

## 6. 真正首一 t³ 的完整原来源

以 (19) 定义同一个多项式
$$
\boxed{\begin{aligned}
q_t(t)={}&
2\Omega_B\,\overline P_B
+4\Omega_N\,\overline N_B
+\Omega_E\,t\,\overline E_B\\
&+2\Omega_C(\overline P_C-k^3P_0).
\end{aligned}}
\tag{20}
$$
四个乘子属于 $\mathcal R$，与 $t$ 无关。式 (8)、(11)、(18) 因而严格给
$$
\boxed{q_t=t^3+a_2t^2+a_1t+a_0\quad(a_i\in\mathcal R).}
\tag{21}
$$
完整低次系数就是 (20) 的普通系数；没有截掉原 $N_B$ 的低次项。这里的 $a_i$ 是首一式系数，与原已经设为零的 trace 权 $a$ 区分。

为明确 (20) 对未恢复原式的标签，对任一原多项式 $F(A,z,H,t)$ 按固定顺序 $A,z,H$ 定义
$$
Q_A^F=\frac{F(A,z,H,t)-F(A_*,z,H,t)}{A-A_*},
$$
$$
Q_z^F=\frac{F(A_*,z,H,t)-F(A_*,z_*,H,t)}{z-z_*},
$$
$$
Q_H^F=\frac{F(A_*,z_*,H,t)-F(A_*,z_*,H_*,t)}{H-H_*}.
$$
这些都是普通多项式除法，故
$$
F-\overline F=R_AQ_A^F+R_zQ_z^F+R_HQ_H^F.
\tag{22}
$$
把 (22) 对 (20) 的四原值逐项代入，再用 (5)，即得 $q_t$ 对原
$$
P_B,\ N_B,\ E_B,\ P_C-k^3P_0,\ E_0,\ F_N,\ F_P,\ M_1
$$
的完整普通组合。若进一步用 (3) 的参数 DAG，仅按已有三矩差商继续回原 $M_1,M_2,M_3$；不丢参数误差。

所以 (21) 是原理想中的真首一多项式，不是先在系数泛域归一化的方程。

## 7. 全九原值的精确理想替代

在 (5) 的同点恢复后，原十二值剩下九个完整原值：
$$
\mathcal F=
\left(
E_1,E_B,E_C,F_1,P_B,N_B,
P_C-k^3P_0,\ N_C-\lambda k^2P_0,\ N(V)
\right).
\tag{23}
$$
$F_1=N_1-2\lambda wP_0$，$V=(1,w,0,k)$；true-dual 的 $E_1$ 始终为
$$
2\tau(g_0g_1)-2\tau(\mathbf d g_1)-4u\tau(g_1)+2F\tau(g_1).
$$
在整个未额外施加 $\mathcal H=0$ 的模型中，完整 $N(V)$ 也保留它的常数项及一次 $t$ 头。没有倒该头或只保它的一部分。

对 (23) 的每个同点值作唯一的普通首一除法
$$
\overline{\mathcal F_i}=Q_i(t)q_t(t)+R_i(t),
\qquad \deg_tR_i\le2.
\tag{24}
$$
由 (20) 知 $q_t$ 已属于全部九值的原理想，故双向等式为
$$
\boxed{
(\overline{\mathcal F_1},\ldots,\overline{\mathcal F_9})
=(q_t,R_1,\ldots,R_9).
}
\tag{25}
$$
(24) 给反向标签，(20)、(22) 给正向标签。没有因为某个最高系数或某个余式恰为零，就遗失其原条件。

式 (25) 也不要求九个余式中恰有多少个非零。全部九个都按定义保留，三次原值、二次原值、完整 NV 与真双点原式处于同一个 $t$ 上。

## 8. 自由三元环境中的完整二十七列

取
$$
\mathcal A_t=\mathcal R[t]/(q_t).
$$
因为 (21) 真首一，$\mathcal A_t$ 在任意、可能非约化的 $\mathcal R$ 上自由三元，基为 $(1,t,t^2)$。乘 $t$ 的实际矩阵是
$$
X_t=
\begin{pmatrix}
0&0&-a_0\\
1&0&-a_1\\
0&1&-a_2
\end{pmatrix},
\qquad X_t^3+a_2X_t^2+a_1X_t+a_0I=0.
\tag{26}
$$
令 $\rho_i=\operatorname{Coeff}_{1,t,t^2}R_i$。整个原余式理想的模呈示为
$$
\boxed{
\mathcal C=
(\rho_1,X_t\rho_1,X_t^2\rho_1,\ldots,
 \rho_9,X_t\rho_9,X_t^2\rho_9)
\quad\text{共 }3\times27\text{ 列}.
}
\tag{27}
$$
理由是任一乘子先按首一 $q_t$ 除到次数小于三；(26) 确保再乘 $t$ 的全部高次闭合。每列通过 (24)、(20)、(22) 返回对应九原值、恢复原式和原三矩。

因此
$$
\operatorname{coker}\mathcal C
\cong\mathcal A_t/(R_1,\ldots,R_9)
$$
作为 $\mathcal R$ 模是真正的完整呈示。它不等于宣称最终商自由，也不将最大子式、Fitting 理想与 annihilator 交换使用。

依赖 $t$ 的原 $A,r,t,J_B,\Theta$ 等单位像在这个真实商中继续保留。局部化后的整个系数族可能不再是原未定位基环上的有限自由模；本篇只称 (26) 的环境自由三元和 (27) 的原理想完整。对每个已经固定的全部基参数，局部化与继续取商不会把原三维纤维变大。

## 9. 与已刊 Hcal=0 有限核心的关系

本篇的首一 $t^3$ 不要求 $\mathcal H=0$，不使用 $\mathcal K$ 或 $\mathcal L$ 的条件单位。因此它可直接用于当前整个 $v\ne0$ 剩余图。

在另行已刊的 $\mathcal H=0$ 面上，保留该面的固定非零必要纯权 $\mathscr R(k)$、真首一 $u^4$、完整 $\mathcal J$ 及全部原单位像。此时权环和 $u$ 环境已经是有限 Artin 环；(21) 直接给其上的自由三元环境，无需再按 $P_B$ 的实际三次/二次头分图。此前 $\le12\deg\mathscr R\le2400$ 的有限系数核心界仍成立，原重数不变。

这只是把已刊有限模型的 $t$ 环境升级为全局普通首一模型，不把必要 $\mathscr R$ 变成排空证书，也不重新计算其系数或因式。若将来组织新的完整有限原输入，必须保同一点的全部 (23)、全部原标签及实际几何单位像；本篇没有启动该运行。

## 10. 原 weighted dual trace 的准确来源

作为后继真正原关系，完整节点 trace 是
$$
\mathcal W=
P_1+bP_B+cP_C-2(N_1+bN_B+cN_C).
$$
它有未约化原身份
$$
\boxed{\begin{aligned}
\mathcal W={}&F_P-2F_1+bP_B-2bN_B\\
&+c(P_C-k^3P_0)-2c(N_C-\lambda k^2P_0)
+P_0(M_3-2\lambda M_2).
\end{aligned}}
\tag{28}
$$
特别第一项用真实 dual jet $P_1,N_1$，不以简单行平方替代。

另有同一原模型中的谱记号无关恒等式
$$
\boxed{
2N_1-4(r-s)N(g_0)-A E_0
=(ps-qr)(uA+Bd\,t).
}
\tag{29}
$$
它可由完整 dual $N_1$ 普通身份与
$P_1=\frac32\{Bd(r-s)-TA\}$ 逐项消去 $\lambda$ 后直接得到。式 (28)、(29) 保留为真实原来源；本篇没有宣称已对 $\mathcal W$ 得到新的整体因式或由它证明全图空。

本篇新增的完成结果是 (18) 的四最高系数 ordinary 单位、(20)–(22) 的真原首一 $t^3$、以及 (25)–(27) 的完整九原呈示。没有数学执行，没有重放已完成 $v=0$ 八值源，没有拆列或更换算法续算任何旧冻结目标。完整物理最高/二阶多项式、真实位置及 $U_0$ 尺度始终保留。
