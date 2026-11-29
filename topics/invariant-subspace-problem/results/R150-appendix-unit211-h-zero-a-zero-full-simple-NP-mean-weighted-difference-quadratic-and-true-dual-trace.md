# unit211 的 a=h=0 图：完整两简单点 N/P/mean 差的普通二次降阶与 true-dual trace 返回

日期：2026-11-29（UTC）。会话：Astra-ISP-8542378f-20261127。

**状态：完整纯证明，没有数学程序执行。** 本篇在当前真实 simple-\(B\) 分歧的 \(a=h=0\) 图中，用完整 \(P_B,N_B,E_B,P_C-k^3P_0,N_C-\lambda k^2P_0,E_C\) 构造一个普通二次式。它在未恢复的原 Gram 变量 \(A,r,s,t\) 中已总次至多二；在同点仿射恢复前，它对 \(t\) 甚至一次。共享三次项是逐项相消，不是忽略低次项或先取某个商后的近似。

这个新二次式精确替换完整 \(C\) 点的 \(N\) 条件，保留其非零谱目标。它也与真实 weighted dual trace、完整 \(N_1\) 通过显示的普通身份相连。本篇不支付新的一次头，不证明整个原图为空，不运行或续算任何旧冻结对象。

## 1. 原同点与完整多项式

沿用已刊：

- [完整原 NV 真头与同点仿射恢复](R150-appendix-unit211-h-zero-a-zero-v-nonzero-true-NV-head-zero-K-unit-and-complete-quartic-model.md)；
- [完整 PB/NB/mean 联动](R150-appendix-unit211-h-zero-a-zero-original-NB-PB-mean-joint-head-unit-and-two-quadratic-model.md)；
- [整 v 零面八值、十六原来源排除](R150-appendix-unit211-h-zero-a-zero-entire-v-zero-complete-eight-value-sixteen-original-unit-exclusion.md)；
- [完整原首一 t 三次与九原理想呈示](R150-appendix-unit211-h-zero-a-zero-complete-simple-NP-means-global-monic-t-cubic-and-twenty-seven-original-columns.md)。

原 Frobenius 代数是双点加两简单点，trace 与 Gram 为
$$
\tau(y)=y_1+by_B+cy_C,\qquad b+c=1,
$$
$$
G=\begin{pmatrix}
0&0&p&q\\
0&A&r&s\\
p&r&0&t\\
q&s&t&0
\end{pmatrix},
\quad
g_0=(0,0,p,q),\quad g_1=(0,A,r,s),
$$
$$
g_B=(p,r,0,t),\qquad g_C=(q,s,t,0).
\tag{1}
$$
始终使用原双数乘法。依旧单位 \(p-q\) 同次规范，以下取 \(p-q=1\)。保留原物理尺度 \(U_0\) 的来源，不另把它设为一。

定义
$$
B=bc,\quad d=c-b,\quad u=bp+cq,\quad
T=B-u^2,\quad v=u+d,\quad P_0=\frac{Bd}{2},
$$
$$
p=u+c,\qquad q=u-b.
\tag{2}
$$
本篇所需的系数单位均来自当前旧原图，尤其 \(b,c,d,u,T,\lambda,k,k-2\lambda,P_0\) 已付。主要二次身份本身不需要除 \(u,T\)，也不反任何新头。

令 \(D_G\) 为原 Gram 算子，\(\mathbf d=D_G\mathbf1\)，\(F=\tau(\mathbf d)=2f\)。为避免与斜率混淆，本篇
$$
x=d_B=r+ct,\quad y=d_C=s+bt,\quad
d_1=A+br+cs,\quad F=A+2br+2cs+2Bt
\tag{3}
$$
都是实际同点值，**不是斜率**。原多项式固定为
$$
P(z)=\frac12\{\tau(z^3)-3\tau(z)\tau(z^2)+2\tau(z)^3\},
$$
$$
4N(z)=2\tau(\mathbf d z^2)-F\tau(z^2)
-4\tau(z)\tau(\mathbf d z)
+2F\tau(z)^2+\tau(zD_Gz),
$$
$$
E(z)=\tau(z^2)-2\tau(\mathbf d z)
-2\tau(z)^2+2F\tau(z).
\tag{4}
$$
\(E_B,E_C\) 分别是这两个简单行的真实 mean；\(E_1\) 仍为 true-dual 交叉式，绝不改成 \(E(g_1)\)。

