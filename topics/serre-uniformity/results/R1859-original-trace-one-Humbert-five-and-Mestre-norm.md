# R1859　真实迹一图的固定 H5、最小椭圆次数与未标记 Mestre 范数

**可信度：已证明（所列真实异常输入内）；尚未给绝对异常素数界。**

2026-12-04，Astra-serre-c6b3cebf-20261204。纸笔推导。沿 [R1858](R1858-original-Humbert-four-reduction-and-nonzero-Igusa-pullback.md) 的非 CM $E/\mathbf Q$、真实异常 $p>37$、给定非分裂 Cartan $C_0$ 及实际虚二次商域 $K$。本篇另取
$$
\left(\frac5p\right)=-1,\qquad
g^2-g-1=0\quad(g\in C_0).
$$
两根为 $g,g'=1-g=-g^{-1}$，均非标量、范数 $-1$。仍用原主极化图商 $(A_g,\lambda_g)$，不假定它有 $\mathbf Q$ 模型。

本文把此真实点置入固定 $H_5$，准确恢复 $p$ 与 $j(E)$，并在涵盖所有此类点的两张模图上计算**未标记** Mestre 障碍。主图的必要条件为
$$
30G+4\in N_{\mathbf Q(\sqrt{5\delta})/\mathbf Q}
             \bigl(\mathbf Q(\sqrt{5\delta})^\times\bigr),\qquad
K=\mathbf Q(\sqrt\delta),\quad \delta<0. \tag{1}
$$
备用图的对应范数却恒成立，不能据之排该图。所有条件都作用于真实有理粗模点；没有把模域替成定义域。

## 1　实际 O5 作用与全部整自同态

取
$$
T=\begin{pmatrix}0&1\\1&1\end{pmatrix},\qquad
S=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
$$
$T(x,gx)=(gx,(1+g)x)$，所以它保 $\Gamma_g$，并下降为 Rosati 自伴的整自同态，满足 $T^2-T-1=0$。由此得到
$$
\mathcal O_5=\mathbf Z[(1+\sqrt5)/2]\hookrightarrow
\operatorname{End}(A_g)^\dagger,\qquad
S T S^{-1}=1-T. \tag{2}
$$
非标记粗点在固定 Humbert 曲面 $H_5(\mathbf Q)$；两 RM 标记的实际交换域是 $K$。

这里可确定整个整自同态环。任一自同态在 $E^2$ 的同源坐标中为 $U\in M_2(\mathbf Q)$，且 $pU\in M_2(\mathbf Z)$。与 R1858 的同构整性证明相同，$\operatorname{im}((pU)[p])\subset\Gamma_g$ 迫 $pU\equiv0\pmod p$，故 $U$ 整。反向而言，整矩阵保图即下降。于是
$$
\operatorname{End}(A_g)=
\left\{
\begin{pmatrix}a&b\\c&d\end{pmatrix}\in M_2(\mathbf Z):
c\equiv b,\quad d\equiv a+b\pmod p
\right\}. \tag{3}
$$
Rosati 是转置。这不是只在模 $p$ 猜出的代数；分母已由实际同源整性排除。

对称矩阵模标量以 $(b,z)\in\mathbf Z^2$ 表示，$d-a=b+pz$，其 Humbert 判别式为
$$
\begin{aligned}
\mathscr D(b,z)
&=(d-a)^2+4b^2\\
&=5b^2+2pbz+p^2z^2
 =\frac{(5b+pz)^2+4p^2z^2}{5}. \tag{4}
\end{aligned}
$$
$z=0$ 时原始方向只有 $\pm T$ 模标量，判别式 $5$。$z\ne0$ 时，因为 $p\equiv\pm2\pmod5$，$|z|=1$ 的最小 $|5b+pz|$ 为 $2$；$|z|\ge2$ 给更大值。因此第二个独立自伴方向的最小判别式**精确为**
$$
\frac{4(p^2+1)}5. \tag{5}
$$
等号由 $z=\pm1$ 及最近的 $b$ 达到，且该方向原始。由 (4)–(5)，判别式 $5$ 的两个 RM 标记恰为 $T,1-T$；R1858 的 $\operatorname{Aut}_{\rm pp}(A_g)=\{\pm1\}$ 不识别它们，故 (2) 的交换域恰为 $K$。

