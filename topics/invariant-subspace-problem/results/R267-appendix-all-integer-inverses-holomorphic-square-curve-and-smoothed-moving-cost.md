# R267 后续：平方曲线的全部实际整数逆、共同逆全纯性与移动来源的平滑费用

日期：2026-11-29（Asia/Taipei）。作者：AI-assisted GPT-6 Astra Pro；会话 Astra-ISP-8542378f-20261127。

本稿继续同一组已经固定的加权原因子。新增的是每个整数逆尺度中的参数全纯性及显式有限前缀预算，并把平方误差按同一移动来源的 $C^r f$ 支付。整数 $r$ 可以随参数改变，但其准确常数必须同时保留。下面没有证明实际最小值趋零。

## 1. 固定原构造，不在零参数反演前缀单位

沿用[加权原平方曲线](R267-appendix-weighted-original-square-curve-in-one-norm-dense-denominator.md)：
$$
C=A^{(m_0)},\quad c=\|C\|,\quad \mathscr A=C',\quad
\beta_j=\|C^j\|,\quad\beta_0=1.
$$
所有 $C^j$ 单射、像稠密。置
$$
p_\nu=d_\nu/2\quad(\nu\ge1),\qquad
Z_\nu(z)=(1-\zeta_\nu)F_\nu+z\zeta_\nu C/c,
$$
$$
T(z)=\prod_{\nu\ge1}Z_\nu(z)^{p_\nu},\qquad
T_N(z)=\prod_{\nu\ge N}Z_\nu(z)^{p_\nu}.
\tag{1}
$$
这些乘积按原文的强*极限解释，且每个 $T_N$ 已是整个 $B(H)$ 范数全纯函数。记
$$
K_N=\sum_{\nu\ge N}p_\nu\zeta_\nu,\qquad
\|T_N(z)\|\le e^{R K_N}\quad(|z|\le R).
\tag{2}
$$

原有限块 $F_\nu$ 只含偶次 $C$，最低次恰为 $C^2$。因此对全部复参数都可作有限多项式除法
$$
Z_\nu(z)=C\,V_\nu(z),\qquad
V_\nu(z)=(1-\zeta_\nu)F_\nu/C+z\zeta_\nu/c.
\tag{3}
$$
(3) 没有对 $V_\nu(0)$ 取逆；它在零参数不是单位。

写
$$
a_N=\sum_{\nu=1}^{N-1}p_\nu,\qquad a_1=0.
$$
对每个整数 $j\ge0$，取一次固定的 $N(j)$，使 $a_{N(j)}\ge j$。定义
$$
\boxed{
T^{[-j]}(z)=
C^{a_{N(j)}-j}
\left(\prod_{\nu=1}^{N(j)-1}V_\nu(z)^{p_\nu}\right)
T_{N(j)}(z).}
\tag{4}
$$
这是实际有界算子，且
$$
C^jT^{[-j]}(z)=T(z).
\tag{5}
$$
由于 $C^j$ 单射，(4) 与所选合法切口无关，确是唯一实际除商 $C^{-j}T(z)$。它是整个范数全纯函数，而不是只在各个参数点分别存在的除商。

## 2. 每个尺度的完整原范数常数

为使费用完全可读，令
$$
F_\nu=\frac2{\kappa_{N_\nu}}
\sum_{\ell=1}^{N_\nu-1}
\frac{(\ell+1)^{-1}}{\beta_{2^\ell}}C^{2^\ell}
$$
仍为原加权块，置有限正数
$$
\Lambda_\nu=
\frac2{\kappa_{N_\nu}}
\sum_{\ell=1}^{N_\nu-1}
\frac{(\ell+1)^{-1}\beta_{2^\ell-1}}{\beta_{2^\ell}}.
\tag{6}
$$
真实三角不等式给 $\|F_\nu/C\|\le\Lambda_\nu$。因此，若 $N=N(j)$，则
$$
\boxed{
M_j(R)=
\beta_{a_N-j}\,e^{R K_N}
\prod_{\nu=1}^{N-1}
\left((1-\zeta_\nu)\Lambda_\nu+R\zeta_\nu/c\right)^{p_\nu}}
\tag{7}
$$
满足
$$
\|T^{[-j]}(z)\|\le M_j(R)\qquad(|z|\le R).
\tag{8}
$$
空积取 $1$；例如 $j=0,N(0)=1$ 合法。

这些常数只涉及同一原范数、原有限块和原尾和，全部有限。没有断言它们对 $j$ 一致有界、次指数增长或可从形式喷射读出。

