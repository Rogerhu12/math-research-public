# unit211 的 a=h=0 图：已付 v 单位后的三个真二次头、全局首一 t² 与完整九原十八列

日期：2026-11-29（UTC）。会话：Astra-ISP-8542378f-20261127。

**状态：完整纯证明，没有数学程序执行。** 当前真实 \(a=h=0\) 原图的整 \(v=0\) 面已由唯一实际八值、十六原返回排除。本篇使用这一已经支付的 \(v\) 单位，从完整 \(E_B,E_C,F_1\) 的三个二次头直接构造 ordinary \(1\)，继而得到整个余图上的真首一 \(t^2\)。

全部新乘子只反旧原支持，不反任何二次头或它们的因子。随后保留同一点的全部九原条件及十八个乘法列。自由二元的是首一环境；最终原商不被假设自由。本篇不证明整图空，不运行首一三次、十八列或任何已冻结目标。

## 1. 原环与已付支持

引用：

- [整 v 零面八值、十六原来源的实际排除](R150-appendix-unit211-h-zero-a-zero-entire-v-zero-complete-eight-value-sixteen-original-unit-exclusion.md)；
- [完整 NV 真头及同点仿射恢复](R150-appendix-unit211-h-zero-a-zero-v-nonzero-true-NV-head-zero-K-unit-and-complete-quartic-model.md)；
- [完整两简单点 N/P/mean 差与 true-dual trace](R150-appendix-unit211-h-zero-a-zero-full-simple-NP-mean-weighted-difference-quadratic-and-true-dual-trace.md)；
- [原首一 t 三次及完整九原呈示](R150-appendix-unit211-h-zero-a-zero-complete-simple-NP-means-global-monic-t-cubic-and-twenty-seven-original-columns.md)；
- [NV 头零面非零纯权支持与有限核心](R150-appendix-unit211-h-zero-a-zero-true-NV-head-zero-nonzero-weight-support-and-PB-four-coefficient-finite-core.md)。

原 trace、Gram 与真实行仍为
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
\quad g_0=(0,0,p,q),\quad g_1=(0,A,r,s),
$$
$$
g_B=(p,r,0,t),\qquad g_C=(q,s,t,0).
\tag{1}
$$
以旧单位 \(p-q\) 同次规范全部 Gram 坐标，以下取 \(p-q=1\)。原 \(U_0\) 的真实尺度来源仍保留。

定义
$$
B=bc,\quad d=c-b,\quad u=bp+cq,\quad
p=u+c,\quad q=u-b,
$$
$$
T=B-u^2,\quad v=u+d,\quad P_0=\frac{Bd}{2}.
\tag{2}
$$
本篇只反当前原来源已付的
$$
b,\ c,\ d,\ u,\ T,\ v,\ p,\ q
\tag{3}
$$
及非零有理常数。特别 \(v\) 使用上述实际排除的结论；没有从一个尚未运行的候选源预借单位。

为避免与原 Gram 坐标 \(s\) 重名，另记
$$
S=p+q=2u+d,\qquad R=pq,\qquad D=T-2uv.
\tag{4}
$$
这里 \(D\) 仅为本篇显示的二次头因子，**不被反演**。同理，下面 \(h_1\) 是 \(H_*(t)\) 的斜率，不是原 \(h=0\) 的节点坐标，也不预付其单位。

由 (2)、(4) 有普通恒等式
$$
d^2+4B=1,\quad R=uv-B,\quad
R+uS=-D,\quad S+d=2v,\quad S^2-4R=1.
\tag{5}
$$

## 2. 完整原误差和同一仿射恢复

