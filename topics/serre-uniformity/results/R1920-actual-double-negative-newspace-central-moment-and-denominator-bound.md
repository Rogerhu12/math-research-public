# R1920：真双负新空间的扭中央一次矩与移动虚二次导子的原分母界

2026-12-05，Astra-serre-c19f8e22-20261205；global 推导，audit_neighbors 独审，root 核 Le Fourn 原文及完成和、去旧尺度。

设 $p>37$ 为素数，$\chi$ 为虚二次域的本原二次特征，导子 $D$ 为奇数且 $p\nmid D$。存在绝对常数 $c>0,p_0$，当 $p\ge p_0,\ D\le c p^4/(\log p)^4$ 时，有平凡中心特征的权二规范化新形式

$$
 f\in S_2(\Gamma_0(4p^2))^{\mathrm{new}},\qquad
 W_4f=W_{p^2}f=-f,\qquad L(f\otimes\chi,1)\ne0 .
$$

特别地，对每个固定 $\delta>0$，充分大 $p$ 和全部 $D\le p^{4-\delta}$ 同时成立。若该 $\chi$ 是原非整异常 $E/\mathbf Q$ 的 R1917 字符，则其真分母 $b=\operatorname{den}j(E)$ 满足 R1919 中至少一个 $D_\pi$ 的 $b\mid D_\pi^{2p}$，故 $\log b<2p^4\log(2p^3)$。这里证明新空间上实际出现非零中心值，导子上界中的 $D$ 与有限群整数 $D_\pi$ 无关。

## 符号投影

以下 $P=p^2$ 或 $p$，$N=4P$。用通常未除指数的 Petersson 内积。令 $a_n(F)$ 为 $\sum_n a_n(F)e(n\tau)$ 中系数。作变量 $z=2\tau$，群 $\Gamma_0(4P)$ 共轭至 $H=\Gamma(2)\cap\Gamma_0(P)$，其在 $\Gamma_0(P)$ 中正规，商为 $S_3$（满射由互素模数或两幺幂得到）。记 $t$ 为 $\tau\mapsto\tau+1/2$，在 $z$ 上为上幺幂。$W_4$ 在 $z$ 上由 $\left(\begin{smallmatrix}2a&b\\Pc&2d\end{smallmatrix}\right)$ 表示，$4ad-Pbc=1$，故模 2 为交换基向量的另一对换 $w$。$W_P$ 在 $z$ 上由 $(1/\sqrt P)\left(\begin{smallmatrix}Pa&2b\\2Pc&Pd\end{smallmatrix}\right)$ 表示，$Pad-4bc=1$。此矩阵去掉标量后在 2-adic 整群中模2为恒等，且在有理数上正规化 $\Gamma_0(P)$（即该级 Fricke 的代表），故在 $S_3$ 上的共轭作用平凡，亦正规化 $H$。诸算子保持内积。

定义 $V(P,\eta)$ 为该 $S_3$ 符号分量中 $W_P=\eta$ 的子空间，$\eta\in\{\pm1\}$。在 $z$ 坐标，两个由 $S_2(\Gamma_0(2P))$ 而来的2旧退化像各固定模2下幺幂（$\tau$ 一级拉回）或上幺幂（$2\tau=z$ 拉回）。故2旧被符号投影杀死。确2新形式有 $U_2=0$，故偶数 Fourier 系数全零，$t=-1$；再有 $W_4=-1$ 即两生成对换都在其线上取负号，故为符号分量。特别 $V(P,\eta)$ 的全新部分恰是 $4P$-new 的 $(W_4,W_P)=(-,\eta)$ 空间。$V$ 上所有形式的偶系数均零。

在 $S_2(\Gamma_0(N))$ 的任一正交归一基 $\mathcal B$ 上，令

$$
 K_Q(n)=\sum_{F\in\mathcal B}\overline{a_1(F)}\,a_n(F|W_Q),\qquad W_1=1 .
$$

对投影 $V(P,\eta)$ 的同一核记 $K_V(n)$（正交归一基限于 $V$）。$n$ 奇时 $a_1,a_n$ 在 $t$ 下均取负号。$S_3=\langle t\rangle\sqcup\langle t\rangle w\langle t\rangle$，两块大小为2及4。把两端的 $t$ 由算子移到这两个 Fourier 泛函，恰消该端的符号。因此

$$
 K_V(n)=\tfrac16\{K_1(n)-2K_4(n)+\eta K_P(n)-2\eta K_N(n)\}.
 \tag{1}
$$

此处用了 $W_4W_P=W_N$。偶数 $n$ 有 $K_V(n)=0$。

## 奇项字符取消与准确的一次矩

