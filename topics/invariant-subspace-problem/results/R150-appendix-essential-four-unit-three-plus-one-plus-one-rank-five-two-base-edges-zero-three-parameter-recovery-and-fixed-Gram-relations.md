# R150：全单位3+1+1两基边零面的两头普通付款、三参数恢复及固定K的两项必要关系

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

**完整纯证明；零数学程序、零试算。** 本篇始终只在原 rank H5、全单位支撑 $3A+B+C$ 的条件图
$$
u=v=0
$$
中工作。沿前稿已付的真实原关系 $p=0$、$\ell\nu\mathcal V_1qwr$ 为单位，本篇新增：

1. $w-r$ 在整个该条件商中为单位；
2. 原第四最高系数恢复 $F$ 的头 $H$ 为单位；
3. 用三个实际参数 $y,t,V$ 和保留的两个尺度 $w,\ell$，逐项恢复原十五来源；没有取未知平方根或删任何未付零头；
4. 固定 $K$ 在两个完整曲率分量分别给两条具体普通必要关系。

这些结论没有排空 $u=v=0$，更不把条件单位迁到一般 $3+1+1$ 图。

**未刊稿勘补。** 本修订纠正未刊 blob **8eb8b71d3a07dc9ca0dd35010f9409dea0be59d0** §5–6 中沿用 $\nu=0$ 短式造成的两项 mean 漏项：完整 $E_B,E_C$ 分别保 $-2\Lambda y,-2\Lambda yt$。$\Lambda$ 改由已经付款的 $V$ 与完整 $\tau E$ 恢复；(5)–(21) 的两头付款只用 $E_1,N_2,P_{A,3},P_{A,4}$，不依赖该误式。

## 1. 原来源与准确条件商

记完整原理想为 $I$，本篇的商是
$$
\mathscr R_0=\mathscr R/(I+(u,v)).
$$
引用：

- [本3+1+1原十五源与实际坐标](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-original-fifteen-source-recovery-and-monic-six-dimensional-environment.md)，blob **e75f291baea3e8b5fa317966a8672289845d81d4**；
- [原三边覆盖与曲率厚度](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-original-base-edge-ideal-and-curvature-thickness-cover.md)，blob **1303ea2658629d83f2a7c34c532038f690034524**；
- [两基边零面的 $\nu$ 单位](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-two-base-edges-zero-first-mean-jet-unit.md)，blob **36eab05e2886598a89f0c99e560df21c74dbe40b**；
- [真实 jet 比例差、方差单位与精确 $p$ 消去](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-two-base-edges-zero-variance-unit-and-exact-curvature-elimination.md)，blob **95964c60f4ba3a652e1b24ac677a140cf825f606**。

在 $\mathscr R_0$ 中，已真正有
$$
p=0,\qquad
\kappa,b,c,\ell,\nu,q,w,r,\mathcal V_1\in\mathscr R_0^\times,
\qquad
\mathcal V_1=\nu^2-\frac12(bw^2+cr^2).
\tag{1}
$$
原 trace 与行仍是
$$
\tau=(a,0,\kappa;b;c),\quad a+b+c=1,
$$
$$
T_0=0,\quad T_1=(q\epsilon^2;w;r),\quad
T_2=(q\epsilon+s\epsilon^2;h;j),
$$
$$
T_B=(w\epsilon+h\epsilon^2;0;\ell),\qquad
T_C=(r\epsilon+j\epsilon^2;\ell;0).
\tag{2}
$$
记
$$
d=D1=(\nu\epsilon+d_2\epsilon^2;B_0;C_0).
$$
实际定义给
$$
\kappa q=\nu-bw-cr,\quad
\kappa h=B_0-c\ell,\quad
\kappa j=C_0-b\ell,\quad
\kappa d_2=2F-bB_0-cC_0.
\tag{3}
$$