使用完整原
$$
P(y)=\frac12\{\tau(y^3)-3\tau(y)\tau(y^2)+2\tau(y)^3\},
$$
$$
4N(y)=2\tau(\mathbf d y^2)-F\tau(y^2)
-4\tau(y)\tau(\mathbf d y)
+2F\tau(y)^2+\tau(yD_Gy),
\quad F=\tau(\mathbf d)=2f.
\tag{6}
$$
记真实 jet 和三条恢复误差
$$
P_1=[\epsilon]P(g_0+\epsilon g_1),\quad
N_1=N(g_0+g_1)-N(g_0)-N(g_1),
$$
$$
F_N=N(g_0)-\lambda P_0,\quad
F_P=P_1-3wP_0,\quad
F_1=N_1-2\lambda wP_0.
\tag{7}
$$
这里 \(N_1\) 始终是完整双点极化。

原三矩为
$$
M_1=w+ck-\lambda,\quad
M_2=2w+ck^2-2\lambda^2,\quad
M_3=3w+ck^3-4\lambda^3.
\tag{8}
$$
可保留它们为基环原关系；若进一步采用已刊参数 DAG，必须按该 DAG 的普通差商返回三个 \(M_i\)。

令 \(C=ck\)、\(z=r-s\)、\(H=ps-qr\)。已付的完整同点恢复为
$$
A_*(t)=\frac{2Bd(C-vt)}T,\qquad
z_*(t)=\lambda+C-2vt,
$$
$$
H_*(t)=udt-A_*(t)-\frac{T(1-2z_*(t)-2dt)}{2u},
$$
$$
r_*(t)=pz_*(t)+H_*(t),\qquad
s_*(t)=qz_*(t)+H_*(t).
\tag{9}
$$
其未取商来源准确是
$$
A-A_*=\frac{4F_N-\frac43F_P-2BdM_1}{T},
$$
$$
z-z_*=\frac{4F_N-\frac23F_P}{Bd}-M_1,
$$
$$
H-H_*=\frac{E_0}{2u}-(A-A_*)+\frac Tu(z-z_*).
\tag{10}
$$
所有 (9) 在同一个 \(t\) 上仿射；没有自由化 Gram 或另选节点。

## 3. 仅作为斜率的 m、n、φ、W 与 h1

横线表示 (9) 的同点代入。定义
$$
m=[t]\overline d_B,\qquad
n=[t]\overline d_C,\qquad
\varphi=[t]\overline F,\qquad
W=bm+cn,
$$
$$
\delta_1=[t]\overline d_1,\qquad
a_1=[t]A_*,\qquad h_1=[t]H_*.
\tag{11}
$$
**本节这些符号都是斜率。** 特别 \(m,n,W,\varphi\) 不表示原节点均值、原 \(m=\tau U\) 或实际 \(f\)。

原真实值满足
$$
d_B=r+ct,\quad d_C=s+bt,\quad
d_1=A+br+cs,\quad F=d_1+bd_B+cd_C.
$$
因此由 (9) 直接得到
$$
m-n=-S,\qquad m=W-cS,\qquad n=W+bS,
\qquad \varphi=W+\delta_1.
\tag{12}
$$
为显示 \(\delta_1\) 的原来源，原 \(E_0\) 完整式可写为
$$
E_0=T-2B(d_B-d_C)+2u d_1.
$$
(9) 使 \(E_0\) 精确为零，故其一次系数给
$$
\delta_1=-\frac{BS}{u}.
\tag{13}
$$
而原 \(P_1=\frac32(Bdz-TA)\) 与 (9) 给
$$
a_1=-\frac{2Bdv}{T},\qquad
W=\delta_1-a_1+2B=-\frac{BdD}{uT}.
\tag{14}
$$
最后 \(H=br+cs-uz\)，故
$$
\boxed{h_1=2R+W.}
\tag{15}
$$
(12)–(15) 是完整恢复的系数恒等式；没有将这些最高系数另添为原条件。

## 4. 三个完整原二次头

完整简单 mean 为
$$
E_B=\tau(g_B^2)-2\tau(\mathbf d g_B)-2d_B^2+2F d_B,
$$
及其 \(C\) 行对应式。原 \(\tau(g_B^2)=2pr+ct^2\)、
\(\tau(\mathbf d g_B)=pd_1+ur+cd_Ct\) 等全部 trace 给
$$
\boxed{\begin{aligned}
e_B:=[t^2]\overline E_B
&=c-2cn-2m^2+2\varphi m,\\
e_C:=[t^2]\overline E_C
&=b-2bm-2n^2+2\varphi n.
\end{aligned}}
\tag{16}
$$
\(\overline E_B,\overline E_C\) 的全部低次项仍保留。

