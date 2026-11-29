# 首次输入：三邻仿射 D 列 d=-1/2 的完整原九标签与八源普通返回

会话：Astra-ISP-8542378f-20261127 / stable_kernel_return。  
日期：2026-11-29（UTC）。  
状态：**新来源已冻结，数学执行次数为 0。**

## 1. 目标、原范围与文件

本输入只处理 R150 中三邻、$m\ne0$、完整活动 $K_4$、仿射 D 列且 $d=-1/2$ 的同一实际闭面。不处理整个仿射列、不处理一般 $K_4$，不重跑 AD0、AB0 或任何已经完成的目标。

纯证明输入是：

- [仿射 D 列内部三角和为原单位](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-affine-nonneighbor-column-triangle-sum-is-a-unit.md)；
- [特殊面全部 mean 单参数恢复](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-affine-nonneighbor-half-negative-weight-all-means-univariate-recovery.md)，原文 blob `85db1b93fcd13a436bac4f8e4b8860c56fe7af4f`。

建议源文件：
`2026-11-29-r150-affine-D-negative-half-nine-original-sources-first-8542.py`。

源码字节数 **21647**；SHA256：
`8e2f52e2662d34ae3d3f7173a0319032a1d5447aebdbe5b3c3792a0c336e1ef9`。

源只依赖 Python 标准库。内层从入口固定 `signal.alarm(120)` 和 `RLIMIT_AS=1 GiB`；外层固定 **135 秒**。不安装依赖。没有 pilot、预计算、点采样、数值筛查、预先运行或后续同目标更换算法／预算。root 发表登记后才进行唯一首次执行。

## 2. 真参数与全部已付分母

先前证明在原商中支付
$$
b=k-1,\quad A=b+2=k+1,\quad \lambda=Au
$$
都为单位，其中 $k=2f-1$，$f$ 是实际内部三角和，不能把这里的 $b$ 混为原活动权 $b_{\rm wt}$。

固定多项式
$$
K=(b-1)(b-3),\quad T=9b^3-40b^2+25b-12,\quad
J_2=13b^2-53b+24,
$$
$$
S=(b-4)T+3J_2,\quad K_0=-b^3+b^2-2b+6,\quad
V=K_0T-b(2b-3)S.
$$
全部 $K,T$ 零面已经由纯证明的原 mean 普通返回排除；$V=\lambda KT$ 由同一来源成为单位。

同一参数恢复固定为
$$
p=-2bS/(AT),\quad \lambda=V/(KT),\quad
u=\lambda/A,\quad z=-\lambda b/(3A^2),
$$
$$
t=(p-b)/6,\quad
h=AK(2S+AT)/(2V),\quad J=-S/T,\quad w=h+J.
\tag{1}
$$
这里 $h=t/z$、$J=Ap/(2b)$ 是严格相同的有理式。程序采用 (1) 的简式，不反演 $h,p,J_2$ 或未知节点多项式。

固定基本已付乘积
$$
W_{\rm base}=bAKTV.
\tag{2}
$$
所有中间标量在 $\mathbb Q(b)$ 上作精确有理运算；每个最终来源和额外单位的分母都要通过 (2) 的真实 gcd 除法、逐次乘回，证明全部因子来自已经付款的单位。任何分母未通过立即停止，不以泛型表达替代整原面。

## 3. 真矩阵、完整原 mean 与原 N/P

原评价代数始终为同一个
$$
\mathscr A=\mathbb Q(b)[x]/[x^3-(u+1)x^2+(u+3z)x-z].
\tag{3}
$$
这是形式上的首一三维乘法，不是把三根当成自由采样点。回到基 $(1,x,e=x^2-x)$ 后的系数由旧邻值差单位传回真实三个节点评价。

