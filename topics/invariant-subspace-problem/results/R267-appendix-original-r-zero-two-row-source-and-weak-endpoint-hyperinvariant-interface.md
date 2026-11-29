# 原可变奇阶平方族的首位两行、无第一列来源条件与真实弱端点

日期：2026-11-29（Asia/Taipei）。会话：Astra-ISP-8542378f-20261127，stable_kernel_return 与 root。AI-assisted，GPT-6 Astra Pro。

本稿只处理已经定义的原可变奇阶族中 $v=1$，即 $r=0$ 的实际来源。新增接口删除了旧移动来源条件中的第一列强极限和循环向量要求：只保留一个非零的两行输出极限及其真实来源费用。它等价于一族明确正收缩算子的某个弱极限有非零核；尚未证明这样的核存在。本文还给该族在每个固定有限柱空间上的统一严格正下界，不能把这些依赖柱深度的下界升级为全空间下界。

## 1. 原对象及第一位精确分解

固定原 Haar 尾 $C=A^{(m_0)}$，$m_0\ge0$，令 $H_0$ 为下一原尾的 Haar 空间。使用原归一化第一位分解
$$
H=H_0\oplus H_0,\qquad
C=\begin{pmatrix}0&B\\cI&0\end{pmatrix},
\quad B=A^{(m_0+1)},\quad c=\alpha_{m_0}>0,\quad
U=\begin{pmatrix}I&0\\0&-I\end{pmatrix}.
\tag{1}
$$
这里不是负整数边界模型。$B,C$ 均单射、像稠密、拟幂零。记 $\gamma(T)=UTU$，则 $\gamma(C)=-C$。

以下引用
[原可变奇阶族](R267-appendix-moving-inverse-cost-and-variable-odd-square-factor-column-divergence.md)
的同一实际归一化幂
$$
N_j(C)=\frac{C^{2^j}}{\|C^{2^j}\|},\qquad
F_n=\frac{2}{q_n+2}\sum_{j=m_n}^{m_n+q_n-1}N_j(C),
\quad m_n\ge1,\quad q_n\ge1.
\tag{2}
$$
全部幂均作用在完整 Haar 空间上，保留原 carry。由 $C^2=cI_2\otimes B$ 和实际范数的精确乘法，
$$
N_j(C)=I_2\otimes N_{j-1}(B),\qquad
F_n=I_2\otimes\widehat F_n,
\tag{3}
$$
其中 $\widehat F_n$ 是 $B$ 的有限多项式，最低次数至少为 $1$。特别地，$\gamma(F_n)=F_n$。

取 $0<\delta_n<1$、$b_n=1-\delta_n$。定义
$$
Y_n=C\left(\frac{\delta_n}{c}I+b_n C^{-1}F_n\right)^{1/2}.
\tag{4}
$$
式中 $C^{-1}F_n$ 表示将 (2) 每项的正整数次数减去 $1$ 后得到的实际有界多项式，不是在任意向量上使用无界 $C^{-1}$。括号的常数项为 $\delta_n/c$，其余部分拟幂零；平方根取常数项为 $\sqrt{\delta_n/c}>0$ 的同一解析芽。每个 $Y_n$ 都是原 $C$ 的有界解析函数，且
$$
Y_n^2=b_nCF_n+\frac{\delta_n}{c}C^2.
\tag{5}
$$
在原近似情形 $q_n\to\infty,\delta_n\to0$ 时，已有的 $F_n\to I$ 强*给 $Y_n^2\to C$ 强*。下面的关键配对使用更准确的 (11)，不从这个平方极限推出任何根列费用。

## 2. 两行的实际单位与全部乘法次序

把 $Y_n$ 的偶、奇系数按 (1) 展开，得到唯一的
$$
Y_n=
\begin{pmatrix}
A_n&(B/c)D_n\\
D_n&A_n
\end{pmatrix},
\qquad A_n,D_n\in\operatorname{Alg}(B).
\tag{6}
$$
这里 $\operatorname{Alg}(B)$ 指含单位的范数闭多项式代数。因为 (4) 的一次系数为 $\sqrt{\delta_n/c}$，
$$
D_n(0)=\sqrt{c\delta_n}\ne0.
$$
因此 $D_n$ 是实际有界单位，其逆也在 $\operatorname{Alg}(B)$ 中。这个结论没有给 $n$ 一致的逆范数。

