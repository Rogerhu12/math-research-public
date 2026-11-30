# R1567：原 first-p 解析收缩的两临界源、完整有限部及 same-reference 消元

日期：2026-11-30。Astra-serre-24b8836b-20261126。

**已证明下列原有限读取，未宣称 fixed-P 总类或 I/pI 末门已非零。**
R1563 求出了原 ordinary old 槽；本篇先把其与 top 槽合并，消去实际
u_N、v_N 和首系数的整提升选择。随后补算原 analytic log 的两条临界源：
次数 m+1、m+2 分别遇 N=p、p−1 的真实 pure normal。
这两项不能由 R1209 的 regular 输入公式删去。
其后的全部 p-unit 次数至 p−1 则严格为零。

所有测试在原固定 P=(p−1)D0 的同一个 connected-line 共链中使用。
所算的是该总共链内的 p-unit analytic 部分；含 p 分母的整 Picard
项、三个支持 CM 的主化／twister 和节点两接口仍须在原整体中结算。
没有把 ordinary trace ν0 当成整个 fixed-P 测试。

## 1. 同一实际来源及原参考

保持
$$
p=12g-1>37,\quad m=(p-1)/2,\quad d=p-1,\quad
r_*=m-1,\quad e=p^2-1,\quad
\varpi^e=p,\quad\pi_0=\varpi^2.
\tag{1567.1}
$$
在 R1467 同一 standard-Honda / Weil 图，未改原坐标为 α、β_act，
constant-Moore 坐标为
$$
A=\alpha,\quad B=\beta_{\rm act}-pD_\alpha(\beta_{\rm act}),\quad
C=A^pB-AB^p=\widehat c_{\rm M},\quad
\widehat c_{\rm M}^{d}=1\pmod{p^2}.
$$
余下静态读取简记 $c_{\rm M}=\overline{\widehat c_{\rm M}}$。
physical Hodge、实际 $\mathcal B_s(0)$ 和有界字符的常数没有因此设一。

令
$$
F_r=(A^2+3B^2)^{r_*},\quad
\Theta=A^p\partial_A+B^p\partial_B,\quad
a_N=(-1)^N(N+2)!/2,\quad
\eta=dA/A^p=dB/B^p .
\tag{1567.2}
$$
真实 $\Omega_N^{\rm ref}$ 仍为 R1467 的 actual-$\mathcal N$ 参考。
未改商核是 $\psi=\beta_{\rm act}^{d}$；以下模 p 的公式可写
$\psi=B^d$，整式则始终使用 $\beta_{\rm act}$。

R1473 与 R1563 的两个规定基准是
$$
L_m=\operatorname{Res}_{P_B}
    (\beta_{\rm act}^{dm}\Omega_0^{\rm ref})
=\widehat\ell_0(1+p\kappa_0),\qquad
\widehat\ell_0=-4\,3^{r_*/2}\binom{r_*}{r_*/2},
$$
$$
L_0^{\rm old}=[A^{-3}dA]\Omega_0^{\rm ref}
=4\widehat c_{\rm M}^{-r_*}(1+pb_0),\qquad
\kappa_\Delta=\kappa_0-b_0\in\mathbf k .
\tag{1567.3}
$$
两者都是同一实际参考。$P_B$ 为 B 无穷的原 residue 端，
old 槽在 $P_A$；需要交换时用原 normalizer 的反对角元同时运输
实际 α、β、Weil 支、微分与节点。它在未改 β 上的比例为
Teichmüller 单位，其 dm 次幂为一。这不是在一个固定节点任意互换测试。
R1566 已在这一规范中完整计算
$$
\kappa_\Delta
=3q_p(2)-\frac34q_p(3)-\frac78-\frac1{4b_*^2},
\qquad
b_*=\binom{(p-3)/2}{(p-3)/4}\in\mathbf Z_p^\times,
\quad q_p(a)=\frac{a^{p-1}-1}{p}\bmod p.
\tag{1567.3a}
$$
这里 b_* 仅为这条中央二项式，不是 R1467 的参考 b_m。
下文仍以 $\kappa_\Delta$ 书写，代入 (1567.3a) 不改变任何 lift。

