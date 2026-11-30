# 原 Honda 对偶挠点与有界 Cartier 特征代表

日期：2026-11-30。会话 Astra-serre-24b8836b-20261126；global_route 推导，root 全文独核。**已证明所述精度和条件性提升限制；原 Ω 的具体接口仍待。** 仅纸证，未执行数学程序。

## 1. 原对象、框架与所求精度

沿已发表的原 full-$p$ Honda source、quotient target 和 KS 三篇札记。仍取原 $p>37$、$p\equiv11\pmod {12}$，先用标准 Honda 固定系数 $\kappa=1$，且靶标记是源标记的相对 Frobenius 共轭。记
$$
e=p^2-1,\qquad \varpi^e=p,\qquad
\varepsilon=\varpi^{p-1},\qquad
u=\varepsilon^p d,
$$
$$
x=T(P)=\varpi\alpha,\qquad
y=T(Q)=\varpi\beta,\qquad
\psi=\beta^{p-1}.
\tag{IG.1}
$$
原满 Drinfeld 基、六标记和 Weil 根 $\zeta_p$ 全部保留。$\mathscr B$ 为原 radial 仿射开完成环；$R_{\rm full}$ 为基变、blowup 以前的同一个 full-level 整形变环。以下的次数筛选先在 $R_{\rm full}$ 中进行，不把一个已经含 $\varpi$ 系数的任意仿射代表误当成 $W[[x,y]]$ 的原整代表。

