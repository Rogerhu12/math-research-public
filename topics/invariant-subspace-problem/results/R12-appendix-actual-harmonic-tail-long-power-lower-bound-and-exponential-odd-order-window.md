# R12 附录：原谐和尾长逆幂的真空下界与指数级奇阶来源窗口

日期：2026-11-29（Asia/Taipei）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**状态：完整纯证明，没有数学执行。** 本稿接[全部低阶系数的线性幂证书](R12-appendix-all-low-square-coefficients-optimal-linear-exponent-and-actual-tail-window.md)。增长的实际尾幂不必接近单位：本文以原真空矩和完整 carry 比较，给所有实正参数长逆幂的定量范数下界。它把同一原奇阶平方来源的可用次数窗扩大到
$$
k+1\le \frac1{10}16^{L/5}.
$$
没有把纯一位模型的谱或核转给原算子，也没有由平方范数反推根范数。

## 1. 实际尾、纯一位尾与同一闭域

固定原 Haar 尾 $C=A^{(m_0)}$，$m_0\ge0$。设
$$
N_j=C^{2^j}/\|C^{2^j}\|,\quad
V_j=(I-N_j)(I+N_j)^{-1},\quad
b_j=(j+1)^{-1}.
$$
使用原一位算子 $E_j$，有
$$
N_j=E_j+\eta_jE_j^*N_{j+1},\qquad
\|N_j-E_j\|\le\eta_j,
$$
$$
\eta_j\le e^{-770\,16^{m_0+j}},\quad
\|(I+N_j)^{-1}\|<3,\quad
\|(I+E_j)^{-1}\|=\|I-E_j\|<2.
\tag{1}
$$
[原行及完整 carry](R181-bounded-coefficient-bell-polynomial-spectrum-trichotomy.md)和[实际头尾分母](R12-appendix-accretive-denominator-exact-tail-ranges-and-same-numerator-logarithmic-fees.md)已支付
$$
Z_L=I+\sum_{j\ge L}b_jV_j,\qquad L\ge1,
\tag{2}
$$
的闭最大增生实现、$\operatorname{Re}Z_L\ge I$ 和有限柱图核心。

记 $S_j=I-2E_j$。真实 Cayley 逆差给
$$
V_j-S_j
=-2(I+N_j)^{-1}(N_j-E_j)(I+E_j)^{-1},
$$
所以
$$
K_L:=\sum_{j\ge L}b_j(V_j-S_j)
$$
在算子范数中绝对收敛，且
$$
\boxed{
\|K_L\|\le\varepsilon_L:=
\frac{24}{L+1}e^{-770\,16^{m_0+L}}.
}
\tag{3}
$$
这里用了
$\sum_{j\ge L}e^{-770\,16^{m_0+j}}\le
2e^{-770\,16^{m_0+L}}$。

在准确域 $D(Z_L)$ 上定义
$$
Z_L^0=Z_L-K_L.
\tag{4}
$$
它闭，且有限柱仍为图核心；在该核心上等于
$I+\sum_{j\ge L}b_jS_j$。
每个 $S_j$ 的实部非负，故 $\operatorname{Re}Z_L^0\ge I$。
对充分大的 $\lambda>0$，由原 $Z_L$ 的预解式和有界 $K_L$ 作 Neumann 逆，得
$\lambda+Z_L^0$ 满射。因此 $Z_L^0$ 亦最大增生。特别地，(4) 是真正的共同闭域恒等式，不是两个形式无穷和相减。

## 2. 纯尾半群的确切真空矩

设 $\Omega$ 为单位 Haar 常函数，即每位的
$(e_0+e_1)/\sqrt2$。由于 $E_j^2=0$，
$$
e^{-sS_j}=e^{-s}(I+2sE_j),\qquad
\langle e^{-sS_j}\Omega,\Omega\rangle=e^{-s}(1+s).
\tag{5}
$$
这些一位半群均为收缩。

为说明无穷乘积的实际意义，先取有限积
$$
T_{L,M}^0(t)=e^{-t}
\prod_{j=L}^{M}e^{-tb_jS_j}.
$$
对任意有限尾区间，一位真空内积为正，且
$$
1-e^{-s}(1+s)\le\frac{s^2}{2}\quad(s\ge0).
$$
于是该尾积作用在 $\Omega$ 上与 $\Omega$ 的距离平方不超过
$t^2\sum b_j^2$。这给尾积在每个有限柱向量上的 Cauchy 性，对紧时间区间统一；由收缩性延伸至全部 $H$。有限乘积因此强收敛到一个强连续收缩半群。

