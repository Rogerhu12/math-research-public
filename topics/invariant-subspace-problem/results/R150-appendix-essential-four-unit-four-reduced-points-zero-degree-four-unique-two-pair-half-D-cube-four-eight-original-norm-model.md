# R150：D³=4 面的新接触头单位、真八元环境与八个完整原 norm 输入

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30 UTC。  
性质：纯证明与新输入定义；没有数学程序执行。此前十六元稿字节不改。

## 1. 已完成 h0 原返回带来的新付款

沿用[D³=4 的完整常数域与平方零模型](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-D-cube-four-whole-constant-field-and-square-zero-model.md)。仍在整个

$$
K=\mathbb Q[\theta]/(\theta^3-2),\quad D=\theta^2,\quad
\eta=t^2-D,\quad L=t^2-1,\quad \sigma^2=0
$$

上工作，保全部三个常数共轭和 $\sigma$ 的双重厚度。

h0 的唯一真实首次 run46325247808/job141542415613 已完整返回原旧单位正幂；块交换给 k0。故原全图现在已经支付 $h,k$，连同此前 S0 的 $z$，还支付 $H=hkz$。这里只使用已完成的普通原结论，不重建其来源或运算。

此前准确恢复为

$$
H=H_0+H_1\sigma,\qquad
H_0=-\frac{\eta(4t^2-D)}{2Lt},\quad
H_1=\frac{D(2t^2-D)}{2Lt^2}.
\tag{1}
$$

完整普通误差是旧稿 (16)，其右端为 $\sigma^2$ 倍并已通过
$\sigma^2=DQ_\rho-\eta(D^3-4)/4$ 回原。

由 $H$ 旧单位，有限普通逆给

$$
H_0(H^{-1}+H_1\sigma H^{-2})=1
\quad\bmod\sigma^2.
\tag{2}
$$

所以整个条件图中 $4t^2-D$ 是单位。进而

$$
4t^2-D=(2t-\theta)(2t+\theta)
\tag{3}
$$

分别支付两个因子。付款没有把 $\sigma$ 设为零，也不只发生在约化纤维上。

## 2. 精确降到三个三角首一关系

记 $c_D=3D-4$、$\ell_\pm=c_Dt\pm2$，并置

$$
a_0=-\frac{(t+\theta)(2t-\theta)^2}{4\ell_-},\quad
a_1=\frac{2L(Dt-1)}{\ell_-^2},
$$

$$
b_0=-\frac{(t-\theta)(2t+\theta)^2}{4\ell_+},\quad
b_1=\frac{2L(Dt+1)}{\ell_+^2}.
\tag{4}
$$

$a_0,b_0$ 由原旧单位组成；不是未知二次头。整个条件图的三角环境为

$$
q_\sigma=\sigma^2,\qquad
q_h=h^2-a_0-a_1\sigma,\qquad
q_k=k^2-b_0-b_1\sigma.
\tag{5}
$$

在所列已付系数环上，这是顺次三个首一二次关系，真自由八元，基为

$$
\sigma^\epsilon h^i k^j,\qquad \epsilon,i,j\in\{0,1\}.
\tag{6}
$$

定义两个完整有限逆

$$
I_h=\frac{a_0-a_1\sigma}{a_0^2},\qquad
I_k=\frac{b_0-b_1\sigma}{b_0^2}.
$$

于是

$$
h^{-1}=hI_h,\qquad k^{-1}=kI_k,\qquad
z=(H_0+H_1\sigma)hkI_hI_k.
\tag{7}
$$

例如未取商的普通身份是

$$
h^2I_h-1=I_hq_h-\frac{a_1^2}{a_0^2}q_\sigma;
\tag{8}
$$

$k$ 同理。(7) 与原 $hkz=H$ 的差只除以已付 $hk$。旧 $z^2=\eta XY/4$ 则由
$H^2=h^2k^2\eta XY/4$、(8) 及前稿普通恢复得到。这个平方恒等式本身由原权恒等式和 $Q_\rho$ 给出，不另选一个 z 根。