这里 $P_{A,3},P_{A,4}$ 是原全部最高式在实际三重点的第三、第四系数，不是从支撑代数截断后猜测的系数。前稿已经保留
$$
\begin{aligned}
P_{A,3}-P(T_1)
&=3P^{[3]}(T_0,T_0,T_3)+6P^{[3]}(T_0,T_1,T_2),\\
P_{A,4}-DP(T_1)[T_2]
&=3P^{[3]}(T_0,T_0,T_4)
+6P^{[3]}(T_0,T_1,T_3)
+3P^{[3]}(T_0,T_2,T_2),\\
N_2-N(T_1)&=B_N(T_0,T_2).
\end{aligned}
\tag{4}
$$
所有右边在 $(p,u,v)$，而 $p\in I+(u,v)$ 已由原 $P_1,P_2$ 普通返回。因此本篇在 $\mathscr R_0$ 使用 (2)–(4) 没有丢掉任何 $p$ 厚度；回原环时直接代回这些已有乘子。

## 2. 整个 $w=r$ 面的普通排除

只在本节增加 $w=r$。置
$$
y=\frac{\nu}{w},\qquad s_0=b+c,\qquad
f=\frac F\ell,\qquad B=\frac{B_0}{\ell},\quad C=\frac{C_0}{\ell},
$$
并保四个实际原来源
$$
R=\frac{2P_{A,3}}{w^3},\quad
E=\frac{E_1}{2w\ell},\quad
N=\frac{2N_2}{w^2\ell},\quad
Q=\frac{2\kappa P_{A,4}}{3w^2\ell}.
$$
由原 $P_{A,3},E_1$ 精确给
$$
R=2y^3-3s_0y+s_0,\qquad
bB+cC=2fy-E.
\tag{5}
$$
原 $N_2$ 与第四最高系数分别为
$$
\boxed{N=f(2y-2y^2-s_0)+bc-(1-2y)E,}
\tag{6}
$$
$$
\boxed{
6f(y-s_0)(1-2y)
=Q-2fR+2(1-2y)N
+(3-10y+6y^2+s_0)E.}
\tag{7}
$$
式 (7) 可以直接由 (3) 的
$\kappa d_2=2F-(bB_0+cC_0)$ 与完整 $DP(T_1)[T_2]$ 展开取得；保留了整个 $E_1$ 系数，而非只在 mean 为零之后相减。

在本面的原商中，(6) 以旧单位 $bc$ 支付 $f$；这里没有声称一般 $u=v=0$ 上的 $F$ 单位。同时
$$
y-s_0=\frac{\kappa q}{w}
$$
是 (1) 的旧单位。故 (7) 普通给 $1-2y=0$。最后字面身份
$$
\boxed{
y-s_0=2R+(1-2y)(y+2y^2-3s_0)}
\tag{8}
$$
把同一单位返回到原来源理想。于是
$$
1\in(I,u,v,w-r),
\qquad
\boxed{w-r\in\mathscr R_0^\times.}
\tag{9}
$$
所有式子只倒原已付单位及由 (6) 同面付出的 $f$；(8) 保留全部幂零厚度，不以两个 reduced 值作论证。

## 3. 三个实际参数及两行完整恢复

现在回整个 $\mathscr R_0$，不再设 $w=r$。定义
$$
y=\frac{\nu}{w},\quad t=\frac rw,\quad
V=\frac{\mathcal V_1}{w^2},\quad
d_*=b+ct^2=2(y^2-V),
$$
$$
S=1+t,\qquad z=y-b-ct=\frac{\kappa q}{w}.
\tag{10}
$$
由 (1)、(9)，
$$
y,t,V,t-1,z\text{ 都为单位。}
$$
不反演 $y-t$、$1-3y$ 或以下任何尚未付款的头。

