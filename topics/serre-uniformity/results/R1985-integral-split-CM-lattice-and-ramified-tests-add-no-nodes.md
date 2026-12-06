# R1985：全部原分裂CM类包含分歧CM类的整格与原节点筛不增

**状态：已证明。** 2026-12-06，Astra-serre-272e3495-20261206。

本条固定 R1982/R1984 的**同一个**原 $p,d_*,Y_b$ 和本原节点。结论是全部分裂 CM 输入已包含 R1984 分歧 CM 输入的原必要条件；不证明任何原节点的像非小，更不证明 Serre 一致性。全证明保留实际 CM 类的整数系数，特别没有在有理张满后丢弃有限指数，也没有向已反对称的周期再施一次 $1-w$。

## 1. 对象与结论

固定 $p>37$、$p\nmid d$，$d<0$ 为原 $L_E$ 的基本判别式，$\epsilon=\operatorname{sgn}(J-1728)$、$d_*=\epsilon d$。只取 R1970/R1984 已付的三型：

| 原实型 | 二进条件 | 允许导子 $f$ |
|---|---|---|
| $\epsilon=+1$ | $d$ 奇 | $f$ 奇，$\operatorname{lcm}(5,r)\mid f$ |
| $\epsilon=-1$ | $d$ 奇 | $v_2(f)=1$，$\operatorname{lcm}(5,r)\mid f$ |
| $\epsilon=-1$ | $v_2(d)=3$ | $f$ 奇，$\operatorname{lcm}(5,13,r)\mid f$ |

这里 $v>1$ 为正奇基本判别式，$r=(|d|,v)$，$M=\mathbf Q(\sqrt D)$、$D=dv/r^2$，且 $p\nmid f$。$p$ 裂型还要求 $(D/p)=1$；分歧型要求 $p\mid v$。原 $d_*$ 是平方类代表，$\chi_{d_*}$ 总指 $\mathbf Q(\sqrt{d_*})$ 的二次字符。

设
$$
X=\operatorname{Norm}\bigl(X_0(p)\times_{X(1)}
 \{t^2=d_*(j-1728)\}\bigr),\quad
b=(d_*/p),\quad
Y_b=X/\langle U_b\rangle,\quad
U_b=W_pw^{(1-b)/2},\quad A=\operatorname{Jac}(Y_b).
$$
$w:t\mapsto-t$，$c$ 是 $Y_b$ 的唯一有理尖点。

对每个允许的 $p$ 裂 $M,f$，R1982 给实际有理除子类
$$
Q_{M,f}=[Z_{M,f}-h_f c]\in A(\mathbf Q),
$$
$Z_{M,f}$ 是两条真水平 $p$ 边在 $U_b$ 商上每对一次的像。定义实际有限生成群
$$
H_{\rm sp}=\langle(1-w)Q_{M,f}:\text{全部上述分裂输入}\rangle
 \subset (1-w)A(\mathbf Q).
$$
有限生成来自 Mordell–Weil；不任意更换为其饱和群。

固定一条允许分歧输入 $M_0,f_0$，记 $\Delta_0=D_0f_0^2$。它满足 $v_p(\Delta_0)=1$。R1984 的
$$
Q_{\rm ram}=[\operatorname{push}_{Y_b}D_{\rm ram}-h_{f_0}c]
$$
使用全部 $h_{f_0}$ 条唯一水平分歧边；此类等于 $2P$，但本条先不除二。置
$$
P_0=(1-w)Q_{\rm ram}.
$$

**定理。**

1. 在 $A(\mathbf Q)/A(\mathbf Q)_{\rm tors}$ 的实际自由格中，
   $$
   \overline P_0\in\overline H_{\rm sp}\otimes\mathbf Z[1/p].
   \tag{1.1}
   $$
   特别，对每个 $\ell\ne p$，其在全部真实分裂类的自由格坐标均 $\ell$ 整；包括 $\ell\mid2df_0$。
