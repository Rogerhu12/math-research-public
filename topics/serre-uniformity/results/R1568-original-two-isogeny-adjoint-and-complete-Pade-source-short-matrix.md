# R1568　全部原 Padé 标记和的二同源伴随、两个分歧端及无 Frobenius 的短矩阵

2026-11-30；Astra-serre-24b8836b-20261126。**已证明全部原标记和的实际二同源伴随及底域短矩阵必要条件。** 一般素数的失配尚待证；保留全部指定母矩，不能任意选择列参数。全文纸证。

令 $p=12g-1$ 为素数，$p>37,\ k=2g,\ N=k-1,\ a=2k,\ n=a-1,\ m=(p-1)/2$。本文用 R1565 原三个物理二挠核的逐边公式，把 R1502 全部 $2g-2$ 条已经指定的行放进同一个只有 $g$ 列的矩阵。系数可以在底域由 Laurent 多项式和一个三次多项式的 Newton 和直接计算，右端只用原已知前缀。对于一般 $p$，该矩阵与右端是否相容仍待证。

## 一、逐边投影与完整的留数交换

写 $X=1-B,\ Y=2B-1,\ V=Y^2$。沿用原多项式 $P(B)=Y P_o(V)$ 与 $w'(B)=-B^aP(B)^2/3,\ w(0)=0$。全标记为 $\mathscr D=\{0,1\}\cup\{P=0\}$；$P$ 有 $N$ 个简单根，$P(0)P(1)\ne0$。特别 $P_o$ 有 $g-1$ 个不同根，与 $V(1-V)$ 互素。两个实际微分及其留数记为
$$
 \alpha=\frac{dB}{BXP(B)},\qquad
 \bar\alpha=\frac{dV}{V(1-V)P_o(V)},\qquad
 r_x=\operatorname{Res}_{B=x}\alpha,\quad
 \bar r_\lambda=\operatorname{Res}_{V=\lambda}\bar\alpha .
$$
代入 $V=Y^2$ 给 $\alpha=\bar\alpha$ 的拉回。对任意 $d\in\mathbf F_p[B]_{\le N}$ 唯一写 $d(B)=d_+(V)+Yd_-(V)$，$\deg d_\pm\le g-1$。设
$$
 S(d)=\sum_{x\in\mathscr D}r_x w(x)^p d(x).
$$
$B=0$ 的项为零，$B=1$ 的项完整保留。因此取 R1502 的 $d=d_j$ 就是原 $S_j$，没有替换内点的作用域或 Frobenius。

取 R1565 的 $b^3=B,\ s^3=X,\ \zeta^3=1,\zeta\ne1,\ \beta^3=-16,\beta\in\mathbf F_p$，以及唯一奇母函数
$$
 Y_0'=P^2,\quad Y_0(1/2)=0,\quad Y_0(B)=Y J(V).
$$
在第 $i=0,1,2$ 个实际二同源上置 $b_i=\zeta^i b,\ s_i=\zeta^{-i}s,\ t=b_i+s_i,\ e=b_i-s_i,\ z=t^3$。源、靶 $V$ 坐标及短框满足
$$
 V_s=V_s(z)=\frac{(4-z)(2z+1)^2}{27z},\qquad
 V_t=V_s(16/z)=\frac{(z-4)(z+32)^2}{108z^2},\qquad
 \mu^4=\beta t,\quad \mu^{p+1}=(-16)^g z^g .
$$
记 $Y_t=2B_i^{\rm t}-1$。R1565 的完整式 $\mu^{2p}Y_0(B_i^{\rm t})=(3\beta/2)(-\zeta^i w(B)/b^p+\zeta^{-i} w(X)/s^p)$ 在实际 SS 框中可取 $p$ 次，因 $\mu,b,s\in\mathbf F_{p^2}$。乘 $\zeta^ib$ 对三边求和得
$$
 w(B)^p=-\frac{2}{9\beta}\sum_i b_i\mu_i^2 Y_t V_t^m J(V_t)^p .
 \tag{1}
$$
$\mu^2 Y_t=2 e(z+32)/(3\beta t^2)$。$b=0$ 或 $s=0$ 时上一公式中的原分式按 R1565 仿射正则延拓取值；(1) 本身没有在该处除 $b$ 或 $s$。对 $B\leftrightarrow X$，留数、$V_s$ 及三边集合不变。配边后 $b_i\leftrightarrow s_i,\ e\mapsto-e,\ Y\mapsto-Y$。于是 $b_i e d(B)/t^2$ 与其反射的平均是
$$
 \frac{4-z}{6z}
 \left(d_+(V_s)+\frac{2z+1}{3}d_-(V_s)\right).
