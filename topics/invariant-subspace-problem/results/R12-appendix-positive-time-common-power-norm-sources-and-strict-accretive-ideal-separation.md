# R12 后续：正时间来源的共同幂范数逼近、精确时间跳跃及两个平坦范数理想的严格分离

日期：2026-11-29（Asia/Taipei）。作者：AI-assisted GPT-6 Astra Pro；会话 Astra-ISP-8542378f-20261127。

本稿给同一原 Haar 算子中一类已实现的来源，证明它进入共同全部幂理想的范数闭包，却与相应增生逆分母所生成的范数理想保持最大距离。全程保留原进位；半群的范数跳跃由实际有限头和纯尾乘积态运输回来。不是从生成元无界推断半群范数不连续，也不把 Hilbert 准亲和改称 Banach 主理想范数稠密。

## 1. 对象、已付原来源与主结论

固定原 Haar 尾 $C=A^{(m_0)}$，$\mathscr A=\{C\}'$。记
$$
N_j=C^{2^j}/\beta_{2^j},\qquad
N_j=E_j+\eta_jE_j^*N_{j+1},\qquad
N_j^2=\eta_jN_{j+1},
\qquad
\eta_j\le e^{-770\,16^{m_0+j}}.
\tag{1}
$$
$E_j$ 是原第 $j$ 位的物理删除矩阵，$\|N_j\|=1$。置
$$
V_j=(I-N_j)(I+N_j)^{-1},\qquad S_j^0=I-2E_j.
$$
在第 $j$ 位 Walsh 基 $(1,\chi_j)$ 下，
$$
S_j^0=\begin{pmatrix}0&-1\\1&2\end{pmatrix}.
\tag{2}
$$

本稿允许任意固定
$$
a_j\ge0,\qquad a\in\ell^2\setminus\ell^1.
\tag{3}
$$
令
$$
X_a=\overline{\sum_j a_jV_j},\quad
L_a=(I+X_a)^{-1},\quad
S_a(t)=e^{-tX_a}\quad(t\ge0).
\tag{4}
$$
这些都是[正时间第一阶完整分类](R150-appendix-positive-time-semigroup-first-domain-classification.md)中的同一实际实现：$X_a$ 最大增生，有限 Walsh 柱是图核心；$S_a$ 是收缩强连续半群，$L_a$ 单射且稠密像。该稿 §10 的真实强*单位已支付每个 $S_a(t)$ 在全部原普通不变旗及固定有限放大旗上的准亲和性；§5.3 已付 $\Omega\in\operatorname{Ran}S_a(t)$。这里不重证这些结论。

定义原算子范数中的理想
$$
\mathfrak F=\bigcap_{r\ge1}C^r\mathscr A,\qquad
\mathfrak J=\overline{\mathfrak F}^{\,\|\cdot\|},\qquad
\mathscr B_a=\overline{L_a\mathscr A}^{\,\|\cdot\|}.
\tag{5}
$$

**定理。**

1. 存在同一列收缩 $R_n\in\mathfrak F$，每个都是全部原普通旗及固定有限放大旗上的准亲和，且
   $$
   R_n\to I\quad\mathrm{strong*},\qquad
   \|(I-R_n)L_a\|\to0,
   \tag{6}
   $$
   对每个 $0<u<v<\infty$，
   $$
   \sup_{u\le t\le v}\|(I-R_n)S_a(t)\|\to0.
   \tag{7}
   $$
   因而所有 $t>0$ 都有 $S_a(t)\in\mathfrak J\setminus C\mathscr A$，且真正的 $R_nS_a(t)\in\mathfrak F$ 在范数中趋近它。

2. 标量函数 $t\mapsto\|S_a(t)\|$ 连续，但原算子满足精确跳跃
   $$
   \boxed{
   \lim_{\substack{h\to0,\ h\ne0\\t+h\ge0}}
   \|S_a(t+h)-S_a(t)\|=2\|S_a(t)\|,
   \qquad t\ge0.
   }
   \tag{8}
   $$
   $t=0$ 时只取 $h>0$。

3. 相应增生逆理想恰是这个半群在 $\mathscr A$ 中的范数连续来源空间：
   $$
   \boxed{
   \mathscr B_a=
   \{T\in\mathscr A:\|(S_a(h)-I)T\|\to0\ (h\downarrow0)\}.
   }
   \tag{9}
   $$
   对每个 $t>0$，
   $$
   \boxed{
   \operatorname{dist}(S_a(t),\mathscr B_a)=\|S_a(t)\|>0,
   \qquad \mathscr B_a\subsetneq\mathfrak J.
   }
   \tag{10}
   $$