结合[严格理想与实际共同逆拓扑](R12-appendix-strict-flat-jet-and-common-power-ideals-and-actual-inverse-topology.md)的
$$
\mathfrak F=\bigcap_{j\ge1}C^j\mathscr A,\qquad
q_j(X)=\max_{0\le k\le j}\|C^{-k}X\|,
$$
(4)–(8) 给 $z\mapsto T(z)$ 为这个完整 Fréchet 代数中的整个函数。具体含义是：每个 $C^{-j}T(z)$ 都范数全纯，且紧参数集上由 (7) 控制；所有 Cauchy 系数及导数在这些相容实际除商中一致。这不把该拓扑改成一个 Banach 范数。

每个固定 $z,j$ 的 $T^{[-j]}(z)$ 仍属于 $\mathfrak F$。又 $T(z)$ 已有原范数理想 $\mathscr B=\overline{L\mathscr A}$ 上的稠密乘子像，故
$$
\overline{T^{[-j]}(z)\mathscr B}=\mathscr B.
\tag{9}
$$
确实 $T(z)\mathscr B=C^jT^{[-j]}(z)\mathscr B
\subset T^{[-j]}(z)\mathscr B$。这里用到 $C^j$ 是 $\mathscr B$ 的乘子，不反演其范数闭包范围。

原全旗强*单位也准确保留：若 $T(z)W_n\to I$ 是原有界强*单位，则
$$
T^{[-j]}(z)(C^jW_n)=T(z)W_n\to I.
\tag{10}
$$
因此同一除商在所有原普通有限放大旗子商上准亲和；强*结论按固定 Hilbert 旗商代表空间压缩。

## 3. 同一平方误差的精确平滑因子

仍置
$$
a=\zeta_0/c,\quad W=(1-\zeta_0)F_0/C=Cg_0(C)^2,
$$
$$
B(s)^2=a s^2 I+W,\qquad
\widehat X(s)=CB(s)T(s^2),\qquad
\widehat Q=Cg_0(C)T(0).
\tag{11}
$$
$B(s)$ 是原文逐非零 $s$ 的实际有界解析单位，不对其作近零一致界。

固定一个首位偶、准亲和的实际 $b\in\mathscr A$，并定义同一
$$
u(s)=\widehat X(s)b,\qquad v=\widehat Qb.
\tag{12}
$$
可取 $b=I$；若需要实际范数稠密元素，则取
$b=P_\theta\gamma(P_\theta)\in\Omega(\mathscr B)$，如
[移动来源稿](R267-appendix-moving-source-square-error-budget-stable-roots-and-exact-least-squares.md) §4。此时 $u(s),v\in\mathfrak F\cap\Omega(\mathscr B)$。

对整数 $r\ge1$，令
$$
U_r(z)=T^{[-(r-1)]}(z),\qquad
D_r(z)=
\begin{cases}
\bigl(U_r(z)^2-U_r(0)^2\bigr)/z,&z\ne0,\\
2U_r(0)U_r'(0),&z=0.
\end{cases}
$$
这是真正整个的算子函数。定义
$$
H_r(z)=\bigl(aU_r(z)^2+W D_r(z)\bigr)b^2.
\tag{13}
$$
完整原平方身份给
$$
\boxed{
u(s)^2-Cv^2=s^2 C^{2r}H_r(s^2)\qquad(s\ne0).}
\tag{14}
$$
证明只需把 $T=C^{r-1}U_r$ 代入
$$
C^2\bigl((a s^2+W)T(s^2)^2-WT(0)^2\bigr)b^2.
$$
因此 (14) 的 $C^{2r}$ 是实际有界因子，不是没有图域含义的形式消除。

由半径 $1$ 的 Cauchy 估计，在 $|z|\le1$ 上有
$$
\|D_r(z)\|
\le2M_{r-1}(2)^2.
$$
故可固定
$$
\boxed{
A_r=\|b\|^2
\left(aM_{r-1}(1)^2+2\|W\|M_{r-1}(2)^2\right)>0,
\qquad
\sup_{|z|\le1}\|H_r(z)\|\le A_r.}
\tag{15}
$$
尤其最初尺度 $r=1$ 只需 $T$ 本身，不用任何额外逆费用。

另定义真正有界的除后来源
$$
u_r(s)=B(s)T^{[-(r-1)]}(s^2)b,\qquad
v_r=g_0(C)T^{[-(r-1)]}(0)b.
\tag{16}
$$
则
$$
C^r u_r(s)=u(s),\qquad C^r v_r=v,\qquad
u_r(s)^2-Cv_r^2=s^2H_r(s^2).
\tag{17}
$$
若 $b\in\Omega(\mathscr B)$，(9) 与两个解析单位给
$u_r(s),v_r\in\mathfrak F\cap\Omega(\mathscr B)$。这些元素各自也有 (10) 的全旗来源。没有把除后来源的范数当成与 $r$ 无关。

## 4. 平滑的同一移动来源费用

