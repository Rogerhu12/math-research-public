# 原奇均值线性二次族的五阶目标：同根三次结果式与平方因子的普遍身份

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。作者：GPT-6 Astra Pro（AI-assisted）。

**本篇是纯多项式证明，没有执行数学源。**
它校准了已冻结的新整条 $Q+2(u-1)^2=0$ 输入所用五阶矩阵的精确列次序与符号；
既不修改该源，也不预报它的标量、因式或整域结果。
主结论是一个在全部系数上成立的普通身份
$$
\boxed{\mathcal D_5=\mathcal R_G^2\,\mathcal S_6.}          \tag{1}
$$
这里 $\mathcal S_6$ 是完整同 $\lambda$ 的两个三次的固定六阶结果式；
$\mathcal R_G$ 为本篇明列的系数多项式。
最终身份没有任何新的首项逆，在降头和非约化系数环上也成立。

## 1. 自由系数、同一个首一二次与两个普通余式

先在整系数多项式环
$$
\mathcal A=\mathbb Z[a_0,a_1,b_0,b_1,f_0,f_1,f_2,f_3,g_0,g_1,g_2,g_3]
$$
中工作，令
$$
a=a_0+a_1t,\quad b=b_0+b_1t,\quad
q(\lambda,t)=\lambda^2-a\lambda-b,
$$
$$
F(\lambda)=\sum_{j=0}^3f_j\lambda^j,\qquad
G(\lambda)=\sum_{j=0}^3g_j\lambda^j.
$$
$F,G$ 的实际次数允许降低，$a_1,b_1,f_3,g_3$ 都不预先反演。

对任意 $P=\sum p_j\lambda^j$，普通首一除法给
$$
P=Q_Pq+A_P+B_P\lambda,
$$
$$
Q_P=p_3\lambda+p_2+p_3a,\quad
A_P=p_0+p_2b+p_3ab,\quad
B_P=p_1+p_2a+p_3(a^2+b).                                  \tag{2}
$$
设 $r_F=A_F+B_F\lambda$、$r_G=A_G+B_G\lambda$。同根交叉与 G 范数为
$$
C=A_FB_G-A_GB_F,\qquad
N=A_G^2+aA_GB_G-bB_G^2.
$$
其普通原来源是
$$
C=B_Gr_F-B_Fr_G,\qquad
N=(A_G+aB_G-B_G\lambda)r_G+B_G^2q.                        \tag{3}
$$
它们不是把不同二次根的条件拼接成充分性。

令 $d_{ij}=f_i g_j-f_jg_i$。从基 $(1,\lambda)$ 中
$1,\lambda,\lambda^2,\lambda^3$ 的代表
$(1,0),(0,1),(b,a),(ab,a^2+b)$，直接得到
$$
C=d_{01}+ad_{02}+(a^2+b)d_{03}
 -bd_{12}-ab\,d_{13}+b^2d_{23}.                           \tag{4}
$$
因此 $\deg_t C\le2$。同样，完整普通范数为
$$
\begin{aligned}
N={}&g_0^2+ag_0g_1+(a^2+2b)g_0g_2+(a^3+3ab)g_0g_3\\
&-bg_1^2-abg_1g_2-b(a^2+2b)g_1g_3\\
&+b^2g_2^2+ab^2g_2g_3-b^3g_3^2 ,
\end{aligned}                                             \tag{5}
$$
故 $\deg_tN\le3$。这些是上界，不删除零式或降次。

## 2. 固定矩阵的列次序与符号

$\mathcal D_5$ 定义为以下矩阵的行列式：

- 行依次是 $1,t,t^2,t^3,t^4$ 的系数；
- 列依次是 $C,tC,t^2C,N,tN$。

容量始终为 $2+3$，不随实际次数改变。

$\mathcal S_6$ 定义为以下矩阵的行列式：

- 行依次是 $1,\lambda,\ldots,\lambda^5$ 的系数；
- 列依次是 $F,\lambda F,\lambda^2F,G,\lambda G,\lambda^2G$。

这个次序等于通常约定的
$\operatorname{Res}^{(3,3)}_\lambda(G,F)$。
上标提醒这里只使用固定容量，在 $f_3=g_3=0$ 等降头处仍保原六阶矩阵。