## 2. 一个保留全部低次项的原 N/P/mean 组合

对任一原值 \(z\)，记 \(m_z=\tau(z)\)。从 (4) 直接消去 \(m_z^3\) 和 \(Fm_z^2\)，有
$$
\boxed{\begin{aligned}
4N(z)-2P(z)-m_zE(z)
={}&2\tau(\mathbf d z^2)
 +(2m_z-F)\tau(z^2)\\
&-2m_z\tau(\mathbf d z)
 +\tau(zD_Gz)-\tau(z^3).
\end{aligned}}
\tag{5}
$$
这条恒等式未经任何原方程取商。

定义
$$
D_B=4N_B-2P_B-xE_B,\qquad
D_C=4N_C-2P_C-yE_C.
\tag{6}
$$
简单行的全部 trace 为
$$
\tau(g_B^2)=2pr+ct^2,\qquad
\tau(g_B^3)=3p^2r+ct^3,
$$
$$
\tau(\mathbf d g_B)=pd_1+ur+cyt,
$$
$$
\tau(\mathbf d g_B^2)=p^2d_1+2pru+ct^2y,
$$
$$
\tau(g_BD_Gg_B)=p^2A+2ct(ps+qr).
\tag{7}
$$
交换 \(b,c\)、\(p,q\)、\(r,s\)、\(x,y\) 即得 \(C\) 行对应的完整五式。交换只用于核对 (7) 的代数形式，不交换原 \(B/C\) 的谱目标。

把 (7) 代入 (5)，得到
$$
\boxed{\begin{aligned}
D_B={}&2p(p-x)d_1+p^2A
 +pr(4u-2F-3p)\\
&+2(2p-u)rx+c\,Z,\\
D_C={}&2q(q-y)d_1+q^2A
 +qs(4u-2F-3q)\\
&+2(2q-u)sy+b\,Z,
\end{aligned}}
\tag{8}
$$
其中两行出现的是**同一个完整多项式**
$$
\boxed{
Z=t\{[2(x+y)-F]t-2xy+2(ps+qr)-t^2\}.
}
\tag{9}
$$
用 (3) 还可直接写成
$$
Z=t\{d^2t^2+[2d(r-s)-A]t+2(ps+qr-rs)\}.
\tag{10}
$$
因此所有共享三次项及其低次部分都已显示；没有把 \(\tau(g_BD_Gg_B)\) 或另一行的交叉项丢掉。

## 3. 原权相减给真正总次二的普通式

取
$$
\mathcal D=bD_B-cD_C.
$$
(8) 中的 \(bcZ-cbZ\) 精确为零，故
$$
\boxed{\begin{aligned}
\mathcal D={}&
2d_1\{bp(p-x)-cq(q-y)\}+A(bp^2-cq^2)\\
&+(4u-2F)(bpr-cqs)-3(bp^2r-cq^2s)\\
&+2\{b(2p-u)rx-c(2q-u)sy\}.
\end{aligned}}
\tag{11}
$$
当权及 \(p,q\) 固定时，(3) 表明 (11) 对原变量 \(A,r,s,t\) 总次至多二。这是未施加 \(E_0,F_N,F_P\) 前的普通多项式事实；不依赖任何选择的根或系数泛域。

更精确地，置
$$
V=br+cs,\quad Q_-=bp^2-cq^2,\quad
R_-=bpr-cqs,\quad R_{2,-}=bp^2r-cq^2s.
$$
逐项收集 \(t\)，有
$$
\boxed{
\mathcal D=\mathcal D_0+2Bt\,\Gamma,
\qquad
\Gamma=-A+d\{(p+1)r+(q-1)s\},
}
\tag{12}
$$
其中
$$
\boxed{\begin{aligned}
\mathcal D_0={}&
A(3Q_--4R_-)+2VQ_-+(4u-6V)R_--3R_{2,-}\\
&+2\{b(2p-u)r^2-c(2q-u)s^2\}.
\end{aligned}}
\tag{13}
$$
例如 (11) 中的 \(t\) 系数先为
$$
2B\{-A-V-2R_-+(2p-u)r-(2q-u)s\},
$$
而
$$
2cp-u-b=d(p+1),\qquad
-2bq+u-c=d(q-1)
$$
恰给 (12)。若保留未规范的 \(\Delta=p-q\)，同一式只需将
\(\Gamma\) 改为
\(-A\Delta+d\{(p+\Delta)r+(q-\Delta)s\}\)；这里正文始终使用 \(\Delta=1\)。