反向把 (7) 代回前稿的三个权平方和相关关系即回原十六元模型。故这是真正的同点消元，而不是用三个无关范数拼根。

可以只用下列九个线性旧单位描述全部参数分母：

$$
t,\quad t-1,\quad t+1,\quad t-\theta,\quad t+\theta,\quad
t-\frac2{c_D},\quad t+\frac2{c_D},\quad
t-\frac{\theta}2,\quad t+\frac{\theta}2.
\tag{9}
$$

$c_D$ 的逆来自前稿的常数 44 身份。没有反演它们对 $K/\mathbb Q$ 的范数，也没有把未知 t 零面漏在泛域外。

## 3. 所有新输入均来自同一真原 G、P、N

按前稿完整恢复构造 $\widehat G$、四权、真实四 mean 及

$$
p_i=\widehat P(\widehat G_{i\bullet}),\qquad
n_i=\widehat N(\widehat G_{i\bullet}),\qquad
T_N=\tau n_i .
$$

原节点和零点记为

$$
C_i=p_i+u_i^3,\quad H_i=n_i+Mu_i^2,\quad M=\tau u,
$$

$$
E_w=\tau u^2-2M^2,\quad
P_w=\tau u^3/2-3M\tau u^2/2+M^3,\quad
N_w=\widehat N(u),\quad M=m/g.
\tag{10}
$$

所有 $M,u_i,p_i,n_i$ 在原图都是单位。以下新来源的准确原标签为四个 $C_i$、四个 $H_i$、$E_w,P_w,N_w$，加完整四 mean 的恢复误差；$M=\tau u$ 是原定义。

首先取

$$
S_i=2n_i^3-T_Np_i^2.
$$

未取原节点商时，有完整普通身份

$$
\begin{aligned}
S_i={}&
2H_i(n_i^2-Mu_i^2n_i+M^2u_i^4)
+2M^3C_i(p_i-u_i^3)\\
&-p_i^2(\tau H-ME_w).
\end{aligned}
\tag{11}
$$

因为 $T_N+2M^3=\tau H-ME_w$，(11) 使用同一个 M 和同一个真实节点，没有拼接独立根。

固定前四个新值为

$$
F_1=(S_A+S_B)/2,\quad F_2=h(S_A-S_B)/2,
$$

$$
F_3=(S_C+S_D)/2,\quad F_4=k(S_C-S_D)/2.
\tag{12}
$$

这些首先作为原必要正乘组合使用；后面的 norm 不被误称为原理想等价。

## 4. 同一个 P/(2N) 的全部零点条件

令

$$
\Lambda=\prod_i(2n_i),\qquad
V_i=p_i\prod_{j\ne i}(2n_j),\qquad
R_i=\prod_{j\ne i}(2n_j).
\tag{13}
$$

全部是原正乘，没有除一个未知节点头。逐节点有

$$
2M V_i-\Lambda u_i=2MR_iC_i-2u_iR_iH_i.
\tag{14}
$$

固定再取四个新值

$$
F_5=\tau V-\Lambda/2,\quad
F_6=\tau V^2-\Lambda^2/2,\quad
F_7=\tau V^3-\Lambda^3/2,\quad
F_8=\widehat N(V).
\tag{15}
$$

(14) 的有限幂差给 (15) 的完整 ordinary 来源，零点端分别使用

$$
\tau u=M,\qquad
\tau u^2-2M^2=E_w,\qquad
\tau u^3-4M^3=2P_w+3ME_w.
\tag{16}
$$

$F_8$ 用 $\widehat N(V)-(\Lambda/(2M))^2\widehat N(u)$ 的准确二次极化差，亦由 (14) 普通给出。只除旧 M；未反演 $\Lambda$。

所以八值的全原顺序固定为

$$
F_1,F_2,F_3,F_4,F_5,F_6,F_7,F_8.
\tag{17}
$$

本篇不只留下三个矩而删除完整 $N_w$，也不把 $\tau u=M$ 冒称新的零点方程。

## 5. 同点对称性只消 h、k，保全部 σ 厚度

