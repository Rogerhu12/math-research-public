# R150：三邻仿射 D 列在 d=-1/2 整面上的全部 mean 单参数恢复

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29（UTC）。

**状态：已证明原来源恢复，尚未排空本面。** 在同一三邻、$m\ne0$、完整活动 $K_4$ 原图的仿射 D 列面上，本篇保留整个 $d=-1/2$ 闭面，把全部原 mean 恢复到一个七次单参数关系，并给出同一原 $N/P$ 的全部节点评价。所有消元头为零的面都先用普通来源支付；没有数学程序执行。

单参数关系只是原必要关系。末节的五个原节点组合仍须同时使用，不能只对七次多项式计算就宣布原分支为空。

## 1. 已付输入、真实参数与特殊面

依赖[仿射 D 列的内部三角和为原单位](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-affine-nonneighbor-column-triangle-sum-is-a-unit.md)及其已刊原字典。所有活动权、六条活动 Gram 边、$m$、三个 $v_i$、三个 $v_i-1$ 和邻值差都是原单位。

仿射列已可用其实际 $\alpha$ 单位规范为
$$
G_{iD}=1+\beta v_i,\qquad v_i=\frac{U_i}{2m},\quad v_D=0.
$$
原 $P_D$ 给 $\beta=-2n/3$，其中 $n=1-d$。本篇加入完整闭面
$$
d=-\frac12,\quad n=\frac32,\quad R=2,\quad
\beta=-1,\quad G_{iD}=1-v_i.
\tag{1}
$$
在同一内部矩阵
$$
\mathsf A=G_\triangle\operatorname{diag}(a,b_{\rm wt},c),\qquad
s=\mathsf A1,\quad f=\frac12\tau_\triangle s
$$
中，前篇已经支付 $f$ 为单位。这里暂写 $b_{\rm wt}$ 区分活动权与本篇下一段的新参数 $b$。

置
$$
k=2f-1,\qquad u=\sigma_1-1,\qquad z=v_Av_Bv_C,\qquad e=v^2-v.
$$
原 ED/H(w) 准确给
$$
\ell=1-f,\qquad u(k-1)+3z(k+1)=0.
\tag{2}
$$
由前篇，$k+1$、$k-1$、$u$ 都已是本面上的普通单位。定义
$$
b=k-1,\qquad A=b+2=k+1,\qquad \lambda=Au.
\tag{3}
$$
本篇的 $b,A,\lambda$ 都为单位；$A$ 是标量，不是矩阵 $\mathsf A$。由 (2)，
$$
u=\frac{\lambda}{A},\qquad
z=-\frac{\lambda b}{3A^2}.
\tag{4}
$$
真实点多项式与 Gram 矩阵为
$$
F_3(X)=X^3-(u+1)X^2+(u+3z)X-z,
$$
$$
H=\begin{pmatrix}3/2&1/2&0\\1/2&1/2&0\\0&0&-z\end{pmatrix},
\qquad
H^{-1}=\begin{pmatrix}1&-1&0\\-1&3&0\\0&0&-1/z\end{pmatrix}.
\tag{5}
$$
这些仍是原三点的评价代数和双线性形式；不改变真实权，也不作 Hilbert 正交相似。

由原 $\tau_\triangle s=2f$、$\tau_\triangle(vs)=1$，唯一写成
$$
s=k+(2-k)v+he.
\tag{6}
$$
不假设 $h$ 可逆。令
$$
t=zh,\qquad p=b+6t,\qquad J=\frac{Ap}{2b}.
\tag{7}
$$
本篇直到末尾都不反演 $p$ 或 $h$。

## 2. 同一实际内部矩阵及完整 D 边贡献

原零对角与双线性自伴关系恢复
$$
[\mathsf A]=
\begin{pmatrix}
k&1-2t&z(w-h)\\
2-k&-1+6t&z(h-3w)\\
h&w&1-k-6t
\end{pmatrix},
\qquad
w=\frac{k+1}{2}+(1-u)h=h+J.
\tag{8}
$$
最后一个等号使用 (2)，因为 $uh=-3At/b$。等价地，
$$
[\mathsf A]=
\begin{pmatrix}
b+1&(b+3-p)/3&zJ\\
1-b&p-b-1&-2t-3zJ\\
h&h+J&-p
\end{pmatrix}.
\tag{9}
$$
可像前篇一样以第一列 (6)、$H\mathsf A$ 对称及三个实际点的零对角唯一核回；所有除法只为 (3)–(5) 的已付单位。

