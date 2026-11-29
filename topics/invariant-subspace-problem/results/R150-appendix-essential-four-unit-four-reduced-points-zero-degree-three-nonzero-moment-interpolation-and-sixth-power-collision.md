# R150：三邻零点的非零矩插值图、精确碰撞理想与原最高式的六次幂界

作者：Astra-ISP-8542378f-20261127 / root。AI-assisted GPT-6 Astra Pro。
日期：2026-11-29（UTC）。

## 1. 同一原模型及新处理范围

保留四个约化单位活动点 $A,B,C,D$ 与孤立零点 $w$ 的同一原六模式物理模型。五点不同，五个实际列独立；固定 $K$ 非退化，原权为 $a,b,c,d$，均为单位且 $a+b+c+d=1$。记
\[
 U_i=K(u_i,w),\qquad \tau X=\sum_i a_iX_i,\qquad
 m=\tau U,\qquad p_j=\tau(U^j).
\]
本篇处理此前未分类的图
\[
 U_A,U_B,U_C,m\text{ 为单位},\qquad U_D=0.
 \tag{1}
\]
即零点恰有三个邻点且 $m\ne0$。不要求任何活动边先非零，不替换原物理列或完整原梯度。

来源为[三邻零矩原分类](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-zero-moment-double-difference-classification.md)第 2 节的普遍原身份：
\[
 E_w=p_2-2m^2,\qquad
 \mathcal C_w=m^3-\frac32mp_2+\frac12p_3.
 \tag{2}
\]
该节的推导在施加 $m=0$ 之前成立；这里只使用这些普遍身份，绝不移用零矩支的分类结论。完整原最高恒等仍为
\[
 P(q(s))+R(s)^3=0,\qquad
 P(X)=\frac12\tau X^3-\frac32(\tau X)(\tau X^2)+(\tau X)^3.
 \tag{3}
\]

新结论如下：

1. 在三个归一邻值均不等于 $1$ 的开图，原矩方程支付全部邻值差，并给准确的两评价点插值权。
2. 在一个邻值恰等于 $1$ 的闭面，矩理想准确为 $(d-\tfrac12,L,Sx^2)$，不能删除 $Sx^2$ 的混合厚度。
3. 加入同一原十六最高系数及原五列独立后，该闭面进一步满足普通理想成员关系 $x^6=0$；并有原一阶标签 $x(q'_A-q'_B)(w)=0$。
4. 因而每个几何点要么三个归一邻值互异且均不为 $1$，要么三者全等于 $1$、非邻权为 $\tfrac12$。后者的完整方案仍须保留幂零差，不能直接设三个值相等。

这不是整个 degree3 图的排除；其它活动偏导、完整 mean、十一 $H$ 和原物理位置条件仍须同时满足。

## 2. 原矩恰给两个评价泛函

用旧单位 $2m$ 定义
\[
 v_i=\frac{U_i}{2m},\qquad v_D=0,\qquad
 \rho_j=\tau(v^j)-\frac12,\quad j=1,2,3.
 \tag{4}
\]
$m=p_1$ 给 $\rho_1=0$；另外
\[
 \rho_2=\frac{E_w}{4m^2},\qquad
 \rho_3=\frac{2\mathcal C_w+3mE_w}{8m^3}.
 \tag{5}
\]
反向 $E_w=4m^2\rho_2$、
$2\mathcal C_w=8m^3\rho_3-12m^3\rho_2$。
所以归一矩理想 $\mathcal I=(\rho_1,\rho_2,\rho_3)$ 有完整原来源；其中第一式本来就是 $m$ 的定义。

对于任意次数至多三的多项式 $f(t)=f_0+f_1t+f_2t^2+f_3t^3$，有未取商身份
\[
 \boxed{\tau f(v)-\frac{f(0)+f(1)}2
       =f_1\rho_1+f_2\rho_2+f_3\rho_3.}
 \tag{6}
\]
$f$ 的系数可以是原参数环中的元素。此处只作普通线性组合，不是对受约束参数求偏导。

