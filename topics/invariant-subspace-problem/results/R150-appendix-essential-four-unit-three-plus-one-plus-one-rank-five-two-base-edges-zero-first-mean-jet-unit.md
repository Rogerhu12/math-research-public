# R150：全单位3+1+1的两基边零面上原 mean 一阶系数为单位

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

**完整纯证明；零数学执行、零导入、零试算。** 本篇接同一个原 rank H5、全单位支撑 $3A+B+C$。沿用真实 Gram 记号，令
$$
u=K(X_A,X_B),\qquad v=K(X_A,X_C),\qquad
\nu=(\mathsf D1)_{A,1}=\kappa q+bw+cr.
$$
新结论为
$$
\boxed{1\in(I_{3+1+1},u,v,\nu).}
\tag{1}
$$
因此 $\nu$ 在精确条件商 $I_{3+1+1}+(u,v)$ 中为普通单位。本篇不排空整个 $u=v=0$ 面，不把 $\nu$ 的逆迁到一般 $3+1+1$ 图。

证明会先进入准确 $p=0$ 商，使用真实原第三最高系数；最后以原 $p^3$ 来源作有限提升，保留全部 $p$ 误差和幂零厚度。

## 1. 原来源与保留的真模型

使用：

- [本3+1+1原十五源和首一六维环境](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-original-fifteen-source-recovery-and-monic-six-dimensional-environment.md)，blob **e75f291baea3e8b5fa317966a8672289845d81d4**；
- [本3+1+1三基边普通覆盖与曲率双厚度](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-original-base-edge-ideal-and-curvature-thickness-cover.md)，blob **1303ea2658629d83f2a7c34c532038f690034524**；
- [固定原曲线核与长度三 jet 分类](R150-appendix-classification-of-isotropic-length-three-curve-jets.md)，只用其显示的核、曲率及导数余式，blob **303ee02c675847995792a0c174d2312b88bd181c**。

原代数和 trace 不变：
$$
\mathcal A=\mathscr R[\epsilon]/(\epsilon^3)\times\mathscr R\times\mathscr R,
\qquad \tau=(a,0,\kappa;\ b;\ c),
$$
$$
a+b+c=1,\qquad \kappa,b,c\in\mathscr R^\times.
\tag{2}
$$
真实五行是
$$
\begin{aligned}
T_0&=(p\epsilon^2;\ u;\ v),&
T_1&=(-2p\epsilon+q\epsilon^2;\ w;\ r),\\
T_2&=(p+q\epsilon+s\epsilon^2;\ h;\ j),&
T_B&=(u+w\epsilon+h\epsilon^2;\ 0;\ell),\\
T_C&=(v+r\epsilon+j\epsilon^2;\ell;\ 0).
\end{aligned}
\tag{3}
$$
所有 $P,N,E$ 均为前稿完整 (8)–(13)，包括 $N_2=B_N(T_0,T_2)+N(T_1)$。其它全部原 P/N、mean、固定 $K$ 与真实位置条件仍保留。

在 $u=v=0$ 的精确商，
$$
P_0=\kappa^3p^3.
\tag{4}
$$
先记
$$
J=I_{3+1+1}+(u,v,\nu),\qquad J_p=J+(p).
\tag{5}
$$
下面只在 $J_p$ 中使用 $p=0$。第9节将以 (4) 回到 $J$。

## 2. $p=u=v=0$ 上的真实几何单位

前稿三边覆盖已给 $\ell$ 在 $I_{3+1+1}+(u,v)$ 中为单位。本节另外支付
$$
\boxed{q,w,r\text{ 在 }(p,u,v)\text{ 的原几何条件商中为单位。}}
\tag{6}
$$
这不是从另一个分拆移入的单位。

### 2.1 两个曲率余支及全射影范围