2. 实际群 $(1-w)A(\mathbf Q)$ 的挠子全被 $3$ 杀。若 $d_*$ 在一个 $q\ge5$ 分歧，或 $d=-8$，这个实际群无挠。因此存在 $k\ge0$、$h\in H_{\rm sp}$ 及 $3T=0$，使
   $$
   p^kP_0=h+T. \tag{1.2}
   $$
3. 固定原非堆栈非实超奇节点 $S$，令
   $$
   U_{\rm sp,S}=\langle R_{M,f}(S)\rangle\subset\mu_{p+1},\qquad
   g=(6,p+1),\quad g_0=(6,(p+1)/2).
   $$
   若全部分裂输入在此**同一原节点**满足 $R_{M,f}(S)^g=1$，则每条允许分歧输入的 R1984 角比 $z_{\rm ram}(S)$ 自动满足
   $$
   z_{\rm ram}(S)^{g_0}=1. \tag{1.3}
   $$
   这覆盖碰撞首项，不限于无碰撞的直接取值。

这里没有声称两族实际节点子群的二部相等；反类读的是平方。也未给 (1.1) 中指数 $k$ 的统一界。

## 2. 保留真实二挠号的有限局部权

取一个素数 $q_0\nmid2pdf_0$，使
$$
(D_0/q_0)\ne(d/q_0).
\tag{2.1}
$$
两二次域在 $p$ 的分歧不同，故不同，Dirichlet 定理给此选择。令
$$
T=\{q:q\mid2df_0\}\cup\{q_0\}.
$$
这一步使稍后选出的 CM 域不等于 $L_E$，即其真实属域 $v'>1$，不会把不允许的 $v'=1$ 混入生成群。

用迹零二次空间
$$
V=\{\lambda\in M_2(\mathbf Q):\operatorname{tr}\lambda=0\},
\qquad Q(\lambda)=p\det\lambda,
$$
及格
$$
L=\left\{\begin{pmatrix}b&-a/p\\c&-b\end{pmatrix}:a,b,c\in\mathbf Z\right\},
\quad
L'=\left\{\begin{pmatrix}b/(2p)&-a/p\\c&-b/(2p)\end{pmatrix}:a,b,c\in\mathbf Z\right\}.
$$
双线性型为 $-p\operatorname{tr}(\lambda\mu)$。于是 $L'/L=\mathbf Z/(2p)$，指标 $b$，二次型 $-b^2/(4p)$。若
$$
B=2p\lambda=\begin{pmatrix}b&-2a\\2pc&-b\end{pmatrix},
$$
则
$$
B^2=\Delta I,\quad \Delta=b^2-4pac,\quad Q(\lambda)=-\Delta/(4p).
\tag{2.2}
$$
本原性总指二元型 $[pc,-b,a]$ 的本原性；二处不能错误地要求 $B$ 的矩阵元本原。

选目标 $\mathcal O_{f_0}$ 的真实本原 CM 矩阵 $B_0$，其唯一分歧 $p$ 线是标准水平线。对 $q\in T$ 定义
$$
\kappa_q(h)=\chi_{d_*,q}(\det h)\,
 \operatorname{sgn}(\bar h)^{[q=2]},\qquad h\in GL_2(\mathbf Z_q).
\tag{2.3}
$$
目标整中央化子 $\mathcal O_{f_0,q}^{\times}$ 在 $\kappa_q$ 中为一：

- 奇 $q\mid d$ 若在 $M_0$ 分歧，单位范数模 $q$ 为平方；若不分歧，则 $q\mid r_0\mid f_0$，整序单位的范数模 $q$ 仍为标量平方。
- 其余奇 $q$ 上 $\chi_{d_*,q}$ 在单位为一。
- 第一型二处 $\chi_{d_*}$ 非分歧，真 CM 单位模二在平凡群或 $C_3$，号为一。
- 第二型在基 $(1,2\omega)$ 下，整序单位的模二号恰为 $\chi_{-4}$ 作用于其范数；$\chi_{d_*}$ 在单位也是 $\chi_{-4}$。
- 第三型在基 $(1,\sqrt{2u})$ 下有同一号公式，且 $\chi_{d_*}=\chi_{-4}\chi_{M_0}$ 乘非分歧字符；$\chi_{M_0}$ 杀范数。

