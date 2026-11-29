# R1307：原非零 Hecke 块的双态 Cartier 方程与完整 period 理想残行

日期：2026-11-29。会话：Astra-serre-24b8836b-20261126；global_route。

**已证明的是同一实际模型的方程、归一与全部残行接口。** 本篇把原尖点 $a_1$ 泛函接到多项式最高系数，因而把 SS 插值看不见的 $A$ 项准确锁为 $-A$。在每个实际非零谱块上，得到保留单位谱参数的有限双态 Cartier 方程；原全部 CM 行则仍在 $I/pI$ 中读取。本文不证明最后一行非包含，不假设残 Hecke 半单，也不将一个可逆节点插值算子误称为整个谱方程可逆。

## 1. 原对象与三个不同的算子

固定
$$
p=12g-1=6n+5>37,\qquad m=3n+2,\qquad d=m-1,
$$
$$
B=b^3,\qquad r=1-b^3,\qquad A(b)=bQ(B),
\qquad
\mathscr D=r\partial_b^2-4b^2\partial_b-\frac94b.
\tag{1307.1}
$$
$Q$、$A$ 都是原首一多项式，$Q_n=1$、$\deg A=d$，
$\mathscr DA=0$。$A$ 的简单根集
$\Sigma\subset\mathbf F_{p^2}$ 包括原零节点，且每个 $r_s$ 为单位。
这些准确归一按 R1242 §1、R1255 §1 使用。

只把 R1223 的同一个
$$
\mathscr T_+=k[B]_{\le n},\qquad
\mathscr T_-=b^2k[B]_{\le n-1},
\qquad
\mathscr T=\mathscr T_+\oplus\mathscr T_-
\tag{1307.2}
$$
认作实际 new Lie 输入。原实际线性算子记为 $\mathsf Q$，以区别曲线多项式 $Q(B)$。它等于 $C\circ\sigma_{\rm coeff}$，不是半线性 Cartier $C$ 本身。

保留 R1268 的实际 $W$-格、Hecke order、同质正则生成元 $e$，
以及
$$
\mathcal R=\mathbb A_W^{\rm ev}/\operatorname{Ann}(q),\qquad
q=\mathsf Q,\qquad
\vartheta(rs)=\mathscr B(qre,qse).
\tag{1307.3}
$$
$\vartheta$ 是原完美关联型；以下写
$\overline{\mathcal R}=\mathcal R/p\mathcal R$。
原 even 元素 $q^2$ 在 $\mathcal R$ 中的像及其约化分别记为
$\mathfrak t_W,\mathfrak t$。这不是圆盘参数，也不是一个另选的特征值。

## 2. 原尖点首系数就是最高多项式系数乘实际单位

取 R1257 的同一标记 full-six 尖点，仍用 $q_6$，
$q=q_6^6$。先把三个不同的坐标运输写全。R918 §2
(918.11) 用 tame 坐标 $u_{\rm tame}$：
$
j=27648u_{\rm tame}^3(1-4u_{\rm tame}^3),
$
紧接该式的原句给唯一 cusp $u_{\rm tame}=\infty$、宽度六。
同节 (918.12) 后固定实际正 cubic 坐标
$a=\sqrt[3]4\,u_{\rm tame}$，因此
$
j=6912a^3(1-a^3).
$
R1028 §1 的同一 Frobenius 侧以 $b$ 为坐标，原另一侧为
$a=b^p$；其 (1028.3) 的 $E_b$ 直接有
$c_4=-144br$、$\Delta=-432r^2$，故仍为
$
j(E_b)=6912b^3(1-b^3).
$
所以在这个 Frobenius 侧自身的 tame 曲线上，原 cusp 正是
$b=\infty$。本处的 $q_6$ 是该侧经原标记运输的局部参数，
不是将另一侧参数以 $p$ 次幂拉回后取导数。

