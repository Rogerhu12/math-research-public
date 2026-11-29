# R150：两对等权真实 K4 的完整节点表与七个纯两参数原条件

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29（UTC）。

**当前范围更新（2026-11-29）：** [R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-entire-two-equal-pairs-original-weighted-node-unit-exclusion.md](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-entire-two-equal-pairs-original-weighted-node-unit-exclusion.md) 已用完整原加权节点普通单位恒等式排空整个两等对真实原图。本篇保留准确子系统的定义、运输和条件结构；下文关于七式未作计算或子系统仍待判断的文字仅描述其自身，不再构成对完整原图的待算请求。没有启动该七式的数学执行。

**状态：完整纯代数模型；没有数学程序执行。** 本篇继续四邻非零矩、两对等权 $(a,a,b,b)$ 的原 unit $1^4$ 剩余 $K_4$ 图。四条完整 mean 的真实四元环境中，给出全部八个 $P_i,N_i$ 的显式表，并把同一个 $m$ 的全部节点与零点矩压缩到七个纯 $(d,\chi)$ 条件及一个原尺度首一三次。全部根、原单位像与普通标签保留；不宣称这七个新条件已互素、有限或已排空。

这与已登记的两半权 $(a,-a,1/2,1/2)$ 首次计算不同；本篇没有计算或重生成该源的目标，也没有执行新的投影、gcd、因式分解或秩测试。

## 1. 已付原范围与归一化

引用[完整四均值](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-two-equal-pairs-full-means-and-four-cycle-intersection-exclusion.md)、[整个 $R=0$ 分量排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-two-equal-pairs-entire-R-zero-four-cycle-exclusion.md)、[两个平方头整面排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-two-equal-pairs-alpha-beta-entire-exclusion-and-quadratic-coordinates.md)及[全部缺边整面排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-two-equal-pairs-entire-missing-edge-exclusion-and-K4-units.md)。

原权和原尺度为
$$
a+b=\frac12,\quad d=a-b,\quad
a=\frac{1+2d}{4},\quad b=\frac{1-2d}{4},\quad
X=Y=R/2.
\tag{1}
$$
$a,b,d,R,m,U_i$、全部六个活动边、$\alpha,\beta,H,L,T,Z$ 是当前原商单位；这些付款只在当前真实条件图使用。令
$$
\chi=\frac{G_{AB}}R=\frac{G_{CD}}R,\qquad
l=L/R,\quad t=T/R,\quad z=Z/R.
\tag{2}
$$
这里 $\chi$ 不是原物理点参数。完整 mean 给
$$
\frac SR=\frac\chi2-\frac14,\quad
\frac\alpha R=\frac{\chi+d}{2},\quad
\frac\beta R=\frac{\chi-d}{2},\quad
\frac HR=\frac{\chi-2d^2}{2},
$$
$$
\boxed{
l^2=q_+(d,\chi),\quad t^2=q_-(d,\chi),\quad
z=\frac{8d^2lt}{\chi-2d^2},
}
\tag{3}
$$
其中
$$
q_+(d,\chi)=\frac{(\chi-d)(\chi-2d^2)}{16d^2},
\qquad q_-(d,\chi)=q_+(-d,\chi).
\tag{4}
$$
所以
$$
d(1-4d^2)\chi(\chi^2-d^2)(\chi-2d^2)
\tag{5}
$$
为已有原单位的准确像，两个 $q_\pm$ 也为单位。没有反演其它未知的 $\chi,d$ 多项式。

反向以 (1)–(4) 恢复 $S,L,T,Z$ 与全部 (2) 的六边，逐项满足四条原 mean。例如
$$
tz-\frac{\chi+d}{2}l
=\frac{8d^2l}{\chi-2d^2}(t^2-q_-),
$$
$$
lz-\frac{\chi-d}{2}t
=\frac{8d^2t}{\chi-2d^2}(l^2-q_+).
\tag{6}
$$
其余平方及平均式同为这两首一余式的普通组合。先加 (3) 的环境以 $1,l,t,lt$ 为真自由基；全部四个平方根组合均保留，不选某一嵌入。

