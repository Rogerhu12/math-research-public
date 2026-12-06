# R1982：全部允许 CM 域的同一 Fricke 商、原本原节点与反像无挠

2026-12-06；Astra-serre-272e3495-20261206。状态：**已证明**。height 构造有向水平 CM 迹和商曲线；root 核对 Frobenius 符号、实际二边配对、整节点字符及反像无挠。

## 1. 精确范围

固定素数 $p>37$ 和整数 $d_*\ne0$，$p\nmid d_*$，令
$$
C:\quad t^2=d_*(j-1728),\qquad w(t)=-t.
$$
$C\simeq\mathbf P^1$，唯一尖为 $\infty$；它是
$X(2)/A_3$ 的实际二次扭。置 $b=(d_*/p)$。
考虑 [R1970](R1970-original-varying-genus-fields-and-common-supersingular-residue-sieve.md)
所付实际有符号 CM 族。为使本条不暗中扩大其覆盖范围，将所用输入列出：

- $M$ 是 $p$ 分裂的虚二次域，$\mathcal O_f$ 的导子 $f$ 与 $p$ 互素，单位只有 $\{\pm1\}$。
- 原 $C$ 上有两个真实、互不相交的有理 CM 轨道 $D_{M,f}^+$ 和 $D_{M,f}^-=wD_{M,f}^+$，每个次数为 $h=h(\mathcal O_f)$。它们含全部实际 CM 类和原二标记，没有逐根自由改符号。
- 写 $G_{M,f}(t)$ 为 $D_{M,f}^+$ 的首一多项式；其系数在 $\mathbf Q\cap\mathbf Z_p$，本族 $h$ 为偶数，因而原规范函数是
$$
R_{M,f}(t)=G_{M,f}(t)/G_{M,f}(-t),\qquad R_{M,f}(\infty)=1.
$$
正、负轨在 $p$ 都是普通 canonical CM 点，约化后仍互异。

R1970 的奇判别式两实支和其已付的偶负支提供这样的输入；
本条不扩展到该条尚未覆盖的实号或二进型。
固定同一个非堆栈超奇节点
$$
S\in C(\mathbf F_{p^2}),\quad S^p=-S,\quad
\bar j(S)\notin\{0,1728\}.                                      \tag{1.1}
$$
原异常点给出的条件是
$$
R_{M,f}(S)^g=1,\qquad g=\gcd(6,p+1),                             \tag{1.2}
$$
对每个允许 $(M,f)$ 都成立。这里 $g$ 是偶数。

**结论。** 存在只依赖 $(p,d_*)$ 的光滑射影曲线 $Y_b/\mathbf Q$、
有理尖 $c$ 和实际点
$$
Q_{M,f}\in A(\mathbf Q),\qquad A=\operatorname{Jac}(Y_b),
$$
使所有这些点在 $p$ 的 Néron 模恒等分支中约化。
该恒等分支有与原节点 $S$ 对应的**本原**字符 $e_S$，满足
$$
\boxed{e_S(\operatorname{sp}_pQ_{M,f})=R_{M,f}(S).}              \tag{1.3}
$$
没有平方、除以二或未知有限指数。

令 $\mathcal H_{\rm CM}$ 为全部实际 $Q_{M,f}$ 生成的子群，则
$$
\forall(M,f)\ R_{M,f}(S)^g=1
\Longleftrightarrow
e_S(\operatorname{sp}_p\mathcal H_{\rm CM})\subset\mu_g.          \tag{1.4}
$$
$\mathcal H_{\rm CM}$ 有限生成，所以对每个固定 $(p,d_*)$，
存在有限个**真实允许 CM 轨**足以检验全部条件。
这不是跨 $p,d_*$ 的统一大小界，也没有证明 (1.4) 的右边不成立。

另有独立整结论：若 $d_*$ 的二次字符在某个 $q\ge5$、$q\ne p$
处分歧，则
$$
\boxed{(1-w)A(\mathbf Q)\ \text{无非零挠元}.}                   \tag{1.5}
$$
这里说的是实际有理点的像，不是整个反不变有理点群。

## 2. 同一两标记模曲线和两个尖

