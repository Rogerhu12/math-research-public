# R150：全单位3+1+1两基边零面的真实 jet 比例差、方差单位与曲率普通消去

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

**完整纯证明；零数学程序、零试算。** 在同一个原 rank H5、全单位支撑 $3A+B+C$ 图中，沿用
$$
T_0=(p\epsilon^2;u;v),\quad
T_1=(-2p\epsilon+q\epsilon^2;w;r),\quad
\nu=\kappa q+bw+cr.
$$
令
$$
\mathcal V_1=\nu^2-\frac12(bw^2+cr^2).
$$
本篇新增两个 ordinary 结论：
$$
\boxed{1\in(I_{3+1+1},u,v,\mathcal V_1),\qquad
p\in I_{3+1+1}+(u,v).}
\tag{1}
$$
第一个结论支付 $\mathcal V_1$ 在 $u=v=0$ 条件商内的逆；第二个结论在同一条件商中真正消去 $p$，不只得到 $p$ 幂零。本篇没有排空整个 $u=v=0$，也没有给 $\mathcal V_1$ 或 $p$ 的一般图单位。

## 1. 同一原来源及此前准确付款

使用以下同源纯稿：

- [本3+1+1原十五源、实际坐标与六维环境](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-original-fifteen-source-recovery-and-monic-six-dimensional-environment.md)，blob **e75f291baea3e8b5fa317966a8672289845d81d4**；
- [原三基边覆盖与曲率双厚度](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-original-base-edge-ideal-and-curvature-thickness-cover.md)，blob **1303ea2658629d83f2a7c34c532038f690034524**；
- [两基边零面的原 mean 一阶单位](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-two-base-edges-zero-first-mean-jet-unit.md)，blob **36eab05e2886598a89f0c99e560df21c74dbe40b**。

同一原 trace 为
$$
\tau=(a,0,\kappa;b;c),\qquad a+b+c=1,\qquad
\kappa,b,c\in\mathscr R^\times.
$$
在 $I_{3+1+1}+(u,v)$ 中，前两付款给 $\ell,\nu$ 为单位，原 $P_0$ 给
$$
\kappa^3p^3\in I_{3+1+1}+(u,v).
\tag{2}
$$
上一稿 §2 的纯物理证明还给：在准确 $p=u=v=0$ 商，$q,w,r$ 是单位；原曲率只余 $A=2,-6$ 两个完整分量，两个 simple 点仍不同。此前 $A=0,\infty$ 两个双厚度及另外两个点的无穷远面均已由实际普通返回处理。

以下没有使用任何 $3+2$ 的单位。

## 2. 一个新的真实交头在 $p=u=v=0$ 上为单位

本节只使用固定 $K$ 的实际两变量核
$$
k(\alpha,T)=-(\alpha-T)^2q_{\rm ker}(\alpha,T).
$$
对于原物理列，记
$$
w_{\rm ph}(T)=\partial_\alpha k(\alpha,T),\qquad
h_{\rm ph}(T)=\frac12\partial_\alpha^2k(\alpha,T).
$$
在 $q_{\rm ker}(\alpha,T)=0$ 商中，且相应 $w_{\rm ph}$ 已付款，
$$
\boxed{
\frac{h_{\rm ph}(T)}{w_{\rm ph}(T)}
=\frac{2}{\alpha-T}
+\frac{\partial_\alpha^2q_{\rm ker}(\alpha,T)}
{2\partial_\alpha q_{\rm ker}(\alpha,T)}.}
\tag{3}
$$
没有取一个自由二次型。式 (3) 是原 $k$ 的直接两次微分。

原除 $L$ 及同一局部参数变换有精确形式
$$
\frac{h}{w}=\lambda_A
\frac{h_{\rm ph}(\beta)}{w_{\rm ph}(\beta)}+\sigma_A,
\qquad
\frac{j}{r}=\lambda_A
\frac{h_{\rm ph}(\gamma)}{w_{\rm ph}(\gamma)}+\sigma_A
\quad\bmod(p,u,v),
\tag{4}
$$
其中 $\lambda_A$ 为真实参数首项单位；$\sigma_A$ 是相同的原二阶参数/$L$ 修正。两个 simple 点的各自 $L$ 尺度在比值中消掉。故相减时共同修正精确取消，剩余误差仍在 $(p,u,v)$。