## 2. 原 N/P 的完整中心坐标

将真实活动 Gram 除以原单位 $R$。其
$$
\widehat F=F/R=\chi/4-ab,
$$
$$
\widehat d_A=\chi/2-b/2+2bl,\quad
\widehat d_B=\chi/2-b/2-2bl,
$$
$$
\widehat d_C=\chi/2-a/2+2at,\quad
\widehat d_D=\chi/2-a/2-2at.
\tag{7}
$$
对任意四向量 $V$ 置
$$
u=(V_A+V_B)/2,\quad p=(V_A-V_B)/2,\quad
v=(V_C+V_D)/2,\quad q=(V_C-V_D)/2,
$$
$$
\ell=u-v,\qquad \mu=\tau V=2au+2bv.
$$
仍从完整原式
$$
N(V)=\frac12\tau((\mathbf d-F1)V^2)
-(\tau V)\tau(\mathbf dV)+F(\tau V)^2
+\frac14\tau(V\mathsf DV)
\tag{8}
$$
定义规范 $\widehat N=N/R$。直接展开得
$$
\boxed{
\begin{aligned}
\frac{\widehat N(V)}{ab}={}&
\mu(d\ell+2lp+2tq)
+\left(\frac\chi2-2d^2\right)\ell^2
+\left(\frac\chi2-b\right)p^2
+\left(\frac\chi2-a\right)q^2\\
&+4(2b-a)l\ell p+4(b-2a)t\ell q+2zpq.
\end{aligned}}
\tag{9}
$$
相同真实 P 为
$$
\boxed{P(V)=2ab\,\ell[-2d\ell^2+3(p^2-q^2)].}
\tag{10}
$$

为核 (9) 的交叉来源，写 $V=\mu1+V_0$、$\tau V_0=0$。原 $N(1)=0$，平移项准确为
$$
\frac\mu2\tau(\widehat{\mathbf d}V_0)
=ab\mu(d\ell+2lp+2tq).
$$
原 $\tau(V_0\widehat{\mathsf D}V_0)/4$ 的中心项分别为
$$
2a^2b^2\ell^2-\frac{a^2\chi}{2}p^2-\frac{b^2\chi}{2}q^2
-4a^2b\,l\ell p+4ab^2\,t\ell q+2ab\,zpq.
$$
与原 $\tau((\widehat{\mathbf d}-\widehat F)V_0^2)/2$ 相加，恰给 (9)。因此没有删去完整二次型中的连接项或用另一模型代替原 N。

## 3. 全部八个真节点的纯两参数表

定义以下整数多项式：
$$
\begin{aligned}
p_0(d,\chi)={}&12\chi^3-(24d^2+6d+3)\chi^2
 +(12d^3-3d)\chi+4d^3(1+6d),\\
p_1(d,\chi)={}&4\{(2d+3)\chi^2
 +d(3-20d-4d^2)\chi-4d^3(3+2d)\},\\
n_0(d,\chi)={}&12\chi^3-(28d^2+4d+3)\chi^2
 +(12d^3-3d)\chi+4d^3(1+2d)^2,\\
n_1(d,\chi)={}&8\{(1+2d)\chi^2
 +d(1-6d-8d^2)\chi-4d^3(1+2d)\}.
\end{aligned}
\tag{11}
$$
下标 $-$ 表示只作 $d\mapsto-d$ 的普通代入。记
$$
p_A=p_0+p_1l,\quad p_B=p_0-p_1l,\quad
p_C=p_{0,-}+p_{1,-}t,\quad p_D=p_{0,-}-p_{1,-}t,
$$
并同样定义 $n_A,n_B,n_C,n_D$。则同点完整原表为
$$
\boxed{
P_i=2c\,p_i,\qquad N_i=c\,n_i,\qquad
c=\frac{abR^3}{64d^2},\quad i=A,B,C,D.
}
\tag{12}
$$

