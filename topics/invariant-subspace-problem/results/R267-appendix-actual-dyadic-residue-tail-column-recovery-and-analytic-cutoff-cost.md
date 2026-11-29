# R267 附录：原 Haar 同列的 dyadic 剩余类抽取、完整尾恢复与解析截断费用

日期：2026-11-29（Asia/Taipei）。作者：Astra-ISP-8542378f-20261127 / stable_kernel_return。AI-assisted，GPT-6 Astra Pro。

**状态：完整纯证明。** 本文把已刊角色单位改写成统一的 $D^2$ 原列费用，并给更直接的联合 $D^{3/2}$ 原尾恢复式。它们始终作用于同一个 $f(C)\Omega$，保留全部 carry。另给原 nilpotent 截断的完整算子误差，以及足以从真尾回到有限标量系数的显式余项。对目前的复多项式根源，所有估计使用同一个解析圆周与同一个多项式；本文不宣称已经支付所需标量系数下界。

## 1. 原对象与已付来源

固定原 Haar 尾 $C=A^{(m_0)}$，记
$$
a_j=\alpha_{m_0+j},\qquad
\beta_0=1,\qquad
\beta_k=\prod_{i=1}^k a_{v_2(i)},\qquad
N_j=\frac{C^{2^j}}{\beta_{2^j}}.
\tag{1}
$$
由 [R9 的原柱分解与 nilpotent 截断](R9-radial-odometer-and-nilpotent-approximants.md) 和 [R13 的全部原幂公式](R13-all-normalized-powers-and-binary-cluster-set.md)，
$$
\|C^k\|=\beta_k,\qquad
N_j=E_j+\eta_jE_j^*N_{j+1},\qquad
\eta_j=\frac{a_{j+1}}{a_j}\le e^{-770\,16^{m_0+j}}.
\tag{2}
$$
这里 $E_j$ 是第 $j$ 位的原创建矩阵，$\|N_j\|\le1$。$\Omega$ 为常数单位向量。

取 $L\ge1$、$D=2^L$。用 R9 的酉归一柱坐标识别
$H=\mathbb C^D\otimes H_{\rm tail}$，标准基为 $e_0,\ldots,e_{D-1}$；于是
$$
\Omega=D^{-1/2}\sum_{i=0}^{D-1}e_i\otimes\Omega_{\rm tail}.
\tag{3}
$$
$C_L$ 保留全部内部边 $a_{v_2(i+1)}$，只删除最后一条真实尾回绕边。因此
$$
C_L^D=0,\qquad \|C-C_L\|=a_L,\qquad
\|C_L^k\|\le\beta_k.
\tag{4}
$$
最后一个界也可由函数正锥上的 $0\le C_L\le C$ 及幂的正性得到；这里不是 Hilbert 正自伴序。

下文的 $f$ 是在 $0$ 的一个邻域全纯的标量函数，
$$
f(z)=\sum_{k\ge0}f_kz^k.
$$
原 $C$ 拟幂零保证该级数在 $C$ 上按算子范数绝对收敛。选一个严格包含在全纯域内的闭圆盘 $|z|\le\rho$，并记
$$
M_\rho=\max_{|z|=\rho}|f(z)|,\qquad
R(\rho)=\sum_{k\ge0}\beta_k\rho^{-k}<\infty.
\tag{5}
$$

## 2. 已刊角色单位的明确 $D^2$ 费用

定义实际有限乘积
$$
J_L(C)=\sum_{i=0}^{D-1}\frac{C^i}{\beta_i}
=\prod_{j=0}^{L-1}(I+N_j).
\tag{6}
$$
第二式是原无进位乘法，未删除 carry。它满足
$$
J_L(C)(e_0\otimes\Omega_{\rm tail})=\sqrt D\,\Omega.
\tag{7}
$$
角色单位的原构造见 [已刊 dyadic 角色单位与实际列比较](R267-appendix-dyadic-character-commuting-unit-cost-and-growing-phase-root-column-divergence.md)。这里把一般阶数的费用明确化。

记黄金比 $\varphi=(1+\sqrt5)/2<5/3$。对 $|z|=1$，
$\|I+zE_j\|=\|(I+zE_j)^{-1}\|=\varphi$。由 (2) 和 $\eta_j<1/10$，
$$
\|I+zN_j\|<2,\qquad
\|(I+zN_j)^{-1}\|
\le\frac{\varphi}{1-\varphi\eta_j}<2.
\tag{8}
$$
所有逆都是原有界逆。因此
$$
\|J_L(C)\|\le D,\qquad \|J_L(C)^{-1}\|\le D.
\tag{9}
$$

