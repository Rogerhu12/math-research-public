# R1447 — 原 CM 主部的双标量 Cartier 像判据

**状态：已证明下述等价判据及其两个标量的准确来源；尚未证明判据无解。** 原 whole-MW、$I/pI$ 和 Serre 主目标仍 OPEN。

日期：2026-11-30。会话：Astra-serre-24b8836b-20261126。全文纸证，没有执行数学程序或重跑有限素数窗口。

## 1. 保持原曲线、实际 Cartier 及接触核

取 $p=6k-1=12g-1>37$，$k=2g$，$m=3k-1$。原曲线和多项式仍为
$$
 I:\ u^m=(1-b^3)^k A(b),\qquad A(b)=bQ(b^3),
$$
其中 $Q$ 是 R1229 (1229.2) 的首一多项式，次数 $k-1$，$Q(1-B)=-Q(B)$，$Q(0)\ne0$，全部简单根在 $\mathbf F_{p^2}$，且不在 $0,1$。置
$$
 X=1-B,\quad B=b^3=1-X,\quad q(X)=Q(1-X),\quad A_1=q(0).
$$
本篇的 $q$ 只是同一多项式的改元，不是 Hecke 元素。有限或形式的 $B^\nu$ 一律在 $X=0$ 取常项一的分支，所用次数小于 $p$。

令
$$
 \mathscr T=\mathbf F_p[B]_{\le k-1}
       \oplus b^2\mathbf F_p[B]_{\le k-2},\qquad
 \beta_T=\frac{uT}{X A}\,db.
$$
$\mathsf Q=\mathcal C\circ\sigma_{\rm coeff}$ 是 R1229 §2、§8 的同一实际线性 Cartier 算子；在 $\mathbf F_p$ 输入上就是 $\mathcal C\beta_T=\beta_{\mathsf QT}$，没有未定缩放。R1273、R1425 的完整接触核为
$$
 \mathscr G=\{T\in\mathscr T:T/A=c+O(X^{k+1})
                         \text{ 对某 }c\in\mathbf F_p\}.
$$
其维数为 $k-1$。原新增行仍是 $f(T)=((\mathsf Q-1)T)(1)$。R1425 已证明 $f|_{\mathscr G}\ne0$；本篇研究的是更小的 $\mathscr G\cap\operatorname{im}\mathsf Q$。

定义已付 Frobenius 核的同一多项式
$$
 w(X)=-\frac13\int_0^X t^{2k}q(t)^2\,dt.
 \tag{P1}
$$
其次数 $4k-1<p$；积分所有分母均为单位。它正是 R1244 的 $\mathcal W(1-X)$，不改原尺度。

## 2. 两个标量的显示判据

记 $[\,\cdot\,]_{<k}$、$[\,\cdot\,]_{\le2k}$ 为 $X$ 展开中的相应截断。置
$$
 R_0=[B^{-1}q^{-3}]_{<k},\qquad
 S=B^{-1/3}q=\sum_{\nu\ge0}s_\nu X^\nu ,
$$
$$
 c_*=[X^{2k}]B^{-4/3}q^{-2}-1-[X^{2k}]S R_0.
$$
取标量 $\rho,\sigma$，形成
$$
 R=R_0+\rho X^k+\sigma X^{k+1},\qquad
 s_k\rho+s_{k-1}\sigma=c_*.
 \tag{P2}
$$
下文证明 $(s_k,s_{k-1})\ne(0,0)$。所以 (P2) 的解恰为一条仿射直线，只有一个自由标量。

原问题的严格等价式是
$$
\boxed{\quad
 f|_{\mathscr G\cap\operatorname{im}\mathsf Q}=0
 \quad\Longleftrightarrow\quad
 \begin{gathered}
 \text{存在满足 (P2) 的 }R\text{ 及 }\lambda\in\mathbf F_p^\times,\\
 [B^{2k}qR]_{\le2k}\equiv
       \lambda X^{2k}w(X)^p\pmod{\,Bq(X)} .
 \end{gathered}
 \quad}
 \tag{P3}
$$
右端 $w(X)^p$ 是在函数域中的真正 $p$ 次幂，随后才在 $Bq$ 中取余；它把剩余根 $X_s$ 送为 $X_s^p$。不能只对 $\mathbf F_p$ 系数作 Frobenius 而保留指数。$Bq$ 次数为 $k$、平方自由，$X$ 在此商环中可逆。

(P3) 只有 (P2) 的一个参数和 $\lambda$ 两个标量。它仍是一组实际同余条件，本文没有宣称其无解，也不以条件数多于参数数目作无解证明。

## 3. 新行及接触旗标的实际主部

在唯一的 $b=1,u=0$ CM 点取有限主部
$$
 \vartheta_j=\operatorname{pp}_{b=1}\frac{b^2}{uX^j},
 \qquad 0\le j\le k .
