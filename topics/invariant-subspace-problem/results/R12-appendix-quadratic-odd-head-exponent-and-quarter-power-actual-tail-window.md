# R12 附录：原奇阶证书的二次幂指数、全部整数费用与四分之一次数窗

日期：2026-11-29（Asia/Taipei）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**状态：完整纯证明，没有数学执行。** [原显式奇阶费用稿](R12-appendix-explicit-integer-odd-order-cost-and-growing-actual-tail-powers.md)使用 $2^{k+2}$ 次幂来检测奇阶 $2k+1$。本稿在同一个普通整数多项式理想中增加第二种权，证明所需幂次可以改成
$$
N_k=(k+1)(k+2)+2.
$$
这不是对原指数常数的微调：同一实际 Gamma 尾幂现在允许 $k=o(L^{1/4})$，并有一个正的 $L^{1/4}$ 临界窗口。全部原回绕、同一个 $Q$ 和整数乘子费用均保留。该指数在明列偶系数子理想中的精确最优性另见[有限交错和证明](R12-appendix-sharp-quadratic-nilpotence-order-of-complete-odd-head-coefficient-ideal.md)；实际源还给低奇系数关系，本稿没有支付全部低阶理想的最优指数。任意未知平坦分母也不被当作本文纯尾来源。

## 1. 同一个普通整数理想

固定 $k\ge0$，记
$$
n=2k+1,\qquad
c_l=\sum_{j=0}^l x_jx_{l-j},\qquad
J=(c_0,c_2,\ldots,c_{2k})
\subset\mathbb Z[x_0,\ldots,x_n].
$$
令
$$
W_k=\frac{(k+1)(k+2)}2,\qquad
r_k=W_k+1,\qquad
N_k=2r_k.
\tag{1}
$$

本稿的代数结论是
$$
\boxed{c_n^{\,r_k}\in J.}
\tag{2}
$$
从而存在齐次整数多项式 $H_{2i},H_*$，使普通多项式恒等式
$$
\boxed{
q^{N_k}
=\sum_{i=0}^k H_{2i}c_{2i}
 +H_*(q^2-c_n)
}
\tag{3}
$$
成立。每个乘子的总次数为 $N_k-2$，并可同时满足
$$
\boxed{
\sum_{i=0}^k\|H_{2i}\|_1+\|H_*\|_1
\le \widehat{\mathcal C}_k
:=2(2k+3)^{\,r_k(k^2+k+2)+1}.
}
\tag{4}
$$
这里 $\|\cdot\|_1$ 是全部整数系数的绝对值和。恒等式不局部化、不逆任何变量，也不先把原系数放到字符或标量商中。

## 2. 第一种权只负责有限终止

把高变量放入系数环
$$
\mathcal R=\mathbb Z[x_{k+1},\ldots,x_n].
$$
对低变量 $x_0,\ldots,x_k$ 赋权
$$
u_i=1+(2k+1)i-i^2,\qquad
1\le u_i\le u_k=k^2+k+1.
\tag{5}
$$
这些低权严格递增。原生成元恰为
$$
c_{2i}=x_i^2+2\sum_{h=0}^{i-1}x_hx_{2i-h}.
\tag{6}
$$
若 $2i-h\le k$，有
$$
u_h+u_{2i-h}=2u_i-2(i-h)^2<2u_i.
$$
若 $2i-h>k$，后一个因子属于系数环，残项低权只有
$u_h<u_i<2u_i$。因此每次代换
$$
x_i^2\longmapsto-2\sum_{h<i}x_hx_{2i-h}
\tag{7}
$$
都使每个残项的 $u$ 权至少下降 1，有限除法必终止。$i=0$ 的规则是 $x_0^2\mapsto0$。

