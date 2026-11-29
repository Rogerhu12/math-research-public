# R230 后续：原 Haar 算子所有非零列的预解式 power 指数等于一

日期：2026-11-29（Asia/Taipei）。会话 Astra-ISP-8542378f-20261127。

**状态：以下全部结论已证明。** 本稿给出逐个非零向量的下界，不只算子预解式的快型上界。半径是一列固定的真实 dyadic 半径；抽取角度允许依赖同一个向量。没有把结论改成任意固定射线下界，也没有从 power set 为单点推出不变格平凡。

## 1. 定义和原幂参数

固定原 Haar 尾
$$
(Cf)(y)=\alpha_{m_0+v_2(y)}f(y-1),\qquad
H=L^2(\mathbb Z_2,\mu),
$$
其中原权由 [R9](R9-radial-odometer-and-nilpotent-approximants.md) 给出。记
$$
\beta_0=1,\qquad
\beta_n=\prod_{a=1}^n\alpha_{m_0+v_2(a)},\qquad
d_j=\beta_{2^j},\qquad \ell_j=-\log d_j.
\tag{1}
$$
原 [R13](R13-all-normalized-powers-and-binary-cluster-set.md) 的完整幂范数与无进位乘法给
$$
\|C^n\|=\beta_n
=\prod_{\{j:b_j(n)=1\}}d_j.
\tag{2}
$$
所有 $\alpha_r$ 在 $(0,1)$ 内，所以 $0<\beta_n\le1$。

对拟幂零有界算子 $Z$ 及非零 $x$，定义
$$
k_x(Z)=\limsup_{\lambda\to0}
\frac{\log\|(\lambda I-Z)^{-1}x\|}
     {\log\|(\lambda I-Z)^{-1}\|}.
