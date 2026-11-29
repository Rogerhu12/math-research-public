# R267 附录：同一复多项式的 Catalan 有限恢复、无负分母费用与真实高叶来源

日期：2026-11-29（Asia/Taipei）。作者：Astra-ISP-8542378f-20261127 / stable_kernel_return。AI-assisted，GPT-6 Astra Pro。

**状态：完整纯证明。** 对任意首一复多项式 $p$，在同一个原低头上用 $d+2,\ldots,2d+2$ 阶 Taylor 系数恢复一个非零来源。恢复式最终只含正整数幂和原有界算子，不含 $C^{-v}$ 或 $\delta^{-1}$ 的费用。另给全部 carry 下的混合高叶系数公式。尚未把这些系数的下界运输到参数全为 $1$ 的单一根列；本文明确保留这一差别。

## 1. 两个 Catalan 行列式和统一逆费

令
$$
c_k=\frac1{k+1}\binom{2k}{k}\quad(k\ge0)
$$
为 Catalan 数。对 $D\ge1$，两种矩阵
$$
H_D^{(0)}=(c_{i+j})_{0\le i,j<D},\qquad
H_D^{(1)}=(c_{i+j+1})_{0\le i,j<D}
$$
都有
$$
\det H_D^{(0)}=\det H_D^{(1)}=1.
\tag{1}
$$

这里给出自含证明。Dyck 路径计数给 $c_k$。将长度 $2(i+j)$ 的非负回返路径在第 $2i$ 步切开，中间高度为 $2h$。两侧的非负路径数分别是
$$
B_{ih}=\binom{2i}{i-h}-\binom{2i}{i-h-1},\qquad B_{jh}.
$$
反射第一次跌到负半轴的路径，即得这个差数公式。于是
$c_{i+j}=\sum_hB_{ih}B_{jh}$。$B$ 为下三角且对角全为 $1$，故第一式成立。

同样，将长度 $2(i+j+1)$ 的路径在第 $2i+1$ 步切开，中间高度为 $2h+1$，得到
$$
B'_{ih}=\binom{2i+1}{i-h}-\binom{2i+1}{i-h-1},
\qquad
c_{i+j+1}=\sum_hB'_{ih}B'_{jh}.
$$
$B'$ 也为下三角且对角全为 $1$，证明第二式。越界二项式按 $0$ 处理；对有限 $D$，这些和自动只用 $h<D$。

固定 $d\ge0$，置
$$
n_i=d+2+i\quad(0\le i\le d),\qquad
T_{i\ell}=\binom{1/2}{n_i-\ell}\quad(0\le\ell\le d).
\tag{2}
$$
使用
$$
\binom{1/2}{k}
=(-1)^{k-1}\frac{c_{k-1}}{2^{2k-1}}\quad(k\ge1),
$$
反转列次序后，(2) 是 $H_{d+1}^{(1)}$ 的带符号对角缩放。因此
$$
\boxed{|\det T|=2^{-(d+1)(2d+3)}.}
\tag{3}
$$
特别可唯一选择实有理数 $\kappa_0,\ldots,\kappa_d$，满足
$$
\sum_{i=0}^d\kappa_i
\binom{1/2}{n_i-\ell}
=\begin{cases}0,&0\le\ell<d,\\1,&\ell=d.\end{cases}
\tag{4}
$$
由伴随矩阵及 Hadamard 界，可取明确上界
$$
\boxed{
\sum_{i=0}^d|\kappa_i|\le K_d,\qquad
K_d=(d+1)\max(1,d)^{d/2}2^{(d+1)(2d+3)}.}
\tag{5}
$$
确切地，(2) 的所有条目模不超过 $1/8$；每个 $d$ 阶子式的模不超过 $d^{d/2}$，这比需要的界更粗但足够。$d=0$ 时 $\kappa_0=-8$，(5) 仍准确。故 $\log K_d=O(d^2+d\log(d+1))$。

## 2. 原低头与同一个复多项式