$$
把其类投到 $\mu_m$ 的 $u^{-1}$ 型以及原两个非平凡三次 deck 型；仍记为 $\vartheta_j$。使用同一 Serre 残数约定，因为 $dX=-3b^2db$ 且 $\operatorname{ord}_{CM}X=m$，
$$
 \langle\vartheta_j,\beta_T\rangle
       =-\frac m3[X^j]\frac{T}{A}.
 \tag{P4}
$$
取了新型投影不改变与 $\mathscr T$ 的配对。由 R1273 的完整核图，$j=1,\ldots,k$ 的这些行共同核恰为 $\mathscr G$；它们因而独立，并构成 $\operatorname{Ann}(\mathscr G)$ 的基。

曲线、该 CM 点与 (P4) 的系数都定义在 $\mathbf F_p$。Serre 对偶的 Frobenius–Cartier 公式及 R1229 的精确字典给
$$
 \langle(F-1)\vartheta_0,\beta_T\rangle
       =-\frac{m}{3A_1}f(T)
       \quad(T\in\mathscr T).
 \tag{P5}
$$
一般系数下先作同一系数线性化；这里在 $\mathbf F_p$ 基上陈述，未将半线性和线性算子混同。

R1244 的非零核类 $\xi_A$ 在全部 SS 点由主部
$$
 \frac{w(X_s)^p}{u}
 \tag{P6}
$$
给出，且 $F\xi_A=0$。所有 $X_s$ 均在 $\mathbf F_{p^2}$；因此这正是原 $\mathcal W(B_s)^{1/p}/u$。其配对泛函的核是 $\operatorname{im}\mathsf Q$。由有限维对偶，
左侧 (P3) 等价于存在 $a_1,\ldots,a_k,c\in\mathbf F_p$ 使
$$
 (F-1)\vartheta_0-\sum_{j=1}^k a_j\vartheta_j=c\xi_A.
 \tag{P7}
$$
R1425 的 $f|_{\mathscr G}\ne0$ 还迫 $c\ne0$。这只用了已证明的 ambient 行非零，未把它搬到 Cartier 像。

## 4. 全部 CM 与 SS 主部的运输

为方便写两个特征，取原三次 deck 的逆元 $\iota$，即
$\iota^*b=\zeta b,\ \iota^*u=\zeta^2u$；这只是 R1229 的 $\delta^{-1}$。对 $\iota$ 的 $\zeta$、$\zeta^2$ 型分别取投影。在 $b=\xi$、$\xi^3=1$ 的 CM 点上，原单点主部的两个投影分别带系数 $\xi/3,\xi^2/3$。用 $b=\xi B^{1/3}$，得到在全部三个 CM 点共同的表达式
$$
 \vartheta_j^{(+)}
   =\operatorname{pp}_{CM}\frac{B^{2/3}}{3uX^j},\qquad
 \vartheta_j^{(-)}
   =\operatorname{pp}_{CM}\frac{bB^{1/3}}{3uX^j}.
 \tag{P8}
$$
因此不同 CM 点的相位不是任选的。

置 $a(X)=\sum_{j=1}^k a_jX^{-j}$，并以 $\operatorname{pp}_{\le0}$ 表示保留 $X$ 的非正次项。用 $u^p=uX^{2k}b^2Q(B)^2$，(P7) 左边的两个型准确为
$$
 \operatorname{pp}_{CM}\frac{S_+(X)}{3u},
 \qquad
 \operatorname{pp}_{CM}\frac{bS_-(X)}{3u},
$$
$$
\begin{aligned}
 S_-&=\operatorname{pp}_{\le0}
       \big(X^{-2k}B^{-1}q^{-2}-1-aB^{1/3}\big),\\
 S_+&=\operatorname{pp}_{\le0}
       \big(X^{-2k}B^{2k-1}q^{-2}-1-aB^{2/3}\big).
\end{aligned}
 \tag{P9}
$$
说明有限精度：$F\vartheta_0$ 的两个高幂原本是
$B^{4k-4/3}$、$B^{4k-5/3}$，分别与 (P9) 相差
$B^{p/3}$、$B^{2p/3}$。在特征 $p$ 的常项一分支中它们为
$1+O(X^p)$；乘 $X^{-2k}$ 后不产生 CM 主部。常项一的
$B^{1/3},B^{2/3}$ 与 $1$ 的正次差也不产生主部。因为
$\operatorname{ord}u=k<m=\operatorname{ord}X$，
在 $1/u$ 或 $b/u$ 外保留非正 $X$ 次正好保留全部主部。

乘 $B^{2k}$ 后，$B^{2k+1/3}/B^{2/3}=B^{p/3}$。同样的有限精度和 $a$ 的最低次 $-k$ 因而给
$$
 S_+=\operatorname{pp}_{\le0}(B^{2k}S_-).
 \tag{P10}
$$
这里包含常数项，不能只对严格负次作截断。

两个全局有理函数 $S_+/(3u)$、$bS_-/(3u)$ 除 CM 外只有 SS 的简单 $u^{-1}$ 极。在全部无穷点 $u=\epsilon b^2(1+O(b^{-1}))$，且 $S_\pm$ 在 $X=\infty$ 有界，所以它们都正则。由全局主部正合列，CM 类等于这些 SS 主部的负类。