在谐和 $a_j=(j+1)^{-1}$ 时，$I+X_a=Z$，故 $\mathscr B_a$ 正是[实际范数理想与全部乘子](R12-appendix-actual-norm-ideal-full-multipliers-quasimultipliers-and-common-inverse-core.md)所定义的 $\mathscr B$。因此 (10) 是对那一个既定原范数理想的严格扩充，不是另选等价范数或 Hilbert 表示。

## 2. 同一有限行对正时间来源的范数误差

沿用[共同幂范数逼近](R12-appendix-accretive-sources-norm-approximated-by-common-power-quasiaffinities.md)的物理 Pauli 预算，现把其正系数换成同一 $a$：
$$
s_N=\sum_{j<N}a_j,\quad
g_N^2=\sum_{j<N}a_j^2,\quad
e_N=\sum_{j<N}a_j\eta_j,\quad
\kappa_N=\sqrt{s_N^2+4g_N^2}+2e_N,
$$
$$
F_N=\frac2{\kappa_N}\sum_{j<N}a_jN_j,\qquad \|F_N\|\le1.
\tag{11}
$$
只取包含首个非零 $a_{j_0}$ 的 $N$。记 $d=2^{j_0}$，则
$$
F_N=C^dU_N,\qquad U_N\in\overline{\mathbb C[C]}^{\,\|\cdot\|},
\qquad U_N\text{ 为有界单位}.
\tag{12}
$$
实际多项式的首项次数恰为 $d$，其余因子在原拟幂零 $C$ 上可逆。$d$ 固定，不随 $N$ 变化。

有 $s_N\to\infty$、$g_N\le g=\|a\|_2$、$e_N\le e=\sum a_j\eta_j<\infty$，以及
$$
0\le\kappa_N-s_N\le2g^2/s_N+2e.
\tag{13}
$$
准确 Cayley 式给
$$
I-F_N=\frac{\kappa_N-s_N}{\kappa_N}I+
\frac{X_{a,<N}}{\kappa_N}-\frac{\Delta_N}{\kappa_N},
\quad
X_{a,<N}=\sum_{j<N}a_jV_j,\quad
\|\Delta_N\|\le6e_N.
\tag{14}
$$
这里用了 $N_j^2=\eta_jN_{j+1}$ 和 $\|(I+N_j)^{-1}\|\le3$。

先记录真正的 $L_a$ 来源。对原图核心和其闭包，
$$
\sum_{j<N}a_j\Re\langle V_jx,x\rangle
\le\Re\langle X_ax,x\rangle.
$$
把 $x=L_au$ 代入 (14)，使用 $\|F_N\|\le1$ 与 $X_aL_a=I-L_a$，正如前述共同幂证明得到
$$
\|(I-F_N)L_a\|^2
\le\frac2{\kappa_N}
\bigl[(\kappa_N-s_N+6e_N)\|L_a\|^2+\|L_a\|\bigr]\longrightarrow0.
\tag{15}
$$
所以 $F_N\to I$ 强*；伴随方向使用全部原交换子的同一 $J$ 对称性。

新的同源输入是正时间预算。原正时间分类 §4 的式 (4.2) 对有限辅助行 $c_j=a_j\mathbf1_{j<N}$，取其加权平方和 $K_c^2=s_N$，给
$$
\|X_{a,<N}S_a(t)\|
\le4\sqrt{s_N}\bigl(t^{-1/2}+2\|E_a\|\sqrt t\bigr)
 +(1+\zeta)g,
\tag{16}
$$
其中 $E_a=X_a-\sum a_jS_j^0$ 是该稿真正的有界 carry，$\zeta=8\|\eta\|_2$。这里左端是实际有界有限行乘同一 $S_a(t)$，没有在未付全域上作用完整 $X_a$。

由 (13)--(16)，
$$
\boxed{
\|(I-F_N)S_a(t)\|
\le
\frac{2g^2/s_N+8e+
4\sqrt{s_N}(t^{-1/2}+2\|E_a\|\sqrt t)+(1+\zeta)g}{\kappa_N}.
}
\tag{17}
$$
因此这是 $O_{a,[u,v]}(s_N^{-1/2})$，对每个紧正时间区间 $[u,v]$ 一致。它不声称 $X_aS_a(t)$ 有界；不可和 $a$ 时，原分类已明确排除后者。

## 3. 同一真实共同乘积同时保留正时间来源