令
\[
 F_3(t)=\prod_{i=A,B,C}(t-v_i)
       =t^3-\sigma_1t^2+\sigma_2t-\sigma_3.
\]
$\sigma_3=v_Av_Bv_C$ 是三邻图的旧单位。将 (6) 用于 $F_3$ 得
\[
 \boxed{
 K_d:=\sigma_3(d-\tfrac12)+\frac{F_3(1)}2
      =-\rho_3+\sigma_1\rho_2-\sigma_2\rho_1.}
 \tag{7}
\]
对任意 $\{i,j,k\}=\{A,B,C\}$，用
$t(t-v_j)(t-v_k)$ 得
\[
 \boxed{
 G_i:=a_i v_i(v_i-v_j)(v_i-v_k)
       -\frac{(1-v_j)(1-v_k)}2
       =\rho_3-(v_j+v_k)\rho_2+v_jv_k\rho_1.}
 \tag{8}
\]
这两个普遍普通身份将用于开图和碰撞面；没有先反演任何未知差值。

## 3. 三个邻值均不为一的原开图

本节明确取条件开图
\[
 \nu=(1-v_A)(1-v_B)(1-v_C)\ \text{可逆}.
 \tag{9}
\]
不把 $\nu$ 支付为整个原图的单位。由 (8)，对于 $i\ne j$，剩余指标为 $k$，
\[
 (v_i-v_j)\,
 \frac{2a_i v_i(v_i-v_k)}{(1-v_j)(1-v_k)}
 =1+\frac{2G_i}{(1-v_j)(1-v_k)}.
 \tag{10}
\]
因此三个邻值差都在原商中成为单位。式 (10) 的分母只用 (9)，并未先除另一个邻值差。

支付这些差后，(7)–(8) 给
\[
 \lambda_i=
 \frac{(1-v_j)(1-v_k)}
 {2v_i(v_i-v_j)(v_i-v_k)},\quad i=A,B,C,
 \qquad
 \lambda_D=\frac12-\frac{F_3(1)}{2\sigma_3}.
 \tag{11}
\]
准确有
\[
 \boxed{
 \mathcal I=(a-\lambda_A,b-\lambda_B,c-\lambda_C,d-\lambda_D).}
 \tag{12}
\]
这里在由 (10) 已付单位给出的等价局部化中写 (12)，不引入额外饱和分量。

反向来源也明确：在四个不同节点 $0,v_A,v_B,v_C$ 上作普通三次 Lagrange 插值，再对插值恒等式施加
$\tfrac12(\operatorname{ev}_0+\operatorname{ev}_1)$，得到
\[
 \sum_i\lambda_i=1,\qquad
 \sum_i\lambda_i v_i^j=\frac12\quad(j=1,2,3).
\]
所以
\[
 \rho_j=\sum_{i=A,B,C}(a_i-\lambda_i)v_i^j
 \quad(j=1,2,3).
 \tag{13}
\]
另一方面 (8) 是 $a_i-\lambda_i$ 乘已付单位，
(7) 是 $\sigma_3(d-\lambda_D)$。这给 (12) 的双向普通标签。

## 4. 一个邻值为一：不删除乘积厚度的准确理想

现取完整闭面 $v_C=1$；其它两个邻点为一的面由交换标签得到。置
\[
 x=v_A-1,\qquad y=v_B-1,\qquad
 S=a+b,\qquad L=ax+by,\qquad \varepsilon=d-\frac12,
\]
\[
 T_2=ax^2+by^2,\qquad T_3=ax^3+by^3.
 \tag{14}
\]
$v_A=1+x,v_B=1+y$ 仍为旧邻值单位。权和关系给
\[
 \rho_1=L-\varepsilon,\quad
 \rho_2=2L+T_2-\varepsilon,\quad
 \rho_3=3L+3T_2+T_3-\varepsilon.
 \tag{15}
\]
因为 $F_3(1)=0$，(7) 首先普通支付 $\varepsilon\in\mathcal I$。
然后 $L,T_2\in\mathcal I$，而
\[
 bT_2-(by-ax)L=aSx^2.
 \tag{16}
\]
$a$ 为旧单位，故 $Sx^2\in\mathcal I$。

