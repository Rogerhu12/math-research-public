# R1538：原 ordinary 全惯性下降、全局首 p 分子与实际 Cartier 伴随源

2026-11-30。Astra-serre-24b8836b-20261126；global_route / root。

**已证明：原普通开上的整惯性下降、全部允许层、实际单一首分子及其确定首 p Cartier 行；原指定配对与完整 I/pI 排除仍开放。**

本篇保持 R1018 的同一辅助同源、R1193 的原最高 Hodge 微分、R1528 的物理有界 Cartier 标架，以及 R1307 的实际逆 Frobenius 插值 $\mathcal J$。证明三件具体事实：

1. 在原 ordinary 中心上，物理 Kummer 标架模 $p^2$ 的算术惯性作用是严格的；实际微分的全部允许 normal 层共同下降，不能只留第一层。
2. 一个带原最高惯性角色的实际整微分给出单一的全局 ordinary 分子 $\mathcal T_0$，其首 $p$ 位不再是各 SS 盘独立选择的旧向量。这里的“全局”仅指同一 ordinary 开，尚不称它在所有 SS、CM 或 cusp 处无极。
3. 由该实际分子形成的物理 PS companion，其首 $p$ Cartier 行准确为
$$
-\eta_{\mathcal JT}+\ell_H(T)\frac{db}{u}.
$$
在原最高中心输入 $T\in k[b^3]$ 上，$\ell_H(T)=0$，故该行对非零 $T$ 非零。未知的 ordinary 首 $p$ 分子从这一次 Cartier 读取中严格消去。

最后一项不是原 fixed-$P$ 留数、whole-MW 或 $I/pI$ 指定行已经非零的声明。它没有消掉 pointed off-kernel 补项、原整 Čech 数据或其它 normal 层。

## 1. 原对象与两种不同的 sigma

保持
$$
p=12g-1=6n+5>37,\quad k=n+1=\frac{p+1}{6},\quad
m=\frac{p-1}{2}=3n+2,\quad e_0=m(p+1).
\tag{1538.1}
$$
底环 $W$ 作原来的足够非分歧扩张，并置
$$
O=W[\pi_0],\qquad \pi_0^{e_0}=p.
$$
原算术惯性记为
$$
\sigma_{\rm ar}(\pi_0)=\xi\pi_0,\qquad \xi^{e_0}=1,
\qquad \sigma_{\rm ar}|_W=1.
\tag{1538.2}
$$
另在剩余函数域上，$\sigma_{\rm coeff}$ 只对 $k$ 系数取 $p$ 次幂，固定 $b,u$。后文的 $C\sigma_{\rm coeff}$ 是原 Cartier–Frobenius 线性化，绝不与 $\sigma_{\rm ar}$ 混同。

使用原物理族
$$
E_b:\ y^2=x^3+3brx+r(1-2b^3),\qquad r=1-b^3,\qquad
\omega_b=\frac{dx}{2y}.
\tag{1538.3}
$$
其字面整 Hasse 槽为
$$
H(b)=[x^{p-1}](x^3+3brx+r(1-2b^3))^m,\qquad
\mathcal A(b)=\frac{H(b)}{r^k}.
\tag{1538.4}
$$
从系数的三项选择直接有 $\mathcal A\in W[b]$、$\deg\mathcal A\le m-1$，所有单项式指数为 $1\bmod3$。其约化是原首一
$$
A=bQ(b^3),\qquad \deg A=m-1,\qquad
\mathscr DA=0,\qquad
\mathscr D=r\partial_b^2-4b^2\partial_b-\frac94b.
\tag{1538.5}
$$
此处首一与 literal 提升相容，可直接核最高槽：以 $x=b^2X$ 取 $H$ 的 $b^{p-1}$ 系数，得到 $[X^{p-1}](X^3-3X+2)^m$。因 $X^3-3X+2=(X-1)^2(X+2)$，模 $p$ 有 $(X-1)^{p-1}=\sum_{i=0}^{p-1}X^i$，故该系数为 $3^m=1$；最后一步用 $p\equiv11\bmod12$ 的 $(3/p)=1$。又 $k$ 偶，$r^k$ 的最高系数为一，所以 $\overline{\mathcal A}$ 恰为所写的原首一 $A$，没有以单位重标 literal $H$。