记 $\mathcal M(P,\eta)=\sum_{F\in\mathcal B_V}\overline{a_1(F)}L(F\otimes\chi,1)$。当 $\eta=-\chi(P)$ 时，$W_N=-\eta$，$-\chi(-N)(-\eta)=+1$。Le Fourn, *Nonvanishing of central values of L-functions of newforms in $S_2(\Gamma_0(dp^2))$ twisted by quadratic characters*, Canad. Math. Bull. 60 (2017), arXiv:1506.08723v3，Lemma 6 的对称近似函数方程给

$$
 \mathcal M(P,\eta)=2\sum_{n\ {\rm odd}}\frac{\chi(n)}{n}e^{-2\pi n/x} K_V(n),
 \qquad x=D\sqrt N .
 \tag{2}
$$

该恒等也适用于未去 $p$-旧的空间，因为 Lemma 6 是对全空间形式的线性公式。

同一文的权二 Petersson 公式（Definition 11(b,c), Proposition 12），对于 $Q=1,4,P,N$，给

$$
 \frac{K_Q(n)}{4\pi\sqrt n}
  ={\bf1}_{Q=1,\ n=1}
  -2\pi\sum_{\substack{M\mid c\$c,Q)=1}}
     \frac{S(n,\overline Q;c)}{c\sqrt Q}\,
     J_1\!\left(\frac{4\pi\sqrt n}{c\sqrt Q}\right),\qquad M=N/Q .
 \tag{3}
$$

$Q=1$ 时按通常公式。$S(n,\overline Q;c)=S(1,n\overline Q;c)$，由逆元置换和乘以单位调和。每个 $Q$ 在 (2) 的非对角项忽略固定常数后为

$$
 \sum_{c}\frac{1}{c\sqrt Q}\sum_{n\ {\rm odd}}
 \frac{\chi(n)S(1,n\overline Q;c)}{\sqrt n}
 J_1(4\pi\sqrt n/(c\sqrt Q))e^{-2\pi n/x}.
 \tag{4}
$$