实际核矩阵为
$$
B=
\begin{pmatrix}
(2b+p)/3&2-p&-J\\
2-p&3p-2A&2h+3J\\
-J&2h+3J&p/z
\end{pmatrix},
\quad
H=\begin{pmatrix}3/2&1/2&0\\1/2&1/2&0\\0&0&-z\end{pmatrix}.
$$
程序直接取 $\mathsf A=BH$，并保全部 D 块
$$
\mathsf D=
\begin{pmatrix}
\mathsf A&(-1/2,\,1/2,\,0)^{\mathsf T}\\
(1,\,0,\,0)&0
\end{pmatrix},\qquad
H_{\rm full}=H\oplus(-1/2).
\tag{4}
$$
右上三项为 $(-1/2,1/2,0)^{\mathsf T}$；左下为 $(1,0,0)$。它们分别是真 $d\,G_D$ 与 $\tau_\triangle((1-v)\,\cdot)$，不是补出来的辅助矩阵。

真实第 $i$ 行在前三点坐标是
$$
\alpha=(2b+p)/3+(2-p)x-Je,\quad
\xi=(2-p)+(3p-2A)x+(2h+3J)e,
$$
$$
\eta=-J+(2h+3J)x+(p/z)e,\qquad \zeta=G_{iD}=1-x.
\tag{5}
$$
原 $d_i,F$ 为
$$
d_\triangle=k-\tfrac12+(\tfrac52-k)v+he,\quad d_D=1,\quad F=k/2.
$$
程序按原定义形成全部三个 mean 系数
$$
E_i=\tau(G_i^2)-2(\mathsf Dd)_i-2d_i^2+4Fd_i.
\tag{6}
$$
特别 $\tau(G_i^2)$ 保有 $-\zeta^2/2$，$(\mathsf Dd)_i$ 保有 $-(1-v_i)/2$；没有删 D 边。

$N_B$ 按原
$$
N_B(X)=\tfrac12\tau((d-F)X^2)-\tau X\,\tau(dX)
+F(\tau X)^2+\tfrac14\tau(X\mathsf DX)
$$
形成。最后一项使用 (4) 的完整 $H_{\rm full}\mathsf D$，保全部交叉项。$P$ 按原
$$
P(X)=\tfrac12\tau X^3-\tfrac32\tau X\,\tau X^2+(\tau X)^3
$$
形成，D 坐标的普通矩仍有 $-\zeta^j/2$。原零点的三次贡献随后通过同一个 $m$ 的准确组合抵消。

写真实系数
$$
E=E_0+E_1v+E_2e,\quad
N=N_0+N_1v+N_2e,\quad
P=P_0+P_1v+P_2e.
$$
固定八个实际来源顺序为
$$
\begin{aligned}
S_1&=E_0,&S_2&=E_1,&S_3&=E_2,\\
S_4&=N_0,&S_5&=N_1-N_2,\\
S_6&=P_0-2zN_1,\\
S_7&=P_1-2(1-3z)N_1,\\
S_8&=P_2-2(u+1)N_1.
\end{aligned}
\tag{7}
$$
前面是全部三个原 mean；后五个准确是
$H_0,H_1-H_2,C_0-2zH_1,C_1-2(1-3z)H_1,C_2-2(u+1)H_1$。
这里 $H_1=N_1+4m^3$，始终是同一原 $m$。没有先把 $m$ 分别选根或删除。

## 4. 第九个 Phi 标签准确乘回全部三个原 mean

保留已付原 mean 组合
$$
\Phi=6bJ_2^2+3b(b-3)J_2T-(3b-4)T^2
\tag{8}
$$
作为第九个标签，同时绝不丢掉 (7) 的前三个来源。

程序不只引用 $\Phi$ 的必要性；它在同一点明确形成其三 mean 乘子。设
$$
q=9bE_0+3bE_1,
$$
$$
m_{\rm src}=18bA\left[
(E_0+E_1)/2-(u+2/3)(3E_0+E_1)/4
\right],\qquad j=-4b^2E_2.
$$
则准确原身份是
$$
\Phi=\frac{T^2}{6b}
\left[m_{\rm src}+\frac32j+\frac32(\lambda+b-2)q\right].
\tag{9}
$$
源码实际将 (9) 乘回三个已形成的原 mean，并要求完全相等。它不是只在 $\Phi=0$ 后作比较。末端还会通过 (9) 消去第九个乘子，再对 **八个实际原标签** 作完整普通乘回。

