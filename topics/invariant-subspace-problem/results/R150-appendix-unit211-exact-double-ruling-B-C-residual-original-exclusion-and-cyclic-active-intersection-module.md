# unit211 精确二重 ruling 的 B、C 活动余根整排除：完整真 mean 付 Gram 头、同点 P/N 常数返回与余根交模

日期：2026-11-30（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**完整纯证明；数学程序执行零次。** 本篇接[活动余根 A–B、A–C 整碰撞排除](R150-appendix-unit211-exact-double-ruling-active-residual-A-B-A-C-original-collision-exclusion.md)，原 blob 8b0328b6863636c22d7c389dbd661994699b132d。该稿明确留下的 $H(B)=H(C)=0$ 面，现在由同一完整原 mean 与双点 $A$ 的原 $P/N$ 值关闭：
$$
\boxed{(I,H(B),H(C))=(1).}
\tag{1}
$$
与前篇合并，余二次不能同时经过两个不同活动点。本篇还给出整个实际活动交模的循环表示，保留双活动点对应的参数平方厚度；这不关闭一般 $R$ 的整个 e2 图。

## 1. 同一原图、普通几何来源与合法归一化

所有来源、$K$、实际 $2A+B+C$、$Z,R$ 与原 trace 同前篇。特别地，完整 $N/mean$ 来源为
[R150-appendix-unit211-general-R-complete-original-N-mean-six-Gram-inverse-and-thirteen-linear-compatibilities.md](R150-appendix-unit211-general-R-complete-original-N-mean-six-Gram-inverse-and-thirteen-linear-compatibilities.md)，已刊 blob a5be88d5ad766175a70d02ef6157b602a98308e7。

只加原位置方程 $H(B)=H(C)=0$。前篇 §5(26)–(30) 对任意两个不同活动点成立，故此处直接给：

1. 原配对 $l=G_{BC}$ 是该整个几何零面内的单位；
2. 真实四行满足 $g_C=l\mathbf1-g_B$；
3. 以上行关系的完整误差是 $H(B),H(C)$ 的普通组合，并非仅在几何点上成立。

前篇 §3(17) 同时给
$$
J_B:=DN(\mathbf1)[g_B]\in(I,H(B)).
\tag{2}
$$
只用此完整 $N$ 的一次系数来源，没有在外部 $R$ 增加 mean。

为写短式，将整个实际 Gram、零行和活动行同乘 $l^{-1}$，并在双点因子作真实基变换 $\epsilon'=\epsilon/d$。原 trace 因而成为
$$
\tau=(a,1;b,c),\qquad a+b+c=1.
\tag{3}
$$
这是原 $d,l$ 单位的可逆运输。原 mean 同乘 $l^{-2}$，原节点 $P,N$ 同乘 $l^{-3}$；零行矩 $m$ 同乘 $l^{-1}$，原 $\rho$ 保留。双点一阶 source 只乘相应的 $d$ 单位。所有归一化的分母都有前述普通付款。

在此真实归一化中，Gram 准确为
$$
G=
\begin{pmatrix}
0&0&x&1-x\\
0&r&s&-s\\
x&s&0&1\\
1-x&-s&1&0
\end{pmatrix},
\tag{4}
$$
其四行为 $g_A,g_1,g_B,g_C$。这里 $r=d^2r_{\rm old}/l$、$s=ds_{\rm old}/l$；没有预设它们为单位。

继续用原定义
$$
\mathbf d=D\mathbf1,\quad 2f=\tau(\mathbf d),\quad
E(v)=\tau(v^2)-2\tau(\mathbf d v)-2\tau(v)^2+4f\tau(v),
$$
$$
P(v)=\frac12\{\tau(v^3)-3\tau(v)\tau(v^2)+2\tau(v)^3\},
$$
$$
N(v)=\frac12\tau((\mathbf d-f)v^2)
-\tau(v)\tau(\mathbf d v)+f\tau(v)^2+\frac14\tau(vDv).
\tag{5}
$$
$E_1$ 始终是真 dual：
$$
E_1=2\tau(g_Ag_1)-2\tau(\mathbf d g_1)
-4\tau(g_A)\tau(g_1)+4f\tau(g_1).
\tag{6}
$$
$b,c,\rho$ 是原单位，$a$ 仍允许为零。