\tag{3}
$$
这是 Douglas–Yang 的 resolvent power 指数；定义及准确的不变性范围可见 Youqing Ji、Yuanhang Zhang，*On the Power Set of Quasinilpotent Operators*（2023），[arXiv:2305.09963](https://arxiv.org/pdf/2305.09963)，Definition 1.1、Proposition 1.3。一般下水平集仅先得到线性和超不变性；闭性不能自动加入。本文不需要该文的存在性结论，下面直接计算 (3)。

原对数权是
$$
-\log\alpha_r=
\frac{280}{3}16^r-90\,8^r+300\,2^r-\frac{850}{3}.
$$
在 $1,\ldots,2^j$ 中逐阶计数，得到
$$
\ell_j=(-\log\alpha_{m_0+j})
+\sum_{i<j}2^{j-i-1}(-\log\alpha_{m_0+i}).
$$
因此，令 $a=100\,16^{m_0}$，便有
$$
\boxed{\ell_j=a16^j+o(16^j).}
\tag{4}
$$
主系数准确来自
$(280/3)(1+\frac12\sum_{h\ge1}8^{-h})=100$。
其余三项按同一有限等比和均为 $o(16^j)$。

## 2. 一列固定半径的完整标量上界

对 $L\ge1$，令
$$
D=2^L,\qquad
\tau_L=\frac{\ell_L}{2D},\qquad
r_L=e^{\tau_L},\qquad
H_L=D\tau_L-\sum_{j<L}\ell_j.
\tag{5}
$$
于是
$$
\tau_L\sim\frac a2\,8^L,\qquad
H_L\sim\frac{13a}{30}\,16^L,\qquad
\frac{D\tau_L}{H_L}\longrightarrow\frac{15}{13}.
\tag{6}
$$

由 (2) 的精确二进乘积，正项级数有完整恒等式
$$
\mathcal M(r):=\sum_{n\ge0}\beta_n r^{n+1}
=r\prod_{j\ge0}(1+d_jr^{2^j}).
\tag{7}
$$
在每个有限 $r$ 上绝对收敛。若 $|\lambda|=r^{-1}$，原预解式 Neumann 级数在算子范数中收敛，并给
$$
\|(\lambda I-C)^{-1}\|\le\mathcal M(r).
\tag{8}
$$
这里包含全部原幂，没有用删掉最后 carry 的有限矩阵替代。

下面验证 (5) 的精确主项：
$$
\boxed{\log\mathcal M(r_L)=H_L+o(1).}
\tag{9}
$$
由 (7)，左侧减 $H_L$ 等于
$$
\sum_{j<L}\log\!\left(1+e^{-(2^j\tau_L-\ell_j)}\right)
+\sum_{j\ge L}\log\!\left(1+e^{2^j\tau_L-\ell_j}\right).
\tag{10}
$$
选固定 $j_0$，使 $j\ge j_0$ 时
$$
\frac34a16^j\le\ell_j\le\frac54a16^j.
$$
对 $j_0\le j<L$，有
$$
2^j\tau_L-\ell_j
\ge\frac7{32}a\,2^j8^L.
$$
对 $j\ge L$，有
$$
\ell_j-2^j\tau_L\ge\frac18a16^j.
$$
第一和中剩余有限个 $j<j_0$ 的指数也趋正无穷。以
$\log(1+t)\le t$ 分别估计，(10) 趋零，得到 (9)。

## 3. 同一个任意向量的实际输入柱

固定 $x\ne0$ 及整数 $K\ge1$。对 $L>K$ 令
$$
E_{L,K}=
\{y:0\le y\bmod 2^L<2^{L-K}\}.
\tag{11}
$$
该事件只规定第 $L-K,\ldots,L-1$ 位全为零。它与任何固定低位柱最终独立。因此先对有限柱函数、再用 $L^1$ 逼近 $|x|^2$，得到
$$
\int_{E_{L,K}}|x|^2\,d\mu
\longrightarrow 2^{-K}\|x\|^2.
\tag{12}
$$
这一步保持同一个原向量 $x$，没有把移动输入的弱收敛当成非零强极限。

(11) 是 $D/2^K$ 个模 $D$ 柱的无交并。由 (12)，充分大 $L$ 时存在
$$
0\le k_L<D/2^K,\qquad
\left\|\mathbf1_{\{y\equiv k_L\pmod D\}}x\right\|
\ge\frac{\|x\|}{\sqrt{2D}}.
\tag{13}
$$
令 $n_L=D-1-k_L$。从这个输入柱运行原 $C^{n_L}$，低位路径从 $k_L$ 到 $D-1$，不跨越模 $D$ 的末边；高尾变量准确不变。路径权为
$$
\prod_{a=k_L+1}^{D-1}\alpha_{m_0+v_2(a)}
=\frac{\beta_{D-1}}{\beta_{k_L}}
\ge\beta_{D-1}.
$$
原平移是双射，所以来自其他输入柱的项不会在这一个输出柱产生相消。于是
$$
\boxed{
\|C^{n_L}x\|
\ge\beta_{D-1}\frac{\|x\|}{\sqrt{2D}}.
}
\tag{14}
$$
(14) 是完整原算子的真实列下界；它未要求 $x$ 正、连续、循环或属于任何已知范围域。

## 4. 全部非零列的指数

原向量值整函数
$$
F_x(z)=\sum_{n\ge0}z^{n+1}C^nx
=z(I-zC)^{-1}x
$$
在圆 $|z|=r_L$ 上的 Cauchy 系数界给
$$
\max_{|z|=r_L}\|F_x(z)\|
\ge r_L^{n_L+1}\|C^{n_L}x\|.
$$
选择达到最大值的角度，并令对应 $\lambda_L=z^{-1}$。由
$\beta_{D-1}=\prod_{j<L}d_j$、(13)–(14)，
$$
\log\|(\lambda_L I-C)^{-1}x\|
\ge H_L-k_L\tau_L-\frac12\log(2D)+\log\|x\|.
\tag{15}
$$
另一方面 (8)–(9) 给
$$
\log\|(\lambda_L I-C)^{-1}\|\le H_L+o(1).
$$
分子最终为正；用 $k_L<D/2^K$ 及 (6)，得到
$$
k_x(C)\ge1-\frac{15}{13}\,2^{-K}.
$$
任意算子的向量预解式范数不超过其算子范数乘 $\|x\|$，所以 $k_x(C)\le1$。再令固定整数 $K\to\infty$，得到

**定理 4.1。**
$$
\boxed{k_x(C)=1\quad\text{对每个 }x\ne0,\qquad
\Lambda(C)=\{1\}.}
\tag{16}
$$

证明的极限顺序是先固定 $K$，令 $L\to\infty$，再令 $K\to\infty$。所选角度允许随 $L,K,x$ 改变；(16) 不声称任何固定射线有同样的比值极限。

同一证明立即适用于任意非零闭 $C$ 不变空间 $M$ 的限制：$C_M$ 拟幂零，预解式是原预解式在 $M$ 上的限制，故其算子范数上界仍为 (8)，而 (15) 对 $x\in M\setminus\{0\}$ 完全不变。因此
$$
\boxed{\Lambda(C_M)=\{1\}\quad(M\ne0,\ CM\subset M).}
\tag{17}
$$
这里没有把 (17) 自动推广到任意未知旗子商。

## 5. 已构造半值域模型的准确运输

沿用[实际极分解模型](R12-appendix-actual-polar-half-range-model-and-completely-contractive-commutant-source.md)的准亲和 $X$ 和 $T=T_P$：
$$
CX=XT,\qquad
\|p(T)\|\le\|p(C)\|.
$$
完全收缩同态作用于实际预解式给
$$
\|(\lambda I-T)^{-1}\|
\le\|(\lambda I-C)^{-1}\|.
\tag{18}
$$
而交织直接给
$$
(\lambda I-C)^{-1}Xh=X(\lambda I-T)^{-1}h.
\tag{19}
$$
对任意 $h\ne0$，$Xh\ne0$；对同一个 $Xh$ 使用 §3–4 的半径与角度。(19) 只损失固定因子 $\|X\|$，(18) 保留原完整上界。因此
$$
\boxed{k_h(T_P)=1\quad(h\ne0).}
\tag{20}
$$
同理，每个非零闭 $T_P$ 不变限制上的全部非零列指数也为 $1$。

## 6. 若有有界整数根，其全部非零列仍为指数一

更一般地，设 $T$ 是 §4 的 $C$、其非零不变限制，或 §5 的实际模型及其非零不变限制。若存在有界 $R$ 及整数 $b\ge1$ 满足
$$
R^b=T,
$$
则 $R$ 拟幂零且单射。

固定 $h\ne0$。取前面已经获得的 $\lambda_L$；选任意 $z_L^b=\lambda_L$，令 $\omega$ 遍历全部 $b$ 次单位根。部分分式恒等式为
$$
(\lambda_L I-T)^{-1}
=\frac1{b z_L^{b-1}}
\sum_{\omega^b=1}\omega\,
(z_L\omega I-R)^{-1}.
\tag{21}
$$
所以至少一个 $\omega_L$ 满足
$$
\|(z_L\omega_L I-R)^{-1}h\|
\ge |z_L|^{b-1}
\|(\lambda_L I-T)^{-1}h\|.
\tag{22}
$$
同时从有限因式分解，
$$
(zI-R)^{-1}
=\left(\sum_{j=0}^{b-1}z^{b-1-j}R^j\right)
(z^b I-T)^{-1}.
$$
对 $|z|\le1$，前一因子范数至多
$B_R=\sum_{j=0}^{b-1}\|R^j\|$，从而
$$
\|(z_L\omega_L I-R)^{-1}\|
\le B_R\|(\lambda_L I-T)^{-1}\|
\le B_R e^{H_L+o(1)}.
\tag{23}
$$
(22) 相对 (15) 只增加
$-(b-1)\tau_L/b$，而 $\tau_L/H_L\to0$。
仍先固定 $K$、再令 $L\to\infty$、最后 $K\to\infty$，得到
$$
\boxed{k_h(R)=1\quad(h\ne0).}
\tag{24}
$$
(24) 是有界根若存在时必须满足的真实性质，没有构造这样的根，也没有否定一般复对称根。

## 7. 与不变空间目标的关系

旧快型整函数估计只付预解式算子上界；本稿用原无回绕路径、远位窗口质量和逐向量 Cauchy 抽取得到匹配的对数下界。它对所有原向量成立，不仅适用于已知循环或有界乘法来源。

因此 Douglas–Yang 指数的不同水平不能在本原算子、其限制或上述实际外部模型中区分不变空间。该指数为单点并不意味着所有非零向量循环，也不意味着普通或超不变格平凡。原平方根来源及普通 ISP 的存在性仍开放。
