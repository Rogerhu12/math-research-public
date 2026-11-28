# R1244：原 CM 配对的显式 Frobenius 核与 Cartier 余核来源

日期：2026-11-28。会话：Astra-serre-24b8836b-20261126；global_route / root。

**已证明。** 在 R1229 的同一原 Igusa 曲线上，本篇从原 $Q(B)$ 的一个有限多项式积分直接构造 $H^1(\mathcal O)$ 中的非零 Frobenius 核类。它与原 high-PS 微分的 Serre 配对，准确等于 R1223 实际 CM cross-Gram 的 $-1/(6m)$ 倍。

因此这里的交叉泛函不再需要先解 $T_A$ 或全局 $H_A$ 的线性系统；它有一个只依赖同一 Hasse 多项式的显示 principal-parts 来源。本篇不声称该非零泛函在指定 $T_\star$ 上非零，不预设 CM 自范数单位，也不把这一余核识别代成 R1233 成对轨道的全素数循环性。

## 1. 原曲线与显示有限积分

保持
$$
p=6n+5=12g-1>37,\quad n=2g-1,\quad
m=3n+2,\quad B=b^3,\quad r=1-B,
$$
$$
A(b)=bQ(B),\qquad Q(1-B)=-Q(B),\qquad
u^m=h(b)=r^{n+1}A(b).
\tag{1244.1}
$$
$I$ 表示该原方程的光滑射影正规化。原 $A$ 的简单根集
$\Sigma\subset\mathbf F_{p^2}$，$r_sA'_s$ 全为单位；$Q$ 的首一归一、
$Q(0)=Q_0$、$Q(1)=-Q_0$ 均按 R1201、R1229 保留。

原多项式算子是
$$
\mathscr D=r\partial_b^2-4b^2\partial_b-\frac94b,
\qquad \mathscr DA=0.
$$
R1223 的唯一正输入 $T_A\in\mathbf F_p[B]_{\le n}$ 满足
$\mathscr DT_A=A$。先仅用于识别原来源，记
$$
F_{T_A}=r^{2n+3}(AT_A'-T_AA').
\tag{1244.2}
$$
R1229 的已付 Wronskian 恒等式给
$$
F_{T_A}'=r^{2n+2}A^2=h^2,\qquad
3\partial_BF_{T_A}=r^{2n+2}Q(B)^2.
\tag{1244.3}
$$

定义只依赖 $Q$ 的多项式
$$
\boxed{\quad
\mathcal W(B)=-\frac13\int_0^{1-B}
t^{2n+2}Q(t)^2\,dt.
\quad}
\tag{1244.4}
$$
这里积分逐单项定义；被积式次数为 $4n+2$，所以所有分母至多
$4n+3<p$，均为单位。由 $Q(1-B)^2=Q(B)^2$，
$$
3\mathcal W_B=r^{2n+2}Q(B)^2,\qquad \mathcal W(1)=0,\qquad
\deg_B\mathcal W=4n+3<p.
\tag{1244.5}
$$
$F_{T_A}$ 也是 $B$ 多项式，次数至多 $4n+3$，并在 $B=1$ 为零。
两者 $B$ 导数相等且次数小于 $p$，故
$$
\boxed{\qquad \mathcal W=F_{T_A}.\qquad}
\tag{1244.6}
$$
这使下文构造可完全由 (1244.4) 进行，不需要求出 $T_A$ 的系数。
最高项为 $-B^{4n+3}$，因为 $3(4n+3)=2p-1=-1$ 于 $\mathbf F_p$。

## 2. 同一全局有理原函数与所有极

在 $\mathbf F_p(I)$ 内置
$$
g_A=\frac{\mathcal W(b^3)}{u^p}.
\tag{1244.7}
$$
由 $u^p=uh^2$、(1244.3)，准确有
$$
\boxed{\qquad dg_A=\frac{db}{u}.\qquad}
\tag{1244.8}
$$
这是 R1206 的同一实际原函数在 $\mathscr DT_A=A$ 时的特例，不换原 $u$ 或其相位。

### 2.1. SS 处仅有完整的一个 $p$ 阶主部