该半群的生成元在有限柱上为 (4) 的纯行。具体地，有限生成元作用于一个固定柱向量收敛；将
$T_{L,M}^0(t)x-x$ 写为生成元作用的时间积分再取极限，便得此生成元包含核心上的纯行。因 (4) 的闭包已最大增生，二者相同。因此
$$
\boxed{
\langle e^{-tZ_L^0}\Omega,\Omega\rangle
=e^{-t}\prod_{j\ge L}
e^{-t/(j+1)}\left(1+\frac{t}{j+1}\right)>0.
}
\tag{6}
$$
这是原 Hilbert 空间中的真矩阵元，不是一个仅形式定义的标量乘积。

置 $a=L+1$、$t\ge0$。函数
$f(x)=t/x-\log(1+t/x)$ 非负且随 $x$ 递减。积分比较给
$$
\begin{aligned}
\sum_{j\ge L}\left[\frac{t}{j+1}
-\log\left(1+\frac{t}{j+1}\right)\right]
&\le f(a)+\int_a^\infty f(x)\,dx\\
&=f(a)+(a+t)\log(1+t/a)-t\\
&\le \frac ta+t\log(1+t/a)\\
&\le t+t\log(1+t/a).
\end{aligned}
\tag{7}
$$
其中 $a\log(1+t/a)\le t$。
因此
$$
\boxed{
\langle e^{-tZ_L^0}\Omega,\Omega\rangle
\ge
\exp\!\left[-t\left(2+\log\left(1+\frac{t}{L+1}\right)\right)\right].
}
\tag{8}
$$

## 3. 正参数长逆幂及全部原 carry

两个实际生成元的实部均至少为 $I$，且有共同域上的有界差 (4)。准确 Duhamel 公式给
$$
e^{-tZ_L}-e^{-tZ_L^0}
=-\int_0^t e^{-(t-s)Z_L}K_Le^{-sZ_L^0}\,ds,
$$
从而
$$
\|e^{-tZ_L}-e^{-tZ_L^0}\|
\le t e^{-t}\varepsilon_L.
$$
在同一个 Gamma 积分中积分，得到对所有实数 $\alpha>0$，
$$
\boxed{
\|Z_L^{-\alpha}-(Z_L^0)^{-\alpha}\|
\le \alpha\varepsilon_L.
}
\tag{9}
$$
这一步不要求 $K_L$ 与纯行交换。

给 $A\ge1$，有初等估计
$$
\Gamma(A)
=\int_0^\infty
\bigl(t^{A-1}e^{-t/2}\bigr)e^{-t/2}\,dt
\le2A^{A-1}.
\tag{10}
$$
$A>1$ 时括号的最大值是
$[2(A-1)/e]^{A-1}\le A^{A-1}$；$A=1$ 直接成立。
在纯 Gamma 积分中只保留区间 $[A,A+1]$，由 (8)–(10)，
$$
\boxed{
\langle (Z_L^0)^{-A}\Omega,\Omega\rangle
\ge\frac12e^{-H(A,L)},
}
$$
$$
H(A,L):=(A+1)
\left[2+\log\left(1+\frac{A+1}{L+1}\right)\right].
\tag{11}
$$

现在给任意 $\alpha>0$，令 $A=\max(1,\alpha)$。若
$$
\boxed{
H(A,L)+\log\frac{96A}{L+1}
\le770\,16^{m_0+L},
}
\tag{12}
$$
则 $A\varepsilon_L\le\tfrac14e^{-H(A,L)}$，(9)、(11) 给
$$
\|Z_L^{-A}\Omega\|\ge\frac14e^{-H(A,L)}.
$$
若 $\alpha<1$，实际正逆幂律及收缩性给
$Z_L^{-A}=Z_L^{-\alpha}Z_L^{-(A-\alpha)}$，故
$\|Z_L^{-\alpha}\|\ge\|Z_L^{-A}\|$。于是所有 $\alpha>0$ 统一有
$$
\boxed{
\|Z_L^{-\alpha}\|\ge\frac14e^{-H(\max(1,\alpha),L)}
\quad\text{只要 (12) 成立。}
}
\tag{13}
$$
对于 $\alpha\ge1$，同一式实际已经给指定 $\Omega$ 列的下界；对于 $\alpha<1$，(13) 只使用范数的乘积比较，不额外声明同列单调性。

## 4. 新线性证书在长尾幂上的范围

固定实数 $\theta>0$，令
$$
Q_{\theta,L}=Z_L^{-\theta},\quad
s=k+1,\quad n=2k+1,\quad N=2k+4=2s+2.
$$
准确幂律给
$$
Q_{\theta,L}^N=Z_L^{-N\theta}.
$$
只考虑
$$
\boxed{1\le s\le\frac1{10}16^{L/5}.}
\tag{14}
$$
此时 $n<2^L$，所以完整原头展开合法。