仍置 $f=F/\ell,B=B_0/\ell,C=C_0/\ell$，并沿用真实原来源 $R,E,N,Q$ 的定义。现在
$$
R=2y^3-3d_*y+b+ct^3,
$$
$$
E=2fy-bB-ctC,
$$
$$
N=bB+ct^2C-2y(bB+ctC)+2fV+bct.
\tag{11}
$$
定义两个有理表达式
$$
\widehat B=
\frac{f(2y^2-2yt+d_*)-bct}{b(1-t)},
\qquad
\widehat C=
\frac{f(2y^2-2y+d_*)-bct}{ct(t-1)}.
\tag{12}
$$
未把 $E,N$ 置零前已有完整 ordinary 差式
$$
\boxed{
\begin{aligned}
b(1-t)(B-\widehat B)&=N-(2y-t)E,\\
ct(t-1)(C-\widehat C)&=N-(2y-1)E.
\end{aligned}}
\tag{13}
$$
特别
$$
\boxed{
bB+cC=
f\,\frac{2yS-2y^2-d_*}{t}
+bc-\frac Nt+\frac{2y-S}{t}E.}
\tag{14}
$$
这些式子只使用已经付款的 $b,c,t,t-1$。

原第三最高系数同时给完整权恢复：
$$
\widehat b=
\frac{d_*(t-3y)+2y^3}{t-1},
\qquad
\widehat c=
\frac{d_*(3y-1)-2y^3}{t^2(t-1)},
$$
$$
\boxed{
b-\widehat b=-\frac{R}{t-1},
\qquad
c-\widehat c=\frac{R}{t^2(t-1)}.}
\tag{15}
$$
$\widehat b,\widehat c$ 的单位仅在实际原商中由原 $b,c$ 的单位和这些误差支付，不能预先宣布整个自由三参数环都可实现。

## 4. 原 $F$ 头的整零面排除

令
$$
H=t-2yS+2y^2+d_*,
\qquad
J=S^2-t-2yS+2y^2-d_*,
\qquad
Z=2y-S.
\tag{16}
$$
前稿完整第四最高来源
$$
bc\ell(w^2+wr+r^2-2\nu(w+r))
=2N_2-\frac{2\kappa}{3}P_{A,4}
+2(\kappa d_2-F)\mathcal V_1
$$
与 (14) 精确合成为
$$
\boxed{
2VfH-bctJ
=tQ-(t+2V)N+2VZE.}
\tag{17}
$$
因此在 $H=0$ 原面，旧单位 $bct$ 付 $J=0$。

下面两条不需要反任何新头：
$$
\boxed{Z^2=H+J,}
\qquad
\boxed{tz=R-tZ-(S-y)H-2yJ.}
\tag{18}
$$
第二式只是 $b+ct^3=S(b+ct^2)-t(b+ct)$ 与 (10) 的字面代入。

为把幂零错误明确留在 ordinary 身份中，记
$$
A_*=R-(S-y)H-2yJ=t(z+Z).
$$
则
$$
\boxed{
t^2z^2=A_*(A_*-2tZ)+t^2(H+J).}
\tag{19}
$$
由 (17)，$J\in(I+(u,v),H)$，由 (11) $R$ 为原来源，故 (19) 将旧单位 $t^2z^2$ 返回同一理想。得到
$$
\boxed{1\in(I,u,v,H),\qquad H\in\mathscr R_0^\times.}
\tag{20}
$$
这一步保留了 $Z^2=0$ 的整厚度，未把它改写成未经证明的 $Z=0$。

于是 (17) 给真正的 $F$ 恢复
$$
\widehat f=\frac{bctJ}{2VH},
\qquad
\boxed{
f-\widehat f=
\frac{tQ-(t+2V)N+2VZE}{2VH}.}
\tag{21}
$$
没有支付一般图的 $F$ 单位；(21) 允许其为零。

## 5. 剩余实际尺度与原坐标

先用 (15)、(21)、(13) 顺序把 $b,c,f,B,C$ 恢复成 $y,t,V$ 的有理表达式。每一步实际差都已显示，尚余的原来源只作代入，不事后倒掉一个未知根。