对 (6) 作完整平方并与 (5) 比较，得
$$
2A_nD_n=cb_n\widehat F_n,\qquad
A_n^2+\frac BcD_n^2=\delta_nB.
\tag{7}
$$
所有因子均为同一个 $B$ 的有界解析函数。因此
$$
A_n=\frac{cb_n}{2}\widehat F_nD_n^{-1},\qquad
BD_n^4-c\delta_nBD_n^2+\frac{c^3b_n^2}{4}\widehat F_n^{\,2}=0.
\tag{8}
$$

还可以完全显式地给出这个单位。令
$$
K_n=\frac{cb_n^2}{\delta_n^2}\,B^{-1}\widehat F_n^{\,2},\qquad
h(z)=\left(\frac{1+\sqrt{1-z}}2\right)^{1/2},\quad h(0)=1.
$$
这里 $B^{-1}\widehat F_n^{\,2}$ 同样是次数减一后的有界多项式，最低次数仍至少为 $1$。两个标量根均取在 $0$ 的指定解析芽。则
$$
D_n=\sqrt{c\delta_n}\,h(K_n),\qquad
D_n^2=\frac{c\delta_n}{2}\bigl(I+\sqrt{I-K_n}\bigr).
\tag{9}
$$
可先在标量形式级数中由 (8) 和常数项唯一确定 (9)，再用拟幂零 $B$ 的范数收敛函数演算代入。这不需要对 $B^{-1}$ 单独作函数演算。

(6)–(9) 严格限于本稿的 $r=0$。一般可变奇次数 $v=2r+1$ 的对应奇块可能含正次 $B$ 因子；这里不宣称其为单位，不把 $D_n^{-1}$ 搬到那些来源。

## 3. 删除第一列的原两行充分条件

定义实际有界行列算子
$$
L_n:H_0\longrightarrow H,\qquad
L_ng=(A_ng,D_ng).
\tag{10}
$$

**定理 3.1。** 若有子列及向量 $g_n\in H_0$，满足
$$
L_ng_n\longrightarrow z\ne0\quad\text{强收敛},\qquad
\sqrt{\delta_n}\,\|g_n\|\longrightarrow0,
$$
则同一个原 $C$ 有非零真闭超不变子空间。这允许直接取 $m_0=0$。

不要求 $g_n$ 收敛、有界或循环；也没有预先指定一个非零第一列目标。

**证明。** 使用原 R24 及
[首位符号来源](R12-appendix-first-bit-gauge-zero-divisors-and-single-forward-column-hyperinvariants.md)
的全空间连续双线性形式
$$
[x,y]=\langle x,Jy\rangle,
$$
其中 $J$ 为原反酉对合。$\mathscr A=C'$ 交换，并且其每个元素在这个形式下对称。取 $h_n=(g_n,0)$，则 $Uh_n=h_n$。置
$$
K_{n,\pm}=Y_n\pm i\gamma(Y_n).
$$
它们属于同一 $\mathscr A$；由 (5)、$\gamma(F_n)=F_n$ 及交换性，
$$
\boxed{K_{n,+}K_{n,-}=Y_n^2+\gamma(Y_n^2)
=\frac{2\delta_n}{c}C^2.}
\tag{11}
$$
特别地，这是完整原算子的范数恒等式，不是压缩后的等式。

由 $Uh_n=h_n$，
$$
K_{n,\pm}h_n=(I\pm iU)L_ng_n\longrightarrow
z_\pm=(I\pm iU)z.
$$
$U=U^*=U^{-1}$ 给 $\|z_\pm\|^2=2\|z\|^2>0$。对每个固定 $T\in\mathscr A$，
$$
[TK_{n,+}h_n,K_{n,-}h_n]
=[h_n,TK_{n,+}K_{n,-}h_n],
$$
$$
\bigl|[h_n,TK_{n,+}K_{n,-}h_n]\bigr|
\le\frac{2\delta_n}{c}\|TC^2\|\,\|g_n\|^2\longrightarrow0.
$$
两输出强收敛及连续性遂给 $[Tz_+,z_-]=0$。于是
$$
\boxed{\mathcal M=\overline{\mathscr A z_+}}
\tag{12}
$$
非零，并被非零连续泛函 $x\mapsto[x,z_-]$ 湮灭，故为真闭子空间；它保持于全部 $\mathscr A$。证毕。

