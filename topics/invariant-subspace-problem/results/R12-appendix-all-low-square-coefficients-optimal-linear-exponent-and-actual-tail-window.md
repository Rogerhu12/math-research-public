# R12 附录：全部低阶平方系数的最优线性幂次、显式有理费用与原尾平方根窗口

日期：2026-11-29（Asia/Taipei）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**状态：完整纯证明，没有数学执行。** [前稿的二次指数](R12-appendix-quadratic-odd-head-exponent-and-quarter-power-actual-tail-window.md)只用了低偶系数。本稿使用实际原来源同时给出的全部低系数，证明奇阶 $2k+1$ 所需的幂指数准确降为
$$
N_k=2k+4.
$$
一个有限 Jordan 模型证明它对这组完整普通多项式关系最优。全部有理乘子的总费用为 $\exp(O(k\log(k+2)))$；接回同一原 Haar 头和全部回绕后，真实正参数尾幂允许 $k=o(\sqrt L)$，并有正的 $\sqrt L$ 临界窗口。复参数得到 $k=o(\log L)$ 及正的对数窗口。这里仍未构造原平方分子，也不把多项式关系的最优指数称为原普通不变子空间问题的解。

## 1. 全部低系数及一个原三次恒等式

固定 $k\ge0$，记
$$
n=2k+1,\qquad r=k+2,\qquad N=2r=2k+4,
$$
$$
c_j=\sum_{i=0}^j a_i a_{j-i},\qquad
J_{\rm full}=(c_0,c_1,\ldots,c_{n-1})
\subset\mathbb Q[a_0,\ldots,a_n].
\tag{1}
$$
本稿要证明
$$
c_n^r\in J_{\rm full}.
\tag{2}
$$

对每个整数 $n>0$，有普通多项式恒等式
$$
\sum_{i=0}^n(n-3i)a_i c_{n-i}=0.
\tag{3}
$$
直接展开为三个下标和为 $n$ 的有序三重和。对同一个交换单项式平均三个位置，系数之和是
$3n-3(i+j+l)=0$，所以恒等式成立。特别地，
$$
\boxed{
a_0c_n=\frac1n\sum_{i=1}^n(3i-n)a_i c_{n-i}.
}
\tag{4}
$$
因此 $a_0c_n\in J_{\rm full}$，无需逆任何 $a_i$。

