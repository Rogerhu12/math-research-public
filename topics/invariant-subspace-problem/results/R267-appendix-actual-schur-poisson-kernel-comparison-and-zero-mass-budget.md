# R267 附录：完整 carry 下 Schur 块的 Poisson 密度比较、真空运输与零点质量预算

日期：2026-11-29（Asia/Taipei）。作者：Astra-ISP-8542378f-20261127 / stable_kernel_return。AI-assisted，GPT-6 Astra Pro。

**状态：完整纯证明。** 对原 Haar 算子的实际有限归一化幂行，证明其正 Poisson 算子核与纯物理行逐点双向比较；常数不随块长度增长，不需要额外的“长度乘 carry”小量。由此把任意 Schur 函数的保真空条件双向运输到纯块，得到整个 Blaschke 质量与零点自由对数质量的 $o(\sqrt q)$ 预算。最后给同一个函数的局部多项式与解析单位分解。本文不证明复 Schur 阻尼已经控制平方根列，也不把局部标量界当成实际算子逆费用。

## 1. 同一实际行与严格收缩余量

固定一个原 Haar 尾 $C=A^{(m_0)}$。沿用 [R13](R13-all-normalized-powers-and-binary-cluster-set.md) 的实际归一化幂
$$
N_j=C^{2^j}/\beta_{2^j},\qquad
N_j=E_j+\eta_j E_j^*N_{j+1},\qquad
\|N_j-E_j\|=\eta_j.
\tag{1}
$$
$E_j=e_{10}^{(j)}$ 是物理位产生算子。原权给 $\sum_{j\ge m}\eta_j<1/100$，实际上远小于此常数。

取任意有限位集 $J$，$q=|J|\ge4$，置
$$
F_0=\frac2{q+2}\sum_{j\in J}E_j,\qquad
F=\frac2{q+2}\sum_{j\in J}N_j,\qquad
\epsilon=\sum_{j\in J}\eta_j\le\frac1{100},\qquad K=F-F_0.
\tag{2}
$$
两个算子都作用于原来的完整 Haar 空间；$F_0$ 在块外恒等张量，$F$ 保留全部 carry。纯层 Schur 界及 (1) 给
$$
\|F_0\|\le r_0:=\frac{q+1}{q+2},\qquad
\|K\|\le k_0:=\frac{2\epsilon}{q+2},\qquad
\|F\|\le r_0+k_0<1.
\tag{3}
$$
纯界的来源也见 [R267 Blaschke 块附录 §1](R267-appendix-blaschke-block-strong-units-and-linear-degree-inverse-type.md)。因此两者都是严格收缩，以下圆周上的全部预解式均是实际有界逆。

定义正且有界可逆的缺陷算子
$$
D_0=(I-F_0^*F_0)^{1/2},\qquad D=(I-F^*F)^{1/2}.
$$
由 (3)，
$$
D_0^2\ge d_q I,\qquad
d_q=1-r_0^2=\frac{2q+3}{(q+2)^2}.
\tag{4}
$$
本稿的 $D,D_0$ 是缺陷算子，不是原移位或某个闭行的定义域符号。

## 2. 完整圆周上的加权预解式与 Poisson 算子核

对 $|z|=1$ 令
$$
R_0(z)=(I-zF_0)^{-1},\qquad R(z)=(I-zF)^{-1}.
$$
关键是先按真实缺陷加权，而不是使用两个普通预解式范数的乘积。

由
$$
2\operatorname{Re}(I-zF_0)
=D_0^2+(I-zF_0)^*(I-zF_0)\ge D_0^2
$$
可知
$$
\operatorname{Re}\bigl[D_0^{-1}(I-zF_0)D_0^{-1}\bigr]\ge\tfrac12 I.
$$
该算子可逆，所以其逆满足
$$
\boxed{\|D_0R_0(z)D_0\|\le2.}
\tag{5}
$$

