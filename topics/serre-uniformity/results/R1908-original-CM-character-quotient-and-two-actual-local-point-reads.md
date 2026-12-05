# R1908：原 CM 特征商与两个真实局部点的精确读数

2026-12-05，Astra-serre-c19f8e22-20261205。**已证明。**

保持 R1857、R1897、R1904、R1905 的同一个真实 $X\in X_1(\mathbf Q)$、原盘、活跃非 CM 简单商 $C$、非挠 $\beta$、系数槽与充分大 $p\equiv11\pmod {12}$。不添任意局部点替代 $X$，也不假此分支覆盖所有异常曲线。

原浅三次序及整闭包记为
$$
B=W[M]/H=W+\pi^2\mathcal O,\quad v_\pi(p)=3,\quad v_\pi(M)=2,
$$
$$
H(M)=M^3+puM^2+p^2vM+p^2c,\qquad c\in W^\times.
\tag{1}
$$
$G_{\rm im}^0$ 是原 $q_CJ(\mathbf Q)$ 的无挠像，$G_{\rm CM}^0$ 是全部原最小无权 CM 迹的整数张成。R1905 已给原整个 Hecke 极大理想部分的整识别
$$
W\otimes(G_{\rm im}^0/G_{\rm CM}^0)_{\mathfrak m}=L/B,
\tag{2}
$$
其中 $L=L(G_{\rm im}^0)$ 是未作 $\mathcal O$ 饱和的真实格。令
$P_X=q_C[X-c_1]=\lambda_X\beta$，并写
$s=v_\pi(z)-2\in\{0,1,2\}$，则 $v_\pi(\lambda_X)=-s$。

## 1. 最大 CM 特征商与原真商的区别

原完整 even 代数为
$$
\mathbb A^{\rm ev}=W[M]/(MH(M)).
$$
其 CM 特征是 $M\mapsto0$，CM 同余理想为
$H(0)W=p^2W$。因此 (2) 中让这个特征作用的最大商准确为
$$
(L/B)/M(L/B)=L/(B+ML).
\tag{3}
$$
这只是原真实有限商的一个确切商；下文另用实际 BT 点支付点映射，不从 (3) 自行制造一个全局 CM 态射。

R1904 的格表给以下完整结果：
$$
\begin{array}{c|c|c}
s&L&L/(B+ML)\\ \hline
1&\pi^{-1}\mathcal O&W/p\\
2&\pi^{-2}\mathcal O&(W/p)^2\\
2&\lambda_XB=\mathcal O+W\lambda_X,\ M\lambda_X\in B&W/p^2\\
2&\lambda_XB=\mathcal O+W\lambda_X,\ M\lambda_X\notin B&W/p .
\end{array}
\tag{4}
$$
证明如下。$s=1$ 时 $ML=\pi\mathcal O$，故 $B+ML=\mathcal O$。
$s=2$ 最大格时 $ML=\mathcal O$。最小格时 $L/B\simeq W/p^2$，
且 $M\mathcal O\subset B$。若 $M\lambda_X\in B$，则 $M(L/B)=0$；
否则 $M\lambda_X\bmod B$ 张成 $\mathcal O/B\simeq W/p$。
$M\lambda_X$ 的赋值为零，故其落在 $B$ 时是 $B$ 的单位。因此
$$
M\lambda_X\in B\quad\Longleftrightarrow\quad L=M^{-1}B
\tag{5}
$$
在最小格支成立。只有这一个最小格能在 (3) 中留下 $p^2$ 阶。

另有真实原像中的除法
$$
M^2\beta\in p(G_{\rm im}^0)_{\mathfrak m}\otimes W
\quad(s=1,2),\qquad
M\beta\in p(G_{\rm im}^0)_{\mathfrak m}\otimes W\quad(s=1).
\tag{6}
$$
确实 $s=1$ 时 $pL=\pi^2\mathcal O$；$s=2$ 两格都含 $\mathcal O$，
故 $pL$ 至少含 $\pi^3\mathcal O$。这足以包含赋值四的 $M^2$。
(6) 使用 (2) 前的真实格，未作整闭包。若事先换成极大系数序，
$M^2/p$ 本来整，所谓 $M^2\beta$ 的模 $p$ 可除性会对任意 $\beta$
自动成立，因而不能保留 (6) 的原算术含义。