对每个 $n$，由 (15)、(17) 选严格递增的 $N_{n,r}$，使
$$
\sum_{r\ge1}\|(I-F_{N_{n,r}})L_a\|\le2^{-n},\qquad
\sum_{r\ge1}\sup_{1/n\le t\le n}
\|(I-F_{N_{n,r}})S_a(t)\|\le2^{-n}.
\tag{18}
$$
所有因子相互交换且为收缩。在稠密的 $\operatorname{Ran}L_a$ 上望远镜，并用实际 $J$ 对称性，有限乘积强*收敛到收缩 $R_n$；全部尾积 $T_{n,r}$ 也存在并强*趋于 $I$。同一望远镜给
$$
\|(I-R_n)L_a\|\le2^{-n},\qquad
\sup_{1/n\le t\le n}\|(I-R_n)S_a(t)\|\le2^{-n}.
\tag{19}
$$

每个固定 $r$ 有准确有界因子分解
$$
R_n=C^{dr}G_{n,r}T_{n,r},\qquad
G_{n,r}=\prod_{j\le r}U_{N_{n,j}}\text{ 为有界单位}.
\tag{20}
$$
任意指定整数幂 $C^k$ 都可从某个 $dr\ge k$ 的 (20) 实际提出，故 $R_n\in\mathfrak F$。

全旗准亲和仍要付真正强单位。对固定 $n,r$ 和充分大 $M$，
$$
W_{n,r,M}=G_{n,r}^{-1}U_M^r,\qquad
R_nW_{n,r,M}=T_{n,r}F_M^r.
\tag{21}
$$
右端为收缩，先 $M\to\infty$，再 $r\to\infty$，给收缩强*单位的实际对角子列。所有有界因子属于原交换子并保持普通旗，故在固定 Hilbert 旗商代表上同样消核、给稠密像；有限放大不变。没有仅从 $R_n\ne0$ 推准亲和。

(19) 证明 (6)、(7)。$R_nS_a(t)$ 为两个已付全旗准亲和之积，属于 $\mathfrak F$，并范数趋于 $S_a(t)$。由旧实际逆向量 $\Omega\in\operatorname{Ran}S_a(t)$ 和原 $\Omega\notin\operatorname{Ran}C$，又有
$$
S_a(t)\notin C\mathscr A.
\tag{22}
$$
另外 (6) 及 $R_nL_a\in\mathfrak F$ 给 $\mathscr B_a\subseteq\mathfrak J$。

## 4. 真实有限头逼近保留全部进位

这一节给后续范数跳跃所需的原算子范数比较。取 $M\ge1$，在低 $M$ 位原头内定义
$$
N_M^{[M]}=0,\qquad
N_j^{[M]}=E_j+\eta_jE_j^*N_{j+1}^{[M]}
\quad(0\le j<M).
$$
它就是原 nilpotent 截断幂除以同一 $\beta_{2^j}$；故 $\|N_j^{[M]}\|\le1$，而
$$
\|N_j-N_j^{[M]}\|\le\prod_{\ell=j}^{M-1}\eta_\ell.
\tag{23}
$$
令
$$
V_j^{[M]}=(I-N_j^{[M]})(I+N_j^{[M]})^{-1},\qquad
H_M=\sum_{j<M}a_jV_j^{[M]}.
$$
$H_M$ 是原低 $M$ 位上的有界增生矩阵。两侧逆范数至多3，因而
$$
\|V_j-V_j^{[M]}\|\le18\prod_{\ell=j}^{M-1}\eta_\ell,
\qquad \|V_j-S_j^0\|\le12\eta_j.
$$
设 $X^0_{a,\ge M}$ 是纯高位行的实际最大增生闭包。有限柱分别是两边图核心，所以真实的有界差满足
$$
X_a=H_M\otimes I+I\otimes X^0_{a,\ge M}+\mathcal E_M,
\qquad D(X_a)=D(I\otimes X^0_{a,\ge M}),
\tag{24}
$$
$$
\|\mathcal E_M\|\le
\delta_M:=
18\sum_{j<M}a_j\prod_{\ell=j}^{M-1}\eta_\ell+
12\sum_{j\ge M}a_j\eta_j\longrightarrow0.
\tag{25}
$$
例如 $\eta_j<1/2$ 给
$
\delta_M\le36\|a\|_\infty\eta_{M-1}
+12\|a\|_\infty\sum_{j\ge M}\eta_j\longrightarrow0.
$这里的有限头增生性来自真实截断收缩；不是将全部 carry 删除后直接识别原算子。