因而可在模 $q^{a_q}$ 的整个 $GL_2(\mathbf Z_q)$ 共轭邻域定义
$$
\varphi_q(hB_0h^{-1}+q^{a_q}C)=\kappa_q(h),
\tag{2.4}
$$
邻域外为零，取 $a_q$ 充分大。以下给出良定义的整理由，而不依赖形式的轨分离：在目标整序的积分基 $(1,\omega)$ 中，乘 $\omega$ 的矩阵 $C_0$ 是循环矩阵，$B_0=2C_0-\delta I$。若 $h$ 模 $q^{a_q}$ 中央化 $B_0$，则它模 $q^{a_q-v_q(2)}$ 中央化 $C_0$。由其第一列定义的真整序乘法矩阵与 $h$ 的第二列之差被同一幂整除。足够深时该乘法矩阵是单位，而二次字符和模二号在此同余邻域相同，故 $\kappa_q(h)=1$。取深度另大于 $v_q(\Delta_0)+3$，便同时固定局部二次域、导子指数及二元型本原性。

在 $T$ 外、$p$ 外取标准 $L'$ 指示函数；固定 $p$ 分量为 $r=b\bmod p$。这些函数可同时实现为某个 $L_\nu=\nu L$ 的有限判别模上的 Schwartz 函数，其中 $p\nmid\nu$，$\nu$ 的素因子在 $T$ 内。其判别核包含于 $\Gamma_0(p)$，二处足够深后也包含于模二号为正的子群。只加有限细层，不改变目标实际 $Y_b$。