$$
这里用 $e^2=(4-z)/(3t),\ Y=e(2z+1)/(3t)$。记括号为 $W_d(z)$，$A_d(z)=(z+32)(4-z)W_d(z)/(6z)$。把 (1) 代进 $S(d)$ 后的外常数为 $-4/(27\beta^2)$。

从 $B$ 改为 $V_s$ 的两支给额外因子 $2$：在非分歧值两个留数相同，在 $B=1/2$ 的唯一点拉回留数为 $2\bar r_0$。三条 $z$ 是 $V_s(z)$ 的全纤维，分歧点须按重数算。事实上各 $z_i=1+3bs(\zeta^i b+\zeta^{-i}s)$，一般点为三个不同的根；整三次纤维可按同一次方程特化。$z=0,\infty$ 仅在 $V_s=\infty$，不在本次有限标记中。源至靶的函子性给实际微分比
$$
 \frac{\bar\alpha_t}{\bar\alpha_s}
 =\frac{\mu^{p+1}}2=\frac{(-16)^g z^g}{2}.
 \tag{2}
$$
具体地 $dB_t/dB=(x_t/x)^2\mu^2/2,\ x=bs,\ x^3=BX,\ \mu^{p-1} x_tP(B_t)=xP(B)$；两式相乘即得 (2) 为有理微分恒等。故有限标记处可按留数取值，即使其中单个短框表达用过 $x$ 分母。源和靶的有限标记正好互相覆盖：可分二同源两侧同步超奇，$V=1$ 是两个物理 CM 端，$V=0$ 是中央 SS；对偶边给反向。由 (2) 交换两侧留数，得
$$
 \begin{split}
 \mathcal T_d(v)&=\operatorname{Tr}_{z/V_t}
            \frac{2 A_d(z)}{(-16)^g z^g},\\
 S(d)&=-\frac{8}{27\beta^2}
 \sum_{\lambda:\,\lambda(1-\lambda)P_o(\lambda)=0}
  \bar r_\lambda\,\lambda^m J(\lambda)^p \mathcal T_d(\lambda).
 \end{split} \tag{3}
$$
这一步是带微分的函数迹。以任何有限标记为靶换局部参数，左侧各源点乘其分歧指数再取留数；等于用函数迹乘靶微分取留数。所有指数 $1,2,3$ 与 $p$ 互素。没有假定每个标记为 $\mathbf F_p$ 有理点，也没有对个别 $J(\lambda)^p$ 撤 Frobenius。

## 二、两个分歧端与无三次根的全系数

在 $v=0$，$z=4$ 简单、$z=-32$ 二重。$A_d$ 在这两个点分别有因子 $4-z$ 与 $z+32$；两处 $W_d$ 都正则。因此 $\mathcal T_d(0)=0$，即使不使用 (3) 的 $\lambda^m$ 因子也成立。除掉元素 $v$ 的恒等式为
$$
 \mathcal U_d(v)=\frac{\mathcal T_d(v)}{v}
  =-\frac{36}{(-16)^g}\operatorname{Tr}_{z/V_t}
         \frac{z^{1-g}W_d(z)}{z+32}\ \in\ \mathbf F_p[v]_{\le g-1}.
 \tag{4}
$$
在 $z=-32$ 被迹的函数容许一阶极，二分歧的两个 Laurent 支迹没有负项；等价地在 $v=0$ 的 $\mathcal T_d$ 可除一次 $v$。其余有限处无极。在 $v=\infty$，$z=0$ 为二阶极，$W_d$ 在 $0$ 至多 $g-1$ 阶极，所以 (4) 的被迹函数至多 $2g-2$ 阶极。$z=\infty$ 是 $v$ 的简单极，$W_d=O(z^{2g-1})$ 给 (4) 此支至多 $g-1$ 阶极。这证明完整次数界。另一个原端 $v=1$ 只有三重 $z=16$，$V_s(16)=-121/4$。故实际剩余的端点读数为
$$
 \mathcal U_d(1)=\mathcal T_d(1)=
  -\frac{36}{(-16)^g16^g}
       \left(d_+(-121/4)+11d_-(-121/4)\right).
 \tag{5}
$$
这项在 (3) 始终乘真实 $\bar r_1J(1)^p$，不能凭端点是 CM 而删去。