这沿用旧
[移动平方配对稿](R267-appendix-moving-source-square-error-budget-stable-roots-and-exact-least-squares.md)
的 $K_\pm/J$ 配对机制，但此处 (11) 直接付了小量。因假设已经给出非零输出，不再需要旧第一列及其循环性来保证非零。

## 4. 精确最小值与弱端点的双向等价

对一个固定 $z\in H$，只最小化两行输出和原费用：
$$
m_n(z)=\min_{g\in H_0}
\left(\|L_ng-z\|^2+\delta_n\|g\|^2\right).
\tag{13}
$$
其唯一实际最小源为
$$
G_n=\delta_n I+L_n^*L_n
=\delta_nI+D_n^*D_n+
\frac{c^2b_n^2}{4}D_n^{-*}\widehat F_n^*\widehat F_nD_n^{-1},
$$
$$
g_n(z)=G_n^{-1}L_n^*z.
\tag{14}
$$
$G_n\ge\delta_nI$，故每个固定 $n$ 的逆在整个 $H_0$ 上有界。这里的 $D_n^{-*}$ 指 $(D_n^{-1})^*$。不能把实际伴随换成形式转置，或删除两个完整行之间的耦合。

定义原输出空间上的正收缩
$$
\boxed{\mathcal E_n=
I-L_nG_n^{-1}L_n^*
=\left(I+\delta_n^{-1}L_nL_n^*\right)^{-1}.}
\tag{15}
$$
其中
$$
L_nL_n^*=
\begin{pmatrix}
A_nA_n^*&A_nD_n^*\\
D_nA_n^*&D_nD_n^*
\end{pmatrix}.
$$
尤其 $A_nD_n^*$ 不能用 (7) 的 $A_nD_n$ 替换。式 (15) 可由
$(I+\delta_n^{-1}L_nL_n^*)L_n=L_n(I+\delta_n^{-1}L_n^*L_n)$
及乘回直接核得。

配方平方给
$$
m_n(z)=\langle\mathcal E_nz,z\rangle,\qquad
L_ng_n(z)=(I-\mathcal E_n)z,
\tag{16}
$$
并有两个分别非负的精确费用
$$
\|L_ng_n(z)-z\|^2=\|\mathcal E_nz\|^2,\qquad
\delta_n\|g_n(z)\|^2
=\langle\mathcal E_n(I-\mathcal E_n)z,z\rangle.
\tag{17}
$$
第二式由 $\delta_n L_nG_n^{-2}L_n^*=\mathcal E_n-\mathcal E_n^2$ 得到。因此 (16) 的小量确实同时支付两项，未只支付输出残量。

**定理 4.1。** 以下两条等价：

1. 存在子列、某个固定 $z\ne0$ 和实际来源 $g_n$，使
   $L_ng_n\to z$ 强、$\sqrt{\delta_n}\|g_n\|\to0$。
2. $\mathcal E_n$ 的某个弱算子子列极限 $\mathcal E$ 具有非零核。

若其中一条成立，定理 3.1 给 (12) 的原超不变子空间。

**证明。** 若第 1 条成立，(13) 给同子列上 $m_n(z)\to0$。因为
$0\le\mathcal E_n\le I$，可在可分 $H$ 上按一个可数稠密集的矩阵元对角取出弱算子收敛子列。其极限 $0\le\mathcal E\le I$ 满足
$\langle\mathcal Ez,z\rangle=0$，故 $\mathcal Ez=0$。

反之，若 $\mathcal E_n\to\mathcal E$ 弱，取
$0\ne z\in\ker\mathcal E$。由 (16)，$m_n(z)\to0$。选 (14) 的真实最小源，再由 (17) 分别得到第 1 条。这里既不需要 $\mathcal E_n$ 强收敛，也不把弱平方极限视作连续。证毕。

## 5. 该实际最小值的统一二次缺陷下界

弱紧性本身不支付定理 4.1 的端点。可以先对其给出一个实际下界。

令
$$
Z_\pm=I\pm iU,\qquad
\Delta_T(z)=[TZ_+z,Z_-z]\quad(T\in\mathscr A).
$$
对任意 $z\ne0$、$T\ne0$，每个 $n$ 都满足
$$
\boxed{
m_n(z)\ge
\frac{|\Delta_T(z)|^2}
{\|z\|^2\left(4\|T\|+\frac2c\|TC^2\|\right)^2}.}
\tag{18}
$$