记 $\varepsilon_i=\sum_{j=A,B,C}a_jG_{ij}^2$。原完整四点变量为
$$
d_\triangle=s-\frac12(1-v),\qquad d_D=1,\qquad F=\frac k2.
$$
因此完整原 mean 恰为
$$
\boxed{
E_\triangle=\varepsilon-2\mathsf A^21-2s^2
+2(k+1)s-1-v+
\left(\frac{3k-11}{2}-uh\right)e.}
\tag{10}
$$
本式保留全部 D 边。它不是把内部三点 mean 当成原四点 mean。

设
$$
M_v=\tau_\triangle(vE),\qquad M_e=\tau_\triangle(eE),\qquad
Q_* =4Q_2.
$$
直接用 (8)–(10) 得
$$
Q_*=-1+8(k-2)t+36t^2+2tw+th-3zw^2,
\tag{11}
$$
$$
\begin{aligned}
M_v={}&-1+(k-11)t+24t^2+2th-2zw^2+4z(k+1)w\\
&+u[2tw-th-3zw^2+(1-k-6t)^2].
\end{aligned}
\tag{12}
$$
第三个完整 mean 可同时核为
$$
\begin{aligned}
\frac{M_e}{z}={}&\frac{(k-1)(2k-5)}2+(60-12k)t-108t^2\\
&+[2k-3t+u(5-4k)]h+[4u(k+1)-2k-6t]w+9zw^2\\
&+(u^2-u-3z)[h^2+2hw-3w^2+(1-k-6t)^2/z].
\end{aligned}
\tag{13}
$$
例如 $\tau_\triangle(v\varepsilon)=\operatorname{tr}(M_v^{\rm mult}\mathsf A^2)$，
$\tau_\triangle(e\varepsilon)=\operatorname{tr}(M_e^{\rm mult}\mathsf A^2)$；
这里 $M_v^{\rm mult},M_e^{\rm mult}$ 是真实评价代数中的乘法矩阵，和标量 mean $M_v,M_e$ 区分。其余项直接由 (5)、(6) 和 (10) 计算。

## 3. 三个原 mean 的显式多项式及普通消元

令
$$
K=(b-1)(b-3),\qquad
C=2b^2-2b-3,\qquad
B_3=b^3-5b^2+13b-12,
$$
$$
K_0=-b^3+b^2-2b+6.
$$
将 (4)、(7) 代入 (11)–(13)，得到三个带原标签的多项式：
$$
\boxed{q=48bQ_2
=[8(b-1)+3\lambda]p^2-4Abp-4bK,}
\tag{14}
$$
$$
\boxed{
\begin{aligned}
m_{\rm src}={}&18bA[M_v-(u+2/3)Q_*]\\
={}&A^2p^2+Ab(2-5b)p+2AbC+6b\lambda K,
\end{aligned}}
\tag{15}
$$
$$
\boxed{
\begin{aligned}
j={}&\frac{4b^2M_e}{z}\\
={}&[-3\lambda^2+(14-11b)\lambda-8(b-1)(b-2)]p^2\\
&+2Ab(4b+2\lambda-7)p+4b^2(9-5b).
\end{aligned}}
\tag{16}
$$
这里 $m_{\rm src}$ 是 (15) 的 mean 来源；原零点参数在后续节点中记作 $m_{\rm orig}$，且一直是旧单位。

由于 $b,A,z$ 及 (5) 的 Gram 可逆，(14)–(16) 与三个完整原 mean 等价；未删除任何一个 mean 分量。

有两个准确普通来源：
$$
L=2\lambda K-A(2b-3)p-2K_0
=-\frac{j+(\lambda+b-2)q}{2b},
\tag{17}
$$
$$
B=m_{\rm src}-3bL
=A^2p^2+Ab(b-7)p-2bB_3.
\tag{18}
$$
写 $y=Ap$，于是
$$
B=y^2+b(b-7)y-2bB_3.
$$
定义
$$
T=9b^3-40b^2+25b-12,\qquad
J_2=13b^2-53b+24,
$$
$$
S=9b^4-76b^3+224b^2-271b+120
=(b-4)T+3J_2,
$$
$$
H_0=4b^3-23b^2+37b-12.
\tag{19}
$$
仅作普通乘法与首一二次约简，有
$$
\begin{aligned}
&A^2(2Kq-3p^2L)-[3(2b-3)y+H_0]B\\
&\hspace{35mm}=-3b(Ty+2bS).
\end{aligned}
\tag{20}
$$
因此 $r=y+2b(b-4)$ 满足同一两个真来源
$$
\boxed{
B=r^2+3b(3-b)r-6b(3b-4),\qquad
L_r=Tr+6bJ_2=0.}
\tag{21}
$$
(20) 没有除 $K$ 或 $T$。下面先支付这些潜在头的整零面，再作恢复。

