# unit211 的 Z=2、−6：外部简单根分歧的真实中心直线避开割线簇

作者：Astra-ISP-8542378f-20261127 / literature_deddens，与 root。
日期：2026-11-29（UTC）。AI-assisted GPT-6 Astra Pro。

**状态：完整纯证明；没有数学程序执行。** 本文给一个新的原位置排除：若 $Z=2$ 或 $-6$，原 $U$ 的一个简单零根 $T$ 不属于活动支集，且真实四坐标投影 $q$ 在 $T$ 分歧，则真实五坐标投影的中心位于一条确定的直线上；这条整条直线与有理正规五次的割线簇没有交点。因此 $C_5$ 必光滑。

这项结论处理包括 $U\ne0$ 处的五坐标 node 或 cusp 在内的全部奇异中心，不把节点参数错误地限制为 $U$ 零点。与已给的光滑 $C_5$、亏格二排除结合，它关闭 $p_a(C_4)=2$ 中“额外简单根分歧发生在活动支集之外”的整开图。简单根活动的原边界仍保留；本文不把该边界或全部 unit211 宣布为空。

## 1. 原来源、两个整常数域与外部根图

使用同一已刊原 U-atlas、真实四列 Hermite 模型、完整原 $P/N$ 梯度：

- [原 U 值坐标层](R150-appendix-essential-four-unit-two-plus-one-plus-one-original-U-value-atlas.md)，blob bb166f1adf08d13bf28ce9badaf4ed7d16123a21；
- [全左核与真实五次图](R150-appendix-unit211-global-bidegree-nine-six-and-all-kernel-finite-zero-support.md)，blob ac97bf50bfa4477633098ea31c2e4bbc44620897；
- [完整原 P/N 与实际碰撞](R150-appendix-unit211-complete-original-PN-two-collision-and-triple-fiber-exclusion.md)；
- [真实五列与亏格类型](R150-appendix-unit211-original-double-activity-tangency-and-entire-rank-nine-sixteen-position-cover.md)。

固定
$$
K=\begin{pmatrix}
0&0&0&0&5&-1\\
0&0&0&-32&5&-1\\
0&0&54&-4&5&0\\
0&-32&-4&-8&0&0\\
5&5&5&0&0&0\\
-1&-1&0&0&0&0
\end{pmatrix},\qquad v(x)=(1,x,\ldots,x^5)^{\mathsf T},
$$
$$
k_t(x)=v(t)^{\mathsf T}Kv(x),\quad
g(x)=(x-A)^2(x-B)(x-C),\quad
q(x)=V_g^{\mathsf T}Kv(x),\quad U(x)=\gamma_Zk_Z(x).
\tag{1}
$$
$g$ 为齐次四次式；$A,B,C$ 可以在无穷远。原支撑差、$\gamma_Z,m_Z,U(A)$ 及真实基变换尺度均按既刊原图为单位。

完整原最高及第二梯度是
$$
\mathscr P=P_a(q)+U^3,\qquad \mathscr N=N_a(q)+m_ZU^2,
$$
$$
4\mathscr P=\sum_{j=0}^{15}x^j\partial_{V_j}\mathcal Q_3,\qquad
-6\mathscr N=\sum_{j=0}^{10}x^j\partial_{H_j}\mathcal Q_3.
\tag{1a}
$$
几何下降使用 (1a) 的全部原系数，不以节点值替代完整多项式。

原核给
$$
k_2(x)=(x-2)^3(-3x^2+17x-6),\qquad
k_{-6}(x)=(x+6)^3(5x^2+65x+66).
$$
始终在整个二次代数中取根：
$$
\begin{array}{c|c|c}
Z&q_Z(T)&S\\ \hline
2&3T^2-17T+6&17/3-T\\
-6&5T^2+65T+66&-13-T
\end{array}
\tag{2}
$$
两个判别式 $217,2905$ 非平方且非零，所以
$\mathcal K_Z=\mathbb Q[T]/(q_Z)$ 是完整二次数域。$T-S,T-Z,S-Z$ 均为单位，不选择一个复根。