### 2.1 曲率分量 $A=2$

原 $u=v=0$ 付
$$
H_2(T)=3T^2-17T+6,\qquad
\beta+\gamma=17/3,\quad\beta\gamma=2.
$$
在整个 $H_2$ 商中，原导数余式是
$$
\partial_\alpha q_{\rm ker}(2,T)
=-\frac89(37T-12),\qquad
\partial_\alpha^2q_{\rm ker}(2,T)=14(1-2T).
$$
两个等号在此表示保原 $H_2$ 倍数的完整多项式余式。前稿已经用
$H_2(12/37)\ne0$ 支付 $37T-12$。代 (3) 得
$$
\frac{h_{\rm ph}(T)}{w_{\rm ph}(T)}
=\frac{11-3T}{8}
+\frac{63(2T-1)}{8(37T-12)}.
\tag{5}
$$
又有
$$
(37\beta-12)(37\gamma-12)=366.
$$
因此未选二次根的差式为
$$
\boxed{
\frac{h_{\rm ph}(\beta)}{w_{\rm ph}(\beta)}
-\frac{h_{\rm ph}(\gamma)}{w_{\rm ph}(\gamma)}
=-\frac{93}{976}(\beta-\gamma).}
\tag{6}
$$
例如分式交叉相减的分子是
$13(\beta-\gamma)$，故总系数为
$[-3+63\cdot13/366]/8=-93/976$。

### 2.2 曲率分量 $A=-6$

此时原商给
$$
H_{-6}(T)=5T^2+65T+66,\qquad
\beta+\gamma=-13,\quad\beta\gamma=66/5,
$$
$$
\partial_\alpha q_{\rm ker}(-6,T)
=-\frac85(67T+60),\qquad
\partial_\alpha^2q_{\rm ker}(-6,T)=\frac{2(90T+83)}5.
$$
代同一 (3) 得
$$
\frac{h_{\rm ph}(T)}{w_{\rm ph}(T)}
=-\frac{5(T+7)}{72}
-\frac{90T+83}{8(67T+60)}.
\tag{7}
$$
这里
$$
(67\beta+60)(67\gamma+60)=\frac{52974}{5}.
$$
分式交叉相减的分子为 $-161(\beta-\gamma)$，所以
$$
\boxed{
\frac{h_{\rm ph}(\beta)}{w_{\rm ph}(\beta)}
-\frac{h_{\rm ph}(\gamma)}{w_{\rm ph}(\gamma)}
=-\frac{28625}{423792}(\beta-\gamma).}
\tag{8}
$$
其系数就是 $-5/72+805/423792$。

以上各分母均为旧单位或前稿用原导数余式支付的单位。$H_2,H_{-6}$ 倍数、原 $L$ 及参数误差按有限差商回填。两个曲率分量相差有理单位 $8$，以原 CRT 合并，(4)、(6)、(8) 给整个准确图的真正付款
$$
\boxed{hr-jw\text{ 在 }(p,u,v)\text{ 的原几何商中为单位。}}
\tag{9}
$$
这是固定 $K$ 的原两条 jet 比例差；它不是任意自由 Gram 矩阵的性质。

## 3. 真第三、第四物理最高系数与全部误差

保整个实际物理 germ
$$
G(\epsilon,\xi)=T_0+\xi T_1+\xi^2T_2+\xi^3T_3+\xi^4T_4+\cdots.
$$
$T_3,T_4$ 都是原曲线的实际行元素；不能因为第一变量的支撑代数满足 $\epsilon^3=0$ 就删掉它们。原全部十六最高系数给
$$
P_{A,3}=[\xi^3]P(G),\qquad P_{A,4}=[\xi^4]P(G).
$$
以标准对称三线性化 $P^{[3]}$ 写，未取商身份是
$$
P_{A,3}-P(T_1)=
3P^{[3]}(T_0,T_0,T_3)+6P^{[3]}(T_0,T_1,T_2),
$$
$$
\boxed{
\begin{aligned}
P_{A,4}-DP(T_1)[T_2]
={}&3P^{[3]}(T_0,T_0,T_4)
+6P^{[3]}(T_0,T_1,T_3)\\
&+3P^{[3]}(T_0,T_2,T_2).
\end{aligned}}
\tag{10}
$$
所有右边均在 $(p,u,v)$ 中。原 $N_2$ 同时保
$$
N_2-N(T_1)=B_N(T_0,T_2)\in(p,u,v).
\tag{11}
$$
以下先在准确 $p=u=v=0$ 商推导。最终将完整 (10)–(11) 随 $p^3$ 一起提升。