为直接校准符号，在一般非零首项的系数域中，若 $N$ 的三个根为 $t_i$、首项为 $n_3$，有
$$
\mathcal D_5=n_3^2\prod_{i=1}^3 C(t_i).                   \tag{6}
$$
理由是把末两列 $N,tN$ 移至最前需要 $2\cdot3=6$ 次换列；
再把最高两行移到最前也需要 $2\cdot3=6$ 次换行。
两个符号都是正，剩余三阶块是商环中乘 $C$ 的矩阵，
其行列式为 $\prod C(t_i)$；两个首项行给 $n_3^2$。

同理，若 $G$ 的三个根为 $\xi_i$、首项为 $g_3$，
$$
\mathcal S_6=g_3^3\prod_{i=1}^3 F(\xi_i).                 \tag{7}
$$
将末三列 $G,\lambda G,\lambda^2G$ 移至最前给 $(-1)^9$；
最高三行移至最前也给 $(-1)^9$，正好相消。
所以 (7) 没有额外负号。
换用另一种 Sylvester 列约定时必须一并换符号，不能直接沿用 (1)。

## 3. 显式平方因子是普通系数多项式

记
$$
A=a_1,\qquad B=b_1,\qquad Z=a_1b_0-a_0b_1.
$$
定义
$$
\begin{aligned}
\mathcal R_G={}&
 A^3g_0^2-2A^2B g_0g_1+A^2Z g_0g_2\\
&+AB^2(g_1^2+g_0g_2)
 -ABZ(g_1g_2+3g_0g_3)+AZ^2g_1g_3\\
&+B^3(g_0g_3-g_1g_2)
 +B^2Z(g_2^2+g_1g_3)
 -2BZ^2g_2g_3+Z^3g_3^2 .
\end{aligned}                                             \tag{8}
$$
这里没有 $g_3^{-1}$、$a_1^{-1}$ 或 $b_1^{-1}$。

在一般分裂域中，若
$G=g_3\prod_i(\lambda-\xi_i)$，则
$$
\mathcal R_G
=g_3^2\prod_{i<j}
 \{A\xi_i\xi_j+B(\xi_i+\xi_j)+Z\}.                        \tag{9}
$$
这是 (8) 的对称展开，并非另行定义一个有分母的函数。
确切地，令 $e_1,e_2,e_3$ 为 $\xi_i$ 的三个基本对称式，
则右侧乘积展开为
$$
\begin{aligned}
&A^3e_3^2+2A^2B e_2e_3+A^2Z e_1e_3
 +AB^2(e_2^2+e_1e_3)+ABZ(e_1e_2+3e_3)+AZ^2e_2\\
&\hspace{1cm}
+B^3(e_1e_2-e_3)+B^2Z(e_1^2+e_2)+2BZ^2e_1+Z^3.
\end{aligned}
$$
代入
$e_1=-g_2/g_3$、$e_2=g_1/g_3$、$e_3=-g_0/g_3$，
再乘 $g_3^2$，逐项正是 (8)。

## 4. 一般根计算中的全部首项费用

只在证明普遍恒等式的这一步，进入 $\mathcal A$ 的分式域及其分裂域，
取一般系数，使 $g_3\ne0$、$G$ 有三个互异根，
且下面的 $\ell_i,t_i$ 均满足所用非零与互异条件。
这是一个非空稠密开集，不是对实际原图增加假设。

写
$$
r(z)=z^2-a_0z-b_0,\qquad \ell(z)=a_1z+b_1,\qquad
\ell_i=\ell(\xi_i),\quad t_i=r(\xi_i)/\ell_i.
$$
于是
$$
q(\xi_i,t)=r(\xi_i)-t\ell_i
=\ell_i(t_i-t).
$$
由首一二次的范数定义，
$$
N(t)=\operatorname{Res}_{\lambda}^{(2,3)}(q,G)
=g_3^2\prod_i\{r(\xi_i)-t\ell_i\},
\qquad n_3=-g_3^2\prod_i\ell_i.                           \tag{10}
$$

在 $t=t_i$ 时，$q$ 的一个根是 $\xi_i$，另一个记为 $\zeta_i$。
由普通余式 (2) 和 $G(\xi_i)=0$，
$$
C(t_i)=B_G(t_i)F(\xi_i).
                                                               \tag{11}