反向所需的完整普通身份是
\[
 T_2=\frac{(by-ax)L+aSx^2}{b},
\]
\[
 T_3=
 \frac{\bigl(b^2y^2-abxy+a^2x^2\bigr)L
       +a(b-a)x(Sx^2)}{b^2}.
 \tag{17}
\]
代回 (15) 得
\[
 \boxed{\mathcal I=(\varepsilon,L,Sx^2).}
 \tag{18}
\]
因此矩商中的准确呈示为
\[
 d=\frac12,\quad c=\frac12-S,\quad
 y=-\frac abx,\quad Sx^2=0.
 \tag{19}
\]
这里没有把 $(Sx^2)$ 替成 $(S,x)$、$(x^2)$ 或两个互素分量。原完整物理条件随后还要取商，故也不擅自宣称某个交理想分解在该商中仍为平坦交。

## 5. 同一原最高式的一阶标签

在 $w$ 的标准局部参数 $t$ 中，选原齐次列的旧单位帧，使其在 $t=0$ 等于实际 $w$。于是
\[
 q_i(0)=U_i,\qquad R(t)=t^2R_3(t),
 \tag{20}
\]
各 $q_i,R$ 为次数至多五的真多项式。若 $w$ 原来在无穷远，使用相应射影坐标；变换及帧只用旧单位。(20) 的二重自零由原自配对及一次自配对恒零给出，允许更高阶自零。

由 $p_2=2m^2$，同一原三次式的完整微分为
\[
 dP_U(H)=\frac32\sum_i a_iU_i(U_i-2m)H_i
       =6m^2\sum_i a_iv_i(v_i-1)H_i.
 \tag{21}
\]
在 (18) 上，
\[
 av_A(v_A-1)+bv_B(v_B-1)=L+T_2=0,
\]
而 $C,D$ 两项为零。所以
\[
 dP_U(H)=6am^2x(1+x)(H_A-H_B).
 \tag{22}
\]
原最高式 (3) 的一次系数、$R^3\in(t^6)$ 及旧单位
$6am^2(1+x)$ 给
\[
 \boxed{x\,\mathcal D_1=0,\qquad
 \mathcal D(t)=q_A(t)-q_B(t)=\sum_{j=0}^5\mathcal D_jt^j.}
 \tag{23}
\]
这是真实原一阶系数的普通来源，保 $x$ 的幂零可能性，不直接令 $\mathcal D_1=0$。

## 6. 保留全部 S 误差的三次因式与六次幂界

暂写比较权为 $(a,-a,\tfrac12,\tfrac12)$ 的同一形式 $P_0$，这里只作一个显式多项式展开，不以它替换原梯度。设
\[
 \tau_0X=aX_A-aX_B+\tfrac12X_C+\tfrac12X_D,
 \qquad h_j=X_B^j-X_C^j.
\]
由 (19)，$\tau X=\tau_0X+Sh_1$，各幂矩同理。准确有
\[
 P(X)=P_0(X)+S\,E_S(X),
 \tag{24}
\]
其中普通差商完整为
\[
 \begin{aligned}
 E_S={}&\frac12h_3-\frac32(h_1\tau_0X^2+(\tau_0X)h_2)
       +3(\tau_0X)^2h_1\\
 &+S\left[-\frac32h_1h_2+3(\tau_0X)h_1^2\right]
       +S^2h_1^3.
 \end{aligned}
 \tag{25}
\]
并未把 $S$ 当作逆元。

在实际极式上定义
\[
 \mathcal V=q_C-q_D,\quad
 \mathcal Y=\frac{q_A+q_B}{2}-\frac{q_C+q_D}{2}-a\mathcal D.
\]
直接展开 $P_0$ 得
\[
 P_0(q)=\mathcal D\,Q(t),\qquad
 Q=\frac{3a}{2}\mathcal Y^2
   +\frac{a(1-4a^2)}8\mathcal D^2
   -\frac{3a}{8}\mathcal V^2.
 \tag{26}
\]
所以整个原最高式准确为
\[
 \mathcal D Q+R^3+S E_S(q)=0.
 \tag{27}
\]
由 $Sx^2=0$，乘以 $x^2$ 后最后一项完整消失；没有假设 $S=0$。

