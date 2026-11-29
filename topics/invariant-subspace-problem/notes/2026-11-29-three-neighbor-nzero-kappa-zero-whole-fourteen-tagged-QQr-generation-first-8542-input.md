# 新完整生成输入：三邻零权和 kappa 零支的十四原来源及 QQ(r)[t] 普通返回

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29（UTC）。

## 1. 新目标、真实历史及资源

本输入接[更正后的全 mean 双参数曲线](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-zero-weight-sum-kappa-zero-two-parameter-curve-and-original-node-input.md)，最终更正文 blob 820f9ce088736b574868939c02b36e4b7bb29b79，7770B，SHA-256 9946cbae7d1346bcf73c34c74df095834104ea49c26684671bde216a0e37752c。

本族已经有两次数学调用，须分别保留：

1. run 46309587311／job 141492732439：0.314631309 秒、退出 1、RSS 40260 KiB；stdout 202B 只返回 START，在原 mean 桥接失败。数学正文遗漏了来自 $-2d^2$ 的 $+2bh^2$；不是 parse-only 或导入故障。
2. 修错 run 46311154501／job 141497600695：0.966849332 秒、退出 0、RSS 47908 KiB。0.1813171 秒返回真四点／mean，0.91433929 秒全部十四来源与真 $N$ 逆形成；固定 $\Psi$/Euler 的 $t$ 次数为 3 和 8，其 11 阶 Sylvester 行列式于 0.918628769 秒判恒零。没有求伴随列、没有普通投影、没有排空结论。

**本文件的源尚未执行。它是本族数学调用第 3 次、此“全部来源带标签生成”新目标的第 1 次。** 必要原定义前缀复用于新的完整目标，不重建旧 Sylvester 矩阵，也不对既成两来源结式换顺序或增预算。没有数学 preflight、pilot、import/AST 验证、有限点试算或候选目标搜索。

源码文件名：
2026-11-29-three-neighbor-nzero-kappa-zero-whole-fourteen-tagged-QQr-generation-first-8542.py。

源码 blob 47d60fb7530c8b641b8a1d445e5efa03d8b7460a，26002B，SHA-256
80892c827f8cbe899567d20a41b69f009663b04310ca584cdf02fb87c17db449。

运行不带参数，依赖 Python 3 与 python-flint；数学定义没有外部文件依赖。绝对 120 秒计时器及 RLIMIT_AS=1 GiB 在任何 flint 导入前设定，外层固定 135 秒。只输出小型阶段元数据、次数、项数和 SHA，不保存可重算系数、矩阵或数据文件。

本次完整目标在 $\mathbb Q(r)[t]$ 中为 $1$。先形成全部十四来源，后按唯一固定顺序
$$
2,\ 6,\ 7,\ 8,\ 9,\ 10,\ 11,\ 12,\ 13
\tag{O}
$$
作带十四原标签的 Euclid。达到 $1$ 即停止新增 Euclid 步，已经形成的其余原来源仍保留零乘子。若生成元有非恒数公因子，只允许从它剥除后文明确的已付支持，不换来源、目标、参数域或预算。

## 2. 原商及全部付款范围

原对象为四个活动点与孤立零点的完整物理模型：原三邻、$m\ne0$、活动 $K_4$，取
$$
n=1-d=0,\qquad \kappa=0,\qquad \mu=1.
$$
$\mu Q$ 在 $n=0$ 上已有完整普通付款；$2Q=1$ 整面也已排除。这里小写 $c=2Q$ 是形状参数，不是原四点中的第三个权重。$M=\lambda+1$ 与三个实际 D 值之差、$W=T_AT_BT_C$ 都是已付单位。另一 $\lambda=-\mu$ 支不由本输入处理。

沿用
$$
s=1-r,\quad R=-r^2-4t,\quad
A_0=(r+t)(r^2+t),\quad
H_0=4A_0-Rs^2,\quad G_0=3A_0-Rs^2.
$$
此处 $R$ 是 $bc/\omega$ 的恢复值，不是其它论文中的 $1-2d$。原恢复严格为
$$
c=\frac{4G_0}{3H_0},\qquad 1-c=\frac{Rs^2}{3H_0},\qquad
a=2-3c,\quad b=3c(1-c),
$$
$$
M=\frac1s,\quad \lambda=\frac r s,\quad
h=\frac{t}{cs},\quad
\omega=\frac{3c^2(1-c)}R,\quad W=\omega(1-R/3),
\quad p=(2c-1)\lambda+c/2.
\tag{1}
$$
基本单位乘积为
$$
U_{\rm base}=sRH_0G_0(3-R).
\tag{2}
$$
$t,r+t,r^2+t$ 及任何消元首项系数均未被宣布为单位。根线程后继 3832 的完整普通返回（commit 6e2f56ff）已经支付全 $n=0$ 上的 $\lambda=2f$；由 $r=s\lambda$ 与旧 $s$ 单位，$r$ 现也是普通单位。本次参数定义的原分母仍逐因子由 (2) 支持；$r$ 只在最终已付支持中加入，不倒置用于修补任一原定义。