R918 §3 说明 full-six 的十二个 cusp 全部宽度六。
因原 graph cusp 也宽度六，到它的这个 full-six 分支的分歧指数
为 $6/6=1$。R1028 §2 的分歧表及其后说明又给：
$b=\infty$ 上有 $m$ 个不分歧 Igusa 点，$u$ 在每点的阶为
$-2$。因此在同一个选定 full-six/Igusa 分支，$t_\infty=1/b$
与实际 $q_6$ 均为 uniformizer，其比值的常数确为单位。
这些 cusp 和 Kummer 分歧结论在所有特征大于三成立，
不使用 R918 的特定 CM 因子所需的额外同余条件。

在同一个 canonical Igusa 分支写
$$
u=\xi_\infty b^2+O(b),\qquad
c_\infty=\left.\frac{t_\infty}{q_6}\right|_{q_6=0},
\qquad
\epsilon_\infty=\xi_\infty c_\infty\in k^\times.
\tag{1307.4}
$$
这些量由原标记确定，不另选一个单位。确实
$u^m=r^{n+1}A$ 的最高次数为 $2m$，最高系数为
$(-1)^{n+1}=1$，故 $\xi_\infty^m=1$；
$m$ 素于 $p$，这一 cusp 分支为 étale。
$t_\infty/q_6$ 的常数非零由相同的 cusp width 得到。

对
$$
T=P(B)+b^2R(B)\in\mathscr T,\qquad
p_n=[B^n]P,
$$
R1257 (1257.3)、(1257.7) 的实际微分为
$$
\beta_T=\frac{uT}{rA}\,db
=\mathcal F(T)(q_6)\frac{dq_6}{q_6},
\qquad \mathcal F(T)=12r^{n+1}T.
\tag{1307.5}
$$
在 $t_\infty=1/b$ 中逐因子展开：
$r=-b^3(1+O(b^{-3}))$、$A=b^{m-1}(1+O(b^{-1}))$、
$P(B)=p_nb^{m-2}+O(b^{m-5})$，
而负分量的次数至多 $m-3$。因 $db=-t_\infty^{-2}dt_\infty$，
两个负号抵消，准确得到
$$
\beta_T=\xi_\infty p_n\,dt_\infty+O(t_\infty)\,dt_\infty.
$$
因此原尖点泛函为
$$
\boxed{\quad
\overline\ell(T):=a_1(\mathcal F(T))
=\epsilon_\infty[B^n]P.
\quad}
\tag{1307.6}
$$
没有额外 $6$：它已包含在 R1257 的 $\mathcal F=12r^{n+1}T$ 和
$\Phi^{\rm cusp}=\Phi^{\rm geom}/6$ 中。若 $Q$ 未首一，上式还需除其最高系数；本篇使用原已固定的 $Q_n=1$。

## 3. 定义域明确的逆 Frobenius 插值