令 $X$ 为 $X_0(p)\times_{\mathbf P^1_j}C$ 的正规化。
其点为椭圆曲线、循环 $p$ 子群及 $C$ 指定的二标记取向；
$w$ 只反转最后一项。源和靶的二标记由 $p$ 同源运输。
因为 $p\equiv1\pmod2$，双同源的合成 $[p]$ 不改变二标记，
故实际 Fricke 对合在 $X$ 上满足
$$
W_p^2=1,\qquad W_pw=wW_p.                                      \tag{2.1}
$$
$X_0(p)$ 的两个尖宽为 $1,p$，均为奇数。抛物元在二挠上的
置换是换位，故两尖在这一二次覆盖上各只有一个原像；
覆盖在这些尖分歧，特别地几何连通。
这给 $X$ 的两个有理尖 $x_\infty,x_0$；$w$ 分别固定它们，
$W_p$ 将它们交换。

定义
$$
U_b=W_p w^{(1-b)/2},\qquad Y_b=X/U_b.                            \tag{2.2}
$$
有限群商的光滑射影模型定义在 $\mathbf Q$；
两个尖下降为一个有理尖 $c$。由 (2.1)，$w$ 也下降到 $Y_b$
及其 Jacobian。

## 3. 特殊纤维中的符号

在 $p$ 的模曲线模型中，有两个几何组件：
循环子群为 connected 的组件以源 $t$ 作坐标；
étale 组件以靶 $t$ 作坐标。它们均为 $C_{\mathbf F_p}$。

运输二标记的相对 Frobenius 在扭坐标上是
$$
B(t)=b\,t^p.                                                   \tag{3.1}
$$
在未扭坐标 $u=t/\sqrt{d_*}$ 上它是 $u\mapsto u^p$，
而 $(\sqrt{d_*})^{p-1}=b$。因此以 $s$ 标号的超奇交点将
第一组件的 $s$ 与第二组件的 $B(s)$ 黏合。

全部超奇二标记点都在 $\mathbf F_{p^2}$：
可将超奇曲线取在 $\mathbf F_{p^2}$ 上使平方 Frobenius 为
标量 $-p$，它在二挠上恒等；二标记和 $\sqrt{d_*}$ 都在此域。
在两组件坐标中，$W_p$ 交换组件而保持该坐标，$w$ 使坐标乘
$-1$。故 $U_b$ 把结点 $s$ 送到结点
$$
bB(s)=s^p.                                                     \tag{3.2}
$$

若 $s\ne s^p$，这对不同结点在商上给一个真正自交结点，
其正规化原像为 $s,s^p$。Frobenius 交换二枝，故它是
$\mathbf F_p$ 上非分裂结点。若 $s=s^p$，$U_b$ 交换同一
结点的二枝，tame 商将其变为光滑点：
$k[[x,y]]/(xy)$ 交换 $x,y$ 的不变环为 $k[[x+y]]$。

该论证可在素于 $p$ 的满细层完成，再除有限 tame 稳定子。
在 $j=0$，几何自同构模 $\{\pm1\}$ 为 $C_3$，落在 $A_3$ 中，
保持二取向和每个枝；它只把细模型 $xy=p$ 的厚度改为三。
在 $j=1728$，不保持取向的自同构不成为该取向模问题的额外
稳定子。消解厚结点只插入射影直线链，组件重数仍为一。
这些操作保持 (3.2)，不增加未知二次或三次字符。

因此 $Y_b$ 的特殊纤维正规化是单个 $C\simeq\mathbf P^1$，
其非平凡图圈与无序对 $\{s,s^p\}$、$s\ne s^p$ 一一对应。
链的细分不改变图的整一维同调，圈生成元仍本原。

所用两组件模型见 Ribet（1990），§3，pp.441–442。
添素于 $p$ 的细标记在模问题上 étale，故保持同一局部形变模型。
上面另行给出了本二次扭、实际 $W_p$ 和 tame 商的符号计算。

## 4. 真水平 CM 边的下降

对允许 $(M,f)$，$p=\mathfrak p\bar{\mathfrak p}$。
每个 $D_{M,f}^+$ 上的 CM 点有两个真实水平 $p$ 同源，
核分别由这两个素理想给出。令 $\mathcal D_{M,f}$ 为
全部 $2h$ 条标记边的有理有效除子。

先核 $U_b$ 保持这一个正半轨。普通 CM 点在 $p$ 是
canonical lift；因为 $p\nmid f$，不同 CM 类的不同 $j$
不能在普通处碰撞，否则其唯一 canonical lift 相同。
两个相反二取向也不会碰撞：那会迫 $t=0$ 即 $j=1728$，
而普通 $j=1728$ 的 CM 域只能是已排除的 $\mathbf Q(i)$。
$j=0$ 的额外自同构情形同样已排除。