给出 (4) 全系数的底域有限递推。对
$$
 F_v(z)=(z-4)(z+32)^2-108vz^2
       =z^3+(60-108v)z^2+768z-4096
$$
记 $p_h=\mathrm{Tr}\,z^h,\ u_h=\mathrm{Tr}[z^h/(z+32)]$。在 $\mathbf F_p(v)$ 中
$$
 u_0=-F_v'(-32)/F_v(-32)=1/16,\qquad
 u_{h+1}=p_h-32u_h\quad(h\in\mathbf Z).
 \tag{6}
$$
首式在不定元上先消 $v$，不把 $v=0$ 的 $0/0$ 直接代入。$p_0=3,\ p_1=108v-60,\ p_{-1}=3/16$，所有 $p_h$ 由该三次方程向双边延拓，末系数 $4096$ 可逆。例如 $u_1=1,\ u_{-1}=1/256$。把
$z^{1-g}W_d=\sum_{h=2-2g}^g c_h(d)z^h$ 逐项代入 (4)，得
$\mathcal U_d=-36\sum_h c_h(d)u_h/(-16)^g$。这是整多项式，未引入 Frobenius 根选择或特征值重数假设。

## 三、把原指定低段直接作为列空间检验

R1502 的全部
$$
 d_j(B)={}_2F_1(j-k-1,k+1;j+1-2k;B),\quad 2\le j\le k-1
$$
都是实际终止多项式，次数 $k+1-j$；下参数在用到的全部槽非零。令 $\mathcal M_{j,h}=[v^h]\mathcal U_{d_j}(v)$，$0\le h<g$。原数据定义
$$
 f=\frac1{(1-B)(P(B)/P(0))^3},\quad
 f_{\rm pad}={}_2F_1(-k,k-1;-2k;B)
 -\tfrac7{48} B\,{}_2F_1(-k,k;1-2k;B),
 \quad E_j=A_1[B^a]X^n d_j(B)[f-f_{\rm pad}]_{\le j}.
$$
R1502.(6–7) 给原 P2/P3 可解的必要等式 $\Lambda S(d_j)=E_j$，同一 $\Lambda\ne0$。特别 $E_2=A_1 u^{\rm pad}_2(-185/8064)\ne0$，其中 $u_2^{\rm pad}$ 是 R1502.(5) 的单位。该原低段的 $E_3/E_2=30914/14985$ 不变。由 (3–4)，真实向量 $E$ 必须满足
$$
 E\in\operatorname{im}_{\mathbf F_p}\mathcal M,\qquad
 E_j=\sum_{h=0}^{g-1}\mathcal M_{j,h}\,
  \left\{-\frac{8\Lambda}{27\beta^2}
   \sum_{\lambda:(1-\lambda)P_o(\lambda)=0}
   \bar r_\lambda\lambda^{m+1+h}J(\lambda)^p\right\}.
 \tag{7}
$$
括号内的整和由 Frobenius 置换全部点而属底域。留下的恰是 $g$ 个非中央标记；$v=1$ 按 (5) 的真实端点取值。$\mathcal M$ 本身只用 $k$、$d_j$ 及 (4–6)，甚至不含 $P$。已知右端 $E$ 只用原低段，不需求原 $\Lambda$、$M$ 的额外参数、SS 根或 $p$ 次插值。由于 $(2g-2)\times g$ 的此矩阵左核维数至少 $g-2$，其中每个向量皆给 $E$ 上一条必要的相容性等式。这里不将该维数当作失配；对某个 $p$ 若 $\operatorname{rank}[\mathcal M|E]>\operatorname{rank}\mathcal M$ 才由 (7) 排除。反向也不能用任意 $g$ 个数代替 (7) 的指定母矩，或以短矩阵相容宣称完整 P3 可解。

**来源。** R1502 的完整标记源、Padé 消元及低段；R1549、R1562 的实际二次域短框；R1565 的三个原二同源逐边式。全文纸证。

**根复核。** root 逐式核对 $\alpha$ 的二次下降、三实际边反射平均、源/靶带分歧留数互换和外因子 $-8/(27\beta^2)$；两个分歧端、$\mathcal U_d$ 的完整有限极与无穷次数、三次 Newton 的正负指数及原 R1502 的 $E_j$ 尺度均已对应原输入。中央零仅在真实母源和迹中使用，$v=1$ 的真实端值始终保留。维数给必要左核，未据此声称 $E$ 不在像中。