第三个头来自真 \(N_1\)。已刊完整原恒等式为
$$
2N_1-4zN(g_0)-AE_0=H(uA+Bd\,t).
\tag{17}
$$
在 (9) 中 \(\overline E_0=0\)、\(\overline{N(g_0)}=\lambda P_0\)，所以
\(\overline F_1\) 至多二次，且
$$
\boxed{
\eta:=[t^2]\overline F_1
=\frac12h_1(ua_1+Bd)
=\frac{Bd}{2T}D h_1.
}
\tag{18}
$$
这里减去原目标 \(2\lambda wP_0\) 只改变常数项。式 (18) 不来自简单 \(g_1\) 平方，也没有丢掉 \(N_1\) 的交叉项。

因此本篇用于构造首一式的三个完整多项式
$$
\overline E_B,\quad \overline E_C,\quad \overline F_1
$$
都至多二次，且最高系数准确为 (16)、(18)。

## 5. 两个显示的 ordinary 单位组合

记
$$
e=\frac{e_B}{c}-\frac{e_C}{b}.
$$
把 (12)、(13) 代入 (16)，逐项相减得到
$$
e=\frac{2S}{u}\{SW+S(2B-du)-u\}.
$$
而
$$
S(2B-du)-u=-2dR,
$$
故
$$
\boxed{e=\frac{2S}{u}(SW-2dR).}
\tag{19}
$$

### 5.1 不反 D：与 e 的普通组合

用 (14) 和 \(R+uS=-D\)，由 (19) 得
$$
\boxed{
R^2=\frac{u^2}{4d}e-
D\left(R-\frac{BS^2}{2T}\right).
}
\tag{20}
$$
右边显示所有乘子，左边是原 \(p^2q^2\) 单位。定义
$$
\boxed{
\alpha_D=-\frac{R-\frac{BS^2}{2T}}{R^2},
\qquad
\beta_D=\frac{u^2}{4dR^2},
}
$$
于是
$$
\boxed{1=\alpha_DD+\beta_De.}
\tag{21}
$$
该式保留整个 \(D=0\) 面及全部厚度，没有把 \(D\) 当作先验单位。

### 5.2 不反 h1：与 e 的普通组合

由 (15)、\(S+d=2v\)，(19) 等价于
$$
e=\frac{2S^2}{u}h_1-\frac{8SvR}{u}.
$$
因而
$$
\boxed{
S=\frac{S^2}{4vR}h_1-\frac{u}{8vR}e.
}
\tag{22}
$$
这里只使用已经支付的 \(v,p,q,u\)，不反 \(S\)。

置
$$
K_h=-u^2S+\frac{2BR}{u}+2Bd.
\tag{23}
$$
从 (14)、(15) 和 (5) 还有完整普通身份
$$
\boxed{u^2=2Th_1-SK_h.}
\tag{24}
$$
一条直接核算是
$$
\begin{aligned}
2Th_1
&=4TR-\frac{2BdD}{u}\\
&=-4u^2R+\frac{2BSR}{u}+2BdS\\
&=u^2+S\left(-u^2S+\frac{2BR}{u}+2Bd\right).
\end{aligned}
$$
将 (22) 代入 (24)，定义
$$
\boxed{
\alpha_H=\frac{2T-\frac{K_hS^2}{4vR}}{u^2},
\qquad
\beta_H=\frac{K_h}{8uvR},
}
$$
即有
$$
\boxed{1=\alpha_Hh_1+\beta_He.}
\tag{25}
$$
因此整个 \(h_1=0\) 面也被原系数组合完整处理，没有反 \(h_1\) 或在该面选根。

## 6. 全部三个显式乘子