按该低权、再按固定单项式序，(6) 的首项为两两互素的 $x_i^2$。这给出系数环 $\mathcal R$ 上的首一 Gröbner 基；不需要把 $\mathcal R$ 换成域。具体地，若写 $c_{2i}=x_i^2+s_i$，两首项的唯一不同变量临界组合有
$$
x_j^2c_{2i}-x_i^2c_{2j}
=s_i c_{2j}-s_j c_{2i},
$$
右侧的首单项式严格更小。也可直接看两次替换都到达 $s_is_j$。配合严格下降的 $u$ 权，所有完全余式唯一，且只含低变量平方自由的单项式。这一段与原稿的终止来源一致。

## 3. 第二种权支付新的二次幂次

现在另赋权
$$
v_i=k+1-i\quad(0\le i\le k),\qquad
v_i=0\quad(k<i\le n).
\tag{8}
$$
这不是除法的终止序；它用于跟踪已经终止的原代换。

在 (7) 中，若 $2i-h\le k$，则
$$
v_h+v_{2i-h}=2v_i.
$$
若 $2i-h>k$，则
$$
v_h-2v_i
=(k+1-h)-2(k+1-i)
=2i-h-k-1\ge0.
\tag{9}
$$
所以每次原代换都不降低 $v$ 权。

另一方面，
$$
c_n=2\sum_{i=0}^k x_i x_{n-i}.
$$
每项恰有一个低变量，且其 $v$ 权至少为 1。因此
$c_n^{r_k}$ 的每个单项式的 $v$ 权至少为 $r_k$。完成上一节的除法后，每个尚存单项式仍必须有 $v$ 权至少 $r_k$。

但任何低变量平方自由单项式的 $v$ 权最多为
$$
\sum_{i=0}^k v_i=1+2+\cdots+(k+1)=W_k<r_k.
$$
故完全余式只能是零。这直接证明 (2)，没有借旧的指数次幂理想包含，也没有执行系数计算。

两个权各司其职：$u$ 严格下降保证终止；$v$ 不下降排除任何可能的标准余项。不能用后一个权单独宣称除法终止。

## 4. 所有整数乘子的显式费用

保留上述有限除法每一步使用的生成元，得到
$$
c_n^{r_k}=\sum_{i=0}^k H_{2i}c_{2i}.
\tag{10}
$$
令 $B=2(k+1)$、$U=k^2+k+1$。初始系数绝对值和至多 $B^{r_k}$，每个初始单项式的 $u$ 权至多 $r_kU$。

每次 (7) 记录一个理想乘子项，并产生系数绝对值总和至多原项 $2k$ 倍的残项。沿每条分支，$u$ 权至少下降 1；因此不利用任何分支间抵消，也有
$$
\sum_i\|H_{2i}\|_1
\le B^{r_k}\sum_{s=0}^{r_kU}(2k)^s
\le B^{r_k}(2k+1)^{r_kU+1}.
\tag{11}
$$
$k=0$ 时没有残项，同一估计仍成立。

再用普通恒等式
$$
q^{2r_k}-c_n^{r_k}
=(q^2-c_n)\sum_{j=0}^{r_k-1}
q^{2(r_k-1-j)}c_n^j.
$$
其最后乘子的系数绝对值和不超过
$$
\sum_{j=0}^{r_k-1}B^j\le(B+1)^{r_k}.
$$
与 (11) 相加即得 (4)。所有规则保持通常总次数，所以 (3) 的每个乘子都确为 $N_k-2$ 次齐次式。

特别地，
$$
N_k=k^2+3k+4,\qquad
\frac{\log\widehat{\mathcal C}_k}{N_k}
=O((k+1)^2\log(k+2)).
\tag{12}
$$
增长的次数及其乘子费用在这里已同时付清。

## 5. 接回同一原 Haar 头、全部回绕和同一 $Q$

