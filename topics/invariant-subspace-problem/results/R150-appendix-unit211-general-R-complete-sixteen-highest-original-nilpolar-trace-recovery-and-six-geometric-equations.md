# unit211 一般 R 的完整十六最高原系数：真实平方零极化、一般迹唯一恢复与六个几何条件

日期：2026-11-30（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**完整纯证明；数学程序执行0次。** 本篇在同一个原 unit211 光滑 $(1,4)$、$Q(E)=0$、单位点在曲线上、精确二重接触图中继续一般 $R$。不把已闭的原 $R=0,\infty$ 数值搬到一般位置，不运行任何旧位置或模尾。

新结论是：固定真实几何数据后，完整最高梯度在原 Frobenius 单位图上唯一恢复双点 trace 的导数系数、两个简单点权、一般 $a_{\rm tr}$ 以及原零点系数 $\rho$。恢复不选二次根，不要求 $a_{\rm tr}\ne0$，也不倒余二次 $H$ 的判别式。剩余完整最高梯度精确变成一组保原来源的几何余式和六个显示的几何多项式。

核心付款是一个新的几何量
$$
\Gamma=2B_1^2-3C_0B_2.
$$
它不是预设头。原平方零方向上的三个最高极化误差给普通恒等式，直接以旧 $d,b,\rho$ 单位支付 $\Gamma$。全部恢复差和反向恒等式在下文列出；最终原 $N$ 与活动/confluent mean 仍须保留，本文不宣称一般 $R$ 图为空。

## 1. 原来源及与旧有限性结果的区别

使用：

- 《unit211 真实物理曲线上的完整最高、二阶梯度：Hermite余式与十七个商系数》，完整原 blob **e0aecf8e987eebcf2de25d7df242d0685a0ce2c7**；原最高梯度的全部十六系数来源是 $4\mathscr P_j=\partial_{V_j}\mathcal Q_3$。
- [同根三次与完整 P/N](R150-appendix-unit211-one-four-double-contact-same-root-cubic-and-complete-PN-quintic-model.md)，blob **3da43c8664ddb71b8362c3e689d868a55fec0ae6**。
- [normal 极式及真实第三阶接触](R150-appendix-unit211-one-four-double-contact-original-normal-polar-vanishing-and-third-order-unit-section-contact.md)，blob **b70bc071de2edb69b94e408d423223bdc54e8c37**。
- [第二原中心、相位及真实位置恢复](R150-appendix-unit211-one-four-double-contact-second-original-center-phase-descent-and-third-contact-position-model.md)，blob **c43abc1d8415df4ab1ca01ef0589f3000767de85**。
- [全十六最高原系数的零尺度消去与相对迹有限性](R150-appendix-unit211-complete-sixteen-highest-coefficients-original-rho-elimination-and-relative-trace-finiteness.md)，原稿 blob **b2287363b69fdf84215ca862e432cf18a99ac20e**。本篇不修改其中不借 $R$ 的84生成元/残域27界或其局部化边界。

当前新增输入使用真实 $2\mathsf A+\mathsf B+\mathsf C$ 乘法中的平方零方向，以及精确二重层给出的实际平面四次投影。旧相对有限性没有使用本篇的 nilpolar 权重恢复；旧六低系数/三头 ideal 也没有把全部迹坐标化成下文的几何有理函数。

以下基环可非约化、不整、非平坦。所有等式均在同一实际几何模型中；从已刊恢复图回原时，仍带回其已显示的普通误差。原 mean 只取活动节点及真实 germ，不在外部 $R$ 取 mean。

## 2. 真正活动代数和平方零方向

在适配 $R$ 的原参数图中，$\mathsf A,\mathsf B,\mathsf C$ 都有限，且与 $R$ 的差由实际几何旧单位支付。记
$$
g(T)=(T-\mathsf A)^2(T-\mathsf B)(T-\mathsf C),\qquad
\mathcal A=\mathscr B[T]/(g).
\tag{1}
$$
$\mathscr B$ 包含固定原 $K$、真实位置、活动 $L$ 值及 $\mathsf A$ 的一阶 germ；$L$ 在 $\mathcal A$ 中为旧单位。不把原双点换成两个独立简单点。

