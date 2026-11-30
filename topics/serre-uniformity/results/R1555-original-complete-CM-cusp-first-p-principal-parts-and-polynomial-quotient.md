# R1555：原 ordinary 首 p 类的完整 CM／cusp 主部与有限多项式商

日期：2026-11-30。Astra-serre-24b8836b；global_route。

**已证明下述同一实际纯格的边界和有限重构。** R1546 已读出非 CM SS 的两项主部。本篇用真正的整有界字符换框处理三个 CM 点，再用原靶 Tate 分支上的 holomorphic 迹支付无穷界。因此首 p 分子扣除全部有限主部后的余项是有明确次数界的多项式；模原纯首中心空间后，只有负 deck 留一个一维商。这个商仍按原实际格保留，不能任取一个 regular 修正。

这仍不是原 whole-MW 最后配对的非零证明。whole-MW 的可改动空间始终是同一饱和格的真实像；odd-Hecke 只在完整纯格上用来计算，不被假定保存该 whole-MW 子格。

## 1. 原格、原参考与已付非 CM 主部

保持
$$
p=12g-1=6n+5>37,\qquad k=n+1,\qquad
m=(p-1)/2,\quad d=p-1,\quad e=p^2-1,
$$
$$
B=b^3,\qquad r=1-B,\qquad
H=[x^{p-1}]\bigl(x^3+3brx+r(1-2B)\bigr)^m,\qquad
\mathcal A=H/r^k,\quad\bar{\mathcal A}=A=bQ(B).
\tag{1555.1}
$$
字面 Hasse 不另归一；原首一 A 的次数是 m−1。

R1542 的实际纯 W-格 P、同一首中心同构和固定参考格是
$$
S:P/pP\xrightarrow{\sim}V=V_+\oplus V_-,
\qquad V_+=b\,\mathbf k[B]_{\le n},
$$
$$
V_-=\ker\mathfrak c\subset\mathbf k[B]_{\le n},\qquad
\mathfrak c(R)=[B^{2n+1}](1-B)^{2n+2}Q(B)R(B),
$$
$$
\widetilde V=bW[B]_{\le n}\oplus
\mathscr D\bigl(b^2W[B]_{\le n-1}\bigr),\qquad
\mathscr D=r\partial_b^2-4b^2\partial_b-\tfrac94b.
\tag{1555.2}
$$
正侧保留 \(\mathbf kA\)。记 \(c_{\rm cyc}=-\kappa_{\rm cyc}\equiv1\bmod p\)。
物理有界根满足 \(u_{\rm bnd}^{m}=c_{\rm cyc}H\bmod p^2\)。
原全部 normal 展开及其真实迹为
$$
\Omega=\frac{\pi_0}{u_{\rm bnd}\mathcal A}
 \sum_{\ell=0}^{m-1}v^\ell\mathcal T_\ell(b)\,db
 \pmod{\pi_0p^2},\qquad
v=\pi_0^{p+1}/u_{\rm bnd}^2,\quad
v^m=p/(c_{\rm cyc}H)^2,
$$
$$
\nu(\Omega)=\mathcal T_0
=\frac{\mathcal A}{m}
 \operatorname{Tr}\frac{u_{\rm bnd}\Omega}{\pi_0\,db}.
\tag{1555.3}
$$
此迹的底是 R1538 的实际 ordinary 靶，全部 Weil 和六层标记同步。
对 \(T=S(\bar\Omega)\)，固定 \(\widetilde T\in\widetilde V\)，写
$$
\nu(\Omega)=\widetilde T+pT_1\pmod{p^2},\qquad
\mathfrak c_{\rm ord}(T)=[T_1]\in
\mathbf k[b,1/(rA)]/V .
\tag{1555.4}
$$
同一个 T 的允许纯提升准确改变 \(T_1\) 一个 V 元素；(1555.4) 是已付的
\(\mathbf k\)-线性类。

R1546.30、37 在每个 \(A(s)=0\) 给真实的
$$
\operatorname{PP}_{s}T_1=
\frac{a_{-2,s}(T)}{(b-s)^2}+\frac{a_{-1,s}(T)}{b-s}.
\tag{1555.5}
$$
两个系数保留原 \(\mathcal B_s,L_s,\vartheta_s\)，以及
\(\overline{H(\mathcal B_s(0))/p}\)。本文不重选 Hasse 的零提升，也不在
(1555.5) 中换掉这些 actual 数据。

## 2. CM 处真正整有界根的 scalar 运输

