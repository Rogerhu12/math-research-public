# 修错第2次输入：三邻完整仿射 D 列二次模型的九原标签与八源普通返回

会话：Astra-ISP-8542378f-20261127 / stable_kernel_return。  
日期：2026-11-29（UTC）。  
状态：**数学第1次调用已发生运行期 NameError；本稿登记第2次修错续行。**

3793已实际执行，0.114583746秒后因EDraw/EDRaw大小写不同失败，不是parse-only。修正仅为条件中的EDRaw改成EDraw，其余源码字节不变。原失败见[完整回执及修复决定](2026-11-29-whole-affine-first-name-error-and-explicit-repair-8542.md)。原source的version/first文案按一字节修复要求保留，不能用它们把本次记成新首次；外层明确attempt=2。源内mathematical_retries=0只计此次算法内部，不是历史总调用数。

## 1. 目标与原范围

只处理同一 R150 三邻、原 $m\ne0$、活动图完整 $K_4$、D 列仿射的整个原图。此前已用纯证明取得完整三 mean 二次恢复；第1次程序已开始计算但在D mean检查处发生NameError，没有返回完整九源。本次继续完成同一数学目标。

依赖：

- [整个负半权面排空与 1+2d 真单位](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-affine-nonneighbor-negative-half-face-is-empty.md)；
- [完整三 mean、真实 D 边积与二次恢复](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-affine-nonneighbor-full-means-quadratic-recovery.md)，blob $ac7dba2c4b4460f7d76ce4ffd65e9884fe270d19$，9995 字节。

新源建议路径：
$notes/2026\text{-}11\text{-}29\text{-}r150\text{-}affine\text{-}D\text{-}whole\text{-}quadratic\text{-}nine\text{-}original\text{-}casefix\text{-}8542.py$。

实际源 Git blob：
$8bb37de20ab5ac716f020adf9cbc665d5674caff$；
21999 字节；SHA256
$fa6b018c2ab69a9334892b77ffb633596057eed4c41fe0ad318d03f63087b5a1$。

只依赖 Python 标准库。内层从入口固定 120 秒和 1 GiB 地址空间；外层固定 135 秒。没有pilot、采点或额外验证运行。本次只修实现错误，不改数学定义、完整来源、算法、目标或原预算；外层明确数学第2次。原输入自设的一次后永久冻结对此一字节实现修复不再适用；其它数学失败及旧资源尾不因此重开。

## 2. 同一个原二次模型，不选一根

令 $\chi$ 始终为形式参数，
$$
C_\chi=2\chi^2+1,\qquad
R=\frac{9-5\chi}{17},\quad
d=\frac{8+5\chi}{34},\quad n=\frac{26-5\chi}{34},
$$
$$
\mathcal H=1+2d,\quad u=\frac{17-4\chi}{9},\quad
z=\frac{3du}{4n^2},\quad p=R\chi,
$$
$$
h=\frac{nR(\chi-1)}{3du},\quad
t=zh,\quad k=\frac{R(5d-2)}{6d},\quad
l=-\frac{nR}{3},\quad F=\frac{n(4d-1)}{6d},
$$
$$
J=-\frac{np}{3d},\qquad w=h+J.
\tag{1}
$$
不选取 $C_\chi$ 的某个复根；不把它作为数值代数数。源码在 $\mathbb Q(\chi)$ 上形成每一个原有理式，保留普通多项式分子／分母，直到完整联合返回。

所有 (1) 的原分母来自已付 $d,n,R,u,z$。增加一个有明确原付款的线性量
$$
A_\chi=161-45\chi.
$$
二次恢复已经由原三 mean 和真实 D 边积普通给出 $C_\chi=0$，所以准确身份
$$
A_\chi(161+45\chi)+\frac{2025}{2}C_\chi
=\frac{53867}{2}
\tag{2}
$$
支付 $A_\chi$ 为单位。不是以它的某个复点值非零作分母。

固定基本付款乘积为
$$
W_{\rm base}=(8+5\chi)(26-5\chi)(9-5\chi)
(25+5\chi)(17-4\chi)(161-45\chi).
\tag{3}
$$
其因子依次是原 $d,n,R,1+2d,u$ 的非零常数倍和 (2) 的新单位。源码会实际核 (2)。没有把 $C_\chi$ 本身放入单位乘积，也不反演 $\chi$、$\chi-1$、$h,p$ 或未知节点头。

## 3. 完整真实 Gram 与原评价代数