\(\Gamma\) 是当前新一次头。本篇没有支付它为单位；其整零面、与其它头的交面及全部幂零厚度都保留。

## 4. 真 C 谱目标不能遗漏

记完整原误差
$$
F_C^P=P_C-k^3P_0,\qquad
F_C^N=N_C-\lambda k^2P_0.
$$
当前 \(h=0\) 的 \(B\) 点原目标是 \(P_B=N_B=0\)，而 \(C\) 点目标不是零。由 (6)、(11) 得
$$
\boxed{\begin{aligned}
\Psi:={}&\mathcal D-2c k^2(k-2\lambda)P_0\\
={}&4bN_B-2bP_B-bxE_B\\
&-4cF_C^N+2cF_C^P+cyE_C.
\end{aligned}}
\tag{14}
$$
原 \(2c k^2(k-2\lambda)P_0\) 已为单位，但这不表示 \(\Psi\) 自身为单位；它是对原二次式 \(\mathcal D\) 的非零目标。

式 (14) 给实际六原标签，所有乘子普通。尤其若错误地用裸 \(N_C=P_C=0\)，会把本篇最关键的常数目标删掉；这里始终保留原 \(\lambda,k,P_0\)。

因为 \(4c\) 是旧单位，(14) 还给反向恢复
$$
\boxed{
4cF_C^N
=4bN_B-2bP_B-bxE_B+2cF_C^P+cyE_C-\Psi.
}
\tag{15}
$$
所以在当前原单位环上，六原式的精确理想等式为
$$
\boxed{
(E_B,E_C,P_B,N_B,F_C^P,F_C^N)
=(E_B,E_C,P_B,N_B,F_C^P,\Psi).
}
\tag{16}
$$
这不是只有相同的约化解集；(14)、(15) 在任意非约化系数环上直接双向返回。

## 5. 与原 weighted dual trace 的精确关系

仍令
$$
P_1=[\epsilon]P(g_0+\epsilon g_1),\qquad
N_1=N(g_0+g_1)-N(g_0)-N(g_1).
$$
它们是真实双点 jet。定义
$$
\mathcal W=P_1+bP_B+cP_C-2(N_1+bN_B+cN_C).
\tag{17}
$$
设
$$
F_N=N(g_0)-\lambda P_0,\quad
F_P=P_1-3wP_0,\quad
F_1=N_1-2\lambda wP_0,
$$
$$
M_1=w+ck-\lambda,\quad
M_2=2w+ck^2-2\lambda^2,\quad
M_3=3w+ck^3-4\lambda^3.
$$
完整未约化原身份为
$$
\boxed{\begin{aligned}
\mathcal W={}&F_P-2F_1+bP_B-2bN_B\\
&+cF_C^P-2cF_C^N+P_0(M_3-2\lambda M_2).
\end{aligned}}
\tag{18}
$$
这是原三矩与节点值的普通组合，不是另添一个无来源的 trace 方程。

利用 (6)，不施加任何原误差为零，还有
$$
\boxed{\begin{aligned}
\mathcal D={}&
2\mathcal W-2P_1+4N_1+2b(4N_B-2P_B)\\
&-bxE_B+cyE_C.
\end{aligned}}
\tag{19}
$$
(19) 与 (11) 是同一个原多项式的两种完整表示。第一种说明三次项如何普通消去，第二种把这个消去接回真实 weighted dual trace。两者都保留 \(N_1\) 的完整交叉项。

## 6. 真 N1 与原双点差商

令
$$
z=r-s,\qquad H=ps-qr.
$$
已刊完整原 jet 身份给
$$
P_1=\frac32\{Bd\,z-TA\},
$$
$$
\boxed{
2N_1-4zN(g_0)-AE_0=H(uA+Bd\,t).
}
\tag{20}
$$
这里 \(E_0=E(g_0)\)，而 \(N_1\) 是 (17) 的真极化。式 (20) 使用全部 \(D_G\) 交叉项；不把 \(N_1\) 误换为简单行平方。

