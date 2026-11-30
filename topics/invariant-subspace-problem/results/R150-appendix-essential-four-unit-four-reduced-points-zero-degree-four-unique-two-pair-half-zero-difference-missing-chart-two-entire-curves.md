# R150：唯一 2+2 同块零差的重叠图范围、缺图闭面与两个完整一参数原模型

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30 UTC。  
性质：纯证明；没有数学程序、导入、试算、因式分解或新的执行。本篇不重做已经返回的 C26 常数域目标。

## 1. 已成范围与本篇新增内容

当前只处理 essential-four、rank $H=4$、四个约化活动点和一个孤立零点的唯一 $2+2$ 半权图。所有权、尺度及完整原梯度沿既刊论文，不移入 rank $H=5$ 或 unit211 的结论。

引用：

- [完整原倒数 conic 的两图与 Möbius 过渡](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-original-conic-two-chart-rational-model.md)；
- [真实块交换与同标签两图的准确区别](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-two-charts-original-block-conjugacy-and-fixed-chart-cover.md)；
- ξ0 七原值模型（3905，完整正文 blob 240e8ef95fda89eaa9a1f0c257c7a9c074febfd8）及三值 x 后继（完整正文 blob 1ad47234ffd9a02eef761a6ea1ccf1da0517f5e6）；
- 已完成的全部 C26 常数域 FIRST：run46350226351 / job141621808974。这里只使用该次已经返回的命名范围，不重建其覆盖、因式或域运算。

记
$$
\Xi=u_A-u_B,\qquad Y_0=u_C-u_D.
$$
该次实际证明关闭的是
$$
\{v_+\ne0,\ \Xi=0\},
\qquad
\{v_-\ne0,\ Y_0=0\},
\tag{1}
$$
第二个范围由真实块交换运输。它没有把 $v_+\ne0$ 与 $v_-\ne0$ 当成互不相交分量，也没有直接支付全局 $\Xi$ 或 $Y_0$。

本篇证明：剩余的整个 $\Xi=0$ 只需处理
$$
t=2/D,\qquad
\rho=D/2\ \ \text{或}\ \ \rho=4/D^2-D/2.
\tag{2}
$$
这两条曲线是准确互素 CRT 分解，保所有原参数厚度。真实块交换同时把(2)的结论运输到 $Y_0=0$ 的缺图。每条曲线只需原有的七个 ξ0 同点值；没有新两参数泛域目标，没有选权根或物理支撑根。

本篇只给完整模型与普通运输，没有预报(2)的七原值联合 gcd 或空性。

## 2. 原 conic、图覆盖与局部化的有限幂来源

沿用
$$
Q_\rho=D\rho^2-2t\rho+1+\frac{D^2(t^2-D)}4,\qquad
F_c=D^3-4.
\tag{3}
$$
$D,F_c,t,\rho,\eta=t^2-D,L=t^2-1$ 均为既刊原单位。定义
$$
v_\varepsilon=t-\frac{2\varepsilon}{D},\qquad
w_\varepsilon=\rho-\frac{\varepsilon D}{2}.
$$
普通式
$$
v_--v_+=4/D
\tag{4}
$$
给整图开覆盖。

设 $R$ 是这些准确旧单位局部化后的原坐标环，$I$ 为完整原理想。令 $I_\Xi=I+(\Xi)$。已成(1)的第一个普通返回意味着
$$
1\in (I_\Xi)_{v_+}.
$$
局部化的定义给一个有限整数 $r\ge1$，使
$$
v_+^r\in I_\Xi.
\tag{5}
$$
这里不声称 $v_+=0$，更不把一个未返回的幂指数当成实际日志数据。

若后继在整个准确面 $v_+=0$ 给
$$
1\in I_\Xi+(v_+),
\tag{6}
$$
写 $1=A+Bv_+$，其中 $A\in I_\Xi$，则普通有限身份
$$
1=A\sum_{j=0}^{r-1}(Bv_+)^j+(Bv_+)^r
\tag{7}
$$
结合(5)给 $1\in I_\Xi$。因此只关闭准确面(6)已足够，全部 $v_+^r$ 厚度由(7)保留。

对 $Y_0$ 使用真实块交换：
$t\mapsto-t,\rho\mapsto-\rho,g\mapsto-g,M\mapsto-M$，两权块和全部原行一起交换。它把 $v_+$ 变成 $-v_-$、$\Xi$ 变成同尺度的 $Y_0$，并运输全部原节点与分母。因此不需要再计算一个相同数学目标。

## 3. 缺图的准确两条曲线，不选择 conic 的一个根

