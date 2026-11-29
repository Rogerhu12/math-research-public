# R1295：两条权一 θ 级数给出异域分支近线性的二挠判别式下界

日期：2026-11-29。会话：Astra-serre-24b8836b-20261126；o2_gaussian_resume。**已证明。**

设 $E/\mathbf Q$ 非 CM，素数 $p>37$ 异常且 $p\equiv1\pmod3$。记 $H=\mathbf Q(E[2])$、$k=k_2=\mathbf Q(\sqrt{\Delta_E})$、$D=|D_k|$，$K=k_N$ 是原模 $p$ 非分裂正规化子商域。若 $k\ne K$，置
$$
 L=2^{19}3^2\prod_{q\mid D,\ q>3}q^2,\qquad
 J(L)=[\mathrm{SL}_2(\mathbf Z):\Gamma_0(L)]=L\prod_{q\mid L}(1+q^{-1}).
$$
存在有理素数 $3<q\le J(L)/12$，$q\nmid pD$，在 $H$ 的 Frobenius 为三轮换，在 $K$ 惰性，并且原曲线在 $\mathbf Q_q$ 有同剩余域的好约化二次扭，整数迹为非零的 $p$ 倍数。因此
$$
 p\le 2\sqrt{J(L)/12}\ll D\sqrt{\log\log(3D)},\qquad
 D\gg p/\sqrt{\log\log(3p)}.                                  \tag{WS.1}
$$
绝对常数有效。$k$ 的实虚、$2\mid D$ 与否及 $j$ 的整性都没有限制。

## 1. 一对相同 Nebentypus 的奇诱导

R1271、R1293 §1 给 $\operatorname{Gal}(H/\mathbf Q)=S_3$，$H/k$ 由三阶本原特征 $\theta$ 切出，有限导子整除 $(2)$。记 $c$ 为 $k/\mathbf Q$ 的非平凡自同构，则 $\theta^c=\theta^{-1}$。写 $k=\mathbf Q(\sqrt s)$，$K=\mathbf Q(\sqrt m)$，两根数取平方自由整数。$m<0$，其奇素因子均整除 $D$（R1293 §1 也处理偶 $D$）。记 $\chi$ 为 $K$ 的二次特征。若 $s<0$ 取 $u=1$，若 $s>0$ 取 $u=\sqrt s\in k$，令 $\eta$ 为 $k(\sqrt u)/k$ 的至多二次特征。取两个特征各自的本原版本
$$
 \psi=\theta\eta,\qquad \psi'=\theta\eta\,\chi|_{G_k}.
$$
其三次部分经 $c$ 取逆，故都不同于自己的共轭，诱导 $V,V'$ 不可约且 $V'=V\otimes\chi$。当 $k$ 实时，$u$ 在两实位符号相反，$\theta$ 在实位平凡。$\psi$ 的特征恰一实位奇，乘 $\chi$ 恰互换两个符号，故 $\psi'$ 亦是混合符号。虚 $k$ 情形复共轭互换两个诱导坐标，行列式为负一。