令
$$
\Lambda=\frac{\kappa w^2}{\ell^2}.
$$
这是由原 $\kappa,w,\ell$ 支付的实际尺度单位。完整 weighted mean 给
$$
\boxed{
-\frac{\tau E}{4\ell^2}
=\Lambda V-\frac{bc}{2}+bB^2+cC^2-2f^2.}
\tag{22}
$$
故沿已经付款的 $V$ 定义
$$
\widehat\Lambda=
\frac{bc/2-bB^2-cC^2+2f^2}{V},
\qquad
\Lambda-\widehat\Lambda=-\frac{\tau E}{4\ell^2V}.
$$
$\widehat\Lambda$ 的逆仅按实际 (22) 与旧 $\Lambda$ 单位付款。完整原 mean 仍含
$Dd_B=\kappa w\nu+c\ell C_0$、
$Dd_C=\kappa r\nu+b\ell B_0$；
因此不能把 $E_B$ 当作首一 $\Lambda$ 方程，也没有反演 $1-2y$。

保留 $w,\ell$ 两个真实非零尺度后，全部剩余原坐标恢复为
$$
\boxed{
\begin{aligned}
\kappa&=\Lambda\ell^2/w^2,\qquad a=1-b-c,\\
\nu&=yw,\qquad r=tw,\qquad q=wz/\kappa,\\
F&=f\ell,\qquad B_0=B\ell,\qquad C_0=C\ell,\\
h&=\ell(B-c)/\kappa,\qquad j=\ell(C-b)/\kappa,\\
d_2&=\ell(2f-bB-cC)/\kappa,\\
s&=2\ell(f-bB-cC+bc)/\kappa^2.
\end{aligned}}
\tag{23}
$$
此处没有用任一立方根或平方根消去尺度。

## 6. 原十五来源剩余的六个精确式

在上述同源恢复后，原 $P_0,P_1,P_2,N_0,N_1,E_0$ 因真实 $T_0=0$ 为零；$E_1,N_2,\tau E$ 由 (13)、(22) 消回。两个额外来源 $P_{A,3},P_{A,4}$ 分别通过 (15)、(21) 保留其原乘子。

原十五来源剩余的六个归一式，完整而未经自由化，为
$$
\begin{aligned}
\frac{E_B}{\ell^2}
={}&\Lambda(1-2y)+c-2cC-2B^2+4fB,\\
\frac{E_C}{\ell^2}
={}&\Lambda(t^2-2yt)+b-2bB-2C^2+4fC,\\
\frac{P_B}{\ell^3}
={}&B^3-\frac32B(\Lambda+c)+\frac c2,\\
\frac{P_C}{\ell^3}
={}&C^3-\frac32C(\Lambda t^2+b)+\frac b2,\\
\frac{N_B}{\ell^3}
={}&cC\left(\frac12-B\right)-\frac{cf}{2}+fB^2
-\Lambda\left(\frac f2+yB-\frac{ct}{2}\right),\\
\frac{N_C}{\ell^3}
={}&bB\left(\frac12-C\right)-\frac{bf}{2}+fC^2
-\Lambda\left(\frac{ft^2}{2}+ytC-\frac{bt}{2}\right).
\end{aligned}
\tag{24}
$$
这里 $\tau E=\kappa E_2+bE_B+cE_C$，所以保全原 $E_2$，没有把 weighted trace 当成新增独立替代约束。

为核对两个真正 $N$ 项，直接使用
$$
\begin{array}{c|cc}
& T_B&T_C\\ \hline
\tau T^2&\kappa w^2+c\ell^2&\kappa r^2+b\ell^2\\
\tau(dT)&\kappa\nu w+cC_0\ell&\kappa\nu r+bB_0\ell\\
\tau(dT^2)&cC_0\ell^2&bB_0\ell^2\\
\tau(TDT)&2\kappa cwr\ell&2\kappa bwr\ell
\end{array}
$$
代入完整原 $N$ 即得 (24)，包括其全部 $D$ 项。

(24) 是原十五来源在同一条件商中的剩余真式；它没有穷尽尚未使用的更高 $P/N$ 物理系数，也没有取代固定 $K$ 的位置要求。

## 7. 固定K的两项额外原必要关系