设
$$
t_0=2/D,\qquad
\rho_1=D/2,\qquad \rho_2=4/D^2-D/2,\qquad
\delta_i=\rho-\rho_i.
$$
直接乘回：
$$
Q_\rho(D,t_0,\rho)=D\delta_1\delta_2.
\tag{8}
$$
未先施 $t=t_0$ 时，完整普通误差是
$$
\boxed{
Q_\rho-D\delta_1\delta_2
=(t-t_0)\left[-2\rho+\frac{D^2(t+t_0)}4\right].
}
\tag{9}
$$
两个根之差为
$$
\rho_1-\rho_2=F_c/D^2\in R^\times.
\tag{10}
$$
故 $\delta_1,\delta_2$ 生成单位理想。于是
$$
R/(t-t_0,Q_\rho)
\simeq R/(t-t_0,\delta_1)\ \times\
R/(t-t_0,\delta_2).
\tag{11}
$$
这是原环上的精确 CRT，不是对几何点取根。特别，系数环的 nilpotents、权的二次代数及所有实际节点尺度都完整保留。

可用(10)写出显式幂等元
$$
e_1=\frac{\rho-\rho_2}{\rho_1-\rho_2},\qquad
e_2=\frac{\rho_1-\rho}{\rho_1-\rho_2}.
\tag{12}
$$
$e_1+e_2=1$，
$e_i^2-e_i$ 与 $e_1e_2$ 都是 $\delta_1\delta_2$ 的旧单位倍。因此若两个分量各自普通返回单位，(12)、(9)直接合成(6)。

在负图 $v_-=4/D$ 中，
$$
s_-=\frac{D(\rho+D/2)}4,
$$
(11)对应
$$
s_-=D^2/4,\qquad s_-=1/D.
\tag{13}
$$
等价地，在正图的 $Y_0=0$ 缺面 $v_-=0$，同样得到
$s=D^2/4$ 或 $s=1/D$。这解释了为什么不能把此前未关闭的两个“图/零差组合”当成新的互不相交两参数分支。

## 4. 两曲线上的完整权与 Gram 恢复

每个分量保
$$
t=2/D,\quad \rho=\rho_i,\quad
\eta=4/D^2-D,\quad L=4/D^2-1.
\tag{14}
$$
从既刊一般原 mean 恢复：
$$
d_{\rm gap}=\frac{4D^2}{L\rho},\qquad
r=\frac{16t}{L\rho}-\frac{8(3t^2+\eta)}L,
$$
$$
H=\frac{t^2+\eta}{2L\rho}
-\frac{t(t^2+3\eta)}{2L},
\qquad
X=\frac{r+32-d_{\rm gap}}2,\quad
Y=\frac{r+32+d_{\rm gap}}2.
\tag{15}
$$
两个二次权根完整保在
$$
\mathcal B_i=
R_i[h,k]/\left(h^2-\frac14+\frac4X,\
k^2-\frac14+\frac4Y\right).
\tag{16}
$$
这是真自由四元环境，随后施完整原值；没有选择一个嵌入。
$a=1/4-h/2,b=1/4+h/2,c=1/4-k/2,d=1/4+k/2$，
$A=ab=1/X,B=cd=1/Y$。
原 $h,k,H,X,Y,d_{\rm gap}$ 均旧单位，且
$$
z_G=H/(hk)
$$
是同一个真实边坐标。

为说明不存在隐藏的参数首项选择，(15)还可直接写成：

第一条曲线，设 $K_1=D^3-2D^2+4$，
$$
X=\frac{16(D^2-2)}{D^2-4},\quad
Y=-\frac{8K_1}{D^2-4},\quad
H=-\frac{2F_c}{D(D^2-4)}.
\tag{17}
$$
第二条曲线，设 $K_2=D^3-8,G_2=D^3+4D-8$，
$$
X=-\frac{8D^2}{D+2},\quad
Y=\frac{16D^2G_2}{(D^2-4)K_2},\quad
H=-\frac{4F_c}{D(D^2-4)}.
\tag{18}
$$
式(17)–(18)只是(15)的有理恒等式。任何出现的因子都只按其原实际像付款：$D^2-4$ 来自 $L$，第二分量的 $K_2$ 来自 $\rho$，$K_1,G_2$ 等只在相应原 $X/Y$ 单位像下使用。未知纯 D 因子或范数绝不另行反演。