同一个三点评价代数是
$$
F_3(x)=x^3-(u+1)x^2+(u+2zn)x-z.
\tag{4}
$$
这是关于真实邻值 $x=v_i$ 的首一三维代数，和外部参数 $\chi$ 区分。每个运算只按 (4) 回到基 $(1,x,e=x^2-x)$。

实际 Gram 核条目为
$$
\begin{aligned}
b_{00}&=(R+\chi)/n,&
b_{01}&=-R(d+2)/(3d)-2\chi,&
b_{02}&=2n\chi/(3d),\\
b_{11}&=4n\chi+4nR/(3d),&
b_{12}&=2h-4n^2\chi/(3d),&
b_{22}&=2\chi/z.
\end{aligned}
$$
令 $B=(b_{ij})$ 对称，取
$$
H_\triangle=\begin{pmatrix}n&1/2&0\\1/2&1/2&0\\0&0&-zR/2\end{pmatrix},
\quad \mathsf A=BH_\triangle,
$$
$$
\mathsf D=
\begin{pmatrix}
\mathsf A&d(1,-2n/3,0)^{\mathsf T}\\
(2n/3,(1+2d)/6,0)&0
\end{pmatrix},\qquad
H_{\rm full}=H_\triangle\oplus d.
\tag{5}
$$
对同一真实行，前三个坐标是
$$
(\alpha,\xi,\eta)^{\mathsf T}=B(1,x,e)^{\mathsf T},
\qquad \zeta=1-\frac{2n}{3}x.
$$
它的原 $d$ 向量为
$$
d_\triangle=k+d-\frac n3v+he,\qquad d_D=\frac{2n}{3}.
\tag{6}
$$
源直接使用 (5) 的完整 $\mathsf Dd_{\rm vec}$ 及 $H_{\rm full}\mathsf D$。没有删除 D 坐标或其任何交叉项。

## 4. 全部原 mean 与全 N/P，先形成后返回

真实二次矩按
$$
Q_0=n\alpha^2+\alpha\xi+\frac12\xi^2-\frac12zR\eta^2,
$$
$$
Q_v=\frac12(\alpha+\xi)^2-zR\xi\eta-\frac12uzR\eta^2,
$$
$$
Q_e=-zR\alpha\eta-\frac12zR\xi^2-uzR\xi\eta
-\frac12zR(u^2-u-2zn)\eta^2
$$
形成。原完整 mean 是
$$
E=Q_0+d\zeta^2-2(\mathsf Dd_{\rm vec})_i-2d_i^2+4Fd_i.
\tag{7}
$$
另外实际核 $E_D=0$ 的已有原恒等式，避免在 $Q_2=\tau E/8$ 的 mean 运输中漏掉 D 项。

完整 $N_B/P$ 仍为
$$
N_B(X)=\frac12\tau((d_{\rm vec}-F1)X^2)
-(\tau X)\tau(d_{\rm vec}X)+F(\tau X)^2
+\frac14\tau(X\mathsf DX),
$$
$$
P(X)=\frac12\tau X^3-\frac32(\tau X)\tau X^2+(\tau X)^3.
\tag{8}
$$
(8) 中 D 的普通二阶／三阶矩分别为 $d\zeta^2,d\zeta^3$；最后二次项由整个 $H_{\rm full}\mathsf D$ 计算。不能从负半权旧源复制 $1-3z$：现在 $v^3=z+(1-2zn)v+(u+1)e$。

记原系数为 $E_0,E_1,E_2,N_0,N_1,N_2,P_0,P_1,P_2$。固定前八个标签：
$$
\begin{aligned}
S_1&=E_0,&S_2&=E_1,&S_3&=E_2,\\
S_4&=N_0,&S_5&=N_1-N_2,\\
S_6&=P_0-2zN_1,\\
S_7&=P_1-2(1-2zn)N_1,\\
S_8&=P_2-2(u+1)N_1.
\end{aligned}
\tag{9}
$$
后五项是同一个原 $m$ 的 $H/C$ 节点组合，保 $H_i=N_i+4m^3v_i^2$、$C_i=P_i+8m^3v_i^3$ 的准确共同消项。没有独立选择三个立方根。

## 5. 第九标签 Theta 的实际原 mean 消回

第九标签取
$$
\boxed{\Theta=(161-45\chi)(2\chi^2+1),}
\tag{10}
$$
而不是预先只计算二次关系的 gcd。这样完整原 mean 的消回不必反演 $161-45\chi$。

