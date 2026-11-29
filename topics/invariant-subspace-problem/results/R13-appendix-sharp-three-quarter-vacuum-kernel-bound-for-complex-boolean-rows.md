# R13 短附录：有限复线性纯块的真空核最大值准确为四分之三

日期：2026-11-29（Asia/Taipei）。会话：Astra-ISP-8542378f-20261127，stable_kernel_return。AI-assisted，GPT-6 Astra Pro。

**状态：完整证明。** 本稿给任意有限复系数纯 Boolean 线性块的统一最优常数及全部全局等号情形。它加强 [远尾复行附录](R13-appendix-complex-moving-tail-rows-and-sharp-strong-source-lower-bound.md) 中由四阶矩得到的纯块 $4/5$ 界；该附录的实际 carry 强来源 $1/2$ 下界及其证明不需改动。

## 1. 结论与有效位数

在有限物理块
$$
H_q=(\mathbb C^2)^{\otimes q},\qquad
\Omega_q=2^{-q/2}\sum_{S\subseteq\{1,\ldots,q\}}e_S
$$
上，令 $E_j$ 把第 $j$ 位由 $0$ 升为 $1$，遇到该位已经为 $1$ 时给零。取不全为零的复系数 $b_j$，置
$$
D=\sum_{j=1}^q b_jE_j,\qquad
m=\#\{j:b_j\ne0\}\ge1.
$$
记 $P_D$ 为 $\ker D$ 的正交投影。

**定理。**
$$
\boxed{
\|P_D\Omega_q\|^2\le
\begin{cases}
\frac12,&m\text{ 为奇数},\\[2mm]
\displaystyle\frac12+\frac{\binom m{m/2}}{2^{m+1}},
&m\text{ 为偶数}.
\end{cases}}
\tag{1}
$$
因此
$$
\boxed{\displaystyle
\sup_{\substack{q\ge1\\D\ne0}}\|P_D\Omega_q\|^2=\frac34.
}
\tag{2}
$$
(2) 取等号当且仅当恰有两个非零系数，且它们互为相反数。式 (1) 仅作为按有效位数给出的上界；不声称它对每个 $m$ 都是最优值。

## 2. 物理低半层的代数单射性

零系数对应的位只张量恒等。重排位后可删去这些位；真空是张量乘积，故 $\|P_D\Omega_q\|$ 不变。以下所有 $m$ 个系数均非零。

令 $\mathcal H_k$ 为恰有 $k$ 个物理占据位的子空间。它们两两正交，且 $D\mathcal H_k\subseteq\mathcal H_{k+1}$。这里是物理占据次数，不是 Walsh 次数。

设
$$
L=\sum_{j=1}^mE_j,\qquad F=L^*,\qquad
\mathcal N|_{\mathcal H_k}=kI.
$$
同位矩阵单位与异位交换性给
$$
[F,L]=mI-2\mathcal N.
\tag{3}
$$
若 $u\in\mathcal H_k$ 且 $Lu=0$，则
$$
(m-2k)\|u\|^2
=\langle[F,L]u,u\rangle
=\|Lu\|^2-\|Fu\|^2
=-\|Fu\|^2.
$$
所以 $k<m/2$ 时必有 $u=0$。

定义有限可逆对角算子
$$
R e_S=\left(\prod_{j\in S}b_j\right)e_S.
$$
它保持每个 $\mathcal H_k$，且 $D=RLR^{-1}$。因此 $D$ 在所有 $k<m/2$ 层也单射。这里只转移代数单射性，不用 $R$ 转移任何 Hilbert 范数或正交投影。

由于不同输入层的输出属于不同的物理层，
$$
\ker D=\bigoplus_{k=0}^{m}\ker(D|_{\mathcal H_k})
\subseteq\bigoplus_{k\ge\lceil m/2\rceil}\mathcal H_k.
\tag{4}
$$

## 3. 原真空的层质量与全局等号

原真空在 $\mathcal H_k$ 上的平方质量为
$$
\|P_{\mathcal H_k}\Omega_m\|^2=2^{-m}\binom mk.
$$
由 (4)，
$$
\|P_D\Omega_m\|^2
\le2^{-m}\sum_{k=\lceil m/2\rceil}^{m}\binom mk.
\tag{5}
$$
二项式对称性正给 (1)。

奇数 $m$ 的右端为 $1/2$。若 $m=2\ell$，中央二项式比例满足
$$
\frac{\binom{2\ell+2}{\ell+1}/2^{2\ell+2}}
     {\binom{2\ell}{\ell}/2^{2\ell}}
=\frac{2\ell+1}{2\ell+2}<1.
$$
所以偶数情形在 $m=2$ 时达到最大上界 $3/4$，$m\ge4$ 时严格小于 $3/4$。

最后取 $m=2$。零层不入核，二层全部入核，一层到二层的行是 $(b_2,b_1)$。按原物理正交基直接计算，
$$
\boxed{
\|P_D\Omega_2\|^2
=\frac34-\frac{|b_1+b_2|^2}
{4(|b_1|^2+|b_2|^2)}.
}
\tag{6}
$$
故等号恰为 $b_2=-b_1\ne0$。此时核由 $e_{11}$ 与 $e_{10}+e_{01}$ 张成，其真空平方质量确为 $1/4+1/2=3/4$。连同其他 $m$ 的严格上界，证明全部全局等号情形。

## 4. 范围

(2) 是有限纯物理块的准确真空极值；零系数的任意额外位已包括在内。它也允许原无限 Haar 空间中的有限块张量恒等。

不能将 (2) 直接当作原 $N_j$ 线性行的核投影界。原实际行的 carry 由前述远尾复行附录另行支付。本文没有给未知无限闭行逐尾为零的条件，也没有据此断言原平方根来源存在或不存在。