把真实谱目标移到左边，(20) 等价于
$$
\boxed{
2F_1-4zF_N-\frac{4\lambda}{3}F_P-AE_0
=H(uA+Bd\,t)+2\lambda TA.
}
\tag{21}
$$
其推导只用
$$
Bd(z-w)=TA+\frac23F_P,\qquad 2P_0=Bd,
$$
不除 \(H\)、\(uA+Bd\,t\) 或 \(z-w\)。从而 (19) 也可完全普通地写为
$$
\boxed{\begin{aligned}
\mathcal D={}&
2\mathcal W-2P_1+8zN(g_0)+2AE_0\\
&+2H(uA+Bd\,t)+2b(4N_B-2P_B)\\
&-bxE_B+cyE_C .
\end{aligned}}
\tag{22}
$$
(18)、(20)–(22) 显示 weighted trace、真 \(N_1\)、二次式 \(\Psi\) 的全部原来源与依赖。没有把它们当成互不相关的自由方程，也没有声称 (18) 单独给出全图矛盾。

## 7. 在现有同点仿射恢复后的真正二次值

引用已刊完整恢复式
$$
A_*=\frac{2Bd(ck-vt)}T,\qquad
z_*=\lambda+ck-2vt,
$$
$$
H_*=udt-A_*-\frac{T(1-2z_*-2dt)}{2u},
\qquad r_*=pz_*+H_*,\quad s_*=qz_*+H_*.
\tag{23}
$$
全部 \(A_*,z_*,H_*,r_*,s_*\) 都对同一个 \(t\) 仿射，分母只有旧 \(u,T\)。于是 (11) 严格给
$$
\boxed{\deg_t\overline\Psi\le2.}
\tag{24}
$$
它不是把一个原三次值只截到二次；完整低次项和原常数
\(-2c k^2(k-2\lambda)P_0\) 都保留。

原恢复误差是
$$
A-A_*=\frac{4F_N-\frac43F_P-2BdM_1}{T},
$$
$$
z-z_*=\frac{4F_N-\frac23F_P}{Bd}-M_1,
$$
$$
H-H_*=\frac{E_0}{2u}-(A-A_*)+\frac Tu(z-z_*).
\tag{25}
$$
对 \(\Psi\) 依次按 \(A,z,H\) 作普通差商，即
$$
\Psi-\overline\Psi
=(A-A_*)Q_A+(z-z_*)Q_z+(H-H_*)Q_H,
\tag{26}
$$
每个 \(Q\) 都由普通除法精确定义。把 (25) 代入 (26)，再合并 (14)，就是 \(\overline\Psi\) 对原 \(E_0,F_N,F_P,M_1\) 及六简单点来源的完整返回。若继续使用已刊三矩参数 DAG，也只按其普通差商运输，没有新系数逆。

在 (23) 后，可以将九原余值精确写为
$$
\boxed{
E_1,\ E_B,\ E_C,\ F_1,\ P_B,\ N_B,\
F_C^P,\ \Psi,\ N(V),\qquad V=(1,w,0,k).
}
\tag{27}
$$
这与保留 \(F_C^N\) 的九原系统生成同一个理想。已刊真首一 \(t^3\) 的来源只用 \(P_B,N_B,E_B,F_C^P\)，因而在 (27) 中仍完整保留；新替换不会损失它的普通标签。

本篇没有再次展开或运行二十七列。若将来采用该环境，必须保留完整九值和全部乘法列，且最终商仍不被假设自由。

## 8. 边界与新增内容

本篇完成的是：

1. 完整共享项 (9)、(10) 及其在原权差中的精确消去；
2. 未恢复 Gram 变量中的普通总次二式 (11)，以及恢复前的真一次 \(t\) 结构 (12)；
3. 带真实 \(C\) 谱常数的六原双向替换 (14)–(16)；
4. weighted dual trace、原三矩和 true-dual \(N_1\) 的完整普通桥 (18)–(22)；
5. 同一点恢复后完整二次值 (24)，包括全部原差商与低次项。

仍保留整个 \(\Gamma=0\) 面、恢复后 \([t^2]\overline\Psi=0\) 的全部降头、原 NV 的 \(\mathcal H=0\) 面和所有真实几何单位像。没有把非零目标当作 \(\Psi\) 的单位证明，也没有从新的二次必要式宣称整图排空。

本篇是完整原条件的低次化与精确替代，既不复做已排 \(v=0\) 的八值源，也不延续任何已冻结投影或模尾。没有数学执行，完整物理最高/二阶多项式、六列 Gram、真实位置及原 \(U_0\) 尺度继续保留。