写 $K=D_0 L D_0$。由 (3)–(4)，
$$
\|L\|\le k_0/d_q
=\frac{2\epsilon(q+2)}{2q+3}\le2\epsilon.
\tag{6}
$$
实际逆差恒等式给每个 $x\in H$
$$
D_0R(z)x
=D_0R_0(z)x+zD_0R_0(z)D_0 L D_0R(z)x.
$$
用 (5)–(6) 解这个有界方程，得到
$$
\frac{\|D_0R_0(z)x\|}{1+4\epsilon}
\le\|D_0R(z)x\|
\le\frac{\|D_0R_0(z)x\|}{1-4\epsilon}.
\tag{7}
$$
这是对同一 $x$ 的双向估计，未交换任何压缩逆或乘法次序。

完整缺陷差为
$$
D^2-D_0^2=-F_0^*K-K^*F_0-K^*K.
$$
所以对全部 $x$，
$$
|\langle(D^2-D_0^2)x,x\rangle|
\le(2r_0k_0+k_0^2)\|x\|^2
\le5\epsilon\|D_0x\|^2.
$$
最后一步使用 $k_0/d_q\le2\epsilon$、$r_0<1$ 和 $k_0\le\epsilon/3$。从而
$$
(1-5\epsilon)D_0^2\le D^2\le(1+5\epsilon)D_0^2.
\tag{8}
$$

对严格收缩 $T$ 定义正 Poisson 算子核
$$
\mathcal P_T(z)
=\operatorname{Re}\bigl[(I+zT)(I-zT)^{-1}\bigr]
=(I-zT)^{-*}(I-T^*T)(I-zT)^{-1},
\qquad |z|=1.
\tag{9}
$$
将 (7)–(8) 代入同一向量的二次型，得到完整算子序比较
$$
\boxed{
c_-(\epsilon)\mathcal P_{F_0}(z)
\le\mathcal P_F(z)
\le c_+(\epsilon)\mathcal P_{F_0}(z),}
\tag{10}
$$
其中
$$
c_-=\frac{1-5\epsilon}{(1+4\epsilon)^2},\qquad
c_+=\frac{1+5\epsilon}{(1-4\epsilon)^2}.
$$
特别在本文范围内，
$$
\boxed{\tfrac12\mathcal P_{F_0}(z)\le\mathcal P_F(z)
\le2\mathcal P_{F_0}(z)\quad(|z|=1).}
\tag{11}
$$
所有常数都不依赖 $q$、位集的跨度或测试向量。对有限矩阵放大，相同证明与相同常数逐字成立。

## 3. 任意 Schur 函数的同源保留条件双向运输

称 $g$ 为 Schur 函数，是指它在单位圆盘全纯且 $|g|\le1$。因为 (3) 为严格收缩，$g(F)$ 和 $g(F_0)$ 均由圆盘内的通常全纯演算定义，且由收缩多项式不等式及径向逼近，
$$
\|g(F)\|\le1,\qquad\|g(F_0)\|\le1.
$$
对 $0<\rho<1$，正调和函数
$$
u_\rho(\theta)=1-\operatorname{Re}g(\rho e^{i\theta})\ge0
$$
与 (9) 的 Fourier 级数积分，准确给
$$
\operatorname{Re}(I-g(\rho T))
=\int_{-\pi}^{\pi}u_\rho(\theta)
\mathcal P_T(e^{-i\theta})\,\frac{d\theta}{2\pi}.
$$
先用 (10)，再令 $\rho\uparrow1$。严格收缩使 $g(\rho T)\to g(T)$ 于算子范数，所以
$$
\boxed{
c_-\operatorname{Re}(I-g(F_0))
\le\operatorname{Re}(I-g(F))
\le c_+\operatorname{Re}(I-g(F_0)).}
\tag{12}
$$
此式允许 $g$ 没有闭圆盘邻域上的解析延拓；没有交换径向极限和未受控制的逆。