## 2. 第一普通恢复与 P_B 的单位付款

置
$$
e=x-\frac12,\qquad \delta=b-c,\qquad
S_0=s-\frac\delta2+ae.
$$
由 (3)–(4)，
$$
\tau(g_B)=\frac12+S_0.
$$
前篇的普遍 mean 差直接给
$$
\boxed{2S_0=E_C-E_B-8J_B.}
\tag{7}
$$
所以 $S_0$ 有完整原来源。以下先把 $s$ 恢复为 $\delta/2-ae$，其全部未取商误差保留为
$$
F(s)-F(\delta/2-ae)
=S_0\,\mathcal D_sF,\qquad
\mathcal D_sF=
\sum_{j\ge1}F_j\sum_{k=0}^{j-1}s^{j-1-k}(\delta/2-ae)^k.
\tag{8}
$$
(8) 适用于本篇每个原 $P,N,E,D$ 表达式；其系数仍为其它原变量，只有有限加乘，没有新分母。此后显示式在这一恢复模型内写出，原式与恢复式的差始终按 (8) 接回 (7)。

令
$$
q_0=\frac14-e^2,\qquad L_0=\frac14+e^2,\qquad
F_1=\delta e-aL_0.
$$
直接由真实 (4)–(6) 得
$$
\tau(g_B^2)-\frac12=F_1,\qquad
\boxed{F_1=E_B+4J_B,\qquad
2J_B=er+\delta F_1.}
\tag{9}
$$
例如 $\tau(g_B)=1/2$，且
$\tau(\mathbf d g_B)-f=er+\delta F_1$，所以 (9) 的两个尺度均来自同一原 $J_B$。

完整三次另给
$$
P_B:=P(g_B)
=-ae^3+\frac34\delta e^2-\frac{\delta}{16},
$$
$$
\boxed{2P_B+s q_0=eF_1.}
\tag{10}
$$
这里未取 $F_1$ 商来定义原 $P_B$；第二式是第一式与
$s=\delta/2-ae$ 的普通恒等式。

因为 $H(B)=0$，前篇 (12) 支付真实 $U_B$，且最高原值为
$$
\mathscr P_B=P_B+\rho U_B^3.
$$
故 (10) 保来源地成为
$$
s q_0=2\rho U_B^3-2\mathscr P_B+eF_1.
\tag{11}
$$
在完整原商中 $s q_0$ 是单位，因而 $s,q_0$ 都为单位。此付款同时保 $e=0$ 和所有其它新头为零的面；没有选取非零 $e$ 根。

## 3. 权重普通恢复及所有替换误差

由 (9) 与 $s=\delta/2-ae$，准确有
$$
2es-aq_0=F_1.
$$
因此定义
$$
a_*=\frac{2es}{q_0},\qquad
\delta_*=\frac{2L_0s}{q_0},\qquad
b_*=\frac{1-a_*+\delta_*}{2},\qquad
c_*=\frac{1-a_*-\delta_*}{2},
$$
得到完整差
$$
\boxed{
a-a_*=-\frac{F_1}{q_0},\qquad
\delta-\delta_*=-\frac{2eF_1}{q_0},
}
$$
$$
\boxed{
b-b_*=\frac{(1/2-e)F_1}{q_0},\qquad
c-c_*=\frac{(1/2+e)F_1}{q_0}.
}
\tag{12}
$$
$q_0$ 的逆只在 (11) 已支付的原商中使用。

对任一后续原多项式，先按 (8) 替换 $s$，再依次按 (12) 替换 $a,\delta$。每次用同一个有限幂差公式，故得到确定的普通 source DAG。特别是 $N$ 内的 $D,\mathbf d,f$ 全部同步替换；没有仅换节点值而漏换原二次式的系数。