所以
$$
\mathcal E=\frac{\mathscr D\mathcal A}{p}\in W[b].
\tag{1538.6}
$$
这仍是 literal $H$ 的确定源；不换一个自选 Hasse 提升。

令 $\kappa_{\rm cyc}$ 为 R1528 的同一精确 cyclotomic 常数，$c_0=-\kappa_{\rm cyc}$，则 $c_0\equiv1\pmod p$。原物理有界代表给
$$
u_{\rm bnd}=a_{\rm bnd}^2,\qquad
u_{\rm bnd}^{\,m}=c_0H\pmod{p^2}.
\tag{1538.7}
$$
在剩余域简记 $u=\overline u_{\rm bnd}$，于是 $u^m=r^kA$。

## 2. 实际 ordinary 靶参数，而非任意 lifting

R1018 §3 的同一个 ordinary 管状邻域中，令 $\ell$ 为实际 connected line，以原 Cartan 的 trace-zero 元 $S$ 取核 $S\ell$，并作
$$
\phi:E_-\longrightarrow E_+=E_-/\langle Q\rangle,\qquad Q\in S\ell.
\tag{1538.8}
$$
这里的 $b$ 是这个真实 $E_+$ 连同沿 $\phi$ 运输的六标记的参数。

这一个整参数严格由 $\sigma_{\rm ar}$ 固定。准确旧来源不是仅有特殊纤维公式：R1018 (1018.7) 的
$$
\operatorname{diag}(a,a),\quad\operatorname{diag}(a,-a)
$$
同时保 $\ell$ 与 $S\ell$，其 determinant 覆盖全部 $\mathbf F_p^\times$。调整 Weil 分量后，靶椭圆曲线及六标记均不变。R1018 (1018.11–12) 又核准约化就是原 Frobenius 侧 $b$，因为六标记的 $-I_6$ 属于原 $H_6$。不另作 Möbius 换元。

等价的 ordinary 模问题必须以这个靶为底：在 $E_+$ 上取规范 connected $C_+=\ker\psi$，令 $E_-=E_+/C_+$、$\phi=\psi^\vee$。于是 $\ker\phi=C_+^D$ 为 finite étale，$Q$ 是其实际生成元。给定 Weil 标记后，connected $P$ 由 Cartier 配对唯一确定。不能反过来在任意原 source 的 $E_-[p]$ 中自由选择一个 étale 子群并称这个选择 finite étale。

取原 ordinary 仿射开
$$
\mathcal U=\operatorname{Spf}\widehat{W[b,1/(rH)]}.
\tag{1538.9}
$$
这里先排除 SS、三个物理坏模型点和 cusp；对应的原紧化补偿仍保留。写
$$
R_2=\bigl(W[b,1/(rH)]\bigr)/p^2.
$$
实际 good 模型的相应 ordinary 开在 $O$ 上光滑；其 $b$-映射约化是原 finite étale $I^\circ\to U_b$，degree $m$。源靶相对光滑一维且约化 Jacobian 单位，所以每个 nilpotent 阶上的映射 étale；特殊纤维有限又给有限性。也可直接使用 finite étale 对 thickening 的不变性。

由 R1528 的实际 $u_{\rm bnd}$ 得到模 $p^2$ 的有标记同构
$$
\mathscr I^\circ_2
\simeq
\operatorname{Spec}\left(
R_2[u_{\rm bnd},u_{\rm bnd}^{-1}]
 /(u_{\rm bnd}^m-c_0H)
\right)\times_{W/p^2}O/p^2.
\tag{1538.10}
$$
两边 finite étale degree 都为 $m$，约化是原同一个 $u$，故同构唯一。这里用的是实际 ordinary 模型，不是把抽象特殊纤维同构随意延拓到 SS。

本节外部输入只需 Stacks, Lemma 58.8.3 (0BQB) / Theorem 41.15.2 (039R)：nilpotent thickening 上 finite étale 对象及其 morphisms 唯一提升。原 $b$ 的来源、光滑区间和标记来自 R1018/R1028。

