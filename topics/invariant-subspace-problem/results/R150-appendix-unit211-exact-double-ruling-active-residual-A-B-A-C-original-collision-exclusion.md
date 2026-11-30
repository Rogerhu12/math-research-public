# unit211 精确二重 ruling 的活动余根：完整 N 一次系数、双点原 P/mean 与 A–B、A–C 整碰撞排除

日期：2026-11-30（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**完整纯证明；没有数学程序执行。** 本篇只处理已登记的光滑 $(1,4)$ 型、原单位点在曲线上、精确二重 ruling 关联。固定原配对 $K$、实际活动除子 $2A+B+C$、零点 $Z$ 和单位点原像 $R$ 始终为同一点数据。

设 $H$ 是该 ruling 的整个余二次，允许双根。若 $I$ 表示下文同一原几何环中的完整梯度理想，则
$$
\boxed{(I,H(A),H(B))=(1),\qquad
(I,H(A),H(C))=(1).}
\tag{1}
$$
等式 (1) 是普通理想等式，包含全部幂零厚度。在 $H(A)=0$ 的整个原图内，还将显示支付三个真实矩头
$$
u,\qquad 2u-p,\qquad 2u-q
\tag{2}
$$
及 $p,q,p-q$，并给 $b,c$ 的普通恢复差。

本篇没有排除 $H(B)=H(C)=0$，没有把 $H(A)$ 或 $\operatorname{Disc}(H)$ 付为全图单位，也没有关闭一般 $R$ 的整个二重层。

## 1. 已刊来源、准确范围与原代数

采用下列同一原模型：

- [精确二重 ruling 分类与双余位置核心](R150-appendix-unit211-one-four-external-unit-point-ruling-contact-classification-and-double-residual-position-core.md)，blob 4f4261aa4a1ffd99e6313e23381f521b56f47685，特别是 §2(13) 的精确层 $H(R)$ 单位。
- [同根三次与完整 P/N 模型](R150-appendix-unit211-one-four-double-contact-same-root-cubic-and-complete-PN-quintic-model.md)，blob 3da43c8664ddb71b8362c3e689d868a55fec0ae6，保全部最高、二次系数。
- [第二原中心与 canonical quartic pencil](R150-appendix-unit211-one-four-double-contact-second-original-center-phase-descent-and-third-contact-position-model.md)，blob c43abc1d8415df4ab1ca01ef0589f3000767de85，特别是 §1 的真实四列、§7(31)–(34) 的完整普通换基。
- [完整十六最高式的 nilpolar 权重恢复](R150-appendix-unit211-general-R-complete-sixteen-highest-original-nilpolar-trace-recovery-and-six-geometric-equations.md)，已刊 blob b67633c1e975b6513a2d65d672b9f12d56ea3158。
- [完整 N/mean、六 Gram 逆与十三线性兼容](R150-appendix-unit211-general-R-complete-original-N-mean-six-Gram-inverse-and-thirteen-linear-compatibilities.md)，已刊 blob a5be88d5ad766175a70d02ef6157b602a98308e7。

工作基环为上述原关联的任一实际 chart，系数在 $\mathbb Q$ 上，反演的几何量仅为既刊单位。它可以非约化。活动代数为
$$
\mathcal A=\mathcal R[\epsilon]/(\epsilon^2)\oplus\mathcal R\oplus\mathcal R,
\qquad
\tau(v)=a v_0+d v_1+bv_B+cv_C,\quad a+b+c=1.
\tag{3}
$$
$d,b,c,\rho$ 为原单位；不假设 $a\ne0$。记全单位为
$\mathbf1=e_A+e_B+e_C$，它与局部幂等元 $e_A$ 区别明确。

同一真实 Gram 的四行为
$$
g_A=(0,0,p,q),\quad
g_1=(0,r,s,t),\quad
g_B=(p,s,0,l),\quad
g_C=(q,t,l,0).
\tag{4}
$$
$g_1$ 是实际 dual 一阶系数，不是额外简单点。设
$\mathbf d=D\mathbf1$、$2f=\tau(\mathbf d)$，并记
$$
P(v)=\frac12\{\tau(v^3)-3\tau(v)\tau(v^2)+2\tau(v)^3\},
$$
$$
N(v)=\frac12\tau((\mathbf d-f)v^2)
-\tau(v)\tau(\mathbf d v)+f\tau(v)^2+\frac14\tau(vDv).
\tag{5}
$$
这些是原三次、二次式。原 mean 多项式为
$$
E(v)=\tau(v^2)-2\tau(\mathbf d v)-2\tau(v)^2+4f\tau(v).
\tag{6}
$$
因此 $E_A=E(g_A),E_B=E(g_B),E_C=E(g_C)$ 都是原节点 mean；真实 dual mean $E_1$ 也保留在 $I$ 内。

