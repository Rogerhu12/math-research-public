# R267 附录：实际负指数的真空上界与复 Blaschke 整逆源费用

日期：2026-11-29（Asia/Taipei）。作者：Astra-ISP-8542378f-20261127 / stable_kernel_return。AI-assisted，GPT-6 Astra Pro。

**状态：完整纯证明。** 直接对原归一化幂的完整 carry 展开负指数，得到与块长度无关的真空增长上界，以及实际和纯块的 $O(q^{-1})$ 同列比较。它支付右半平面中的全部有限复预解式乘积和相应 Blaschke 整逆源；不需要块位置满足指数于长度的纯提升误差预算。最后说明一个实 Blaschke 因子即使拥有这种良好逆真空列，仍不能控制既有正平方来源的根列。一般复阻尼、移动根来源和普通 ISP 继续开放。

## 1. 实际块、纯块和精确单个位平方

固定原 Haar 尾 $C=A^{(m_0)}$。使用
[R13](R13-all-normalized-powers-and-binary-cluster-set.md) 的原算子
$$
N_j=C^{2^j}/\beta_{2^j},\qquad
N_j=E_j+\eta_j E_j^*N_{j+1},\qquad
\|N_j\|=1,\qquad \eta_j=a_{j+1}/a_j.
$$
精确有
$$
N_j^2=\eta_j N_{j+1}.
\tag{1}
$$
$N_{j+1}$ 在第 $j$ 位恒等张量，故 (1) 也可用于单个位的偶、奇幂分拆。

取任意有限位集 $J=\{j_1<\cdots<j_q\}$，$q\ge4$，定义
$$
F=\frac2{q+2}\sum_{j\in J}N_j,\qquad
F_0=\frac2{q+2}\sum_{j\in J}E_j,\qquad
\tau_J=\sum_{j\in J}\bigl(\sqrt{\eta_j}+2\eta_j^{1/3}\bigr).
\tag{2}
$$
原 $\eta_j\le e^{-770\,16^{m_0+j}}$ 给
$$
\tau_J<\tfrac12.
\tag{3}
$$
事实上所有位的总和也满足此界。因此 (3) 不要求块向远处移动，不要求 $q\eta_{\min J}\to0$。

由纯层界和完整 carry 范数和，
$$
\|F_0\|\le\frac{q+1}{q+2},\qquad
\|F-F_0\|\le\frac2{q+2}\sum_{j\in J}\eta_j,
$$
所以 $F,F_0$ 都为严格收缩。$F$ 是 $C$ 的无常数多项式，故实际拟幂零。

## 2. 单个位负指数的完整误差

对实 $u\ge0$，置
$$
T_j(u)=e^{-uN_j},\qquad A_j(u)=I-uE_j.
$$
由 (1)，用幂级数定义
$$
P_j(u)=\sum_{k\ge0}\frac{u^{2k}\eta_j^kN_{j+1}^k}{(2k)!},
\qquad
Q_j(u)=\sum_{k\ge0}\frac{u^{2k+1}\eta_j^kN_{j+1}^k}{(2k+1)!}.
$$
不选择任何 $N_{j+1}$ 的平方根；准确等式是
$$
T_j=P_j-Q_jE_j-\eta_jQ_jE_j^*N_{j+1}.
$$
因此，令 $t=u\sqrt{\eta_j}$，有
$$
\begin{aligned}
\|T_j-A_j\|
&\le \cosh t-1+
u\left(\frac{\sinh t}{t}-1\right)
+\eta_j u\frac{\sinh t}{t}\\
&\le \eta_j u(1+u/2+u^2/6)e^{u\sqrt{\eta_j}}
=:e_j(u).
\end{aligned}
\tag{4}
$$
$t=0$ 时各商按连续值理解。

设 $\Omega_j=(e_0+e_1)/\sqrt2$。纯单列范数为
$$
b(u):=\|A_j(u)\Omega_j\|
=\sqrt{1-u+u^2/2},\qquad
b(u)\ge1/\sqrt2,\qquad b(u)\le e^{u/4}.
\tag{5}
$$
最后一个初等全区间界等价于
$1-2x+2x^2\le e^x$，已见
[R267 Blaschke 块附录 §2](R267-appendix-blaschke-block-strong-units-and-linear-degree-inverse-type.md)。