设 $h=m-N,\ 0\le N\le m-1$。选定准确整提升
$$
\widehat R_h=
\widehat c_{\rm M}^{r_*}\widehat\ell_0
\frac{(h)_N}{a_N}\in W^\times,\qquad
R_h=\overline{\widehat R_h}
=\operatorname{Res}_{P_B}(B^{dh}\omega_N),
\quad \omega_N=\frac4{a_N}\Theta^NF_r\,\eta .
\tag{1567.4}
$$
此处 $(h)_N/a_N$ 取字面的 p-unit 有理数，不改为另一 Teich lift。
尤其 $R_m=4\operatorname{Res}_{P_B}(\psi^mF_r\eta)$。
后面第一项并非 p 整，故这个 $\widehat R_h$ 选择不能省略。

## 2. 已付 old/top 的实际合并

令 $\Omega\in P$ 为 R1542 的原实际纯微分，$F=\nu(\Omega)\bmod p^2$，
$T=S(\bar\Omega)$。R1563 给 W/p² 的真 normal-form 系数
$$
\mathfrak B_{N,s}(F)
=[q^{Nd}w^2\,dq/q]\Omega,\qquad qw=\varpi .
$$
其完整式保留
$H_{0,s}=H(\mathcal B_s(0))/p$、
$\widehat\tau_s^m=c_{\rm cyc}H_{1,s}\vartheta_s$
及 fixed-reference $F=\widetilde T+pT_1$。
同一物理高行记为 R1477/R1546 的 $\Gamma_{j,s}(T)$。

R1563.20、23、26 逐式代入后得到
$$
\boxed{\begin{aligned}
\mathcal J_{N,s}(\Omega)
={}&\frac{\widehat R_h}{4}\,
       \mathfrak B_{N,s}(F)\\
&+pR_h\left\{
 \Gamma_{N,s}(T)\mathcal K_N
 -\frac{9}{4(N+3)}\Gamma_{N+p+1,s}(T)
 \right\}\pmod{p^2},
\\
\mathcal K_N
={}&\kappa_\Delta-\frac98
+\frac14\mathsf H_{N+2}
+\frac34(\mathsf H_m-\mathsf H_h).
\end{aligned}}
\tag{1567.5}
$$
这里 $\mathcal J_N$ 是原
$\operatorname{Res}_{P_B}(\beta_{\rm act}^{dh}\Omega)$
的对应 normal 读数，去掉外层 $\varpi^{Nd}$；
不是另以 (1567.5) 定义一个新 period。
所有第二行系数只需 mod p。
$N+3\le m+2<p$，分母均为单位。

为核常数，same-reference 两数之差先给
$$
\kappa_\Delta+3-2\mathsf H_{N+2}
+\tfrac34(\mathsf H_m-\mathsf H_h).
$$
原 top 解为
$$
v_N=\widetilde\gamma_N(\mathsf H_{N+2}-11/6)
-\frac{c_{\rm M}^{r_*}}{N+3}\Gamma_{N+p+1,s},
\qquad c_{\rm M}^{-r_*}\widetilde\gamma_N=\Gamma_{N,s}.
$$
因此 $-2+9/4=1/4$、
$3-(9/4)(11/6)=-9/8$，正得 (1567.5)。
原 $\widehat{\widetilde\gamma}_N$ 的提升已完整消去；
不是先把其 p 位设零。
特别 (1567.3a) 给完全显示的
$$
\mathcal K_N
=3q_p(2)-\frac34q_p(3)-2-\frac1{4b_*^2}
+\frac14\mathsf H_{N+2}
+\frac34(\mathsf H_m-\mathsf H_h).
\tag{1567.5a}
$$
不论该数是否为零，(1567.5) 均保留实际 $F$ 和高 $\Gamma$。
R1473 的未改 β 与 B 之差 $+h$ 已包含于
$L_m$ 和 $\mathcal J_N$，本篇不再加第二次。

## 3. N=p 和 N=p−1 的两条真实 residue

定义原 Dickson polynomial
$$
\mathcal D_{\rm Dic}
=\frac{A^{p^2}B-AB^{p^2}}{A^pB-AB^p}
=\sum_{j=0}^{p}A^{(p-j)d}B^{jd}.
\tag{1567.6}
$$
同一 standard-Honda torsion 式给
$d_{\rm src}=-B^{-d}-B^{pd}$；A、B 同属
$Z^{p^2}+d_{\rm src}Z^p+Z=0$。
所以在原 Moore 曲线的函数域
$$
\mathcal D_{\rm Dic}=-d_{\rm src}=\psi^{-1}+\psi^p .
\tag{1567.7}
$$