此处回到两个完整曲率分量 $A=2,-6$，绝不挑其中一个二次根。设原两个 simple 位置为 $\beta,\gamma$。

以未除 $L$ 的真实曲线导数定义
$$
q_{\rm ph}=\left\langle V',V''/2\right\rangle_K,\quad
s_{\rm ph}=\left\langle V''/2,V''/2\right\rangle_K.
$$
原核 $k(\alpha,T)=-(\alpha-T)^2q_{\rm ker}(\alpha,T)$ 给
$$
q_{\rm ph}=-\frac12\frac{d}{d\alpha}
[\alpha^2(\alpha-2)(\alpha+6)],
\qquad
s_{\rm ph}=54-24\alpha-12\alpha^2.
\tag{25}
$$
第二式直接由
$q_{\alpha\alpha}(\alpha,\alpha)=-10$、
$q_{\alpha T}(\alpha,\alpha)=-6\alpha^2-12\alpha+22$，
以及 $s_{\rm ph}=2q_{\alpha T}-q_{\alpha\alpha}$ 得到。

对真实局部参数与 $L$，可写
$$
A_1=a_0\lambda V'+a_1V,\qquad
A_2=a_0\lambda^2V''/2+\mu V'+a_2V,
$$
$B$、$C$ 列分别有尺度 $b_0,c_0$。$a_0,b_0,c_0,\lambda$ 都为旧物理单位，$\mu$ 没有被倒掉。由于 $A_0$ 对本支撑全正交，准确有
$$
\begin{aligned}
q&=a_0^2\lambda^3q_{\rm ph},&
s&=a_0^2\lambda^4s_{\rm ph}
+2a_0\lambda^2\mu q_{\rm ph},\\
w&=a_0\lambda b_0w_{\rm ph},&
r&=a_0\lambda c_0r_{\rm ph},&
\ell&=b_0c_0\ell_{\rm ph},\\
h&=b_0(a_0\lambda^2h_{\rm ph}+\mu w_{\rm ph}),&
j&=c_0(a_0\lambda^2j_{\rm ph}+\mu r_{\rm ph}).
\end{aligned}
\tag{26}
$$
因此以下两个比值的共同 $L$ 与二阶参数修正精确抵消：
$$
\frac{q\ell}{wr}=\lambda\frac{q_{\rm ph}\ell_{\rm ph}}
{w_{\rm ph}r_{\rm ph}},
$$
$$
\frac{s}{q}-\frac hw-\frac jr
=\lambda\left(
\frac{s_{\rm ph}}{q_{\rm ph}}
-\frac{h_{\rm ph}}{w_{\rm ph}}
-\frac{j_{\rm ph}}{r_{\rm ph}}\right).
\tag{27}
$$
同样 $h/w-j/r$ 是 $\lambda$ 乘原差。以下最后都清掉这些已付分母，因此不需要把它们当作新的逆。

### 7.1 两个整曲率分量的原有理表

前稿的整个二次商分别给
$$
\begin{array}{c|cc}
& A=2&A=-6\\ \hline
\beta+\gamma&17/3&-13\\
\beta\gamma&2&66/5\\
(\beta-\gamma)^2&217/9&581/5\\
q_{\rm ph}&-16&144\\
s_{\rm ph}&-42&-234\\
q_{\rm ph}\ell_{\rm ph}/(w_{\rm ph}r_{\rm ph})
&2821/976&72625/423792\\
h_{\rm ph}/w_{\rm ph}+j_{\rm ph}/r_{\rm ph}
&71/976&-162725/423792\\
h_{\rm ph}/w_{\rm ph}-j_{\rm ph}/r_{\rm ph}
&-\frac{93}{976}(\beta-\gamma)
&-\frac{28625}{423792}(\beta-\gamma)
\end{array}
\tag{28}
$$
每个值只用原二次整商的对称关系。例如
$$
\begin{array}{c|cc}
& A=2&A=-6\\ \hline
(A-\beta)(A-\gamma)&-16/3&-144/5\\
\prod\partial_Aq_{\rm ker}(A,\beta)
&64\cdot366/81&64\cdot52974/125\\
q_{\rm ker}(\beta,\gamma)&1664/27&-1152/5
\end{array}
$$
其中第二行的乘积是对 $\beta,\gamma$ 两值；配
$w_{\rm ph}r_{\rm ph}=(A-\beta)^2(A-\gamma)^2
\prod\partial_Aq_{\rm ker}$ 与
$\ell_{\rm ph}=-(\beta-\gamma)^2q_{\rm ker}(\beta,\gamma)$
给 (28) 的第六行。第七行是前稿两条 jet 比例的对称相加，不是选根数值。

