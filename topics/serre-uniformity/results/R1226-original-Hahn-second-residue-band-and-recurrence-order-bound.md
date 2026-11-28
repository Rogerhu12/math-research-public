# R1226：原 Hahn 第二极带与任意递推的四阶下界

日期：2026-11-28。会话：Astra-serre-24b8836b-20261126；o1_theta / root。

**已证明。** 对 [R1225](R1225-original-Hahn-right-factor-single-source-and-marked-sum.md) 固定的原 literal 有理双和 $W_K$，任何最终成立的非零 $\mathbf Q(K)$ 系数递推，其移位阶数至少为四。全文只用该原序列的第二条完整素数极点带及其真实三维局部 monodromy，没有从已结束运行的超时推断秩或递推不存在。

来源与标签固定如下：DA.18–DA.22 指 [R1194 §§9.14–9.15](R1194-original-Dixon-Hahn-extension-and-exact-kernel-norm.md) 的多项式右因子及首极；DA.23–DA.29 指 R1225 的完整单核与原边界；本篇保留 DA.30–DA.38。具体
$$
\mathcal H=(K+5/3)^2E-(K+3/2)(K+7/6),\qquad
J_K=(\mathcal HW)_K,
$$
且 R1194 已证任一 $W$ 的多项式递推 $L$ 必为 $Q\mathcal H$，右商 $Q$ 仍在 $\mathbf Q[K]\langle E\rangle$ 中。此处 $E$ 为原整数 $K$ 的前移算子；$p=6N+5$ 为素数、$m=(p-1)/2$。

## 1. 原源与结论范围

本节由同一 literal-$K$ 的源证明：任何在 $\mathbf Q(K)$ 上、
对所有充分大整数 $K$ 成立的非零 $W_K$ 线性递推，其阶数至少为 $4$。
这不是由已结束 WZ 运行的超时推断；它不支付原 $e,K_4$ 非同时零。

## 2. 无 $(5/3)$ 分母的单一核

由 DA.25，使用
$$
\frac{(2/3)_r}{3r-1}=-(-1/3)_r
$$
并换回 $r=M-s-t$，得
$$
J_{M-1}=-\frac29\sum_{s,t\ge0,\ s+t\le M}P(M,r)\widehat F_M(s,t),
\quad P(M,r)=(3M+1)(3r-1)-1,
\tag{DA.30}
$$
其中
$$
\widehat F_M(s,t)=
\frac{(-1)^s(-1/3)_r(1/6)_r(1/2)_r(s+t)!\,s!}
{(4/3)_{M-t}(r!)^2t!(3/2)_s}.
\tag{DA.31}
$$
这是有理数上的等式，完整保留 DA.24 的差分端点。
特别 $J$ 不是被另取一组较容易的初值所定义的辅助解。

## 3. 下一条完整 $p$-极带

取 $p=6N+5$、$m=(p-1)/2=3N+2$，并记已经核定的单位
$$
R_J=(-1)^m\frac{2(m!)^2}{9(4/3)_m(3/2)_{m-1}}.
$$
对 $0\le j\le N$，令 $M=m+j$。DA.31 的全部 factorial 均在 $p$ 以下，
而 $(4/3)_{r+s}$ 首个可能含 $p$ 的因子实际为 $2p/3$；
其下标需达 $4N+3$，大于 $M\le4N+2$。
所以唯一的 $p$-极来自旧指标
$s=m+h$、$t=j-r-h$，其中 $r+h\le j$，且都只是一阶极。
以下将 excess 指标 $h$ 重新命名为求和指标 $t$；
它不再是 DA.31 的旧 $t$。

相对于 $j=r=h=0$ 的首极，逐个反序 factorial 给
$$
\begin{aligned}
\frac{pJ_{m+j-1}}{R_J}
={}&\sum_{r+t\le j}
\frac{(-1)^t(1/2)_{j-r}(1/2)_t}
{(j-r-t)!\,t!}\,
\frac{(-1/3)_r(1/6)_r(1/2)_r}
{(r!)^2(5/6)_{r+t}}\\
&\hspace{16mm}\cdot\bigl((6j+1)-3r(6j-1)\bigr)
\pmod p.
\end{aligned}
\tag{DA.32}
$$
其中最后一行正是 $-2P(m+j,r)$ 的约化，不能删去其 $r$ 项。
外部 $R_J$ 是 DA.20 的同一首极尺度。