按原三 mean 定义
$$
q=24dQ_2=3dnE_0+\frac32dE_1,
$$
$$
m_{\rm src}=\frac{12dn}{R}
\left[\frac12(E_0+E_1)-\frac u2(nE_0+E_1/2)\right],
\qquad L=\frac{m_{\rm src}-q}{dR}.
$$
在 (1) 上，纯多项式普通身份为
$$
\boxed{\Theta=306L
=\frac{306}{dR}(m_{\rm src}-q).}
\tag{11}
$$
这是 $\mathbb Q(\chi)$ 中的完整有理恒等式，尚未取 $C_\chi=0$。程序用已经形成的实际三个 $E_i$ 逐项乘回 (11)，不得只代入此前纸面的 $q,m_{\rm src}$ 标量配方。

末端会把第九个乘子通过 (11) 完全消回前三个 mean，最后只对 (9) 的全部八个实际原标签作普通乘回。

## 6. 固定额外原单位与禁止的新开图

除 (3) 外，只取三个具有旧真实来源的单位：

1. $\det\mathsf A=2ab_{\rm wt}c\,G_{AB}G_{AC}G_{BC}$，由完整活动边及权单位支付；
2. $\operatorname{disc}(F_3)=\prod_{i<j}(v_i-v_j)^2$，由旧邻值差单位支付；
3. $N_1=-4m^3$ 模原 $H_1$，由同一个原 $m$ 和实际节点支付。

先形成三个准确有理式，每个分母仅许含 (3) 的付款支持。将其非零分子 primitive part 与 (3) 相乘为固定 $W$。若某个已付单位的有理像恒零，程序仅报准确直接原单位矛盾待纸面回填；不以 $W=0$ 的零目标假报成功。

没有新增未付因子、没有把全部 raw heads 都作为单位，没有把 $\Theta$ 或二次式本身当单位。

## 7. 唯一普通算法与明确终端

标准库有理多项式运算只用于这次新实际模型。源码先形成 (9)、(10)、(11)、全部分母付款及三项额外单位，然后才输出
$ALL\_NINE\_ORIGINAL\_SOURCES\_READY$。
该 checkpoint 不等于成功。

写九源 $S_i=n_i/d_i$，在 $\mathbb Q[\chi]$ 中作同一个完整 extended Euclid，保全部九项普通乘子并核
$$
\sum_{i=1}^9A_i n_i=g.
$$
只允许判断 $g$ 的全部支持是否被固定 $W$ 支付；判断采用实际 gcd、整除及乘回，不作数值根或另选复根。

唯一终端目标为
$$
W^{\deg g}.
\tag{12}
$$
若支持有任何未付因子，立即准确 INCONCLUSIVE，不换算法、不加节点、不抬预算或重跑。如果支持全付，实际进行目标除 $g$ 并对完整九分子乘回，再用同分母返回九个原有理来源。

最后用 (11) 消去第九个标签，把八个有理乘子的已付分母清除，要求实际返回
$$
\boxed{\sum_{i=1}^8B_i n_i=D_{\rm clear}W^{\deg g}.}
\tag{13}
$$
每个清分母仍要由 (3) 的支持付款，所有零乘子也保留。只有同一九来源、Theta 真消回、全部分母及完整八原普通乘回都成功，才允许 SUCCESS。

本次新图虽已降到二次必要商，也不能仅因某个节点在一个复根上非零就宣排空；上述完整来源与 (13) 是固定终端。

## 8. 资源、记录及未付范围

内层 120 秒、地址空间 1 GiB、外层 135 秒；修正字节尚未执行；已有数学第1次失败，本输入将是 **第2次**。不写可重算数据文件或编码 checkpoint，只输出小摘要：

- 全九源及三项额外单位的分子／分母度、项数、SHA256；
- 同点 D mean、线性头付款及 Theta 原 mean 乘回状态；
- 完整联合 gcd、小且可显示时的精确系数和全部付款支持；
- 固定目标、九标签及最后八原标签的普通乘子度／SHA／零状态；
- 同一完整乘回、时间、RSS、准确成功或未决状态。

负半权唯一首次已经完成，不是本次目标，也不会再次运行。修正字节尚未执行；即使本次成功，也只支付整个三邻完整 K4 的仿射 D 列分支。非仿射 D 列、其它原图与普通 ISP 最终结论仍须独立处理。