## 3. 真三点代数、完整第四点及原 N/P

全程用实际三点代数的真基 $(1,x,e)$：
$$
x^3-ax^2-bx-\omega=0,\qquad
e=x^2-ax-b,\quad xe=\omega,\quad
e^2=\omega(x-a)-be.
\tag{3}
$$
$\tau_\triangle$ 取此基中 $x$ 的系数，故
$$
H=\begin{pmatrix}0&1&0\\1&a&0\\0&0&\omega\end{pmatrix},\qquad
H^{-1}=\begin{pmatrix}-a&1&0\\1&0&0\\0&0&1/\omega\end{pmatrix}.
$$
内部算子与完整四点算子是
$$
\mathsf A=
\begin{pmatrix}
p&-ap-(a^2+b)\lambda-2\omega h&-bp-(\omega+ab)\lambda/2\\
\lambda&p+a\lambda&\omega h\\
h&ah-bp/\omega-(\omega+ab)\lambda/(2\omega)&-2p-a\lambda
\end{pmatrix},
$$
$$
\mathsf D=\begin{pmatrix}\mathsf A&(c,1,0)^{\mathsf T}\\(1,a+c,0)&0\end{pmatrix}.
\tag{4}
$$
源码实际形成 $K=\mathsf AH^{-1}$ 并返回其对称性。原节点行从
$$
G_x=\bigl((1,x,e)K,\ x+c\bigr)
$$
生成；它的对角值在 (3) 中精确为零。原 D 行为 $(c,1,0,0)$。完整四点向量的乘法是在前三坐标用 (3)，第四坐标逐项相乘；完整 $\tau$ 等于第二坐标加第四坐标。原单位为 $(1,0,0,1)$，
$$
d=\mathsf D1=(p+c,\lambda+1,h,1),\qquad F=\tau d/2=1+\lambda/2.
$$

源码按原定义形成
$$
N(X)=\frac12\tau((d-F1)X^2)-(\tau X)\tau(dX)
       +F(\tau X)^2+\frac14\tau(X\mathsf DX),
$$
$$
P(X)=\frac12\tau X^3-\frac32(\tau X)\tau X^2+(\tau X)^3.
\tag{5}
$$
所有 D 交叉项都来自 (4)，没有以内部 $3\times3$ 模型代替完整四点来源。

原 mean 也从同一行直接形成：
$$
e_i=\tau(G_i^2),\qquad
\mathscr E=e-2\mathsf Dd-2d^2+4Fd.
\tag{6}
$$
程序先返回真实 $\mathcal N=N(G_x)$、$\mathcal P=P(G_x)$ 的全部三个系数、全部四个 mean 坐标及 $N_D,P_D$。恢复中恒为零的来源保留零标签，不从完整字典中删除。原 $E_0,E_1$ 与 $R_0$ 组合已完整手推确认不变；第二 mean 的准确式包含 $+2bh^2$。

## 4. 唯一实际代数逆与先形成的十四个来源

令 $M_{\mathcal N}$ 为在 (3) 的真基上乘以 $\mathcal N$ 的矩阵。原节点给
$$
N_i=-4m^3v_i^2,\qquad P_i=-8m^3v_i^3,
$$
而 $m,v_i$ 已付单位，故 $\det M_{\mathcal N}$ 和 $\det M_{\mathcal P}$ 都是原单位。三个原 D 值差已付，因而这个付款适用于整个恢复商，包含非约化参数厚度，不是选取一个泛型根后才成立。

程序只用一次真实 $3\times3$ 伴随逆形成
$$
M_3=-\frac12\tau_\triangle\mathcal N,\qquad
\widehat v=\frac{\mathcal P}{2\mathcal N}.
\tag{7}
$$
其唯一新增分母支持是 $\det M_{\mathcal N}$ 的实际约简分子；约简分母仍由 (2) 支持。程序回乘 $\mathcal N\mathcal N^{-1}=1$，没有给三个点分别选择平方根或立方根。

以下 **十四个标量来源必须全部形成并输出元数据之后**，才开始 (O) 的带标签生成：

| 固定位置 | 原标签 |
|---|---|
| 0–3 | $\mathscr E_0,\mathscr E_1,\mathscr E_2,\mathscr E_D$ |
| 4–5 | $N_D,P_D$ |
| 6–8 | $\mathcal N^3+M_3\mathcal P^2$ 的全部三个坐标 |
| 9 | 原同 $m$ Euler：$\tau_\triangle(\mathcal P-2\mathcal N)$ |
| 10–12 | $\tau_\triangle\widehat v^j-\frac12,\ j=1,2,3$ |
| 13 | 完整四点 $N((\widehat v,0))$ |