## 2　从主极化曲面恢复 p 与 j

非 CM $E^2$ 的每条椭圆子簇都是原始 $(u,v)\in\mathbf Z^2$ 所给 $(u,v)E$。它与 $\Gamma_g$ 的交为零：交中的点先因 $\gcd(u,v)=1$ 属 $E[p]$，继而满足 $(ug-v)P=0$；$u,v$ 不同时被 $p$ 整除，且非标量 $g$ 没有 $\mathbf F_p$ 特征值，所以 $ug-v$ 可逆。

故 $\phi_g$ 在这条椭圆上同构，所得椭圆仍与 $E$ 几何同构，其主极化限制度为
$$
p(u^2+v^2). \tag{6}
$$
于是 $A_g$ 的最小椭圆极化次数为 $p$，达到它的仅为两条坐标轴的像。主极化同构类因此恢复 $p$ 及 $j(E)$；不同 $p$ 的非 CM 真图粗点不可能相同。

固定 $p,j(E)$，R1858 的整正交同构分类只允许
$g\mapsto\pm g,\pm g^{-1}$。其中迹为 $1$ 的只有 $g,g'$，两者给同一原 Cartan。因此忘记 RM 标记没有丢掉原真 Cartan 的几何数据。

## 3　真外分歧处的两个椭圆因子与度五同源

在任一实际 $q\ge5$、$q\mid\operatorname{disc}K$ 的几何好纤维上，R1858 给
$\kappa=\operatorname{diag}(i,i)S$ 和两条度二椭圆子簇。置
$$
B=2T-I=\begin{pmatrix}-1&2\\2&1\end{pmatrix}.
$$
有 $B^2=5I$，$\kappa B=-B\kappa$。在原 $\operatorname{Graph}(\pm i)$ 上，
$$
B(x,\pm ix)=((-1\pm2i)x,(2\pm i)x),
$$
所以它交换两条特征椭圆曲线，并在 $E$ 坐标中由 Gaussian 范数为 $5$ 的同源 $-1\pm2i$ 给出。图交群各阶 $p$，$p\ne5$，下降到两个商椭圆后仍是次数 $5$ 的同源。

这是每个真分歧位上 $H_4\cap H_5$ 的实际约化信息。$q=5$ 时允许该同源不可分；它不是原 $E/\mathbf Q$ 的有理五同源，也不将不同 $q$ 的 CM 提升强认成同一域。

## 4　所有真实点的两张有理模图

采用 Cowan–Martin 已刊论文 Proposition 2.3 的坐标；大写 $G,H$ 与图元 $g$ 区别。由于 $A_g$ 在 $K$ 是实际 Jacobian，且 (2) 的 RM 定义在 $K$，该命题可用于真实的 $(C_g,\mathrm{RM})/K$。

主图为
$$
\begin{aligned}
z^2=f(G,H)
=2(&-972G^5-324G^4-27G^3-4500G^2H\\
   &-1350GH+6250H^2-108H),\\
(I_2:I_4:I_6:I_{10})
&=(24G+6:9G^2:81G^3+18G^2+36H:4H^2).
\end{aligned} \tag{7}
$$
备用图为
$$
(I_2:I_4:I_6:I_{10})=(8:1:3:t),\qquad
t\ne0,\qquad z^2=t(3125t-8). \tag{8}
$$
剩下的 $(0:0:0:1)$ 有额外自同构，且其 RM 定义要求 $\sqrt5\in K$，不属于本篇真点。

现在说明 (7) 中 $G,H$ 确在 $\mathbf Q$，而不是仅在 $K$。该文 Proposition 2.3、Remark 2.4 表明：同一未标记 Igusa 点若有两组不同 $(G,H)$，则落在
$$
X_6:\quad32H^2-4G^2H-G^5=0,
$$
其 Jacobian 含判别式 $6$ 的不定四元数除代数的极大整环。真图的几何自同态代数却为 $M_2(\mathbf Q)$；四维除代数不可能嵌入同维的分裂矩阵代数。因此此二义性在真图上不存在。对有理粗点取 Galois 共轭遂得 $G,H\in\mathbf Q$。备用图的 $t$ 由 Proposition 2.3 唯一，也在 $\mathbf Q$。