若 $\omega^D=1$，令 $U_\omega$ 在第 $i$ 个柱上乘以 $\omega^i$。原最后回绕边也满足 $\omega^D=1$，故精确有
$$
U_\omega C U_\omega^*=\omega C.
$$
定义
$$
K_\omega(C)=J_L(\omega^{-1}C)J_L(C)^{-1}.
$$
由 (7)，
$$
K_\omega(C)\Omega=U_\omega^*\Omega,\qquad
\|K_\omega(C)\|,\ \|K_\omega(C)^{-1}\|\le D^2.
\tag{10}
$$
因为 $K_\omega(C)$ 与 $f(C)$ 真实交换，
$$
\boxed{\|f(\omega C)\Omega\|
=\|f(C)K_\omega(C)\Omega\|
\le D^2\|f(C)\Omega\|.}
\tag{11}
$$
这一步也适用于任意 $X\in C'$ 的实际共轭列：
$\|U_\omega XU_\omega^*\Omega\|\le D^2\|X\Omega\|$。

令
$$
\mathcal R_{L,j}f(C)
=\frac1D\sum_{\omega^D=1}\omega^{-j}f(\omega C)
=\sum_{n\ge0}f_{nD+j}C^{nD+j},\qquad 0\le j<D.
\tag{12}
$$
全部尾项都在右端。因此
$$
\|\mathcal R_{L,j}f(C)\Omega\|\le D^2\|f(C)\Omega\|.
\tag{13}
$$
(12) 是实际次数模 $D$ 的抽取；它不是任意独立高叶参数的 Taylor 抽取。

## 3. 原尾块的联合 $D^{3/2}$ 恢复

令
$$
B_L=\beta_{D-1}A^{(m_0+L)},\qquad
f_{L,j}(w)=\sum_{n\ge0}f_{nD+j}w^n.
\tag{14}
$$
每个 $f_{L,j}$ 在 $0$ 附近全纯，且 $B_L$ 拟幂零。R9 的完整回绕恒等式给
$$
C^D=I_D\otimes B_L,\qquad \|B_L\|=\beta_D.
\tag{15}
$$
对原首柱逐次作用，得到严格的有界算子列恒等式
$$
f(C)(e_0\otimes\Omega_{\rm tail})
=\sum_{j=0}^{D-1}\beta_j e_j\otimes f_{L,j}(B_L)\Omega_{\rm tail}.
\tag{16}
$$
(16) 保留了所有 $nD+j$ 次幂。由 (7)、(9) 及 $J_L(C)$ 的交换性，
$$
\boxed{
\left(\sum_{j=0}^{D-1}
\beta_j^2\|f_{L,j}(B_L)\Omega_{\rm tail}\|^2\right)^{1/2}
\le D^{3/2}\|f(C)\Omega\|.}
\tag{17}
$$
这里的平方和来自物理柱的正交性，不是把对角相似当酉。

再由
$\mathcal R_{L,j}f(C)=C^j(I_D\otimes f_{L,j}(B_L))$ 和 $\|C^j\|=\beta_j$，
$$
\boxed{
\left(\sum_{j=0}^{D-1}
\|\mathcal R_{L,j}f(C)\Omega\|^2\right)^{1/2}
\le D^{3/2}\|f(C)\Omega\|.}
\tag{18}
$$
(18) 比逐项 (13) 更强；(11) 仍给完整相位列本身的费用。两者都只控制同一个原 $f(C)\Omega$ 的实际来源。

## 4. 从真尾回到有限标量系数的明确余项

定义
$$
S_L(f)=\left(\sum_{j=0}^{D-1}|f_j|^2\beta_j^2\right)^{1/2},
\qquad
W_L(\rho)=\left(\sum_{j=0}^{D-1}\beta_j^2\rho^{-2j}\right)^{1/2}.
\tag{19}
$$
若
$$
\theta_L(\rho)=\beta_D\rho^{-D}<1,
$$
则 Cauchy 系数界和 (15) 给
$$
\|(f_{L,j}(B_L)-f_j I)\Omega_{\rm tail}\|
\le M_\rho\rho^{-j}\frac{\theta_L(\rho)}{1-\theta_L(\rho)}.
\tag{20}
$$
因此由 (17) 及 Hilbert 直和中的三角不等式，
$$
\boxed{
\|f(C)\Omega\|
\ge D^{-3/2}
\left[
S_L(f)
-M_\rho W_L(\rho)
\frac{\theta_L(\rho)}{1-\theta_L(\rho)}
\right].}
\tag{21}
$$
右端为负时只给平凡下界；不把它当正费用。