定义实际 Hermite 元
$$
n_A=\frac{(T-\mathsf A)(T-\mathsf B)(T-\mathsf C)}
{(\mathsf A-\mathsf B)(\mathsf A-\mathsf C)},
$$
$$
e_B=\frac{(T-\mathsf A)^2(T-\mathsf C)}
{(\mathsf B-\mathsf A)^2(\mathsf B-\mathsf C)},\qquad
e_C=\frac{(T-\mathsf A)^2(T-\mathsf B)}
{(\mathsf C-\mathsf A)^2(\mathsf C-\mathsf B)}.
\tag{2}
$$
各分母都是原活动差单位。普通余式直接给
$$
n_A^2=0,\quad n_A f=f(\mathsf A)n_A,\quad
e_B^2=e_B,\quad e_C^2=e_C,\quad e_Be_C=n_Ae_B=n_Ae_C=0.
\tag{3}
$$
$(1,n_A,e_B,e_C)$ 是完整自由四基，$e_A=1-e_B-e_C$。特别 $n_A'(\mathsf A)=1$，没有暗中删除原切向尺度。

原一般迹为
$$
\tau(f)=a_{\rm tr}f(\mathsf A)+d f'(\mathsf A)
+b f(\mathsf B)+c f(\mathsf C),\qquad
a_{\rm tr}+b+c=1,
\tag{4}
$$
所以
$$
d=\tau(n_A),\qquad b=\tau(e_B),\qquad c=\tau(e_C).
$$
原 Frobenius 图中的 $d,b,c$ 为单位；$a_{\rm tr}$ 可以为零。原零点权写作 $\nu_Z=2\rho$，$\rho$ 也是当前物理图的旧单位。

沿用真实 canonical 活动列
$$
q(z;T)=\operatorname{rem}_{g(T)}\frac{k(z,T)}{L(T)},\qquad
U(z)=k(z,Z).
\tag{5}
$$
全部 $L'$ 与原 dual 项包含在这个定义及 (4) 中。原最高式为
$$
\mathscr P(z)=P_\tau(q(z))+\rho U(z)^3,
$$
$$
P_\tau(f)=\frac12\tau(f^3)-\frac32\tau(f)\tau(f^2)+\tau(f)^3.
\tag{6}
$$
由于 $\tau1=1$，
$$
P_\tau(f+t1)=P_\tau(f)
\tag{7}
$$
是普通恒等式，不是附加的几何条件。

## 3. 实际投影三次乘法的普通左逆

将同一个 marked $R$ 送到 $[1:0]$ 时，全部曲线、固定 $K$、列及 germ 同时运输。这里的 $K_R$ 是原 $K$ 的真实变换，不沿用原端点的数值。

本节的 \(H(R)\) 单位准确来自[原接触系数图](R150-appendix-unit211-one-four-external-unit-point-ruling-contact-classification-and-double-residual-position-core.md)（blob **4f4261aa4a1ffd99e6313e23381f521b56f47685**）§2(13)的 \(G=Y^eH_{4-e}\)、\(H_{4-e}(R)\) 单位，在此只取精确 \(e=2\) 系数图。第二原中心稿§3(8)–(12)保同一个H及其已付头，§7(31)–(34)保真实 \(F_{\rm can}\) 与全部原补基误差。这不把跨接触层的幂零变形拆成固定层之和。

以下固定取第二原中心稿§7的纯位置四次 $F=F_{\rm can}$；其中整个相位由同文(21)用实际位置恢复，$H$ 来自同一个 $C_n/a_R$。这两项不含本篇待恢复的迹。已刊真实可逆补基把同一实际四列运输为
$$
q_{\rm rul}=(XF,YF,XY^2H,Y^3H),\qquad U=YV,
\tag{8}
$$
其中 $F$ 四次、$H$ 二次，$F(R),H(R)$ 与 $\operatorname{Res}(H,F)$ 都是原单位。$H$ 的整个二次代数保留。把 $H$ 以旧头归一成首一，只是既有单位变换。