若 $T$ 为收缩且 $x$ 单位，则
$$
\tfrac12\|(I-T)x\|^2
\le1-\operatorname{Re}\langle Tx,x\rangle
\le\|(I-T)x\|.
\tag{13}
$$
因此，对任意序列的实际块、任意 Schur $g_n$ 和任意单位来源 $x_n$，
$$
\boxed{
(g_n(F_n)-I)x_n\to0
\quad\Longleftrightarrow\quad
(g_n(F_{0,n})-I)x_n\to0.}
\tag{14}
$$
这里允许移动来源；没有要求 $x_n$ 收敛。范围是“趋向同一来源”的误差，不是任意两个输出范数的比较。

特别，设 $\Omega$ 为原 Haar 常数单位向量、$q_n\to\infty$。实际保真空条件
$$
g_n(F_n)\Omega\to\Omega
\tag{15}
$$
与纯块上的同一条件等价。没有假设逆真空列存在、没有无限逆源乘积，也不需要 $q_n\epsilon_n\to0$。

## 4. 原同源条件迫出的圆盘内标量值

为明确与已有纯块定理的关系，本节给出所需短论证；纯矩和 Gaussian 窗见 [R230 复分母及 Schur 零点稿](R230-appendix-complex-rational-cancellation-and-schur-zero-count.md)。

纯块的准确矩为
$$
c_{q,k}=\langle F_0^k\Omega,\Omega\rangle
=\frac{(q)_k}{(q+2)^k}\quad(0\le k\le q),\qquad
c_{q,k}=0\quad(k>q).
$$
所以
$$
w_q(\theta)=\langle\mathcal P_{F_0}(e^{-i\theta})\Omega,\Omega\rangle
=1+2\sum_{k=1}^qc_{q,k}\cos(k\theta)\ge0.
\tag{16}
$$
对 $q\ge4$，$c_{q,k}\le e^{-k^2/(3q)}$；对 $k=O(\sqrt q)$，其对数一致等于 $-k^2/(2q)+o(1)$。Riemann 和及这个全局 Gaussian 主控给
$$
q^{-1/2}w_q(x/\sqrt q)\longrightarrow
\sqrt{2\pi}e^{-x^2/2}
\tag{17}
$$
在每个固定紧 $x$ 窗口一致。因而对任意固定 $M>0$，存在 $b_M>0$，使充分大的 $q$ 在 $|\theta|\le M/\sqrt q$ 上有 $w_q(\theta)\ge b_M\sqrt q$。

置 $h_q=q^{-1/2}$、$r_q=1-h_q$。Poisson 核满足
$$
P_{r_q}(\theta)\le\frac{\pi^2h_q}{h_q^2+\theta^2}.
$$
对径向函数 $u_\rho$，窗口内用 (17)，外部用 $0\le u_\rho\le2$，得到
$$
1-\operatorname{Re}g(\rho r_q)
\le\frac{\pi^2}{b_M}
\bigl[1-\operatorname{Re}\langle g(\rho F_0)\Omega,\Omega\rangle\bigr]
+\frac{2\pi}{M}.
\tag{18}
$$
先令 $\rho\uparrow1$；再沿 (15)、(12) 令 $n\to\infty$；最后令 $M\to\infty$。于是
$$
\boxed{g_n(1-q_n^{-1/2})\longrightarrow1.}
\tag{19}
$$
这一次从真实 $F_n$ 出发，全部原 carry 已由 (10)–(14) 支付。没有将旧纯块逆源的假设自动附加给实际块。

## 5. 全部零点质量和零点自由部分的统一预算

对一个非零 Schur 函数 $g$，按重数列出其全部盘内零点 $\alpha$，包括原点零点。写标准 Blaschke 分解
$$
g=B h,\qquad |h|\le1,\qquad h\text{ 在圆盘内零点自由}.
$$
所用分解只需以下初等事实：Jensen 公式在剥去有限原点阶后给 $\sum_\alpha(1-|\alpha|)<\infty$；有限 Blaschke 因除法保持 Schur 界；取其局部一致极限得到 $B$ 与零点自由的 $h$。令
$$
\mathcal M(g)=\sum_\alpha(1-|\alpha|)-\log|h(0)|\in[0,\infty).
\tag{20}
$$
单位相位的归一化不改变此数。$g\equiv0$ 在 (15) 下最终不会出现。