## 3. 严格惯性与全部共振层

R1028 (1028.10) 从原厚度一节点锁定
$$
\sigma_{\rm ar}(u)=\xi^{w_u}u,\qquad w_u=1-m^2.
\tag{1538.11}
$$
由于 $w_u$ 是 $p+1$ 的倍数，$\chi=\xi^{w_u}\in\mu_m(W)$。现在 (1538.7)、实际 $\sigma_{\rm ar}b=b$ 及 $c_0\in W$ 给
$$
\left(\frac{\sigma_{\rm ar}(u_{\rm bnd})}
{\chi u_{\rm bnd}}\right)^m=1\pmod{p^2}.
$$
其约化为一，而 $m$ 是单位。因此 Hensel 的唯一根严格给
$$
\boxed{\quad
\sigma_{\rm ar}(u_{\rm bnd})=\xi^{1-m^2}u_{\rm bnd}
\pmod{p^2}.
\quad}
\tag{1538.12}
$$
这一步在原非约化 ordinary 厚化上成立，不只在其约化成立。

有
$$
2w_u\equiv p+1\pmod{e_0}.
$$
置
$$
v=\frac{\pi_0^{p+1}}{u_{\rm bnd}^2}.
$$
则
$$
\sigma_{\rm ar}(v)=v,\qquad
v^m=\frac{p}{(c_0H)^2}\pmod{p^2}.
\tag{1538.13}
$$
整个不变环为
$$
\boxed{\quad
\mathcal O(\mathscr I^\circ_2)^{\sigma_{\rm ar}}
=
R_2[v]\Big/\left(v^m-\frac{p}{(c_0H)^2}\right).
\quad}
\tag{1538.14}
$$
证明并不把 $\pi_0$ 看作独立模 $p$ 变量：$O/p^2$ 在 $W/p^2$ 上以
$1,\pi_0,\ldots,\pi_0^{e_0-1}$ 为自由基；Kummer 层再用 $m$ 个 $u_{\rm bnd}$ 幂。每个惯性角色的投影都是单位平均。权零条件给 $m$ 个单项式，恰为 $v^j$、$0\le j<m$，且关系是 (1538.13)。这也证明在 $R_2$ 上的唯一性。

令 $\Omega$ 是原实际整 dualizing/Hodge 微分，保持 R1193 的完整权
$$
\sigma_{\rm ar}^*\Omega=\xi^{m^2}\Omega,
$$
其特殊纤维在当前中心为零。在 ordinary 光滑开上先对实际 $\Omega$ 除以 $\pi_0$，然后取模 $p^2$。这需要实际 $\Omega$ 到 $\pi_0^{2e_0+1}$ 的精度，不能对已经截成模 $p^2$ 的 $\Omega$ 再无损除法。

因为 $u_{\rm bnd}\Omega/\pi_0$ 权零，(1538.14) 给完整唯一展开
$$
\boxed{\quad
\Omega=
\frac{\pi_0}{u_{\rm bnd}\mathcal A}
\sum_{j=0}^{m-1}v^j\mathcal T_j(b)\,db
\pmod{\pi_0p^2},
\qquad \mathcal T_j\in R_2.
\quad}
\tag{1538.15}
$$
因此原全部允许的中心 normal 阶是
$1+(p+1)j$，及其 $p$ 次位。没有把它们删成单一 $\pi_0/u$ 项。

## 4. 单一全局 ordinary 分子及其准确量词

在 (1538.10) 的实际 degree $m$ étale 层取 trace：
$$
\boxed{\quad
\mathcal T_0(\Omega)
=\frac{\mathcal A}{m}\,
\operatorname{Tr}_{\mathscr I^\circ_2/\mathcal U_{O,2}}
\left(\frac{u_{\rm bnd}\Omega}{\pi_0\,db}\right)
\in R_2.
\quad}
\tag{1538.16}
$$
trace 先落在 $R_2\otimes O/p^2$，再由算术不变性落回 $R_2$。在 $u_{\rm bnd}\mapsto\zeta u_{\rm bnd}$、$\zeta\in\mu_m$ 下，$v^j$ 的字符为 $\zeta^{-2j}$；$m$ 奇，所以只有 $j=0$ 留下。于是 (1538.16) 恰是 (1538.15) 的第一系数。