这些式直接从 (9)–(10) 取真实各行得到。A 行的中心数据为
$$
\ell=1/4-l,\quad p=-\chi/2,\quad q=t+z,\quad
\mu=\chi/2-2b(1/4-l).
$$
用原 mean
$$
tq=t^2+\frac{\chi+d}{2}l,\quad
zq=\frac{\chi+d}{2}l+\frac{\chi^2-d^2}{4},
$$
$$
q^2=t^2+\frac{\chi^2-d^2}{4}+(\chi+d)l
\tag{13}
$$
先消去所有 $t,z$；再按首一 $l^2-q_+$ 降次，即得 (11)–(12)。例如 (9) 的平移括号变成
$$
d(1/4-l)-\chi l+2tq=d/4+2t^2,
$$
因此该步没有未知头逆。B 行为 $l\mapsto-l$。交换两对活动标签同时给 $d\mapsto-d,l\mapsto t$，严格得到 C、D，不改变原 N/P 的符号。

(13) 在取商前的差分别为原 $tz-(\alpha/R)l$、$z^2-\alpha\beta/R^2$ 的普通倍；最后首一短除的商也普通。故 (12) 有全部原 mean 标签，不仅在几何根上相等。

原节点
$$
\mathcal C_i=P_i+U_i^3,\qquad H_i=N_i+mU_i^2
\tag{14}
$$
与旧 $U_i,m$ 支付全部 $P_i,N_i,p_i,n_i$ 为条件原商单位。特别以下四个**实际成对乘积**也是单位：
$$
\Pi_+=p_0^2-q_+p_1^2=p_Ap_B,\quad
\Pi_-=\Pi_+(-d,\chi)=p_Cp_D,
$$
$$
D_+=n_0^2-q_+n_1^2=n_An_B,\quad
D_-=D_+(-d,\chi)=n_Cn_D.
\tag{15}
$$
它们不是未经证明的参数范数付款。它们在原商的逆来自 (14) 的每个真实节点单位证书；将来任何纯参数输入必须保这个原来源。

## 4. 原邻值比与零点三矩完全落入纯参数环

设
$$
s_+=\frac{p_0n_0-q_+p_1n_1}{D_+},\qquad
r_+=\frac{p_1n_0-p_0n_1}{D_+},
\quad s_-=s_+(-d,\chi),\quad r_-=r_+(-d,\chi).
\tag{16}
$$
这里只倒 (15) 已付的实际 $N_i$ 成对乘积。于是原比值 $v_i=P_i/(2N_i)=p_i/n_i$ 满足
$$
v_A=s_++r_+l,\quad v_B=s_+-r_+l,\quad
v_C=s_-+r_-t,\quad v_D=s_--r_-t.
\tag{17}
$$
不倒 $r_\pm$ 或 $s_\pm$，它们的整零面完全保留。

令下列三个纯参数有理式为
$$
\boxed{
\begin{aligned}
M_1={}&2as_++2bs_--\tfrac12,\\
M_2={}&2a(s_+^2+q_+r_+^2)
      +2b(s_-^2+q_-r_-^2)-\tfrac12,\\
M_3={}&2a(s_+^3+3q_+s_+r_+^2)
      +2b(s_-^3+3q_-s_-r_-^2)-\tfrac12.
\end{aligned}}
\tag{18}
$$
它们准确等于 $\tau v^j-1/2$。下列普通来源显示式沿原定义 $\tau U=m$ 的商成立；若暂将 $m$ 保为独立变量，必须同时保留该定义的普通差商，不把它们称为无定义误差的恒等式：
$$
Z_i=U_iH_i-m\mathcal C_i=U_iN_i-mP_i,\qquad
v_i-U_i/(2m)=-Z_i/(2mN_i),
$$
$$
M_1=-\sum_i\frac{a_iZ_i}{2mN_i},
$$
$$
M_2=\frac{E_w}{4m^2}
-\sum_i\frac{a_iZ_i}{2mN_i}\left(v_i+\frac{U_i}{2m}\right),
$$
$$
M_3=\frac{3E_w}{8m^2}+\frac{P_w}{4m^3}
-\sum_i\frac{a_iZ_i}{2mN_i}
 \left(v_i^2+v_i\frac{U_i}{2m}+\frac{U_i^2}{4m^2}\right).