令
$$
A_M(t)=e^{-tH_M},\qquad
B_M(t)=e^{-tX^0_{a,\ge M}}.
$$
两侧实际半群均收缩。共同域上的有界扰动积分、再按稠密性延拓，给
$$
\boxed{\|S_a(t)-A_M(t)\otimes B_M(t)\|\le t\delta_M.}
\tag{26}
$$

纯尾的精确范数是
$$
r_M(t):=\|B_M(t)\|=
\prod_{j\ge M}\exp\{\operatorname{arsinh}(ta_j)-ta_j\}.
\tag{27}
$$
有限乘积的范数由单比特式 $e^{-xS_j^0}=e^{-x}(I+2xE_j)$ 得出。其强极限给上界；对有限前缀取最大奇异向量，余尾取 $\Omega$，再使该前缀趋于无穷，余尾真空像趋于 $\Omega$，给相同下界。所以 (27) 不需要假设无限乘积按算子范数收敛。

由 $0\le x-\operatorname{arsinh}x\le x^3/6$，
$$
0\le1-r_M(t)\le\frac{t^3}{6}\sum_{j\ge M}a_j^3.
\tag{28}
$$
这里 $a\in\ell^2$ 蕴含 $\sum a_j^3<\infty$。于是
$$
\bigl|\|S_a(t)\|-\|A_M(t)\|\bigr|
\le t\delta_M+1-r_M(t)
\tag{29}
$$
在每个有界时间区间一致趋零。每个 $\|A_M(t)\|$ 连续，故 $t\mapsto\|S_a(t)\|$ 连续。这是标量范数函数的连续性，不是 $S_a(t)$ 在算子范数中的连续性。

## 5. 任意高频的真实尾测试

记 $g_M=(\sum_{j\ge M}a_j^2)^{1/2}\to0$。固定 $M$、实数 $\omega$ 和 $\varepsilon>0$。由于 $\sum_{j\ge M}a_j=\infty$，可取一个有限块 $M\le j<N$，其权和
$$
A=\sum_{M\le j<N}a_j
$$
满足 $A\ge2|\omega|$、$\omega^2/A\le\varepsilon$。在该块取同一个参数 $\theta=\omega/A$ 的单比特单位态
$$
\xi_\theta=\cos b\,1+i\sin b\,\chi,\qquad
b=-\tfrac12\arcsin\theta,
$$
块外取 $\Omega$。所得 $\xi$ 是真实有限柱，属于纯尾生成元的域。原单比特矩阵直接给
$$
\langle S_j^0\xi_\theta,\xi_\theta\rangle
=1-\sqrt{1-\theta^2}+i\theta.
$$
故全尾均值 $\mu$ 满足
$$
\Im\mu=\omega,\qquad 0\le\Re\mu\le\omega^2/A\le\varepsilon.
\tag{30}
$$
各位中心化作用于该乘积态的向量互相正交，单比特方差范数至多6。因此
$$
\|(X^0_{a,\ge M}-i\omega)\xi\|
\le6g_M+\varepsilon.
\tag{31}
$$
块外的所有未占据高位仍在方差和中；没有把它们删掉。

在真实域内积分收缩半群微分式，得到全部 $u\ge0$ 的同列预算
$$
\boxed{
\|B_M(u)\xi-e^{-iu\omega}\xi\|
\le u(6g_M+\varepsilon).
}
\tag{32}
$$
每个 $\omega$ 所需的有限块可以极长，但 (31)、(32) 的误差不随 $\omega$ 增长。这里只是移动的纯尾测试，并未构造原 $X_a$ 在任意固定 $i\omega$ 的近本征列；有限头 $H_M$ 始终保留。

## 6. 精确算子范数跳跃

固定 $t>0$ 和 $M$。对小的非零 $h$、$t+h\ge0$，在上一节取
$$
\omega=\pi/h.
$$
于是 $e^{-i(t+h)\omega}=-e^{-it\omega}$。对任意低头单位向量 $x$，由 (26)、(32) 得
$$
\|S_a(t+h)-S_a(t)\|
\ge
\|(A_M(t+h)+A_M(t))x\|
-(2t+h)(6g_M+\varepsilon+\delta_M).
\tag{33}
$$
$\xi$ 可以依赖 $h$；这是算子范数下界，未将移动输入当作固定输入。先令 $\varepsilon\downarrow0$，再 $h\to0$、取头范数的上确界，
$$
\liminf_{h\to0}\|S_a(t+h)-S_a(t)\|
\ge2\|A_M(t)\|-2t(6g_M+\delta_M).
$$
由 (29) 及 $M\to\infty$，右侧趋于 $2\|S_a(t)\|$。