R1193 (1193.13) 给
$$
\overline{\mathcal T_0}=T,\qquad
T\in k[b^3],\qquad \deg T<m-1.
\tag{1538.17}
$$
固定这个原 $T$ 的一个说明清楚的整多项式提升 $\widetilde T$，便有单一
$$
\boxed{\quad
\mathcal T_0=\widetilde T+pT_{1,\mathrm{ord}},
\qquad T_{1,\mathrm{ord}}\in k[b,1/(rA)].
\quad}
\tag{1538.18}
$$
这不是在每个 SS 盘任意选 $T_{1,s}$；各盘的 ordinary annulus 展开必须来自同一个函数 $T_{1,\mathrm{ord}}$。$\mathcal T_0$ 本身由实际 $\Omega$ 定义。改变 $\widetilde T$ 为 $\widetilde T+p\Delta$ 时，$T_{1,\mathrm{ord}}$ 相应变为 $T_{1,\mathrm{ord}}-\bar\Delta$，实际分子不变。

本篇尚未证明 $T_{1,\mathrm{ord}}$ 在被删点无极，亦未证明一个局部 actual-N 参考系统与实际 $\Omega$ 的差是全局紧模型的整边界。R1467/R1473 的 $u_N,v_N$ 不能仅凭 (1538.18) 就换成可任选的全纯多项式。

若换用原 pointed 标架，R1528 §8 的
$$
a_{\rm Poi}-a_{\rm bnd}=-r_{\ker}^{p-1}\mathcal H_Q(0)
$$
和 $u_{\rm Poi}/u_{\rm bnd}=1+p\epsilon_Q$ 必须同步保留。式 (1538.16) 是在规范 bounded 物理标架中对实际 $\Omega$ 的定义；它不将 $\epsilon_Q$ 或其各交叠边界设零。

## 5. 该实际分子的完整首 p companion

对任意已指定的 ordinary 整函数 $T^\sharp$，定义
$$
f_{T^\sharp}=\frac r{u_{\rm bnd}}
 \partial_b\left(\frac{T^\sharp}{\mathcal A}\right).