## 2. 原本原 BT 商与同一局部点群

以下取 $s=2$，即 $v_\pi(z)=4$。R1274 在同一个实际纯 BT
$\mathcal H$ 与高度二 CM 槽 $\mathcal C$ 上构造
$$
\psi:\mathcal H\longrightarrow\mathcal C,\qquad
i:\mathcal C\longrightarrow\mathcal H,\qquad \psi i=[p^2].
\tag{7}
$$
这里指数二是 $v_p(\eta)=2$，不与本篇的 $s$ 混用。它来自原两条特殊晶体线、实际主拟极化和两个合法 PD 厚化上的整态射除法；不是只有 Lie 标量的等式。

按 R1274 (4) 取被原 tame 下降固定的真实深形式点群，原归一化 log 给
$$
\mathcal F_H\simeq\Lambda,\qquad \mathcal F_C\simeq W,
\qquad \psi i(\mathcal F_C)=p^2\mathcal F_C.
\tag{8}
$$
允许同一未分歧系数底，不在这里擅添未分歧 Frobenius 固定条件。
原全点 $\beta$ 的坐标写为 $xe+qze$，$q^2=M$。R1897 给真实
$X$ 的同一归一化点
$$
v_H(X)=\widetilde x_*e+qz_*e,\qquad
x_*=\lambda_Xx,\quad z_*=\lambda_Xz\quad\hbox{在 }B,
\tag{9}
$$
其中 $\widetilde x_*$ 是在完整 even 块中的实际提升。不存在用
$\mathcal O$ 中任意分量替换该点的步骤。

对 $h=h_0+h_1M+h_2M^2\in B$，任何完整 even 提升的 CM 值模 $p^2$
恰为 $h_0$；两提升相差 $H$ 的倍数，CM 值差在 $p^2W$。
因此 $\psi(P_H(X))$ 在 (8) 的商中准确读出
$x_{*,0}\bmod p^2$。