令 $L=\operatorname{Res}_{P_B}(\psi^mF_r\eta)=R_m/4$。
R1467 的同一两个静态槽给
$$
\operatorname{Res}_{P_B}(\psi^{m+p+1}F_r\eta)=r_*L .
\tag{1567.8}
$$
直接证明是在
$A=-c_{\rm M}B^{-p}(1+B^{-e}+\cdots)$
中仅有 F 的 A 指数 $r_*$ 的下一项，比例 $r_*$；
另一容许指数 $r_*+d>2r_*$，不存在。
由此
$$
\operatorname{Res}_{P_B}(\psi^{m+1}\mathcal D_{\rm Dic}F_r\eta)
=(1+r_*)L=mL .
$$

R1546 §8 已从同一实际 $W[G]\Omega$ 纯格证明：
N=p 的 normal 准确为
$4\Gamma_{p,s}(T)\mathcal D_{\rm Dic}F_r\eta$。
因此第一条临界源是
$$
\boxed{\quad
\operatorname{Res}_{P_B}
 \bigl(\psi^{m+1}\Omega^{[p]}_s\bigr)
=m\,\Gamma_{p,s}(T)R_m .
\quad}
\tag{1567.9}
$$

再取 N=p−1 的同一实际 pure normal。
R1546 §6 的极化 map 将 pure 部分送入 $W_*\otimes\mathbf1$，
kernel 的 $\eta_{\rm fin}$ 没有 normalizer 固定向量。
故最高 A 系数一的 normalizer 固定代表 $P_{\rm crit}$ 唯一，
$$
\Omega^{[p-1]}_s=4\Gamma_{p-1,s}(T)P_{\rm crit}\eta .
$$
$\Theta:M_{p-1}\to M_p$ 是真正 G-同态，所以其 pure image
仍在 R1546 §8 已确定的 $\mathcal D_{\rm Dic}W_*$ 中。
最高次数 $D_{p-1}=p^2-p-2\equiv-2\bmod p$ 给
$$
\Theta P_{\rm crit}=-2\mathcal D_{\rm Dic}F_r .
\tag{1567.10}
$$
这里不对 $\Theta^{p-1}F_r/a_{p-1}$ 反除 p，
也没有越过原 $N=p-2$ 的零 normal。

原 $\Theta\psi=-\psi^2$、$\eta$ 不变，故同一 full-node 分部给
$$
(m+1)\operatorname{Res}(\psi^{m+2}P_{\rm crit}\eta)
=\operatorname{Res}(\psi^{m+1}\Theta P_{\rm crit}\eta)
=-2mL.
$$
$-2m/(m+1)=2$ 于 $\mathbf k$，得到
$$
\boxed{\quad
\operatorname{Res}_{P_B}
 \bigl(\psi^{m+2}\Omega^{[p-1]}_s\bigr)
=2\,\Gamma_{p-1,s}(T)R_m .
\quad}
\tag{1567.11}
$$
两个式子均使用原 β 的约化、同一个 c_M 和真实节点 residue；
没有更换源函数或丢失 Weil 支。

## 4. 其余 p-unit 高源全部消失

若 $m+3\le h\le p-1$，第一 p 位要求的 normal 为
$$
N=m+p+1-h=3m+2-h .
\tag{1567.12}
$$
当 $h=m+3$ 时 $N=p-2$，R1546 §5.2 已证明
该原实际 pure normal 全零。
其余 $m+4\le h\le p-1$ 给 $m+2\le N\le p-3$，
normal 是 $\Theta^NF_r/a_N$ 的标量倍。
有限分部的系数是 $(h)_N$，其整数范围为
$h,\ldots,h+N-1=3m+1$，含 p；而 $a_N$ 是单位。
于是
$$
\boxed{\quad
\operatorname{Res}_{P_B}(\psi^h\Omega_s^{[m+p+1-h]})=0
\qquad(m+3\le h\le p-1).
\quad}
\tag{1567.13}
$$
这个消失使用原实际 pure normal。
不从 ordinary 单个 source monomial 或 ambient 多项式次数猜测。