固定原 Haar 尾 $C=A^{(m_0)}$，原权、$\beta_k$ 和 $N_j=C^{2^j}/\beta_{2^j}$ 按 [R13](R13-all-normalized-powers-and-binary-cluster-set.md) 取值。采用 [可变奇阶实际根源](R267-appendix-moving-inverse-cost-and-variable-odd-square-factor-column-divergence.md)：
$$
m\ge1,\quad q\ge4,\quad J=m+q-1,\quad
v=2r+1<2^m,\quad 0<\delta\le1/2,\quad b=1-\delta.
\tag{6}
$$
取 $d\ge0$ 且 $q\ge2d+3$，令
$$
j_0=J-(2d+2),\qquad
F_{\rm lo}=\frac2{q+2}\sum_{j=m}^{j_0}N_j.
\tag{7}
$$
系数仍是完整原行的 $2/(q+2)$，未按较短低行重新规范。

令 $p$ 是任意首一复多项式，次数为 $d$；不限制它的其他系数或零点。定义实际有界单位
$$
A=\frac{\delta}{\beta_v}I+b\,C^{-v}F_{\rm lo},
\tag{8}
$$
其中 $C^{-v}F_{\rm lo}$ 始终表示明确的正指数多项式
$$
\frac2{q+2}\sum_{j=m}^{j_0}\frac{C^{2^j-v}}{\beta_{2^j}}.
$$
因此 (8) 没有无界逆的定义域问题。其谱为单点 $\{\delta/\beta_v\}$。取正常数处的根芽，并记
$$
Y_{\rm lo}=C^{r+1}A^{1/2}.
\tag{9}
$$

在标量 $t=0$ 的一个实际邻域定义
$$
X(t)=p(F_{\rm lo}+tC^v)\,C^{r+1}(A+btI)^{1/2}
=\sum_{n\ge0}X_nt^n.
\tag{10}
$$
每个 $X_n$ 是原 $C$ 的有界解析函数，级数在足够小的 $t$ 盘内按算子范数收敛。例如可取 $|bt|<\delta/\beta_v$；$A^{-1}$ 的谱半径而非它的范数给相应二项式级数的收敛半径。本文不把这个小参数域延称为包含 $t=1$。

## 3. 完整有限恢复式：最终没有负整数幂

写
$$
p(F_{\rm lo}+tC^v)=\sum_{\ell=0}^dP_\ell t^\ell.
$$
所有 $P_\ell$ 与 $A,C$ 交换，且首一性给
$$
P_d=C^{vd}.
\tag{11}
$$
由 (10) 的二项式展开，
$$
X_n=Y_{\rm lo}\sum_{\ell=0}^d
\binom{1/2}{n-\ell}b^{n-\ell}A^{-(n-\ell)}P_\ell
\quad(n>d).
\tag{12}
$$
这里的 $A^{-1}$ 是 (8) 已付的实际有界逆，只用于推导；下一式将把它完全消掉。

把 (12) 乘以 $A^n b^{-n}$，按 (4) 求和，再乘以 $A^{-d}b^d$。全部因子真实交换，得到
$$
\boxed{
C^{vd}Y_{\rm lo}
=\sum_{i=0}^d
\kappa_i X_{n_i}\,
\frac{A^{n_i-d}}{b^{n_i-d}}.}
\tag{13}
$$
右端只有 $A$ 的正整数幂，指数恰在 $2,\ldots,d+2$。没有在最后来源中保留 $\delta^{-1}$、$A^{-1}$ 或 $C^{-v}$。

特别对每一个同一来源向量 $x$，
$$
\boxed{
\max_{d+2\le n\le2d+2}\|X_nx\|
\ge
\frac{\|C^{vd}Y_{\rm lo}x\|}
{K_d\max_{2\le k\le d+2}\|A^k/b^k\|}.}
\tag{14}
$$
证明只需把 $A^k$ 移到 $X_nx$ 上，使用实际交换性与三角不等式。没有替换 $x$，也不需要任何导数系数单独为正。

## 4. 原正整数幂预算：只付一次最高低位权

下面给 (14) 分母的真实界，而且对 $\delta\downarrow0$ 一致。沿用原权的已付粗预算
$$
-\log\beta_h\le500\,16^{m_0}h^4\quad(h\ge1),\qquad
0<a_j<1.
\tag{15}
$$