为证此式，取 (14) 的最小源并记 $z_n=L_ng_n(z)=(I-\mathcal E_n)z$。由正收缩性，
$$
\|z_n\|\le\|z\|,\qquad
\|z-z_n\|\le\sqrt{m_n(z)}.
$$
式 (11) 支付
$$
|\Delta_T(z_n)|\le\frac2c\|TC^2\|\,m_n(z).
$$
又 $\|Z_\pm\|=\sqrt2$，连续双线性形式给
$$
|\Delta_T(z)-\Delta_T(z_n)|
\le4\|T\|\|z\|\sqrt{m_n(z)}.
$$
最后使用 $0\le m_n(z)\le\|z\|^2$，得到 (18)。

这个二次缺陷可完全写成下一原尾的两源矩。原反射给
$$
J(x_0,x_1)=(J_0x_1,J_0x_0),
$$
其中 $J_0$ 是 $B$ 的对应反酉对合；记其双线性形式仍为 $[\cdot,\cdot]_0$。从 (1) 直接解 $TC=CT$ 得
$$
T=
\begin{pmatrix}R&(B/c)S\\S&R\end{pmatrix},
\qquad R,S\in B'.
\tag{19}
$$
用每个 $R,S$ 的原 $J_0$ 对称性展开，若 $z=(u,v)$，则
$$
\Delta_T(z)=
2[u,Su]_0+\frac2c[v,BSv]_0.
\tag{20}
$$
所以定理 4.1 中任何端点核向量必须满足
$$
c[u,Su]_0+[v,BSv]_0=0\qquad(S\in B').
\tag{21}
$$
这只是该端点的必要二次条件；没有从 (21) 倒推实际最小值趋零或支付来源。

端点还保留一个实际模不变性。对任意 $R\in B'$，置 $V_R=I_2\otimes R$。
由 $L_nR=V_RL_n$，在 (13) 中使用来源 $Rg$ 得
$$
m_n(V_Rz)\le\|R\|^2m_n(z),\qquad
V_R^*\mathcal E_nV_R\le\|R\|^2\mathcal E_n.
\tag{22}
$$
弱极限保持这个正算子不等式。因此 $\ker\mathcal E$ 保持于每个
$V_R$；这里使用真实行间交织，未假设一般正算子核具有这种不变性。

还有一个完整的局部结论。固定原有限柱空间 $V_\ell\subset H$。原
[R16 无限乘积循环性](R16-cyclic-infinite-product-vectors.md)
涵盖任意非零有限前缀向量张量常尾；因此 $Z_+z$ 对每个
$0\ne z\in V_\ell$ 都循环。由于 $Z_-z\ne0$，必有 $T\in\mathscr A$ 使
$\Delta_T(z)\ne0$。在 $V_\ell$ 的单位球面上，函数
$$
d(z)=\sup_{\|T\|\le1,\ T\in\mathscr A}|\Delta_T(z)|
$$
连续：上确界中的二次形式在该球面上一致 Lipschitz。它处处为正，
紧性给 $\eta_\ell'>0$。代入 (18) 得某个只依赖 $\ell,C$ 的
$\eta_\ell>0$，使
$$
\boxed{\langle\mathcal E_nz,z\rangle\ge
\eta_\ell\|z\|^2\quad(z\in V_\ell,\ \text{全部 }n).}
\tag{23}
$$
没有声称 $\inf_\ell\eta_\ell>0$。一个正算子可以在每个固定有限柱空间上有严格正压缩，同时仍有由无限坐标组成的非零核。

## 6. 当前真正未付的端点

本稿把 $r=0$ 的原来源化为 (14)–(15) 的完整有界算子，保留原
$\widehat F_n$、$D_n$、两个伴随交叉块及 $\delta_n$ 的费用；没有删去 carry，也没有把 $D_n$ 的单位性扩到任意 $r$。

第 3–4 节允许来源无界而不要求第一列收敛，严格弱于此前指定循环第一列的接口；第 5 节则给它的真实同点下界。现在尚缺的是：找到一个实际参数子列，使 (15) 的弱极限有非零核，或从该原矩阵的真实结构证明这种端点不可能。仅有 $Y_n^2\to C$ 强*、$\mathcal E_n$ 的弱紧性、每个固定 $n$ 的最小化、以及有限柱下界 (23)，均不完成其中任何一项。

这里的全 $H$ 计算没有传给未知普通不变子空间或未知闭根域。原普通 Hilbert ISP 仍未完成。