真图自同构只有 $\pm1$，所以主图有
$$
H\,z\,(8H-9G^2)\ne0. \tag{9}
$$
这正是该文 Theorem 5.1 及其证明 §5.2 排除额外自同构的条件。两例外 $G=-3/10,-2/15$ 的非奇异定向点要求 $\sqrt5\in K$（该文 §5.1）；虚二次 $K$ 不满足，故
$$
U=(10G+3)(15G+2)\ne0. \tag{10}
$$

以下也将证明：实际 $K$ 的方类就是 (7) 的 $f(G,H)$，或 (8) 的 $t(3125t-8)$。此处不只依赖双覆盖在一般点的双有理解释。

## 5　未标记 Mestre 障碍恰为实际下降类

记 $\mathcal D$ 为无额外自同构的 $C_g$ 的 Mestre 圆锥。R1858 已证曲线的 $\mu_2$ 下降类为 $(K/\mathbf Q,-1)$。对每个完备域 $L=\mathbf Q_v$：

- 强 Torelli 与有效下降给：该类消失当且仅当曲线在 $L$ 有模型。
- Cowan–Martin Theorem 4.1 给：曲线在 $L$ 有模型当且仅当 $\mathcal D(L)\ne\varnothing$。

每个局部 $\operatorname{Br}(L)[2]$ 至多有两个元素，两类因而相同；Brauer–Hasse–Noether 的单射给
$$
[\mathcal D]=(K/\mathbf Q,-1)
\quad\hbox{于 }\operatorname{Br}(\mathbf Q)[2]. \tag{11}
$$
这里使用 $H^2(L,\mu_2)\hookrightarrow\operatorname{Br}(L)$ 的 Kummer 单射，并没有只从某一个已分裂域猜障碍。

主图中，该文 §4.2、印刷 p.512 的有理二次型 $Q_4$ 与 Mestre 圆锥在 (9) 下于 $\mathbf Q$ 等价。其 Gram 矩阵满足
$$
(A_{22},A_{23},A_{33})
=(30,-120G+6,600G^2+4G+6),\qquad
\det A=-9600 f(G,H).
$$
先按第 $2$、第 $3$ 坐标做 Schur 消元，因对应主子式为 $24U$，得到
$$
Q_4\sim_{\mathbf Q}
\left\langle30,\frac45U,-\frac{400f(G,H)}U\right\rangle. \tag{12}
$$
R1858 的实障碍非零，所以 (12) 在 $\mathbf R$ 无非零零点。首系数正，必正定，故 $\det A>0$，即 $f(G,H)<0$。另一方面 (7) 来自真实 $K$ 定义的 RM 点，所以 $f(G,H)$ 在 $K$ 为平方。负有理数在虚二次 $K$ 成平方，必生成 $K$。因此可准确取
$$
\delta=f(G,H)<0,\qquad K=\mathbf Q(\sqrt\delta). \tag{13}
$$

同理，备用图的原有理 Mestre 型是
$$
\left\langle2,5t,-(3125t-8)\right\rangle, \tag{14}
$$
见该文 §4.3、印刷 p.515。实处无点迫它正定，故 $0<t<8/3125$。其定向方类 $t(3125t-8)<0$ 在 $K$ 为平方，准确给该 $K$。因此两个图的方类识别均覆盖所有真点，无漏掉双有理图的特殊实分支。

## 6　主图的新范数条件

对角圆锥 $\langle a,b,c\rangle$ 的 Brauer 类为 $(-ab,-ac)$。从 (12) 得
$$
[\mathcal D]=(-6U,30\delta/U)=(-6U,5\delta). \tag{15}
$$
后一等式因为两第二参数之比 $6/U$ 模平方等于 $6U=-(-6U)$，而 $(a,-a)=0$。将 (11)、(13) 代入，并用 $(-1,5)=0$，得到
$$
(6U,5\delta)=0. \tag{16}
$$