记原有限支撑坐标为 $\alpha,\beta,\gamma$。原真实曲率为旧单位乘
$$
f(\alpha)=\alpha^2(\alpha-2)(\alpha+6).
$$
其齐次 section 为 $X^2Y^2(X-2Y)(X+6Y)$，$0$ 和无穷远均有平方厚度。

在 $A=\infty$ 上，原 $u=v=0$ 把两个不同 simple 点都迫为 $-1$，原 bracket 直接返回1，不需要 $\ell=0$。

若 $B=\infty$，原 $u=0$ 给 $A=-1$；但
$f(-1)=-15$，原 $p=0$ 普通矛盾。这里 $f(\alpha)-f(-1)$ 的余项字面含 $\alpha+1$，所以保留完整误差。$C=\infty$ 对称。因此本准确商中可用三个有限坐标，全部被清坐标幂按前稿的有限 ordinary 拼合返回。

现在在 $A=0$ 上，原 $u=v=0$ 分别给 $\beta=\gamma=5$，违反旧不同支撑单位。这个返回同样不需要 $\ell=0$。前稿的有限平方提升分别保留 $A=0,\infty$ 的原两重因子；回到准确 $p=u=v=0$ 商后，可以除去这两个已付单位平方因子。

余下两个因子是
$$
(\alpha-2)(\alpha+6)=0.
\tag{7}
$$
它们的差为有理单位 $8$，所以以下两个整商的普通返回可用完整 CRT 拼合；不取其 reduced 点集。

### 2.2 原内部 $q$ 与两条一阶交边