\tag{19}
$$
所以全部三个参数式来自同一个 $m$ 和同一组 $U_i$；没有把零点矩作为任意额外约束。

## 5. 完整零点 N 也成为纯两参数式

记
$$
\mu=2as_++2bs_-,\qquad \ell=s_+-s_-.
$$
由 (17)，代入 (9) 的差坐标为 $p=r_+l,q=r_-t$。原最后项的关键正乘身份是
$$
zlt=\frac{(\chi^2-d^2)(\chi-2d^2)}{32d^2}.
\tag{20}
$$
它直接由 (3)–(4) 得到，不倒 $l,t$ 或任一未付头。故完整纯参数式
$$
\boxed{
\begin{aligned}
M_N={}&
\mu(d\ell+2q_+r_++2q_-r_-)
+\left(\frac\chi2-2d^2\right)\ell^2\\
&+\left(\frac\chi2-b\right)q_+r_+^2
+\left(\frac\chi2-a\right)q_-r_-^2\\
&+4(2b-a)q_+\ell r_+
+4(b-2a)q_-\ell r_-\\
&+\frac{(\chi^2-d^2)(\chi-2d^2)}{16d^2}r_+r_-
\end{aligned}}
\tag{21}
$$
准确满足
$$
\widehat N(v)=ab\,M_N.
\tag{22}
$$
保留的最后一行是同一个原 $2zpq$，不是把两个平方根独立消去后丢掉的连接项。

以 $\mathscr B_N(X,Y)=(N(X+Y)-N(X)-N(Y))/2$ 表示原 N 的对称双线性极化，普通差式为
$$
N(U)-4m^2N(v)=
\mathscr B_N\!\left(U-2mv,U+2mv\right),\qquad
U_i-2mv_i=Z_i/N_i.
\tag{23}
$$
由 $N(v)=R\widehat N(v)$、旧 $4m^2Rab$ 单位，原 $N_w=N(U)$ 与 (19) 完整返回 $M_N=0$。这里未把 $N_w$ 换成其它辅助二次式。

## 6. 同一个原 $m^3$ 的三个纯参数条件

将
$$
\frac{(n_0+n_1l)^3}{(p_0+p_1l)^2}
=\kappa_++j_+l
\tag{24}
$$
作真二次环境的普通计算。逆只使用实际 $\Pi_+$：
$$
(p_0+p_1l)^{-2}
=(p_0-p_1l)^2/\Pi_+^2.
$$
为明确全部系数，置
$$
A_0=n_0^3+3q_+n_0n_1^2,\quad
A_1=3n_0^2n_1+q_+n_1^3,
$$
$$
B_0=p_0^2+q_+p_1^2,\quad B_1=-2p_0p_1.
$$
则
$$
\boxed{
\kappa_+=(A_0B_0+q_+A_1B_1)/\Pi_+^2,\qquad
j_+=(A_0B_1+A_1B_0)/\Pi_+^2.
}
\tag{25}
$$
设 $\kappa_-=\kappa_+(-d,\chi),j_-=j_+(-d,\chi)$。新的三条纯参数条件是
$$
\boxed{j_+=0,\qquad j_-=0,\qquad \kappa_+-\kappa_-=0.}
\tag{26}
$$

它们有指定的全节点普通来源。由 (14)、(19)，
$$
F_i=N_i^2H_i-m(U_iN_i+mP_i)Z_i=N_i^3+m^3P_i^2.
$$
置
$$
K=\frac{4m^3}{c}=\frac{256d^2}{ab}(m/R)^3,\qquad
W_i=\frac{F_i}{c^3p_i^2}.
$$
根据 (12)，准确有
$$
\begin{aligned}
W_A&=\kappa_++K+j_+l,&W_B&=\kappa_++K-j_+l,\\
W_C&=\kappa_-+K+j_-t,&W_D&=\kappa_-+K-j_-t.
\end{aligned}
\tag{27}
$$
因此
$$
j_+=(W_A-W_B)/(2l),\quad
j_-=(W_C-W_D)/(2t),
$$
$$
\kappa_+-\kappa_-=(W_A+W_B-W_C-W_D)/2.
\tag{28}
$$
这里 $l,t$ 的单位已由原 (3)–(5) 支付；不把某个未付的奇系数当成单位。式 (28) 保留每个二次环境的全部两根，且只有旧原分母。