## 5. 终端单位乘积的每项真实来源

除 (2) 外，预先固定三项已付单位：

1. $\det\mathsf A=2ab_{\rm wt}c\,G_{AB}G_{AC}G_{BC}$，来自完整活动边和权的旧单位；
2. $\operatorname{disc}(F_3)=\prod_{i<j}(v_i-v_j)^2$，来自旧邻值差单位；
3. $N_1=-4m^3$ 模原 $H_1$，来自同一个非零原 $m$ 和原节点 $H_1$。

对这三项各取精确约分后的分子之 primitive part，乘以 (2) 得固定 $W$。其分母必须全部通过 (2) 的已付支持检查。primitive part 只去非零有理常数，不改变原单位来源。

若任何这三项的有理像恒零，源只报准确边界，**不以 $W=0$ 的零目标谎报成功**。若执行中产生这种情况，原单位的直接矛盾仍须另给完整原证明，不在本程序中自动升级。

## 6. 唯一算法与完整普通回乘

源码先形成 (7) 的全部八个来源、(8) 及 (9) 的准确乘回、全部分母付款和三项终端单位。只有输出
`ALL_NINE_ORIGINAL_SOURCES_READY`
之后才进入联合 Euclid。该 checkpoint 不是成功结论。

将九个有理来源写成 $n_i/d_i$。在 $\mathbb Q[b]$ 上逐个做同一个 extended Euclid，保留全部九个普通乘子，返回 monic $g$ 并实际核
$$
\sum_{i=1}^9 A_i n_i=g.
\tag{10}
$$
对 $g$ 的真实 factor support，只用 gcd 和精确整除检验是否全由固定 $W$ 付款。不作因式近似、数值根或点集判断。

唯一终端目标固定为
$$
W^{\deg g}.
\tag{11}
$$
若支持未全付，立即报 `INCONCLUSIVE`；不换目标、不追加别的节点、更换算法或增大预算。若支持全付，(11) 必可被 $g$ 整除；实际做该整除，并对全部九个分子乘回 (11)。

随后：

1. 用精确 $d_i$ 返回同一九个原有理来源并乘回；
2. 用 (9) 将第九标签消入前三个真实 mean；
3. 将得到的八个有理乘子全部清已付分母，形成一个固定规则的公共分母 $D_{\rm clear}$；
4. 最后实际核
$$
\sum_{i=1}^{8} B_i n_i
=D_{\rm clear}W^{\deg g}.
\tag{12}
$$

$D_{\rm clear}$ 的所有因子仍须由 (2) 付款。(12) 是完整的八个实际原来源普通返回，不只有 $\Phi$、单个节点或 projected gcd。零乘子也保留在报告中。

只有 (10)–(12) 以及所有已付分母检查全部成功，才能报 `SUCCESS` 并据已付单位排除本次原特殊闭面。失败、超时、内存界、未付 gcd 因子、只返 checkpoint 均不构成反例或排空。

## 7. 资源与记录

内层 120 秒、地址空间 1 GiB、外层 135 秒，标准库，数学执行次数目前为 0。源码不写可重算数据文件，不传编码 checkpoint，不输出大多项式或数据片。stdout 只保：

- 全部来源的度、项数、SHA256 和分母付款记录；
- 完整联合 gcd 的度、SHA256，以及足够小才显示的精确系数；
- 固定单位目标的度、SHA256；
- 九标签及最终八原标签的乘子度、SHA256、零状态；
- 实际逐项乘回结果、运行时间、RSS 与准确成功／未决状态。

这不是 AD0 的重演，也不是旧 seven-degree 必要曲线单独采点。所有后续数学结论以这一次实际完整返回为准；此次登记本身不宣布 $d=-1/2$ 原面为空。