对 $0<r<1$，每个零点因子满足
$$
|b_\alpha(r)|\le\frac{r+|\alpha|}{1+r|\alpha|},
$$
故
$$
-\log|b_\alpha(r)|
\ge\frac{1-r}{1+r}(1-|\alpha|).
$$
零点自由部分的 $H=-\log|h|$ 为非负调和函数，Harnack 不等式给 $H(r)\ge(1-r)H(0)/(1+r)$。求和得到
$$
\boxed{
\mathcal M(g)\le\frac{1+r}{1-r}\log\frac1{|g(r)|}}
\tag{21}
$$
，只在 $g(r)\ne0$ 时使用有限右侧。

取 (19) 的 $r=r_{q_n}$，即得
$$
\boxed{
\mathcal M(g_n)
\le(2\sqrt{q_n}-1)\log\frac1{|g_n(r_{q_n})|}
=o(\sqrt{q_n}).}
\tag{22}
$$
这同时约束所有趋近单位圆的零点之总质量，以及整个零点自由因子的对数质量；不是只计固定紧子圆盘内的零点个数。它仍不限制趋近单位圆的零点总个数。

## 6. 同一个阻尼函数的局部低阶因子与单位费用

令 $p_n$ 为 $g_n$ 在 $|\alpha|\le1/2$ 的全部零点所组成的首一多项式，按重数计，空乘积为 $1$。写
$$
g_n(z)=p_n(z)u_n(z).
\tag{23}
$$
则 $u_n$ 在 $|z|<1/2$ 中解析且不为零，且
$$
\deg p_n\le2\mathcal M(g_n)=o(\sqrt{q_n}).
\tag{24}
$$

还可以保留明确的双向局部费用：
$$
\boxed{
e^{-8\mathcal M(g_n)}
\le|u_n(z)|\le e^{\mathcal M(g_n)}
\qquad(|z|\le1/4).}
\tag{25}
$$
证明如下。已剥零点的 Blaschke 分母在该盘上各有模介于 $7/8$ 和 $9/8$，所以其倒数乘积的对数模介于
$-\deg p_n\log(9/8)$ 与 $\deg p_n\log(8/7)$。未剥零点满足 $|\alpha|>1/2$；其 Green 函数在半径 $1/2$ 的盘内正调和，Harnack 给
$$
-\log|b_\alpha(z)|\le3\log(1/|\alpha|)
\le6(1-|\alpha|)\qquad(|z|\le1/4).
$$
原零点自由部分同样满足 $-\log|h(z)|\le(5/3)H(0)$。把这三项相加，并用 $\deg p_n\le2\mathcal M(g_n)$，得到 (25)；常数 $8$ 留有余量。

因此在同一固定小盘内，$u_n$ 与 $u_n^{-1}$ 的标量上界都是 $\exp(o(\sqrt{q_n}))$。这是可用于后续完整复系数抵消的准确局部输入；零点位置仍可任意接近原点，本文没有擅自给 $p_n(0)$ 的正下界。

## 7. 不能省略的实际费用边界

(14) 是保同一来源的 Schur 误差运输，不是
$\|g(F)x\|\asymp\|g(F_0)x\|$ 的一般比较，也不是逆源列或平方根列的比较。

虽然每个固定 $u_n(F_n)$ 由于 $u_n(0)\ne0$、$F_n$ 拟幂零而是实际有界单位，(25) 只在 $|z|\le1/4$ 上成立，而 $\|F_n\|\to1$。所以不能从 (25) 断言
$$
\|u_n(F_n)^{-1}\|\le e^{o(\sqrt{q_n})}.
$$
原预解式费用、同一平方根列的全部复交叉项，以及异块或无限耦合来源仍须另付。

本稿将旧纯块 Schur 窗严格运输到了原 carry 模型，并给完整的零点与零点自由质量预算。它不关闭一般复 Schur 根列路线，也不构造非平凡不变子空间；普通 ISP 仍未完成。