固定原 Haar 尾 $C=A^{(m_0)}$，使用
$$
a_j=\alpha_{m_0+j},\qquad
\beta_s=\prod_{h=1}^s a_{v_2(h)},\qquad
\eta_j=a_{j+1}/a_j.
$$
取完整头 $D=2^L$，实际尾为 $B_L=A^{(m_0+L)}$。假设
$$
Y^2=C^n(I_D\otimes Q^2),\qquad
Y\in C',\quad Q\in B_L',\quad n<D.
\tag{13}
$$
同一原展开为
$$
Y=\sum_{i=0}^{D-1}C^i(I_D\otimes A_i),
\qquad
\|A_i\|\le\frac{\|Y\|}{\beta_i}.
$$
所有 $A_i,Q$ 都属于同一个交换的实际尾交换子代数。对 $0\le l\le n$，
$$
\sum_{i=0}^l A_iA_{l-i}+E_l
=\mathbf1_{\{l=n\}}Q^2,
\qquad
E_l=\beta_{D-1}B_L
\sum_{i=l+1}^{D-1}A_iA_{D+l-i}.
\tag{14}
$$
高列并未删除。

沿用[完整固定奇阶原稿](R12-appendix-fixed-analytic-factors-of-accretive-denominators-and-all-odd-head-orders.md)的真实回绕比值和求和，令
$$
K=\lceil\log_2(n+1)\rceil,\quad L\ge K,\qquad
\mathcal B_n=(n+1)a_{K-1}^{-n},
$$
$$
\tau_L=a_L\sum_{j=0}^{L-1}
\frac{2^{L-j-1}}{a_j}\le2\eta_{L-1}.
\tag{15}
$$
便有
$$
\max_{0\le l\le n}\|E_l\|
\le\mathcal B_n\tau_L\|Y\|^2.
$$
这里只引用已付的原回绕估计；新增的代数乘子是 (3)–(4)。

把 $x_i=A_i$、$q=Q$ 代入 (3)。低变量全部满足
$\|A_i\|\le\|Y\|/\beta_n$，故
$$
\boxed{
\|Q^{N_k}\|
\le\widehat{\mathcal C}_k\mathcal B_n\tau_L\|Y\|^2
\left(1+\frac{\|Y\|}{\beta_n}+\|Q\|\right)^{N_k-2}.
}
\tag{16}
$$
这仍是同一个实际 $Y$ 和同一个 $Q$ 的估计。没有把 $\|Q^{N_k}\|$ 的信息反转为 $\|Q\|$ 的上界。

还可保留一个完整误差项。若 (13) 改成
$$
Y^2=C^n(I_D\otimes Q^2)+\Delta,\qquad \Delta\in C',
$$
则原头系数满足 $\|\Delta_l\|\le\|\Delta\|/\beta_l$。于是准确地有
$$
\boxed{
\|Q^{N_k}\|
\le\widehat{\mathcal C}_k
\left(\mathcal B_n\tau_L\|Y\|^2+\frac{\|\Delta\|}{\beta_n}\right)
\left(1+\frac{\|Y\|}{\beta_n}+\|Q\|\right)^{N_k-2}.
}
\tag{17}
$$
若原误差另有实际因式 $\Delta=C^nH$，则
$\|\Delta\|/\beta_n\le\|H\|$。不能在没有该因式时省略 $\beta_n^{-1}$。

## 6. 同一实际 Gamma 尾幂的新移动窗口