在同一真实截面上写
$$
\mathscr P=P(\mathbf q)+\rho\mathcal U^3,\qquad
\mathscr N=N(\mathbf q)+\rho m\mathcal U^2.
\tag{7}
$$
$I$ 保全部 $\mathscr P,\mathscr N$ 系数、全部原 mean 和既刊几何恢复误差。下面在 $R$ 使用的是完整多项式 $\mathscr N$ 的一次系数，绝不是在外部 $R$ 添加 mean。

旧[三半权 ruling 排除](R150-appendix-unit211-one-four-three-half-weight-rulings-original-mean-exclusion.md)，blob 1ffbc7eaf52c3b4fc355ebe7af8d3b693c2c44a1，关闭的是 $Q(\mathbf1)=0$ 且单位点不在曲线上的三条例外线。该文 §6 明确保留本篇的外部 $R$ 关联；它没有给出 (1)。

## 2. 同一 K 的实际 ruling、条件单位与活动导数头

采用适配 $R=[1:0]$ 的同一坐标运输。$R$ 与 $A,B,C,Z$ 的差是既刊原单位，所以在此 chart 四点全部有限；旧坐标中为无穷远的活动点并未删除。令
$$
\mathbf q(X,Y)=(XF,YF,XY^2H,Y^3H),\qquad
\mathcal U=YV,\qquad V=F+HW.
\tag{8}
$$
这里 $F=F_{\rm can}$，$W=\eta J_R$ 可直接取第二原中心稿 §7(31) 的显示二次式，故最后一式为确切定义。由同稿 (32)–(34)，四坐标是实际原四列的可逆换基；全部恢复误差已有普通来源。

$F_0=F(1,0)$、$H(1,0)$ 及无基点付款是旧单位。固定一个实际 Bézout 身份
$$
I_F(T)F(T,1)+I_H(T)H(T,1)=1.
\tag{9}
$$
其分母只来自已刊原无基点 resultant。没有反 $\operatorname{Disc}(H)$，也没有选择 $H$ 的任何一个根。

写 $\mathbf q(R)=\kappa\mathbf1$，$\kappa$ 为真实原尺度单位，令
$$
\vartheta=F_0/\kappa,\qquad
\mathbf1=(\vartheta,0,0,0)
\tag{10}
$$
为 ruling 坐标中的全单位。对 $i=A,B,C$，保实际 value 尺度 $\gamma_i$，使
$$
g_i=\gamma_i\mathbf q(S_i,1)
=(S_if_i,f_i,S_ih_i,h_i),
$$
$$
f_i=\gamma_iF(S_i,1),\quad
h_i=\gamma_iH(S_i,1),\quad
U_i=\gamma_i\mathcal U(S_i,1)
=f_i+h_iW(S_i,1).
\tag{11}
$$
$\gamma_i$ 全是原活动单位，不将它们规范后忘记原 Gram 的对称性。

设 $H_i=H(S_i,1)$，并定义普通系数
$$
\omega_i=\frac{I_F(S_i)}{\gamma_i},\qquad
v_i=I_H(S_i),\qquad
\widetilde v_i=I_H(S_i)-I_F(S_i)W(S_i).
$$
由 (9) 得两个完整付款
$$
\boxed{\omega_i f_i+v_iH_i=1,\qquad
\omega_iU_i+\widetilde v_iH_i=1.}
\tag{12}
$$
所以 $H_i=0$ 上 $f_i,U_i$ 为单位。这是该整个原零面内的身份，包含 nilpotent 基。