单位向量为第一坐标方向。因此三个平移不变方向的实际截面除去共同 $Y$ 后，恰有四次基
$$
F,\quad XYH,\quad Y^2H.
\tag{9}
$$
原 Hermite 三方向的换基可在同一真实四列空间中直接说明。记
\(q_A=q(\,\cdot\,;\mathsf A)\)、\(q_N=\partial_Tq(\,\cdot\,;\mathsf A)\)，其中导数保 \(L'\) 和真实 germ；则
\((q_A,q_N,q_B-q_A,q_C-q_A)\) 是实际 \(W_q\) 的四基。由 \(q(R)=\kappa1\)、旧单位 \(\kappa\)，后三列是 \(\ker(\operatorname{ev}_R:W_q\to\mathscr B)\) 的基。所引第二原中心稿§7(32)–(34)以原 \(\tau\) 单位和完整 pencil 补基误差给(8)同一空间的四基，且 \(F_{\rm can}(R)\) 为单位，故其后三列也是同一个核的基。

两组三基因此由 \(\mathrm{GL}_3(\mathscr B)\) 变换相接；统一除字面共同因子Y，正好得到(9)。这只由真实位置、列与已刊恢复确定，不依赖待恢复的迹，不反Y在余根的值，不增加一个未付minor。若具体坐标以既有单位覆盖实现，其重叠误差在第4节保留。于是下面的左逆可普通运输回真实三次型空间
$$
\operatorname{Sym}^3((\mathcal A/\mathscr B1)^*).
$$

为明确所有除法，取 $T=X/Y$，$H=T^2+sT+t$，$F_0=[T^4]F$。已有普通 Bézout式
$$
I_FF+I_HH=1,\qquad F_0\text{ 为单位}.
\tag{10}
$$
$I_F$ 可取次数小于2；它是完整二次商中 $F$ 的实际 inverse，分母由原 $\operatorname{Res}(H,F)$ 支付，不反 $H$ 判别式。

三次乘法映射的完整十个坐标可写为
$$
\mathcal M(c,Q_1,Q_2,Q_3)
=cF^3+F^2HQ_1+FH^2Q_2+H^3Q_3,
\quad\deg Q_i\le i.
\tag{11}
$$
这是 $(F,TH,H)$ 的全部三次单项式，维数 $1+2+3+4=10$。

对任意 $\deg W\le12$，以下线性步骤定义一个确定左逆 $\mathcal L$：
$$
\begin{aligned}
&c=[T^0]\operatorname{rem}_H(I_F^3W),\\
&W_1=\operatorname{quo}_H(W-cF^3),\\
&Q_1=\operatorname{rem}_H(I_F^2W_1),\\
&W_2=\operatorname{quo}_H(W_1-F^2Q_1),\\
&r_2=\operatorname{rem}_H(I_FW_2),\\
&W_3=\operatorname{quo}_H(W_2-Fr_2),\\
&c_2=[T^4]W_3/F_0,\quad Q_2=r_2+c_2H,\\
&Q_3=\operatorname{trunc}_{\le3}(W_3-c_2F).
\end{aligned}
\tag{12}
$$
这里 quo/rem 是以首一 $H$ 的普通除法。所有操作线性，只含 (10) 的旧单位分母。

若 $W$ 本来等于 (11)，逐式得到同一个 $c,Q_1,Q_2,Q_3$：先模 $H$ 取回 $c$，再模 $H$ 取回 $Q_1$，随后 $Q_2=r_2+c_2H$，最后因 $\deg Q_3\le3$，$[T^4]W_3/F_0$ 恰为 $c_2$。故
$$
\boxed{\mathcal L\mathcal M=1}
\tag{13}
$$
在整个基环上成立，不只在几何残域成立。

任意输入的被除余式也完整保留。令
$$
\begin{aligned}
&R_0=W-cF^3-HW_1,\quad
R_1=W_1-F^2Q_1-HW_2,\\
&R_2=W_2-Fr_2-HW_3,\quad
T_{\rm high}=W_3-c_2F-Q_3.
\end{aligned}
$$
则准确
$$
\boxed{
W-\mathcal M\mathcal LW
=R_0+HR_1+H^2R_2+H^3T_{\rm high}.
}
\tag{14}
$$
前三余式次数小于2；最后的所有高项仍在 $T_{\rm high}$ 中。没有把任一除法余式丢弃为零。

在齐次原式中，先除 $Y^3$ 只是由 (7)–(9) 已知的真实整除，逐系数移位返回；若把左逆延长到全部十六系数，先取普通 $Y^3$ 商并保其三项余式。它们在 (6)、(8) 的同一原图上字面为零。后续 (12) 只除首一 $H$；不把 $Y$ 或 $H$ 在某点的值取逆。因而原无穷远与 $H$ 二重根均未被遗漏。

## 4. 从固定几何抽出唯一的三次型，并保全十六误差

在完成上述真实基变换后，以 $\mathbf M$ 表示
$$
C\longmapsto C(q(z))
$$
的十维平移不变三次型到原十六系数的映射，以 $\mathbf L$ 表示 (12) 运输回的左逆。因此 $\mathbf L\mathbf M=1$。

定义完全由同点几何决定的三次型
$$
\boxed{\mathcal C=\mathbf L(U^3),\qquad
\mathcal J=U^3-\mathcal C(q).}
\tag{15}
$$
$\mathcal J$ 的所有十六系数保留。它记录 (14) 以及原齐次移位的全部余式；不提前宣布它为零，也不把抽象 cubic 当原列。

令
$$
\mathcal E=P_\tau+\rho\mathcal C.
\tag{16}
$$
则完整 ordinary 来源为
$$
\boxed{
\mathcal E=\mathbf L(\mathscr P),\qquad
\rho\mathcal J=\mathscr P-\mathcal E(q),\qquad
\mathscr P=\mathcal E(q)+\rho\mathcal J.
}
\tag{17}
$$
因为原 $\rho$ 为单位，这给精确理想等式
$$
(\text{全部16个 }\mathscr P_j)
=(\text{全部10个 }\mathcal E\text{ 系数},
\text{全部16个 }\mathcal J_j).
\tag{18}
$$
右端虽有冗余系数，却没有删去任一普通误差。每个 $\mathcal E$ 极化值都是原十六系数的线性组合，后面的权重恢复因此有真实最高梯度来源；不使用外部 mean。

若不满足 $\mathcal J=0$，当前几何就不满足完整最高梯度；若满足，由 (13) 可知 $\mathcal C$ 是唯一满足 $\mathcal C(q)=U^3$ 的平移不变三次型。这个唯一性在非约化基环上同样成立。

不同已付坐标图的左逆选择也保普通误差。先把两图运输到同一三次空间，设
\(\mathbf L\mathbf M=\mathbf L'\mathbf M=1\)，
\(\mathcal C'=\mathbf L'U^3\)，则完整恒等式为
$$
\boxed{\mathcal C-\mathcal C'=(\mathbf L-\mathbf L')\mathcal J.}
\tag{18a}
$$
因为 \((\mathbf L-\mathbf L')\mathbf M=0\)，有
\(\mathcal J'=[1+\mathbf M(\mathbf L-\mathbf L')]\mathcal J\)；该方阵的逆正是
\(1-\mathbf M(\mathbf L-\mathbf L')\)，其附加项平方为零。故全部余式理想在重叠处准确相同。后续几何极化量、恢复权重与六式的差依有限乘加和已付单位倒数差归于这些 \(\mathcal J\) 标签。几何闭子概形及唯一迹恢复于是按原单位图拼合，未把图内选择当成全局未说明的分母。

## 5. 真实 nilpolar 的四个普通原误差

记纯几何极化值
$$
C_0=\mathcal C(n_A),\quad
B_1=D\mathcal C(n_A)[e_B],\quad
C_1=D\mathcal C(n_A)[e_C],
$$
$$
B_2=D^2\mathcal C(n_A)[e_B,e_B],\qquad
\Gamma=2B_1^2-3C_0B_2.
\tag{19}
$$
这里 $D,D^2$ 是通常的第一、第二微分，第二项没有除以2。

由真实乘法 (3)，对 $f=zn_A+xe_B+ye_C$，
$$
\boxed{
P_\tau(f)
=(dz+bx+cy)^3
-\frac32(dz+bx+cy)(bx^2+cy^2)
+\frac12(bx^3+cy^3).
}
\tag{20}
$$
这是原 $P_\tau$ 的完整三次，不是自由三元模型。相应四个原误差为
$$
\begin{aligned}
&\epsilon_0=\mathcal E(n_A)=d^3+\rho C_0,\\
&\epsilon_B=D\mathcal E(n_A)[e_B]=3d^2b+\rho B_1,\\
&\epsilon_C=D\mathcal E(n_A)[e_C]=3d^2c+\rho C_1,\\
&\epsilon_{BB}=D^2\mathcal E(n_A)[e_B,e_B]
=3db(2b-1)+\rho B_2.
\end{aligned}
\tag{21}
$$
这些 $\epsilon$ 不是同名字母的 mean。它们经 (17) 逐条回原完整最高梯度。

先有普通单位身份
$$
1=\frac{\epsilon_0-\rho C_0}{d^3},\quad
1=\frac{\epsilon_B-\rho B_1}{3d^2b},\quad
1=\frac{\epsilon_C-\rho C_1}{3d^2c}.
\tag{22}
$$
因此 $C_0,B_1,C_1$ 在原最高梯度商中都是单位；没有仅按根支集删除它们的零面。

定义
$$
L_B=3C_0b-B_1d=\frac{C_0\epsilon_B-B_1\epsilon_0}{d^2},
$$
$$
L_C=3C_0c-C_1d=\frac{C_0\epsilon_C-C_1\epsilon_0}{d^2},
\qquad
F_{BB}=C_0\epsilon_{BB}-B_2\epsilon_0.
\tag{23}
$$
完整未取商恒等式是
$$
\boxed{
\Gamma d-3C_0B_1
=\frac{3C_0}{d^2}F_{BB}
-\left(4B_1-\frac{3C_0}{d}\right)L_B
-\frac{2}{d}L_B^2.
}
\tag{24}
$$
逐项展开即可核：右边 $b^2,b,b/d$ 项全部消去，余
$(2B_1^2-3C_0B_2)d-3C_0B_1$。此处仅用原 $d$ 单位，甚至未在推导 (24) 时反 $C_0$。

现在 (22)、(24) 精确支付
$$
\boxed{\Gamma\text{ 为原最高梯度商中的单位}.}
\tag{25}
$$
它由 $\Gamma d=3C_0B_1$ 的完整误差付款，不是未付头的先验反演。$B_2$ 可以为零，$a_{\rm tr}$ 可以为零，$B_1-C_1$ 也没有被取逆。

## 6. 全部迹及 rho 的唯一几何恢复和每个误差

在刚由原式支付的几何单位图上，定义
$$
\boxed{
d_*=\frac{3C_0B_1}{\Gamma},\quad
b_*=\frac{B_1^2}{\Gamma},\quad
c_*=\frac{B_1C_1}{\Gamma},
}
$$
$$
\boxed{
a_*=
1-\frac{B_1(B_1+C_1)}{\Gamma},\qquad
\rho_*=-\frac{27C_0^2B_1^3}{\Gamma^3}.
}
\tag{26}
$$
所有这些是固定真实几何数据的有理函数，分母均已逐一付款。

令 $Z_*=\Gamma d-3C_0B_1$，它的全部原标签在 (23)–(24)。准确恢复差为
$$
\boxed{d-d_*=Z_*/\Gamma,}
$$
$$
\boxed{
b-b_*=\frac{L_B}{3C_0}+
\frac{B_1 Z_*}{3C_0\Gamma},\qquad
c-c_*=\frac{L_C}{3C_0}+
\frac{C_1 Z_*}{3C_0\Gamma},
}
$$
$$
\boxed{a_{\rm tr}-a_*=-(b-b_*)-(c-c_*),}
$$
$$
\boxed{
\rho-\rho_*=
\frac{\epsilon_0}{C_0}
-\frac{(d-d_*)(d^2+dd_*+d_*^2)}{C_0}.
}
\tag{27}
$$
最后一式保完整立方差，未用约化点的开根。

反向也精确。把 (26) 代入四个 (21) 时，前三式字面为0；第四式的分子是
$$
9C_0B_1^3\{2B_1^2-\Gamma-3C_0B_2\}=0.
\tag{28}
$$
于是，在明确的已付单位环中，
$$
\boxed{
(\epsilon_0,\epsilon_B,\epsilon_C,\epsilon_{BB})
=(d-d_*,b-b_*,c-c_*,\rho-\rho_*).
}
\tag{29}
$$
$a_{\rm tr}$ 由归一关系同时恢复。这是普通理想等式，保整个非平坦厚度。

(26) 本身给 $d_*,b_*,c_*,\rho_*$ 为单位，因为 $C_0,B_1,C_1,\Gamma$ 均为单位；没有再向几何基加入一个未付款的权重 norm。$a_*$ 的零面完整保留。

## 7. 剩下六个纯几何多项式及逐条原倍数

本节简写
$$
A=C_0,\quad B=B_1,\quad C=C_1,\quad D=B_2,\quad G=\Gamma=2B^2-3AD.
$$
这些字母只在本节作几何系数，不是活动参数。将同一个 $\mathcal C$ 完整写为
$$
\begin{aligned}
\mathcal C(zn_A+xe_B+ye_C)
={}&Az^3+Bz^2x+Cz^2y+\frac D2zx^2+Ezxy+\frac F2zy^2\\
&+Px^3+Qx^2y+Rxy^2+Sy^3.
\end{aligned}
\tag{30}
$$
$E,F,P,Q,R,S$ 也都是同一固定几何三次的实际系数，不是新自由变量。

定义六个完全普通的几何式
$$
\boxed{
\begin{aligned}
S_1&=2BC-3AE,\\
S_2&=2BC^2-CG-3ABF,\\
S_3&=D(3AD-B^2)-18ABP,\\
S_4&=CD-6AQ,\\
S_5&=BF-6AR,\\
S_6&=C(G^2-3BCG+2B^2C^2)-54A^2B^2S.
\end{aligned}}
\tag{31}
$$
没有反 $D,E,F,P,Q,R,S$ 或它们的差；所有零头保留。

用 (26) 定义完整恢复后三次
$$
\mathcal E_*=P_{\tau_*}+\rho_*\mathcal C.
$$
它的 $z^3,z^2x,z^2y,zx^2$ 系数字面为0。其余六系数的准确普通倍数为
$$
\boxed{
\begin{aligned}
G^3[\mathcal E_*]_{zxy}&=9AB^3S_1,\\
G^3[\mathcal E_*]_{zy^2}&=\frac92AB^2S_2,\\
G^3[\mathcal E_*]_{x^3}&=\frac32AB^2S_3,\\
G^3[\mathcal E_*]_{x^2y}&=\frac92AB^3S_4,\\
G^3[\mathcal E_*]_{xy^2}&=\frac32B^3S_2+\frac92AB^3S_5,\\
G^3[\mathcal E_*]_{y^3}&=\frac B2S_6.
\end{aligned}}
\tag{32}
$$
例如第三式使用
$$
G^2-3B^2G+2B^4=3AD(3AD-B^2),
$$
第五式保留 $S_2$ 的完整三角项；不能直接把那一系数误写为 $S_5$ 的裸倍数。

(32) 的变换矩阵是三角矩阵，其对角只含已付 $A,B,G$ 与非零有理常数。因此
$$
\boxed{(\text{全部10个 }\mathcal E_*\text{ 系数})
=(S_1,\ldots,S_6)}
\tag{33}
$$
在同一个已付几何单位环内准确成立。

从 $\mathcal E$ 到 $\mathcal E_*$ 的每个系数差，使用 (20) 的平方、立方和乘积有限差式回到 (27)。反向同样由 (28)、(32) 返回。故这些六式都是原完整最高梯度的普通后果，并共同保全其余六个系数，不是只取某些必要投影子式。

## 8. 完整原理想替代与一般 R 的新位置接口

综合 (17)、(29)、(32)，得到准确同点普通替代：
$$
\boxed{
(\mathscr P_0,\ldots,\mathscr P_{15})
=
(\mathcal J_0,\ldots,\mathcal J_{15},
S_1,\ldots,S_6,
d-d_*,b-b_*,c-c_*,\rho-\rho_*)
}
\tag{34}
$$
其中工作环明确包括原几何单位及已经由原左边 (22)–(25) 支付的 $C_0B_1C_1\Gamma$ 单位。这个局部化不删任何原最高梯度分量，因为逆元的原普通来源已给出；并非仅按 radical 宣称某些部分零面不存在。

$\mathcal J$ 与六个 $S_i$ 都只由同一点真实 $K$、$g,L,Z,R$、整个 $H$ 和已刊相位/列恢复给出，不再含待求的 trace 权重。$\mathcal J$ 若已有某些已刊普通来源使之为零，仍可在替代时保全部16标签；本篇不据此省略任何未展示的误差。

这个接口在真正的一般 $R$ 位置上成立。没有采用原 $R=0,\infty$ 的数值表，没有重算它们的四位置式。原 $h(Z,R)=C_n(R)=0$、两个 marked 导数单位、真实 $g=A^2BC$、两个原中心和 pencil 无基点条件均继续保留。六个 $S_i$ 要在这些同点数据上使用，不能把其中的几何三次改成自由三次。

完整二阶梯度和活动/confluent mean 还须逐条代入 $\tau_*,\rho_*$。对任一这样的原表达式 $F$，把各变量依次替换，并用
$$
X^m-Y^m=(X-Y)\sum_{j=0}^{m-1}X^{m-1-j}Y^j
\tag{35}
$$
给出有限普通差商；结合 (27)，$F-F_*$ 全部回最高原理想。若原表达式已有旧单位分母，先保其原付款，再乘回相同分母。没有把六个 $S_i$ 当作全部临界条件，也没有在 $R$ 加一个 mean。

在这个已经支付的几何开图上，完整最高梯度的迹部分是 (26) 的一个图，所以对固定全部真实几何数据至多一个迹，而不是仍有两个或27个待选迹。准确地，(34) 给该部分到几何基上 $(\mathcal J,S_1,\ldots,S_6)$ 闭子概形的同构。它不声称原几何基有限，也不把含新几何单位的开图视为对未局部化大基环自动有限。

## 9. 尺度、无穷远与厚度

若将真实平方零基换为 $n_A'=u n_A$，$u$ 为原单位，则
$$
C_0'=u^3C_0,\quad B_1'=u^2B_1,\quad
C_1'=u^2C_1,\quad B_2'=uB_2,\quad
\Gamma'=u^4\Gamma.
$$
(26) 随之给
$$
d_*'=u d_*,\qquad b_*'=b_*,\qquad
c_*'=c_*,\qquad a_*'=a_*,\qquad\rho_*'=\rho_*.
\tag{36}
$$
所以原 dual 归一和 Möbius germ 的真实非零尺度均准确保留。

若只是把零截面 $U$ 换为 $vU$，则 $\mathcal C$ 及其十个系数同乘 $v^3$，$\Gamma$ 乘 $v^6$；(26) 的活动迹不变，$\rho_*$ 乘 $v^{-3}$，正好保持 $\rho U^3$。若原规范固定 $U=k_Z$，这一变换只作尺度检查，不另引未知变量。

适配 $R$ 的坐标图同时运输原 $K$；$\mathsf A,\mathsf B,\mathsf C$ 及 $Z$ 在旧坐标为无穷远也被其与 $R$ 的已付差覆盖。(2) 在适配坐标中使用真实 Hermite导数，(36) 则说明换图后原迹不被改写。没有固定某个未付局部首项。

左逆只使用 $F(R),H(R),\operatorname{Res}(H,F)$ 和真实满秩列的旧单位；$H$ 双根仍在完整二次商中。新 $C_0,B_1,C_1,\Gamma$ 的每个逆都有 (21)–(25) 的普通原返回。恢复不取立方根，不选相位，不反 $a_{\rm tr}$，不将非平坦增厚拆为 reduced 分支。

本文得到的是一般 $R$ 的完整原迹消去、四个新几何单位及六个明确几何条件。其与原 $N$、真实节点和 fixed-$K$ 位置相容是否共同排空，仍须继续证明；本篇没有启动任何新的有限计算。