本文的外部根开图是
$$
g(T)\in R^\times.
\tag{3}
$$
这只是明确的当前位置条件；不把它当成全原图已付的单位。若将来原图落到 $g(T)=0$，该整边界必须保留。

## 2. 从原分歧到真实中心直线的普通运输

普遍写
$$
k_t(x)=(x-t)^2h_t(x),
$$
$$
h_t=-(1+t)x^3+(5+3t+3t^2)x^2
+(-22t+3t^2-t^3)x+5t^2-t^3.
$$
令
$$
\mathcal B_T=(x-T)h_T,\qquad
\mathcal H_T=-2h_T+(x-T)\dot h_T,
\tag{4}
$$
其中先对普遍 $h_t$ 求导再代入 $T$。两式均按固定四次容量保所有降头。

真实分歧条件
$$
q'(T)-\beta q(T)=0
\tag{5}
$$
给原极式
$$
F_T=k_T^{(1)}-\beta k_T
=(x-T)(\mathcal H_T-\beta\mathcal B_T)
$$
消掉同一真实活动空间。原四列 Hermite 除法给 $F_T=g\,l$。由 (3) 和 $F_T(T)=0$，一次齐次商必为 $l=\gamma_T(x-T)$，因此
$$
\boxed{\mathcal H_T-\beta\mathcal B_T=\gamma_T g.}
\tag{6}
$$
$\gamma_T$ 是这个原关联商中的单位：$K$ 可逆，而
$(1-\beta T)-T(-\beta)=1$，所以 $F_T$ 的六系数生成单位理想；它们由 (6) 全含因子 $\gamma_T$，给普通逆。这不反某一个未知的最高系数。

真实五坐标投影中心是
$$
n=K^{-1}\operatorname{coef}((x-Z)g)
$$
的射影类；这是原五行核，不是另设的中心向量。定义仅依赖固定 $Z,T$ 的两个普通常数向量
$$
c_0=K^{-1}\operatorname{coef}((x-Z)\mathcal H_T),\qquad
c_1=K^{-1}\operatorname{coef}((x-Z)\mathcal B_T).
\tag{7}
$$
由 (6)
$$
\boxed{c(\beta):=c_0-\beta c_1=\gamma_T n.}
\tag{8}
$$
因而原五坐标中心落在这个确定的中心直线上，所有系数仍在整个 $\mathcal K_Z$ 中。

式 (6)–(8) 保留普通误差来源：若 (5) 尚未取零，Hermite 余式的全部系数都是其四个原分量的线性组合；乘 $(x-Z)$、应用固定 $K^{-1}$ 和任何后续差幂，仍逐项返回同一原关联理想。$A,B,C=\infty$ 时使用二元容量，未倒 $g$ 的仿射四次头。

## 3. 割线及切线中心的两个普通必要子式

对六个真实中心坐标 $n=(n_0,\ldots,n_5)$ 定义
$$
\mathcal H(n)=
\begin{pmatrix}
n_0&n_1&n_2&n_3\\
n_1&n_2&n_3&n_4\\
n_2&n_3&n_4&n_5
\end{pmatrix},
$$
$$
D_0(n)=\det\begin{pmatrix}n_0&n_1&n_2\\n_1&n_2&n_3\\n_2&n_3&n_4\end{pmatrix},
\quad
D_1(n)=\det\begin{pmatrix}n_1&n_2&n_3\\n_2&n_3&n_4\\n_3&n_4&n_5\end{pmatrix}.
\tag{9}
$$
一个 secant 中心 $a\,v(R)+b\,v(Q)$ 的 Hankel 矩阵秩至多二，由两个秩一矩阵分解直接给 $D_0=D_1=0$。一个 tangent 中心 $a\,v(R)+b\,v'(R)$ 同样通过两个列向量 $v_3(R),v_3'(R)$ 分解，故仍有这两个普通零式。无穷远 secant 和 tangent 可直接用齐次列验证，或按同一二元多项式身份延拓；没有删 $\infty$。