使用[原头尾分母稿](R12-appendix-accretive-denominator-exact-tail-ranges-and-same-numerator-logarithmic-fees.md)的实际行
$$
Z_L=I+\sum_{j\ge L}(j+1)^{-1}V_j,\qquad
Q_{\theta,L}=Z_L^{-\theta}.
$$
先固定实数 $\theta>0$。对每个整数 $N\ge1$，原幂律给
$$
Q_{\theta,L}^{N}=Z_L^{-N\theta}.
$$
这些算子均为收缩。令 $\Lambda=I+\mathcal N$ 为原物理孔数权，$D_0$ 为前稿的实际行常数。直接把参数 $N\theta$ 代入原 Gamma 向量估计，得到
$$
\boxed{
\|(Q_{\theta,L}^{N}-I)x\|
\le\frac{N\theta D_0}{\sqrt L}\|\Lambda x\|,
\qquad x\in D(\Lambda).
}
\tag{18}
$$
现在取 $N=N_{k_L}=k_L^2+3k_L+4$。若
$$
k_L=o(L^{1/4}),
\tag{19}
$$
则 (18) 的右侧趋零。由收缩性及稠密域，真正有
$$
Q_{\theta,L}^{N_{k_L}}\longrightarrow I
\quad\text{强*}.
\tag{20}
$$
伴随部分也由收缩性直接得到：若收缩 $T_L\to I$ 强，则
$\|(T_L^*-I)x\|^2\le2\|x\|^2-2\Re\langle T_L^*x,x\rangle\to0$。
这里 (20) 来自 (18) 的增长参数估计，不是从固定次幂的收敛推出。

还存在正的临界窗口。原单位真空 $\Omega$ 满足
$\|\Lambda\Omega\|=1$。定义
$$
\kappa_\theta=\frac1{4\sqrt{1+\theta D_0}}.
$$
若
$$
0\le k_L\le\kappa_\theta L^{1/4},
\tag{21}
$$
则
$$
\limsup_{L\to\infty}
\frac{N_{k_L}\theta D_0}{\sqrt L}
\le\frac{\theta D_0}{16(1+\theta D_0)}
<\frac1{16}.
$$
因此对充分大的 $L$，
$$
\boxed{\|Q_{\theta,L}^{N_{k_L}}\Omega\|\ge\frac12.}
\tag{22}
$$
临界窗口只据此声称实际下界；没有声称 (21) 本身使移动幂强趋 $I$。

## 7. 原移动奇阶来源的完整范数下界

假设 $Y_L$ 是真正的有界原来源
$$
Y_L^2=C^{2k_L+1}Q_{\theta,L}^{\,2},
\qquad Y_L\in C',
\tag{23}
$$
且对应完整头条件及 (22) 成立。记
$$
n=2k_L+1,\quad N=N_{k_L},\quad
M_*=\max(1,\|Y_L\|).
$$
因为 $\|Q_{\theta,L}\|\le1$、$\beta_n\le1$，
$$
1+\|Y_L\|/\beta_n+\|Q_{\theta,L}\|
\le3M_*/\beta_n.
$$
由 (16) 和 (22)，
$$
\boxed{
\log M_*
\ge
\frac{-\log(2\widehat{\mathcal C}_{k_L}\mathcal B_n\tau_L)}{N}
-\left(1-\frac2N\right)\log\frac3{\beta_n}.
}
\tag{24}
$$
原 [R9 权公式](R9-radial-odometer-and-nilpotent-approximants.md)给
$-\log\eta_{L-1}\ge770\,16^{m_0+L-1}$，故
$$
\log M_*
\ge
\frac{770\,16^{m_0+L-1}
-\log(4\widehat{\mathcal C}_{k_L}\mathcal B_n)}{N_{k_L}}
-\left(1-\frac2{N_{k_L}}\right)\log\frac3{\beta_n}.
\tag{25}
$$

为明确所有移动次数费用，仍可用原显式常数
$$
K_0=\frac{1180}{3}16^{m_0},\qquad
-\log a_j\le K_0\,16^j.
$$
实际 $v_2$ 计数给
$$
-\log\beta_n\le\frac{8K_0}{7}n^4,\qquad
\log\mathcal B_n\le\log(n+1)+K_0n(n+1)^4.
\tag{26}
$$
结合 (12) 以及 $N_k\ge(k+1)^2$，可选仅依赖 $m_0$ 的有限常数 $A_{m_0}$，使
$$
\boxed{
\log\max(1,\|Y_L\|)
\ge
\frac{770\,16^{m_0+L-1}}{k_L^2+3k_L+4}
-A_{m_0}(k_L+1)^4.
}
\tag{27}
$$