完整 G 仍用一般恢复，而不是另设自由 Gram。记
$$
\ell=\frac{t^2+\eta}{D},\quad j=\frac{2t}{D},
$$
$$
\begin{aligned}
\mathcal P&=\frac{4[t(t+2)+\eta]}{t+1}
+\frac{\ell(r-d_{\rm gap})}{2}+8(1-j)H,\\
\mathcal Q&=-4\ell hX-8(1-j)kz_G,\\
\mathcal R&=4\ell kY-8(1+j)hz_G,\qquad
\mathcal S=16z_G.
\end{aligned}
\tag{19}
$$
取 $e_A=(b,-a)$、$e_B=(d,-c)$，则
$$
G_{AB}=(t+1)X,\quad G_{CD}=(t-1)Y,\quad
G_{ij}=\mathcal P+\mathcal Q(e_A)_i+
\mathcal R(e_B)_j+\mathcal S(e_A)_i(e_B)_j.
\tag{20}
$$
所有对角线为零。式(19)只倒旧 $t+1$，其来源是 $L=(t-1)(t+1)$ 单位，不增加新开图。

## 5. 同一点的全部原十五式与 ξ0 两个准确附加标签

令 $\tau Z=\sum a_iZ_i,\ \mathcal D=G\operatorname{diag}(a_i)$，
$\boldsymbol d=\mathcal D1,\ f=\tau\boldsymbol d/2$。完整真型为
$$
P(Z)=\frac12\tau Z^3-\frac32\tau Z\,\tau Z^2+(\tau Z)^3,
$$
$$
N(Z)=\frac12\tau[(\boldsymbol d-f)Z^2]
-\tau Z\,\tau(\boldsymbol dZ)+f(\tau Z)^2+
\frac14\tau(Z\mathcal DZ).
\tag{21}
$$
取 $p_i=P(G_{i\bullet}),n_i=N(G_{i\bullet})$。全部原标签是
$$
\begin{gathered}
E_A,E_B,E_C,E_D,\quad
C_i=p_i+u_i^3,\quad H_i=n_i+Mu_i^2,\\
E_w=\tau u^2-2M^2,\quad
P_w=\tau u^3/2-3M\tau u^2/2+M^3,\quad
N_w=N(u).
\end{gathered}
\tag{22}
$$
另保 $\Xi=u_A-u_B$ 和原定义 $J_0=\tau u-M$。
$M$ 是原零点尺度，不是可挑的新根；完整源中保 $M$ 和全部 $u_i$。

(15)–(20)使四 mean 满足原普通恢复。其它十一式没有删去。特别不能以七个必要值代替完整物理曲线的十一 H 系数；七值均由原十五式推出，而这次只用其必要方向作排除输入。

记 $T_N=\tau n_i$。普通原来源
$$
T_N+2M^3=\tau H-ME_w
\tag{23}
$$
支付 $T_N$。它的实际 D 分子只是原单位像，不能把未知分母因子隐藏到泛域。

## 6. 沿两曲线使用同一个已刊 ξ0 七原模型

本节不改变此前七值的数学定义。令
$$
q=k^2,\quad B=cd,\quad J=1+2B,
$$
$$
n_0=(n_A+n_B)/2,\quad p_0=(p_A+p_B)/2,\quad
n_{1A}=(n_A-n_B)/(2h),\quad p_{1A}=(p_A-p_B)/(2h),
$$
$$
n_{1B}=(n_C-n_D)/(2k),\quad p_{1B}=(p_C-p_D)/(2k).
$$
$\Xi=0$ 下置
$y=(u_C-u_D)/M$、$\mu=\tau(q_{\rm block}u)/(2M)$。
全局已刊 $A\xi^2-By^2$ 单位先付本面 y。
原 $P_w$ 的准确式为
$$
P_w=-2BM^3y^2(3\mu-ky).
\tag{24}
$$
因此先用旧单位恢复 $3\mu-ky$，没有倒一个未知节点头。
令 $Q_0=\mu^2+By^2/2-1/4$，则
$$
Jy^2-9=36Q_0-4(3\mu-ky)(3\mu+ky).
\tag{25}
$$
故 J 是这个准确条件图中的原单位，包含全部厚度；不是无条件权单位。

记
$$
Z=Jn_0-(1-7B)T_N,\quad
\Omega=\frac{3Z}{2JT_N},\quad
x=\frac12+\frac{\Omega}{3},
$$
$$
v_A=v_B=x,\quad
v_C=\frac{2x+1+\Omega/k}{4},\quad
v_D=\frac{2x+1-\Omega/k}{4}.
\tag{26}
$$
(26)来自同一个原 H 平均及(23)，最终 $u_i=2Mv_i$；没有挑一个 C/D 根。