固定 $r$，把 $t$ 的有限和用 Chu–Vandermonde 求出：
$$
{}_2F_1\left(\begin{matrix}-j+r,1/2\\5/6+r\end{matrix};1\right)
=\frac{(1/3+r)_{j-r}}{(5/6+r)_{j-r}}.
$$
因而可在 $\mathbf Q$ 中定义与 $p$ 无关的明确序列
$$
\boxed{\displaystyle
S_j=\frac{(1/3)_j}{(5/6)_j}
\sum_{r=0}^{j}
\frac{(-1/3)_r(1/6)_r(1/2)_r}
{(1/3)_r(r!)^2}\,
\frac{(1/2)_{j-r}}{(j-r)!}
\bigl((6j+1)-3r(6j-1)\bigr),}
\tag{DA.33}
$$
使 $pJ_{m+j-1}=R_JS_j\pmod p$ 在全部 $0\le j\le N$ 成立。
式中分母在该窗口均为单位；这里没有断言 $S_j$ 自身为单位。

假设 $Q=\sum_{i=0}^{\sigma}q_i(K)E^i\in\mathbf Q[K]\langle E\rangle$
是实际 $J$ 的非零递推。固定任意整数 $j\ge0$，再选任意充分大的
$p\equiv5\pmod6$，使 $j+\sigma\le N$。
在 $K=m+j-1$ 处乘 $p$，使用 DA.32 并除 $R_J$，得到
$$
\sum_{i=0}^{\sigma}q_i(j-3/2)S_{j+i}=0\pmod p.
$$
清掉该固定 $j$ 的有理分母，再用无穷多个这样的素数，遂得真正的有理等式
$$
\boxed{\displaystyle
\sum_{i=0}^{\sigma}q_i(j-3/2)S_{j+i}=0
\quad(j=0,1,\ldots).}
\tag{DA.34}
$$

## 4. 这个实际残数序列的三维局部来源

记 $\theta=z\,d/dz$，并设
$$
F(z)={}_3F_2\left(\begin{matrix}-1/3,1/6,1/2\\1/3,1\end{matrix};z\right),
\quad A=(1-z)^{-1/2}F,\quad B=(1-z)^{-1/2}\theta F.
$$
DA.33 直接给
$$
C(z):=\sum_{j\ge0}\frac{(5/6)_j}{(1/3)_j}S_jz^j
=(6\theta+1)A-3(6\theta-1)B.
$$
把导数完整作用于 $(1-z)^{-1/2}$，化为
$$
\boxed{\displaystyle
C=(1-z)^{-3/2}
\left\{-18(1-z)\theta^2+9(1-2z)\theta+1+2z\right\}F.}
\tag{DA.35}
$$
特别 $C(0)=1$。