$N_D,P_D$ 和已经恢复的 mean 坐标即使恒零，也仍在这十四个位置中。全部真实 $N/P$ 值、乘法行列式和同一 $M_3$ 另行记录元数据。任何中途异常都不能冒称已完成这个完整来源检查点。

下面给出这些标签的普通原运输，避免只凭点集必要性。令原 $\mathfrak m=m^3$（区别于 (1) 的 $M=\lambda+1$），保留原 $v$，并记
$$
H_i=N_i+4\mathfrak m v_i^2,\qquad
C_i=P_i+8\mathfrak m v_i^3,\qquad
\Delta_i=P_i-2v_iN_i=C_i-2v_iH_i,
$$
$$
e_j=\tau_\triangle v^j-\frac12.
$$
则完整恒等式为
$$
M_3-\mathfrak m=-\frac12\tau_\triangle H+2\mathfrak m e_2,
$$
$$
N_i^3+M_3P_i^2
=N_i^2H_i+4\mathfrak m N_iv_i\Delta_i
+\mathfrak m\Delta_i^2+(M_3-\mathfrak m)P_i^2,
$$
$$
\tau_\triangle(P-2N)
=\tau_\triangle C-2\tau_\triangle H-8\mathfrak m(e_3-e_2).
\tag{8}
$$
尤其第一式 $e_2$ 项为 **加号**。又
$$
\widehat v-v=\frac{\Delta}{2N}.
$$
三矩的运输使用有限差幂恒等式；原零点二次式使用 (5) 的真实二次极化：
$$
N(\widehat v,0)-N(v,0)
=N(\widehat v-v,0)
+\bigl[N(v+\widehat v-v,0)-N(v,0)-N(\widehat v-v,0)\bigr].
$$
括号是明确双线性项。这些乘子只使用已经支付的 $N$ 代数逆；原全部物理条件并未被十四条必要来源取代。最终若能从其中返回单位，就已是原全理想的普通单位。

## 5. 更正的原 mean 与固定全部来源次序

仍以真正原 (6) 返回
$$
J_0=-3r^3+2r^2-3r-6r^2t-10t-6t^2,\qquad
\Psi=3H_0(R-r-2)+s(RJ_0-18t^2),
$$
$$
\boxed{\Psi=6H_0s\,\mathscr E_2.}
\tag{9}
$$
这里 $\Psi$ 是更正后的 $\Phi$ 除以已付 $G_0$；原 $+2bh^2$ 已完整保留。全部来源是在自由的原 $\mathbb Q(r,t)$ 参数域中形成，未预先设 $\Psi=0$。

设十四来源分别为实际约简有理函数
$$
J_i=\frac{n_i(r,t)}{d_i(r,t)},\qquad 0\le i\le13.
$$
源码以这些**原分子**按 (O) 生成；并不把 $\Psi$ 或另外辅助多项式偷偷替换某个 $n_i$。已经恢复为零的第 0、1、3、4、5 项仍在全部十四标签中。第 6–8 项保完整同 $m$ 三坐标，第 10–12 项保三个实际矩，第 13 项保真第四点的零节点条件。

在环 $\mathbb Q(r)[t]$ 中，每次多项式除法都返回
$$
a=q b+\operatorname{rem}(a,b),\qquad
\deg_t\operatorname{rem}<\deg_t b,
\tag{10}
$$
并实际乘回。系数域 $\mathbb Q(r)$ 的所有分子、分母由 $\mathbb Q[r]$ 精确 gcd 约分，所有所用整除都再次乘回。首一化只用于此系数域的运算，**不支付其分母在原几何中可逆**。

若此前有
$$
g=\sum_{i=0}^{13}a_i n_i,
$$
而新一步的扩展 Euclid 返回
$$
g_{\rm new}=u g+v n_j,
$$
则将所有十四标签同时改成 $u a_i+\delta_{ij}v$。源码回乘此 pair，随后再回乘完整十四标签。任何一步异常或资源截止只报告其真实完成阶段。若达到首一常数 $g=1$，目标已经完成；不再为了改善分母覆盖改选其它来源。

## 6. 非常数 gcd 只剥已付支持并返回字面幂

定义唯一允许的支持多项式
$$
\boxed{S=r\,sRH_0G_0(3-R)
       \operatorname{num}(\det M_{\mathcal N}).}
\tag{11}
$$
其每个因子都是本图已由原来源支付的普通单位；没有加入 $\det M_{\mathcal P}$、某个未付 Euler 头或任意新分母。