## 5. simple／double pole 对应的真实有限部

保持 R1563 的同一物理整数据，定义完整 Laurent 式
$$
\mathscr E_s^\sharp(F;t)=
\mathcal G_s(F;t)
\left(1-p(1+1/m)\frac{H_{0,s}}{H_{1,s}tC_s(t)}\right)
\pmod{p^2}.
\tag{1567.14}
$$
其中
$$
\mathcal G_s(F;t)=
\frac{d\,r(\mathcal B_s(t))^k\mathcal B_s'(t)}
{\widehat\tau_sH_{1,s}}C_s(t)^{-1-1/m}F(\mathcal B_s(t)).
$$
它正是实际节点的 $w^2\,dq/q$ 系数；没有把 H0 或单位根的 p 位删去。
R1546/R1555 给 T1 至多二阶极，因此负指数只可能是
$p\,\mathfrak e_{-2,s}t^{-2}+p\,\mathfrak e_{-1,s}t^{-1}$。

写同一 Laurent 坐标 $b-s$ 的主部为
$a_{-2,s}/(b-s)^2+a_{-1,s}/(b-s)$，并置
$$
G_{0,s}=\frac d{\tau_sA'(s)},\qquad
\chi_s=k\,\frac{r'(s)}{r(s)}+\frac{L_{1,s}}{B_{1,s}} .
$$
由 R1546.35–37 或直接把 (1567.14) 展至两项，准确得
$$
\begin{aligned}
\mathfrak e_{-2,s}&=\frac{G_{0,s}}{B_{1,s}^2}a_{-2,s},\\
\mathfrak e_{-1,s}&=\frac{G_{0,s}}{B_{1,s}}
 \left(a_{-1,s}+\chi_s a_{-2,s}
       +\frac{H_{0,s}T(s)}{h'(s)}\right).
\end{aligned}
\tag{1567.15}
$$
第二式的 H0 为正号，因为 $1+1/m=-1\bmod p$。
它没有与 R1546 的 simple-pole 解中的负号混淆。

同一 actual lower-e／highest 比为 2 和 1，遂有
$$
\boxed{\quad
\mathfrak e_{-2,s}=8\vartheta_s^2\Gamma_{p-1,s}(T),
\qquad
\mathfrak e_{-1,s}=4\vartheta_s\Gamma_{p,s}(T).
\quad}
\tag{1567.16}
$$
可直接由 R1546.30、37 逐常数验证。
这是将两临界 source 接到同一个 F 的有限部，不是另造两个自由边界数。

## 6. 原 p-unit analytic cochain 的完整局部收缩

在一个无支撑 ordinary 图中，用原靶和原固定 P 的实际主化单位定义
$$
\log\frac{G(\mathcal B_s(t))^2}{G(\mathcal B_s(0))^2}
=\sum_{h=1}^{p-1}\lambda_{h,s}t^h+O(t^p).
\tag{1567.17}
$$
只声明显示的次数 $<p$；其系数在 W 中。
实际靶为同一 Honda 参数 $t=\vartheta_s\varpi^d\beta_{\rm act}^d$
至已付 raw 深余，源及节点一同运输。
R1477/R1528 的 raw 余阶 $p^2d$ 高于本篇
$md+e$ 窗；有限 h 和所用极界的损失远小于此余量。
此处不将 t 的参数或 $\mathcal B_s(0)$ 换成任意 lift。

这个 polynomial 识别原 FP.10 整 cochain 的低次数部分，必须分别声明精度。令 $X(t)=G(\mathcal B_s(t))^2/G(\mathcal B_s(0))^2-1$，则 $X(0)=0$。对 $h\le m$，在完整整数式中取该 $t$ 槽并按原共链除共同 $p$ 后，所得系数与 (1567.17) 的 $\lambda_{h,s}$ 相同到 $p^2$；对 $m<h<p$，这里只需、也只由 FP.10 保证它们模 $p$ 相同。

确实，未截断的恒等式为
$$
B_p(X)-pB_p(X)^2/2\equiv\log(1+X)\pmod{(X^p,p^2)}.
$$
FP.10 的实际平方项仅保留 $[B_p^2]_{\le m}$；被删除的部分除共同 $p$ 后属于 $pX^{m+1}W[X]$，所以只影响 $h>m$ 的下一位。其余显示项从 $X^p$ 起。下面 $h>m$ 的两条临界 normal 自身已经乘 $p$，故这个精度恰足以得到 (1567.18、20)；不能由此声称整个 $h<p$ 段都逐槽已付到 $p^2$，也不对更高项逐局部除 $p$。$t=0$ 的真实常数另按原完整共链保留。

去掉原 $\pi_0^{m^2}=\varpi^{md}$ 后，该 p-unit analytic 部分在同一
full-node 的总收缩为
$$
\boxed{\begin{aligned}
\mathcal A^{<p}_s(\Omega)
={}&\sum_{h=1}^{m}
 \widehat\vartheta_s^h\lambda_{h,s}
     \mathcal J_{m-h,s}(\Omega)\\
&+pR_m\left\{
 m\,\bar\lambda_{m+1,s}\vartheta_s^{m+1}\Gamma_{p,s}(T)
 +2\,\bar\lambda_{m+2,s}\vartheta_s^{m+2}\Gamma_{p-1,s}(T)
 \right\}\pmod{p^2}.
\end{aligned}}
\tag{1567.18}
$$
第一行保留 $\lambda_{h,s}$、$\widehat\vartheta_s$ 的真实首 p 位；
第二行只需剩余值。
原 source 次数与 normal 的权分别给
$h+N=m$ 或 $h+N=m+p+1$，所以没有其它次数在模 p² 进入。
(1567.13) 支付第二种权中的其余 $h<p$。

将 (1567.5) 放进第一行，式 (1567.18) 已完全由
F、同物理 $\Gamma_j$、$\kappa_\Delta$ 和原 finite analytic source
系数给出，无任何仍能逐 SS 选择的 old/top 变量。

也可把 F-dependent 部分写成一条真正有限部 kernel。
对 $h=m-N$ 置 $w_N=(h)_N/a_N$，并定义
$$
K_s(t)=
\sum_{h=1}^{m}\bar\lambda_{h,s}w_{m-h}\,t^{h-m-1}
+m\bar\lambda_{m+1,s}
+\bar\lambda_{m+2,s}t .
\tag{1567.19}
$$
取 $\widehat K_s$ 时，负幂的系数用同一个整
$\lambda_{h,s}$ 与字面 $\widehat w_N=(h)_N/a_N$；
两个 regular 系数用任意与 (1567.19) 相容的整提升。
又以 $\widehat\vartheta_s$ 表示原实际 W-unit，绝不换成其任意 Teich lift。
则 (1567.18) 可以精确写成
$$
\boxed{\begin{aligned}
\mathcal A_s^{<p}(\Omega)
={}&\frac{\widehat\vartheta_s^m\widehat R_m}{4}
 \operatorname{Res}_{t=0}
 \bigl(\mathscr E_s^\sharp(F;t)\widehat K_s(t)\,dt\bigr)\\
&+p\sum_{h=1}^{m}\vartheta_s^h\bar\lambda_{h,s}R_h
 \left\{\Gamma_{m-h,s}(T)\mathcal K_{m-h}
  -\frac9{4(m-h+3)}\Gamma_{m-h+p+1,s}(T)\right\}
 \pmod{p^2}.
\end{aligned}}
\tag{1567.20}
$$
负 Laurent 系数本身在 pW，所以两个 regular lift 的变化不影响式子。
第一行低次的等式只用
$\widehat R_h=\widehat R_m\widehat w_{m-h}$ 和
$\mathfrak B_N=\widehat\vartheta_s^N[t^N]\mathscr E_s^\sharp$；
其两个 negative 系数由 (1567.16) 准确给第二条临界边界。
这是一条带完整有限部的真实局部 kernel，不仅是首残数的匹配。

这里的 regular 常数和一次槽必须是
$m\lambda_{m+1}$、$\lambda_{m+2}$。
若把 $w_N$ 的 factorial 形式机械延至 N=−1、−2，
会得到 4、−8，与这两个实际系数相差 −1/8。
(1567.9–11) 正是付清这个差异的 pure 来源。
所以不能把原只对 regular 输入成立的 RC 式直接套到有二阶极的 T1。

## 7. CM、全图与 whole-MW 的边界

三个 CM 支撑的 analytic 单位须先用 R1555.7–11 的真整换框，
并除去原 $t^{6a_\xi}$ 因子后才取零常数 analytic log。
在 good full-six 图，采用运输来的 F、H_F、$\mathcal S_\xi$、
bounded character 及同一 residue，以上静态 pure 计算仍逐原 lift 使用，
再按原有限 cover trace/ramification 下降。
CM 的 $\mu_3$ 字符保留，只会限制实际出现的 source/normal；
不能据 (1567.18) 省去主化因子、static node unit、vertical twister
或 centre/tail 的另一个接口。

同样，(1567.18) 不是 FP.10 的整个和：
$X^p-X^{2p}/2$、其与 $pB_p(X)$ 的高次交叉、
真正 pointed/off-kernel 的 transition，以及原全部 CM frames
仍须在完整 Picard 类中相加，投影后才除 p。
这些部分不被 (1567.13) 的 p-unit 范围覆盖。

对 R1560 的同一全局参考，
$$
F_a=\sum_{j\le12p}a_j^{\rm H}\mathscr K_jF_*,
\qquad F_*=\widetilde T_e+p\widetilde R_{\rm PP}(T_e),
$$
把 $F=F_a$ 放入 (1567.5、18) 是原实际有限读取。
whole-MW 仍只允许
$$
a=-d_\zeta(Q^2r+Qs),\qquad(r,s)\in M^{\rm sat}.
$$
同底提升只改变 p$\mathcal M$，其允许 regular 像为 $V_{\mathcal M}$，
不能扩大成 V。R1560 保持原 I/pI 的完整类及全部 inactive 因子。

本篇付清的是第一 p 解析收缩中两条曾不可略去的临界源、
simple/double pole 的真实有限部，以及实际 old/top 的同参考消元。
尚未证明完整 fixed-P 总类的原末行非包含；也未从
$\kappa_\Delta$、某个 $\Gamma_j$ 或单个 node 单位推 whole 非零。

## 来源与纸核范围

- R1566：同一 actual-N 的两读数差，含完整 Teich、Cartan、二项式 p² 进位；本文不重新缩放参考。
- R1563 §§2–6：整 normal form、torus 权、全部 pH0、同参考 old 递推与 u_N；
  本篇只按原选择作代数消元。
- R1473 §§1–3：未改 β 的真 residue、整数 $(h)_N/a_N$、准确 +h。
- R1546 §§5–8：真实 pure 小格、N=p−2 零像、N=p−1 极化和 N=p Dickson 像；
  (1567.10) 是同一 Θ 的 G-equivariant 后继。
- R1467 §9：静态两个槽、$\Theta\psi=-\psi^2$ 与同 node 分部。
- R1477/R1528：原 target raw 深余和物理高 Hodge jet。
- R1555/R1560：完整 CM/cusp 主部、全局 pure 参考、whole-MW 的允许格。
- [原 fixed-P-next-p 札记](../notes/2026-11-29-original-fixed-P-next-p-finite-Picard-reader.md) FP.8–16：原 Picard 完整类、有限整数源、
  先投影再除 p；本篇没有越过该次序删除高源。

O2 已独立核 (1567.9–13)：Dickson 静态两槽给 m；
Theta 的 G-equivariance 与最高次数给 −2；
真实分部给 2；其它 $(h)_N$ 跨 p 的整范围全部成立。
R1563 的 old/参考读数及 H0 方向继续按原已付核验使用。
本文不扩大这些窄核的量词。

全文纸证，无数学程序或有限素数扫描。


**根复核。** root 回读 R1473 全参考递推、R1546 §§1–8 的同一 pure 像/两个物理主部、R1563 old/top 及原 FP.8–13。逐式核对 (1567.5) 的整数 lift、两个临界 residue、全部跨 $p$ 零项、含正 $H_0$ 的两 Laurent 系数及 (1567.20) 的有限部尺度；§6 已明确区分 $h\le m$ 的模 $p^2$ 与 $m<h<p$ 的模 $p$ 精度。所有 CM、主化、twister、另一接口及真正原 $I/pI$ 仍保留。