式 (3) 亦见 Bai–Gorsky–Kivinen, *Quadratic ideals and Rogers–Ramanujan recursions*, The Ramanujan Journal **52** (2020), 67–89，[作者原刊 PDF](https://math.aalto.fi/~kivineo3/groebner.pdf)，Lemma 2.1、式 (2.1)（印刷页 70）；原文的 $f_{j+1}$ 对应这里的 $c_j$。下面的有限归纳自含，不把无限微分理想的结论搬给有限截断，也不在最高系数可逆的开集上论证后外推退化点。

## 2. 全局线性幂次

令 $\sigma$ 表示下标移位 $\sigma(a_i)=a_{i+1}$。有
$$
\sigma(c_j)=c_{j+2}-2a_0a_{j+2}.
\tag{5}
$$

$k=0$ 时，$n=1,r=2$，直接有
$$
c_1^2=4a_1^2c_0.
\tag{6}
$$

设 $k\ge1$，并假设上一级已有
$$
c_{n-2}^{r-1}
=\sum_{j=0}^{n-3}H_j^{(k-1)}c_j.
\tag{7}
$$
对 (7) 应用 $\sigma$，利用 (5)，得到
$$
(c_n-2a_0a_n)^{r-1}
=\sum_{j=0}^{n-3}\sigma(H_j^{(k-1)})c_{j+2}
-2a_0\sum_{j=0}^{n-3}\sigma(H_j^{(k-1)})a_{j+2}.
$$
故
$$
c_n^{r-1}
=\sum_{j=0}^{n-3}\sigma(H_j^{(k-1)})c_{j+2}
+a_0D_k,
\tag{8}
$$
其中完整乘子为
$$
D_k=
2a_n\sum_{\ell=0}^{r-2}
c_n^{r-2-\ell}(c_n-2a_0a_n)^\ell
-2\sum_{j=0}^{n-3}\sigma(H_j^{(k-1)})a_{j+2}.
\tag{9}
$$
将 (8) 乘 $c_n$，再代入 (4)，立即得到
$$
\boxed{
c_n^r
=\sum_{j=0}^{n-3}c_n\sigma(H_j^{(k-1)})c_{j+2}
+\frac{D_k}{n}\sum_{i=1}^n(3i-n)a_i c_{n-i}.
}
\tag{10}
$$
这完成 (2) 的全局归纳，并明确构造了所有乘子。

这里真正新增的环节是：模 $a_0$ 可以下降两个系数下标，而再乘一次 $c_n$ 后，所有留下的 $a_0$ 项由同一原恒等式 (4) 清除。没有假设高系数无零因子，也没有丢弃退化系数环中的挠元。

## 3. 显式有理乘子费用

记 $\|H\|_1$ 为有理系数的绝对值和，并令
$$
C_k=\sum_{j=0}^{2k}\|H_j^{(k)}\|_1
$$
对应 (10) 的实际递归证书；从 (6) 取 $C_0=4$。所有 $H_j^{(k)}$ 均为通常总次数 $2r-2$ 的齐次有理多项式。

由于
$$
\|c_n\|_1=n+1,\qquad
\|c_n-2a_0a_n\|_1=n-1,
$$
(9) 给
$$
\|D_k\|_1
\le (n+1)^{r-1}-(n-1)^{r-1}+2C_{k-1}.
\tag{11}
$$
又有
$$
\frac1n\sum_{i=1}^n|3i-n|\le2n.
$$
因此 (10) 在不利用项间抵消的情况下支付
$$
C_k
\le(5n+1)C_{k-1}+2n(n+1)^{r-1}
=(10k+6)C_{k-1}+(4k+2)(2k+2)^{k+1}.
\tag{12}
$$
从而
$$
\boxed{C_k\le[12(k+1)]^{k+2}.}
\tag{13}
$$
为核实这个闭式，$k=0$ 显然。$k\ge1$ 时，把 (12) 中的归纳界除以 $[12(k+1)]^{k+2}$，所得不超过
$$
\left(\frac{k}{k+1}\right)^{k+1}
+\frac13\left(\frac16\right)^{k+1}
\le\frac12+\frac1{108}<1.
$$

再引入一个交换变量 $q$，用
$$
q^{2r}-c_n^r
=(q^2-c_n)\sum_{j=0}^{r-1}q^{2(r-1-j)}c_n^j.
$$
于是得到完整普通多项式恒等式
$$
\boxed{
q^{N_k}
=\sum_{j=0}^{2k}\mathcal H_j c_j
+\mathcal H_*(q^2-c_{2k+1}),
\qquad N_k=2k+4,
}
\tag{14}
$$
每个乘子恰为 $N_k-2$ 次齐次式，并可取
$$
\boxed{
\sum_{j=0}^{2k}\|\mathcal H_j\|_1+\|\mathcal H_*\|_1
\le\mathcal C_k:=2[12(k+1)]^{k+2}.
}
\tag{15}
$$
最后一个乘子的费用至多
$\sum_{j<r}(n+1)^j\le(n+1)^r$，故 (13) 足以推出 (15)。

式 (4) 确实除以正整数 $n$，所以 (10)、(14) 是有理证书，不能称为首一整数证书。在实际复交换算子代数中这些标量除法完全合法。特别地，
$$
\frac{\log\mathcal C_k}{N_k}
=\frac12\log(12(k+1))+\frac{\log2}{2k+4}.
\tag{16}
$$

## 4. 对全部低系数关系的最优性

令 $s=k+1$，取大小 $2s+2$ 的幂零 Jordan 矩阵 $S$：
$$
S^{2s+2}=0,\qquad S^{2s+1}\ne0.
$$
所有接下来使用的矩阵都是 $S$ 的多项式，因而互相交换。定义普通矩阵多项式
$$
F(z)=\sum_{j=0}^{s}\binom{1/2}{j}S^{2j}z^{s-j}.
\tag{17}
$$
由于 $S^{2s+2}=0$，形式二项式乘法在有限和中精确成立，给
$$
\boxed{F(z)^2=z^{2s}I+S^2z^{2s-1}.}
\tag{18}
$$
把 $a_i$ 取为 (17) 的系数，并令 $a_{s+1},\ldots,a_{2s-1}=0$，便有
$$
c_0=\cdots=c_{2s-2}=0,\qquad c_{2s-1}=S^2.
$$
因此 $c_{2k+1}^{\,k+1}=S^{2s}\ne0$，而其 $k+2$ 次幂为零。再取 $q=S$，则 $q^2=c_{2k+1}$ 且
$$
q^{2k+3}=S^{2s+1}\ne0.
$$

所以 (2) 的 $k+2$ 和 (14) 的 $2k+4$ 都是这组完整普通关系的最小通用幂指数。该模型也明确保留了全部低奇关系；它与只研究偶系数子理想的较大最优指数属于两个不同问题。最优性只指 (1)、(14) 的普通多项式关系，不声称原无限 Haar 来源的所有额外结构都已用尽。

## 5. 同一个原 Haar 头及全部实际回绕

固定原 Haar 尾 $C=A^{(m_0)}$。使用原权
$$
a_j=\alpha_{m_0+j},\qquad
\beta_h=\prod_{u=1}^{h}a_{v_2(u)},\qquad
\eta_j=a_{j+1}/a_j.
$$
本节的 $a_j$ 是物理权；上面证书的形式变量随后代为 $A_j$，两者不混。

取完整头 $D=2^L$，原尾 $B_L=A^{(m_0+L)}$，并假设真正同源关系
$$
Y^2=C^n(I_D\otimes Q^2),\qquad
Y\in C',\quad Q\in B_L',\quad n=2k+1<D.
\tag{19}
$$
[完整原头来源](R12-appendix-fixed-analytic-factors-of-accretive-denominators-and-all-odd-head-orders.md)给
$$
Y=\sum_{i=0}^{D-1}C^i(I_D\otimes A_i),
\qquad
\|A_i\|\le\frac{\|Y\|}{\beta_i}.
$$
全部 $A_i,Q$ 位于同一个交换的真实尾交换子代数，并且对每个 $0\le l\le n$，
$$
c_l(A)+E_l=\mathbf1_{\{l=n\}}Q^2,
$$
$$
E_l=\beta_{D-1}B_L
\sum_{i=l+1}^{D-1}A_iA_{D+l-i}.
\tag{20}
$$
新证书使用 (20) 中所有低 $l$，包括低奇数；这里没有删除高列或替换完整逆。

令
$$
K=\lceil\log_2(n+1)\rceil,\quad L\ge K,\qquad
\mathcal B_n=(n+1)a_{K-1}^{-n},
$$
$$
\tau_L=a_L\sum_{j=0}^{L-1}
\frac{2^{L-j-1}}{a_j}\le2\eta_{L-1}.
\tag{21}
$$
原回绕估计准确给
$$
\max_{0\le l\le n}\|E_l\|
\le\mathcal B_n\tau_L\|Y\|^2.
$$
将 $a_i=A_i,q=Q$ 代入 (14)，利用 (15) 和齐次次数，得到
$$
\boxed{
\|Q^{2k+4}\|
\le\mathcal C_k\mathcal B_n\tau_L\|Y\|^2
\left(1+\frac{\|Y\|}{\beta_n}+\|Q\|\right)^{2k+2}.
}
\tag{22}
$$
同一个 $Y$、同一个 $Q$ 及全部真实回绕都保留。

若有原误差
$$
Y^2=C^n(I_D\otimes Q^2)+\Delta,\qquad\Delta\in C',
$$
则由完整原系数界 $\|\Delta_l\|\le\|\Delta\|/\beta_l$，同证给
$$
\boxed{
\|Q^{2k+4}\|
\le\mathcal C_k
\left(\mathcal B_n\tau_L\|Y\|^2+\frac{\|\Delta\|}{\beta_n}\right)
\left(1+\frac{\|Y\|}{\beta_n}+\|Q\|\right)^{2k+2}.
}
\tag{23}
$$
只有在另有实际有界因式 $\Delta=C^nH$ 时，才可进一步用
$\|\Delta\|/\beta_n\le\|H\|$。

## 6. 正参数的实际平方根次数窗

使用[同一原头尾分母](R12-appendix-accretive-denominator-exact-tail-ranges-and-same-numerator-logarithmic-fees.md)
$$
Z_L=I+\sum_{j\ge L}(j+1)^{-1}V_j,\qquad
Q_{\theta,L}=Z_L^{-\theta}.
$$
先固定实数 $\theta>0$。对每个整数 $N\ge1$，实际幂律给
$Q_{\theta,L}^N=Z_L^{-N\theta}$，这些算子都是收缩。令
$\Lambda=I+\mathcal N$ 为原物理孔数权，$D_0$ 为原向量估计常数。直接在同一 Gamma 公式中取增长参数 $N\theta$，有
$$
\boxed{
\|(Q_{\theta,L}^N-I)x\|
\le\frac{N\theta D_0}{\sqrt L}\|\Lambda x\|,
\qquad x\in D(\Lambda).
}
\tag{24}
$$

现在 $N=N_{k_L}=2k_L+4$。因此
$$
k_L=o(\sqrt L)
\quad\Longrightarrow\quad
Q_{\theta,L}^{\,2k_L+4}\longrightarrow I
\quad\text{强*}.
\tag{25}
$$
稠密域上的估计与收缩性给强收敛；对收缩 $T_L$，
$\|(T_L^*-I)x\|^2\le2\|x\|^2-2\Re\langle T_L^*x,x\rangle$，所以伴随同样强收敛。此处确实估计了增长的幂，而非只引用每个固定幂的极限。

原真空 $\Omega$ 满足 $\|\Lambda\Omega\|=1$。更定量地，只要
$$
2(k_L+2)\theta D_0\le\frac{\sqrt L}{2},
\tag{26}
$$
便有
$$
\boxed{\|Q_{\theta,L}^{\,2k_L+4}\Omega\|\ge\frac12.}
\tag{27}
$$
例如正临界窗
$$
k_L+2\le\frac{\sqrt L}{4(1+\theta D_0)}
\tag{28}
$$
满足 (26)。对于 (28) 只声明真实下界 (27)；临界常数本身不使 (24) 的右侧趋零。

## 7. 原平方来源的完整移动范数下界

假设真正有界来源满足
$$
Y_L^2=C^{2k_L+1}Q_{\theta,L}^{\,2},\qquad Y_L\in C',
\tag{29}
$$
且完整头条件与 (27) 成立。记
$$
n=2k_L+1,\quad N=2k_L+4,\quad M_*=\max(1,\|Y_L\|).
$$
因为 $\|Q_{\theta,L}\|\le1$、$\beta_n\le1$，(22) 给
$$
\boxed{
\log M_*\ge
\frac{-\log(2\mathcal C_{k_L}\mathcal B_n\tau_L)}{N}
-\left(1-\frac2N\right)\log\frac3{\beta_n}.
}
\tag{30}
$$
原 [R9 权公式](R9-radial-odometer-and-nilpotent-approximants.md)与 (21) 给
$$
-\log\tau_L\ge770\,16^{m_0+L-1}-\log2.
$$
故
$$
\log M_*\ge
\frac{770\,16^{m_0+L-1}-\log(4\mathcal C_{k_L}\mathcal B_n)}{2k_L+4}
-\left(1-\frac2{2k_L+4}\right)\log\frac3{\beta_n}.
\tag{31}
$$

所有增长次数费用可用原常数
$$
K_0=\frac{1180}{3}16^{m_0}
$$
显式支付：
$$
-\log\beta_n\le\frac{8K_0}{7}n^4,\qquad
\log\mathcal B_n\le\log(n+1)+K_0n(n+1)^4.
\tag{32}
$$
设 $s=k_L+1$，则 $n+1=2s$、$n/N<1$。把 (15)、(32) 代回 (31)，各权费用不超过
$$
16K_0s^4+\frac{128K_0}{7}s^4,
$$
其余标量对数总费用不超过 $4s^4$。所以可直接取
$A_{m_0}=40(K_0+1)$，得到
$$
\boxed{
\log\max(1,\|Y_L\|)
\ge
\frac{770\,16^{m_0+L-1}}{2k_L+4}
-A_{m_0}(k_L+1)^4.
}
\tag{33}
$$

在正临界窗口 (28) 内，$N=O_\theta(\sqrt L)$，因此
$$
\boxed{
\log\max(1,\|Y_L\|)
\ge c_{m_0,\theta}\frac{16^L}{\sqrt L}
-O_{m_0,\theta}(L^2),
\qquad c_{m_0,\theta}>0.
}
\tag{34}
$$
与前稿相比，实际允许的奇次数从 $L^{1/4}$ 量级扩大为 $\sqrt L$ 量级。新乘子费用和同一原 $\beta_n$ 费用都已经包括，未通过重新命名来源省略它们。

## 8. 复参数的实际对数次数窗

固定 $\theta=a+ib$，$a>0$。原 Gamma 向量公式是
$$
\|(Q_{\theta,L}^N-I)x\|
\le
\frac{\Gamma(Na+1)}{|\Gamma(N\theta)|}
\frac{D_0}{\sqrt L}\|\Lambda x\|.
\tag{35}
$$
沿同一固定右半平面射线，[DLMF 5.11.1](https://dlmf.nist.gov/5.11.E1)的 Stirling 公式给
$$
\frac{\Gamma(Na+1)}{|\Gamma(N\theta)|}
=N\sqrt{a|\theta|}\,e^{Nh_\theta}
(1+O_\theta(N^{-1})),
$$
$$
h_\theta=b\arg\theta+a\log\frac{a}{|\theta|}\ge0.
\tag{36}
$$
非负性也可直接从
$t\arctan t-\tfrac12\log(1+t^2)\ge0$ 看出。吸收有限个小 $N$ 后，比例对所有 $N\ge1$ 均不超过 $C_\theta N e^{Nh_\theta}$。

现在 $N=2k_L+4$，故
$$
k_L=o(\log L)
$$
足以使 (35) 对每个固定 $x\in D(\Lambda)$ 趋零。一个正的显式窗口为
$$
0\le k_L\le\frac{\log L}{8(1+h_\theta)}.
\tag{37}
$$
此时 $Nh_\theta\le\tfrac14\log L+4h_\theta$，
所以 (35) 的右侧为 $O_\theta((1+\log L)L^{-1/4})$。特别地，(27) 对充分大的 $L$ 仍成立。

这里不把复幂当作收缩，也不从一个稠密域的收敛擅自推全空间移动幂强收敛。固定一次幂有
$$
\|Q_{\theta,L}\|\le
g_\theta:=\frac{\Gamma(a)}{|\Gamma(\theta)|}.
$$
因此只需在 (30)–(31) 中把 3 换为 $2+g_\theta$，就得到
$$
\boxed{
\log\max(1,\|Y_L\|)
\ge
\frac{770\,16^{m_0+L-1}}{2k_L+4}
-A_{m_0,\theta}(k_L+1)^4.
}
\tag{38}
$$
在窗口 (37) 内，右侧至少为
$c_{m_0,\theta}16^L/(1+\log L)-O_{m_0,\theta}((1+\log L)^4)$。

## 9. 新增范围及仍须支付的实际来源

新增结论是完整低系数理想的最优指数 $k+2$、附平方变量后的最优指数 $2k+4$、全部有理乘子的显式费用，以及这些证书在原完整头和同一实际尾 $Q_{\theta,L}$ 上的 (22)–(38)。

低偶系数子理想的较大最优指数仍然正确；本稿用了它没有包含的全部低奇系数。有限 Jordan 模型证明的是完整普通关系的最优性，并未构造新的原 Haar 平方来源。

对于一个未知平坦分母，仍需真正给出到 (19) 或 (29) 的同一有界分子运输、准确尾来源以及任何误差的 (23) 费用。属于全部 $C^rC'$、拥有强单位或具有稠密值域，本身均不支付这项运输。一般同分母平方分子及原普通不变子空间问题仍然开放。