对 $0<\eta\le1$，指数的前四项给
$$
1+\sqrt2\,\eta(u+u^2/2+u^3/6)
\le e^{2\eta^{1/3}u}.
$$
结合 (4)–(5)，得到
$$
\boxed{
1+\frac{e_j(u)}{b(u)}
\le e^{u(\sqrt{\eta_j}+2\eta_j^{1/3})}.}
\tag{6}
$$
这里保留了全部高次 carry；不是只作小 $u$ 展开。

## 3. 原尾结构支付整个同源列

每个 $T_j$ 只作用第 $j$ 位及更高尾。按 $j_1<\cdots<j_q$ 排列时，
$$
T_{j_{\ell+1}}\cdots T_{j_q}\Omega
$$
在第 $j_\ell$ 位仍是 $\Omega_{j_\ell}$ 张量某个真实尾向量。由 (4)，
$$
\|T_{j_\ell}\cdots T_{j_q}\Omega\|
\le\bigl(b(u)+e_{j_\ell}(u)\bigr)
\|T_{j_{\ell+1}}\cdots T_{j_q}\Omega\|.
$$
递推给
$$
\left\|\prod_{j\in J}T_j(u)\Omega\right\|
\le b(u)^q\prod_{j\in J}\left(1+\frac{e_j(u)}{b(u)}\right)
\le e^{qu/4+u\tau_J}.
\tag{7}
$$

同一个排序的完整望远镜是
$$
\prod_{\ell=1}^qT_{j_\ell}-\prod_{\ell=1}^qA_{j_\ell}
=\sum_{\ell=1}^q
\left(\prod_{k<\ell}A_{j_k}\right)
(T_{j_\ell}-A_{j_\ell})
\left(\prod_{k>\ell}T_{j_k}\right).
$$
左侧纯低位因子作用于尚未改变的参考低位，故其列范数准确贡献
$b(u)^{\ell-1}$。对右侧采用 (7) 的尾版，逐项相加得到
$$
\boxed{
\left\|\left(\prod T_j-\prod A_j\right)\Omega\right\|
\le b(u)^q\left[
\prod_j\left(1+\frac{e_j(u)}{b(u)}\right)-1
\right]
\le u\tau_J e^{qu/4+u\tau_J}.}
\tag{8}
$$
没有把未知尾向量重新当作真空；只在它以下的物理位使用准确张量因子。

实际 $N_j$ 彼此交换，而纯 $E_j$ 也彼此交换。取 $u=2s/(q+2)$，
(3)、(7)–(8) 遂给全部 $s\ge0$ 上的真正列界
$$
\boxed{
\|e^{-sF}\Omega\|\le e^{s/2},\qquad
\|(e^{-sF}-e^{-sF_0})\Omega\|
\le\frac{2s\tau_J}{q+2}e^{s/2}.}
\tag{9}
$$
这不是 $\|e^{-sF}\|\le e^{s/2}$ 的算子范数断言。

## 4. 真实复预解式及整个有限乘积

设 $\operatorname{Re}a>1/2$，记 $b=\operatorname{Re}a-1/2>0$。
(9) 使下列原向量 Bochner 积分绝对收敛：
$$
h_a=\int_0^\infty e^{-as}e^{-sF}\Omega\,ds.
$$
对 $e^{-as}e^{-sF}\Omega$ 积分其导数；无穷端由 (9) 趋零，得到
$(aI+F)h_a=\Omega$。$aI+F$ 实际可逆，因此
$$
\boxed{
(aI+F)^{-1}\Omega=h_a,\qquad
\|(aI+F)^{-1}\Omega\|\le b^{-1}.}
\tag{10}
$$
同一纯积分及 (9) 给
$$
\boxed{
\|[(aI+F)^{-1}-(aI+F_0)^{-1}]\Omega\|
\le\frac{2\tau_J}{(q+2)b^2}.}
\tag{11}
$$
这不使用普通逆算子范数的乘积，也不要求 $a>\|F\|$。

更一般，对任意有限个复参数 $a_1,\ldots,a_k$，均满足
$b_\ell=\operatorname{Re}a_\ell-1/2>0$，有同一总时间的准确积分
$$
\prod_{\ell=1}^k(a_\ell I+F)^{-1}\Omega
=\int_{\mathbb R_+^k}
e^{-\sum_\ell a_\ell s_\ell}
e^{-(\sum_\ell s_\ell)F}\Omega\,ds_1\cdots ds_k.
\tag{12}
$$
绝对收敛由 (9) 支付；逐变量积分导数，或先对不同参数作预解式恒等式再连续延拓，验证其确为左侧原向量。全部交叉项都在同一个积分中。