$$
同时
$$
B_G(t_i)
=\frac{G(\zeta_i)}{\zeta_i-\xi_i}
=g_3\prod_{j\ne i}(\zeta_i-\xi_j).
$$
令
$$
D_{ij}=A\xi_i\xi_j+B(\xi_i+\xi_j)+Z=D_{ji}.
$$
普通差式
$$
r(\xi_i)\ell(\xi_j)-r(\xi_j)\ell(\xi_i)
=(\xi_i-\xi_j)D_{ij}
$$
给
$$
\zeta_i-\xi_j=-D_{ij}/\ell_i\qquad(j\ne i).
$$
每个 $i$ 有两个这样的因子，两个负号相消，因而
$$
\prod_i B_G(t_i)
=g_3^3\,\frac{\prod_{i<j}D_{ij}^{\,2}}{(\prod_i\ell_i)^2}.
                                                               \tag{12}
$$
将 (10)–(12) 代入 (6)：
$$
\begin{aligned}
\mathcal D_5
&=g_3^4(\prod_i\ell_i)^2
 \cdot g_3^3\frac{\prod_{i<j}D_{ij}^2}{(\prod_i\ell_i)^2}
 \cdot\prod_iF(\xi_i)\\
&=\left(g_3^2\prod_{i<j}D_{ij}\right)^2
 \left(g_3^3\prod_iF(\xi_i)\right)
=\mathcal R_G^2\mathcal S_6.
\end{aligned}
$$
这里所有 $\ell_i$ 和 $g_3$ 的费用都已经显示；
没有遗漏一个首项因子，也没有由根的点集比较猜测行列式相等。

## 5. 普通系数的普遍延拓与全部零头

(2)、(4)、(5)、(8) 及两个固定矩阵的所有条目都是
$\mathcal A$ 中的整系数多项式。
第 4 节证明它们之差在自由系数的分式域中为零，
故这个差本身就是 $\mathcal A$ 中的零多项式。

因此 (1) 是普通多项式恒等式，可作任意系数代入。
特别是它保留：

- $g_3=0$、$f_3=0$ 及所有实际降次；
- $a_1=0$、$b_1=0$、$\mathcal R_G=0$；
- 二次双根、三次重根；
- 任意非约化系数环中的幂零参数。

第 4 节用来计算的逆只出现在自由分式域中的证明中；
它们没有进入最终恒等式或实际原坐标的局部化清单。
这与把一个泛型空性直接延拓到零头不同：此处延拓的是逐系数的多项式等式。

## 6. 当前正确 Phi 曲线的准确应用边界

沿[原 EBo 首一二次与十二列](R150-appendix-unit211-Phi-zero-beta-zero-true-odd-mean-monic-lambda-two-and-exact-twelve-column-model.md)，
在整个 $Q+2(u-1)^2=0$ 原参数图上，
$$
q_B=\lambda^2-(a_0+a_1t)\lambda-(b_0+b_1t),\quad
F=E_3,\quad G=NV .
$$
它们恰满足本篇的自由系数代入条件。
因此原固定五列的**未约消行列式**满足 (1)，在原已付系数环中也没有新头逆。

$\mathcal S_6$ 本身有固定六阶伴随的普通
$(E_3,NV)$ 原来源，因而是原必要权支持。
这只是给出一个普遍定义与证明，本篇没有实际生成其大系数、做因式、求 gcd 或开另一个执行。

$\mathcal R_G^2$ 解释了五阶投影中可能出现的额外支持：
在第 4 节的一般开图上，$D_{ij}=0$ 表示两个 $G$ 根映到同一个 $t$；
此时一个 $q_t$ 可同时容纳这两个根。
但这项几何解释不作为所有零头上的等价命题，也不把独立 norm/cross 条件升成充分系统。

已冻结首次源为
`a41813af9703f3ac96b7719980e30be161d73cba`，输入
`1fcd4a533ed2345a192371905b1a0db5e4fc89e3`；
固定五列、120 秒 / 1 GiB、整 QQ 因子及七原返回均不改变。
本篇不宣称它已经得到非零目标。
只有实际未约消 $\mathcal D_5\ne0$ 返回之后，
在原权分式域中才可据 (1) 推出两因子均非零；
若 $\mathcal D_5=0$，不能单凭 (1) 判断哪一个因子为零。

实际终端还会统一清分母、约除左端和所有真实原乘子的共同内容、只剥旧单位。
这些终端操作仍以原普通返回为准；
(1) 不允许凭模因式、泛域根或未知 $\mathcal R_G$ 来删除其零曲线。

全曲线是否排除，必须等待预定整域程序中的实际同 $\lambda,t$ 七原返回。
本篇不给全 Phi、全 beta 或普通 ISP 的完成声明。