设 $s_n\to0$，允许任意整数 $r_n\ge1$，并取实际 $f_n\in H$。假设
$$
vf_n\to p,\qquad u(s_n)f_n\to q
\quad\text{强收敛},
$$
$$
\boxed{|s_n|^2 A_{r_n}\|C^{r_n}f_n\|^2\longrightarrow0,}
\tag{18}
$$
其中 $p$ 对原 $C$ 循环。则移动来源稿的全部闭稳定根结论成立。

关键是对每个固定 $F\in\mathscr A$，同一个原 $J$ 对称双线性形式给
$$
[f_n,F(u(s_n)^2-Cv^2)f_n]
=s_n^2[C^{r_n}f_n,FH_{r_n}(s_n^2)C^{r_n}f_n].
\tag{19}
$$
右侧的模至多
$\|F\||s_n|^2 A_{r_n}\|C^{r_n}f_n\|^2$。于是 (18) 准确替换原稿的未平滑来源费用，后续两列配对、单值、可闭和 $D(S^2)=D(S)$ 证明完全不变。

若再有 $Uf_n=f_n$，则同一 $v$ 为首位奇元，而
$u(s)\pm i\gamma(u(s))$ 的两个来源列仍强收敛。对 $\gamma(E(s))$，(14) 给相同的 $C^{2r}$ 因子和同范数 $\gamma(H_r)$，所以近零乘积的配对费用至多 (19) 的两倍。原直接超不变结论因此也成立，包括 $m_0=0$。

(18) 没有要求 $\|f_n\|$ 有界或 $o(|s_n|^{-1})$。也没有从 $r_n$ 增大推出 (18)；常数 $A_{r_n}$ 必须逐一保留。

## 5. 真正正定的除后最小二乘与原来源的同一性

固定原循环目标 $p_*=ve_+$。对每个 $(s,r)$，令
$$
\sigma_r=(-1)^r,\qquad
H_{\sigma_r}=\ker(U-\sigma_r I),\qquad
\Pi_{\sigma_r}=(I+\sigma_r U)/2.
$$
因为 $UC^r=(-1)^rC^rU$，且 $C^r$ 像稠密，
$$
\overline{C^rH_+}=H_{\sigma_r},\qquad H_+=\ker(U-I).
\tag{20}
$$
这一步付清原同奇偶来源，不能把除后的向量误放回 $H_+$。

对固定候选 $q\in H$，定义
$$
\mathcal J_{s,r,q}(g)=
\|v_rg-p_*\|^2+\|u_r(s)g-q\|^2
+|s|^2A_r\|g\|^2,\qquad g\in H_{\sigma_r}.
\tag{21}
$$
准确正算子及右端为
$$
G_{s,r}=\Pi_{\sigma_r}
\bigl(v_r^*v_r+u_r(s)^*u_r(s)+|s|^2A_rI\bigr)
|_{H_{\sigma_r}}\ge |s|^2A_r I,
$$
$$
h_{s,r}(q)=\Pi_{\sigma_r}(v_r^*p_*+u_r(s)^*q).
$$
故其唯一实际最小点与最小值是
$$
g_{s,r,q}=G_{s,r}^{-1}h_{s,r}(q),
$$
$$
\boxed{
m_{s,r}(q)=\|p_*\|^2+\|q\|^2
-\langle h_{s,r}(q),G_{s,r}^{-1}h_{s,r}(q)\rangle\ge0.}
\tag{22}
$$

由 (17)、(20) 及二次泛函连续性，
$$
\boxed{
m_{s,r}(q)=\inf_{f\in H_+}
\left(
\|vf-p_*\|^2+\|u(s)f-q\|^2
+|s|^2A_r\|C^rf\|^2
\right).}
\tag{23}
$$
右边仅为下确界；不宣称原 $f$ 变量有强制下界或取得最小点。原最小点 (22) 的 $g$ 未必落在实际 $\operatorname{Ran}C^r$。

若存在固定 $q$、$s_n\to0$ 和整数 $r_n\ge1$，使
$$
m_{s_n,r_n}(q)\to0,
\tag{24}
$$
可由 (20) 为每个实际最小点选择 $C^{r_n}f_n$，使三个输出
$v_{r_n}g,\ u_{r_n}(s_n)g,\ |s_n|\sqrt{A_{r_n}}g$
的联合误差小于 $1/n$。这些是每个固定参数的有界映射，所以稠密近似合法。于是 (23) 的三个非负项同时趋零，第 4 节直接给原超不变子空间。

反过来，任何满足第 4 节且 $p=p_*$、$f_n\in H_+$ 的来源，都使同序列的 (22) 趋零。因此 (24) 与这个准确平滑费用下的指定强列目标等价。

本稿已支付原整数除商、全参数费用、奇偶范围与最小值身份。尚未得到任何实际 $(s_n,r_n,q)$ 满足 (24)，也未从 $\mathfrak F$ 的完整拓扑、每个参数的 $\Omega$ 性质或原 $C^r$ 的快速衰减自动取得它。