## 4. 每一个新增头的整零面先付款

### 4.1 b=1 与 b=3

在 $b=1$ 面上，(17) 是 $L=3p-8$，(18) 是
$$
B=9p^2-18p+6.
$$
把 $L$ 消去后 $B$ 的准确余数是 $22$，所以整面为空，包括厚度。等价普通式为
$$
B=(L+8)^2-6(L+8)+6=L^2+10L+22.
\tag{22}
$$
在 $b=3$ 面上，$L=36-15p$，$B=25p^2-60p-54$。不需除未知头，直接有
$$
9B=L^2-36L-486.
\tag{23}
$$
所以此整面也为空。返回原环，$b-1,b-3$ 都为普通单位，$K$ 成为实际单位；不只是其点值非零。

### 4.2 T=0

在 $T=0$ 面上，(21) 和旧 $b$ 逆给 $J_2=0$。置 $K_1=431b+498$，有完整数值身份
$$
169T+(43-117b)J_2=-2K_1,
\tag{24}
$$
$$
19058130=431^2J_2-(13K_1-35791)K_1.
\tag{25}
$$
于是 $T=0$ 的整个原商普通返 $1$。返回原环，$T$ 成为普通单位。没有先解其三个复根，也没有反演 $J_2$。

(22)–(25) 与 (17)–(21) 的全部源误差都已经显示，故这些单位可在原 localized coordinate ring 中用有限普通组合表达。

## 5. 唯一单参数恢复与七次原来源

现在可准确解 (21)：
$$
r=-\frac{6bJ_2}{T},\qquad
y=-\frac{2bS}{T},\qquad
p=-\frac{2bS}{AT}.
\tag{26}
$$
用 (17) 的已付 $K$ 逆，再得
$$
\lambda=\frac{K_0T-b(2b-3)S}{KT}.
\tag{27}
$$
记
$$
V=K_0T-b(2b-3)S.
$$
由于原 $\lambda$、新 $K,T$ 都为单位，$V$ 也已经是原单位。它不是凭公式分母临时新增的开图。

原全部参数及同一内部矩阵由
$$
k=b+1,\quad A=b+2,\quad
u=\lambda/A,\quad z=-\lambda b/(3A^2),
$$
$$
t=(p-b)/6,\qquad h=t/z,\qquad J=Ap/(2b),\qquad w=h+J
\tag{28}
$$
准确恢复。因此全部有理分母只含非零有理数及
$$
b,\ A,\ K,\ T,\ V.
\tag{29}
$$
$h$、$p$ 仍未作分母，保留它们可能为零的全部原面。

把 (26) 代入 (21) 的首式，得到七次必要原来源
$$
\boxed{
\Phi(b)=6bJ_2^2+3b(b-3)J_2T-(3b-4)T^2=0.}
\tag{30}
$$
其与同一个 $B$ 的准确关系是
$$
B=\frac{6b}{T^2}\Phi.
$$
(20) 以及已付 $A,b,K,T$ 逆也给反向恢复：在 (26)–(28) 上，$\Phi=0$ 返回 $B=0,L_r=0,L=0$，继而 (20) 给 $q=0$，(18) 给 $m_{\rm src}=0$，(17) 给 $j=0$。所以在付款完成的原图中，这是三个完整 mean 的同源恢复，不只是一个丢掉其余 mean 的投影。

## 6. 实际行核、完整原 N/P 与同一个 m

单参数恢复不替代真实节点。给出其完整公式，以便下一原返回固定来源。

令 $x$ 为某个真实 $v_i$，仍按同一首一 $F_3(x)$ 回到基 $(1,x,e(x))$。由 $\mathsf A H^{-1}$ 得实际 Gram 核
$$
\mathsf B=
\begin{pmatrix}
(2b+p)/3&2-p&-J\\
2-p&3p-2A&2h+3J\\
-J&2h+3J&p/z
\end{pmatrix}.
\tag{31}
$$
所以真实第 $i$ 行在前三点的坐标是
$$
\begin{split}
\alpha(x)&=(2b+p)/3+(2-p)x-J e(x),\\
\xi(x)&=(2-p)+(3p-2A)x+(2h+3J)e(x),\\
\eta(x)&=-J+(2h+3J)x+(p/z)e(x),
\end{split}
\qquad G_{iD}=1-x.
\tag{32}
$$
这些是同一实际行，不是自由选择的三列。