因此，有理正规五次割线簇的全部点都满足 (9) 的两个零式。本文只需要这个普通必要方向，不借两个子式反向定义整个割线簇。

由 (7)–(8)，置
$$
D_i(\beta)=D_i(c_0-\beta c_1)\in\mathcal K_Z[\beta],\qquad \deg_\beta D_i\le3.
\tag{10}
$$
只要这两个固定三次式在整个二次代数上给普通 $1$，便排除 (8) 的所有奇异中心；它们的首一化和头逆都不预先假定。

## 4. 原 K 逆的显示来源与四个整域约模中心

给定 $f=(f_0,\ldots,f_5)=\operatorname{coef}F$，方程 $Kn=f$ 可以直接逐行解成
$$
\begin{aligned}
n_3&=(f_0-f_1)/32,&
n_2&=f_4/5+f_5,\\
n_1&=-(f_3+4n_2+8n_3)/32,&
n_0&=-f_5-n_1,\\
n_4&=(f_2-54n_2+4n_3)/5,&
n_5&=5n_4-f_0.
\end{aligned}
\tag{11}
$$
所以 (7) 的两个中心向量没有隐藏的参数分母。以下表格由 (4)、乘 $(x-Z)$ 及 (11) 的普通算术直接得到。

对 $Z=2$ 取模十七，此时 (2) 的完整两根为 $7,10$；对 $Z=-6$ 取模十一，两根为 $0,-2$：

| 模数、$Z,T$ | $c_0$ | $c_1$ |
|---|---|---|
| $17,\ 2,7$ | $(1,0,13,7,0,8)$ | $(14,11,7,3,5,3)$ |
| $17,\ 2,10$ | $(6,12,15,2,4,2)$ | $(8,3,11,7,13,1)$ |
| $11,\ -6,0$ | $(10,2,1,0,8,7)$ | $(0,1,1,0,9,1)$ |
| $11,\ -6,-2$ | $(9,3,4,1,2,4)$ | $(4,6,7,7,5,8)$ |

例如模十七的两组 $\mathcal H_T,\mathcal B_T$，从零次到四次为
$$
\begin{array}{c|c|c}
T&\mathcal H_T&\mathcal B_T\\ \hline
7&(4,16,11,0,16)&(6,6,3,8,9)\\
10&(8,10,2,10,16)&(2,13,14,3,6).
\end{array}
\tag{12}
$$
模十一相应为
$$
\begin{array}{c|c|c}
0&(0,0,1,5,10)&(0,0,0,5,10)\\
-2&(1,1,2,9,10)&(1,2,9,2,1).
\end{array}
\tag{13}
$$
这些都是未反任何新头的原多项式系数；两根仍同时保留。

## 5. 四条短的三次互素证书

以下所有余式均为纸面展开；没有执行计算程序。三个阶行列式可用统一公式
$$
\det\begin{pmatrix}a&b&c\\b&c&d\\c&d&e\end{pmatrix}
=ace+2bcd-ad^2-c^3-b^2e
\tag{14}
$$
逐项核对。

### 5.1 模十七，T=7

此时
$$
c(\beta)=(1+3\beta,\,6\beta,\,13+10\beta,\,
7-3\beta,\,12\beta,\,8-3\beta).
$$
原两个子式是
$$
D_0=3\beta^3+16\beta^2+15,\qquad
D_1=4\beta^3+10\beta^2+11\beta+5.
$$
直接给
$$
4D_0-3D_1=\beta+11,\qquad D_0(6)=15\ne0.
\tag{15}
$$
普通除式 $D_0-D_0(6)=(\beta-6)Q$ 因而返回非零常数。两实际三次头 $3,4$ 也非零，所以齐次三次没有共同无穷远根。

### 5.2 模十七，T=10

