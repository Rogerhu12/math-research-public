# R1511　原同源两分量的高度二主部及实际 CM 首 jet 对高 Hodge 共振的定标

日期：2026-11-30；global_route。全文纸证，未执行数学程序。

本篇在 R1506 的同一实际 p 同源、原物理短框及真正 SS 节点上，计算另一个分量所给的首法向系数。所得主部把 R1506 的整 Eisenstein 差接到 R1488 的物理高度二多项式。随后直接使用原 Honda 到物理族的实际整同构，求出 R1477 的首个高 Hodge 共振。这里的有限输入包括实际 CM lift 上的 H/p 和实际一阶差商；不把它们改成特殊纤维值，也不选择任意 Ω 的首 p 正则项为零。

## 1. 原参数、物理高度二系数与 p-series 的一个权计算

仍取
$$
p\equiv-1\pmod {12},\quad p>37,\qquad
k=(p+1)/6,\quad a=2k,\quad N=k-1.
$$
R1486、R1506 的原常判别式族为
$$
E_0:V^2=U^3+v^2,\quad v^2=-108,\quad
B=(V+v)/(2v),\quad X=1-B,\quad U^3=\gamma^3BX,
$$
$$
\mathcal E:\ y^2=x^3+\mathfrak a x+\mathfrak b,\qquad
\mathfrak a=(3/\gamma)U,\quad \mathfrak b=-V/v,\quad
\Delta_0=-432,\qquad \omega_f=dx/(2y).
\tag{1511.1}
$$
原 T=-x/y 的全部整数 log 分子记为
$$
\mathcal H_n(\mathfrak a,\mathfrak b)
=[x^{n-1}](x^3+\mathfrak a x+\mathfrak b)^{(n-1)/2}.
$$
R1488 的整 strict Cartier 典型化给
$$
H=\mathcal H_p,\qquad
V_2=\frac{\mathcal H_{p^2}-H^{p+1}}p
\in\mathbf Z_{(p)}[\mathfrak a,\mathfrak b].
\tag{1511.2}
$$
这是同一物理 formal group 的系数。其 mod p 记为 h、v_2；在 (1511.1) 上
$$
h=(U/\gamma)P(B),
$$
P 是原首一 Jacobi 多项式，degree N，且 P(1-B)=-P(B)。

以下需区别 v_2 和实际 ordinary p-series 中的 degree p² 系数。若
$$
[p]_{\rm typ}(S)=\cdots+A_{p^2}S^{p^2}+\cdots,
$$
则普遍 p-typical 群的整性和权给
$$
A_{p^2}\equiv v_2+\kappa_p h^{p+1}\pmod p
\tag{1511.3}
$$
某个常数 $\kappa_p\in\mathbf F_p$。本篇不需要它的数值。

证明是：给普遍 v_i 赋权 p^i-1，degree d 的 formal group 系数有权 d-1；degree p² 只容 v_2 与 v_1^{p+1}。把 v_1=0 后，log 的所需部分为 S+v_2S^{p²}/p，所以 p-series 的 v_2 系数为 1-p^{p²-1}，模 p 为一。Hazewinkel 的整普遍性保证此权计算发生在整多项式环，不是对有分母的 log 项作形式取消。因此 (1511.3) 尤其精确到 h 的一阶。

在本物理常判别式族的每个 SS 点，
$$
v_2=-1.
\tag{1511.4}
$$
这是 Baker 的 canonical Weierstrass p-series congruence
$u_2\equiv(-1/p)\Delta^{(p^2-1)/12}\pmod{p,u_1}$ 的原微分特化：
其参数 -2x/y 在写成 y²=x³+ax+b 后就是本篇 -x/y。
strict 一次项一的改元保持高度二首系数。
本范围 $(-1/p)=-1$，而
$(-432)^{(p^2-1)/12}=1$ 于 $\mathbf F_p$，故得 (1511.4)。
这只使用该 congruence 于 SS，不在 ordinary 域将 v_2 设为常数。

## 2. 同一个节点的两个真实分量

令原实际同源及对偶为
$$
\phi:\mathcal E_s\longrightarrow\mathcal E_t,\qquad
\phi^*\omega_t=\lambda\omega_s,\qquad
\widehat\phi^*\omega_s=\widehat\lambda\omega_t,\qquad
\lambda\widehat\lambda=p.
$$
使用 R1506 / R1023 的真正 fine SS 节点
$$
R=W[[x,y]]/(xy-p),\qquad y=\lambda,\quad x=\widehat\lambda.
\tag{1511.5}
$$
若需满六标记，先作 R1486 的实际有限 étale 盖，再下降；不把 E0 裸称 full fine X(6)。

