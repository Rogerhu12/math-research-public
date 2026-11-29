# 首次完整输入：lambda 等于负 mu 支的十二原来源与无新头的全部节点投影

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29（UTC）。

## 1. 新目标与固定资源

本输入接完整原恢复及 $h$ 单位稿（blob ca36c520f0a58741bf66842bf59639ccfb889500，已刊 3837／commit 1d0a6ad1492a61da2ca85c9e1010c5e71dc4987b），以及 $j$ 单位／无新分母投影稿（blob 1f8fe87a1de3cc2721edb20ee0db13229254bad8）。正文数学不依赖一次试点、数值筛查或任何预执行。

本次完整目标是：形成同一个 $\lambda+\mu=0,n=0$ 模型中的全部十二原标量来源，再把所有非恒零 mean、D 节点与五个同 $m$ 节点通过已证明的普通清幂身份一起送到 $\mathbb Q[b,k]$。后继 $\mathbb Q(b)[k]$ 带标签生成的所有 $b$ 分母必须清回，得到完整原单位或保留纯 $b$ 必要覆盖。原 $A=D=0$ 头零纤维始终保留，不反演新 $D$。

**本源尚未执行，数学执行数 0。** 这是该全部 $\lambda=-\mu$ 原节点投影目标的首次源；不是另一 $\kappa=0$ 程序的重跑。独立 $D=0$／$C_8$ 常数域输入由根线程处理，本输入不替代其全部域证明，不预设该头已排空。

源文件建议名：
2026-11-29-three-neighbor-nzero-lambda-minus-mu-whole-twelve-ordinary-projection-first-8542.py。

完整源 blob 808eaf2d97c4bae1a2a976a26649cc97c3706275，24677B，SHA-256
eb53984af9a796545bd87ed6eaf0f5011d4ee9023deb7fa2b801325a39700f28。

数学定义、原来源与精确返回代码全部自含；依赖 Python 3 和 python-flint。绝对 120 秒计时器与 RLIMIT_AS=1 GiB 在 flint 导入前设定，外层 135 秒。整个形成／投影／生成／原返回共享同一预算。无 import/AST 数学预运行、pilot、参数试点、因子域搜索、改换来源或预算提升。只输出小元数据及 SHA，不存可重算系数文件。

## 2. 真实原代数与唯一事前线性恢复

原四活动权中 $d=1$，另外三权之和为零；原图为三邻、$m\ne0$、活动 $K_4$。在 $\lambda+\mu=0$ 支上，原 $\mu Q$ 和二次 D 列系数已付单位。规范二次 D 列系数为 $4$ 后，原邻值为 $v=x/2$，真点代数满足
$$
x^3-(k+2)x^2+2kx-w=0,\qquad e=x^2-2x,
$$
$$
x^2=2x+e,\qquad xe=w+ke,\qquad
e^2=w(x+k-2)+k(k-2)e.
\tag{1}
$$
真实 $\tau_\triangle$ 取基 $(1,x,e)$ 的 $x$ 系数，因此
$$
\tau_\triangle1=\tau_\triangle e=\tau_\triangle xe=0,\quad
\tau_\triangle x=1,\quad\tau_\triangle x^2=2,\quad
\tau_\triangle x^3=4,\quad\tau_\triangle e^2=w.
$$
这三个矩同时来自同一个实际邻值，不重新为三个点选择根。

沿已刊恢复定义
$$
b=\mu/k,\quad \rho=w/k^2,\quad \sigma=\alpha k/w,\quad
h=b-\frac12,\quad j=b+\frac12.
$$
$b$ 是比值参数，不是物理活动权。$b,k,\rho,h,j$ 均有完整原普通付款。由实际
$$
Q=-\frac{k^2\rho}{2}(2b\sigma+1)
$$
还付 $2b\sigma+1$ 为单位，但程序不将它用作一个新的消元头。