若局部参数首项为旧单位 $\lambda_A$，除原 $L$ 及有限三角 jet 变换给
$$
q=-\frac{\lambda_A^3}{2L_A^2}f'(\alpha)+pR_q
\tag{8}
$$
其中 $R_q$ 是实际有限变换的多项式系数。它来自
$K(V',V''/2)=-f'/2$；其余变换项均为 $p$ 倍数。故在 $p=0$ 商，
$$
q=-16\,\lambda_A^3L_A^{-2}\quad(\alpha=2),\qquad
q=144\,\lambda_A^3L_A^{-2}\quad(\alpha=-6),
\tag{9}
$$
都是旧单位倍非零有理数。

同理，在 $u=0$ 商，$w$ 是
$\partial_\alpha q_{\rm ker}(\alpha,\beta)$ 的旧单位倍；$q_{\rm ker}$ 是固定核
$K(V(\alpha),V(\beta))=-(\alpha-\beta)^2q_{\rm ker}(\alpha,\beta)$ 中的多项式。这里的参数、$L$ 误差全为 $u$ 倍数。$r$ 对应 $\gamma$，误差全为 $v$ 倍数。

在 $\alpha=2$ 的整个余商，
$$
H_2(t)=3t^2-17t+6=0,\qquad
\partial_\alpha q_{\rm ker}(2,t)
\equiv-\frac89(37t-12)\pmod{H_2},
$$
且
$$
H_2(12/37)=\frac{1098}{1369}\ne0.
\tag{10}
$$
因此用线性多项式的有限差商，$H_2$ 和 $37t-12$ 普通返回非零有理常数。这分别支付 $w,r$。

在 $\alpha=-6$ 的整个余商，
$$
H_{-6}(t)=5t^2+65t+66=0,\qquad
\partial_\alpha q_{\rm ker}(-6,t)
\equiv-\frac85(67t+60)\pmod{H_{-6}},
$$
$$
H_{-6}(-60/67)=\frac{52974}{4489}\ne0.
\tag{11}
$$
相同普通差商支付 $w,r$。结合 (7) 的有限 CRT、(9) 和全部实际尺度，即得 (6)。这一步既没有选择 $H_2,H_{-6}$ 的根，也没有反演其未知系数。

## 3. 原第三最高系数不是截断代数的第三基元

必须使用实际物理参数的完整 kernel germ：
$$
G(\epsilon,\xi)=T_0+\xi T_1+\xi^2T_2+\xi^3T_3+\cdots.
$$
这里 $T_3$ 是原物理曲线第三 divided jet 给出的真实行元素；它不是把 $\epsilon^3=0$ 误当作该元素为零。完整十六最高源，经同一旧 $L$ 单位和参数的有限三角运输，给
$$
P_{A,3}:=[\xi^3]P(G(\epsilon,\xi))\in I_{3+1+1}.
$$
若 $P^{[3]}$ 是标准对称三线性化，$P(Z)=P^{[3]}(Z,Z,Z)$，则未取商的准确身份是
$$
\boxed{
P_{A,3}-P(T_1)
=3P^{[3]}(T_0,T_0,T_3)
+6P^{[3]}(T_0,T_1,T_2)\in(p,u,v).}
\tag{12}
$$
另一方面，完整 $N_2$ 满足
$$
N_2-N(T_1)=B_N(T_0,T_2)\in(p,u,v).
\tag{13}
$$
这两条是最终提升所需的原误差。

现在在 $J_p$ 精确商，$T_0=0$，并且
$$
T_1=(q\epsilon^2;w;r),\qquad
\tau T_1=\nu=0.
$$
故原来源给
$$
\boxed{2P_{A,3}=bw^3+cr^3,\qquad
E_1=-2(bwB_0+crC_0)}
\quad\bmod J_p.
\tag{14}
$$

## 4. 真正来源支付的比例与头

由 (6)，可定义
$$
t=r/w.
$$
用 (14) 的完整 ordinary 误差先恢复
$$
b=-ct^3,\qquad C_0=t^2B_0.
\tag{15}
$$
具体，$b+ct^3=2P_{A,3}/w^3$，再用 $E_1$ 除旧 $2ctw$；两次替换的有限误差都保留在 $J_p$ 中。

原定义 $\nu=\kappa q+bw+cr$ 随后给
$$
\kappa q=cwt(t^2-1)\quad\bmod J_p.
$$
左边和 $cwt$ 已是单位，所以
$$
\boxed{t,\ t-1,\ t+1\text{ 都在本准确条件商中为单位。}}
\tag{16}
$$
其逆直接由上式和原 $q$ 逆返回；没有将 $t^2-1\ne0$ 当作额外假设。

由于 $u=v=0$，两个真实 simple 节点的完整三次式是
$$
P_B=B_0^3-\frac32B_0(\kappa w^2+c\ell^2)+\frac12c\ell^3,
$$
$$
P_C=C_0^3-\frac32C_0(\kappa r^2+b\ell^2)+\frac12b\ell^3.
\tag{17}
$$
$c\ell^3/2$、$b\ell^3/2$ 均为已付单位。因此这两个原式直接支付 $B_0,C_0$ 为单位，例如
$$
B_0^{-1}\equiv
-\frac{2}{c\ell^3}
\left(B_0^2-\frac32(\kappa w^2+c\ell^2)\right).
$$
这个逆只用于当前条件商。

令
$$
y=B_0/\ell,\qquad f=F/\ell,\qquad
K_0=\kappa w^2/\ell^2,\qquad H=2ty-1.
\tag{18}
$$
$f$ 没有被倒掉。$K_0$ 始终是同一原比值，未自由化。

## 5. 全 mean 与真 $N_2$ 的两次恢复

从完整原 mean、在 $p=u=v=\nu=0$ 后得到
$$
\begin{aligned}
E_B/\ell^2&=K_0+c-2ct^2y-2y^2+4fy,\\
E_C/\ell^2&=t^2K_0-ct^3+2ct^3y-2t^4y^2+4ft^2y.
\end{aligned}
\tag{19}
$$
因此 $E_C-t^2E_B$ 的原组合准确给
$$
\frac{E_C-t^2E_B}{\ell^2t^2(t+1)}
=c(2ty-1)-2(t-1)y^2.
\tag{20}
$$
所有分母已在 (6)、(16)–(18) 付款。于是
$$
\boxed{H\text{ 为单位},\qquad
c=\frac{2(t-1)y^2}{H}.}
\tag{21}
$$
$H$ 的普通逆来自 $cH=2(t-1)y^2$，其右端为已付单位。

完整 (13) 的原二阶来源给
$$
\boxed{
\frac{2N_2}{cw^2t^2\ell}
=(t-1)(ty+f)-ct^2.}
\tag{22}
$$
为核该来源，未作任何二阶截断：
$$
2N(T_1)=bw^2B_0+cr^2C_0
-F(bw^2+cr^2)+bcwr\ell
$$
在当前 $\nu=0$ 商中成立；代 (15) 即得 (22)。

由 (21)–(22)，
$$
\boxed{f=\frac{ty}{H}.}
\tag{23}
$$
再用原 $E_B$ 的首一 $K_0$ 系数恢复
$$
\boxed{
K_0=\frac{2ty^2}{H}
\{2(t^2-t+1)y-3\}.}
\tag{24}
$$
(21)、(23)、(24) 都保原 $E_B,E_C,N_2$ 的完整差商误差；没有增设一个新源或选择某个根。

## 6. 原 $P_B,P_C$ 给两个保整环的低式

记
$$
\mathcal B=P_B/\ell^3,\qquad \mathcal C=P_C/\ell^3,
\qquad z=ty.
$$
由完整 (17)，
$$
\mathcal B=y^3-\frac32y(K_0+c)+\frac c2,
$$
$$
\mathcal C=t^6y^3-\frac32t^2y(t^2K_0-ct^3)-\frac{ct^3}{2}.
\tag{25}
$$
代 (21)、(23)、(24)，保持其 ordinary 误差，得到
$$
\frac{H}{y^2}\mathcal B
=\mathcal F:=
-2t(3t^2-3t+2)y^2+2(3t+1)y+t-1,
\tag{26}
$$
$$
\boxed{
\mathcal Z:=2z^2+2z-1
=\frac{H(\mathcal C-t^4\mathcal B)}
{t^3(t^2-1)y^2}.}
\tag{27}
$$
所有分母在当前原商已付；特别 (27) 不选该二次的一个根。

置
$$
\theta=1-3z,\qquad
\Theta=2\theta^2-10\theta-1,\qquad
Q=\theta t^2-t+\theta.
$$
两个字面普通身份是
$$
\boxed{
\Theta=9\mathcal Z,\qquad
Q=-\frac12\{t\mathcal F+(3t^2-3t+2)\mathcal Z\}.}
\tag{28}
$$
所以 $\Theta,Q\in J_p$。没有反演 $\theta$ 或 $t^2+1$。

## 7. 完整原 $N_B$ 给第三个低源

在当前准确条件商，真实
$$
T_B=(w\epsilon+h\epsilon^2;\ 0;\ell)
$$
给
$$
\begin{aligned}
\tau(dT_B^2)&=cC_0\ell^2,&
\tau(dT_B)&=cC_0\ell,\\
\tau(T_B^2)&=\kappa w^2+c\ell^2,&
\tau(T_B\mathsf DT_B)&=2\kappa c\ell wr.
\end{aligned}
$$
代完整原 $N$ 得
$$
\frac{N_B}{\ell^3}
=ct^2y(1/2-y-f)+2f^2y+\frac12ctK_0
\quad\bmod(E_B).
\tag{29}
$$
原 $E_B$ 的误差在这个重排中为 $-fE_B/(2\ell^2)$；因而 (29) 没有删除实际 Gram 项。

令 $\mathcal N_B=N_B/\ell^3$。代 (21)、(23)、(24) 后，准确余式为
$$
\boxed{
G_y:=4(t-1)^3y^2-4(t-1)y-t+3
=\frac{2H(t-1)}{ct^2y}\mathcal N_B}
\quad\bmod(E_B,E_C,N_2).
\tag{30}
$$
然后字面
$$
\boxed{
G:=t^3-3t^2+6t-2
-4(t-1)(t^2-t+1)z
=t^2G_y-2(t-1)^3\mathcal Z.}
\tag{31}
$$
因此 $G\in J_p$。这个来源使用真实 $N_B$；没有把自由二次型代入原位置图。

## 8. 两条未知线性头均不反演的普通终端

定义
$$
L_1=(80\theta+7)t+52\theta+5,
$$
$$
C_Q=\theta(4\theta-1)t-8\theta^2+3\theta-1.
$$
以下是未取商的有限多项式恒等式，其中 $z=(1-\theta)/3$：
$$
\boxed{
6\theta^2G
=3L_1+\{(4\theta+23)t+4\theta+15\}\Theta
+2C_QQ.}
\tag{32}
$$
由 (28)、(31)，直接给 $L_1\in J_p$。不需反演 $\theta$。

记
$$
d_1=80\theta+7,\qquad n_1=52\theta+5,\qquad
C_*=\theta(n_1^2+d_1^2)+d_1n_1.
$$
两条准确普通身份是
$$
\boxed{
C_*=d_1^2Q-(\theta L_1-2\theta n_1-d_1)L_1,}
\tag{33}
$$
$$
\boxed{
C_*=(4552\theta+25660)\Theta+45L_2,\qquad
L_2=5822\theta+571.}
\tag{34}
$$
所以 $L_2\in J_p$，仍没有反演 $80\theta+7$。

最后一个整数身份为
$$
\boxed{
18=5822^2\Theta-(2L_2-60504)L_2.}
\tag{35}
$$
常数核对为
$$
2\cdot571^2+10\cdot5822\cdot571-5822^2=18.
$$
由 (32)–(35)，$1\in J_p$。整个终端只由已付原单位、非零有理常数和显示的多项式组合组成；没有域选根或未知 norm 逆。

## 9. 原误差回填与 $p^3$ 的完整有限提升

前面在 $J_p$ 中作的每次恢复都有明确普通来源：

- $b=-ct^3$ 来自真正 $P_{A,3}$，其未取商误差是 (12)；
- $C_0=t^2B_0$ 来自原 $E_1$ 和上一步误差；
- $c,f,K_0$ 的恢复依次来自 (20)、(22)、原 $E_B$；
- $\mathcal Z,Q,\Theta,G,L_1,L_2$ 来自 (25)–(34) 的显示原组合；
- $N_2$ 的恢复保 (13)，$N_B$ 保 (29) 的完整 $E_B$ 项。

对任一有限多项式 $R$，把一个已恢复变量 $x$ 换为 $\widehat x$ 的余项始终按
$$
x^n-\widehat x^n=(x-\widehat x)
\sum_{j=0}^{n-1}x^{n-1-j}\widehat x^j
$$
逐单项返回。使用的每个逆都已由相应原单位返回付款；若写成带逆误差的代表，以相同有限差幂回填。这些有限操作把 (35) 字面运输为
$$
1=A+pB,\qquad A\in J.
\tag{36}
$$
全部 $u,v,\nu$ 误差已在 $J$ 内，$p$ 误差保在最后一项。

由 (4)，$p^3\in J$。于是固定三次提升
$$
\boxed{
1=A(1+pB+p^2B^2)+p^3B^3}
\tag{37}
$$
直接给 $1\in J$，证明 (1)。尤其没有先把 $p^3=0$ 当作 $p=0$。

新付款的准确范围是 $u=v=0$ 条件商内的原 $\nu$。它不迁到一般图；$\theta$、$80\theta+7$、$5822\theta+571$ 也没有被当作一般单位。所有权、原尺度、三 jet、两个不同 simple 点、真实 $K$ 及完整原方程仍保留。整个 $3+1+1$ 和普通 ISP 继续开放。