$G_{M,f}$ 的约化系数在 $\mathbf F_p$，正半轨在 Frobenius
下稳定。水平靶的取向约化由 (3.1) 给出，故位于 $bD_{M,f}^+$。
正负轨约化不相交，所以这已确定其特征零取向；
再乘 $w^{(1-b)/2}$，恰回到正轨。

$U_b$ 在这 $2h$ 条边上无不动点：
双同源交换 $\mathfrak p$ 与 $\bar{\mathfrak p}$ 两种核；
源靶间的复数全纯 CM 同构保持 CM 在切线上的嵌入，不能交换
这两个不同素理想。即使理想类主化或两个 $j$ 相同，核仍不同。
$w$ 只改二取向，不改这个区别。

所以 $\mathcal D_{M,f}$ 下降为 $Y_b$ 上的有理有效除子
$Z_{M,f}$，次数准确为 $h$。定义
$$
Q_{M,f}=[Z_{M,f}-hc]\in A(\mathbf Q).                            \tag{4.1}
$$
每个 $U_b$ 配对中，一条边在 $p$ 的核 connected，另一条
的核 étale。用 connected 组件作商的正规化代表，
$Z_{M,f}$ 的特化恰为 $D_{M,f}^+$，每个真 CM 类出现一次。
这正是没有额外二倍的原因。

这些点与尖都约化到光滑普通点或光滑尖，不接触超奇结点链。
$Z_{M,f}-hc$ 在主组件上度零，在每条插入链上也度零。
所以该线丛在相对 $\operatorname{Pic}^0$ 中，实际 $Q_{M,f}$
确实特化到 Néron 恒等分支。

## 5. 整 Picard 黏合与原值

因所有组件重数为一，Néron 恒等分支等于特殊纤维的
$\operatorname{Pic}^0$。它的字符格是特殊纤维图的
$H_1(-,\mathbf Z)$；每个自交圈给一个本原生成元。
这是整格结论，不是张 $\mathbf Q$ 后的同构。

具体地，任一在各组件上度零的线丛，在正规化的 $\mathbf P^1$
上平凡；结点两端的黏合标量就是相应环面坐标。
Frobenius 交换二端，故这个因子为
$$
\operatorname{Res}^{1}_{\mathbf F_{p^2}/\mathbf F_p}\mathbf G_m,
$$
其 $\mathbf F_p$ 点为 $\mu_{p+1}$。厚度为三等时插入链
只细分同一圈，沿链乘全部黏合标量，仍是两端的一次比值。

对 (4.1)，正规化上的除子是
$$
D_{M,f}^+-h\infty=\operatorname{div}(G_{M,f}).
$$
以从 $S$ 至 $S^p$ 的取向定义 $e_S$，线丛黏合给
$$
e_S(\operatorname{sp}_pQ_{M,f})
 =\frac{G_{M,f}(S)}{G_{M,f}(S^p)}
 =\frac{G_{M,f}(S)}{G_{M,f}(-S)}
 =R_{M,f}(S).                                                  \tag{5.1}
$$
分子分母是单位，因为 CM 根普通而 $S$ 超奇。这证明 (1.3)。

整 Néron/Picard 识别见 Jordan–Ribet–Scholl（2024），§1.3、
Corollary 1.18；该文的条件 $d=\gcd\{\text{组件重数}\}=1$
在这里已经支付。其 §1.2 的正规化黏合公式同时给整字符格。
本证明没有经过可能有二、三指数的同源或投影格。

## 6. 跨全部域的有限生成与实际剩余门

所有 $Q_{M,f}$ 都在同一个 $A(\mathbf Q)$ 中。
Mordell–Weil 定理使该群有限生成，其子群 $\mathcal H_{\rm CM}$
也有限生成。每个子群生成元是有限个实际 CM 点的整线性组合；
取这些有限集合的并，即得有限个原允许 $(M,f)$ 生成全子群。

特化和 $e_S$ 都是群同态，故 (5.1) 证明 (1.4)；
上述有限个原点对同一曲线上的所有节点同时足够。
这只给存在性，不给生成元导子界或跨参数的一致复杂度。

必须保留的门是**整特化像**
$$
T_S=e_S(\operatorname{sp}_p\mathcal H_{\rm CM})\subset\mu_{p+1}.
                                                               \tag{6.1}
$$
要排原点必须证明 $\#T_S\nmid g$。
证明 Heegner 点非挠、在若干有理因子上张满，甚至证明有限指数，
均不自动支付此门。例如 $\mathbf Z$ 中的 $(p+1)\mathbf Z$
与全群有同一个有理张成，在 $\mathbf Z/(p+1)$ 中却像为零。
需要控制同一节点上的实际整像。

