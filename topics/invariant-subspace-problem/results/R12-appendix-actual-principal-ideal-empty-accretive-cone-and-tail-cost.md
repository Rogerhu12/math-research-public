# R12 后续：实际主理想没有非零增生元与同尾正锥费用

日期：2026-11-29（Asia/Taipei）。会话 Astra-ISP-8542378f-20261127。

**状态：完整证明。** 本稿处理原完整交换子的实际主理想，包含全部喷射为零的成员及任意固定有限矩阵放大。它不把主理想的范数稠密性当成正锥稠密性，也不排除一般复平方分子。

## 1. 实际对角尾块

固定原 Haar 尾 $C=A^{(m_0)}$，$\mathscr A=\{C\}'$，$D=2^L$，
$w_L=\alpha_{m_0+L}$。使用[实际尾系数商稿](R12-appendix-actual-tail-coefficient-isometric-principal-ideal-quotient-and-square-source.md)的原物理正交分解
$$
C=J_L\otimes I+e_{0,D-1}\otimes B_L,\qquad
B_L=A^{(m_0+L)},\qquad \|B_L\|=w_L.
$$
每个 $Z\in\mathscr A$ 有真实展开
$$
Z=\sum_{r=0}^{D-1}C^r(I_D\otimes Z_{r,L}),\qquad
\Phi_L(Z)=Z_{0,L}.
\tag{1}
$$
当 $0<r<D$ 时，$C^r$ 把低位剩余类 $i$ 送到 $i+r\bmod D$，不可能保留同一剩余类。故全部 $D$ 个原对角块都相等：
$$
Z_{ii}^{\mathrm{block}}=\Phi_L(Z)\qquad(0\le i<D).
\tag{2}
$$
这包括完整回绕来源，不是将 $C$ 换成纯幂零头。

对 $R\in\mathscr A$，旧稿 (5) 已精确给
$$
\Phi_L(CR)=\beta_{D-1}B_L R_{D-1,L},\qquad
\|\Phi_L(CR)\|\le w_L\|R\|.
\tag{3}
$$
原权满足 $2^Lw_L\to0$。

## 2. 正块的完整维数费用

设 $A=[A_{ij}]_{i,j<D}\ge0$，且每个对角块均为同一个 $A_0$。
正性给块 Cauchy–Schwarz：
$$
|\langle A_{ij}u,v\rangle|
\le\langle A_{jj}u,u\rangle^{1/2}
   \langle A_{ii}v,v\rangle^{1/2}
\le\|A_0\|\|u\|\|v\|.
$$
对 $x=(x_0,\ldots,x_{D-1})$ 求和，
$$
0\le\langle Ax,x\rangle
\le\|A_0\|\left(\sum_i\|x_i\|\right)^2
\le D\|A_0\|\|x\|^2.
$$
因此
$$
\boxed{\|A\|\le D\|A_0\|.}
\tag{4}
$$

记 $\Re Z=(Z+Z^*)/2$。由 (2)、(4)，对任意真正增生
$Z\in\mathscr A$，
$$
\boxed{
\|\Re Z\|\le2^L\|\Re\Phi_L(Z)\|
\le2^L\|\Phi_L(Z)\|
\qquad(L\ge1).
}
\tag{5}
$$
若 $\Re Z\ne0$，这给所有原尾上的定量下界
$\|\Phi_L(Z)\|\ge2^{-L}\|\Re Z\|$。

## 3. 主理想内的增生元严格为零

**定理。**
$$
\boxed{
C\mathscr A\cap\{Z:\Re Z\ge0\}=\{0\}.
}
\tag{6}
$$

证明：设 $Z=CR$ 且 $\Re Z\ge0$。由 (3)、(5)，
$$
\|\Re Z\|\le 2^Lw_L\|R\|\longrightarrow0.
$$
故 $\Re Z=0$。另一方面 $C,R$ 交换，所以
$$
\|Z^n\|\le\|C^n\|\,\|R\|^n,\qquad r(Z)=0.
$$
$\Re Z=0$ 使 $Z$ 反自伴，因而正规。正规拟幂零算子只有零，得 $Z=0$。证毕。

每个旋转 $e^{i\theta}Z$ 仍在同一主理想，故对任意
$0\ne Z\in C\mathscr A$ 及任意 $\theta$，$\Re(e^{i\theta}Z)$ 既非正也非负。等价地，$Z$ 的数值域不包含于任何以零为边界点的闭半平面。由数值域的凸性以及 $0\in\sigma(Z)\subset\overline{W(Z)}$，还得到
$$
\boxed{0\in\operatorname{int}W(Z)\quad(0\ne Z\in C\mathscr A).}
\tag{7}
$$
这里内点指复平面中的内点，不声称存在对全部 $Z$ 统一的圆盘半径。

## 4. 全部固定有限放大

对 $\mathbf Z\in M_d(\mathscr A)$，按原物理头重排
$\mathbb C^d\otimes\mathbb C^D\otimes H_L$。
其全部 $D$ 个对角块仍相等，均为 $\Phi_L^{(d)}(\mathbf Z)$。
因此 (5) 的常数仍是 $2^L$，不乘额外的 $d$。

若 $\mathbf Z=(I_d\otimes C)\mathbf R$，则
$$
\|\Phi_L^{(d)}(\mathbf Z)\|\le w_L\|\mathbf R\|,
$$
而
$$
\|\mathbf Z^n\|
\le\|C^n\|\,\|\mathbf R\|^n
$$
因为 $\mathbf R$ 与 $I_d\otimes C$ 交换。故对每个固定 $d\ge1$，
$$
\boxed{
M_d(C\mathscr A)\cap
\{\mathbf Z:\Re\mathbf Z\ge0\}=\{0\}.
}
\tag{8}
$$
非零 $\mathbf Z$ 同样满足 (7)。

## 5. 与已付范数逼近及平方来源的区别

[共同全部幂范数逼近稿](R12-appendix-accretive-sources-norm-approximated-by-common-power-quasiaffinities.md)构造了非零增生准亲和 $L$ 以及
$$
R_nL\in\bigcap_{k\ge1}C^k\mathscr A,\qquad
\|R_nL-L\|\longrightarrow0.
$$
(6) 说明每一个非零 $R_nL$ 都不能增生；其数值域反而满足 (7)。
因此范数收敛到一个非零增生元，与所有逼近元均不增生完全相容。

[实际范数理想稿](R12-appendix-actual-norm-ideal-full-multipliers-quasimultipliers-and-common-inverse-core.md)中的
$\mathscr B=\overline{L\mathscr A}$ 有收缩近似单位，并已付
$\overline{C\mathscr B}=\mathscr B$。仍有
$$
C\mathscr B\cap\{Z:\Re Z\ge0\}=\{0\}.
$$
所以不能仅从该稠密主理想和 $\mathscr B$ 的实正近似单位，推出某个非零实际 $CP$ 增生。特别，把原 $C$ 写成两个增生交换子之商的方案，不能用“分子取 $CP$”自动完成。

本稿不处理任意相似后的数值域，也不从 (8) 推一般复平方关系
$Y^2=CP^2$ 无解；一个平方本身无需增生。实际非局部分母及其双来源平方费用仍开放。