在 (5) 的真八元环境中，块交换 A/B 是 $h\mapsto-h$ 且
$z\mapsto-z$；块交换 C/D 是 $k\mapsto-k$ 且
$z\mapsto-z$。恢复公式 (7) 保持同一个 H。

真实 $p_A,p_B$ 和相应权、$n_A,n_B$ 随第一交换置换；第二块同理。因此 (12)、(15) 的八值全部在两个交换下不变。由于 2 可逆，每值唯一写为

$$
F_i=A_i(t)+\sigma B_i(t),\qquad A_i,B_i\in K(t).
\tag{18}
$$

这一步必须对完整原值逐一验证，不能因为一个变量名叫“even”就假定它纯。特别，$\sigma B_i$ 不能被当成零。

对 (18) 有准确普通 norm 身份

$$
\boxed{
F_i(A_i-\sigma B_i)=A_i^2-B_i^2q_\sigma.
}
\tag{19}
$$

故 $A_i^2$ 是同一个原图的必要式；不是把 $A_i=0$ 当作原方程。$\sigma$ 的全部双重厚度由显示的 $B_i^2q_\sigma$ 乘子保留。

若 $A_i=N_i/D_i$ 是实际得到的有理系数，则真正进入固定 $K[t]$ 一元原算术的分子是

$$
G_i=N_i^2.
$$

其普通返回为

$$
G_i=D_i^2F_i(A_i-\sigma B_i)
+D_i^2B_i^2q_\sigma .
\tag{20}
$$

所有实际 $D_i$ 只能由 (9) 的已付因子与非零 K 常数组成；源必须逐一普通回乘验证，不能只记录一个必要 resultant。

## 6. 整 K 与实际旧单位支持

$K$ 用 $\theta^3-2$ 的全部三维普通商计算。其系数乘法及求逆可逐一返回一个 $(\theta^3-2)$ 乘子；这只使用常数域，不选择嵌入。参数 t 从始至终保为真正一元变量。

实际 $\Lambda$、$\prod p_i$ 和 $T_N$ 也在两个块交换下不变，分别为
$U_0(t)+\sigma U_1(t)$。它们是原单位，所以

$$
U_0\left(U^{-1}+\sigma U_1U^{-2}\right)=1
\quad\bmod q_\sigma
\tag{21}
$$

支付各自常数项 $U_0$。清其实际已付分母后得到实际分子旧单位。若某个 $U_0$ 在完整 K[t] 中恒零，则原 $U=\sigma U_1$ 的平方为零，与该旧单位相矛盾；这有 (21) 的普通来源，不是挑常数根。

固定旧支持 W 是 (9) 的九个线性因子与这三个实际分子之乘积。所有因子均有普通原付款；未知 cross 边、物理 F、任何未知首项及其范数都不加入 W。

## 7. 唯一新输入的完整目标边界

可以事前固定以下唯一新目标，数学仍未执行：

1. 在整 K 及 (5) 的八元环境中形成全部真实四 mean、完整八值 (17)、全部普通基乘法与 (20)，再进入源理想的 Euclid；不先试三值。
2. 依 (17) 原顺序对全部八个 $G_i\in K[t]$ 作完整 extended gcd，并对每一步乘回八个原分子。
3. 若最终 gcd 为 1，合并 (20) 与全部 ordinary DAG 直接返回原 1。
4. 若 gcd 非恒，唯一正目标是字面 $W^{\deg g}$；完整普通除法返回零余式才可由同一八原证书排除此面。
5. 若 gcd 恒零或这个目标余式未返零，保整个必要一元方案及全部根、原重数和 σ 厚度。不选 t 根、不改源顺序、不追加别的目标。

每个系数域结果还必须通过 $\theta^3-2$ 的普通商运输；若目标使用 W 的幂，保的是字面完整乘积，而非把模常数三次的代表误称全普通环的旧单位。有限幂差与所有普通商定义其未展开但完整的返回 DAG。

该输入只针对新增 $D^3=4$ 条件图。它不续任何 U0/T0/S0/h0 计算，不声称八个 norm 与原全理想相等，也不据此预报这一面已经关闭。程序、预算及首派若获登记，将另有原样源码和输入说明；本纯稿没有执行。