置
$$
\mathscr P=k[b]_{<d},\qquad
L_s(b)=\frac{A(b)}{(b-s)A'_s}.
$$
评价 $\mathscr P\simeq k^\Sigma$ 为同构。保持 R1242 (1242.12)–(1242.14) 的相位
$$
\mathfrak B_s=2r_s^{n+2}A'_s,\qquad
\mathfrak B_s^2\in\mathbf F_p^\times,\qquad
\mathfrak B_{s^p}^2=\mathfrak B_s^2,
$$
$$
\mu_s=\frac{2r_sA'_s}{\mathfrak B_s^2A'_{s^p}}.
\tag{1307.7}
$$
定义一个真正的 $k$-线性同构
$$
\boxed{\quad
\mathcal J:\mathscr P\longrightarrow\mathscr P,\qquad
(\mathcal J f)(b)=
\sum_{s\in\Sigma}
\mu_{s^p}^{-1}f(s^p)L_s(b).
\quad}
\tag{1307.8}
$$
即它在节点上是 $(M_\mu P_F)^{-1}=P_FM_\mu^{-1}$。
其逆的节点值为
$$
(\mathcal J^{-1}f)(s)=\mu_s f(s^p).
\tag{1307.9}
$$
$P_F$ 只置换实际根，外部 $k$ 系数、Hecke 系数或 $I/pI$ 系数不再取 $p$ 次幂。由于根在 $\mathbf F_{p^2}$，两次置换准确为一。这与原 $\mathsf Q=C\circ\sigma_{\rm coeff}$ 的约定相同。

R1242 给每个 $T\in\mathscr T$ 的实际等式
$$
(\mathsf QT)(s)=\mu_s\,\mathscr DT(s^p).
\tag{1307.10}
$$
从而 $\mathcal J(\mathsf QT)$ 是 $\mathscr DT$ 的唯一次数 $<d$ 插值代表。这里没有把 $\mathscr D$ 变成商环 $k[b]/(A)$ 上可任意更换代表的微分算子。

## 4. 把被节点商遗漏的最高项补回

对 $T=P(B)+b^2R(B)$，只有 $P$ 的最高项能在 $\mathscr DT$ 中产生 $b^d$。R1242 (1242.10) 给该系数为
$$
-[B^n]P\,(m-\tfrac12)^2=-[B^n]P,
$$
因为 $m=-1/2$ 于 $k$。所以完整多项式恒等式是
$$
\boxed{\quad
\mathscr DT
=\mathcal J(\mathsf QT)-[B^n]P\;A.
\quad}
\tag{1307.11}
$$
证明中两边在全部 $\Sigma$ 上相等，差的次数至多 $d$，
最高系数又已准确校准；$A$ 首一且次数为 $d$，故差正是所写一项。

特别 $\mathscr DT_A=A$ 与 $[B^n]T_A=-1$ 一致。只保 SS 值会把这一真实 $A$ 项完全抹掉。

## 5. 原 Hecke 关联型给规范双态源

取 $\mathcal R$ 的任一 $W$-基 $r_i$ 和其
$\vartheta$-对偶基 $r_i^\vee$，约化后保留同名。
令 $U_i\in\mathscr T_-$ 是 R1273 (1273.23) 中的同一个实际输入：
$$
v_{U_i}=q\bar r_i\bar e.
$$
定义
$$
\mathbb U=\epsilon_\infty\sum_i U_i\otimes\bar r_i^\vee
\in\mathscr T_-\otimes_k\overline{\mathcal R},
\qquad
\mathbb V=\mathsf Q\mathbb U
\in\mathscr T_+\otimes_k\overline{\mathcal R}.
\tag{1307.12}
$$
这是相同实际整基与原关联型的约化，不能以任意同权多项式基替换 $U_i$。对偶张量使定义与所选 $r_i$ 无关。

由真实自伴性及 $\ell(v)=\mathscr B(e,v)$，
$$
\overline\ell(\mathsf Q U_i)
=\mathscr B(\bar e,q^2\bar r_i\bar e)
=\mathscr B(q\bar e,q\bar r_i\bar e)
=\overline\vartheta(\bar r_i).
$$
关联型的完美性严格给
$$
\sum_i\overline\vartheta(\bar r_i)\bar r_i^\vee=1.
$$
例如对任意 $a$ 用 $\overline\vartheta(a\,\cdot)$ 评价两边，所得均为
$\overline\vartheta(a)$。因此没有维数因子：
$$
\boxed{\qquad [B^n]\mathbb V=1_{\overline{\mathcal R}}.\qquad}
\tag{1307.13}
$$

又因关联型满足 $\vartheta(cr,s)=\vartheta(r,cs)$，对偶张量给
$$
\mathsf Q^2\mathbb U=\mathfrak t\,\mathbb U.
\tag{1307.14}
$$
这在整个可能非约化的 $\overline{\mathcal R}$ 上成立，不先取特征向量。

把 (1307.11) 分别用于 $\mathbb U,\mathbb V$，便得到完整双态方程
$$
\boxed{\quad
\mathscr D\mathbb U=\mathcal J\mathbb V,\qquad
\mathscr D\mathbb V=\mathfrak t\,\mathcal J\mathbb U-A.
\quad}
\tag{1307.15}
$$
第一式中 $\mathscr D\mathbb U$ 的次数 $<d$，故可以合法施
$\mathcal J^{-1}$。消元的正确形式是
$$
\boxed{\quad
\mathscr D\!\left(\mathcal J^{-1}\mathscr D\mathbb U\right)
-\mathfrak t\,\mathcal J\mathbb U=-A,\qquad
[B^n]\!\left(\mathcal J^{-1}\mathscr D\mathbb U\right)=1.
\quad}
\tag{1307.16}
$$
$\mathcal J^{-1}$ **没有**作用于 $A$。$\deg A=d$，
$A$ 不属于其定义域 $\mathscr P$；若先模 $A$ 再施逆，
会把本篇准确求出的边界误删。

## 6. 实际单位谱块与非半单余域

对 $\mathfrak t_W$ 在自由 $W$-模 $\mathcal R$ 上的乘法矩阵取特征多项式。其模 $p$ 分成
$X^h\bar f_\times(X)$，其中 $\bar f_\times(0)\ne0$。
互素分解由 Hensel 引理提升；Bézout 多项式给实际
$\mathcal R$ 内的互补幂等元
$$
1=e_0+e_\times,\qquad
\mathcal R=\mathcal R_0\times\mathcal R_\times.
\tag{1307.17}
$$
在 $\mathcal R_\times$ 上 $\mathfrak t_W$ 为单位；
在 $\mathcal R_0$ 上它拓扑幂零。后者不称为特征零的 nilpotent 元素。
这也可由有限完备 $W$-代数中幂等元的唯一提升得到。

将 (1307.15)–(1307.16) 乘 $e_\times$，就得到全部实际非零余域谱块上的同源方程。它保留 $\overline{\mathcal R}_\times$ 的所有 nilpotent 系数，不假设该代数 étale 或半单。可以使用 $\mathfrak t^{-1}$，但不能由此断言
$\mathscr D\mathcal J^{-1}\mathscr D-\mathfrak t\mathcal J$
在整个多项式空间上可逆。

若再取一个剩余域商 $\chi$，令 $\tau=\chi(\mathfrak t)\ne0$，
则对应的规范状态满足
$$
\mathscr DU_\chi=\mathcal JV_\chi,\qquad
\mathscr DV_\chi=\tau\mathcal JU_\chi-A,\qquad
[B^n]V_\chi=1.
\tag{1307.18}
$$
这只是整个方程的一种特化，不能以这些逐域值替代原非约化块。

反之，在一个 $\mathfrak t=0$ 的剩余域特化，完整微分单射及
$\mathscr DT_A=A$ 给 $V_\chi=-T_A$。这说明此前 $\Phi_A$ 的实际末前驱分支准确属于零谱特化；非零 $\tau$ 时仍须保留
$\tau\mathcal JU_\chi$，不得把 $V_\chi$ 一律换成 CM 核向量。

## 7. 全部 CM 行准确在 I/pI 中

保留原完整点对数
$$
v=xe+qye,\qquad x_0=x\bmod\operatorname{Ann}(q),\qquad
I=(x_0,y)\subset\mathcal R
$$
以及 R1273 的同一个饱和 whole-MW 模。记
$$
\overline I=I/pI,\qquad
\xi=[x_0]\in\overline I,\quad
\eta=[y]\in\overline I.
\tag{1307.19}
$$
$\overline I$ 是 $\overline{\mathcal R}$-模。不能把 $\xi,\eta$
替成它们在 $\mathcal R/p\mathcal R$ 中的像；后一个箭头可能有核。

按 R1273 (1273.24)，原两组全部残行是
$$
\bar a_h=\epsilon_\infty^{-1}
\left.\partial_b^h\mathscr D\mathbb V\right|_{b=1},
\qquad
\bar b_h=\epsilon_\infty^{-1}
\left.\partial_b^h\mathscr D\mathbb U\right|_{b=1},
\qquad 0\le h<n.
\tag{1307.20}
$$
所以在真正的 $\overline I$ 中定义同一多项式
$$
\boxed{\quad
\mathcal Z(b)=
\mathfrak t\,\eta\,\mathcal J\mathbb U(b)
-\xi\,\mathcal J\mathbb V(b)-\eta A(b)
=\eta\,\mathscr D\mathbb V(b)-\xi\,\mathscr D\mathbb U(b).
\quad}
\tag{1307.21}
$$
这里的所有乘法都是 $\overline{\mathcal R}$ 在 $\overline I$ 上的原模作用；两个 deck 共享同一 $(\xi,\eta)$。逐行准确有
$$
\boxed{\quad
[\widehat z_h]=
\epsilon_\infty^{-1}
\left.\partial_b^h\mathcal Z(b)\right|_{b=1}
\quad\text{于 }I/pI,\qquad 0\le h<n.
\quad}
\tag{1307.22}
$$
证明只把 (1307.15) 代入
$[\widehat z_h]=\eta\bar a_h-\xi\bar b_h$。
R1273 (1273.21) 已证明：整个 ambient $\mathcal R^2$ 上同一残行的不同整提升，只改变 $pI$。因此 (1307.22) 没有隐藏的提升选择。

幂等元 (1307.17) 对 $I$ 也给实际直和
$I=e_0I\oplus e_\times I$。它不需要选择一个未付的 active idempotent。
若某个因子的原 period 理想为零，该因子的 $\mathcal Z$ 就为零；
不能据双态源存在而补出原点没有的 MW 消去行。

## 8. 仍然需要排除的确切关系

由于 $\epsilon_\infty$ 为同一个单位，R1273 的原最后列条件现在准确写成
$$
\boxed{\quad
\partial_b^{n-1}\mathcal Z(1)\notin
\sum_{h=0}^{n-2}k\,\partial_b^h\mathcal Z(1)
\quad\text{于 }I/pI.
\quad}
\tag{1307.23}
$$
一个可能的失败关系必须以同一组 $k$ 系数同时成立于所有实际余域因子；不能逐因子另选系数再拼成失败。

本篇给出了新的原输入：固定 cusp 的 $a_1$ 精确等于最高系数乘
$\epsilon_\infty$，这把 universal Cartier 状态的最高系数锁为一；
节点商遗漏的边界遂为完整多项式 $-A$；全部实际 CM 行则由
(1307.21) 在原 $I/pI$ 中共同读取。这里只使用原有限插值空间和原实际 Hecke order，不需要展开高次 $K_0$。

本文没有证明 (1307.23)，没有把一般最后列失败换成一条 CM 零谱链，也没有排除 inactive 因子或非零残谱。下一步是消费保留单位谱参数及边界的 (1307.15)–(1307.22)，而不是删除 $A$ 后重新猜一个 kernel。

## 来源与窄核验

- R918 (918.11) 及其 cusp 描述：原 graph 的 $b=\infty$ 尖点、宽度六；R1028 的 canonical Igusa 根与原曲线。
- R1257 (1257.3)、(1257.5)–(1257.7)、(1257.13)–(1257.18)：同一个 $\beta_T$、KS/full-six 归一和固定尖点的实际 $a_1$。
- R1242 §§1、3–5：原首一 $A$、$\mathscr D$ 的最高项与单射、SS 根集、$\mu_s$、线性根 Frobenius 和实际 new 限制。
- R1255 §§1–2：$Q_n=1$ 与 $[B^n]T_A=-1$ 的原标度。
- R1268 §§1–6：实际 $W$-格、真实自伴 Hecke、正则生成元、完美 $\vartheta$、$q^2$ 及完整 period 坐标。
- R1273 §§3–5、9：原 $\widehat z_h$、整个 ambient 残行的提升不变性、$I/pI$ 和同一局部量词。
- o2_gaussian_resume 窄核：从 $\beta_T$ 重算 cusp/top 系数，确认首一 $Q$ 后无额外因子；关联型对偶和等于一而非维数；$\mathcal J$ 不对外部系数施 Frobenius，完整 $-A$ 不得送入 $\mathcal J^{-1}$。

全文纸面推导，未执行数学程序，未重跑或扩展 $59,71,83$ 的既有探针。