## 4. 两个原矩与 $P_{A,4},N_2$ 的完整组合

定义实际两点矩
$$
M_i=bw^i+cr^i\quad(0\le i\le3),\qquad
S=w+r,\quad P_\times=wr,
$$
以及
$$
B_1=bwB_0+crC_0,\qquad
B_2=bw^2B_0+cr^2C_0.
$$
这里 $P_\times$ 只是两个原非零一阶交边的乘积，不是最高形式 $P$。由前稿的 $w,r$ 付款，$P_\times$ 为单位。

在 $p=u=v=0$ 商，完整原来源准确成为
$$
P_{A,3}=\nu^3-\frac32\nu M_2+\frac12M_3,
\qquad
\mathcal V_1=\nu^2-\frac12M_2,
$$
$$
\boxed{E_1=4F\nu-2B_1,}
\qquad
\boxed{2N_2=B_2-2\nu B_1+2F\mathcal V_1+bcP_\times\ell.}
\tag{12}
$$
对第四最高系数，完整 $DP(T_1)$ 给
$$
\frac{2\kappa}{3}P_{A,4}
=B_2-2\nu B_1
-bc\ell(w^2+r^2-2\nu S)
+2\kappa d_2\mathcal V_1.
$$
因而是有完整方差误差的原普通身份
$$
\boxed{
bc\ell\,T
=2N_2-\frac{2\kappa}{3}P_{A,4}
+2(\kappa d_2-F)\mathcal V_1,\qquad
T=S^2-P_\times-2\nu S.}
\tag{13}
$$
$b,c,\ell$ 已付，所以 $T$ 在 $\mathcal V_1=0$ 面上真有原来源。

两个有限两点矩递推本身是字面身份
$$
M_3-SM_2+P_\times M_1=0,\qquad
M_2-SM_1+P_\times M_0=0.
$$
消去 $M_1$，并保 (12) 的全部误差，得
$$
\boxed{
\begin{aligned}
P_\times^2(b+c)
={}&2\nu^2T
+2(-S^2+P_\times+3\nu S)\mathcal V_1\\
&-2S P_{A,3}.
\end{aligned}}
\tag{14}
$$
没有反演 $S$ 或 $\nu$ 来取得这个式子。

## 5. 方差零面恢复两真实第二 jet 为比例列

现在仅增加 $\mathcal V_1=0$，仍保准确 $p=u=v=0$。由 (13)–(14)，有
$$
T=0,\qquad c=-b,\qquad
b(w-r)S=2\nu^2.
\tag{15}
$$
$\nu$ 的逆来自先前整 $u=v=0$ 的原付款，不是本面新假设。因此 (15) 支付 $S,w-r$ 为单位。$T=0$ 还给
$P_\times=S(S-2\nu)$，没有删去任何尚未付的根。

令
$$
\delta=w-r,\qquad U_*=\frac{b\ell}{\delta},\qquad
K_*=\frac{F}{\nu}.
$$
$F$ 没有被倒掉。原 $E_1,N_2$ 精确恢复
$$
\boxed{
B_0=K_*w+U_*r,\qquad
C_0=K_*r+U_*w.}
\tag{16}
$$
为明确 ordinary 误差，记右边为 $\widehat B,\widehat C$。在仅使用
$c=-b$、$M_2=2\nu^2$ 的商中，有
$$
\boxed{
\begin{aligned}
bw\delta(B_0-\widehat B)
&=2N_2-\frac{2\nu-r}{2}E_1-\frac{Fb\delta}{\nu}T,\\
br\delta(C_0-\widehat C)
&=2N_2-\frac{2\nu-w}{2}E_1-\frac{Fb\delta}{\nu}T.
\end{aligned}}
\tag{17}
$$
若不先取这两个商，它们的余项分别是 $b+c$ 与 $\mathcal V_1$ 的有限多项式倍数，由 (14) 和定义回填。所有分母 $b,w,r,\delta,\nu$ 在此图都已付款。

