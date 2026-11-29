# R12 附录：奇阶原来源的显式整数费用与增长次数下的真实尾幂

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**状态：完整纯证明，没有数学执行。** [固定解析因子稿](R12-appendix-fixed-analytic-factors-of-accretive-denominators-and-all-odd-head-orders.md)给出了每个固定奇阶的有限整数乘子，但没有控制该常数随次数增长的费用。本稿给出一个明确上界，再直接估计同一实际尾分母的增长次数幂。由此得到一类移动奇阶来源的范数下界。没有把固定幂强收敛擅自用于增长次数，也没有凭这个必要费用宣称任意未知分母已被排除。

## 1. 原奇阶恒等式及新增的定量目标

令
$$
n=2k+1,\qquad r=2^{k+1},\qquad N=2r=2^{k+2},\qquad k\ge0.
$$
在整数多项式环中写
$$
d_l=\sum_{j=0}^l x_jx_{l-j},\qquad
J=(d_0,d_2,\ldots,d_{2k}).
$$
前稿的有限理想归纳已证明 $d_n^r\in J$，因此存在齐次整数多项式，使
$$
q^N=\sum_{i=0}^k H_{2i}d_{2i}+H_*(q^2-d_n).
\tag{1}
$$
本稿不另算这些系数。新增的是：可以选择 (1)，使所有乘子的系数绝对值总和满足
$$
\boxed{
\sum_{i=0}^k\|H_{2i}\|_1+\|H_*\|_1
\le \mathcal C_k:=
2(2k+3)^{\,2^{k+1}(k^2+k+2)+1}.
}
\tag{2}
$$
每个乘子仍齐次，总次数为 $N-2$。这里的范数是有限整数多项式的系数 $\ell^1$ 范数，完全不依赖后面的算子或头长度。

## 2. 只用原有限恒等式的终止除法

把 $x_{k+1},\ldots,x_n$ 放入系数环
$$
\mathcal R=\mathbb Z[x_{k+1},\ldots,x_n],
$$
对低变量 $x_0,\ldots,x_k$ 赋正整数权
$$
w_i=1+(2k+1)i-i^2,\qquad
1\le w_i\le w_k=k^2+k+1.
\tag{3}
$$
这些权严格递增。按加权次数、再按任一固定单项式序比较，有
$$
d_{2i}=x_i^2+2\sum_{h=0}^{i-1}x_hx_{2i-h},
\tag{4}
$$
且其首项恰为 $x_i^2$。

确切地说，若 $2i-h\le k$，则
$$
w_h+w_{2i-h}=2w_i-2(i-h)^2<2w_i.
$$
若 $2i-h>k$，第二因子在系数环内，剩余低权为
$w_h<w_i<2w_i$。所以用 (4) 替换任一 $x_i^2$ 时，每个残余项的低权至少下降 1；整个除法必在有限步内结束。

这些首一式的首单项式两两互素，故它们给出对系数环 $\mathcal R$ 也有效的首一 Gröbner 基。这里不需要把系数环变成域。为明确这个事实的有限来源，写 $d_{2i}=x_i^2+s_i$。消去任意两首项的组合满足
$$
x_j^2d_{2i}-x_i^2d_{2j}
=s_i d_{2j}-s_j d_{2i},
$$
右侧两项的首单项式均严格小于 $x_i^2x_j^2$。在任意理想表示中，反复用此等式降低相消的最大首单项式，即是通常的首一除法判据。因此理想内多项式的完全余式为零，且上述论证不作任何系数除法。

将这个终止除法用于已知的 $d_n^r\in J$，其余式确为零。保留每一步实际使用的 $d_{2i}$，便得到普通整数多项式表示
$$
d_n^r=\sum_{i=0}^k H_{2i}d_{2i}.
\tag{5}
$$

## 3. 全部乘子系数的显式费用

因为 $n=2k+1$，
$$
d_n=2\sum_{i=0}^k x_ix_{n-i}.
$$
每项恰有一个低变量，故 $d_n^r$ 的系数绝对值和至多
$$
B^r,\qquad B=2(k+1),
$$
且每个初始单项式的低权至多
$$
W=r(k^2+k+1).
\tag{6}
$$
每次 (4) 的代换记录一个理想乘子项，并产生至多 $k$ 个残余项；这些残余项的系数绝对值总和至多原项的 $2k$ 倍。每条分支的低权严格下降，所以长度至多 $W$。即使完全不利用不同分支间的抵消，所有记录下来的乘子系数仍满足
$$
\sum_i\|H_{2i}\|_1
\le B^r\sum_{s=0}^{W}(2k)^s
\le B^r(2k+1)^{W+1}.
\tag{7}
$$
$k=0$ 时 $d_0=x_0^2$ 的代换没有残余项，同一界仍成立。