在 connected 分量 y=0 上，物理相对 Frobenius 的残短模型标度为原常数 $\rho\in\mu_{12}$，所以严格典型坐标中整个同源为
$$
\phi_{\rm typ}(S)=\rho^{-1}S^p.
\tag{1511.6}
$$
这里是整个分量的等式。相对 Frobenius在物理参数中就是这一纯 p 次式；R1488 的 Cartier 曲线构造与基变、短框缩放相容，故 strict 典型化后仍是 (1511.6)，不只保其首项。

同理，在 opposite 分量 x=0 上，对偶同源是另一个实际相对 Frobenius：
$$
\widehat\phi_{\rm typ}(S_t)=\delta S_t^p,\qquad
\delta\in\mu_{12}.
\tag{1511.7}
$$
$\delta$ 是原所选标记的残常数。常判别式使其十二次幂一；在连接的标记分量上，有限 étale 的 $\mu_{12}$ 值为常数。并非从某一个 SS 闭点推断整支常数。

写实际整同源
$$
\phi_{\rm typ}(S)=yS+c_pS^p+\cdots.
$$
沿 y=0 对 $\widehat\phi\circ\phi=[p]_s$ 取 degree p 项，沿 x=0 对
$\phi\circ\widehat\phi=[p]_t$ 取 degree p、p² 项，得
$$
h_s=\rho^{-1}x\quad(y=0),\qquad
h_t=\delta y,\quad A_{p^2,t}=\delta^p c_p\quad(x=0).
\tag{1511.8}
$$
两种 composition 方向不能互换。

R1506 已给原整 node 前像
$$
\varrho c_p-1=yG,\qquad G\in R,\qquad
\ell_{\rm phys}=\overline G/x,
\tag{1511.9}
$$
其中 $\varrho=[\rho]$ 为实际 Teich 根。节点上 $c_p=\rho^{-1}$，故
(1511.4)、(1511.8) 给
$$
\delta^p=-\rho,\qquad \delta=-\rho^{-1}
\tag{1511.10}
$$
（p≡-1 mod12）。由 (1511.3) 在 x=0 上进一步得到
$$
y\overline G=-(v_{2,t}+1)+O(y^{p+1}).
\tag{1511.11}
$$
这是实际 opposite 分量上的一阶法向式；没有将 source 或 target 的 ordinary splitting 延过节点。

## 3. 全相位相消后的真实 SS 主部

令 D 为 R1486 原 E0 的不变导子。h 在全部 fine SS 点简单零，所以 Dh 不为零。
由 (1511.8)、(1511.11)，节点 s 对应的 target 点 $s_t$ 给
$$
\overline G(s)=
-\delta\,\frac{Dv_2}{Dh}(s_t)
=\rho^{-1}\frac{Dv_2}{Dh}(s_t).
\tag{1511.12}
$$

现在真实物理 target 系数满足
$$
\mathfrak a_t=\rho^4\mathfrak a_s^p,\qquad
\mathfrak b_t=\rho^6\mathfrak b_s^p .
$$
可用定义在 $\mathbf F_p$ 上的 derivation
$$
\partial_{\rm mod}
=6\mathfrak b\,\partial_{\mathfrak a}
-\frac43\mathfrak a^2\,\partial_{\mathfrak b};
\qquad D=c\,\partial_{\rm mod}
$$
比较，c 是原 Lamé 常数。两导数的 c 在比值中相消。
v_2、h 的权分别是 p²-1、p-1，而 $\partial_{\rm mod}$ 加权二，因此
$$
\frac{Dv_2}{Dh}(s_t)
=\rho^{p^2-p}
 \left(\frac{Dv_2}{Dh}(s)\right)^p
=\rho^2\left(\frac{Dv_2}{Dh}(s)\right)^p .
\tag{1511.13}
$$
这一步保留实际 node 的 Frobenius；不把任何外部测试 T 的系数额外作 p 次幂。