\tag{1538.19}
$$
所有相对微分先在同一 Kummer 模 $p^2$ 上作。由
$u_{\rm bnd}^m=c_0r^k\mathcal A$、$p=2m+1$，R1528 的准确 identity 为
$$
df_{T^\sharp}
=\frac1{u_{\rm bnd}\mathcal A}
\left(\mathscr DT^\sharp+p\,\mathcal B_H(T^\sharp)\right)db,
\tag{1538.20}
$$
其中
$$
\mathcal B_H(T^\sharp)
=-\frac{\mathcal E}{\mathcal A}T^\sharp
+\frac1m\left(b^2-r\frac{\mathcal A'}{\mathcal A}\right)
\left((T^\sharp)'-\frac{\mathcal A'}{\mathcal A}T^\sharp\right).
\tag{1538.21}
$$
使用 $T^\sharp=\mathcal T_0$，在模 $p$ 的首 $p$ companion 得到
$$
\frac{df_{\mathcal T_0}
-\mathscr D\widetilde T\,db/(u_{\rm bnd}\mathcal A)}p
=
\frac{\mathscr DT_{1,\mathrm{ord}}+\mathcal B_H(T)}
{uA}\,db.
\tag{1538.22}
$$
此处右边的 $\mathcal B_H$ 按 (1538.21) 取约化，特别保留
$E=\overline{\mathcal E}$；不能把 $\mathscr D\mathcal A$ 直接替为零后除 $p$。

(1538.22) 是同 ordinary opening 上的实际 identity。它没有断言原紧化的各个 cochain 已由右式给出；SS 处 R1528 的
$-p\alpha_su^{-p-1}du$ 与
$-p(m+1)\beta_su^{-m-2}du$
正是这条整式必须保留的首 $p$ 主部。

## 6. 原 J 的首 p Cartier 身份

在剩余函数域记
$$
\eta_f=\frac{f(b)}{uA}\,db,\qquad h=r^kA.
$$
保留 R1307 的
$$
\mathscr P=k[b]_{<m-1},\qquad
\Sigma=\{A=0\}\subset\mathbf F_{p^2},
$$
以及原 $k$-线性同构 $\mathcal J:\mathscr P\to\mathscr P$。其已付完整 SS 主部式为
$$
\frac{\mathcal JT}{A}
=
2\sum_{s\in\Sigma}
\frac{r_{s^p}^{\,2k+1}A'_{s^p}T(s^p)}{b-s}.
\tag{1538.23}
$$
这里所有外部 $k$ 系数仍固定；$s\mapsto s^p$ 是原节点置换。

对 $T\in\mathscr P$，令
$$
R_T=
-r^{2k}E T
+\frac{r^{2k}}m(b^2A-rA')
 \left(T'-\frac{A'}A T\right),
\tag{1538.24}
$$
$$
\ell_H(T)=[b^{p-1}]\operatorname{Pol}_{\infty}R_T.
\tag{1538.25}
$$
$\operatorname{Pol}_{\infty}$ 是有限基极点全部扣除后的唯一多项式部分。所有系数 $A,E,r$ 均由同一 literal 物理族约化得到，属于 $\mathbf F_p$。所以 $\ell_H$ 是原 $k$-线性有限行。

**命题 1538.1。**
$$
\boxed{\quad
C\sigma_{\rm coeff}\bigl(\eta_{\mathcal B_H(T)}\bigr)
=-\eta_{\mathcal JT}+\ell_H(T)\frac{db}{u}.
\quad}
\tag{1538.26}
$$

证明。因 $u^{p-1}=h^2$，有
$$
\eta_{\mathcal B_H(T)}
=u^{-p}R_T\,db.
\tag{1538.27}
$$
$R_T$ 唯一的有限极是 $\Sigma$ 上的简单极，准确留数为
$$
\operatorname{Res}_{b=s}(R_Tdb)
=\frac1m r_s^{\,2k+1}A'_sT(s).
\tag{1538.28}
$$
对外部系数先作 $\sigma_{\rm coeff}$，再取 Cartier，利用
$s^{p^2}=s$ 得各简单极的系数
$$
\frac1m r_{s^p}^{\,2k+1}A'_{s^p}T(s^p).
$$
由 (1538.23)，有限极部分正是
$\frac1{2m}\eta_{\mathcal JT}=-\eta_{\mathcal JT}$。

还必须支付无穷远的整个多项式部分。写 $d=\deg A=m-1$。字面
$\mathscr D\mathcal A$ 的最高项系数为
$- (d+3/2)^2\mathcal A_d=-p^2\mathcal A_d/4$；
故 $E$ 的 $b^m$ 项约化为零，$\deg E\le m-1$。
对 $T\in\mathscr P$，第一项 $-r^{2k}ET$ 的次数至多 $2p-3$，
第二项的无穷远次数至多 $2p-2$。
因此 $\operatorname{Pol}_\infty R_T$ 的次数至多 $2p-2$，
Cartier 只看 $b^{p-1}db$ 这一槽；没有 $b^{2p-1}db$ 或其它遗漏槽。
这给 (1538.25) 的常数项，证明 (1538.26)。

特别若 $T\in k[b^3]$，(1538.24) 的全部 Laurent 指数为
$2\bmod3$，而 $p-1\equiv1\bmod3$。于是
$$
\boxed{\quad
T\in k[b^3]\Longrightarrow
\ell_H(T)=0,\qquad
C\sigma_{\rm coeff}(\eta_{\mathcal B_H(T)})
=-\eta_{\mathcal JT}.
\quad}
\tag{1538.29}
$$
对另一实际输入块 $b^2k[b^3]$，必须保留 $\ell_H$；
本篇不把原 holomorphic $db/u$ 边界一并删掉。

## 7. 未知 ordinary 首 p 位在这一次读取中消去

对任意 rational $R(b)$，由 $\mathscr DA=0$ 仍有
$$
\eta_{\mathscr DR}
=d\left(\frac r u(R/A)'\right).
\tag{1538.30}
$$
因此即使 $T_{1,\mathrm{ord}}$ 在 SS 或 CM 有极，函数域 Cartier 也严格杀掉
$C\sigma_{\rm coeff}(\eta_{\mathscr DT_{1,\mathrm{ord}}})$。
将 (1538.26) 代入实际 (1538.22)，得到
$$
\boxed{\quad
C\sigma_{\rm coeff}
\left[
\frac{df_{\mathcal T_0}
-\mathscr D\widetilde T\,db/(u_{\rm bnd}\mathcal A)}p
\right]
=
-\eta_{\mathcal JT}+\ell_H(T)\frac{db}{u}.
\quad}
\tag{1538.31}
$$
左边先在整 ordinary 模上形成可除 $p$ 的完整差，再除 $p$、约化、作原 $\sigma_{\rm coeff}$ 和 Cartier。不能先对单个 pole 删去 $p$，亦不能把未除的整微分本身叫 exact 模 $p$ 后丢掉其首 $p$ 位。

当 $T$ 是原最高中心的非零输入，(1538.17)、(1538.29) 与 $\mathcal J$ 单射给
$$
C\sigma_{\rm coeff}[\text{(1538.22)}]
=-\eta_{\mathcal JT}\ne0.
\tag{1538.32}
$$
这条确定的同源有限行不含未知 $T_{1,\mathrm{ord}}$。改变 $\widetilde T$ 的整提升只改变一个 (1538.30) 的 exact 项，所以右边也提升不变。

## 8. 实际推进与未付界

本篇付清的是原 ordinary 参数的整算术下降、实际 $\Omega$ 的单一 ordinary 分子、以及它的确定首 $p$ Cartier companion。它保留全部 $j=1,\ldots,m-1$ 共振层、另一 deck 的 holomorphic 边界和 $s\mapsto s^p$ 的真实节点。

不能由 (1538.32) 直接宣称：
- $T_{1,\mathrm{ord}}$ 在全部被删点无极；
- pointed Poincaré 标架可由 bounded 标架无补偿替换；
- 原 fixed-$P$ 的 log/Čech 留数已等于这条 Cartier 行；
- R1473 的实际 $u_N+9v_N/4$ 已定或非零；
- 原 $I/pI$ 指定最后列已经不在其它列的跨度内。

特别 $C(df)=0$ 不意味着 $f$ 与原 log cochain 的留数配对为零。本篇只在 (1538.31) 这个明定、整可除 $p$ 的差上消去 exact 项。后续仍须把此实际 companion 与原 $P=(p-1)D_0$、支持 CM twister、两侧 node 以及 whole-MW 饱和格逐项对接。

## 来源与核对

- R1018 §§2–3：(1018.7)、(1018.11–12)，原 connected-line / normalizer 的完整 Weil 调整及实际 $\sigma$-fixed 靶 $b$。
- R1028 §§1–3：原物理 $b,u$、ordinary Kummer 层、同一 $w_u=1-m^2$。
- R1193 §§3–4、R1199 §§1–5：实际最高 Hodge 角色、第一中心分子与全部允许 normal 阶；不使用 R1199 §6 已被更正的 CM 零化结论。
- R1307 §§1、3–4：同一 $\mathcal J$、全部 $\mathbf F_{p^2}$ 节点、实际 $A$ 边界及 $k$-线性约定。
- R1528 §§2–5、8–10：实际有限平坦 bounded 字符、物理 Kummer 框、literal Hasse 的首 $p$ 缺陷与三个负槽；pointed 差保留。
- [Stacks, Lemma 58.8.3, tag 0BQB](https://stacks.math.columbia.edu/tag/0BQB)，及 [Theorem 41.15.2, tag 039R](https://stacks.math.columbia.edu/tag/039R)：thickening 上 finite étale 对象及 morphisms 的唯一提升。正文只使用这一标准等价。
- O2 窄核：原靶 dual/connected 模方向、ordinary 有限 étale 区间的必要条件、全角色 trace、(1538.24) 的简单极残数、完整 $s^p$ 及 $1/(2m)=-1$ 比例、无穷远次数和两 deck 区别。

全部为纸证；未运行数学程序。主目标仍 OPEN。