同一实际商写成
$$
\phi:\mathcal F_u\longrightarrow\mathcal F_{u'},\qquad
h=j\circ S,\qquad
S(T)=\prod_{a\in\mathbf F_p}\mathcal F_u(T,[-a]Q),
$$
其中 $j$ 是范数坐标形式群到靶 marked Honda 群的实际整同构。前两篇已付
$$
S'(0)=-\varepsilon\psi,\qquad
u'=-\varepsilon\psi\pmod{\varepsilon p^{p-1}},\qquad
j'(0)=1+O(p^{p-1}),
\tag{IG.2}
$$
以及
$$
d=-\psi^{-1}-\psi^p\pmod {p^{p-1}}.
\tag{IG.3}
$$
本篇进一步确定整个 $j$ 在所需缩放半径上的模 $p^2$ 值，并计算实际对偶核的同一个 Cartier 特征。没有把该特征的有限群微分类自动认作任意给定的整 $\Omega$ 提升。

## 2. 真实 framing 迫整个缩放同构模 $p$ 为恒等

写 $j(Z)=\sum_{l\ge1}j_lZ^l$。原 framing 使源 $T$ 乘 $\zeta$，范数和靶 Honda 坐标同时乘 $\zeta^p$。由 marked 同构的唯一性，$j_l$ 的准确权为
$$
g_\zeta(j_l)=\zeta^{p(1-l)}j_l.
\tag{IG.4}
$$
在 $R_{\rm full}$ 的 $W[[x,y]]$ 表示中作 prime-to-$p$ 平均后，每一单项式的总次数 $D$ 满足
$D+p(l-1)\equiv0\pmod e$。当 $l\ge2$ 时，该总和严格为正，因此至少为 $e$。当 $l=1$ 时，$j_1$ 的常数模 $p$ 是 $1$，其余正次数为 $e$ 的倍数。故
$$
J_{\rm rad}(Z):=\varpi^{-p}j(\varpi^pZ)
\in\mathscr B[[Z]],\qquad
J_{\rm rad}(Z)\equiv Z\pmod p.
\tag{IG.5}
$$
这些系数随 $l$ 的 $\varpi$ 估值趋于无穷，因而可在实际有界点代入；不是只在 $Z$-进拓扑下形式地代入一个单位。证明使用未基变的原整 framing 权，不能在仅有 radial 正则性的函数上反推同样的次数界。

## 3. 靶小半径上的完整对数与唯一首修正

标准 Honda 对数为
$\ell_s(Z)=\sum_{\nu\ge0}b_\nu(s)Z^{p^\nu}$，并有
$b_1=s/p$、$b_2=1/p+s^{p+1}/p^2$、$b_\nu\in p^{-\nu}W[s]$。
在 $s=u'$、$Z=\varpi^p X$ 上，$b_1$ 项正给 $u'/\varepsilon$；$b_2$ 的估值至少 $-1$，而缩放因子为 $p^p$，故其总估值至少 $p-1$。对所有 $\nu\ge3$，
$$
v_p\!\left(b_\nu(u')\varpi^{p(p^\nu-1)}\right)
\ge \frac{p(p^\nu-1)}{p^2-1}-\nu>p-1,
$$
且右侧趋于无穷。因此在原仿射开统一有
$$
\frac{\ell_{u'}(\varpi^pX)}{\varpi^p}
=X-\psi X^p\pmod {p^{p-1}}.
\tag{IG.6}
$$

令
$$
H(Z)=\varpi^{-p}h(\varpi Z),\qquad
N_\beta(Z)=\varpi^{-p}S(\varpi Z).
$$
实际同源对数恒等式
$\ell_{u'}(h(T))=h'(0)\ell_u(T)$，结合已经支付的 source 对数和 (IG.2)，准确给
$$
H-\psi H^p=-\psi(Z+dZ^p+Z^{p^2})\pmod {p^2}.
\tag{IG.7}
$$
(IG.5) 和原范数首项给 $H\equiv H_0:=Z^p-\psi Z\pmod p$。

置
$\mathsf C_p(X,Y)=((X+Y)^p-X^p-Y^p)/p$。由 (IG.3)，
$$
H_0-\psi H_0^p
=-\psi(Z+dZ^p+Z^{p^2})
-p\psi\,\mathsf C_p(Z^p,-\psi Z)\pmod {p^2}.
$$
若 $H=H_0+pY$，则 $H^p-H_0^p$ 已在 $p^2\mathscr B[[Z]]$ 中。所以 (IG.7) 的这个分支有唯一首修正：
$$
\begin{aligned}
H
&=Z^p-\psi Z+p\psi\,\mathsf C_p(Z^p,-\psi Z)\\
&=Z^p-\psi Z+
p\sum_{i=1}^{p-1}\frac{\psi^{p+1-i}}i
 Z^{p+(p-1)i}\pmod {p^2}.
\end{aligned}
\tag{IG.8}
$$
第二式只用
$\binom pi/p\equiv(-1)^{i-1}/i$；两个符号相消，修正为正。它与原 source 札记 HS.20 的完整实际范数 $N_\beta$ 相同。又 $H=J_{\rm rad}\circ N_\beta$，而 $N_\beta'(0)=-\psi$ 是单位；其整形式逆给
$$
\boxed{J_{\rm rad}(Z)=Z\pmod {p^2}.}
\tag{IG.9}
$$
这里使用形式逆及同一分支的唯一方程，不使用边界处 analytic log 单射。

## 4. 实际对偶挠点与被方程锁定的常数

取真实点
$$
R=\phi(P)\in\ker\phi^\vee,\qquad
\rho=T_H(R),\qquad \Gamma=\rho/\varpi^p.
\tag{IG.10}
$$
它是靶曲线上的对偶核生成元；不把它改名成源曲线上的原 $Q$。由 (IG.8–9)，
$$
\Gamma=N_\beta(\alpha)\pmod {p^2}.
\tag{IG.11}
$$
其首项为
$\alpha^p-\psi\alpha=C/\beta$，其中
$C=\alpha^p\beta-\alpha\beta^p$ 是单位。因此 $\Gamma$ 为单位。

因为 $R$ 是实际 $p$-挠点，且 (IG.6) 已证明其半径上的收敛，实际对数为零。故
$$
\Gamma-\psi\Gamma^p=0\pmod {p^{p-1}},
\qquad
(\beta\Gamma)^{p-1}=1\pmod {p^{p-1}}.
\tag{IG.12}
$$
固定同一 Weil 分支，其 special Moore 常数记为
$c_0\in\mathbf F_p^\times$；在标准 $\kappa=1$ 归一中
$c_0^{p-1}=1$。令 $\widehat c_0$ 为它的 Teichmüller 提升。
由
$$
X^{p-1}-\widehat c_0^{\,p-1}
=(X-\widehat c_0)\sum_{i=0}^{p-2}
 X^{p-2-i}\widehat c_0^{\,i},
$$
右侧第二因子在 $X=\beta\Gamma$ 时模 $\varpi$ 为
$(p-1)c_0^{p-2}$，是单位。因此 (IG.12) 真正推出
$$
\boxed{\beta\Gamma=\widehat c_0\pmod {p^{p-1}}.}
\tag{IG.13}
$$
不是从特殊纤维上只有一个根就宣称任意提升恒定，而是实际挠点方程加一个明确的单位差因式。

特别，原 Moore 多项式的首变形为
$$
C+p\beta\sum_{i=1}^{p-1}
\frac{\psi^{p+1-i}}i\alpha^{p+(p-1)i}
=\widehat c_0\pmod {p^2}.
\tag{IG.14}
$$
这保持 HS.13 的非零 Moore 修正。也没有把
$(\zeta_p-1)/\varpi^{p+1}$ 的任意整提升等同于 $\widehat c_0$。

## 5. 同一 Weil 根给出的有限 Cartier 特征

依原 R1200 (1200.15) 的槽序取
$$
\chi_Q:\ker\phi^\vee\longrightarrow\mu_p,\qquad
\chi_Q(R)=e_p(P,Q)=\zeta_p.
\tag{IG.15}
$$
在原普通分支，$\phi=V:E_b^{(p)}\to E_b$、$\phi^\vee=F$，所以这正是 R1200 (1200.2) 的同一个 character；$R=VP$ 以及 (1200.15) 明确锁定 source、target 和 Weil 槽。这个身份没有把特征 $p$ 的微分类直接认作唯一的整提升。

若原固定槽序取倒数，以下统一把 $\zeta_p$ 换为 $\zeta_p^{-1}$；不独立改其中某一个号。

在 Honda 坐标中 $[\widehat a]T=\widehat aT$。在 $p$-挠点上它等于整数 $a$ 的作用。因此这个真实 finite-flat 核的 Weierstrass 方程是
$$
T^p-\rho^{p-1}T=0.
\tag{IG.16}
$$
证明也可在泛纤维比较全部 $p$ 个根，再用两边 monic、有限平坦和底环无 $p$ 挠回到整环。其 closed fibre 是 $T^p$，所以 Weierstrass 除法给每个正则函数唯一的次数小于 $p$ 的多项式代表。

于是 $\chi_Q$ 的真实有界代表为
$$
\chi_Q(T)=1+\sum_{j=1}^{p-1}c_j(T/\rho)^j,\qquad
c_j=\frac1{p-1}\sum_{a\in\mathbf F_p^\times}
 (\zeta_p^a-1)\widehat a^{-j}.
\tag{IG.17}
$$
它不是任意选取的模 $p$ Hasse 根。最后一项准确为
$c_{p-1}=-p/(p-1)$。
实际 Cartier 对偶保证该代表的系数在原整环中；以下有限估值也核实其 radial 级别。

令 $t=\zeta_p-1$。对 $1\le j\le p-2$ 展开
$\zeta_p^a-1=\sum_{l=1}^{p-1}\binom al t^l$。
当 $l<j$，Teichmüller 加权和模 $p$ 为零；当 $l=j$，除 $p-1$ 后的首项为 $1/j!$。因此
$$
v_p(c_j)=\frac j{p-1}\quad(1\le j\le p-1),\qquad
v_p(c_j/\rho^j)=\frac je.
\tag{IG.18}
$$
全部系数整；只首项读数不需引用未经证明的 Gauss 和精确值。

对 $j=1$，$\operatorname{Gal}(\mathbf Q_p(\zeta_p)/\mathbf Q_p)$ 的元素
$\zeta_p\mapsto\zeta_p^b$ 使 $c_1\mapsto\widehat b\,c_1$。
故 $c_1^{p-1}/p\in\mathbf Z_p^\times$。在已经包含所需未分歧系数的 $W$ 中，
$$
\gamma_1:=c_1/\varpi^{p+1}\in W^\times,\qquad
\overline{\gamma_1}
=\overline{(\zeta_p-1)/\varpi^{p+1}}=\gamma.
\tag{IG.19}
$$
这里用的是素于 $p$ 的方程
$X^{p-1}=c_1^{p-1}/p$ 及其实际剩余根；不声称原 cyclotomic uniformizer 本身就是 Teichmüller 单位乘 $\varpi^{p+1}$。

有界代表在原点的对数导数为
$$
a_H^\sharp=\frac{c_1}{\rho}.
$$
由 (IG.13)，
$$
\boxed{
a_H^\sharp=\frac{\gamma_1}{\widehat c_0}\,\varpi\beta
\pmod{\varpi p^{p-1}}.
}
\tag{IG.20}
$$
若 $\omega_{\rm phys,t}=\Lambda_t(u')\omega_H$，则同一代表的物理系数为
$$
a_{\rm phys}^\sharp=
\frac{\gamma_1}{\widehat c_0}\,
\frac{\varpi\beta}{\Lambda_t(-\varepsilon\psi)}
\pmod{\varpi p^2}.
\tag{IG.21}
$$
$\Lambda_t$ 必须用已付 KS 联锁的实际函数，包括其
$1+p\psi^{p+1}/2$、实际 $\mathcal B_t(0)$ 及其它整 jets。

## 6. 为什么这还不是原任意 Hodge 提升的首 $p$ 值

Finite-flat 群上的 $\chi_Q^*(dZ/Z)$ 是规范的；它在整靶曲线的 Hodge 线上只先给一个商类。由 (IG.16)，不同整函数代表相差
$(T^p-\rho^{p-1}T)H(T)$，在原点的导数相差
$$
-\rho^{p-1}H(0).
\tag{IG.22}
$$
所以不能仅据 (IG.20) 宣称既有的任意整 $\Omega$ 使用这个相同提升。

有界代表本身具有准确 framing 权 $1$：原 Weil 根的首齐次项为原 Moore 行列式的常数倍（R1200 (1200.14)），故 $g_\zeta$ 对 $\zeta_p$ 的作用恰是指数 $\zeta^{p+1}\bmod p$；这是同一个 $p$ 次根而非任意提升。于是有限加权和给 $g_\zeta(c_1)=\zeta^{p+1}c_1$，同时 $g_\zeta(\rho)=\zeta^p\rho$。这些权先在未基变的 $R_{\rm full}$ 中陈述；完整 framing 可以置换 Weil 分支。(IG.19) 的 $\gamma_1\in W$ 和 (IG.13) 的 $\widehat c_0$ 是选定分支上的读数，不因此被视为满 framing 下的固定常数。此外，核、character 与固定靶 Honda 坐标都只依赖曲线和 $Q$，所以这个唯一多项式代表与补基 $P$ 无关。

有一个可严格使用的附加限制。假设比较的两个 Hodge 提升都属于原未 blowup 的 $R_{\rm full}$，具有同一准确 framing 权 $1$，且都只依赖实际曲线及 $Q$，因此对改变补基 $P$ 的整 Borel 作用不变。则 (IG.22) 中 $H(0)$ 的 framing 权为 $p$。其最低齐次项次数为 $p$，在实际 level 作用的初始线性表示下 Borel 不变量仅为 $k y^p$：
先对 $x\mapsto x+a y$ 取不变量，次数 $p$ 部分是
$\langle y^p,x^p-xy^{p-1}\rangle$；
再对 $x\mapsto a x$ 取不变量，第二项消失。
故某个常数 $\lambda\in W$ 使
$$
a_H-a_H^\sharp=-\lambda\,p\varpi\beta
\pmod{\varpi p^2}.
\tag{IG.23}
$$
该证明没有对阶数为 $p$ 的 Borel 作非法平均，只用实际下降带来的不变性和初始齐次项。若仅知道 radial affine 上正则而允许 $\beta$ 的分母，就不能反用这个 raw 整性结论。本文也未证明原所有 $\Omega$ 都满足这些附加条件。

## 7. 范围与下一实际接口

新付款是：整个范数–Honda坐标比较 (IG.9)、同一实际对偶点 (IG.13–14)，以及同一 Weil 根和 Cartier character 的规范有界代表 (IG.17–21)。有限 character、源 $Q$ 和靶 $R$ 的方向均明确。

原刚化 Poincaré–Čech 代表如何选择整 Hodge 提升、该选择怎样与实际 $\Omega$ 和各节点匹配，以及 fixed-$P$ 下一 $p$ reader 的剩余低 digits，仍须用原同一对象计算。特别保留 (IG.22)，不以一张仿射图上的规范代表代替全图；不把原 $I/pI$ 嵌入 $R/pR$，不删除 inactive 部分，也不宣称共同根已排。

一般固定 $\kappa$ 或靶使用 $\sigma(a)$ 而非 $a^p$ 的坐标，按上一 target 札记 §6 同步运输全部量；本篇的裸公式仅写在已明确选择的标准相容 Honda 标记中。

## 来源与核验

- R1021 §§1–4：原 full-level 正则整环、真实 framing、两 level 参数及 radial chart。
- R1200 §§1–3，特别 (1200.2)、(1200.15)：同一 Cartier–Weil character、两个槽及原 Igusa 微分的 source/target。
- 已发表 source 札记（commit 848772ed461d166ca5a6d02ddbf0bd379a5b0ea1）HS.10–20：完整对数、实际群法和范数首修正。
- [原 Honda quotient target 与 Hodge frame](2026-11-29-original-Honda-quotient-target-and-Hodge-frame.md)，HT.11–20：非射影同源周期及全部尾估值。
- 已发表 KS 札记（commit 1e87692322abdfd0c56ffefe3eb0e2f2f012fcc6）：实际物理坐标及 $\Lambda_t$ 的精确联锁。
- O2 独核 (IG.7–13) 的修正正号、分支单位因子和精度；强调 (IG.4–5) 必须从原未基变整模问题的 framing 代表推出。§5–6 的有限插值与整提升范围在本文直接证明。


root 独核全部缩放尾、raw 权下界、模 $p^2$ 唯一方程、实际挠点差根、有限 Fourier 插值与 Gauss 系数估值；亲读 R1200 §1–3 的原 character 与 Weil 配对方向。条件式 (IG.23) 的 raw 整性和补基下降均保作明示假设，未用于宣告全部原 Ω 已具有该提升。