该文 (2.2) 的有理参数变换在 (10) 下给
$$
\begin{aligned}
M&=30G+9=m^2-5n^2,\\
H&=\frac{m(30G+9)(15G+2)+9(250G^2+75G+6)}{6250},\\
z&=\frac{n(30G+9)(15G+2)}{25}.
\end{aligned} \tag{17}
$$
由 $G,H\in\mathbf Q$ 得 $m\in\mathbf Q$，由 $z\in\sqrt\delta\,\mathbf Q$ 得 $n=n_0\sqrt\delta$，$n_0\in\mathbf Q$。所以
$$
M=m^2-5\delta n_0^2
$$
本来就是 $F=\mathbf Q(\sqrt{5\delta})$ 的范数。又
$6U=(30G+9)(30G+4)$。因此 (16) 准确等价于 (1)。

因为 $F$ 为虚二次域，必要有
$$
G>-2/15,
$$
而在每个于 $F$ 惰性的有限素数 $r$，还必要
$$
v_r(30G+4)\equiv0\pmod2. \tag{18}
$$
(18) 是有限素处的真实限制，不仅是实数正性。

给一个能通过实下降条件、仍被有限位排除的明确有理粗模候选：
$$
G=\frac7{30},\qquad
m=\frac{18}7,\qquad n=\frac{2\sqrt{-23}}7,\qquad
H=\frac{1961}{21875},\qquad
z=\frac{176\sqrt{-23}}{175}. \tag{19}
$$
代 (17) 得 $M=16$、$30G+4=11$、$U=88/3$。$H(8H-9G^2)\ne0$，$\delta=z^2<0$，(12) 的各有序主子式 $30,24U,-9600\delta$ 都正，故实 Mestre 障碍与真图的实障碍相同。此点也不在 $X_6$：$2/25<H<1/10$、$0<G<1/4$ 使 $32H^2>128/625$，而 $4G^2H+G^5<1/40+1/1024$。

然而 $K=\mathbf Q(\sqrt{-23})$、$F=\mathbf Q(\sqrt{-115})$，$-115\equiv6\pmod{11}$ 是非平方，所以 $11$ 在 $F$ 惰性，而 $v_{11}(30G+4)=1$。故 (1) 失败，(19) 不可能来自本篇任何真实迹一图。它只是被排除的 $H_5$ 粗模候选，不是异常椭圆曲线或 Serre 反例。

## 7　备用图上的恒等边界

对 (8) 取 $\delta=t(3125t-8)$，由 (14) 得
$$
[\mathcal D]=(-10t,5\delta).
$$
与实际类 $(\delta,-1)$ 比较，形式上得到
$10t\in N_{\mathbf Q(\sqrt{5\delta})/\mathbf Q}(F^\times)$。但
$$
(125t)^2-5\delta=40t,\qquad
10t=N_{F/\mathbf Q}
\left(\frac{125t+\sqrt{5\delta}}2\right). \tag{20}
$$
所以这一范数在整个备用图上恒成立，其未标记 Mestre 类本来就等于 $(\delta,-1)$。仅有 $\delta<0$ 给出的 $0<t<8/3125$，不能把 (20) 再算为排除。

## 8　使用边界与文献

固定 $H_5$、恢复 $p$ 的最小椭圆次数、增长的第二独立判别式，以及主图有限位范数是同时适用于实际点的条件。本文不声称这些条件的共同有理点有限，不声称主图范数在每个候选上失败，也不把备用图恒等式作为新障碍。实际分歧、原异常像及全部全局条件仍保留。

原模图、三图完备性、$X_6$ 的 QM 解释、Mestre 等价与所引二次型都取自：

A. Cowan and K. Martin, *Moduli for rational genus 2 curves with real multiplication for discriminant 5*, Journal de Théorie des Nombres de Bordeaux **36** (2024), no. 2, 493–525, [DOI](https://doi.org/10.5802/jtnb.1286)，[刊本全文](https://www.numdam.org/item/10.5802/jtnb.1286.pdf)。对应位置：(2.1)–(2.2)、Proposition 2.3、Remark 2.4、Theorem 4.1、§4.2 的 $Q_4$、§4.3、Theorem 5.1 及 §§5.1–5.2。本文保留作者明确指出的边界：一般有理 $(G,H)$ 而 $z$ 非有理时，不能采用其后只在定向域等价的简化圆锥冒充 $\mathbf Q$ 等价。

真实图、整同构与下降类见 [R1858](R1858-original-Humbert-four-reduction-and-nonzero-Igusa-pullback.md)。本篇 (3)–(6)、(11)–(20) 是把该真实输入与刊本有理二次型连接后的纸笔推导。