为缩短后文，在恢复模型内去掉星号，并令
$$
z=2s,\qquad
a=\frac{ez}{q_0},\quad
\delta=\frac{L_0z}{q_0},\quad
4bc=1-2a-z^2.
\tag{13}
$$
其中 $L_0^2-e^2=q_0^2$ 给 $\delta^2-a^2=z^2$，故 (13) 的最后一式也是完整普通身份。

本节的 $z$ 只是 Gram 标量 $2s$，不是原零点 $Z$。$z$ 为 (11) 支付的单位。真实行和真实 trace 没有增加自由变量。

## 4. 两条完整真 mean 与 r 的原单位

写 $u=\tau(g_A)$、$v=\tau(g_1)$。由 (4)、(13) 的真实乘法，
$$
u=\frac12-ez,\quad
\tau(g_A^2)=L_0,\quad
v=r+\frac{L_0z^2}{2q_0},\quad
4f=1+2r+z^2.
\tag{14}
$$
此外
$$
2\tau(g_Ag_1)=ez+\frac{z^2}{2},\qquad
\tau(\mathbf d g_1)=ur+\frac{\delta z}{4}.
\tag{15}
$$
将这些值代回完整 (5)–(6)，逐项得到
$$
\boxed{
E_A=q_0(2z^2-1)+ez(2-z^2)+r(1-2ez),
}
\tag{16}
$$
$$
\boxed{
\begin{aligned}
2q_0E_1={}&
z\{2q_0e+L_0z^3+4eL_0z^2
-z(3e^2+1/4)\}\\
&+r\{z^2+12q_0ez-4q_0+4q_0r\}.
\end{aligned}
}
\tag{17}
$$
尤其 (17) 保真 dual 的 $-4uv$ 项；没有使用任何已撤回的平方行版本。

现在定义
$$
\Theta=4q_0(z^2+r-1)+(12q_0+2)ez.
$$
由 $q_0+L_0=1/2$、$q_0=1/4-e^2$ 及
$4bcq_0=q_0(1-z^2)-2ez$，直接合并 (16)–(17)：
$$
\boxed{
r\Theta=4bcq_0z^2+2q_0E_1+2ezE_A.
}
\tag{18}
$$
右边的首项是已经支付的单位，故 $r$ 是整个当前原图中的单位。这里没有要求 $\Theta$ 预先非零；它和 $r$ 的单位是 (18) 的共同后果。

明确的逆见证是
$$
r\frac{\Theta}{4bcq_0z^2}-1
=\frac{2q_0E_1+2ezE_A}{4bcq_0z^2}.
\tag{19}
$$
再用 (9)，
$$
er=2J_B-\delta F_1.
$$
把它乘 (19) 的逆见证并保 (19) 的误差，得到
$$
\boxed{e\in I}
\tag{20}
$$
在当前 $H(B)=H(C)=0$ 原商中成立。所有替换差仍由 (8)、(12) 返原；(20) 是普通理想成员，不是只在约化支集上的结论。

## 5. e=0 上完整双点原 P/N 值

由 (12)、(20)，现在可在原商中准确取
$$
a=0,\quad q_0=L_0=\frac14,\quad
\delta=z,\quad b=\frac{1+z}{2},\quad c=\frac{1-z}{2}.
\tag{21}
$$
(16)–(17) 简化为
$$
E_A=r+\frac{z^2}{2}-\frac14,
$$
$$
\frac{E_1}{2}
=\frac{z^4-z^2}{4}+r(z^2-1+r).
$$
两式有下面两个完整普通关系：
$$
\boxed{4z^2-3=8E_1+8E_A-16E_A^2,}
$$
$$
\boxed{r+\frac18=-E_1+2E_A^2.}
\tag{22}
$$
所以全部 $z$ 根都保留在 $4z^2-3$ 中；没有选平方根。更重要的是，(22) 已给 $r=-1/8$ 的普通恢复差。