对任何被选中系数，除去二元型的内容 $e$ 后得到真实整序 $\mathcal O_{f'}\subset M'$。局部本原性迫 $(e,\prod_{q\in T}q)=1$，上面的邻域保持 $f'$ 在 $2d5$（第三型另含13）处的准确条件。故
$$
M'=\mathbf Q(\sqrt{dv'/r'^2}),\quad v'>1,
$$
其中 $v'$ 为正奇基本判别式，$f'$ 仍满足第1节相应整除及二进条件。式 (2.1) 排除 $M'=L_E$。当 $r\ne0$，式 (2.2) 又迫 $p\nmid D'f'$ 且 $p$ 裂 $M'$。因此这些系数只由原允许分裂输入组成，未添入别的局部型。

## 3. 局部权与原正负标记的精确匹配

每个 proper ideal class 均可选与 $Tp$ 互素的真代表。把 $\mathcal O_{f'}$ 的基输到 $\mathfrak a^{-1}$，局部变基的行列式为 $N\mathfrak a$ 或其倒数；在二次字符中二者相同。因此 (2.3) 的乘积恰为
$$
\operatorname{sgn}_2(\mathfrak a)\chi_{d_*}(N\mathfrak a).
\tag{3.1}
$$
这正是 R1970 的真实二挠标记号经 $\sqrt{d_*}$ 扭转后的号。它把完整类群轨标成真实 $\beta_i$ 与 $-\beta_i$ 两轨，权相反；每个整序及内容只余一个总常号 $\xi=\pm1$，没有依赖理想类的额外标量。共轭邻域由全部 $GL_2(\mathbf Z_q)$ 取满，故完整 proper ideal class 轨不被截断。

须分开两个不同的二重性：

1. $w$ 交换同一 CM 曲线的 $\beta_i$ 与 $-\beta_i$ 标记；
2. $\lambda$ 与 $-\lambda$ 是同一带标记点上自同态的两个方向。

第二项在整个 away-$p$ 权中同号。整序共轭的行列式为 $-1$；有限二次字符在 $-1$ 的积为 $\operatorname{sgn}(d_*)$。第一型的模二共轭为换位，另两型为恒等，因此总乘积都是 $+1$。在 $SL_2^+(\mathbf R)$ 中两方向不能共轭：共轭一个复结构为其负需要负行列式。所以 Bruinier–Li (3.7) 的两个方向分别出现，而非一个稳定子内的重数。

直接坐标也固定 $p$ 槽的约定：对 $E_z=\mathbf C/(\mathbf Zz+\mathbf Z)$，标准水平线是 $\langle1/p\rangle$。方程为 $pcz^2-bz+a=0$，对应 $\sqrt\Delta$ 的 Lie 值为 $2pcz-b$，在列基 $(z,1)$ 的矩阵是 $B^t$，故在线上的特征值是 $-b$。改用双空间即统一把 $r$ 改为 $-r$，不改变下述计数。

先把深层的 Heegner 周期忘到真实 $\Gamma=\Gamma_0(p)\cap\operatorname{sgn}_2^{-1}(1)$ 曲线，并除共同覆盖指数。真 CM 整序含 $5$ 的导子，单位只有 $\{\pm1\}$，故在射影群中稳定子为一；每条 $\Gamma$ 轨的深层轨数恰等于该覆盖指数。以下除法在逐轨计数时精确消掉，不留下潜在的 $\ell$ 分母。

- **$r\ne0$。** 每个 $\pm\beta_i$ 标记有两条不同真水平 $p$ 线；固定一条线后，$\lambda,-\lambda$ 中恰一个属于指定 $r$。因而 (3.7) 的周期是
  $$
  \frac{\xi}{2}\sum_{i=1}^{h_{f'}}
  \sum_{L=\mathfrak p,\bar{\mathfrak p}}
  ([x^+_{i,L}]-[x^-_{i,L}]).
  \tag{3.2}
  $$
  $U_b$ 在正轨和负轨内分别自由配对。每对的两项推到同一点，所以 (3.2) 在 $Y_b$ 上**恰为**
  $$
  \xi(1-w)Q_{M',f'}.
  \tag{3.3}
  $$
  同一系数的不同整序/内容只是这些真实整数类的有限整数和。
- **目标 $r=0,\Delta=\Delta_0$。** 每个标记只有一条真幂零核线；两个方向都在 $r=0$，二份 $1/2$ 合成一。所得下推类恰为
  $$
  \xi(1-w)Q_{\rm ram}=\xi P_0.
  \tag{3.4}
  $$
  $v_p(\Delta_0)=1$，而全部 $q\mid2f_0$ 已筛成本原，故目标系数没有其它内容或其它整序混入。

模二换位可选在 $p$ 层为恒等，行列式为一。它将每个 $r$ 的局部权乘 $-1$，因此所有这些周期已经反对称、总次数为零；尖点次数修正也为零。**此处不再施 $1-w$。** 再施一次会把 (3.3)–(3.4) 错增一个二因子。


## 4. 真生成级数与先行的有理包含

Bruinier–Li 的一般格版本 (3.7)、(3.8) 与 Corollary 4.5 给
$$
\sum_{n>0}[Z(n)]q^n\in
 S_{3/2}(\omega_{L_\nu}^{\vee})
 \otimes J(X_{\Gamma_{L_\nu}})(\mathbf C)_{\mathbf C},
\tag{4.1}
$$
其中下标 $\mathbf C$ 是对**群**张量 $\mathbf C$，不是只看复解析切空间。对 (4.1) 用第2节固定的全部 away-$p$ 权，再作第3节准确的忘层、扭同构和 $U_b$ 下推，得到 $p$ 分量
$$
\mathcal F_r(\tau),\qquad r\in\mathbf F_p,
\tag{4.2}
$$
取值于 $A(\mathbf C)\otimes_{\mathbf Z}\mathbf C$。每个 $r\ne0$ 的全部 Fourier 系数在真实 $H_{\rm sp}$ 中，目标 $r=0$、$n_0=-\Delta_0/(4p)$ 的系数为 $\xi P_0$。

有限判别模在 $p$ 的因子是一维非退化二次模 $\mathbf F_p$。由中国剩余定理可取 $\gamma\in SL_2(\mathbf Z)$，使它在所有 away-$p$ Weil 因子及模8上为恒等，而在 $p$ 因子为 Fourier 元素。选一个元覆盖提升后，
$$
\mathcal F_r|_{3/2}\gamma
 =\sum_{u\in\mathbf F_p}c_{r,u}\mathcal F_u,\qquad
 c_{r,u}=\frac{\zeta}{\sqrt p}\,e_p(a r u),
\tag{4.3}
$$
其中 $a\in\mathbf F_p^\times$，$\zeta$ 为单位根。可能取复共轭 Weil 表示只改变 $a,\zeta$；关键是全部 $c_{r,u}\ne0$，且都是每个 $\ell\ne p$ 的代数整数单位。

令 $\Theta$ 为任一杀掉 $H_{\rm sp}\otimes\mathbf C$ 的复线性泛函，作用于上述取值空间。记 $F_r=\Theta(\mathcal F_r)$。所有 $r\ne0$ 都恒为零。固定任意一个 $r\ne0$，式 (4.3) 便给
$$
0=c_{r,0}F_0,
$$
所以 $F_0=0$。对所有这种泛函成立，故 $P_0$ 属于 $H_{\rm sp}$ 的复线性张成。由于目标和生成元都是同一个 $A(\mathbf Q)$ 的真实点，且自由群张量扩标量忠实平坦，
$$
\overline P_0\in\overline H_{\rm sp}\otimes\mathbf Q.
\tag{4.4}
$$
这一步还没有整结论。

## 5. 在同一特殊纤维分量上传递整q展开

下面的整性引理也用于坏层素数；不能只把良约化的 q 展开原理搬过来。

**引理。** 固定一个全辛细层 $N$，一个素数 $\ell$，以及 $\gamma\in SL_2(\mathbf Z)$，满足在 $N$ 的 $\ell$ 部上为恒等。若某个全层整数权 holomorphic modular form 在无穷尖点的完整 q 展开 $\ell$ 整，则其在 $\gamma\infty$ 的完整 q 展开也 $\ell$ 整。当 $\ell\nmid N$ 时不需要前述恒等限制。

**证明。** 在包含所需单位根的数域上取一处 $\ell$ 进完备化。考虑固定 Weil pairing 的正规紧化模曲线。若 $\ell\nmid N$，其几何特殊纤维光滑连通，故不可约；两尖在同一不可约分量。

若 $N=\ell^aN'$、$(\ell,N')=1$，加已有的足够细的 $N'$ 层（本应用 $p>37$，可直接含全 $p$ 层）。Katz–Mazur Theorem 13.7.6(1)–(3) 描述特殊纤维：分量由
$$
(\mathbf Z/\ell^a)^\times\backslash
 \operatorname{Hom}_{\rm surj}
 ((\mathbf Z/\ell^a)^2,\mathbf Z/\ell^a)
\tag{5.1}
$$
的核方向标记，每个是光滑、几何不可约的 Igusa 紧化；分量只在超奇点相交，尖点各在唯一分量上。$\gamma$ 在 $\ell^a$ 部为恒等，故两尖有同一核方向。其 away-$\ell$ 作用保持已固定的 Weil pairing 所在连通分支，所以两尖在同一几何不可约分量 $C$ 上。

把形式视为 Hodge 线丛幂的有理截面。它无水平极点。一个尖点的整 q 展开表示其沿 $C$ 的竖直赋值非负。两尖所在分量相同，因而另一尖处也没有竖直极点；其邻域没有别的特殊纤维分量。正规性及 Hodge 丛在 Tate 尖点邻域的整平凡化于是给另一尖完整 q 展开整。标量 $\gamma$ 行列式为一，改变的是水平标记，未乘一个 $\ell$ 因子。这个证明只比较同一竖直赋值，基域的分歧指数不造成损失。证毕。

本应用需要半整数权。取标准
$$
\vartheta(\tau)=\sum_{n\in\mathbf Z}q^{n^2}=1+2q+\cdots.
$$
把 $F_r$ 乘 $\vartheta$ 后为整数权形式；把全层加深到8的倍数。式 (4.3) 的 $\gamma$ 可同时取模8恒等，故 $\vartheta|_{1/2}\gamma$ 是 $\vartheta$ 乘单位根，在两尖都有整的单位常项。对乘积应用引理，再在形式幂级数环除去这个单位，即得到半整数权形式的同一整性结论，**也包括 $\ell=2$**。

这里标量形式的代数性不要求其它 $r=0$ Heegner 系数同属某个固定数域。若一个固定层复模形式的全 q 系数都是代数数，选有限个足以决定该形式的 Fourier 坐标，并在全层模形式的数域基中解线性方程，便得该形式定义于数域；本应用 $r\ne0$ 的全系数是整数，故通常的 q 展开下降给固定全层的数域模型。所需整性完全在此标量形式上进行。

## 6. 用真实自由基求每个目标坐标

取 $\overline H_{\rm sp}$ 的一个**实际 $\mathbf Z$ 基** $h_1,\ldots,h_t$，而非取其饱和格的基。根据 (4.4) 写
$$
\overline P_0=\sum_{j=1}^t a_jh_j,\qquad a_j\in\mathbf Q.
\tag{6.1}
$$
对每个 $j$，其坐标泛函 $\theta_j(h_i)=\delta_{ij}$ 先定义于 $\overline H_{\rm sp}\otimes\mathbf Q$，再扩张为 $A(\mathbf C)\otimes\mathbf C$ 的复线性泛函。这只用于形成标量模形式，不宣称任何未证的 MW 整延拓。记 $F_r=\theta_j(\mathcal F_r)$。

所有 $r\ne0$ 的每个 q 系数属于 $\mathbf Z$，这是 (3.3) 的真实逐轨整数结论。固定任意 $\ell\ne p$。取 (4.3) 的 $\gamma$ 在 $\ell$ 部也为恒等（它原来就在所有 away-$p$ Weil 水平上为恒等，可进一步加深）。由第5节，
$$
F_r|_{3/2}\gamma
$$
在无穷尖点的系数亦 $\ell$ 整。选一个 $r\ne0$，反解 (4.3)：
$$
F_0=
 c_{r,0}^{-1}
 \left(F_r|_{3/2}\gamma-
       \sum_{u\ne0}c_{r,u}F_u\right).
\tag{6.2}
$$
右边各项 $\ell$ 整，$c_{r,0}$ 为 $\ell$ 单位，故 $F_0$ 的目标系数 $\xi a_j$ 为 $\ell$ 整。因为 $a_j$ 是有理数，
$$
a_j\in\mathbf Z_\ell\quad\text{对全部 }\ell\ne p.
$$
因此 $a_j\in\mathbf Z[1/p]$，得到 (1.1)。

注意此处未要求其它 $r=0$ 系数在某个整 MW 格中，也没有先对其作分母清除；它们由同一个等式 (6.2) 被控制。覆盖指数、Bruinier–Li 的 $1/2$ 和半整数权在真正使用整数性的 $r\ne0$ 系数及目标项上已经逐项付清。


## 7. 从自由格回到实际群：逐处付清挠性

令 $A^0$ 为把二次扭 $d_*$ 撤回后的同一商 Jacobian；$w$ 是扭转的实际对合。对一个 $d_*$ 分歧的素数 $q\ne p$，在解扭二次域中写原点为 $x$，则
$$
\tau x=wx,\qquad (1-w)x=x-\tau x.
\tag{7.1}
$$
以下始终处理实际 $(1-w)A(\mathbf Q)$，不把它偷换为包含额外二挠的整个负特征核。

### 7.1 奇分歧素数

$q$ 奇时，$A^0$ 在 $q$ 有好约化：它是 prime-to-$q$ 的全细 $2p$ 模曲线 Jacobian 的有理因子；取任一不同于 $q$ 的 Tate 模，用好约化准则即可，不要求粗商次数与 $q$ 互素。分歧二次域的剩余域不变，所以 (7.1) 位于好约化形式核，参数的绝对 $q$ 进深度至少 $1/2$。

若 $q\ge5$，$1/2>1/(q-1)$，形式对数在此单射，故实际像无挠，这也是 R1982 的结论。

若 $q=3$，形式核的挠性只能是三幂。任一整形式群的 $[3]$ 在模三下微分为零，因此总次数小于三的非线性项系数被三整除。参数深度至少 $1/2$ 便给
$$
v_3([3]t)\ge\min(1+1/2,\,3/2)=3/2.
\tag{7.2}
$$
这个深度已严格超过形式对数的单射阈值 $1/2$。若原点为挠点，则 $[3]$ 倍既为挠又处于单射区，必为零。因此该实际像的挠子被 $3$ 杀，不能留下未控制的 $9$ 或更高三幂挠。

### 7.2 唯一纯二基本判别式 $d=-8$

三种覆盖型中，唯一没有奇素因子的 $d$ 是 $-8$。先证明 $A^0$ 在一个分歧指数为三的扩张上有好约化。

未扭曲线的二处层是全二标记模 $A_3$。有限群 $GL_2(\mathbf F_2)\simeq S_3$ 的三种不可约型为平凡、号、二维标准。$A_3$ 不变量只保留平凡和号；标准型的三循环无不变量，所以 Steinberg 型不出现。平凡型来自非分歧主系列；号型是深度零超尖型，由非分歧二次扩张的剩余域三次字符给出。两者的 Weil–Deligne 幂零算子皆为零，惯性分别为平凡及驯三阶。局部—整体相容性因此给
$$
A^0\text{ 在 }B=\mathbf Q_2(\mu_3,\pi_3),\quad \pi_3^3=2,
\tag{7.3}
$$
上好约化；$e(B/\mathbf Q_2)=3$。这一型别论证只使用实际二层，没有假设任意二处模形式都潜在好约化。

写 $d_*=2u$ 模平方，$u$ 奇。解扭域
$$
L=B(\sqrt{2u})=B(\varpi),\quad
\varpi=\frac{\sqrt{2u}}{\pi_3},\quad
\varpi^2=u\pi_3
$$
是 Eisenstein 二次扩张，故
$$
\mathcal O_L=\mathcal O_B\oplus\varpi\mathcal O_B,\qquad
\tau(\varpi)=-\varpi.
\tag{7.4}
$$
对 $x\in A^0(L)$，因好约化且剩余域相同，Hensel 提升给 $x_0\in A^0(B)$ 与 $x$ 同约化。令 $y=x-x_0$，取定义于 $\mathcal O_B$ 的整形式参数 $t_j(y)$。式 (7.4) 给
$$
t_j(y)-\tau t_j(y)\in2\varpi\mathcal O_B,\qquad
v_2(2\varpi)=1+\frac16=\frac76.
\tag{7.5}
$$
形式群的差 $F(t,\iota(\tau t))$ 在 $t=\tau t$ 时为零，故每个坐标属于由 $t_j-\tau t_j$ 生成的整理想。因此
$$
v_2(x-\tau x)\ge7/6>1.
$$
这已严格进入二进形式对数的单射区，所以实际 $(1-w)$ 像无任何挠。只用扩张的总分歧指数六不会得出此结论；这里用的是实际反射差的深度 (7.5)。

所有允许 $d$ 至此穷尽。因此实际 $(1-w)A(\mathbf Q)$ 的挠子总被三杀，且上述较强情形无挠。由 (1.1) 取一个足够大 $p^k$ 清掉实际自由基坐标的分母，差便是这个实际群中的挠点，得到 (1.2)。

## 8. 同一原节点上的后果

R1982/R1984 的全部 $Q_{M,f},Q_{\rm ram}$ 都在 $p$ 处 Néron 恒等分量，节点字符是整本原的。固定原 $S$，写
$$
e=e_S\circ\operatorname{sp}_p.
$$
$w$ 将该节点两分支交换，所以
$$
e((1-w)Q_{M,f})=R_{M,f}(S)^2,\qquad
e(P_0)=z_{\rm ram}(S)^2.
\tag{8.1}
$$
式 (1.2) 的 $T$ 也在恒等分量，因为其余各项都在。于是
$$
z_{\rm ram}(S)^{2p^k}=e(h)e(T).
\tag{8.2}
$$

假设所有原分裂测试通过，即 $U_{\rm sp,S}\subset\mu_g$。$g$ 为2或6，故 $e(h)\in\mu_{g/2}$。$e(T)$ 被三杀；若 $3\nmid p+1$，它只能为一；若 $3\mid p+1$，则 $g/2=3$，它仍在 $\mu_{g/2}$。因此 (8.2) 右边属于 $\mu_{g/2}$，从而
$$
z_{\rm ram}(S)^{gp^k}=1.
$$
$p$ 与 $p+1$ 互素，故 $z_{\rm ram}(S)^g=1$。R1984 已证明此**实际角比**是 $\mu_{p+1}$ 中的平方，因而
$$
z_{\rm ram}(S)\in
\mu_g\cap(\mu_{p+1})^2
=\mu_{(6,(p+1)/2)}=\mu_{g_0},
$$
即 (1.3)。

若碰撞发生，式 (8.1) 用的是 R1984 全真根重数、Hasse 导数和 Cartier 黏合所得的 $\Lambda(S)/\Lambda(S^p)$，故证明不在碰撞处失效。真实半类 $P$ 的节点值平方是 $z_{\rm ram}$；本证明未将 $Q_{\rm ram}$ 的互反条件错误地直接移到 $P$。

## 9. 对剩余原问题的准确影响

对三种已覆盖型和原非堆栈节点，“全部分裂输入通过，全部分歧输入也通过”与“全部分裂输入通过”等价。分歧输入可以给计算上较短的同一商值见证；若它检出节点，(1.2) 也保证某个有限真实分裂组合检出节点。但此证明没有指出哪条分裂轨，也没有证明每个原节点都存在这样的轨。

真正剩余对象仍是
$$
\operatorname{im}\!\left(
 \langle Q_{M,f}\rangle\longrightarrow
 \mu_{p+1}/\mu_g
 \right)
$$
在每个尚存原 $S$ 上是否非零。全族有理张成、(1.1) 的整格比较和原反像无挠，都不能把它自动变为非零。本条不增加原异常曲线的排除范围，也不改 R1970 偶正、$v_2(d)=2$ 负支及堆栈节点的覆盖边界。

## 文献及所用原结果

- Jan Hendrik Bruinier、Yingkun Li，*Heegner divisors in generalized Jacobians and traces of singular moduli*，Algebra & Number Theory **10** (2016), 1277–1300，DOI [10.2140/ant.2016.10.1277](https://doi.org/10.2140/ant.2016.10.1277)。使用一般格的 §3.1、(3.7)、(3.8) 和 Corollary 4.5；[作者修订稿](https://www.mathematik.tu-darmstadt.de/media/algebra/homepages/bruinier/publikationen/genjac_rev_2.pdf)。本证明不依赖对单项 Heegner 周期共同定义域的额外断语。
- Nicholas M. Katz、Barry Mazur，*Arithmetic Moduli of Elliptic Curves*，Annals of Mathematics Studies 108，Princeton University Press，1985。使用 Theorem 13.7.6(1)–(3) 的分量、不可约性及紧化尖点描述，原书 pp.427–428；[原书 PDF](https://math.bu.edu/people/jsweinst/AWS/Files/KatzMazurArithmeticModuli.pdf)。第5节另外给出了本题所需的竖直赋值证明。
- Henri Carayol，*Sur les représentations l-adiques associées aux formes modulaires de Hilbert*，Ann. Sci. École Norm. Sup. (4) **19** (1986), 409–468，§0.7 Theorem A 的局部—整体相容性；[原文](https://numdam.org/item/10.24033/asens.1512.pdf)。
- Colin J. Bushnell、Guy Henniart，*The Local Langlands Conjecture for GL(2)*，Springer，2006，[DOI](https://doi.org/10.1007/3-540-31511-X)。第7.2节所用深度零型的参数为非分歧二次域的三次剩余字符，已在该节明确列出；好约化用 Néron–Ogg–Shafarevich 准则。
- 本仓库 [R1970](R1970-original-varying-genus-fields-and-common-supersingular-residue-sieve.md)、[R1982](R1982-all-CM-fields-on-one-Fricke-Jacobian-and-primitive-node.md)、[R1984](R1984-ramified-CM-angular-components-and-actual-Heegner-half-class.md)：分别提供原允许整序、同一 $Y_b$ 的分裂实际类与本原节点、分歧真实角首项及半类。所有引用都保留其原覆盖范围。