前稿原 $L_x$ 为
$$
L_x=6\rho+4b\sigma+k(2b^2+b+1)-4b-2.
$$
本次只先使用这个真正线性来源，除旧 $4b$ 恢复
$$
\boxed{\sigma=\frac{4b+2-k(2b^2+b+1)-6\rho}{4b}.}
\tag{2}
$$
其后自由参数为 $(b,k,\rho)$。这是普通线性商；回到未商的原环，任意多项式替换的误差都由 $L_x$ 的有限差幂身份给出，所有有理分母仍是已付 $b,k,\rho$ 幂。没有取根理想或删去首项零面。

置
$$
w=k^2\rho,\quad \mu=bk,\quad \alpha=k\rho\sigma,\quad
p=\mu-w/k,\quad q=\alpha+p,\quad F=\mu/2,
$$
$$
g=2-(b+1)k/2,\qquad d_0=4/k-1-2b.
\tag{3}
$$
程序在任何节点投影之前实际返回 $L_x=0$ 与它的原 mean 缩放。

## 3. 完整四点物理定义

真 Gram 及逆为
$$
H=\begin{pmatrix}0&1&0\\1&2&0\\0&0&w\end{pmatrix},
\qquad
H^{-1}=\begin{pmatrix}-2&1&0\\1&0&0\\0&0&1/w\end{pmatrix}.
$$
原内部矩阵与完整四点矩阵为
$$
\mathsf A=
\begin{pmatrix}
p&-(1+2b)w+2w/k+2\mu&wg\\
-\mu&-w/k-\mu&wh\\
h&1+2b-(b+1)k/2&2w/k
\end{pmatrix},
$$
$$
\mathsf D=
\begin{pmatrix}
\mathsf A&(\alpha,\mu,1)^{\mathsf T}\\
(\mu,\alpha+2\mu,w)&0
\end{pmatrix}.
\tag{4}
$$
程序形成 $\mathsf AH^{-1}$，回乘 $H^{-1}$，确认同一原核对称，并由它生成完整节点行
$$
\boxed{G_x=(wd_0+px+ge,\ p-\mu x+he,\ g+hx+2e/k,\ \alpha+\mu x+e).}
\tag{5}
$$
前面三个坐标代入同一个 $x$ 后对角值精确为零。D 行是 $(\alpha,\mu,1,0)$。

完整四点向量的前三坐标按 (1) 相乘，最后一坐标逐项相乘；完整 $\tau$ 为第二坐标加第四坐标。于是
$$
1=(1,0,0,1),\qquad
d_{\rm vec}=\mathsf D1=(q,0,j,\mu),\qquad F=\tau d_{\rm vec}/2=\mu/2.
$$
所有原二次、三次式都从完整定义形成：
$$
N(X)=\frac12\tau((d_{\rm vec}-F1)X^2)
-(\tau X)\tau(d_{\rm vec}X)+F(\tau X)^2
+\frac14\tau(X\mathsf DX),
$$
$$
P(X)=\frac12\tau X^3-\frac32(\tau X)\tau X^2+(\tau X)^3.
\tag{6}
$$
原 mean 同样是
$$
\varepsilon_i=\tau(G_i^2),\qquad
\mathscr E=\varepsilon-2\mathsf Dd_{\rm vec}-2d_{\rm vec}^2+4F d_{\rm vec}.
\tag{7}
$$
没有以删去 D 点的内部形式代替 (6)、(7)。

## 4. 全部十二来源先形成

记
$$
\mathcal N=N(G_x)=N_0+N_xx+N_ee,\qquad
\mathcal P=P(G_x)=P_0+P_xx+P_ee.
$$
以下十二条完整来源必须全部形成、确认原分母支持、输出小元数据后，才能开始任何投影：

| 固定位置 | 原来源 |
|---|---|
| 0–3 | $\mathscr E_0,\mathscr E_x,\mathscr E_e,\mathscr E_D$ |
| 4、5 | 原 $N_D,P_D$ |
| 6 | 原 $N((x,0))$ |
| 7 | $N_0$ |
| 8 | $N_x-2N_e$ |
| 9 | $P_0-wN_e$ |
| 10 | $P_x-4N_e$ |
| 11 | $P_e-(k+2)N_e$ |