在正临界窗口 (21) 内，$N_{k_L}\le C_\theta\sqrt L$ 对充分大的 $L$ 成立。因此
$$
\boxed{
\log\max(1,\|Y_L\|)
\ge c_{m_0,\theta}\frac{16^L}{\sqrt L}
-O_{m_0,\theta}(L),
\qquad c_{m_0,\theta}>0.
}
\tag{28}
$$
任何 $\exp(O(L^b))$ 的固定有限 $b$ 预算都不能满足这个同源必要下界。与原稿仅对数增长的 $k_L$ 窗口不同，这里真实允许一个正的 $L^{1/4}$ 窗口。

## 8. 复参数仍保原 Gamma 费用

固定 $\theta=a+ib$，$a>0$。原向量界准确变为
$$
\|(Q_{\theta,L}^{N}-I)x\|
\le
\frac{\Gamma(Na+1)}{|\Gamma(N\theta)|}
\frac{D_0}{\sqrt L}\|\Lambda x\|.
\tag{29}
$$
因此任何使该右侧趋零的移动次数，仍对 $\Omega$ 支付 (22)；不能把这些复幂当作收缩。

这里也可给明确次数窗。[DLMF 5.11.1 的扇区 Stirling 式](https://dlmf.nist.gov/5.11.E1)用于同一固定右半平面射线，直接相减得
$$
\frac{\Gamma(Na+1)}{|\Gamma(N\theta)|}
=N\sqrt{a|\theta|}\,
\exp(Nh_\theta)(1+O_\theta(N^{-1})),
$$
$$
h_\theta
=b\arg\theta+a\log\frac{a}{|\theta|}
=a\left[
\frac ba\arctan\frac ba-\frac12\log\left(1+\frac{b^2}{a^2}\right)
\right]\ge0.
\tag{30}
$$
最后的非负性可对方括号求导：导数是 $\arctan(b/a)$，且在 $b=0$ 时为零。式 (30) 在实参数时也与准确的 $\Gamma(Na+1)/\Gamma(Na)=Na$ 相符。

例如
$$
k_L=o(\sqrt{\log L})
$$
足以使 (29) 对每个固定 $x\in D(\Lambda)$ 趋零。更明确地，
$$
0\le k_L\le
\frac{\sqrt{\log L}}{2\sqrt{1+h_\theta}}
\tag{31}
$$
也足够：此时 $Nh_\theta\le(\tfrac14+o(1))\log L$，而前因子为 $O_\theta(\log L)$。

对这些复参数只主张原单位向量下界 (22)，不从稠密域直接声称缺乏一致范数界的移动幂全空间强收敛。令
$$
g_\theta=\frac{\Gamma(\Re\theta)}{|\Gamma(\theta)|},
$$
则 $\|Q_{\theta,L}\|\le g_\theta$；在 (24)–(25) 中把 3 换成 $2+g_\theta$，即可得到对应的同源范数下界，特别
$$
\log\max(1,\|Y_L\|)
\ge
\frac{770\,16^{m_0+L-1}}{N_{k_L}}
-A_{m_0,\theta}(k_L+1)^4.
\tag{32}
$$

## 9. 本稿支付和没有支付的范围

新增的是同一普通理想的二次幂指数 (2)–(4)、它在完整原回绕上的费用 (16)–(17)，以及由同一实际 Gamma 来源导出的实参数四分之一次数窗与复参数窗口。原指数次幂证书仍有效；这里只用更小的新证书强化预算。

本文没有构造 (23)，也没有把每个平坦 $P$ 变成 $Q_{\theta,L}$。要把 (27) 用于一个新的同分母平方来源，仍必须给出真实的同一 $Y$ 运输、全部原系数、准确尾分母及任何误差项的费用。即使一个新分母有强单位或属于所有 $C^rC'$，也不能据此补齐这些来源。原一般平方分子及普通不变子空间问题仍然开放。