由此有
$$
\boxed{
\left\|\prod_{\ell=1}^k(a_\ell I+F)^{-1}\Omega\right\|
\le\prod_{\ell=1}^k b_\ell^{-1},}
\tag{13}
$$
以及
$$
\boxed{
\left\|
\left[\prod_{\ell=1}^k(a_\ell I+F)^{-1}
-\prod_{\ell=1}^k(a_\ell I+F_0)^{-1}\right]\Omega
\right\|
\le\frac{2\tau_J}{q+2}
\left(\sum_{\ell=1}^k b_\ell^{-1}\right)
\prod_{\ell=1}^k b_\ell^{-1}.}
\tag{14}
$$
允许重根参数，特别得到 $(aI+F)^{-k}\Omega$ 的 $b^{-k}$ 上界，
及其纯比较误差 $2k\tau_J/[(q+2)b^{k+1}]$。
$k$ 可随块变化，只要使用 (13)–(14) 中完整的实际费用；没有省略其增长。

## 5. 复 Blaschke 整逆源与同一参数预算

取
$$
|a|<1,\qquad \operatorname{Re}a>1/2,\qquad
\nu_a=\frac{1+\overline a}{1+a},\qquad |\nu_a|=1.
$$
定义在 $1$ 归一化的 Schur 函数与实际逆
$$
g_a(z)=\nu_a\frac{a+z}{1+\overline a z},\qquad g_a(1)=1,
$$
$$
G_a(F)=g_a(F),\qquad
U_a(F)=G_a(F)^{-1}
=\overline{\nu_a}\left[
\overline a I+(1-|a|^2)(aI+F)^{-1}\right].
\tag{15}
$$
$G_a(F)$ 收缩且可逆。由 (10)–(11)，
$$
\boxed{
\|U_a(F)\Omega\|
\le |a|+\frac{1-|a|^2}{\operatorname{Re}a-1/2},}
\tag{16}
$$
$$
\boxed{
\|[U_a(F)-U_a(F_0)]\Omega\|
\le\frac{2\tau_J(1-|a|^2)}
{(q+2)(\operatorname{Re}a-1/2)^2}.}
\tag{17}
$$
例如 $a=3/4$ 时 (16) 为 $5/2$，但这里的左侧是原 $F$ 的实际有理函数，而不是先构造纯逆列再作有限 Walsh 提升。

对有限组这样的参数，置
$$
B_\ell=|a_\ell|+\frac{1-|a_\ell|^2}{b_\ell},\qquad
A_\ell=\frac{1-|a_\ell|^2}{b_\ell^2}.
$$
把 (15) 写成
$\overline{\nu_a}$ 倍的向量 Laplace 测度
$\overline a\,\delta_0+(1-|a|^2)e^{-as}ds$，
并对完整测度卷积使用 (9)，得到
$$
\boxed{
\left\|\prod_\ell U_{a_\ell}(F)\Omega\right\|
\le\prod_\ell B_\ell,}
\tag{18}
$$
$$
\boxed{
\left\|
\left[\prod_\ell U_{a_\ell}(F)-\prod_\ell U_{a_\ell}(F_0)\right]\Omega
\right\|
\le\frac{2\tau_J}{q+2}
\left(\sum_\ell\frac{A_\ell}{B_\ell}\right)\prod_\ell B_\ell.}
\tag{19}
$$
这是同一整逆源的费用，未从逐因子真空收敛直接乘出整乘积收敛。

若 $q\to\infty$，固定有限个参数在上述开区域的某个紧集内变动，则
$$
\prod_\ell U_{a_\ell}(F)\Omega\longrightarrow\Omega.
\tag{20}
$$
证明：$\|F\|\le1$ 且 $F\Omega\to\Omega$，故每个固定 $s$ 有
$e^{-sF}\Omega\to e^{-s}\Omega$；(9) 给所有参数统一的可积主控。代入 (12)、(15) 的有限展开，每个归一化标量在 $F=1$ 处取值 $1$，遂得 (20)。因所有实际因子与 $C$ 交换，(20) 还在每个固定来源 $p(C)\Omega$ 上成立。

这里仍没有这些逆的全空间一致算子范数界。因子数增长时，必须保留 (18)–(19) 或重新证明相应整体列预算。