先令 $k\ge1$、$h=vk$。在 $F_{\rm lo}^k$ 的每个有序叶项中，总幂为
$n=\sum_{\nu=1}^k2^{j_\nu}\ge k2^m>h$。因而 $C^{-h}F_{\rm lo}^k$ 是正指数多项式。

若该项有一个 $2^{j_\nu}\ge h$，原幂范数的次乘法性及二进位反转给
$$
\frac{\beta_{n-h}}{\prod_{\nu=1}^k\beta_{2^{j_\nu}}}
\le
\frac{\beta_{2^{j_\nu}-h}}{\beta_{2^{j_\nu}}}
=\frac1{a_{j_\nu}\beta_{h-1}}
\le\frac1{a_{j_0}\beta_{h-1}}.
\tag{16}
$$
$\beta_0=1$，所以 $h=1$ 的边界也包括。反转式来自
$\beta_{2^j-1}/\beta_{2^j-h}=\beta_{h-1}$，没有丢弃最后的 $a_j$。

若全部 $2^{j_\nu}<h$，使用 $\beta_{n-h}\le1$ 和 (15)，得到
$$
\frac{\beta_{n-h}}{\prod_\nu\beta_{2^{j_\nu}}}
\le\exp(500\,16^{m_0}k h^4).
\tag{17}
$$
有序项的系数总和不超过
$(2q/(q+2))^k\le2^k$。结合 (15)–(17)，
$$
\boxed{
\|C^{-vk}F_{\rm lo}^k\|
\le 2^k a_{j_0}^{-1}
\exp(500\,16^{m_0}v^4k^5).}
\tag{18}
$$
(18) 是整个原多项式的范数预算，包含重复叶产生的全部 carry。写成 $C^{-vk}$ 只是正指数多项式的简记。

对 (8) 作整数次二项式展开，用
$(C^{-v}F_{\rm lo})^k=C^{-vk}F_{\rm lo}^k$、
$\delta\le1$ 及 (15)，得到对每个整数 $K\ge1$
$$
\|A^K\|
\le3^K a_{j_0}^{-1}
\exp\!\left(500\,16^{m_0}v^4(K+K^5)\right).
$$
再用 $b\ge1/2$，
$$
\boxed{
\max_{2\le K\le d+2}\|A^K/b^K\|
\le
6^{d+2}a_{j_0}^{-1}
\exp\!\left(500\,16^{m_0}v^4[(d+2)+(d+2)^5]\right).}
\tag{19}
$$
重要的是 $a_{j_0}^{-1}$ 只出现一次，而不是提升为 $d+2$ 次；这由 (16) 对整叶项作原幂估计支付。本文没有仅对 $\|A\|$ 的粗界取幂。

## 5. 同一真空来源确实非零，且有原柱下界

令 $\mathfrak j$ 为 R24 的原反线性对称
$\mathfrak j f(y)=\overline{f(-1-y)}$，并写
$[f,g]=\langle f,\mathfrak jg\rangle$。原 $\Omega$ 满足 $\mathfrak j\Omega=\Omega$；全部有界 $C$ 解析函数对此连续双线性形式对称。

由 (9)，
$$
Y_{\rm lo}^2
=C\left(bF_{\rm lo}+\delta C^v/\beta_v\right).
$$
所以
$$
\begin{aligned}
\|C^{vd}Y_{\rm lo}\Omega\|^2
&\ge |[C^{vd}Y_{\rm lo}\Omega,C^{vd}Y_{\rm lo}\Omega]|\\
&=\left\langle
C^{2vd+1}\left(bF_{\rm lo}+\delta C^v/\beta_v\right)\Omega,
\Omega\right\rangle\\
&\ge b\,\langle C^{2vd+1}F_{\rm lo}\Omega,\Omega\rangle>0.
\end{aligned}
\tag{20}
$$
最后用的是原算子保持函数正锥及 $F_{\rm lo}\ne0$；这里并未把 $\mathfrak j$ 对称误写成自伴。