再用 x=ρh_s，全部相位准确抵消：
$$
\boxed{\quad
\ell_{\rm phys}
-\frac1{h_s}
 \left(\frac{Dv_2}{Dh}(s)\right)^p
\quad\text{在 }s\text{ 正则}.
\quad}
\tag{1511.14}
$$
与 R1506 (HTP.19) 的同一整 Eisenstein 差
$\mathcal D_p=(H-E_{p-1})/p$ 比较，即得逐个原 SS 点的真实身份
$$
\boxed{\quad
\overline{\mathcal D}_p(s)=
 \left(\frac{Dv_2}{Dh}(s)\right)^p .
\quad}
\tag{1511.15}
$$
此等式由两个实际分量推出。不是以一项无源 SS 插值替换原物理首 p 行。

## 4. 同一个 K_p 的高度二有限余式

v_2 的权为 p²-1，故沿 (1511.1) 可写为一个反射不变多项式
$\mathcal V_p(B)\in\mathbf F_p[B]$，degree 至多 $(p²-1)/6$。
确切地，所有单项式是 $\mathfrak a^{3i}\mathfrak b^{2j}$，
$i+j=(p²-1)/12$，而
$\mathfrak a^3=27BX,\ \mathfrak b=1-2B$。

(1511.4) 在 B=0、1 和 P 的所有简单根上成立，因而
$$
\mathcal R_p(B):=
\frac{\mathcal V_p(B)+1}{BX\,P(B)}
\in\mathbf F_p[B],\qquad
\mathcal R_p(1-B)=-\mathcal R_p(B).
\tag{1511.16}
$$
这里保留了两个原 j0 点；它们不是 P 的根。

于是原 E0 上的整函数
$$
g=\frac{v_2+1}{h}=(U/\gamma)^2\mathcal R_p
$$
在每个 SS 点满足 $g(s)=Dv_2(s)/Dh(s)$。因 $2p-1=3(p-a)$，
$$
\frac{g^p}{h}
=\frac{(BX)^{p-a}\mathcal R_p(B)^p}{P(B)}.
\tag{1511.17}
$$
它在两个 j0 点无极。其 P 节点的主部由 (1511.14) 恰等于
$\ell_{\rm phys}$；中央节点亦自动相容，因为 $\mathcal R_p$ 在 B=1/2 为零。

R1506 已付 $\ell_{\rm phys}=K_p/P,\ \deg K_p\le N$ 及实际 cusp 值
$\ell_\infty=\ell_{\rm phys}(O)$。因此
$$
\boxed{\quad
K_p(B)=\ell_\infty P(B)+
 \operatorname{rem}_{P(B)}
 \bigl((BX)^{p-a}\mathcal R_p(B)^p\bigr).
\quad}
\tag{1511.18}
$$
余式的 degree 小于 N，故其除 P 在 cusp 的值为零。这锁定了多项式部分，未以“相同 SS 主部”略掉 cusp 常数。
(1511.18) 与 R1506 的整 Eisenstein 公式同指一个实际 K_p；不声称任一余式、节点值或最终 MW 收缩非零。

## 5. 原实际 Honda–物理同构给两个不可删的 CM 首 p jets

以下结论可在原任一实际 short frame 中使用，尤其可直接在 R1477 的 b 模型上使用，不必把常判别式 frame 裸搬到它。

取标准 $\kappa=1$ Honda 族，其 log 至 degree p² 为
$$
L_H(S)=S+\frac t pS^p+
       \frac{t^{p+1}+p}{p^2}S^{p^2}+\cdots.
$$
令原已固定 framing 的实际整同构为
$$
\chi_{\rm typ}(S)=\Lambda(t)S+d_p(t)S^p+\cdots,
\qquad
b=\mathscr B(t),\quad
C(t)=d_p(t)/\Lambda(t)^p.
\tag{1511.19}
$$
$\Lambda$ 为原物理 Hodge 单位，不是新选的同标度单位。
源、靶均用 R1488 的同一 strict 典型化；各高系数整。
原 physical H、V_2 从该同一 short cubic 按 (1511.2) 读取。

由 $L_{\rm phys}(\chi)=\Lambda L_H$ 的 degree p 项，精确有
$$
pC(t)=\Lambda(t)^{1-p}t-H(\mathscr B(t)).
\tag{1511.20}
$$
对 degree p² 项先乘 p²、在整同构中模 p² 比较，再用 (1511.20)，得到 R1491 的实际 display
$$
h\,\overline C^{\,p}-h^p\overline C
=\overline\Lambda^{\,1-p^2}-v_2.
\tag{1511.21}
$$
推导并不要求 $\chi$ 的普通幂级数只含 p 次幂：
模 p 的 $[S^{p²}]\chi^p=d_p^p$ 已足够。