若最终首一 $g$ 非常数，只作以下确定过程。令 $g_0=g$、$Q_0=1$。在第 $j$ 步取
$$
c_j=\gcd_{\mathbb Q(r)[t]}(g_j,S).
$$
若 $c_j$ 是常数而 $g_j$ 非常数，就准确终止为“有未付 gcd 部分”，不改目标。否则只作真正整除
$$
g_{j+1}=g_j/c_j,\qquad Q_{j+1}=Q_j(S/c_j).
\tag{12}
$$
每次 $t$ 次数严格下降；无需因式分解或根域选择。完整不变量是
$$
\boxed{gQ_j=S^j g_j.}
\tag{13}
$$
若最终 $g_e=1$，源码实际回乘
$$
gQ_e=S^e,\qquad
\sum_{i=0}^{13}(Q_ea_i)n_i=S^e.
\tag{14}
$$
这返回的是字面支持 $S$ 的实际整数幂，不能以“同零点集”或无标签的除因子叙述替代。若原来 $g=1$，则 $e=0$、$Q_e=1$。

若 (12) 留下未付部分，仍可清分母返回实际 $B(r)g(r,t)$ 的必要普通关系；它不支付空性、不另选投影、不处理其纤维，也没有从该部分推出存在。

## 7. 全部 r 分母清回原十四来源

在成功达到 (14) 的情形，令 $B(r)\in\mathbb Q[r]\setminus\{0\}$ 为十四个 $Q_ea_i$ 的所有 $\mathbb Q(r)$ 系数分母之首一 lcm。对每个系数，源码以真实多项式整除 $B/d$ 形成
$$
L_i=B(r)Q_ea_i\in\mathbb Q[r,t].
$$
它不先把 $B(r)$ 当单位。最终必须完整回乘两层原恒等式：
$$
\boxed{\sum_{i=0}^{13}L_i n_i=B(r)S^e,}
$$
$$
\boxed{\sum_{i=0}^{13}(L_i d_i)J_i=B(r)S^e.}
\tag{15}
$$
第二式使用每个原来源自己的实际约简分母 $d_i$；源码逐项以精确除法返回
$$
\frac{(L_id_i)n_i}{d_i}=L_i n_i
$$
后完整相加，而不是只检查在某个泛型参数点上的值。第 4 节 (8) 的原标签运输把 (15) 回到实际 mean、同 $m$ 节点、三矩与零点条件。

因为 $S$ 已付为原单位，(15) 只迫原参数满足
$$
B(r)=0.
\tag{16}
$$
因此 $\mathbb Q(r)$ 运算的每个分母零纤维均保留在真实普通覆盖内。程序只允许从这个已返回的 $B(r)$ 中以 gcd 和整除剥除 (11) 的已付支持，保留重数并实际乘回：
$$
B(r)=B_{\rm paid}(r)\,B_{\rm rem}(r).
\tag{17}
$$
其中 $B_{\rm paid}$ 的分母付款仍用完整支持 (11) 检查；$B_{\rm rem}$ 保为纯 $r$ 多项式。

- 若 $B_{\rm rem}$ 为非零常数，才宣布当前 $\kappa=0,n=0$ 原闭面排空。
- 若 $B_{\rm rem}$ 非常数，只宣布必要的纯 $r$ 闭覆盖；其所有未付纤维原样保留。
- 若泛 gcd 有未付部分、普通回乘未完成或资源截止，不宣布排空。
- 输入本身不能排除另一 $\lambda=-\mu$ 支、整个 $n=0$、一般三邻 K4 或普通 ISP。

没有使用任何未付 $\mathbb Q[r]$ 因子为几何单位；不将局部生成 $1$ 误写成全原理想已返回常数。

## 8. 固定输出、资源和回执

阶段仅为：

1. 真四点 $N/P$、全部 mean、D 节点和更正桥 (9)；
2. 真 $\mathcal N$ 逆、全部十四来源及全部原分母付款；
3. 按 (O) 的完整标签 Euclid，每阶段列 gcd 的 $t/r$ 次数和哈希；
4. 若必要，唯一 (11) 支持的确定剥除和字面幂回乘；
5. (15) 的全部十四原分子及实际分母普通返回；
6. (17) 的准确纯 $r$ 剩余范围。

实际回执记录源码提交和 SHA、Python/flint 版本、开始／结束时刻、内外时间、RSS、退出码、stdout/stderr 字节和 SHA、最后完成阶段。程序不输出多项式系数、没有数据文件、没有外部数学输入或数学预运行。

这份源码只准备了新目标，实际执行前不预告 gcd、普通覆盖或排空结果。官方接口参考 [python-flint fmpq_mpoly](https://python-flint.readthedocs.io/en/latest/fmpq_mpoly.html) 与 [fmpq_poly](https://python-flint.readthedocs.io/en/latest/fmpq_poly.html)，实际版本以日志为准；实现接口不代替任何原数学来源证明。