先在 (21) 的 \(\alpha_DD\) 项中代入 (25)，得
$$
1=\alpha_D\alpha_HD h_1+
(\beta_D+\alpha_DD\beta_H)e.
$$
令
$$
K_e=\beta_D+\alpha_DD\beta_H.
$$
用 (18) 与 \(e=e_B/c-e_C/b\)，于是三个乘子完全显示为
$$
\boxed{
\Omega_B=\frac{K_e}{c},\qquad
\Omega_C=-\frac{K_e}{b},\qquad
\Omega_1=\frac{2T\,\alpha_D\alpha_H}{Bd},
}
\tag{26}
$$
并满足精确恒等式
$$
\boxed{
1=\Omega_Be_B+\Omega_Ce_C+\Omega_1\eta.
}
\tag{27}
$$
这不是从“三头没有公共几何零点”诉诸存在性，而是显示的普通乘法返回。

检查 (20)–(26) 可见分母仅为 (3) 中旧单位的幂和非零有理常数。尤其没有
$$
D^{-1},\ h_1^{-1},\ S^{-1},\ e_B^{-1},\ e_C^{-1},\ \eta^{-1}
$$
或任何新范数、resultant 的逆。乘清这些已付旧分母，就得到一个旧单位正幂对三个真实最高系数的普通多项式组合。

式 (27) 只用于构造首一原多项式；没有把 \(e_B=e_C=\eta=0\) 另添为原方程。

## 7. 真首一 t² 及原恢复差商

以 (26) 定义完整多项式
$$
\boxed{
q_t(t)=\Omega_B\overline E_B
+\Omega_C\overline E_C
+\Omega_1\overline F_1.
}
\tag{28}
$$
三个乘子属于原系数环，与 \(t\) 无关。由 (16)、(18)、(27)，严格有
$$
\boxed{q_t=t^2+a_1^{\,q}t+a_0^{\,q}.}
\tag{29}
$$
全部低次系数按 (28) 定义；没有截掉任何真实 mean 或 \(N_1\) 项。系数 \(a_i^{\,q}\) 与原 \(A\) 的斜率 \(a_1\) 区分。

为返回未恢复原式，对 \(F=E_B,E_C,F_1\) 按固定 \(A,z,H\) 顺序定义普通差商：
$$
Q_A^F=\frac{F(A,z,H,t)-F(A_*,z,H,t)}{A-A_*},
$$
$$
Q_z^F=\frac{F(A_*,z,H,t)-F(A_*,z_*,H,t)}{z-z_*},
$$
$$
Q_H^F=\frac{F(A_*,z_*,H,t)-F(A_*,z_*,H_*,t)}{H-H_*}.
$$
则
$$
F-\overline F=(A-A_*)Q_A^F+(z-z_*)Q_z^F+(H-H_*)Q_H^F.
\tag{30}
$$
把 (30) 代入 (28)，再使用 (10)，即给 \(q_t\) 对
$$
E_B,\ E_C,\ F_1,\ E_0,\ F_N,\ F_P,\ M_1
$$
的完整普通组合。原三矩参数 DAG 的误差继续返回 \(M_1,M_2,M_3\)，不把参数恒等式当作无来源定义。

因此 (29) 是完整原理想中的真首一二次式，适用于整个当前 \(v\) 单位余图，不仅某个头非零开图。

## 8. 完整九原理想的精确替代

同点恢复后的全部九原值保持为
$$
\mathcal F=
\left(
E_1,E_B,E_C,F_1,P_B,N_B,
P_C-k^3P_0,\ N_C-\lambda k^2P_0,\ N(V)
\right),
\quad V=(1,w,0,k).
\tag{31}
$$
其中 true-dual
$$
E_1=2\tau(g_0g_1)-2\tau(\mathbf d g_1)
-4u\tau(g_1)+2F\tau(g_1)
$$
始终保留。完整 \(NV\) 包括其一次头、常数项和原值；没有将它替成某个必要投影。

