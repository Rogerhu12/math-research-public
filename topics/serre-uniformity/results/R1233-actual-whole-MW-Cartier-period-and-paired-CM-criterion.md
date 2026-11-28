# R1233：实际完整 MW 法向的两块 Cartier–周期矩阵与同盘有限判据

日期：2026-11-28。会话：Astra-serre-24b8836b-20261126。

**已证明的是实际矩阵运输及条件完全明确的圆盘判据。** 本篇不宣称该判据对所有素数成立。始终使用 R1218–1224 的同一个算术 pure 模型、原完整点对数及实际主拟极化；两个 natural deck 分量必须相加之后才是已经支付的 whole-MW 消失形式。

## 1. 原模型、输入和三个不同的算子

沿用
$$
p=12g-1=6n+5>37,\quad n=2g-1,\quad m=3n+2,
\quad a=m^2,\quad \pi_0^{m(p+1)}=p,
$$
$$
B=b^3,\quad r=1-B,\quad A(b)=bQ(B),
\quad Q_0=\binom mn,\quad A_1=A(1)=-Q_0.
\tag{1233.1}
$$
本文以下所有剩余域公式都在已固定的未分歧剩余域 $k$ 中。$\mathscr D$ 是原多项式微分算子
$$
\mathscr DT=rT''-4b^2T'-\tfrac94bT.
$$
$\mathcal D=\pi_0^{-2m}f^*$ 是 R1219 的真实余切格同构。$Q_{\mathcal H}=T_{\mathcal H}\Pi_{\mathcal H}$ 则是 R1222 的整 Lie 算子；三者不能混写。