## 7. 七式与原尺度三次的双向恢复

本篇七个纯 $(d,\chi)$ 条件严格是
$$
\boxed{j_+,\ j_-,\ \kappa_+-\kappa_-,\ M_1,\ M_2,\ M_3,\ M_N.}
\tag{29}
$$
尚未计算它们的共同零集、因式或消元式。

在原商中，由 (27)，$\kappa_++K=0$；因为 $K$ 由原 $m,R,a,b,d$ 为单位，$\kappa_+$ 是这组原条件商中的单位。该付款有显示 $W_A,W_B$ 误差，不能移到未施 (27) 的裸参数环。

反向恢复必须保留同一原尺度：
$$
\rho=m/R,\qquad
\boxed{\rho^3=-\frac{ab}{256d^2}\kappa_+.}
\tag{30}
$$
在七式及全部实际单位像的参数商上加此首一三次，保全部三个 $\rho$ 根，再保原自由尺度 $R$，设
$$
m=R\rho,\qquad U_i=2m\,p_i/n_i.
\tag{31}
$$
(15)、原尺度单位与 (30) 保四个 $U_i$ 都为单位。没有任选某个立方根。

准确反向如下。令
$$
F_i^\circ=n_i^3+Kp_i^2.
$$
由 (26)、(30) 和 (27)，所有 $F_i^\circ=0$，且
$$
\boxed{
H_i=\frac{c}{n_i^2}F_i^\circ,\qquad
\mathcal C_i=\frac{2cp_i}{n_i^3}F_i^\circ.
}
\tag{32}
$$
所以 (31) 返回全部八个原节点，不是只返回它们的一组结果式。

原定义和三个零点值的完整未取商返回为
$
\tau U-m=2mM_1,\qquad E_w=4m^2(M_2-2M_1-2M_1^2),
$
$
\frac{P_w}{8m^3}
=\frac12M_3-\frac34M_2-\frac32M_1M_2
+\frac32M_1^2+M_1^3,\qquad
N_w=4m^2Rab\,M_N.
\tag{33}
$
所以 $M_1=M_2=M_3=M_N=0$ 恰返回原定义与三个零点值；反向也由这些式和旧尺度单位成立。四个 mean 已由 (6) 和 (3) 完整返回。

因此 (29)、(30)、两个二次环境及实际单位像，准确呈示**完整四 mean、八个同点节点、三个零点值与原 $\tau U=m$**这一原子系统。原十一 H 系数、十六最高系数、所有其它原梯度、实际五列与物理点/秩条件必须继续施加。本文不把这项子系统等价冒称完整物理临界图等价。

## 8. 全部参数分母与未付零面的界线

七式的系数仅涉及：

1. (5) 的已有原单位像；
2. (15) 的实际 $P_i,N_i$ 成对乘积；
3. 非零有理常数。

任何新纯参数分子都须由这三个来源逐一清分母；不能通过一个未知范数倒掉新的曲线。$\kappa_+$ 的单位只在 §7 所述完整节点条件图支付，必须保其 (27) 的实际误差。

(29) 中可能恒零、降次或有公共因子的系数，均未被反演。$j_\pm,r_\pm,s_\pm,M_j,M_N$ 的零面与全部厚度都在模型内。原 $l,t$ 的四个根、原 $\rho$ 的三个根、原尺度和全部物理条件继续保留。即使以后证明某个纯参数商有限，也不能把这必要环境的形式容量直接当作真实轨道总数。

本篇新增的是完整表 (11)–(12)、四个零点纯式 (18)、(21)、三个同 $m^3$ 纯式 (26)，以及 (27)–(33) 的双向普通原来源。全部为纯证明，没有新增执行身份；是否安排一次新的联合精确计算，须先另行固定完整原输入、目标、单位支持及所有未返范围。