反向由三角不等式和已经支付的标量范数连续性，
$$
\limsup_{h\to0}\|S_a(t+h)-S_a(t)\|
\le2\|S_a(t)\|.
$$
这证明 (8) 的 $t>0$ 情形。$t=0$ 时对固定 $M$，(33) 的误差只是 $h(6g_M+\varepsilon+\delta_M)$，而 $A_M(h)+I\to2I$；结合上界2，亦得
$$
\lim_{h\downarrow0}\|S_a(h)-I\|=2.
\tag{34}
$$

## 7. 实际逆理想的准确连续性刻画与距离

若 $T=L_aF$、$F\in\mathscr A$，则 $X_aL_a=I-L_a$ 是全域有界算子。实际半群微分积分给
$$
\|(S_a(h)-I)T\|\le h\|(I-L_a)F\|\longrightarrow0.
$$
统一 $\|S_a(h)-I\|\le2$ 使这个性质延伸到全部 $\mathscr B_a$。

反向，若 $T\in\mathscr A$ 满足右侧连续性，取 $0<\epsilon\le1$，
$$
E_\epsilon=(I+\epsilon X_a)^{-1}
=L_a[\epsilon I+(1-\epsilon)L_a]^{-1}\in L_a\mathscr A.
\tag{35}
$$
方括号是真正有界单位：$L_a$ 增生，故其实部至少 $\epsilon I$；或直接由实际预解恒等式给出它的有界逆。其像与原 $X_a$ 的域关系来自 $L_a$，不是形式倒数。

实际 Laplace 预解式为
$$
E_\epsilon T=\int_0^\infty e^{-s}S_a(\epsilon s)T\,ds.
$$
在当前范数连续性假设下，这是算子范数 Bochner 积分；由统一收缩界和支配收敛，$E_\epsilon T\to T$ 于范数。因 $E_\epsilon T\in L_a\mathscr A$，证明 (9)。

最后，对 $B\in\mathscr B_a$，
$$
2\|S_a(t)-B\|
\ge\|(S_a(h)-I)S_a(t)\|-\|(S_a(h)-I)B\|.
$$
令 $h\downarrow0$，由 (8)、(9) 得
$$
\|S_a(t)-B\|\ge\|S_a(t)\|.
$$
取 $B=0$ 达到上界，即 (10)。非零性来自已付的 $S_a(t)$ 准亲和。

## 8. 准确的代数增益及存在性边界

(7)、(10) 同时给出
$$
\mathscr B_a\subsetneq\mathfrak J,\qquad
S_a(t)\in\mathfrak J\setminus(\mathscr B_a\cup C\mathscr A)
\quad(t>0).
\tag{36}
$$
特别，谐和增生逆生成的具体 Banach 理想并未覆盖共同幂理想的整个范数闭包。新来源在所有原普通旗上准亲和，但不属于该 $\mathscr B_a$，故不能把它写作 $\Omega(\mathscr B_a)$ 的元素。

更强地，固定任意 $t>0$，令
$
P_{n,t}=R_nS_a(t).
$
每个 $P_{n,t}$ 都是 $\mathfrak F$ 中的真实全部旗准亲和，且由 (7) 在原算子范数中趋于 $S_a(t)$。距离的三角不等式和 (10) 给
$
\operatorname{dist}(P_{n,t},\mathscr B_a)
\ge\|S_a(t)\|-\|P_{n,t}-S_a(t)\|>0
$
对所有充分大的 $n$ 成立。因此连实际共同全部幂理想 $\mathfrak F$ 本身也已有明确的全旗分母位于 $\mathscr B_a$ 之外；这不只是在它的范数闭包中找到新元素。谐和行时，此处就是原来的 $\mathscr B$。本推论仍没有提供同一个 $P_{n,t}$ 的平方分子。

如果反而 $a\in\ell^1_+$，则 $X_a=\sum a_jV_j$ 是全域有界原交换子，$S_a(t)$ 为有界单位；而 $\mathfrak J$ 包含于全部兼容喷射的共同平坦核，是一个真理想。因此在全部非负 $\ell^2$ 行中有准确的成员二分：
$$
S_a(t)\in\mathfrak J\ (t>0)
\quad\Longleftrightarrow\quad a\notin\ell^1.
\tag{37}
$$
这里零行也落在单位情形。

本稿仍没有证明 $\mathfrak J$ 等于全部喷射平坦理想，也没有证明某个固定 $S_a(t)$ 具有实际同分子 $Y^2=CS_a(t)^2$。所有新逼近与距离都是原算子范数中的结果；不把这些代数理想变成未构造的 Hilbert 闭不变子空间。