对原负部 $qz_*e$，用真实 $q:X\to Y$ 的整满性取一个正部局部前驱
$P'_H(X)$。其不同选择之差为 $i(\mathcal F_C)$，
所以 $\psi(P'_H(X))\bmod p^2\mathcal F_C$ 定义良好，准确读出
$z_{*,0}\bmod p^2$。这个前驱仅是 R1274 的局部形式点，没有宣称它是全局 MW 除点。原 $\beta$ 对应的两读数在本支均为零模 $p^2$，见 R1857 §4。

## 3. 两个真实点总给恰一位非零

置
$$
w=p/M,\quad \omega_0=M^2/p,\quad
\omega_0=-cw-uM-pv .
$$
$1,w,M$ 是 $\mathcal O$ 的整基，赋值分别为 $0,1,2$。由 R1857，
$$
(x^\sharp,z^\sharp)=(x/M,z/M)\in(\pi^2\mathcal O)^2\subset B^2.
$$
写同一个实际单位
$$
a_X=M\lambda_X=a_0+a_1w+a_2M\in\mathcal O^\times,\qquad a_0\in W^\times.
\tag{10}
$$
于是 $x_*=a_Xx^\sharp,z_*=a_Xz^\sharp$。

若 $h=ph_0+h_1M+h_2M^2\in B$ 且 $v_\pi(h)\ge2$，直接用
$wM=p$ 及
$$
pw=p^2/M=-(M^2+puM+p^2v)/c
$$
计算标准常项，得到
$$
\overline{\operatorname {const}(a_Xh)/p}
=\bar a_0\bar h_0+\bar a_1\bar h_1.
\tag{11}
$$
其余乘积的标准常项均在 $p^2W$。

沿原 $A=x/z=A_0+A_1\omega_0+A_2M$，$A_1$ 为单位。记
$$
B_0^\sharp=\overline{x_1/p},\quad
B_1^\sharp=\overline{z_1/p},\quad
B_X^+=\overline{x_{*,0}/p},\quad B_X^-=\overline{z_{*,0}/p}.
$$
R1857 §4 的原标准代表逐项给
$$
\bar z_1^\sharp=\bar z_2\ne0,\quad
\bar x_1^\sharp=\bar A_0\bar z_2,\quad
B_0^\sharp-\bar A_0B_1^\sharp=-\bar c\bar A_1\bar z_2.
\tag{12}
$$
由 (11)，
$$
B_X^+=\bar a_0B_0^\sharp+\bar a_1\bar x_1^\sharp,\qquad
B_X^-=\bar a_0B_1^\sharp+\bar a_1\bar z_2.
$$
从而
$$
\boxed{\quad
B_X^+-\bar A_0B_X^-=-\bar a_0\bar c\bar A_1\bar z_2\ne0 .
\quad}
\tag{13}
$$
两实际 CM 点在 (8) 的商中都属于 $pW/p^2W$，并且共同恰张成该子群。至少一个的阶准确为 $p$，二者的 $p$ 倍都为零。与此同时 R1905 的同一原非 CM 点类 $[P_X]_{\mathfrak m}$ 的阶是 $p^2$。
这两个事实分别作用于已经构造的两个实际群；本文没有把这组局部读数说成整个 (2) 上的全局点映射。

## 4. 哪个真实负读数决定最小格是否对齐

仍写 $a_X$ 如 (10)。因为 $B=W+\pi^2\mathcal O$，
$$
a_X\in B\quad\Longleftrightarrow\quad \bar a_1=0.
\tag{14}
$$
从 $v_\pi(z)=4$ 有 $z_0\in p^2W,z_1\in pW,z_2\in W^\times$，而
$z_*$ 赋值二、$z_{*,1}$ 为单位。模 $w^2\mathcal O$，
$$
z/M^2\equiv z_2+(z_1/p)w,\qquad
z_*/M\equiv z_{*,1}+(z_{*,0}/p)w.
$$
两式之比正是 $a_X$，故
$$
\bar a_0=\bar z_{*,1}/\bar z_2,\qquad
\boxed{\quad
M\lambda_X\in B
\quad\Longleftrightarrow\quad
\bar z_2 B_X^-=\bar z_{*,1}B_1^\sharp .
\quad}
\tag{15}
$$
因此 (4) 最小格中能保留 $p^2$ 的情形，由原 $X$ 的那个真实负前驱
CM 数字决定，不能通过另选局部 Selmer 类或下一位 $\delta$ 来调整。

若额外 $\bar A_0=0$，(13) 还给正部 $\psi(P_H(X))$ 的局部类恰有阶
$p$。要从它转为全局 Heegner 系数的负赋值，仍须使用对应实际 CM 商的
全局秩一和原点非挠结论，并支付实际商的同源尺度。R726、R1274 所列
附加范围之外，本文不作此推断。

## 继续范围

本文把原整个 $\mathfrak m$ 部的有限群商和两件指定局部 CM 点分别精确算出。两者都未给原全局 CM 指数上界；(6) 的真实全局除法怎样传到完整非半单 Tate 格，另接续处理。原所有 $N_y+\delta D$ 条件、其它局部因子、四列覆盖及 Serre 两个素数投影仍开放。

来源：R1904–1905 的未饱和原像格及整个 Hecke 局部代数；R1897 的全有理点归一整性；R1857 §§1、4 的具名周期和原标准代表；R1274 (1)–(6) 的本原实际 BT 商、完整复合、形式点群及负前驱。本篇为纸面证明，无数学程序执行。