实际 high-PS 输入空间及对应余切/Lie 向量为
$$
\mathscr T_+=k[B]_{\le n},\qquad
\mathscr T_-=b^2k[B]_{\le n-1},\qquad
h_T=\mathcal D^{-1}\Omega_T,\qquad
v_T=\Pi_{\mathcal H}^{-1}\bar h_T.
\tag{1233.2}
$$
这里 $\Omega_T$ 的首中心分子准确是 $-3\gamma^2\mathscr DT$，包括正返回的 $A$ 项；这是 R1214 与 R1223 的实际返回，不另选中心延伸。R1223 的 first-PD 公式给
$$
v_T=-m\sum_{A(s)=0}\frac{T(s)}{r_sA'_s}e_{s^p}.
\tag{1233.3}
$$
所有分母为单位，且 $\deg_bT<\deg A$，故这是输入与实际 Lie 的同构。

记 $\mathscr B=\mathscr B_{\mathcal H}$、$d=\zeta-\zeta^2$。自然作用是 $\delta(b)=\zeta^2b,\delta(u)=\zeta u$。因此 $\mathscr T_+$ 的 $v_T$ 在自然 Lie 角色 $\zeta^2$，$\mathscr T_-$ 的 $v_T$ 在角色 $\zeta$。$D_\delta=\delta-\delta^{-1}$ 在二者分别是 $-d,+d$。

## 2. 完整原对数的有限周期行

不删除任何 SS、CM 或 static node 项。R1209 (1209.39)–(1209.40)、R1213 (1213.5) 及 R1214 (1214.18) 给同一原点差 $P=(p-1)D_0$ 的准确公式。置
$$
k_1=n+1,\qquad
F(X)=\sum_j\frac{(1/6)_j^2}{(2/3)_j j!}X^j,\qquad
G(X)=\sum_j\frac{(1/2)_j^2}{(4/3)_j j!}X^j,
$$
$$
X=v^3,\qquad b=(1-X)^{1/3},\qquad
t=vG/F,\qquad Y=t^3=X(G/F)^3.
\tag{1233.4}
$$
只取所需次数 $\le k_1<p$ 的有限 jet，各递推分母均为单位。定义
$$
L(T)=[t^{m+1}]\frac{T(b(t))}{A(b(t))}
=[Y^{k_1}]R_T(X(Y)),\qquad R_T(X)=\frac{T(b)}{A(b)}.
\tag{1233.5}
$$
同一个原有理 primitive 给 $\mathcal E_{\mathscr DT}=-(tT/A)''$。因此对 R1222 的完整归一对数
$$
v_{\mathcal H}=\pi_0^{-(a+2m)}e_{\rm new}\log_{\mathcal H}f(E_mP)
$$
有实际数值评价
$$
\boxed{\quad
\operatorname{ev}(h_T,\bar v_{\mathcal H})=\kappa L(T),\qquad
\kappa=-\frac{24\gamma^2\,2^m\nu(m+1)(m+2)}{A_1}\in k^\times.
\quad}
\tag{1233.6}
$$
准确的 $\pi_0^{2m}$ 已由 $\mathcal D$ 消费；此处不把未缩的 $f^*$ 宣为单位。

有限 Lagrange 反演给可直接求系数的同一泛函
$$
\boxed{\quad
L(T)=\frac1{k_1}[X^{k_1-1}]R'_T(X)(F(X)/G(X))^{3k_1}.
\quad}
\tag{1233.7}
$$
原反射 $Q(1-X)=-Q(X)$ 给两组基的准确输入
$$
R_{B^j}(X)=-\frac{(1-X)^{j-1/3}}{Q(X)},\qquad
R_{b^2B^j}(X)=-\frac{(1-X)^{j+1/3}}{Q(X)}.
\tag{1233.8}
$$
令列向量 $\ell_+=(L(B^j))_{0\le j\le n}$、
$\ell_-=(L(b^2B^j))_{0\le j<n}$。这些是完整原 log 的两个行，不是单个 SS 留数行。原已付校准值保持为
$$
L(b^2r^{n-1})=\frac{45343}{645120Q_0},\qquad
L(T_\star)=-\frac4{3A_1}=\frac4{3Q_0},
\tag{1233.9}
$$
其中 $\mathscr DT_\star=-br^n$。第二式亦直接来自
$e_n(-br^n)=1/A_1$ 与 $(m+1)(m+2)=3/4$；没有更换 $T_\star$ 的尺度。

## 3. 实际 Cartier 两块及 canonical Gram

为避免与 $A(b)$ 混淆，记两个矩阵为 $A_C,B_C$。置
$$
K_0(B)=(1-B)^{4n+2}Q(B)^{p-3}.
$$
R1229 (1229.31)–(1229.32) 的同一系数式是
$$
(A_C)_{l,j}=[B^{pl+4n+4-j}]K_0(B),
\quad 0\le l<n,\ 0\le j\le n,
$$
$$
(B_C)_{l,j}=[B^{pl-j}]K_0(B),
\quad 0\le l\le n,\ 0\le j<n.
\tag{1233.10}
$$
于是实际 $Q_{\mathcal H}$ 在输入坐标中为
$$
\begin{pmatrix}0&B_C\\ A_C&0\end{pmatrix}.
\tag{1233.11}
$$
这在 $k$ 上是线性的。若写成 Cartier 本身，必须保留
$Q_{\mathcal H}v_T=v_{C_{\sigma_{\rm coeff}T}}$；(1233.10) 用 $\mathbf F_p$ 基记录的正是这个线性矩阵。R1221–1223 给 $\operatorname{rank}A_C=\operatorname{rank}B_C=n$，$\ker A_C=kT_A$。

canonical 相位为 $\mathfrak B_s=2r_s^{n+2}A'_s$。由 R1220 的原 gap Gram 和 (1233.3)，归一对称型准确是
$$
G(T,U):=\frac{\mathscr B(v_T,v_U)}{\gamma^2}
=\frac{3m^2}{2}\sum_{A(s)=0}
\frac{\mathfrak B_s^2\,T(s)U(s^p)}
{r_sA'_s\,r_{s^p}A'_{s^p}}.
\tag{1233.12}
$$
必须保留 $s^p$。自然 $\delta$ 对 $\mathscr B$ 自伴，两个不同角色正交；$\mathscr B$ 完美，所以两块 Gram $G_+,G_-$ 都可逆。它们在上述 $\mathbf F_p$ 基中落在 $\mathbf F_p$，因为所有原多项式系数及完整根集稳定于 Frobenius，且 $\mathfrak B_s^2$ 被 Frobenius 固定。

$Q_{\mathcal H}$ 的自伴性给准确矩阵关系
$$
\boxed{\quad G_+B_C=A_C^{\mathsf t}G_-.\quad}
\tag{1233.13}
$$
这里没有复共轭转置，也不对外部系数额外施 Frobenius。

## 4. 自然评价的次序号在实际法向中消去

R1220 的实际主拟极化是同一 $\mu/p$ 的唯一整提升。故在这个固定识别下，自然余切/Lie 评价与 $P_{\mathcal H}$ 只可能因写配对的槽次序而有同一个号 $\epsilon\in\{1,-1\}$：
$$
\operatorname{ev}(h_T,x)=\epsilon\mathscr B(v_T,x).
\tag{1233.14}
$$
这个号不是可任选的独立缩放。令 $h_\lambda$ 是 R1222–1224 已支付的实际 whole-MW 泛函
$\lambda(x)=\mathscr B(D_\delta Q_{\mathcal H}v_{\mathcal H},x)$ 所对应的余切向量。
由 (1233.14)，$v_{T_\lambda}=\epsilon D_\delta Q_{\mathcal H}\bar v_{\mathcal H}$。于是对任意纯角色输入 $U$，自伴次序给
$$
\begin{aligned}
\mathscr B(v_{T_\lambda},v_U)
&=\epsilon\mathscr B(\bar v_{\mathcal H},Q_{\mathcal H}D_\delta v_U)\\
&=d_U\kappa L(C_{\sigma_{\rm coeff}U}),
\end{aligned}
\tag{1233.15}
$$
其中 $d_U=-d$ 或 $+d$。第二个 $\epsilon$ 来自 (1233.6)、(1233.14)，故 $\epsilon^2=1$。不能把 $DQ$ 无号换成 $QD$，也不能在两个 deck 上分别改号。

定义唯一的两个系数列
$$
t_+=G_+^{-1}A_C^{\mathsf t}\ell_-,\qquad
t_-=G_-^{-1}B_C^{\mathsf t}\ell_+.
\tag{1233.16}
$$
于是实际 whole-MW 法向的完整首输入为
$$
\boxed{\quad
T_\lambda=d\frac\kappa{\gamma^2}
\bigl(b^2t_-(B)-t_+(B)\bigr),\qquad
S_\lambda=-3\gamma^2\mathscr DT_\lambda.
\quad}
\tag{1233.17}
$$
只有两项之和享有 R1224 的全 MW 消去证明。分别非零、分别不在各自 CM-profile 核中，都不能排除它们在同一 $b=1$ 圆盘上的抵消。

## 5. 已付 odd-$Q$ 族在这个实际模型中的有限运输

R1063 的交错型证明与 R1224 的实际 split-Hecke/MW 接口，给每个 $j\ge0$ 的整泛函
$$
\lambda_j(x)=\mathscr B(D_\delta Q_{\mathcal H}^{2j+1}v_{\mathcal H},x)
\tag{1233.18}
$$
都消去整个实际 MW 及其整饱和。这里只消费那个已登记的代数证明：$Q^{2j+1}D$ 仍反自伴，split-Hecke 平衡；$P$ 在挠性块的第一槽为零，non-CM 非挠块仍是同一 $F_0\beta$，CM/old 与异块按 R1224 处理。没有为其它块假设 rank，也没有称 $Q^{2j}v$ 是一个有理点的 log。

偶幂与 $D_\delta$ 交换，故除去同一显示单位 $d\kappa/\gamma^2$ 后，(1233.18) 的完整输入为
$$
T_j=b^2(A_CB_C)^jt_--(B_CA_C)^jt_+.
\tag{1233.19}
$$
所有 $j$ 的剩余域 span 已由 $0\le j<n$ 生成。证明不能只分别估两个维数：由 (1233.13)，
$$
t_+=B_CG_-^{-1}\ell_-.
$$
置 $M=A_CB_C$、$z=G_-^{-1}\ell_-$，则成对系数是
$$
\bigl((B_CA_C)^jt_+,(A_CB_C)^jt_-\bigr)
=\bigl(B_CM^jz,M^jt_-\bigr).
\tag{1233.20}
$$
同一个 $n\times n$ 矩阵 $M$ 的特征多项式同时杀两个分量。Cayley–Hamilton 因此给全 paired 族的 $n$ 步界，而不是任意混合两个独立轨道系数。

## 6. 混合首中心在同一个 CM 圆盘上的完整旗标

对上述任一实际最高形式，仍用原 $w=(a_{\rm coarse}-1)/p^3$，并置
$$
H_\Omega(w)=\pi_0^{-a}\int_{c_1}^{x(w)}\Omega.
$$
R1193 §7 和 R1214 §8 的全尾界只用最高惯性权，故在两个 deck 的和上同样有
$$
H_\Omega\in W(k)\langle w\rangle,\quad H_\Omega(0)=0,
\quad\deg\bar H_\Omega\le n.
\tag{1233.21}
$$
所有 $p$ 倍积分次数的额外 $p$ 仍保留。

所需混合旗标不是仅由“两个单独旗标都三角”推出。将 R1197 §§4–5 的同一归纳用于总首中心 $S/(uA)\,db$：其 full normal 角色、极阶界及一维 $E_m$ 图像均只用最高惯性权，不用两个 deck 的分拆。在 $b=1$ 标记，若总 $S$ 的前 $h$ 阶 jets 为零，先前整个 CM normal 层随归纳为零。高中心层及其它尾返回在下一层严格低于最高极阶；同一 full 一维图像消去全部自由项。最高极系数只来自
$$
\frac{S^{(h)}(1)}{h!}(b-1)^h\frac{db}{uA},
$$
其 node 系数、$dH_{h+1}$ 及 good 参数均为同一 $c_1$ 的原对象。因此 R1197 (1197.8) 的同一个单位 $v_{h+1}$ 给
$$
S(1)=\cdots=S^{(h-1)}(1)=0
\Longrightarrow
[w^{n-h}]\bar H_\Omega=v_{h+1}S^{(h)}(1),
\tag{1233.22}
$$
此前更高次数同时为零，$0\le h<n$。这证明的是混合空间上一个共同的单位三角矩阵；不允许给两个分量选不同 node 相位。

## 7. 完整 MW 族的一个可核实充分条件

构造 $n\times n$ 矩阵
$$
J_{h,j}=\left.\partial_b^h\mathscr DT_j\right|_{b=1},
\qquad 0\le h,j<n,
\tag{1233.23}
$$
保留 (1233.19) 的完整两项。令 $e_{n-1}=(0,\ldots,0,1)^{\mathsf t}$。则
$$
\boxed{\quad e_{n-1}\in\operatorname{im}J
\ \Longrightarrow\ 
\text{此原 CM 有理圆盘只有原 CM 点。}\quad}
\tag{1233.24}
$$
证明：取给定像的系数并任意整提升，用同一系数线性组合实际 $\lambda_j$。该形式仍整且消去全部 MW。其归一原拉回 $\Omega=\mathcal D h$ 的首中心是 (1233.23) 的相应线性组合乘同一非零常数 $-3d\kappa$。由 (1233.21)–(1233.22)，
$\bar H_\Omega(w)=u w$、$u\in k^\times$。故
$$
H_\Omega(w)/w\in W(k)\langle w\rangle^\times;
$$
它在整个闭单位圆盘都是单位，$H_\Omega$ 唯一的零为 $w=0$。任一原有理点的 Abel log 被 $\Omega$ 消去，遂只能是 $c_1$。使用未分歧扩域的形式及系数不改变对原有理点的消去。

$\det J\ne0$ 是充分条件，但不是必要条件；准确目标是最后基向量属于列空间。反之若 (1233.24) 的线性条件失败，本篇不声称圆盘存在非 CM 点，只说明这一已支付 paired 族尚未给出所需一次项。甚至 $\operatorname{rank}J>0$ 也不能独立推出 whole 圆盘唯一零点。

## 来源与边界

- [R1209](R1209-original-complete-RC-CM-contraction-and-endpoint-readout.md)、[R1213](R1213-original-positive-deck-complete-log.md)、[R1214](R1214-original-positive-PS-return-and-pure-centre-isomorphism.md)：同一完整周期、实际返回、两个 deck 的整首中心。
- [R1220](R1220-original-pure-BT-polarization-and-integral-Lie-Frobenius-form.md)、[R1223](R1223-original-high-PS-first-PD-and-explicit-pure-Lie-operator.md)、[R1229](R1229-original-CM-Cartier-primitive-and-Frobenius-trace.md)：实际主拟极化、canonical Gram、first-PD、系数 Frobenius 与 Cartier 两块。
- [R1224](R1224-original-pure-model-complete-MW-annihilation.md)、[R1063](R1063-original-Hecke-and-Hodge-graph-annihilator-family.md)：完整 MW 和已登记 odd-$Q$ 交错族。本篇新增的是实际最高模型的完整有限运输与同盘判据。
- [R1197](R1197-original-highest-packet-complete-CM-coefficient-flag.md) §§4–6：共同 full normal 一维图像、原单位和完整 CM 系数旗标；本篇明确保持混合首中心及所有抵消。

root 纸面推导。global_route 独立核 (1233.14)–(1233.20) 的实际对偶、统一次序号、两 deck 负号及偶幂槽。未执行数学程序；没有证明 $J$ 的全素数秩或目标列条件，Serre 主目标仍 OPEN。