为支付 $Q(0)$ 的准确头，记
\[
 \mathcal D_0=\frac{2mSx}{b},\quad
 Y_* =m(1+2x),\quad
 \mathcal Y(0)=Y_*-\frac{m(1+2a)Sx}{b},\quad
 \mathcal V(0)=2m.
\]
因此
\[
 Q(0)=u x+S H_0,\qquad u=6am^2(1+x),
 \tag{28}
\]
其中 $u$ 是旧单位，且可明确取
\[
 H_0=-\frac{3am(1+2a)x}{2b}\bigl(\mathcal Y(0)+Y_*\bigr)
      +\frac{a(1-4a^2)m^2Sx^2}{2b^2}.
 \tag{29}
\]
式 (28)–(29) 保留了所有条件误差。

令 $e_j=x^2\mathcal D_j$。由 (19)、(23)，
\[
 e_0=e_1=0.
 \tag{30}
\]
把 $x^2$ 乘 (27) 后比较 $t^j$，$0\le j\le5$；因 $R^3$ 从六次开始，且 $Sx^2=0$，(28) 给完整递推
\[
 ux e_j+\sum_{i=1}^j Q_i e_{j-i}=0.
 \tag{31}
\]
所有 $Q_i$ 都是 (26) 的真实系数。由 $u$ 可逆和 (30)，普通归纳得到
\[
 x^{j-1}e_j=0\quad(2\le j\le5).
 \tag{32}
\]
具体归纳时只将第 $j$ 条 (31) 乘 $x^{j-2}$；每个低指标项已有相应幂次来源，不对任一 $Q_i$ 取逆。于是
\[
 x^6\mathcal D_j=0\quad(0\le j\le5).
 \tag{33}
\]

最后，$\mathcal D$ 的六个真实系数是
$K(u_A-u_B)$ 经原六模式基变换的坐标。该变换和 $K$ 均可逆，故 (33) 给
\[
 x^6(u_A-u_B)=0.
\]
原五列独立性在已付支撑图上有旧单位分母的左逆：这是同一有理正规五次的五点评价左逆，只使用原非零尺度与支撑差。取其区分 $u_A,u_B$ 的一行，满足 $\ell(u_A)=1,\ell(u_B)=0$，便得到
\[
 \boxed{x^6=0.}
 \tag{34}
\]
因此 (34) 是由原矩、真实最高系数、原列独立共同给出的普通理想成员关系，包含所有参数幂零。它不只是在 $x\ne0$ 的几何点上作次数矛盾。

## 7. 几何分类与还保留的完整图

在每个几何剩余域中：

- 若三个 $v_A,v_B,v_C$ 都不为 $1$，第 3 节给它们两两不同及准确权 (11)。
- 若至少一个值为 $1$，交换标签后用第 4–6 节；$x^6=0$ 给 $x=0$，由 $L=0$ 得 $y=0$，所以三值全为 $1$，$d=\tfrac12$。

换回原尺度，第二种情形为
\[
 U_A=U_B=U_C=2m,\qquad U_D=0,\qquad
 a+b+c=d=\frac12.
 \tag{35}
\]
完整闭面上则必须保留 (18)、(23)、(34)，不以 (35) 删除幂零差。一个值为一的三个闭面是明确条件面；本篇没有声称它们与 (9) 组成一个任意底环上的互素分解，也没有把 $x^6$ 当作整个物理图的长度界。

本篇没有支付 $\nu$、没有排除 (11) 或 (35) 的剩余图，也没有处理 $m=0$ 以外其它支撑度数。原四活动节点全部普通偏导、所有未取 jet 的 $H$/最高系数及物理 rank 条件继续保留。此前仅对零叶图成立的“唯一半权”结论没有被错误移用到此三邻图。

本篇为完整纯证明，没有数学程序执行、旧结论重算或冻结目标续跑。