以下真值直接来自实际双点行
$$
g_A=(0,0,1/2,1/2).
$$
它的三迹为
$$
\tau(g_A)=\frac12,\quad
\tau(g_A^2)=\frac14,\quad
\tau(g_A^3)=\frac18,
$$
故
$$
\boxed{P_A=P(g_A)=0.}
\tag{23}
$$
完整二次需要保原 $D$ 项。真实乘法给
$$
\tau(\mathbf d g_A)=\frac14,\quad
\tau(\mathbf d g_A^2)=\frac18,\quad
\tau(g_ADg_A)=\frac{bc}{2},
$$
$$
f=\frac14+\frac{z^2}{4}+\frac r2,\qquad
bc=\frac{1-z^2}{4}.
$$
逐项代入原 (5)：
$$
N_A=N(g_A)
=\frac{f+bc}{8}-\frac1{16}
=\boxed{\frac r{16}}.
\tag{24}
$$
因此由 (22)
$$
\boxed{
N_A+\frac1{128}
=\frac{-E_1+2E_A^2}{16}\in I.
}
\tag{25}
$$
这给当前物理 $N_A$ 的原单位，完全没有预先反 $U_A$ 或零点矩 $m$。

(23)–(25) 的未取商误差依次是：原 $S_0$ 的有限差 (8)、原 $F_1$ 的权重差 (12)、原 $e$ 的有限差 (20)，最后是显示的 (22)。这些都是已经给出的普通 source，包含非约化厚度。

## 6. 同点 P/N 的立方差返常数

保同一物理 $U_A,\rho,m$，原节点方程为
$$
\mathscr P_A=P_A+\rho U_A^3,\qquad
\mathscr N_A=N_A+\rho mU_A^2.
\tag{26}
$$
二者分别是完整原最高、二次系数在实际 $A$ 行的普通评价。记
$Y_A=\rho mU_A^2$。不作任何新反演，立方差直接给
$$
\boxed{
N_A^3=
(N_A^2-N_AY_A+Y_A^2)\mathscr N_A
-\rho m^3(\mathscr P_A-P_A)^2.
}
\tag{27}
$$
由 (23)，右边全部在原理想中。再设
$L_A=N_A+1/128$，由 (25) 已有其普通 source，且
$$
\boxed{
-\frac1{128^3}
=N_A^3-L_A
\left(N_A^2-\frac{N_A}{128}+\frac1{128^2}\right).
}
\tag{28}
$$
把 (27) 代入 (28) 并乘有理常数 $-128^3$，即得到普通原单位返回。$m$ 在 (27) 中只作正乘；原 $U_A$ 的零或幂零也完整保留。

本证明使用的条件单位全部已有显示见证。一般地，若 $ST-1\in I$，清除有限个 $S$ 分母后所得 $S^n\in I$ 通过
$$
1=(ST)^n-(ST-1)\sum_{j=0}^{n-1}(ST)^j
$$
普通返到 $I$。依次用于 (11)、(19) 以及前篇的 $l$ 付款，就把 (28) 的来源完全放回最初没有添加这些条件逆的原环。故得到整理想等式 (1)，不依赖只看几何点，也不需要选任何 $H$ 或 $z$ 根。

## 7. 三个活动余根不能成对出现

结合前篇两条完整证书，令 $\overline{\mathcal R}$ 为当前完整原临界商，则
$$
(H(A),H(B))=(H(A),H(C))=(H(B),H(C))
=\overline{\mathcal R}.
\tag{29}
$$
这是同一固定 $K$、同一原位置的三条普通覆盖。没有将旧两个固定端点的结论搬到一般 $R$。