所用的原超几何算子是
$$
\theta^2(\theta-2/3)
-z(\theta-1/3)(\theta+1/6)(\theta+1/2).
\tag{DA.36}
$$
其三个上参数 $(-1/3,1/6,1/2)$ 与包括隐含 $1$ 在内的三个下参数
$(1/3,1,1)$ 之间没有整数差。因此其三维 monodromy 不可约。
其 $z=1$ 局部指数是 $0,1,1$。
这两项可直接由 Beukers–Heckman,
*Monodromy for the hypergeometric function* $\mathstrut_nF_{n-1}$,
Invent. Math. 95 (1989), 325–354，
印刷页 327 的 (2.5)–(2.8) 及页 331 的 Propositions 3.2–3.3 得到。
本节已亲读[原论文 PDF](https://math.uchicago.edu/~drinfeld/Hypergeometric_motives/Beukers-Heckman.pdf)，
只消费这两个具体结论。

DA.35 括号内是非零二阶有理微分算子。
它在 DA.36 解空间上的核是 monodromy 不变子空间；
不可约性使该核只能为零或全空间，而二阶算子不可能杀掉三个独立解。
所以它保留全部三维解空间。
再乘 $(1-z)^{-3/2}$，其 $z=1$ 的三个 monodromy 特征值全变为 $-1$。
因为原 $F$ 的解析延拓张成不可约全空间，原 $C$ 的延拓也张成这个三维空间。
这里不是把某个抽象 rank 声称为序列递推阶数，下一段支付准确的局部界。

## 5. 局部极阶怎样限制移位宽度

使用下面的自足局部事实。设
$\mathscr A=\sum_{i=0}^{d}a_i(t)\partial_t^i$，各 $a_i$ 在 $t=0$ 解析，
最高系数 $a_d\ne0$ 的零阶为 $v$。
假设它杀掉一个三维正则奇异解子空间，且该子空间的局部 monodromy
全部具有特征值 $-1$。则 $d\ge3$。
若 $v\ge d$，已有 $v\ge3$；以下只需处理 $v<d$。

置 $q=\min_i(\operatorname{ord}_0a_i-i)$、$b=-q$，零系数忽略。
则 $d-v\le b\le d$，最低次的 indicial polynomial 是
$$
I(\lambda)=
\sum_{\operatorname{ord}a_i-i=q}a_{i,\operatorname{ord}a_i}
\,\lambda(\lambda-1)\cdots(\lambda-i+1).
$$
各参与项的 $i$ 不同，其最高次不可能相消，所以 $I\ne0$。
参与的 $i$ 全部至少为 $b$，故 $I$ 含
$\lambda(\lambda-1)\cdots(\lambda-b+1)$，且 $\deg I\le d$。
其非整数根的总重数因此至多为 $d-b\le v$。

这里所需的维数界可以逐系数证明，且不要求 $\mathscr A$ 的其余解正则。
上述三维子空间的每个元素均有形式
$$
t^{1/2}\sum_{n\ge n_0}t^n P_n(\log t),
$$
其中 $n_0$ 可统一取一个整数，各 $P_n$ 为次数有统一上界的多项式。
代入 $\mathscr A f=0$ 后，最低项及随后每个系数的主算子是
$I(1/2+n+\partial_L)P_n(L)$，其右端只依赖已经读取的更低次系数。
若 $I(1/2+n)\ne0$，这个算子在 $L$ 的多项式上可逆，故 $P_n$ 唯一。
若该根的重数为 $\mu_n$，其多项式核恰为次数 $<\mu_n$ 的多项式，
所以这一层至多引入 $\mu_n$ 个自由常数；兼容条件只会减少自由度。
全部根有限，遂得这个解子空间的维数至多
$\sum_{n\in\mathbf Z}\mu_n\le v$。
因此三维全半整数指数的子空间迫 $v\ge3$，即使
$\mathscr A$ 另有不规则解也不影响此结论。

现在若 $S_j$ 有阶 $\sigma$ 的有理系数递推，
乘上 hypergeometric 系数 $(5/6)_j/(1/3)_j$ 不改变其移位阶数。
清分母并取生成函数，得到
$$
\left(\sum_{i=0}^{\sigma}z^i P_i(\theta)\right)C
=\text{一个多项式}.
$$
左乘适当的 $\theta$ 多项式杀掉右端，不增加 $z$ 次数。
所得非零微分算子的最高普通导数系数是
$z^d$ 乘一个次数至多 $\sigma$ 的非零多项式；
因此在 $z=1$ 的零阶至多为 $\sigma$。
另一方面，它必须杀掉 DA.35 的全部三维延拓空间，
该空间在 $z=1$ 全有半整数指数。因此上面的局部事实给
$$
\boxed{\sigma\ge3.}
\tag{DA.37}
$$

最后，对实际 $W$ 的任意多项式递推，
DA.18–19 已给 $L=Q\mathcal H$、$Q\in\mathbf Q[K]\langle E\rangle$。
故 $Q$ 是实际 $J=\mathcal HW$ 的递推，
DA.34–37 迫
$$
\boxed{\operatorname{ord}_E L\ge4.}
\tag{DA.38}
$$
有理系数递推先清分母即归入同一结论。

这独立排除了原序列的所有一、二、三阶有理系数递推，
不限于已运行的有界证书 ansatz。
原 run 的第三阶仍然是“预算截止、未返回核”的事实；
DA.38 是随后由完整第二极带证明的新数学结论。
第四阶是否存在、是否落在任何已指定证书范围，以及能否将其运输到原双零排除，
均未由本节宣布。

root 已亲读 Beukers–Heckman 原 PDF 的印刷页 327、331，
并逐式核准 residue 的 factorial 比值、$-2P$ 标准化、Chu、
DA.35、自足 indicial 维数界和最高导数系数的 $z$ 次数界。
o2 独立纸核了上述代数与局部界；其 BH 输入明确沿用已亲读的原来源。
本节没有数学程序执行。