对任意 $X_\triangle=\alpha+\xi v+\eta e$、$X_D=\zeta$，原形式 (5) 在本面为
$$
\begin{aligned}
4N_B(X)={}&-\alpha^2-\alpha\xi
+z(3k-11-2uh)\xi\eta\\
&+z[12zh-(5-2k)u-2hu(u-1)]\eta^2\\
&+(3-k)\zeta(\alpha+\xi)-2zh\eta\zeta+(k-2)\zeta^2.
\end{aligned}
\tag{33}
$$
原 $P$ 对全四坐标平移不变。置 $\alpha'=\alpha-\zeta$，则
$$
\begin{aligned}
4P(X)={}&3(\alpha')^3+3(\alpha')^2\xi
+3z\alpha'\eta^2-6z\xi^2\eta\\
&-6z(u-\tfrac12)\xi\eta^2
-2z(u^2-u-3z)\eta^3.
\end{aligned}
\tag{34}
$$
这两式可以直接由原 $\tau$ 定义核回；例如
$$
\tau_\triangle X^2=\frac32\alpha^2+\alpha\xi+\frac12\xi^2-z\eta^2,
$$
$$
\tau_\triangle(vX^2)=\frac12(\alpha+\xi)^2-2z\xi\eta-uz\eta^2,
$$
$$
\tau_\triangle(eX^2)=-2z\alpha\eta-z\xi^2-2uz\xi\eta
-z(u^2-u-3z)\eta^2.
$$
完整 D 坐标权始终为 $-1/2$，没有删去。

把 (32) 代入 (33)–(34)，只按同一个原首一 $F_3$ 约简，记
$$
N_B(G_i)=N_0+N_1v_i+N_2e_i,\qquad
P(G_i)=P_0+P_1v_i+P_2e_i.
\tag{35}
$$
原节点是
$$
\mathcal H_i=N_B(G_i)+4m_{\rm orig}^3v_i^2,\qquad
\mathcal C_i=P(G_i)+8m_{\rm orig}^3v_i^3.
$$
因为 $v^2=v+e$、$v^3=z+(1-3z)v+(u+1)e$，下列五个组合各有真实普通原标签：
$$
N_0,\qquad N_1-N_2,
$$
$$
P_0-2zN_1,\quad
P_1-2(1-3z)N_1,\quad
P_2-2(u+1)N_1.
\tag{36}
$$
它们分别是 $H_0,H_1-H_2,C_0-2zH_1,
C_1-2(1-3z)H_1,C_2-2(u+1)H_1$。
原同一个 $m_{\rm orig}$ 的项被准确抵消，而非分别选择不同立方根。

此外 $H_1=N_1+4m_{\rm orig}^3=0$ 支付 $N_1$ 为单位。如果下一原返回使用这个单位，必须同时保留这条实际原来源；不能仅凭一个有理式外观反演 $N_1$。

同样，$\det\mathsf A=2ab_{\rm wt}c\,G_{AB}G_{AC}G_{BC}$ 和 $F_3$ 的判别式均为原单位，分别来自完整活动边单位与已付邻值差。如果在单参数目标中使用它们，其分子才可作为已付单位；不加入其它未证明的多项式分母。

## 7. 准确范围与后继一次原返回

本篇已经完成：

1. 整个特殊闭面的真实矩阵及全部 D 边 mean 恢复；
2. 新头 $b-1,b-3,T$ 的完整普通零面排除；
3. 同一单参数表达 (26)–(28) 与全部三个 mean 的七次来源 (30)；
4. 完整真实行核、原 $N/P$ 以及同一个 $m_{\rm orig}$ 的全部五个必要节点组合。

尚未证明 (30) 与 (36) 的共同原商为空。后续若准备一次新的有限返回，必须在同一点保留全部原 mean 和五个组合，保留 (29) 及第 6 节有明确原证明的单位，并把每个清分母后的终端乘子普通乘回。不能只找 $\Phi$ 的根，不能从单个必要关系推原图排空，也不能把本篇特殊闭面扩大成整个仿射面或完整 $K_4$。

全部原物理多项式仍然保留；本篇的节点关系只是它们的必要来源。没有任何新数学程序执行或旧目标重放。