此时
$$
c(\beta)=(6+9\beta,\,12+14\beta,\,15+6\beta,\,
2+10\beta,\,4+4\beta,\,2+16\beta),
$$
$$
D_0=13\beta^3+9\beta^2+2\beta+12,\qquad
D_1=2\beta^3+11\beta^2+10\beta+12.
$$
置 $q=\beta^2+4\beta+5$，则
$$
2D_0-13D_1=11q,\qquad
D_1\equiv5\beta+14\pmod q,\qquad q(4)=3\ne0.
\tag{16}
$$
两个线性／二次的普通短除再次返回常数。三次头 $13,2$ 非零，所有齐次根都保留。

### 5.3 模十一，T=0

只为简化显示，令 $v=1-\beta$；这是系数环上的普通仿射变换。实际中心为
$$
c=(10,\,1+v,\,v,\,0,\,9v-1,\,v+6).
$$
两个子式是
$$
D_0=v^3+7v^2+5v+1,\qquad
D_1=6v^3+8v^2+6v+10.
$$
置 $q=v^2+2v+7$，有
$$
D_1-6D_0=10q,\qquad
D_0\equiv10(v+1)\pmod q,\qquad q(-1)=6\ne0.
\tag{17}
$$
三次头 $1,6$ 非零。把此普通身份反代 $v=1-\beta$，给原参数 $\beta$ 上同一固定容量的互素证书。

### 5.4 模十一，T=−2

这里
$$
c(\beta)=(9+7\beta,\,3+5\beta,\,4+4\beta,\,
1+4\beta,\,2+6\beta,\,4+3\beta),
$$
$$
D_0=2\beta^3+4\beta^2+9\beta+5,\qquad
D_1=4\beta^3+10\beta^2+2\beta+6.
$$
令 $q=\beta^2+3\beta+9$，则
$$
D_1-2D_0=2q,\qquad
D_0\equiv8\beta+1\pmod q,\qquad q(4)=4\ne0.
\tag{18}
$$
仍无共同齐次根，三次头 $2,4$ 非零。

## 6. 固定六阶伴随及整个 QQ 二次代数的普通返回

在 (10) 原定义上一次固定容量 $3+3$ 的矩阵
$$
\mathcal S_Z(T)
=[D_0,\beta D_0,\beta^2D_0,D_1,\beta D_1,\beta^2D_1],
\tag{19}
$$
六行从次数零到五排列。令 $\mathcal R_Z(T)=\det\mathcal S_Z(T)$。这是明确的普通多项式定义，没有运行其展开，也没有另换一对输入。

由 (15)–(18)，(19) 约模在两个完整因子上都可逆。证明可以直接用 UFD：非零核会给两个互素三次式的二次 syzygy，次数迫两个乘子都为零。固定三次容量未因降头而变动，实际约模头均非零也排除了共同无穷远根。

现在在
$$
A_p=\mathbb Z_{(p)}[T]/(\widehat q_Z),\qquad
p=17\ (Z=2),\quad p=11\ (Z=-6)
$$
中考虑乘 $\mathcal R_Z$ 的真二阶矩阵 $M_{\mathcal R}$。其行列式 $\Delta$ 约模非零，故为非零有理常数。两个普通伴随依次给
$$
A(T,\beta)D_0(T,\beta)+B(T,\beta)D_1(T,\beta)
=\mathcal R_Z(T),
$$
$$
b(T)\mathcal R_Z(T)+c(T)\widehat q_Z(T)=\Delta.
\tag{20}
$$
第一式由 $\operatorname{adj}\mathcal S_Ze_0$ 定义两个次数至多二的乘子；第二式由 $\operatorname{adj}M_{\mathcal R}e_0$ 与首一短除定义。两式合并给整个 QQ 二次代数中的普通 $1$。

这一步只借约模证明定义的有理常数不是零，再以实际 QQ 伴随作原返回；没有从模素数空性裸升 QQ，也没有选择一个根或把未知 norm 当旧单位。