再用未取任何商的普通恒等式
$$
q^{2r}-d_n^r
=(q^2-d_n)\sum_{j=0}^{r-1}q^{2(r-1-j)}d_n^j,
$$
得到 (1)，其中
$$
\|H_*\|_1\le\sum_{j=0}^{r-1}B^j\le(B+1)^r.
\tag{8}
$$
将 (6)–(8) 合并，便有
$$
B^r(2k+1)^{W+1}+(B+1)^r
\le2(2k+3)^{r(k^2+k+2)+1},
$$
即 (2)。所有代换保持通常总次数，故乘子次数始终为 $N-2$。这给出了有限纯证明，不是一次系数生成或新的符号运行。

## 4. 完整原尾的定量奇阶费用

固定原 Haar 尾 $C=A^{(m_0)}$，令
$$
a_j=\alpha_{m_0+j},\qquad
\beta_s=\prod_{h=1}^s a_{v_2(h)},\qquad
\eta_j=a_{j+1}/a_j.
$$
在完整头 $D=2^L$ 后保留实际尾 $B_L=A^{(m_0+L)}$。若
$$
Y^2=C^{2k+1}(I_D\otimes Q^2),\qquad
Y\in C',\quad Q\in B_L',\quad 2k+1<2^L,
\tag{9}
$$
则前稿完整系数展开与全部回绕估计适用。令
$$
K=\lceil\log_2(n+1)\rceil,\quad L\ge K,\qquad
\mathcal B_n=(n+1)a_{K-1}^{-n},
$$
$$
\tau_L=a_L\sum_{j=0}^{L-1}\frac{2^{L-j-1}}{a_j}
\le2\eta_{L-1},\qquad M_Y=\|Y\|.
\tag{10}
$$
将现在已经显式付清的 (2) 代入同一系数恒等式，得到
$$
\boxed{
\|Q^N\|
\le\mathcal C_k\mathcal B_n\tau_L M_Y^2
\left(1+\frac{M_Y}{\beta_n}+\|Q\|\right)^{N-2}.
}
\tag{11}
$$
所有系数均在同一个实际交换的尾代数中。没有先取尾字符、没有删除回绕，也没有从 $\|Q^N\|$ 反推 $\|Q\|$。

与固定阶结论的区别是：(2)、(10)、(11) 中每一个依赖 $k$ 的费用现在都明确保留，因此允许对实际给定的增长次数逐项比较。

## 5. 增长次数下仍是同一实际尾幂

沿用[实际头尾分母稿](R12-appendix-accretive-denominator-exact-tail-ranges-and-same-numerator-logarithmic-fees.md)的同一增生行
$$
Z_L=I+\sum_{j\ge L}(j+1)^{-1}V_j
=I_{<L}\otimes Z^{[L]},
\qquad Q_{\theta,L}=Z_L^{-\theta}.
$$
先取固定实数 $\theta>0$。这些 $Q_{\theta,L}$ 都是收缩。真实 Gamma 幂律给任何正整数 $N$
$$
Q_{\theta,L}^{N}=Z_L^{-N\theta}.
\tag{12}
$$
令 $\Lambda=I+\mathcal N$ 为原孔数权；前稿实际行估计的常数记为 $D_0$。将其 Gamma 向量界直接用于正实参数 $N\theta$，得到
$$
\boxed{
\|(Q_{\theta,L}^{N}-I)x\|
\le N\theta D_0
\left(\sum_{j\ge L}(j+1)^{-2}\right)^{1/2}
\|\Lambda x\|
\le\frac{N\theta D_0}{\sqrt L}\|\Lambda x\|,
\quad x\in D(\Lambda).
}
\tag{13}
$$
因此只要 $N_L/\sqrt L\to0$，便有
$$
Q_{\theta,L}^{N_L}\longrightarrow I\quad\text{强}.
\tag{14}
$$
向量界在稠密域成立，所有这些幂均为收缩，故能延拓到全空间。原伴随对称性也给强*，但下文只需强收敛。

(13) 是新的增长次数账。它没有从 $Q_{\theta,L}\to I$ 直接推出 (14)。若固定一个单位向量 $x\in D(\Lambda)$，还得到明确有限条件
$$
\frac{N\theta D_0\|\Lambda x\|}{\sqrt L}\le\frac12
\quad\Longrightarrow\quad
\|Q_{\theta,L}^{N}\|\ge\frac12.
\tag{15}
$$

## 6. 实际移动奇阶的下界