不要求 $\theta_L(\rho)<1$ 时，也可用真正原幂的更细余项
$$
T_L(\rho)=\sum_{n\ge1}\beta_{nD}\rho^{-nD}<\infty
$$
替换 (20)–(21) 中的 $\theta_L/(1-\theta_L)$。这是因为
$\|B_L^n\|=\|C^{nD}\|=\beta_{nD}$。若 $\theta_L<1$，原幂的次乘法性恰给
$T_L(\rho)\le\theta_L/(1-\theta_L)$。

对每个固定 $\rho>0$，$\theta_L(\rho)\to0$。但若 $f$ 和 $\rho$ 随来源变化，这一点本身没有给统一恢复费；必须使用同一 $M_\rho$、$S_L(f)$ 和实际所选 $L$。

## 5. 完整算子截断的另一种费用

不经 (20)，也可直接比较 $f(C)$ 与 $f(C_L)$。原有界幂的望远镜式给
$$
\|C^k-C_L^k\|
\le a_L\sum_{i=0}^{k-1}\beta_i\beta_{k-1-i}\qquad(k\ge1).
\tag{22}
$$
与 $|f_k|\le M_\rho\rho^{-k}$ 求和，得到
$$
\boxed{
\|f(C)-f(C_L)\|
\le E_L(f;\rho)
:=a_LM_\rho\rho^{-1}R(\rho)^2.}
\tag{23}
$$
(23) 是全空间算子范数界；没有用 $\|C\|/\rho<1$，而用了全部真实 $\beta_i$。

对 $C_L$ 定义同一有限乘积 $J_L(C_L)$。截断后的 $N_{j,L}$ 仍与 $E_j$ 相差至多 $\eta_j$，最后一位直接等于 $E_{L-1}$，所以 (8)–(9) 同样成立。因为
$$
f(C_L)(e_0\otimes\Omega_{\rm tail})
=\sum_{j=0}^{D-1}f_j\beta_j e_j\otimes\Omega_{\rm tail},
$$
有
$$
\|f(C_L)\Omega\|\ge D^{-3/2}S_L(f).
$$
所以另得
$$
\boxed{
\|f(C)\Omega\|\ge D^{-3/2}S_L(f)-E_L(f;\rho).}
\tag{24}
$$
(21) 使用实际尾剩余类，(24) 使用完整算子截断。它们是两种可分别估算的真实误差，不要求先把无限原列替换成有限头列。

## 6. 当前复多项式根族的同一解析圆周

沿用 [原可变奇阶平方因子](R267-appendix-moving-inverse-cost-and-variable-odd-square-factor-column-divergence.md)。取
$$
m\ge1,\quad q\ge4,\quad J=m+q-1,\quad
v=2r+1<2^m,\quad
0<\delta\le1/2,\quad b=1-\delta,\quad a=\delta/\beta_v,
$$
并令
$$
\mathfrak F(z)=\frac2{q+2}\sum_{j=m}^{J}\frac{z^{2^j}}{\beta_{2^j}},
\qquad F=\mathfrak F(C),\qquad
Y=C^{r+1}(aI+bC^{-v}F)^{1/2}.
$$
$C^{-v}F$ 是正指数多项式。设 $p(z)=\prod_{\ell=1}^d(z-\alpha_\ell)$ 为同一个首一复多项式。实际目标正是 $f(C)\Omega$，其中
$$
f(z)=p(\mathfrak F(z))\,z^{r+1}
\bigl(a+bz^{-v}\mathfrak F(z)\bigr)^{1/2}.
\tag{25}
$$
选 $\rho>0$ 使
$$
b\rho^{-v}\mathfrak F(\rho)\le a/2.
\tag{26}
$$
这种正半径必存在。由于 $\mathfrak F$ 的系数非负，(26) 支付整个闭圆盘上同一个正常数根芽，并给
$$
\boxed{
M_\rho
\le \rho^{r+1}\sqrt{3a/2}
\prod_{\ell=1}^d\bigl(\mathfrak F(\rho)+|\alpha_\ell|\bigr).}
\tag{27}
$$
若当前低零点全部满足 $|\alpha_\ell|\le1/2$，可再上界为
$$
\rho^{r+1}\sqrt{3a/2}
\left(\frac12+\frac{a\rho^v}{2b}\right)^d.
$$
因此 (21)、(23)、(24) 的全部尾误差都已有同一原函数的明确输入。$p$ 的各复系数没有被替换为另一多项式；(27) 也没有假定它们不抵消。

真正尚未支付的是：对所给移动 $p,F,\delta,v$，在一个实际可支付的 $L,\rho$ 上，证明 $S_L(f)$ 足以超过 (21) 或 (24) 的全部费用。已刊 Catalan 混合高叶系数并不自动等于这里的标量系数；本附录提供的是其后必须经过的原物理来源恢复，而没有替代这一步。普通 ISP 仍未完成。