还可保留一条完全原柱的数值下界。令
$$
h_*=2vd+1,\qquad L_*=\lceil\log_2(h_*+1)\rceil,\qquad
s_*=\#\{j:m\le j\le j_0,\ j\ge L_*\}.
$$
对每个计入 $s_*$ 的位，取原柱
$y\equiv h_*\pmod{2^{L_*}}$。其上的 $h_*$ 步原权乘积为 $\beta_{h_*}$，低位输入为零且不影响第 $j$ 位；$E_j\Omega$ 在该位的均值是 $1/2$。由 $N_j\ge E_j$ 的正保持序，
$$
\langle C^{h_*}F_{\rm lo}\Omega,\Omega\rangle
\ge\frac{s_*}{q+2}\,\beta_{h_*}2^{-L_*}.
\tag{21}
$$
因此 (14)、(19)–(21) 合为
$$
\boxed{
\max_{d+2\le n\le2d+2}\|X_n\Omega\|
\ge
\frac{
a_{j_0}\sqrt{\dfrac{s_*}{2(q+2)}\,\beta_{h_*}2^{-L_*}}
}{
K_d\,6^{d+2}
\exp\!\left(500\,16^{m_0}v^4[(d+2)+(d+2)^5]\right)
}.}
\tag{22}
$$
当 $s_*=0$ 时只把 (22) 看作零下界，非零性仍由 (20) 支付。若 $d=o(\sqrt q)$、$q\to\infty$，则
$L_*\le m+\lceil\log_2(4d+2)\rceil$，故最终 $s_*>0$ 且 $s_*/q\to1$。整个费用对 $\delta\in(0,1/2]$ 一致，未含 $\delta^{-1}$。

## 6. 真高叶系数及尚未支付的单列运输

将原完整行分为 (7) 和余下的 $2d+2$ 个顶位，并保留同一个归一化常数
$$
\alpha=\frac2{q+2},\qquad
F=F_{\rm lo}+\alpha\sum_{j>j_0}N_j.
$$
对每个这些位，定义真正的正指数多项式
$$
\widetilde B_j=\alpha\frac{C^{2^j-v}}{\beta_{2^j}},
\qquad \alpha N_j=C^v\widetilde B_j.
$$
对靠近零的有限复参数族，考虑同一实际来源
$$
\mathcal X(\mathbf t)
=p\left(F_{\rm lo}+\alpha\sum_{j>j_0}t_jN_j\right)
C^{r+1}
\left(A+b\sum_{j>j_0}t_j\widetilde B_j\right)^{1/2}.
\tag{23}
$$
$A$ 可逆且参数有限，故此多变量算子芽真实存在。所有因子都是同一 $C$ 的函数，原 carry 全部保留。

把 (10) 中的标量 $t$ 代入 $\sum_jt_j\widetilde B_j$，在充分小多圆盘内按范数绝对收敛，得到 (23)。因此对任意互异位集 $S\subset\{j_0+1,\ldots,J\}$、$|S|=n$，
$$
\boxed{
[\prod_{j\in S}t_j]\,\mathcal X(\mathbf t)
=n!\,X_n\prod_{j\in S}\widetilde B_j
=n!\,\alpha^nX_n\,\frac{C^{\,b_S-nv}}{\beta_{b_S}},
\qquad b_S=\sum_{j\in S}2^j.}
\tag{24}
$$
最后一步是原无进位 $\beta$ 乘积。每个 $2^j-v>0$，故 (24) 的幂全部非负；$\alpha^n>0$ 保留完整原行的归一化。原 $C$ 单射，所以 (20)–(22) 选出的某个 $n$ 对应非零的真实混合高叶来源；没有只在形式 Laurent 环中得到一个非零符号。

在参数全为 $1$ 时，(23) 的两个来源因子分别是原完整行 $p(F)$ 和
$C^{r+1}(\delta I/\beta_v+bC^{-v}F)^{1/2}$，故规范根确为原完整来源
$p(F)Y$，可由同一正常数处的解析芽求值而定义。但是，(22) 是有限 Taylor 系数的下界；它不自动控制 $\mathcal X(\mathbf1)\Omega$。不同参数项及重复叶在 $\mathbf1$ 可以抵消，任意独立参数变化也不是已经支付的原 $C$ gauge。

因此真正剩余的是：以同一个原 $p(F)Y\Omega$ 支付 (24) 的混合系数运输，保固定低头、原借位和全部 carry。本文没有把这个步骤藏进 Cauchy 系数估计，也没有把非统一 Darboux 渐近当成有限费用。普通 ISP 仍未完成。