设
$$
b_0=\mathscr B(0),\quad b_1=\mathscr B'(0),\quad
\Lambda_0=\Lambda(0),\quad
L=\overline{\Lambda/\Lambda_0},\quad
c=\overline{\Lambda_0^{1-p}},\quad
\upsilon=\overline{\Lambda_0^{1-p^2}}.
$$
$b_0$ 是原实际未分歧 CM lift，$b_1,\Lambda_0$ 也是该实际映射的整初值。
本篇从未用剩余 s 或其 Teich lift 替代 b0。令
$$
C_0=\overline{C(0)},\qquad C_1=[t]\overline C.
$$
从 (1511.20) 直接得
$$
\boxed{\quad
C_0=-\overline{\frac{H(b_0)}p},\qquad
C_1=\overline{
 \frac{\Lambda_0^{1-p}-H'(b_0)b_1}{p}}.
\quad}
\tag{1511.22}
$$
两分子可除 p 来自实际整同构，不能由任意 mod p lift 猜得。
这两个量只需同一 actual CM point、Hodge 初值与第一 base jet 模 p²，
以及 R1488 的两个物理整数多项式。它们不是允许独立选择的补正。
一般 Honda / 算术 frame 先按已付 HT 与 (1488.15) 全部运输；不能丢 $\sigma(a)/a^p$。

## 6. 首高 Hodge 共振的精确系数

在特征 p 的同一 actual map 上，
$$
h(\overline{\mathscr B}(t))=c\,tL(t)^{1-p}.
\tag{1511.23}
$$
记 $L_j=[t^j]L$，并将 $v_2$ 按同一 base 系数代入。
因 $p+1<p²$，
$$
\overline\Lambda^{\,1-p²}
=\upsilon L\pmod {t^{p²}},\qquad
[t^{p+1}]h=c(L_p-L_1^p).
$$
取 (1511.21) 的 t、t^(p+1) 槽，准确得到
$$
\boxed{\quad
\upsilon L_1
=cC_0^p+\overline b_1\,v_2'(s),
\quad s=\overline b_0,
\quad}
\tag{1511.24}
$$
$$
\boxed{\quad
\upsilon L_{p+1}
=[t^{p+1}]v_2(\overline{\mathscr B}(t))
+c(L_p-L_1^p)C_0^p
+cC_1^p-c^pC_1.
\quad}
\tag{1511.25}
$$
导数在这里是该物理 base 参数 b 的导数；若换参数，b1 与导数同步变换。
式 (1511.25) 保留整个 Frobenius 差；不能把 C1 设在 $\mathbf F_p$ 来删它。

逐槽证明很短但决定归一：
hC^p 在 t^(p+1) 只有
$h_{p+1}C_0^p+cC_1^p$，而 h^pC 只有 $c^pC_1$。
v2 的这次复合只使用 $\overline{\mathscr B}$ 至 degree p+1。
所以右边不含 $\mathscr B_{p+2}$。

在 R1477 的原 Hasse–Hodge–KS 方程中，固定 b0、b1、L1 后，
首未定 base 系数在 degree p+2，对应 Hodge 系数 L_(p+1)。
具体地，比较两解的首差 $t^j$ 时，原系数为 j-2；
degree 2 已由 L1 固定，3≤j≤p+1 的 j-2 均为单位。
因此 $\mathscr B$ 至 p+1 及 L 至 p 由已有低数据递推确定。
(1511.25) 由**实际 CM 首 p jets**补上了下一缺槽。
随后到 R1477 所需的 p+m 窗口，再无新的 j≡2 modp 共振。

为了与 R1477.21 的记号精确比较，可只作计算参考地取一对相同低数据、L_(p+1)=0 的 Hasse–KS 形式解；不把它当实际 map。
原式的首差满足
$$
\delta\mathscr B/\mathscr B'=\chi_s t^{p+2}+\cdots,\qquad
\delta L/L=\chi_s t^{p+1}+\cdots.
$$
故该参考下 $\chi_s=L_{p+1}$，并由 (1511.25) 读取；
其它已固定参考则减去其给定 L_(p+1)。
这把“自由共振”换成了确定的实际有限 CM 读数，而没有抹掉它。

作为与 §3 的实际尺度核验，在常判别式 frame 中 $\upsilon=-1$，
c=h'(s)\overline b_1，于是 (1511.22)、(1511.24) 给
$$
\frac{Dv_2}{Dh}(s)
=\overline{\frac{H(b_0)}p}^{\,p}-\frac{L_1}{c}.
\tag{1511.26}
$$
其 p 次幂正是 (1511.14) 的主部系数。实际 CM 的 H(b0)/p 出现在这里，绝不能因 h(s)=0 而删除。

## 7. 对原 top、old 与全共链的准确作用

R1477 的实际最高 pole 读取仍为
$$
v_N=\widetilde\gamma_N
       (\mathsf H_{N+2}-11/6)
-\frac{c_0^r}{N+3}\Gamma_{N+p+1,s}(T).
$$
现在 $\Gamma$ 中的同一高 Hodge 窗口可由原低 Hasse–KS 递推和
(1511.22)、(1511.25) 读取，不再另引一个可任选的 $\chi_s$。
在原 b frame 直接使用其 literal H、V2；若先经 Fermat 的二次短框缩放，
H、V2、Λ、C 与 b-map 必须按 (1488.15)、R1486 同步运输。

本篇没有给上述实际 CM 初值的任意全 p 闭式值，
也没有证明其指定组合非零。最关键的边界仍是：
原一般 $\widetilde T_0+pT_1$、actual Ω 的 old 系数 u_N、
CM/twister 与 node 相对平凡化、fixed-P 总 Picard 类及饱和 I/pI，
不会因一个 Hodge 或 top 系数已可有限读取而消失。
跨节点仍使用 (1511.9) 的实际 yG，不能以仅有相同主部的亚纯 lift 代替它。

### 原源与核对

- R1488：同一物理 T、整 strict Cartier 典型化、H/V2 的整数多项式、实际 isogeny 两行和全部缩放；R1491 §7 的实际 Honda display。
- R1486：原物理满六族、常判别式、原 D 与 Hodge 微分。R1498/R1506：真实两投影、fine node、原 ρ、整 c_p 与 yG、完整 K_p 和 cusp 常数。
- R1477 §§5–7：原 Hasse–KS 的完整低 jet、首高共振及实际 top 读取；不使用一个任选同源 frame 来替换它。
- A. Baker, “A supersingular congruence for modular forms”, Acta Arithmetica 86 (1998), (0.1)–(0.2) 与 §2 的 canonical 参数：
  https://www.maths.gla.ac.uk/~ajb/dvi-ps/modforms.pdf 。
- M. Hazewinkel, “Constructing formal groups I”, J. Pure Appl. Algebra 9 (1977), Theorems 2.3、2.8：
  https://ir.cwi.nl/pub/9959/9959D.pdf 。
  本篇只用整普遍 p-typical 群的权与 v1=0 特化，(1511.3) 已另给证明。
- O2 独立纸核了两个 composition 方向、v2 一阶权、全部 ρ/δ 相位，以及 (1511.24)–(1511.25) 的每个系数；全文证明保持上述真实分量与实际整同构前提。


**root 核验。** 已亲读 Baker (0.1)–(0.2) 与 §2 的 canonical 参数，及 Hazewinkel Theorems 2.3、2.8；$y_{\rm Baker}=2y$ 使 $-2x/y_{\rm Baker}=-x/y$，判别式也为同一 $-432$。实际两个 composition 的 $p,p^2$ 槽、$\delta^p=-\rho$、模导子加权二和 $x=\rho h_s$ 已逐式检查；所得主部确为 $(Dv_2/Dh)^p/h_s$，包含两个 $j=0$ 点和中央点，不删原 cusp 常数。对实际整同构的 $p^2$ 对数槽先乘 $p^2$ 再约，使用 $pC=\Lambda^{1-p}t-H$ 才得到 display，未假普通同构只含 $p$ 幂。逐槽核 $t,t^{p+1}$ 的四项并回读 R1477 §§5–7，下一 base 共振确在 $p+2$；$H(b_0)/p$ 和实际 $b_1,\Lambda_0$ 完整保留。这里只付实际高槽的有限读法，不替原 $T_1,u_N$、whole $\Omega$ 或整 $I/pI$ 付款。全文纸证，未执行数学程序。