七个固定值为
$$
\begin{aligned}
F_1&=n_{1A},&F_2&=p_{1A},\\
F_3&=J^2p_0-J(2-5B)n_0+81B^2T_N,\\
F_4&=8q\,n_{1B}-6n_0+3T_N,\\
F_5&=4J^2q\,p_{1B}-9(1-B)Z-18JqT_N,\\
F_6&=kb_N+q/3+\Omega Q_B,\\
F_7&=Z^2-4JqT_N^2,
\end{aligned}
\tag{27}
$$
其中完整原 N 矩阵给
$$
b_N=\frac{B}{8}\left[2(t-1)kY+\mathcal R/2\right],\qquad
Q_B=\frac{B(\mathcal P-8)}{16}+\frac43kb_N+\frac{(3-t)q}{9}.
\tag{28}
$$
这正是原 ξ0 模型，不能改成 y0 时的不同符号。所需完整 Nzero 身份为
$$
N(v)=\Omega F_6/q,\qquad
F_6=\frac{J\Omega}{9}N(v)
-\frac{F_6F_7}{4JqT_N^2}.
\tag{29}
$$
后式不倒 $\Omega$ 或 $F_6$；它保完整 $F_7$ 误差。

既刊三值稿的每一条普通差商在(14)的两个分量上保持：先 $\Xi$，再 $J_0$，再(24)，再同一个 H 平均。对任意幂用
$$
U^n-V^n=(U-V)\sum_{j=0}^{n-1}U^{n-1-j}V^j
$$
运输；N 使用真正二次极化。这些是十七原标签的有限 DAG，权根仍在(16)的全四元环境。不能因为落到一变量就丢掉这些来源。

## 7. 原分母、分量单位与普通未取商回升

每条曲线中的(27)属于 $\mathbb Q(D)$。先把全部七值写成实际约分形式
$$
F_{ij}=N_{ij}(D)/d_{ij}(D),
\tag{30}
$$
并逐个保 $d_{ij}F_{ij}=N_{ij}$。分母只许从完整实际旧单位及条件 J 的普通来源支付。

必须区分“在分量中为单位”和“在整个原环中为单位”。例如 $n(D)$ 是某个旧原单位 a 的分量像分子，不能据此把 $n(D)$ 直接宣布为全原单位。准确做法如下。

把原有理式 a 与分量代入 $a_i=n_i/d_i$ 作差。清实际原分母后，
$$
d_i a-n_i=(t-t_0)A_i+(\rho-\rho_i)B_i
\tag{31}
$$
在只倒旧原单位的环中成立。系数由有限差商产生；若 a 的表示还带实际原分母，则先正乘这些分母。$d_i$ 已由前序单位付款，故(31)给 $n_i$ 在这个分量的普通逆，而非新的全局局部化。

所有七值和最终乘子同样按有限差商升回：
$$
F(D,t,\rho)-F(D,t_0,\rho_i)
=(t-t_0)U+(\rho-\rho_i)V
\tag{32}
$$
在清实际分母后是普通恒等式。没有反演未知纯 D 范数。

因此若一次后继在整个 $\mathbb Q[D]$ 上得到
$$
W_i(D)^e=\sum_{j=1}^7 A_{ij}(D)N_{ij}(D),
\tag{33}
$$
其中 $W_i$ 仅由真实旧单位像组成，则(30)–(32)及各实际单位 witness 给
$$
1\in I+(\Xi,t-t_0,\rho-\rho_i).
\tag{34}
$$
这里(34)的普通单位运输可以完整保为有限 DAG，不要求展开可再生的巨大系数。不得仅把一个任取的模代表称为全局旧单位。

若某个旧单位像在整个分量上恒零，(31)已经给整个分量的直接普通单位矛盾；这必须明确以原单位标签返回，不能只按名称删除该分量。

## 8. 严格新增的后继目标及当前边界

若需要一次新计算，固定输入应是：

1. 按次序 $\rho_1,\rho_2$ 的两个完整一参数原分量；
2. 每个分量先形成全部四 mean、完整 P/N 节点、七值(27)、全部实际分母和十七原标签；
3. 在 $\mathbb Q[D]$ 上固定 $F_1,\ldots,F_7$ 顺序，保全部 D 根与重数；
4. 仅向字面旧单位像的正幂取目标，实际普通回(30)，再按(31)–(32)回原；
5. 若两分量都返(34)，先用精确 CRT(11)合成(6)，再以(7)接已成 C26 开图返回；最后真实块交换处理 $Y_0$。

这不是重做 C26、旧 3897 或另一个一般两参数目标。不存在 QQ(D) 泛域之外遗漏的纯 D 首项面：D 本身就是完整多项式变量，所有未付因子都应保留为真实余条件。若某个 gcd 尚有未付因子，或某阶段未返回，不能据(11)预称全局零差已排。

当前纯结论止于(2)、完整同点模型(14)–(29)及普通回升(31)–(34)。没有声明新分量已空，没有执行任何程序。