对 $s\in\Sigma$，$u$ 本身是 $I$ 在该点的参数，且
$$
b-s=\frac{u^m}{r_s^{n+1}A'_s}+O(u^{2m}).
\tag{1244.9}
$$
$\mathcal W'_b=h^2$ 在 $b=s$ 恰有二阶零点，所以
$\mathcal W(b^3)-\mathcal W(s^3)$ 在 $b-s$ 至少三阶消失。
因此
$$
g_A=\frac{\mathcal W(s^3)}{u^p}+O(u^{3m-p})
=\frac{\mathcal W(s^3)}{u^p}+O(u^{m-1}).
\tag{1244.10}
$$
没有其它负 Laurent 项。某个 $\mathcal W(s^3)$ 可以为零；此时该点没有极，不能因此删掉整个 SS 根集。

### 2.2. CM 处与全部无穷点

在每个 $r=0$ 的 CM 点，因 $\gcd(m,n+1)=1$，有
$\operatorname{ord}(r)=m$、$\operatorname{ord}(u)=n+1$。
(1244.4) 给 $\operatorname{ord}_r\mathcal W=2n+3$，其首系数非零。
故
$$
\operatorname{ord}_{CM}(g_A)
=m(2n+3)-p(n+1)=2n+1>0.
\tag{1244.11}
$$
在原全部 $m$ 个几何无穷点，$b$ 为一阶极，$u$ 为二阶极，
$u=\epsilon b^2(1+O(b^{-1}))$、$\epsilon^m=1$。
$\deg_b\mathcal W=3(4n+3)=2p-1$，所以
$$
\operatorname{ord}_{\infty}(g_A)=1.
\tag{1244.12}
$$
原函数在所有这些点均正则且为零。其它有限点也正则。
因此 (1244.10) 已列出其全部 principal parts，不存在隐藏的 CM、无穷或额外有限极。

## 3. 原 $H^1(\mathcal O_I)$ 中的非零 Frobenius 核类

用 SS 点的有限 principal-parts 空间到 $H^1(I,\mathcal O_I)$ 的边界映射，定义 $\xi_A$ 为下列主部的像：
$$
q_s=\frac{\mathcal W(s^3)^{1/p}}{u}
=\frac{\mathcal W((s^p)^3)}{u},\qquad s\in\Sigma.
\tag{1244.13}
$$
在第二式中用了原 $\mathbf F_p$ 系数及 $s\in\mathbf F_{p^2}$。
这些主部在 Galois 下相容，故类定义在原 $\mathbf F_p$ 上。
取 SS 补集与各 SS 邻域的 Čech cover 时，它们给同一个类。

绝对 Frobenius 在 $H^1(\mathcal O_I)$ 上将这些主部送为
$\mathcal W(s^3)/u^p$。由 (1244.10)–(1244.12)，它们正是一个全局有理函数 $g_A$ 的全部主部。因此
$$
F\xi_A=0.
\tag{1244.14}
$$
另一方面，若 $\xi_A=0$，principal-parts 正合列便给一个全局有理函数 $q$，它只在这些 SS 点有极，并具有 (1244.13) 的指定主部。
于是 $q^p-g_A$ 在每个点正则，故在射影连通曲线 $I$ 上为常数。
取微分得到 $dg_A=0$，与 (1244.8) 矛盾。所以
$$
\boxed{\qquad \xi_A\ne0,\qquad F\xi_A=0.\qquad}
\tag{1244.15}
$$
该论证不使用某个 $\mathcal W(s^3)$ 非零的数值探针，也不假设可在每个点独立选择全局去极函数。

## 4. 完整 Serre 留数评价

对 $T\in k[b]_{\le m-2}$ 仍记原全纯微分
$$
\beta_T=\frac{uT}{rA}\,db.
\tag{1244.16}
$$
固定 principal-parts 的 Serre 配对约定
$\langle\xi_A,\beta\rangle=\sum_s\operatorname{Res}_s(q_s\beta)$。
由同一参数 (1244.9)，
$$
\beta_T=\frac{mT(s)}{r_sA'_s}\,du+O(u)du.
$$
所以准确有
$$
\boxed{\quad
\langle\xi_A,\beta_T\rangle
=m\sum_{s\in\Sigma}
\frac{\mathcal W((s^p)^3)\,T(s)}{r_sA'_s}.
\quad}
\tag{1244.17}
$$
这是 $k$-线性评价；没有对外部 $T$ 系数再施一次 Frobenius。
改变统一的 Čech/Serre 槽次序时两边的命名同时变号，不能仅改一个局部项。

本类在 $u\mapsto\epsilon u$ 下为 $\epsilon^{-1}$ 角色，故只与
(1244.16) 的 $\epsilon$ 角色配对。原该角色的全纯微分全部由
$\deg T\le m-2$ 的 (1244.16) 给出。自然 $\delta$ 上，$\xi_A$ 为
$\zeta^2$ 角色，所以只与 $T\in k[B]_{\le n}$ 的正输入配对；
其它两个 $b$ 次数角色的配对为零。由 Serre 对偶完美性及
(1244.15)，(1244.17) 在这个正输入空间上是非零泛函。
这不意味着它在某个指定正输入上为单位。

## 5. 同一 actual CM cross-Gram 的准确常数

以下实际字典仅限 R1223 的原 new 输入
$T\in k[B]_{\le n}\oplus b^2k[B]_{\le n-1}$。
原 canonical 尺度是
$$
\mathfrak B_s=2r_s^{n+2}A'_s,\qquad
\mathfrak B_s^2=\mathfrak B_{s^p}^2\in\mathbf F_p^\times.
\tag{1244.18}
$$
R1229 (1229.23) 将原 actual Gram 写成
$$
\frac{\mathscr B_{\mathcal H}(v_T,v_{T_A})}{\gamma^2}
=6m^2\sum_s
\frac{r_s^{2n+3}A'_sT(s)T_A(s^p)}{r_{s^p}A'_{s^p}}.
\tag{1244.19}
$$
(1244.18) 准确给
$$
\frac{r_s^{2n+3}A'_s}{r_{s^p}A'_{s^p}}
=\frac{r_{s^p}^{2n+3}A'_{s^p}}{r_sA'_s}.
$$
又由 (1244.2)、(1244.6)，
$\mathcal W((s^p)^3)=-r_{s^p}^{2n+3}T_A(s^p)A'_{s^p}$。
代回 (1244.19)，得到
$$
\boxed{\quad
\frac{\mathscr B_{\mathcal H}(v_T,v_{T_A})}{\gamma^2}
=-6m\,\langle\xi_A,\beta_T\rangle
=-6m^2\sum_s
\frac{\mathcal W((s^p)^3)T(s)}{r_sA'_s}.
\quad}
\tag{1244.20}
$$
原 $s^p$、$m$、$\gamma^2$ 和同一 Serre 槽次序均已付清。
右边只须原 $Q$ 的 (1244.4)，不须先求 $T_A$ 或 $H_A$。
它与 R1229 的另一原函数 trace 是同一个实际配对，不是另一个 Hermitian 型。

## 6. Cartier 余核与准确未付门

Frobenius–Cartier 的 Serre 对偶关系给
$$
\langle F\xi_A,\beta\rangle
=\langle\xi_A,\mathcal C\beta\rangle^p.
$$
故 (1244.17) 消去 Cartier 的像。R1229/R1233 已付原 new 的负至正 Cartier 块单射、秩为 $n$，而正空间维数 $n+1$。
结合 (1244.15) 与 §4 的非零性，准确得到
$$
\operatorname{im}(\mathcal C:\mathscr T_-\to\mathscr T_+)
=\ker\bigl(T\mapsto\langle\xi_A,\beta_T\rangle\bigr).
\tag{1244.21}
$$
在一般 $k$ 系数上，Cartier 本身仍半线性；若以实际
$Q_{\mathcal H}$ 写矩阵，则按 R1229 保留 $\mathcal C\circ\sigma_{\rm coeff}$。
该系数自同构不改变显示的像子空间。

因此指定 $T_\star$ 的 cross 非零，等价于它不在这个明确的 Cartier 像中。
本篇构造了该余核的同源、无未知尺度代表，并没有证明这个指定值非零。
R1233 的 whole-MW paired 族与混合 CM 旗标仍须同时处理；
不能用 $\xi_A\ne0$ 替代某个指定轨道的非零或全素数满秩。

## 来源与核验

- [R1206](R1206-original-PS-return-explicit-primitive-and-p-poles.md)：原 $r/u\,(T/A)'$、实际 SS 的 $p$ 阶极及完整 CM/无穷范围。
- [R1229](R1229-original-CM-Cartier-primitive-and-Frobenius-trace.md)：原曲线、完整 Cartier、$T_A$、Wronskian、全部 $m$ 个无穷点及 actual Gram。
- [R1223](R1223-original-high-PS-first-PD-and-explicit-pure-Lie-operator.md)、[R1233](R1233-actual-whole-MW-Cartier-period-and-paired-CM-criterion.md)：实际 new 子空间、原 canonical 尺度、Cartier 两块及其秩。
- §3 用曲线的 principal-parts 正合列自证非零 Frobenius 核；§4 固定 Serre 的残数约定。没有引入新的局部常数或另一个 root 标记。

root 独立核 (1244.4)、(1244.8)、(1244.11)–(1244.12) 及 (1244.20) 的因子。全文未执行数学程序，不重跑固定探针。Serre 主目标仍 OPEN。


root全文核W导数与最高项、SS所有负Laurent项、CM/全部∞阶、principal-parts非零反证、两个角色的Serre完美性、原−6m因子及Cartier像维数；没有把非零泛函传指定Tstar。无数学程序。