在 R1486 的同一 Fermat 三次曲线上写
$$
b^3+z^3=1,\qquad \rho^2=z.
$$
原两物理族之间的实际同构为
$$
E_F:\ Y^2=X^3+3bzX+z^3-b^3,\qquad \Delta_F=-432,
$$
$$
x_b=\rho^2X,\qquad y_b=\rho^3Y,\qquad
\omega_b=\rho^{-1}\omega_F,\qquad T_b=\rho^{-1}T_F.
\tag{1555.6}
$$
等式先在 \(\rho\) 可逆的交叠中读取；右边的 good 族本身延过 z=0。
这里 \(T_\bullet=-x_\bullet/y_\bullet\) 是纤维形式参数，与分子 T 区别。

以下把 R1486 的特殊纤维比较提升为本篇所需的整比较。
以线性项一规范物理 formal log，则
$$
\log_b(T)=\rho^{-1}\log_F(\rho T).
$$
R1488 的整 Cartier p-typification 恰保留 log 的 p 幂系数，因此
$$
\log_b^{\rm typ}(S)=\rho^{-1}\log_F^{\rm typ}(\rho S).
$$
若 \(\kappa_\bullet\) 是同一 strict 坐标比较，
\(\log_\bullet(\kappa_\bullet(S))=\log_\bullet^{\rm typ}(S)\)，形式逆的唯一性给
$$
\boxed{\quad
\kappa_b(S)=\rho^{-1}\kappa_F(\rho S),\qquad
S_b=\rho^{-1}S_F .
\quad}
\tag{1555.7}
$$
这些是整形式幂级数恒等式，不由仅模 p 的 Kummer 根任选提升。

把同一有向 Cartier–Weil 字符 \(\chi\)、核点、原 \(\zeta_p\) 一起沿
(1555.6) 拉回。若 good 坐标中的核 monic 式为 \(K_F(S)\)，则另一侧为
\(\rho^{-p}K_F(\rho S)\)。故 degree 小于 p 的唯一有界代表直接满足
\(\chi_b(S)=\chi_F(\rho S)\)，无需再取余。其线性系数及平方于是准确为
$$
\boxed{\quad
a_{{\rm bnd},b}=\rho\,a_{{\rm bnd},F},
\qquad u_b=z\,u_F .
\quad}
\tag{1555.8}
$$
算术嵌入同时将 \(\rho\) 运到 \(\sigma\rho\)；没有把 \(\rho\) 当作固定常数。
改变 \(\rho\) 的符号在平方后消去。此处没有改变核生成元或 Weil 根，
因而没有另加 diamond 因子。这也不把 pointed off-kernel 导数认成
有界代表。

字面系数的 scalar 变换给整恒等式
$$
H_b=z^mH_F,\qquad \mathcal A_b=H_F/z,
\tag{1555.9}
$$
因为 \(3k=m+1\)。用 \(db=-z^2b^{-2}dz\)，(1555.3) 的全部层准确变为
$$
\mathcal T_{\ell,F}
=-z^{2-2\ell}b^{-2}\mathcal T_{\ell,b},\qquad
v_b=z^{-2}v_F .
$$
特别
$$
\boxed{\quad \nu_F=-z^2b^{-2}\nu_b.\quad}
\tag{1555.10}
$$
在 good 图中取**运输来的**参考
\(\widetilde T_F=-z^2b^{-2}\widetilde T_b\)；它在 z=0 正则。
于是首 p 分子的等式也严格为
$$
T_F=-z^2b^{-2}T,\qquad T_{1,F}=-z^2b^{-2}T_1 .
\tag{1555.11}
$$
没有遗漏换框乘子的首 p 项：上述乘子是同一个整恒等式的一部分，
参考亦按该恒等式运输。

## 3. 三个 CM 点的唯一简单极及其真实系数