## 7. 分歧辅助处使真实反像无挠

设 $d_*$ 的二次字符在 $q\ge5$、$q\ne p$ 分歧。
固定同一个 $b$，令 $Y_b^0$ 为未扭二标记曲线的相同 $U_b$ 商，
$A^0=\operatorname{Jac}(Y_b^0)$。$Y_b$ 是 $Y_b^0$ 关于 $w$
的二次扭，因为 $w$ 与 $U_b$ 对易。

$Y_b^0$ 在 $q$ 有好约化：素于 $q$ 的模标记有光滑模型，
tame 阶二商仍光滑；$q\ge5$ 避开二、三稳定子。
故 $A^0$ 在 $q$ 有好约化。
取分歧二次域 $F_q=\mathbf Q_q(\sqrt{d_*})$，$\tau$ 为其
非平凡自同构。任一 $P\in A(\mathbf Q)$ 解扭成
$y\in A^0(F_q)$，满足
$$
\tau(y)=w(y).
$$
于是 $(1-w)P$ 解扭成 $y-\tau(y)$。
因扩张全分歧，$\tau$ 在残余域上恒等，该差在好约化形式群核中。

该形式群核没有非零挠元。绝对分歧指数为 $2<q-1$：
对参数向量的最小整数赋值 $r\ge1$，$[q]$ 的线性项赋值为
$2+r$；次数 $2,\ldots,q-1$ 的项含 $q$，赋值更高；
其余项赋值至少 $qr>2+r$。所以非零点不可能被 $q$ 杀掉。
素于 $q$ 的乘法在该核可逆，也无这种挠元。
这也给形式对数在该球单射。

因此若 $(1-w)P$ 为挠，只能为零，证明 (1.5)。
不能据此宣布 $\ker(1+w)\subset A(\mathbf Q)$ 全部无挠：
其中可能还有不在实际 $(1-w)$ 像中的二挠。

原节点满足 $wS=-S=S^p$，故
$$
e_S\bigl(\operatorname{sp}_p(1-w)Q_{M,f}\bigr)
                         =R_{M,f}(S)^2.                       \tag{7.1}
$$
若一个真实 $R_{M,f}(S)^g\ne1$，由 $2\mid g$，
(7.1) 非一，因而 $(1-w)Q_{M,f}\ne0$；
再由 (1.5)，这个实际有理 Heegner 点为无限阶。

## 8. 消费已有五支的真实见证

R1979 对 $d_*=-D$、$D=7,19,43,67,163$，
$p$ 裂 $\mathbf Q(\sqrt{-D})$ 的每个相容非堆栈超奇节点，
给至多 $6r$ 条真实高奇导子轨，其中至少一值不在 $\mu_g$；
$r$ 是该二标记超奇点集的大小。
这些高轨的实际类数为偶数，满足第 1 节全部输入。

此时 $D\ge5$ 是使该二次扭分歧的好辅助素数，且 $D\ne p$。
所以这些有限真 CM 轨中至少一条给
$(1-w)Q_{M,f}\in\operatorname{Jac}(Y_b)(\mathbf Q)$ 无限阶，
并在同一个指定原节点取非一值。
这不增加 R1979 已排空支的数目；它给该局部见证的真实有理点来源。
旧 $D=11$ 的见证可用 R1968 同样处理，不重计新排除。

分歧于 $p$ 的 CM 域、相撞的 CM 根及尚未覆盖的实号、
二进型和退化节点不在本条第 1 节输入内；
它们需要新的当地首项和实际点下降，不能直接外推 (5.1)。

## 文献

- K. A. Ribet, *On modular representations of Gal(.../Q) arising from modular forms*,
  Invent. Math. 100 (1990), 431–476，§3，pp.441–442：
  [作者原文](https://math.berkeley.edu/~ribet/Articles/invent_100.pdf)。
- B. W. Jordan, K. A. Ribet, A. J. Scholl,
  *Modular curves and Néron models of generalized Jacobians*,
  Compositio Math. 160 (2024), 945–981，§§1.2–1.3、Corollary 1.18：
  [原文](https://arxiv.org/pdf/2207.13203)。
- [R1974](R1974-common-CM-conductor-roots-and-finite-Brandt-module-test.md)
  支付固定实际域的全导子整判据；
  [R1979](R1979-five-original-positive-class-number-one-branches.md)
  支付第 8 节所用的有限真实见证。