最后五项的普通原标签是
$$
H_0,\quad H_x-2H_e,\quad
C_0-wH_e,\quad C_x-4H_e,\quad C_e-(k+2)H_e.
\tag{8}
$$
因为同一个原 $v=x/2$ 给
$$
H=\mathcal N+m^3x^2,\qquad C=\mathcal P+m^3x^3,
$$
而 $x^2=2x+e$、$x^3=w+4x+(k+2)e$，(8) 保留完全相同的 $m$。原 $N_e=-m^3$ 为单位，输入并不另给每个点选根，也没有取 $\mathcal N^{-1}$。

恢复后恒为零的 $\mathscr E_x,\mathscr E_D,N((x,0))$ 保留零标签。完整 Delta 原身份还返回 $4N_D=2P_D$，仍保两个原节点位置。

## 5. 与三 mean 及 D 节点的完整桥

程序独立从 (6)、(7) 生成上表，再返回下列已证明的精确桥：
$$
E_x=k^2\rho L_x,\quad E_e=kL_e,\quad
E_0=k^2\rho L_0,\quad 2P_D=k^3\rho L_D,
\tag{9}
$$
其中
$$
\begin{aligned}
L_e={}&(b+1)k^2/2-(b+2)k+2\\
&+\rho[k(-3b^2+2b+13/4)+(1-6b)\sigma+6b-7],\\
L_0={}&(b+1)(b+3)k^2/4-(6b^2+5b+7)k/2+4+6b-6b\sigma\\
&+\rho[-\sigma^2+6\sigma+(5+6b)k-18],\\
L_D={}&3\rho\sigma(b\sigma+1)+k(3b^2+3b+1)-3b-2.
\end{aligned}
$$
固定八项顺序为
$$
L_0,\quad L_e,\quad L_D,\quad
N_0,\quad N_x-2N_e,\quad P_0-wN_e,\quad
P_x-4N_e,\quad P_e-(k+2)N_e.
\tag{10}
$$
这八项分别是十二实际来源中位置 $(0,2,5,7,8,9,10,11)$ 的
$$
\left(\frac1{k^2\rho},\,\frac1k,\,\frac2{k^3\rho},\,1,1,1,1,1\right)
$$
倍。只有旧单位被用于这个规范，不反演任一必要多项式或行列式头。

## 6. 真线性 rho 来源与完整清幂投影

定义
$$
\begin{aligned}
A={}&-3(b+1)(6b^3+17b^2+9b+2)k^2
 +4(36b^2+30b+7)k-32(3b+1),\\
D={}&(72b^3+132b^2+66b+13)k-4(18b^2+27b+7).
\end{aligned}
$$
准确原组合是
$$
\boxed{C:=A-3D\rho
=12b(1-6b)L_0-12(6b+1)L_e+4(1-6b)L_D
+18b(1-6b)L_x.}
\tag{11}
$$
源必须从当前真 (9) 返回 (11)。$D$ 未付款，程序中没有 $D^{-1}$。

令 (10) 的八个实际约简函数为 $F_i=n_i/d_i$。程序先证其 $d_i$ 只由旧 $b,k$ 支持；逐个将 $n_i$ 写为 $\rho$ 多项式
$$
n_i=\sum_{\ell=0}^{d_i^\rho}c_{i\ell}(b,k)\rho^\ell.
$$
对每个完整来源都构造
$$
\Pi_i=\sum_{\ell=0}^{d_i^\rho}
c_{i\ell}A^\ell(3D)^{d_i^\rho-\ell},
$$
$$
Q_i=\sum_{\ell=1}^{d_i^\rho}c_{i\ell}(3D)^{d_i^\rho-\ell}
\sum_{j=0}^{\ell-1}(3D\rho)^{\ell-1-j}A^j.
$$
逐项精确乘回
$$
\boxed{\Pi_i=(3D)^{d_i^\rho}n_i+C Q_i.}
\tag{12}
$$
零来源取 $\Pi_i=Q_i=0$；常数来源取 $Q_i=0$。源确认每个 $\Pi_i$ 完全不含 $\rho$，但绝不由此将 $A=D=0$ 纤维删去。那条纤维可能使投影自动为零，仍完整保留。