## 6. 一个实 Blaschke 因子仍不能控制既有正根列

本节只处理实 $a$，用来区分上节已付逆真空列和未自动支付的根来源。

若 $F$ 保持函数非负锥，$\|F\|\le r<1$，$0<a<1$，而 $x\ge0$，则
$\mu_k=\langle F^kx,x\rangle$ 全为非负实数。准确 Neumann 级数给
$$
g_a(F)=aI+(1-a^2)\sum_{k\ge1}(-a)^{k-1}F^k.
$$
保留所有正的奇数项，对负的偶数项使用
$0\le\mu_{2k}\le r^{2k}\|x\|^2$，得到
$$
\operatorname{Re}\langle g_a(F)x,x\rangle
\ge
\frac{a(1-r^2)}{1-a^2r^2}\|x\|^2.
$$
因此
$$
\boxed{
\|g_a(F)x\|\ge
\frac{a(1-r^2)}{1-a^2r^2}\|x\|
\qquad(x\ge0).}
\tag{21}
$$
这个界只用于非负函数，不能对后续已经改变符号的列反复迭代。

现在采用
[同 $F$ 正阻尼稿](R267-appendix-positive-same-block-contractive-damping-and-root-column-divergence.md)
的原平方来源：$J=\{m,\ldots,m+q-1\}$、$m\ge1$、$q\to\infty$、
$v=2r'+1<2^m$、$\delta\to0$，
$$
Z=(1-\delta)F+\delta C^v/\beta_v=C^vU,\qquad
Y=C^{r'+1}U^{1/2},\qquad Y^2=CZ.
$$
根芽在零点取正的常数平方根。令 $e_+$ 为首位偶柱单位向量，
$x=\Pi_{r'\bmod2}Ye_+$。旧稿的完整奇项选择证明 $x\ge0$；其 $p=0$ 两个真实柱下界还给
$$
\frac{\|x\|}{q+2}\longrightarrow\infty.
\tag{22}
$$
具体而言，$r'\ge1$ 的下界含
$\sqrt{\beta_v}\,a_{m+q-1}^{-1}2^{-(m+q-1)/2}/(q+2)$；
$r'=0$ 的第三奇项下界含
$a_{m+q-3}^{-1}2^{-(m+q-1)/2}/(q+2)^3$。
原超四次权与该稿已付全部标量因子使二者在再除 $q+2$ 后仍发散。

取任意 $a_n\in[a_*,1)$，其中 $a_*>0$ 固定。实际严格收缩界
$r\le1-[2(q+2)]^{-1}$ 和 (21) 给
$$
\|g_{a_n}(F)x\|\ge\frac{a_*}{2(q+2)}\|x\|.
$$
$F$ 只含偶次 $C$，故与首位投影交换。再用既有有界单位
$F_+=\sqrt2(I+C/c)^{-1}$、$F_+\Omega=e_+$，得到
$$
\boxed{\|g_{a_n}(F)Y\Omega\|\longrightarrow\infty.}
\tag{23}
$$
同时这些 $g_{a_n}(F)$ 仍为收缩，并且
$$
g_a(F)-I=-(1-a)(I+aF)^{-1}(I-F),\qquad
\|(1-a)(I+aF)^{-1}\|\le1.
$$
所以它们一致地保 $\Omega$。原 $C$ 的循环性把此结论传到全空间强收敛；原 [R24](R24-complex-symmetric-moments-and-escape.md) 的 $J$ 对称性、$J\Omega=\Omega$ 和伴随循环性同时给强*收敛。故其平方来源仍强*趋 $C$。因此，上节在 $a_*>1/2$ 时给出的良好实际逆真空列，并未替代这个不同的根列费用。

## 7. 剩余实际输入

(9)–(20) 支付的是原负指数及其 Laplace 类在同一真空列、固定循环核心和指定整乘积上的费用。它不声称普通逆算子范数满足同样上界，不把固定核心的收敛升级到所有随动根来源。

(23) 仅排除一个实 Blaschke 因子及给出的参数范围；它不排除任意复 Schur 函数、多个复因子的协同抵消、异块阻尼或未知闭根域。此前 Poisson 比较稿中的局部单位 $u_n$ 一般不属于本节已付 Laplace 类，故其真实 $u_n(F_n)^{-1}$ 费用仍开。普通 ISP 尚未完成。