还可保留一个有用的纯几何头覆盖。令 $\ell_i:\mathcal A\to\mathcal R$ 为第 $i$ 个实际 value 泛函。由 $\ell_i(\mathbf1)=1$，有
$$
\ell_i(\mathbf q(T,1))
=F(T)(c_0T+c_1)+H(T)(c_2T+c_3),
\qquad c_0=\vartheta^{-1}.
\tag{13}
$$
固定原核的自极二重性准确给该式在 $T=S_i$ 的值和一阶导数均为零。置 $F_i=F(S_i)$、$K_i=c_2S_i+c_3$，以 $F_i$ 乘导数再减 $F_i'$ 乘值：
$$
c_0F_i^2+H_i'F_iK_i+
H_i(c_2F_i-F_i'K_i)=0.
\tag{14}
$$
把 (14) 代入 (9) 的平方，得到显示的普通单位身份
$$
1=A_iH_i+B_iH_i',
$$
$$
A_i=2I_F(S_i)F_iI_H(S_i)+I_H(S_i)^2H_i
-\frac{I_F(S_i)^2(c_2F_i-F_i'K_i)}{c_0},
\quad
B_i=-\frac{I_F(S_i)^2F_iK_i}{c_0}.
\tag{15}
$$
故 $H$ 在活动点处一旦取零，其实际导数必为单位。此结论不排外部双根。类似地，$V(Z)=0$ 和 (9) 直接给
$[I_H-I_FW](Z)H(Z)=1$。以下排除本身不需要除任何 $H_i'$。

## 3. 完整 N 一次系数给真实 mixed 极式

由 (5) 的真实迹与 $D\mathbf1=\mathbf d$，
$$
N(\mathbf1)=0,\qquad
J(v):=DN(\mathbf1)[v]
=\frac{\tau(\mathbf d v)-2f\tau(v)}2.
\tag{16}
$$
此 $DN$ 是二次式的导数，等于其对称双极式在 $(\mathbf1,v)$ 的值。

在 ruling 坐标中记 $n_{jk}=[x_jx_k]N$。式 (10)、$N(\mathbf1)=0$ 给 $n_{00}=0$。在 $R$ 的实际局部参数 $y=Y/X$ 中，令
$$
J_R^{N}=[y]\mathscr N(1,y).
$$
因为 $\mathcal U(1,y)$ 有因子 $y$，而 $\mathbf q(1,y)=(F,yF,y^2H,y^3H)$，
$$
J_R^{N}=F_0^2n_{01}.
$$
因此对每个活动点有完全未取商的身份
$$
\boxed{
J_i:=J(g_i)=
\frac{f_i}{\kappa F_0}J_R^{N}
+\frac{F_0}{\kappa}h_i(S_in_{02}+n_{03}).
}
\tag{17}
$$
右端第一个项是完整原 $\mathscr N$ 的指定系数；第二个项为 $H_i$ 的普通倍数。特别地
$$
J_i\in(I,H_i).
\tag{18}
$$
这条来源用完整二次系数，未使用不成立的“全参数 mean”。

同时
$$
\mathscr P_i:=P(g_i)+\rho U_i^3
=\gamma_i^3\mathscr P(S_i,1)
\tag{19}
$$
为全部十六最高原系数的普通线性组合。由 (12)，在 $H_i=0$ 原商中，$P(g_i)$ 是 $\rho,U_i$ 给出的单位。

## 4. H(A)=0 上的三头、两配对与原权重恢复

取
$$
u=\tau(g_A)=bp+cq,\qquad e=\tau(g_A^2)=bp^2+cq^2.
$$
由于 $g_A=(0,0,p,q)$ 是真实双点 value 行，
$$
\tau(g_A^3)=(p+q)e-pqu,\qquad
E_A=e-2u^2-4J_A.
\tag{20}
$$
代入完整原 $P$，得到普遍普通恒等式
$$
\boxed{
u(2u-p)(2u-q)
=-2P(g_A)+(p+q-3u)(E_A+4J_A).
}
\tag{21}
$$
所以保原最高误差后，
$$
u(2u-p)(2u-q)=
2\rho U_A^3-2\mathscr P_A+
(p+q-3u)(E_A+4J_A).
\tag{22}
$$
在 $(I,H_A)$ 的商中，(12)、(17)、(22) 支付乘积为单位，从而逐一支付 (2)。这一付款不要求 $a$ 非零，不要求先选任何 $H$ 根。

另外两个完全未取商的恒等式为
$$
\boxed{
bp(p-q)=E_A+4J_A+u(2u-q),\qquad
cq(q-p)=E_A+4J_A+u(2u-p).
}
\tag{23}
$$
原 $b,c$ 为单位，故 (22)–(23) 又在整个 $H_A=0$ 图支付
$p,q,p-q$。即使不用此前特殊坐标下同名配对的单位，也有当前同一物理点的明确来源。

在此原零面定义
$$
b_*=\frac{u(2u-q)}{p(p-q)},\qquad
c_*=\frac{u(2u-p)}{q(q-p)},\qquad a_*=1-b_*-c_*.
\tag{24}
$$
恢复差全部保为
$$
p(p-q)(b-b_*)=E_A+4J_A,\qquad
q(q-p)(c-c_*)=E_A+4J_A,\qquad
a-a_*=-[(b-b_*)+(c-c_*)].
\tag{25}
$$
这里只反 (22)–(23) 已由原条件支付的量；未把 $b_*,c_*$ 当成独立自由参数。原 dual 权重 $d$、完整 $g_1$ 和其它梯度继续保留。

## 5. 两个活动余根给实际行关系，先全程正乘

本节对任意两个不同活动点 $i,j$ 写出精确误差。设
$$
p_{ij}=\ell_i(g_j)=\ell_j(g_i),\qquad
\Delta_{ij}^{\rm pos}=S_j-S_i.
$$
位置差是原单位。定义
$$
A_{ij}=\frac{f_if_j\Delta_{ij}^{\rm pos}}{\vartheta},
\qquad
\mathcal R_{ij}=f_i g_j-f_j g_i-A_{ij}\mathbf1.
\tag{26}
$$
按 (11) 的真实四列直接计算，
$$
\boxed{
\mathcal R_{ij}
=(0,0,f_iS_jh_j-f_jS_ih_i,\ f_ih_j-f_jh_i).
}
\tag{27}
$$
它的每一坐标都在 $(H_i,H_j)$ 中；没有先除 $f_i$ 或 $f_j$。

令 $R_i=\ell_i(\mathcal R_{ij})$、$R_j=\ell_j(\mathcal R_{ij})$。真实自配对零与对称性给
$$
f_i p_{ij}=A_{ij}+R_i,\qquad
p_{ij}(f_i+f_j)=R_i-R_j.
\tag{28}
$$
因此令
$$
\Lambda_{ij}=f_i p_{ij},\qquad
\Delta_{ij}=\Lambda_{ij}(g_i+g_j-p_{ij}\mathbf1),
$$
便有全程正乘的普通恒等式
$$
\boxed{
\Delta_{ij}
=p_{ij}\mathcal R_{ij}-p_{ij}R_i\mathbf1
+(R_i-R_j)g_i\ \in(H_i,H_j)\mathcal A.
}
\tag{29}
$$
这就是下文使用的行关系来源，不是将两个自由 Gram 行强行设为互补。

同时 $p_{ij}$ 在该整个零面中的单位可以直接显示。置
$$
w_{ij}=\frac{\vartheta\,\omega_j}{\Delta_{ij}^{\rm pos}}.
$$
(12)、(28) 给
$$
\begin{aligned}
w_{ij}p_{ij}-1={}&
\frac{\vartheta\omega_i\omega_j}{\Delta_{ij}^{\rm pos}}R_i
-\omega_if_i v_jH_j\\
&+v_iH_i(w_{ij}p_{ij}-1).
\end{aligned}
\tag{30}
$$
所有系数仅除旧尺度、旧位置差；$w_{ij}$ 本身未除 $p_{ij}$。所以 $p_{ij}$、$f_i$、$U_i$ 都有当前两余根原商中的普通逆见证。

## 6. 完整 mean 差的正乘误差与显式普通终端

由原 (6)、(16)，对任何 $v\in\mathcal A$ 及标量 $p$，
$$
\boxed{
E(p\mathbf1-v)-E(v)=8J(v)+p(2\tau(v)-p).
}
\tag{31}
$$
该式保了全部 $\mathbf d,f$ 项；没有将 $E$ 当成只含二阶矩的式子。

更一般地，对 $v_0,\Delta,\Lambda$，定义普通多项式
$$
\begin{aligned}
\mathcal T_E(v_0,\Delta;\Lambda)={}&
2\Lambda\tau(v_0\Delta)+\tau(\Delta^2)
-2\Lambda\tau(\mathbf d\Delta)\\
&-4\Lambda\tau(v_0)\tau(\Delta)
-2\tau(\Delta)^2+4f\Lambda\tau(\Delta).
\end{aligned}
\tag{32}
$$
若 $\Delta=\Lambda(w-v_0)$，逐项展开恰有
$$
\Lambda^2\{E(w)-E(v_0)\}
=\mathcal T_E(v_0,\Delta;\Lambda).
\tag{33}
$$
这里没有反 $\Lambda$。取 $v_0=p_{ij}\mathbf1-g_i$，并用 (29)，记
$$
T_{ij}=\mathcal T_E(p_{ij}\mathbf1-g_i,\Delta_{ij};\Lambda_{ij}).
$$
则
$$
\boxed{
\Lambda_{ij}^2
\{E_j-E_i-8J_i-p_{ij}(2\tau(g_i)-p_{ij})\}
=T_{ij}\in(H_i,H_j).
}
\tag{34}
$$
右边由 (27)、(29)、(32) 给确定的有限加乘 DAG；各二次项仍是两余根理想的普通倍数。

现在取 $i=A,j=B$，所以 $p_{AB}=p$，并写
$\Lambda=f_Ap$、$T=T_{AB}$。将 (22) 乘 $p\Lambda^2$，再以 (34) 替换唯一的
$\Lambda^2p(2u-p)$，得到完整普通终端
$$
\boxed{
\begin{aligned}
2\rho U_A^3 f_A^2p^3={}&
2p\Lambda^2\mathscr P_A\\
&+u(2u-q)
\{\Lambda^2(E_B-E_A-8J_A)-T\}\\
&-p\Lambda^2(p+q-3u)(E_A+4J_A).
\end{aligned}
}
\tag{35}
$$
(17) 把每个 $J_A$ 返到原 $J_R^N$ 和 $H_A$；(19) 把 $\mathscr P_A$ 返到十六原最高系数；(34) 把 $T$ 返到 $H_A,H_B$。于是 (35) 右边确在 $(I,H_A,H_B)$ 中。

最后一行单位付款也可全普通完成。左边的逆见证取
$$
\Omega_{AB}=(2\rho)^{-1}\omega_A^5w_{AB}^3.
\tag{36}
$$
它与 (35) 左边的乘积为
$$
(\omega_AU_A)^3(\omega_Af_A)^2(w_{AB}p)^3
\equiv1\pmod{(H_A,H_B)}.
\tag{37}
$$
每个因子的差由 (12)、(30) 已明确给出。按
$x^n-1=(x-1)\sum_{j=0}^{n-1}x^j$ 及有限乘积差展开，(37) 是有确定普通乘子的恒等式，不需取根、不需 Nullstellensatz，也不需将任何新头倒入基环。因此 (35)–(37) 得第一条 (1)。

交换 $B,C$，同时交换
$$
b\leftrightarrow c,\quad p\leftrightarrow q,\quad
s\leftrightarrow t,\quad E_B\leftrightarrow E_C,
$$
得到相同的 $A,C$ 原证书。其左端为
$2\rho U_A^3f_A^2q^3$，全单位付款完全相同，给第二条 (1)。

## 7. 厚度、无穷远、换图及未关闭范围

本证明没有把 $H$ 分裂为两个根。它只在原环中加入实际评价
$H(A),H(B)$ 或 $H(A),H(C)$，并给恒等式 (35)–(37)。所以跨分量 nilpotent、活动位置的非约化变化以及 $H$ 的原二次厚度均保留。

(15) 仅说 $H$ 在任何活动点取零时该点是简单余根；外部二重余根仍未排除。更不能从 (1) 推出 $H(B),H(C)$ 的理想是单位。本篇没有对那一支使用双点行 $g_A$ 的两 support 递推。

当前以 $R$ 适配为无穷远的坐标只用于写 (8)。所有截面和固定 $K$ 同时按实际可逆线性变换运输；$A,B,C,Z$ 与 $R$ 的原差支付各自有限 chart。过渡时各 $H_i$ 只乘可逆评价尺度，$J_R^N$ 只作完整原二次系数的可逆运输。因而 (1) 覆盖旧坐标的无穷远，不把已实闭的两个固定端点结论经 Möbius 变换外推。

canonical pencil 的实际恢复、完整 $P/N$ 及实际 mean 来源分别由第 1 节所列既刊普通身份接回。本篇新增计算全为显示的加乘、有限差幂与旧单位逆；没有对 Hcal、K16、二十列、两端 FIRST 或其它冻结目标作任何执行。

当前得到的是两条真实位置碰撞面的整空性，以及 $H(A)=0$ 上的原矩头和权重恢复。一般 $R$ 的 exact e2 剩余图、$H(B)=H(C)=0$ 及整个不变子空间问题继续开放。