前篇 (15) 还给每个活动点的确切几何身份
$$
A_iH(i)+B_iH'(i)=1.
\tag{30}
$$
因此一个活动余根必为简单余根。外部双根不受 (30) 排除。由 (29)–(30)，在每个原几何纤维中 $H$ 与 $g=(T-A)^2(T-B)(T-C)$ 的公共除子至多为一个简单活动根；这不是对整个临界纤维长度的断言。

## 8. 原活动交模的完整循环表示，保 A 平方厚度

这一节给出比逐点描述更精确的整模结果。所有三个原位置差都是单位，普通 Hermite CRT 给
$$
\overline{\mathcal R}[T]/(g)
\simeq
\overline{\mathcal R}[\epsilon]/(\epsilon^2)
\oplus\overline{\mathcal R}\oplus\overline{\mathcal R},
\quad T=(A+\epsilon,B,C).
$$
所以
$$
\mathcal C:=
\overline{\mathcal R}[T]/(g,H)
\simeq
\frac{\overline{\mathcal R}[\epsilon]}
{(\epsilon^2,H_A+H_A'\epsilon)}
\oplus\frac{\overline{\mathcal R}}{(H_B)}
\oplus\frac{\overline{\mathcal R}}{(H_C)}.
\tag{31}
$$
这里 $H_A=H(A)$；$\epsilon=T-A$ 是真实位置参数，原 trace 权重不参与这一位置 CRT。

用 (30) 在 $A$ 处的实际系数
$A_AH_A+B_AH_A'=1$。在 (31) 的第一个商中，
$$
H_A^2=0,\qquad \epsilon=-B_AH_A.
$$
反向把 $\epsilon$ 送到 $-B_AH_A$，准确满足原两个关系，因为
$$
H_A-H_A'B_AH_A=A_AH_A^2.
$$
故有整代数同构
$$
\frac{\overline{\mathcal R}[\epsilon]}
{(\epsilon^2,H_A+H_A'\epsilon)}
\simeq\frac{\overline{\mathcal R}}{(H_A^2)}.
\tag{32}
$$
这保留了参数 $H_A$ 的平方厚度，不能将其换成约化的 $H_A=0$。

由 (29)，三个理想 $(H_A^2),(H_B),(H_C)$ 两两互素；平方后的普通覆盖由一次覆盖的二项展开直接给出。因此第二次完整 CRT 给
$$
\boxed{
\mathcal C\simeq
\frac{\overline{\mathcal R}}
{(\Delta_{\rm act})},\qquad
\Delta_{\rm act}=H_A^2H_BH_C
=\operatorname{Res}_T(g,H).
}
\tag{33}
$$
$g$ 在当前 chart 首一，故最后一个 resultant 比例为字面相等。未把它付为单位。

若取这次 CRT 的三个普通幂等元，则 $T$ 在 (33) 中的像分别由
$$
A-B_AH_A,\qquad B,\qquad C
$$
拼合。于是共同活动根在整个交模中有一个线性表示，且 $A$ 分量带显示的一阶 nilpotent 修正。它不是在任意厚化上随意选几何根。

(33) 只描述实际活动交模；它不声称原临界环为空、有限或自由一维。一般 $R$、单个活动余根以及无活动余根的图仍须保完整原位置、$P/N$ 和 mean 条件。

## 9. 范围、尺度与执行记录

全篇只在真实 $H(B)=H(C)=0$ 原面操作，先由原几何单位归一，再按同一 $P/N/E$ 的齐次次数回填。$a=0$ 是 (20)–(21) 推出的整原后果，不是预先借旧零迹图。完整 dual mean 的系数与原 $D$ 交叉项都在 (6)、(15)、(24) 显示。

无穷远仍由前篇适配 $R$ 的实际 chart 覆盖，所有截面和 $K$ 同步运输。$H$ 未分裂，原三种活动碰撞面在理想层逐条关闭；外部重根、未付位置头以及剩余全 e2 图继续保留。

没有任何数学程序、预演、gcd、矩阵执行或冻结尾恢复。本篇为原固定位置提供新的普通单位证书和整活动交模结构，不宣称整个不变子空间问题已完成。