给出奇项版的独立抵消，以免将偶项截断直接代入未截断引理。对整数 $k=1,2$，看 $F_k(n)=\chi(n)S(1,kn\overline Q;c)$。设 $c'=c/(c,k),\ t=(k/(c,k))\overline Q$ 为模 $c'$ 单位，$g=(D,c'),\ u=c'/g,\ v=D/g,\ L=[D,c']$。完成长度 $L$ 的离散 Fourier 和。将 $\chi(n)$ 写成 $D^{-1/2}$ 乘一单位常数再乘 $\sum_{r\bmod D}\overline{\chi(r)}e_D(rn)$，将 Kloosterman 和按 $a\bmod c$ 之单位展开。在频率 $h$ 的非零内和必须

$$
                 h+ur+vt a^{-1}\equiv0\pmod L .
$$

故 $a^{-1}$ 模 $u$ 只能取一个余类（$(vt,u)=1$），至多 $c/u$ 个 $a$，一旦给定 $a$ 则 $r$ 模 $D=L/u$ 唯一。因此任意完整和绝对值 $\le L(c/u)/\sqrt D=c\sqrt D$。在 $h=0$ 时需 $u=1$，再由 $(r,D)=1$ 得 $v=1$，故必 $c'=D$。除 $c'=D$ 外，扣除完整周期并用有限 Fourier 反演及调和级数，对任意区间的和均为 $O(c\sqrt D\log(2cD))$。所有奇 $n$ 的部分和由 $k=1$ 的全和减 $\chi(2)$ 倍 $k=2$ 全和得到。因此对 $c\notin\{D,2D\}$ 此界仍成立。例外要求 $M\mid 2D$；因 $M=1,4,P,4P$ 且 $(2D,P)=1,\ D$ 奇，只会在 $Q=N$ 时出现。

$J_1(y)/y$ 在正轴有绝对有界总变差（零处解析，无穷处本函数和导数 $O(y^{-3/2})$）。乘单调指数截断和以 $\sqrt n$ 代入不破坏此界。于是将 (4) 对 $n$ 作 Abel 求和，每个非例外 $c$ 的贡献为 $O(\sqrt D\log(2cD)/(Qc))$。先对 $c\le x^2,\ M\mid c$ 相加，得 $O(\sqrt D\log^2(2DN)/N)$。余下 $c>x^2$，直接用 Weil 界 $|S(1,\cdot;c)|\le\tau(c)\sqrt c$ 和 $|J_1(y)|\ll y$，每项 $O(x\tau(c)/(Qc^{3/2}))$。令 $c=Mr$，用 $\tau(Mr)\le\tau(M)\tau(r)$ 及 $\sum_{r>R}\tau(r)r^{-3/2}\ll\log(2R)/\sqrt R$；$x^2\ge M,\tau(M)\le9$ 给尾项 $O(\log(2DN)/N)$。例外 $c=D,2D$ 用同一 Weil 界，总为 $O(\tau(2D)/\sqrt{ND})$。整理 (1)–(4)，只有 $Q=1$ 的单位项：

$$
 \mathcal M(P,-\chi(P))=
 \frac{4\pi}{3}e^{-2\pi/(D\sqrt{4P})}
 +O\!\left(\frac{\sqrt D\log^2(2D\cdot4P)}{4P}
              +\frac{\tau(2D)}{\sqrt{4PD}}\right).
 \tag{5}
$$

所有隐常数均绝对。

## 去掉真实旧空间

在 $N=4p^2$ 的符号分量中只须去 $p$ 旧。所有的 $p$ 旧由 $V_p f=p f(p\tau)$ 和 $f$ 生成，其中 $f$ 是级 $4p$ 的确2新、$W_4=-1$ 新形式：两种 $p$ 退化在2处与 $S_3$ 交换（局部 $\operatorname{diag}(p,1)\equiv I\bmod2$），且 $S_2(\Gamma_0(4))=0$。写 $W_p f=\epsilon f$，在升一级中 $W_{p^2}$ 交换 $f,V_pf$ 乘 $\epsilon$。Le Fourn 同文 (17)–(21) 的局部 $p$-旧内积运算给两向量平方范数 $p\|f\|_{4p}^2$，互内积 $-\epsilon\|f\|_{4p}^2$（平凡中心特征、级中 $p$ 恰一次）。这些逐 $p$ 公式直接适用于互素余级4。不同 $f$ 的两平面相互正交。故 $W_{p^2}=-1$ 线 $g=f-\epsilon V_pf$ 的平方范数恰 $2(p+1)\|f\|_{4p}^2$。其 $a_1(g)=a_1(f)$ 且 $L(g\otimes\chi,1)=(1-\epsilon\chi(p))L(f\otimes\chi,1)$。所以准确的真新矩是

$$
 \mathcal M^{\rm new}(p^2,-)
   =\mathcal M(p^2,-)-\frac{1}{p+1}\mathcal M(p,-\chi(p)).
 \tag{6}
$$

在第二项中 $V(p,-\chi(p))$ 本身已经 $p$ 新。用 (5) 两次、$\tau(2D)\le2\sqrt{2D}$，得

$$
 \mathcal M^{\rm new}(p^2,-)=\frac{4\pi}{3}
       +O\!\left(\frac1p+\frac{\sqrt D\log^2(8pD)}{p^2}\right).
 \tag{7}
$$

一级主项截断与常数之差 $O(1/(pD))$，二级主项除 $p+1$ 后 $O(1/p)$。若 $D\le c p^4/(\log p)^4$，取绝对 $c>0$ 足够小且 $p_0$ 绝对充分大则误差小于主项一半。有非零项，故确实有声称的归一化双负新 $f$。其因子依 R1917 非 CM；临界值在同一有理值二次角色扭下的非零性保持 Hecke 系数共轭，Kato Corollary 14.3 给该因子扭的有理秩零。R1919 的整除适用于原 $d_P$ 在此因子的真零像。

此条件并不迫原 $\chi$ 是虚二次、奇导、与 $p$ 互素或位于此范围，也未给真分母逼近此界的下界。

## 查重与主来源

R213、R236 的非消失涉及原小惯性非分裂型及虚二次域上的度四基变换/环类角色；R602 是六层 Eisenstein–CM 形式的特定实际正号平均，所用级与变化导子均不同。R348 的实际正平均已依 R575 撤回，不能作本条输入。本条另行支付全 $p$ 的准确 $4p^2$-new 双负空间、$\mathbf Q$ 上真正二次扭及 $D\le cp^4/\log^4p$ 的统一范围。

- S. Le Fourn, [Nonvanishing of central values of L-functions of newforms in S₂(Γ₀(dp²)) twisted by quadratic characters](https://arxiv.org/pdf/1506.08723), *Canad. Math. Bull.* 60 (2017), Lemma 6、Definition 11、Proposition 12、(17)–(21)。本文逐式使用其全空间函数方程、权二迹及局部旧空间内积；本条的2-sign投影、奇项完成与双负新空间扣除在上文分别证明。
- [R1917](R1917-original-nonintegral-sign-twist-Prym-and-non-CM-newquotients.md) 与 [R1919](R1919-original-nonintegral-denominator-divisibility-and-all-anti-packet-ranks.md)：将一个同包非零临界值接到实际秩零商，再接到原分母的真实整除；没有用自由二次扭替代原 $\chi$。