还需要准确的单射，不能任意删去 SS 主部。若只在 SS 有至多简单 $u^{-1}$ 极的该 $\mu_m$ 型主部类为零，取一个匹配的全局函数并对 $\mu_m$ 平均，得到 $H(b)/u$。在任一有限 $b$ 处，$H$ 的极都会使阶超过允许值，故 $H$ 是多项式。在三个 CM 点的正则性迫 $b^3-1\mid H$；在每个无穷点的正则性迫 $\deg H\le2$。所以 $H=0$。该 SS 主部映射确为单射。这个证明同时包括 $b=0$ SS 点及全部无穷分支。

$\xi_A$ 的 (P6) 只在 $+$ 型。因此 (P7) 的负型迫
$S_-(X_s)=0$ 于全部非零 SS 根；$b=0$ 时 $bS_-/u$ 已正则。令 $P_-=X^{2k}S_-$，便得
$$
 P_-=qR,\qquad \deg R\le k+1,\qquad
 R\equiv B^{-1}q^{-3}\pmod{X^k}.
 \tag{P11}
$$
正型在所有 SS 点（含 $b=0$）的等式是
$S_+(X_s)=-3c\,w(X_s)^p$。令 $\lambda=-3c$，用 (P10) 即得到 (P3) 的同余式。

## 5. 没有丢失的常数补偿，及逆向恢复

(P11) 恰给 (P2) 的 $R_0,\rho,\sigma$ 形式。由 (P9) 反解 $a$，必须令
$$
 B^{-1/3}
 \big(X^{-2k}B^{-1}q^{-2}-1-X^{-2k}qR\big)
 \tag{P12}
$$
的常数项为零，因为 $a$ 没有 $X^0$ 项。这个条件恰为
$$
 [X^{2k}]B^{-1/3}qR=[X^{2k}]B^{-4/3}q^{-2}-1,
$$
即 (P2)。

反之，若 $R$ 满足 (P11) 和这个常数条件，(P12) 的最低次至少为 $-k$。取其严格负部为 $a(X)$，就唯一恢复 $a_1,\ldots,a_k$，并逐项恢复 (P9) 的 $S_-$。常数条件保证没有遗漏一个 $\vartheta_0$ 系数。再用 (P10) 恢复 $S_+$；(P3) 的同余通过上一节 SS 主部单射恢复 (P7)，其中 $c=-\lambda/3$。因此 (P3) 的两个方向都成立，不仅是必要条件。

## 6. 为什么确实只剩两个标量

原 $q$ 的 Gauss 方程在本记号中为
$$
 X(1-X)q''+\left(\frac43-\frac83X\right)q'
                   -\frac{25}{36}q=0.
$$
置 $S=B^{-1/3}q$，直接换元给
$$
 X B^2S''+\left(\frac43-\frac{10}3X\right)B S'
                         +\frac{49X-41}{36}S=0.
$$
所以系数满足
$$
 (\nu+1)(\nu+\tfrac43)s_{\nu+1}
 -\left(2\nu^2+\tfrac83\nu+\tfrac{41}{36}\right)s_\nu
 +(\nu+\tfrac16)^2s_{\nu-1}=0 .
 \tag{P13}
$$
若 $s_k=s_{k-1}=0$，从 $\nu=k-1$ 向下使用 (P13)，便逐个得到
$s_{k-2}=\cdots=s_0=0$。所除 $(\nu+1/6)^2=(\nu+k)^2$ 对
$1\le\nu\le k-1$ 全为单位；但 $s_0=q(0)=A_1\ne0$，矛盾。因此 (P2) 确为一条非退化仿射条件。此处没有从两个有限数值猜测非零。

准确留下的问题是：原 Frobenius 剩余向量 $X^{2k}w(X)^p\bmod Bq$ 是否可能与 (P2) 的这一实际仿射直线按非零比例相交。完整 $X\mapsto X^p$、同一个 Hasse $q$、三个 CM 相位、$b=0$ 和无穷点都已保留。即使下一步排除此交，也仍需处理原 whole-MW 的 $I/pI$ 可达性和真实低位共同根，不能越过 R1273 的整关系。

## 来源

- [R1229](R1229-original-CM-Cartier-primitive-and-Frobenius-trace.md)：原曲线、$Q$、全部 Cartier 与实际线性化字典。
- [R1244](R1244-original-CM-Frobenius-kernel-and-Cartier-cokernel-source.md)：同一 $\mathcal W$、所有 SS/CM/无穷点、$\xi_A$ 及准确 Cartier 余核。
- [R1273](R1273-original-integral-Abel-jets-and-period-ideal-last-CM-column.md)：同一个完整接触核和 whole-MW 的整限制。
- [R1425](R1425-original-critical-period-independent-on-complete-contact-kernel.md)：ambient 接触核的原新增行非零，不预设其在 Cartier 像非零。