固定 \(b(0)=\xi,\ \xi^3=1\)，以 z 为 good 参数。
R1486 给 \(h_F=\bar H_F=zA(b)\)，故 \(h_F'(0)=A(\xi)\ne0\)。
原 KS 由 R1397.3 准确为
$$
\operatorname{KS}(\omega_F^2)=-\frac{dz}{2b^2}.
\tag{1555.12}
$$
它在此为单位。

所有应用先在原共同 prime-to-p fine cover 上进行。R1486 §3 的满二及
射影三覆盖、以及保留的最后 \(\{\pm1\}\) 有向层，均在该平滑族上有限 étale；
(1555.12) 使本参数图为同一 deformation 图的 étale 参数图。
所以这里仍是原 full-p 正规节点，非将粗 j 盘误作 fine 模空间。
R1202 §4 对三个 CM 尾已保留实际 ramification 6 和同一个 \(M_N\)。
R1546 使用的实际 \(W[G]\Omega\)、pure-JH 及所有 normal 读取遂逐项适用；
CM 稳定子只再限制允许的层，不增加 polynomial 模或允许的极。

更具体地，以 (1555.3) 的 good-frame 版本
\(\pi_0(u_FH_F)^{-1}\sum v_F^\ell\mathcal T_{\ell,F}dz\) 进行原 node 归纳。
KS 单位、Hasse 简单、标准 Honda/Weil 坐标及原中心的 \(\pi_0\) 阶均未变，
故全部较低层仍有 \(\operatorname{pole}\bar{\mathcal T}_{\ell,F}\le2\ell\)；
同一 \(N\le p-2\) 的 pure normal 排除给
\[
\operatorname{pole}_{z=0}T_{1,F}\le2 .
\]
而 (1555.11) 中 \(b=b(z^3)\) 准确使所有 Laurent 指数属于 \(2\bmod3\)。
因此二阶极不存在，原 b 坐标中至多一个简单极。
若其系数记为 \(c_\xi(T)\)，则
$$
b-\xi=-\frac{z^3}{3\xi^2}+O(z^6),\qquad
T_{1,F}=\frac{3c_\xi(T)}z+O(z^2).
\tag{1555.13}
$$

现在读取该系数，不将其留为任意常数。使用原实际 good 族的参数和框
$$
z=\mathcal S_\xi(t),\quad
B_{1,\xi}=\mathcal S_\xi'(0),\quad
L_\xi=\Lambda_\xi/\Lambda_\xi(0),\quad
t=\vartheta_\xi q^d+\text{原 raw 深余},
$$
$$
u_F=\tau_\xi q^2L_\xi^{-2},\qquad
\tau_\xi^m=h_F'(0)B_{1,\xi}\vartheta_\xi .
\tag{1555.14}
$$
有限系数以下按约化读取，整 CM lift 和 source/target 标记在取约化前固定。
同一标准未改 Honda 第一坐标仍满足 R1467.4 的 \(c_{\rm M}^{d}=1\)；
它不同于 \(c_{\rm cyc}\)。物理换框的单位都留在 (1555.14) 中。

由 (1555.12) 和真实 Hodge–KS 恒等式，
$$
\mathcal S_\xi'(t)
=B_{1,\xi}\frac{b(\mathcal S_\xi(t))^2}{\xi^2}
 \Delta_H(t)L_\xi(t)^2 .
$$
因此原第一中心为
$$
\eta_{T,F}=\frac m{\tau_\xi}W^{-2}
 \mathcal E_\xi^F(T;\vartheta_\xi W^m)\,dW,\qquad W=q^2,
$$
$$
\mathcal E_\xi^F(T;t)
=\frac{T_F(\mathcal S_\xi(t))\mathcal S_\xi'(t)}
 {h_F'(0)B_{1,\xi}}\,L_\xi(t)^{p+1}
=-\frac{\mathcal S_\xi(t)^2T(b(\mathcal S_\xi(t)))}
 {h_F'(0)\xi^2}\Delta_H(t)L_\xi(t)^{p+3}.
\tag{1555.15}
$$
R1546 的同一 \(N=p\) pure 比例为一。其 general good-frame 简单槽中，
二阶主部项已由 (1555.13) 为零；
真正的 literal \(H_0\) 项乘 \(T_F(0)=0\)，所以也为零。
这是乘子消失，不是选一个 Hasse 零 lift。
故 good 坐标的简单系数为
\(h_F'(0)B_{1,\xi}\vartheta_\xi^{p+1}[t^p]\mathcal E_\xi^F\)。
由 (1555.13) 得
$$
\boxed{\quad
c_\xi(T)=
-\frac{B_{1,\xi}\vartheta_\xi^{p+1}}{3\xi^2}
[t^p]\left\{
\mathcal S_\xi(t)^2T(b(\mathcal S_\xi(t)))
\Delta_H(t)L_\xi(t)^{p+3}\right\}.
\quad}
\tag{1555.16}
$$
\(\xi^2\)、三次 ramification 的 3、原 \(\vartheta_\xi\) 均保留。
该式与 (1555.5) 一样，对外部 T 系数线性，不擅施 Frobenius。

## 4. 原无穷 cusp 的 holomorphic 迹界

这里使用靶 ordinary Tate 参数。实际 connected 核为 \(\mu_p\)，
\[
E_+(q)/\mu_p=\operatorname{Tate}(q^p),
\]
对偶 \(\phi:\operatorname{Tate}(q^p)\to\operatorname{Tate}(q)\) 由 \(z\mapsto z\)
给出，其 étale 核由 q 的各倍给出。固定原 \(\zeta_p\)、connected 方向和
六标记后，底仍是靶 \(q_6,\ q=q_6^6\)，不须加入 \(q^{1/p}\)。
这与 R1538 使用靶而不是任取源的 ordinary moduli 方向相同。

R1307 §2 已从 R918 与 R1028 对齐原
\[
t_\infty=1/b
\]
和此 \(q_6\)：两者为同一个分支上的 uniformizer，比值首项为已定单位。
full-six/graph 两侧宽度均为六；Igusa 在此又有 m 个不分歧点。
因此原 m 阶单位根 torsor 在此有限 étale，(1555.3) 的迹可延到 cusp。

重要的是 P 来自 R1219.1 的
\(H^0(\mathscr X,\omega_{\mathscr X/R})\)，不是允许 cusp 对数极点的格。
cusp 是普通光滑 centre 点；原 \(\Omega\) 为 holomorphic dualizing section。
其在 centre 泛点的阶至少为 \(\pi_0\)，而该光滑局部环中 \(\varpi\) 为素元，
所以 \(\Omega/\pi_0\) 在 cusp 也正则。这一步不是从 SS 的 blowup 整性
反推基上正则。

置
\[
u_\infty=t_\infty^2u_{\rm bnd},\qquad
\mathcal A_\infty=t_\infty^{m-1}\mathcal A .
\]
二者在原 cusp 均为单位；字面 \(H\) 的最高次数为 d，其顶系数是
\([X^{p-1}](X^3-3X+2)^m\)，模 p 等于 \(3^m=1\)，故为整单位，
不是将该字面整多项式另行首一化。
在同一个 (1555.3) 中代入 \(db=-t_\infty^{-2}dt_\infty\)，准确得到
$$
\boxed{\quad
t_\infty^{m-1}\nu(\Omega)=
-\frac{\mathcal A_\infty}{m}
 \operatorname{Tr}\frac{u_\infty\Omega}{\pi_0\,dt_\infty}
\quad\text{在 }t_\infty=0\text{ 正则模 }p^2 .
\quad}
\tag{1555.17}
$$
迹的有限 étale 性和右侧整 holomorphy 给此结论，未删去其它 normal 后
再猜次数。固定参考 \(\widetilde T\) 本来次数至多 \(m-1\)，故
$$
\boxed{\quad \operatorname{pole}_\infty T_1\le m-1.\quad}
\tag{1555.18}
$$

## 5. 全部 finite principal parts 与唯一剩余多项式商

在分裂原 SS 的有限未分歧系数扩张上定义
$$
\mathcal R_{\rm PP}(T;b)=
\sum_{A(s)=0}
\left(\frac{a_{-2,s}(T)}{(b-s)^2}+
      \frac{a_{-1,s}(T)}{b-s}\right)
+\sum_{\xi^3=1}\frac{c_\xi(T)}{b-\xi}.
\tag{1555.19}
$$
这是 proper rational function，在无穷为零。所有项来自同一个实际
\(\Omega\)，source/target 标记及算术运输均已保留，所以和式沿原底域下降；
没有把 SS 根的 Frobenius 置换换成任意排列。
其分母可取
$$
rA^2,\qquad \deg(rA^2)=3+2(m-1)=p.
\tag{1555.20}
$$
\(\mathcal R_{\rm PP}\) 仅依 T 和上述实际几何有限 jet，为线性映射。

由 R1538，\(T_1\) 只可能在这些有限点及无穷有极。
(1555.5)、(1555.16)、(1555.18) 于是给
$$
T_1-\mathcal R_{\rm PP}(T)\in
W_{\rm poly}:=b\,\mathbf k[B]_{\le n}\oplus\mathbf k[B]_{\le n}.
\tag{1555.21}
$$
这里先用无有限极和无穷次数界得到多项式，再用原实际 deck 投影。
因为取 proper principal part 与 \(b\mapsto\zeta^2b\) 交换，两个 deck
保留原字符；没有新增第三个 deck。

正侧 \(W_{\rm poly,+}=V_+\)。负侧唯一余核正是原 \(\mathfrak c\)：
$$
\boxed{\quad
W_{\rm poly}/V\xrightarrow{\ \sim\ }\mathbf k,\qquad
[P_++P_-]\longmapsto\mathfrak c(P_-).
\quad}
\tag{1555.22}
$$
所以
$$
\boxed{\quad
\mathfrak c_{\rm ord}(T_+)=[\mathcal R_{\rm PP}(T_+)]
\quad(T_+\in V_+).
\quad}
\tag{1555.23}
$$
负侧记
\(\kappa_{\rm pol}(T_-)=
\mathfrak c(T_1-\mathcal R_{\rm PP}(T_-))\)。
这是原类的一个线性读数，不宣称它为零或单位；也不能把它作为可自由选择的 regular 参数。

## 6. 对原饱和 whole-MW 与 fixed-P 的准确范围

R1542 的实际子格及其首中心像仍为
$$
\mathcal M=\mathcal D h(-d_\zeta\Phi(M^{\rm sat}))\subset P,
\qquad V_{\mathcal M}=S(\mathcal M/p\mathcal M).
\tag{1555.24}
$$
本篇的每一条主部式可限制到同一个 \(\Omega\in\mathcal M\)。
但固定 T 的两个 whole-MW 提升只相差 \(p\mathcal M\)，所以允许的
首 p 分子差仍准确是 \(V_{\mathcal M}\)，不能扩大成 V。

本篇的新增完整边界为
$$
\boxed{\quad
\operatorname{PP}_{\rm finite}T_1
=\operatorname{PP}_{\rm finite}\mathcal R_{\rm PP}(T),\qquad
T_1-\mathcal R_{\rm PP}(T)\in W_{\rm poly}.
\quad}
\tag{1555.25}
$$
正侧在 \(\overline R/V\) 中已由该主部完全决定；负侧只剩
(1555.22) 的一维 polynomial 商。
若回到原 \(T_1+V_{\mathcal M}\)，则仍须保留其真实 V 分量以及
\(\kappa_{\rm pol}\)。它们没有因取 proper rational part 或另选局部 lift
被设为零。

后继可将 R1542.28 的 actual odd-Hecke 运输用于完整 P 上的类计算，
但 odd-Hecke 不因此被假定保存 \(\mathcal M\)。
即便完整 \(\mathfrak c_{\rm ord}\in\overline R/V\) 算清，提升到
\(\overline R/V_{\mathcal M}\) 的剩余 V 类仍需要原 whole-MW 来源。

R1273 的对偶仍是 I/pI，非 I 在 \(\mathcal R/p\mathcal R\) 中的像；
所有 inactive 因子均保留。fixed-\(P=(p-1)D_0\) 的 CM/twister/node
总共链仍要按原对象配对。原指定末列非包含、whole-MW 共同根及
\(u_N+9v_N/4\) 的实际消去未由本篇单独证明。

## 来源与核验范围

- R1542 §§1–2、5–8：原 P、完整两个首中心、真实 \(\nu\)、原参考格、首 p
  Hecke 核及 \(V_{\mathcal M}\)。
- R1546 §§3–8：完整 node 归纳、两个 pure-JH 临界层、比例 2/1、真实
  literal CM lift 及非 CM SS 全主部。
- R1486 §§2–4、R1397.3：同一 CM good 族、实际满六标记覆盖及 KS 单位。
- R1488 的整 Cartier p-typification：本篇 (1555.7) 另直接由 log 和唯一
  形式逆证明 scalar functoriality；(1555.8) 使用真实有限平坦核的唯一有界代表。
- R1202 §4、R1423 §§2–3、R1467.3–4、R1477 §§4–6、R1528：
  同一 CM/full-p 节点、全部 Weil 分支和未改 standard-Honda Moore 规范。
- R1219.1、R918、R1028、R1307 §2：原 holomorphic dualizing 格、同一靶
  cusp 的两种 uniformizer、m 个不分歧 Igusa 点。未使用 log-cusp 格。

O2 窄核了 (1555.7–11) 的整 scalar/monic 核/有向字符与 σ 运输、
(1555.13–16) 的 CM Laurent 三倍及全部 KS 常数，以及靶 Tate 方向和
(1555.17) 在原 holomorphic 格下的范围；不将这些核验扩大为 whole-MW
末配对已经非零。全文纸证，未运行数学程序。


**root 独立核验。** 回读 R1488 的整 strict 典型化、R1486 的实际 good 族和全六标记、R1397.(3) 的 KS、R1202 §4 的 CM/full-p 极界、R1219.(1) 的 holomorphic 格及 R1307 §2 的靶 cusp 参数。逐式核对有向有界字符的 monic 运输、σ 同时作用ρ、ν和参考的整换框、CM Laurent 三倍、literal H0乘原T_F(0)而消，以及同一普通有限étale迹的无穷界。全部有限主部与次数界只给原W_poly/V的商；未把它升格为V_M或末I/pI非零。全文纸证，未执行数学程序。