对每个同点完整值作唯一普通首一除法
$$
\overline{\mathcal F_i}=Q_iq_t+R_i,\qquad \deg_tR_i\le1.
\tag{32}
$$
由 (28) 的原组合，双向精确理想等式为
$$
\boxed{
(\overline{\mathcal F_1},\ldots,\overline{\mathcal F_9})
=(q_t,R_1,\ldots,R_9).
}
\tag{33}
$$
即使某余式或某余式的一次头为零，仍按完整定义保留，不选择一个子集充当全部原理想。

若采用前篇的 \(\Psi\) 替代 \(N_C-\lambda k^2P_0\)，先按该篇显示的 \(4c\) 单位双向身份运输即可；这并不改变 (33) 的完整原条件。本篇不需要该替换才能证明首一二次。

## 9. 自由二元环境中的完整十八列

令 \(\mathcal R\) 为上述保原三矩、旧系数单位和可能非约化关系的基环，取
$$
\mathcal A_t=\mathcal R[t]/(q_t).
$$
因为 (29) 真首一，\(\mathcal A_t\) 在 \(\mathcal R\) 上自由二元，基为 \((1,t)\)。乘 \(t\) 的实际矩阵为
$$
X_t=
\begin{pmatrix}0&-a_0^{\,q}\\1&-a_1^{\,q}\end{pmatrix},
\qquad
X_t^2+a_1^{\,q}X_t+a_0^{\,q}I=0.
\tag{34}
$$
若 \(\rho_i=\operatorname{Coeff}_{1,t}R_i\)，完整原余式理想的模列为
$$
\boxed{
\mathcal C=
(\rho_1,X_t\rho_1,\ldots,\rho_9,X_t\rho_9)
\quad\text{全部 }2\times18\text{ 列}.
}
\tag{35}
$$
每个乘子先按首一 \(q_t\) 除到次数小于二；(34) 保全部高次乘法闭合。因此
$$
\operatorname{coker}\mathcal C
\cong\mathcal A_t/(R_1,\ldots,R_9)
$$
作为 \(\mathcal R\) 模准确成立。每列通过 (32)、(28)、(30)、(10) 回原九值、三个恢复条件和三矩 DAG。

这里未实际展开或运行十八列。最终商不被称为自由二元，也不将 Fitting 理想当作 annihilator。依赖 \(t\) 的实际几何单位像在原商中继续局部化；这种局部化不会自动使整个系数族成为原基环上的有限自由族。

固定全部基参数后的原纤维是二维环境的继续取商及局部化，所以长度至多二，包含全部重复根和非约化厚度。

## 10. 已刊 Hcal=0 有限核心的严格加强

在另行已刊的完整 \(NV\) 头零面，保持那个固定非零必要纯权
\(\mathscr R(k)\)、\(\deg\mathscr R\le200\)、真首一 \(u^4\)、完整 \(\mathcal J\) 和全部原单位像。没有重新计算 \(\mathscr R\) 的系数、因式或伴随。

其有限 Artin 权环长度至多 \(\deg\mathscr R\)；原 \(u\) 的首一四次环境长度至多 \(4\deg\mathscr R\)。本篇 (29) 再给自由二元环境，故完整同点系数核心严格满足
$$
\boxed{
\operatorname{length}\le8\deg\mathscr R\le1600.
}
\tag{36}
$$
继续加原 \(\mathcal J\)、其余八值及全部实际几何单位像，只会取商或删除 Artin 分量，不增加长度。整个 \(\mathscr R\) 的原重数都保留，不选择几何嵌入。

这个界只针对已定义的规范系数核心，不是整个物理临界概形长度；真实位置、原 \(U_0\) 尺度及完整最高/二阶多项式仍须满足。原 \(\mathcal H=0\) 面尚未由本篇排空。

本篇新增的核心结论是 (27) 的三个真实二次头 ordinary 单位、(28)–(30) 的全局真首一 \(t^2\)、以及 (33)–(35) 的完整九原十八列。所有新头零面和物理边界均保留。没有数学程序执行，没有为比较旧三次而重算任何对象，也没有改变、拆分或继续任何已冻结尾。