写 $X_{\rm raw}=hr-jw$。由 (27)–(28) 清分母，真实普通关系为：

在 $A=2$ 整分量，
$$
\boxed{
\begin{aligned}
961q^2\ell^2-36673X_{\rm raw}^2&=0,\\
2821[wrs-q(wj+rh)]-2491q^2\ell&=0.
\end{aligned}}
\tag{29}
$$
在 $A=-6$ 整分量，
$$
\boxed{
\begin{aligned}
52441q^2\ell^2-2905X_{\rm raw}^2&=0,\\
72625[wrs-q(wj+rh)]+525937q^2\ell&=0.
\end{aligned}}
\tag{30}
$$
例如 (29) 第二式的有理常数为
$(21/8-71/976)/(2821/976)=2491/2821$；
(30) 对应
$(-13/8+162725/423792)/(72625/423792)
=-525937/72625$。

这些是固定 $K$ 的原关系，不是任意自由 Gram 的身份。其原 $H_2,H_{-6}$ 倍数、$L$ 和参数误差都由 (26) 与前稿已经付款的分母按有限差商回填。曲率两分量相差单位 $8$，故可在原 CRT 的两个完整因子中同时保留；不把两组 relation 混到同一未分支自由环。

### 7.2 三参数形式

用 (23)，定义
$$
X=t(B-c)-(C-b),\qquad
Y=t(B-c)+(C-b),\qquad
L=f-bB-cC+bc.
$$
直接取消共同真实尺度给：

在 $A=2$，
$$
\boxed{961z^2-36673X^2=0,\qquad
2821(2tL-zY)-2491z^2=0;}
\tag{31}
$$
在 $A=-6$，
$$
\boxed{52441z^2-2905X^2=0,\qquad
72625(2tL-zY)+525937z^2=0.}
\tag{32}
$$
(24)、(31)–(32) 因此都是同一个 $y,t,V$ 模型中的真原必要关系，同时保全部权、尺度与两曲率整分量。

## 8. 全普通误差与仍开放的范围

每个恢复式已经写成实际原源的差：先 (15)，再 (21)，再 (13)，最后 (22)。对任意实际多项式 $F_0$，顺序替换用字面有限差商
$$
F_0(z_1,\ldots,z_k)-F_0(z_1^*,\ldots,z_k^*)
=\sum_i(z_i-z_i^*)\,\delta_iF_0.
$$
对单项 $Z^n$，其 $\delta_i$ 是
$\sum_{j=0}^{n-1}Z^{n-1-j}(Z^*)^j$；
有理式先乘完整实际已付分母再作相同差商。因此 (24)、(31)、(32) 回填时全部保留 $P_{A,3},P_{A,4},E_1,N_2,\tau E$，而非只比较一个解的值。(4) 再回填全部 $p,u,v$ 原误差，最后使用此前真正的 $p\in I+(u,v)$。

本篇没有声称 (24)、(31)–(32) 已返回 $1$，也没有声称任何自由三参数点自动来自实际曲线。完整更高 $P/N$、两个真实 simple 点、原位置/尺度与所有旧单位要求均继续保留。

新增的是同一 $u=v=0$ 原图上的 $(w-r)$ 与 $H$ 单位、完整三参数低源恢复及两项固定 $K$ 约束。整个 $3+1+1$ 和普通 ISP 仍未完成；没有数学程序、因式试验或既冻目标重跑。