由于原 $u=v=p=0$，
$$
\kappa h=B_0-c\ell=B_0+b\ell,\qquad
\kappa j=C_0-b\ell.
$$
而 $U_*\delta=b\ell$，(16) 精确给
$$
\boxed{
\kappa h=(K_*+U_*)w,\qquad
\kappa j=(K_*+U_*)r.}
\tag{18}
$$
特别原 $hr-jw$ 为零；其 ordinary 误差可直接保为
$$
\kappa(hr-jw)
=r(B_0-\widehat B)-w(C_0-\widehat C).
\tag{19}
$$
这与整个原几何付款 (9) 相矛盾，返回
$$
\boxed{1\in(I_{3+1+1},u,v,p,\mathcal V_1).}
\tag{20}
$$
没有倒 $K_*+U_*$ 或把 (18) 当成点集比例。

## 6. 回到全部 $p$ 厚度，支付方差

令 $J_{\mathcal V}=I_{3+1+1}+(u,v,\mathcal V_1)$。
全部 (10)–(11)、(14)、(17) 和原几何变化误差只添
$u,v,p$ 的有限多项式倍数。由 (20) 可写
$$
1=A+pB,\qquad A\in J_{\mathcal V}.
$$
原 (2) 给 $p^3\in J_{\mathcal V}$。因此
$$
\boxed{
1=A(1+pB+p^2B^2)+p^3B^3}
\tag{21}
$$
返回 $1\in J_{\mathcal V}$。这就是 (1) 的第一个结论，保留了完整 $p$ 幂零厚度及所有实际物理高 jet 误差。

## 7. 原 $P_1,P_2$ 给 $p$ 本身的 ordinary 消去

现在回到完整的 $I_{3+1+1}+(u,v)$ 条件商，还没有设 $p=0$。令
$$
m=\kappa p.
$$
在这个商中，原三重点前两系数有精确身份
$$
\boxed{
P_1=3\nu m^2,\qquad
P_2=3m\mathcal V_1+3m^2d_2-\frac{9m^3}{\kappa}.}
\tag{22}
$$
为保全部第二 jet 项，直接核所需迹为
$$
\tau(T_0T_2)=m^2/\kappa,\qquad
\tau(T_1^2)=4m^2/\kappa+bw^2+cr^2,\qquad
\tau T_2=d_2.
$$
将它们代入完整
$P_2=DP(T_0)[T_2]+\tfrac12D^2P(T_0)[T_1,T_1]$
即得 (22)，没有把 $T_1$ 的平方项删掉。

此前的 $\nu$ 单位及本篇的 $\mathcal V_1$ 单位于是给实际返回
$$
\boxed{
p=\frac{1}{3\kappa\mathcal V_1}
\left\{P_2-\frac{d_2-3m/\kappa}{\nu}P_1\right\}
\quad\bmod(I_{3+1+1},u,v).}
\tag{23}
$$
右边的两个 $P$ 都是真正原来源；对各条件逆使用其普通逆误差即可将 (23) 写为未局部化环中的
$p\in I_{3+1+1}+(u,v)$。这完成 (1) 的第二个结论。

## 8. 精确后继范围

在两基边零面内，现在可合法使用
$$
p=0,\qquad \ell,\nu,\mathcal V_1,q,w,r\text{ 为单位},
$$
以及仍保全部厚度的两曲率分量 $A=2,-6$。这些只是本精确条件商中的结论。两个真实 simple 点、所有权和尺度、剩余原 P/N/mean 仍必须同时满足。

本篇没有关闭这个两基边零面，也没有把其新头迁到 $u\ne0$ 或 $v\ne0$ 的一般图。完整 $3+1+1$ 与普通 ISP 继续开放；没有进行任何数学计算或续算既冻尾部。