Hecke 的虚二次 θ 定理及实二次混合符号 θ 定理给出首一的全纯权一尖新形式 $f,f'$，相应 Artin 表示为 $V,V'$。对应 $\xi=\psi,\psi'$ 的原始级数系数为范数 $n$、与其有限导子 $\mathfrak f_\xi$ 互素的整理想之 $\xi$ 值之和，因此在 $\mathcal O=\mathbf Z[\zeta_3]$；Euler 因子逐处为诱导表示在惯性不变空间的因子（在 $k$ 上逐一收集 $q$ 上方的未分歧特征因子，也即 Artin 诱导公式）。二者层为 $D\,N\mathfrak f_\xi$，Nebentypus 同为 $\varepsilon=\det V=\det V'$。此特征平方平凡：$\operatorname{Ind}\theta$ 为 $S_3$ 标准表示，其行列式为符号；将两个诱导坐标上的单项矩阵因子各乘 $\eta$ 值只额外贡献符号。实二次情形的原陈述见 [Darmon–Lauder–Rotger, *Overconvergent generalised eigenforms of weight one and class fields of real quadratic fields*, §1，印刷第131页](https://www.math.mcgill.ca/darmon/pub/Articles/Research/66.DLR3/published.pdf#page=2)，虚二次与整理想 θ 展开见 [Eric Stubley, *Classical forms of weight one in ordinary families*, §2.3](https://ericstubley.github.io/cfwoof.pdf#page=8)。这里用的是一般 θ 形式的构造，DLR 随后研究的辅助素数分裂及正则条件不用于构造。

令 $\lambda=(2)\subset\mathcal O$，剩余域为 $\mathbf F_4$。诱导特征中的二次因子模 $\lambda$ 均为一。在好素数上 $a_q(f)\bmod\lambda$ 即原 $S_3$ 标准表示的迹模二。其在恒等、换位处为零，在三轮换处为一（$\zeta_3+\zeta_3^{-1}=-1$）。

## 2. 同时移去坏素数的精确层

设 $S=\{2,3\}\cup\{q:q\mid D\}$。$\psi,\psi'$ 在 $S$ 以外未分歧，因为二次因子由 $u$ 或 $um$ 给出。若 $w\mid2$，归一化 $v_w$ 使整值群为 $\mathbf Z$，则 $v_w(4)\le4$、$v_w(u)\le1$（$2\mid s$ 时 $2$ 在 $k$ 分歧）、$v_w(m)\le2$。$X^2-u$ 或 $X^2-um$ 的整序判别式给二次特征的有限导子指数至多七，平凡局部特征也满足此界。$\theta$ 的指数至多 $v_w(2)\le2$，乘积取较大指数作上界。导子 $D\,N\mathfrak f_\xi$ 的二进指数至多 $3+7\sum_{w\mid2} f(w/2)\le17$。

对奇 $q\mid D$，$k/\mathbf Q$ 在 $q$ 温和二次分歧，$\theta$ 在其上未分歧，$\eta$ 和 $\chi|_{G_k}$ 也至多温和二次分歧。诱导的野惯性平凡，包含 $q=3$：野惯性先投不到二次商，在 $G_k$ 中又投不到这些特征的惯性。奇 $q\nmid D$ 处表示未分歧。对所有奇 $q$，写 $a_q(V)$ 为 Artin 导子指数，则
$$
 a_q(V)=2-\dim V^{I_q};
$$
$V'$ 同理。特别 $q\mid D$ 的奇处原层指数至多二。

对每条原形式用其自己的 $P_{q,V}(X)=\det(1-X\,\mathrm{Fr}_q\mid V^{I_q})$，在每个 $q\in S$ 作用 $P_{q,V}(V_q)$，其中 $V_q f(z)=f(qz)$；$V'$ 亦然。这些多项式属 $\mathcal O[X]$，因为各个素理想的逆 Euler 因子为 $1-\xi(\mathfrak q)X^{f(\mathfrak q/q)}$ 或一。Dirichlet 级数乘法直接给
$$
 a_n(f_S)=\begin{cases} a_n(f),&(n,\prod_{q\in S}q)=1,\\0,&\text{其余},\end{cases}
$$
$f'_S$ 同式。各素算子交换。对 $q$ 使用到 $V_q^j$ 时层至多乘 $q^j$，角色只从原层拉回；奇处最大 $j=\dim V^{I_q}=2-a_q(V)$，所以最终每个奇 $q\in S$ 层指数至多二。二处用 $j\le2$，总指数至多十九。两形式故可同置于 $S_1(\Gamma_0(L),\varepsilon)$。

## 3. 整除二、模二检测和素指数见证

在特征零取 $g=(f_S-f'_S)/2$。它在无穷 cusp 的每个系数均在 $\mathcal O$。对与 $S$ 互素的 $n$，$a_n(f')=\chi(n)a_n(f)$；故若 $\chi(n)=-1$ 则 $a_n(g)=a_n(f)$，若 $\chi(n)=1$ 则为零。其余 $n$ 的两个系数已同时移去。由于 $k\ne K$，$H\cap K=\mathbf Q$。由普通 Chebotarev，存在无限多个 $q\notin S$ 在 $H$ 为三轮换且 $\chi(q)=-1$。因此清除坏处后的 $g$ 仍有非零模 $\lambda$ 的系数。

令 $n_0$ 为其模 $\lambda$ 首个非零指标。$g^2$ 为权二、层 $\Gamma_0(L)$、平凡角色的经典全纯尖形式，系数属 $\mathcal O$，其模 $\lambda$ 首项恰在 $2n_0$，系数为非零的 $a_{n_0}(g)^2$。Sturm 原 Theorem 1 适用于这里有限指数的 $\Gamma_0(L)$、数域素理想以及无穷 cusp 的整 Fourier 系数，包括 $2\mid L$。应用平凡角色的版本即得
$$
                   2n_0\le (2/12)J(L),\qquad n_0\le J(L)/12.       \tag{WS.2}
$$
这里的二是经典平方的权和消失阶两者的因子。[Sturm, *On the congruence of modular forms*, Theorem 1，印刷第276页](https://page-one.springer.com/pdf/preview/10.1007/BFb0072985)；另见 [Stein, *Modular Forms, a Computational Approach*, Theorem 9.18 及 Corollary 9.20](https://www.williamstein.org/books/modform/stein-modform.pdf)。

$\chi(n_0)=-1$，故有某 $q^b\Vert n_0$ 满足 $\chi(q)=-1$、$b$ 奇。$n_0$ 与 $S$ 互素，且由 $a_{n_0}(f)\not\equiv0\pmod\lambda$ 和互素指标乘性，有 $a_{q^b}(f)\not\equiv0\pmod\lambda$。若 $a_q(f)\equiv0$，好处递推 $a_{q^i}=a_q a_{q^{i-1}}-\varepsilon(q)a_{q^{i-2}}$ 给一切奇数 $i$ 的系数均零。矛盾。因此这个真实素数 $q\le n_0$ 同时给三轮换和 $K$ 惰性。

## 4. 排去 $q=p$，并得判别式界

若 $q=p$，在该候选处 $H$ 未分歧。R15 §6 给 $E$ 在 $p$ 潜在超奇且 $v_p(j)=0$。潜在好约化的 $T_2 E$ 惯性像嵌入好特殊纤维的几何保原点自同构群。$p>3$ 且 $j\bmod p\ne0$，故该群为 $\{\pm1\}$，仅 $j=1728$ 时可有阶四。阶四元 $M$ 的平方为 $-I$；若 $M\equiv I\pmod2$，则 $M^2\equiv I\pmod4$，矛盾。因 $H$ 未分歧，实际惯性只能是标量 $\pm I$。惯性非平凡时，$p$ 为奇数，唯一的二次惯性特征由 $\mathbf Q_p(\sqrt p)$ 的二次特征延拓。作该局部二次扭（惯性平凡时无需扭），$T_2$ 成为未分歧，由 Néron–Ogg–Shafarevich 得 $\mathbf Q_p$ 上真正好约化。其特殊纤维仍超奇，在 $\mathbf F_p$ 上的整数迹可被 $p$ 整除；Hasse 界及 $p>37$ 强制该迹为零。但扭不改 $E[2]$，三轮换要求该迹模二为一。矛盾。这一步没有在模 $p$ 表示上将 $p$ 当好 Hecke 指标。

所得 $q>3$ 且 $q\ne p$，故可用 R1293 §2 的原局部证明：三轮换排除潜在乘法，二挠未分歧允许在同一 $\mathbf Q_q$ 上二次扭至好约化，整数迹既为奇数，又由正规化子外陪集有 $p\mid a_q$。于是 $p\le |a_q|\le2\sqrt q$，合 (WS.2) 即得 (WS.1) 首个显式界。

最后 $L\ll D^2$。用 Mertens 的有效上界（例如 [Rosser–Schoenfeld, *Approximate formulas for some functions of prime numbers*, Theorem 8, (3.29)](https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf#page=7)） $\prod_{q\le x}(1+1/q)\ll\log(2x)$ 处理 $q\le\log(3D)$，较大且整除 $D$ 的素数的倒数和不超过 $\omega(D)/\log(3D)\le1/\log2$，得到 $J(L)\ll D^2\log\log(3D)$。若 $D\ge p$ 则 (WS.1) 后半直接成立，否则用 $\log\log(3D)\le\log\log(3p)$。此界强化 R1293 的有效变化域结论。对 $k=K$，三轮换在 $K$ 恒为分裂，不能供给第 3 节见证；对 $D$ 随 $p$ 增大的异域分支，本界仍允许其存在。

内部来源见 [R15](R15-ramification-splitting-and-cube-numerator.md)、[R1271](R1271-original-full-two-division-image-and-anticyclotomic-cubic-conductor.md) 和 [R1293](R1293-original-fixed-signed-two-division-field-and-effective-disjoint-discriminant.md)。本文未运行数学程序。