由 (8) 的同一点普通误差和 (9) 的三次齐性，
$$
D_i(c(\beta))=\gamma_T^3D_i(n)
\quad\text{模原分歧关联理想}.
$$
差式本身可按三次行列式逐项展开为 (8) 六个误差的普通组合。因而 (20) 给
$$
\boxed{
(\text{原外部 }T\text{ 分歧来源},\ D_0(n),D_1(n))=(1).
}
\tag{21}
$$
若需要节点／切向参数的关联模型，(9) 的 rank-two 分解把 $D_i(n)$ 再普通返回原 secant／tangent 方程。因此这是原实际中心的证书，绝非自由 Hankel 变量模型。

固定齐次三次在 $\beta=\infty$ 也不共零，故整条射影中心线都避开割线簇；实际原分歧斜率只需其中普通有限 $\beta$ 图，未加额外限制。

## 7. 对真实五坐标像的几何后果

原 $C_5$ 是有理正规五次从真实中心 $n$ 的一点投影。若有两个不同参数同像，$n$ 位于它们的割线上；若某参数不浸入，$n$ 位于其切线上。两者都满足第 3 节的普通必要子式，故由 (21) 排除。

因此该线性系统分离所有长度二的参数子概形；其真实射影映射是光滑嵌入。等价地，用有限双有理正规化读法，任何 node 会有两个原像，任何单枝非正规点必使全部坐标一阶项为零，这两种情形都已排除。于是
$$
\boxed{
g(T)\text{ 单位},\quad q'(T)-\beta q(T)=0
\quad\Longrightarrow\quad C_5\text{ 光滑}.
}
\tag{22}
$$
这一结论不要求假定节点落在 $U=0$。特别，位于 $U\ne0$ 的节点或 cusp 也由相同真实中心条件排除。

## 8. 与完整亏格二原图的衔接和准确剩余范围

由完整原梯度 (1a) 的同一来源，在非零 $q_i$ 图有
$$
u=U/q_i,\qquad u^2=-N_a/m_Z,\qquad u^3=-P_a.
$$
所以 $C_5\to C_4$ 有限、逐几何点双射并在 $U\ne0$ 处同构。在 (22) 已证的 $C_5$ 光滑范围内，两个简单根处的实际完成局部环夹在
$\overline{\mathbb Q}[[u^2,u^3]]$ 与 $\overline{\mathbb Q}[[u]]$ 之间，额外长度至多一；三重根 $Z=2,-6$ 的原两 jet 已给浸入，不增加该处长度。

[两简单根不能同时分歧及光滑五坐标亏格二排除](R150-appendix-unit211-Z-two-minus-six-both-simple-zero-roots-cannot-ramify-and-smooth-five-coordinate-genus-two-exclusion.md)，blob 65f4f85462793176b192430edde6be95d50b44c9，已经给出相应完整原证明。结合它，(22) 排除
$$
p_a(C_4)=2,\quad g(T)\in R^\times,\quad
q'(T)-\beta q(T)=0
\tag{23}
$$
的整个有限型原图。

这里 (21) 本身已经是带真实 secant／tangent 条件的普通单位证书；将 (22) 与已证光滑图空性合用时，有限型下降仍按几何覆盖：若原图非零，Zariski 引理给一个代数闭特征零几何点，该点的真实中心与真实斜率必落入已排的关联图。故全部幂零厚度随整空性消失，不需要在每个非平坦底上先选一个奇点节。

**仍保留活动简单根。** 本篇不能由外部开图空性直接把 $g(T)=0$ 的厚度删去，也不提供一个尚未显示的全局 $g(T)$ 普通零乘子。若继续研究剩余的亏格二奇异五坐标图，额外简单根分歧必须落在 $B$ 或 $C$ 的活动位置（$A$ 因 $U(A)$ 单位不可为简单零根）。该位置及其全部原 $P/N$、真均值、jet 和尺度相容仍是后继目标。

光滑 $(1,4)$ 型、非特殊 $Z$ 及全部原临界环的整空性仍未由本文解决。所有内容均为纯手推、普通矩阵和原来源运输；没有执行数学程序、试算、因式或任何冻结尾。