设每个 $L$ 都有真正的有界原来源
$$
Y_L^2=C^{\,2k_L+1}Q_{\theta,L}^{\,2},
\qquad Y_L\in C',
\tag{16}
$$
并满足上一节的有限条件 (15) 及完整头条件
$2k_L+1<2^L,\ L\ge\lceil\log_2(2k_L+2)\rceil$。记
$$
n=2k_L+1,\quad N=2^{k_L+2},\qquad
M_*=\max(1,\|Y_L\|).
$$
$\|Q_{\theta,L}\|\le1$、$\beta_n\le1$，故
$$
1+\|Y_L\|/\beta_n+\|Q_{\theta,L}\|
\le3M_*/\beta_n.
$$
将 (15) 代 (11)，便得完全显式的必要下界
$$
\boxed{
\log M_*
\ge
\frac{-\log(2\mathcal C_{k_L}\mathcal B_n\tau_L)}{N}
-\left(1-\frac2N\right)\log\frac3{\beta_n}.
}
\tag{17}
$$
由[原 R9 权公式](R9-radial-odometer-and-nilpotent-approximants.md)，
$-\log\eta_{L-1}\ge770\,16^{m_0+L-1}$。因此也有
$$
\boxed{
\log M_*
\ge
\frac{770\,16^{m_0+L-1}
      -\log(4\mathcal C_{k_L}\mathcal B_n)}{2^{k_L+2}}
-\left(1-2^{-k_L-1}\right)\log\frac3{\beta_n}.
}
\tag{18}
$$
这是同一个 $Y_L$、同一个实际纯尾分母的来源费用。

## 7. 对数增长阶仍强制远超普通预算的费用

为避免隐藏原权的次数依赖，原 R9 公式直接给
$$
-\log a_j\le K_0\,16^j,\qquad
K_0=\frac{1180}{3}16^{m_0}.
$$
按 $v_2(h)$ 计数，
$$
-\log\beta_n
\le K_0n\sum_{j=0}^{\lfloor\log_2n\rfloor}8^j
\le\frac{8K_0}{7}n^4,
\tag{19}
$$
并且
$$
\log\mathcal B_n
\le\log(n+1)+K_0n(n+1)^4.
\tag{20}
$$
结合 (2)，有
$$
2^{-k-2}\log\mathcal C_k
=O((k+1)^2\log(k+2)),\qquad
2^{-k-2}\log\mathcal B_{2k+1}=O_{m_0}((k+1)^4).
$$
所以 (18) 可简洁地写成
$$
\boxed{
\log\max(1,\|Y_L\|)
\ge
\frac{770\,16^{m_0+L-1}}{2^{k_L+2}}
-C_{m_0}(k_L+1)^4,
}
\tag{21}
$$
其中 $C_{m_0}<\infty$ 与 $L,k_L,Y_L$ 无关。

固定任意 $0<\varepsilon<1/2$。若
$$
0\le k_L\le(1/2-\varepsilon)\log_2L,
\tag{22}
$$
则 $N/\sqrt L\le4L^{-\varepsilon}\to0$，故 (15) 对充分大 $L$ 自动成立。于是 (21) 强制
$$
\log\max(1,\|Y_L\|)
\ge
c_{m_0}\frac{16^L}{L^{1/2-\varepsilon}}
-O_{m_0}((1+\log L)^4),
\qquad c_{m_0}>0.
\tag{23}
$$
因此在 (22) 下，不可能有满足 (16) 且
$\|Y_L\|\le\exp(O(L^b))$ 的完整实际来源族，其中 $b$ 是任意固定有限常数。固定次多项式或多项式对数预算当然也被排除。

本推论允许 $k_L$ 随 $L$ 无界增长；它没有把前稿的固定 $k$ 常数藏在大 O 中。

## 8. 复参数的精确条件及适用界限

对固定 $\Re\theta>0$ 的复参数，原 Gamma 幂律仍给 (12)，但不能把相应幂当成收缩。准确向量界为
$$
\|(Q_{\theta,L}^{N}-I)x\|
\le
\frac{\Gamma(N\Re\theta+1)}{|\Gamma(N\theta)|}
\frac{D_0}{\sqrt L}\|\Lambda x\|.
\tag{24}
$$
若沿所用序列这个显式右侧趋零，固定单位向量仍给
$\|Q_{\theta,L}^{N}\|\ge1/2$。在 (17)–(18) 中把 3 替成
$2+g_\theta$，其中
$g_\theta=\Gamma(\Re\theta)/|\Gamma(\theta)|$，即可得到对应下界。这里不额外宣告 (22) 对所有复参数仍足够，也不由稠密域向量界擅自推出缺乏一致范数控制的移动幂全空间强收敛。

本稿没有构造 (16)，也没有把任意平坦分母写成其中的纯尾。要把此费用用于一个新的同分母 $P$，仍须给出同一个 $Y$ 到 $Y_L$ 的真实有界运输、完整 $C^{2k_L+1}$ 来源和分母的准确尾身份或足够的误差预算。没有这些来源时，不能宣布该 $P$ 无根。原同分子平方问题及普通 ISP 继续开放。