## 7. 固定 QQ(b)[k] 生成及其分母覆盖

完整八项投影先形成后，按 (10) 次序在 $\mathbb Q(b)[k]$ 作带八项标签的 Euclid。系数域的每个 $\mathbb Q[b]$ 整除及 $k$ 多项式除法都准确乘回；首一化仅是系数域运算，不支付原参数分母。

目标为 $1$。如果生成元尚有非恒数 gcd，只可从中剥除已付
$$
S_{\rm proj}=bk(2b-1)(2b+1)
\tag{13}
$$
的支持，逐次构造并回乘字面的支持幂；不能反演 $A,D$、某个结果首项、原 $C_8$ 或其它未付因子。若出现未付部分，准确返回该必要关系并停止这个目标，不改来源或搜索纤维。

清掉全部 $\mathbb Q(b)$ 标签分母，普通返回
$$
\sum_iT_i\Pi_i=B(b)S_{\rm proj}^{\,e}
\tag{14}
$$
或相应的未付 gcd 必要目标。所有 $b$ 分母的零纤维均保在 $B(b)$ 内。源从不把 $\mathbb Q(b)$ 中的 $1$ 直接当成原商的单位。

## 8. 从全部投影回到十二原分子及实际分母

记 (11) 在 $L_x=0$ 后的八个原系数为
$$
c=(12b(1-6b),-12(6b+1),4(1-6b),0,0,0,0,0).
$$
令
$$
Q_T=\sum_iT_iQ_i.
$$
由 (12) 与 (11)，(14) 的每个八项实际来源乘子明确为
$$
\boxed{M_i=T_i(3D)^{d_i^\rho}d_i+Q_Tc_i.}
\tag{15}
$$
源在完整三参数环上回乘 $\sum_iM_iF_i$，再用 (9)、(10) 的真正旧单位缩放回填十二个原 $J_j$，包含所有零标签。

此时每个乘子分母只含原 $b,k,\rho$ 幂。先取其实际 lcm $D_{\rm tag}$，再取十二个实际来源分母的 lcm $D_{\rm src}$；二者都必须用原支持精确付款。最终形成十二个普通分子乘子 $A_j$ 并完整返回
$$
\boxed{\sum_{j=0}^{11}A_j\,\operatorname{num}(J_j)
=D_{\rm tag}D_{\rm src}\,B(b)S_{\rm proj}^{\,e},}
$$
$$
\boxed{\sum_{j=0}^{11}
  \bigl[A_j\,\operatorname{den}(J_j)\bigr]J_j
=D_{\rm tag}D_{\rm src}\,B(b)S_{\rm proj}^{\,e}.}
\tag{16}
$$
只保这个实际已付的清分母多项式，不额外把它膨胀成更大的支持幂。若最终有未付 gcd，(16) 的右侧换成同一次普通返回的准确必要目标，不宣布空性。

最后只从 $B(b)$ 剥除 (13) 的已付支持。剩余非零常数并且 (16) 全返回，才排除当前整个 $\lambda+\mu=0$ 原支；否则只登记剩余纯 $b$ 必要覆盖，完整保留全部未付纤维。全原的 $L_x$ 线性商由第 2 节的普通误差回填，$A=D=0$ 的退化纤维没有在任何步骤被删去。

## 9. 固定日志与结论范围

日志依次记录：全部十二原来源；全部八项原节点投影；固定生成步骤；从投影、真实线性组合回到八项；十二实际分子和分母的完整普通返回；已付支持剥除后的准确结果。仅记录次数、项数、哈希及阶段，所有数学系数可由固定源重建，不入库或编码传送。

实际回执须列源提交和 SHA、Python/flint 版本、起止时刻、120 秒／1 GiB／外 135 秒、RSS、退出码、stdout/stderr 字节与 SHA、真实最后完成阶段。任何异常、超时或未付 gcd 都如实保留，不能冒称已经完成普通排除。

本输入不处理另一 $\kappa=0$ 常数域程序，不将根线程独立的 $D=0$ 八次必要覆盖误当成已排空，也不因本输入存在便宣称 $n=0$、三邻 K4 或普通 ISP 完成。