令 $A=\max(1,N\theta)$。有
$$
A+1\le2+4\theta s,\qquad
H(A,L)\le(2+4\theta s)\,[2+\log(3+4\theta s)].
\tag{15}
$$
因此在 (14) 的全部整数 $k$ 上统一有
$$
H(A,L)+\log\frac{96A}{L+1}
=O_\theta((L+1)16^{L/5})
=o(16^{m_0+L}).
$$
故对充分大的 $L$，整个窗口 (14) 都满足 (12)；并且
$$
\boxed{
\|Q_{\theta,L}^{\,2k+4}\|
\ge\frac14e^{-H(\max(1,(2k+4)\theta),L)}.
}
\tag{16}
$$
另一方面，
$$
\frac{H(\max(1,N\theta),L)}{N}
\le C_\theta(1+\log(s+1)).
\tag{17}
$$
这保留了长幂的全部损失。本文并不声称窗口 (14) 内的移动幂强趋单位；它们的范数也没有被免费下界为固定正数。

## 5. 同一原平方来源的指数级次数费用

设确有原有界来源
$$
Y_L^2=C^{2k+1}Q_{\theta,L}^{\,2},
\qquad Y_L\in C',
\tag{18}
$$
其中 $Q_{\theta,L}$ 是上述实际纯尾成员，所有算子仍在原 $H$ 上。记
$$
\beta_n=\|C^n\|,\qquad
K=\lceil\log_2(n+1)\rceil,
$$
$$
\mathcal B_n=(n+1)a_{K-1}^{-n},\quad
\tau_L\le2e^{-770\,16^{m_0+L-1}},\quad
\mathcal C_k=2[12(k+1)]^{k+2}.
$$
[全低阶证书](R12-appendix-all-low-square-coefficients-optimal-linear-exponent-and-actual-tail-window.md)保留全部回绕，准确给
$$
\|Q_{\theta,L}^{\,N}\|
\le\mathcal C_k\mathcal B_n\tau_L
\|Y_L\|^2
\left(1+\frac{\|Y_L\|}{\beta_n}+\|Q_{\theta,L}\|\right)^{N-2}.
\tag{19}
$$
由于 $\|Q_{\theta,L}\|\le1$，将 (16) 代入，令
$M_*=\max(1,\|Y_L\|)$，有
$$
\log M_*\ge
\frac{770\,16^{m_0+L-1}
-H(A,L)-\log(8\mathcal C_k\mathcal B_n)}{N}
-\left(1-\frac2N\right)\log\frac3{\beta_n}.
\tag{20}
$$

沿用原实际权费用，置
$$
W=16^{m_0},\qquad K_0=\frac{1180}{3}W.
$$
则
$$
-\log\beta_n\le\frac{8K_0}{7}n^4,\qquad
\log\mathcal B_n\le\log(n+1)+K_0n(n+1)^4.
$$
与全低阶稿相同的逐项估计给
$$
\boxed{
\log M_*\ge
\frac{770\,16^{m_0+L-1}}{2k+4}
-40(K_0+1)(k+1)^4
-\frac{H(A,L)}{2k+4}.
}
\tag{21}
$$
这里额外的 $\log2/N$ 也已包含在原标量对数总预算 $4(k+1)^4$ 中。

最后把所有常数与 (14) 对齐。因为 $N=2s+2\le4s$，
$$
\frac{770\,16^{m_0+L-1}}{N}
\ge\frac{770}{64}\frac{W16^L}{s}.
$$
又因为 $W\ge1$，
$$
40(K_0+1)\le\frac{47320}{3}W,
$$
且 $s^5\le10^{-5}16^L$，所以
$$
40(K_0+1)s^4
\le\frac{47320}{300000}\frac{W16^L}{s}.
$$
由 (17)，对固定 $\theta$，充分大的 $L$ 在整个 (14) 窗口上还满足
$$
\frac{H(A,L)}N\le\frac{W16^L}{s}.
$$
因此得到一个保守但完全明确的实际来源下界：
$$
\boxed{
\log\max(1,\|Y_L\|)
\ge
5\,\frac{16^{m_0}16^L}{k+1},
\qquad
k+1\le\frac1{10}16^{L/5},
}
\tag{22}
$$
对充分大的 $L$ 成立，起点只依赖固定的 $m_0,\theta$。尤其整个窗口内
$$
\boxed{
\log\max(1,\|Y_L\|)
\ge50\,16^{m_0}16^{4L/5}.
}
\tag{23}
$$

## 6. 范围

新增输入是 (13) 的真实长逆幂下界和 (22) 的指数级奇阶窗口。它没有要求移动尾幂强趋单位；实际 carry 通过共同闭域、Duhamel 和 (3) 的误差逐项支付。纯真空矩只在这种定量比较之后才用于原算子。

本文不把 $k$ 增长时任何未知分母自动识别为同一 $Q_{\theta,L}$，也不省略将已有分子运输到 (18) 的费用。一般平坦分母、实际同分母平方分子和原普通不变子空间问题仍然开放。

