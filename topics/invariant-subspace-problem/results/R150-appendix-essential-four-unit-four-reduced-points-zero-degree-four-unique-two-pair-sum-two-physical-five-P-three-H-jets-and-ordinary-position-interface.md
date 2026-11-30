# R150：唯一 2+2 总和二整面的真实五个 P jet、三个 H jet 与无新头除法的普通位置接口

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。  
性质：完整纯证明；仅原文只读、手推、文本存取及身份哈希；数学程序、导入、AST、预试、执行均为零。

## 1. 准确原范围与本篇新增内容

本篇只处理原 essential-four、rank H4、四个约化活动点与一个孤立零点、四条零点邻边非零、m 非零、唯一 2+2 半权分拆的图。沿用
$$
a+b=c+d_{\rm wt}=\frac12,\quad
A=ab,\ B=cd_{\rm wt},\ h=b-a,\ k=d_{\rm wt}-c.
\tag{1}
$$
整个图的同块零差已经由原证明排除；不把旧等内边分量的条件单位当作一般图单位。

本篇的额外整面仍为
$$
\mathcal T_{\rm phys}
=U_A+U_B+U_C+U_D-4m_{\rm phys}=0.
\tag{2}
$$
它不是原全图恒等式。这里所有 Ui 仍是同一个实际零点与四个实际活动点的 K 配对。

来源为：

- [原五点 Gram 与全部梯度字典](R150-appendix-essential-four-unit-four-reduced-points-isolated-zero-Gram-triangle-cover.md)，blob **87572107bdd84efa7ee8f70be8fd2535d4c61a30**，尤其原十六最高和十一 H 的(15)–(20)；
- [整个两同块零差普通排除](R150-appendix-essential-four-unit-four-unique-two-pair-entire-two-within-block-zero-differences-ordinary-exclusion.md)，blob **0b71e65d3ebcb7a83ea3ae83cf23c9dd7f05638b**；
- 配套《唯一 2+2 四邻值总和二整面的真二次 Gram 约束与七个两参数原值》，blob **4c00165d90364e2dd2f443de877fddaa2ed9e43b**，以下称总和二稿；
- 其中所引完整 mean/trace、conic 双图及真实 Gram 恢复。本文不重证这些已付来源，也不使用任何冻结计算的未返尾。

新增结论是：在总和二稿完整七值模型上，从同一物理极式得到八个新的必要位置值。前五个是原 P 的一至五阶系数；后三个由原 H 的一至三阶系数普通转换而来。前五个以已付头作有限三角恢复；后三个保留一个尚未付款的线性头的整个零面。

这些值只用真实 K 比值与原 mean 参数，不含新的共同幅度变量。本文不声称它们排空该面、不声称八值独立、不把它们等同于全部二十七个原系数。全部其余原条件、实际 K/尺度匹配和原立方尺度仍保留。

## 2. 实际五点、真实尺度与未取定义商的原误差

记实际活动向量为 $\mathsf u_i$，实际零点向量为 $\mathsf w$。同一个非退化 K 给
$$
G^{\rm phys}_{ij}=K(\mathsf u_i,\mathsf u_j),\qquad
U_i=K(\mathsf u_i,\mathsf w),\qquad
m_{\rm phys}=\tau U.
$$
权迹为 $\tau X=aX_A+bX_B+cX_C+d_{\rm wt}X_D$。

取已经付款的
$$
g=\frac{A G^{\rm phys}_{AB}-B G^{\rm phys}_{CD}}2,\qquad
G=G^{\rm phys}/g,\quad u=U/g.
$$
暂保独立 M，并写
$$
J_0=\tau u-M,\qquad v=u/(2M).
\tag{3}
$$
故实际 $m_{\rm phys}/g=M+J_0$。不能在未取 J0 商的 H 多项式中提前把这个量改成 M。

由 G 定义
$$
\mathsf D=G\operatorname{diag}(a,b,c,d_{\rm wt}),\quad
d=\mathsf D1,\quad f=\tau d/2,
$$
$$
P(X)=\frac12\tau X^3-\frac32(\tau X)\tau X^2+(\tau X)^3,
$$
$$
N_G(X)=\frac12\tau[(d-f)X^2]
-\tau X\,\tau(dX)+f(\tau X)^2+\frac14\tau(X\mathsf DX).
\tag{4}
$$
P 对 X 三次；N 对 X 二次且对 G 一次。

令
$$
p_i=P(G_{i\bullet}),\quad n_i=N_G(G_{i\bullet}),\quad
T_N=\tau n_i,\quad q_M=M^3+T_N/2.
$$
总和二稿采用
$$
H_i=n_i+Mu_i^2,\quad C_i=p_i+u_i^3,\quad
E_w=\tau u^2-2M^2,
$$
$$
P_w=\frac12\tau u^3-\frac32M\tau u^2+M^3.
\tag{5}
$$
如果将 M 作为独立坐标，这些量与实际归一原源的差明确是
$$
\begin{aligned}
H_i&=g^{-3}H_i^{\rm phys}-J_0u_i^2,\\
C_i&=g^{-3}C_i^{\rm phys},\\
E_w&=g^{-2}E_w^{\rm phys}+4MJ_0+2J_0^2,\\
P_w&=g^{-3}P(U)-J_0\mathcal J_P,
\end{aligned}
\qquad
\mathcal J_P=(\tau u)^2+M\tau u+M^2-\frac32\tau u^2.
\tag{6}
$$
这里最后一行的 $P(U)$ 指未除 g 的同一个零点原 P 值。Nw 的归一为 $N_G(u)=g^{-3}N_{G^{\rm phys}}(U)$。

在独立 M 环中，面(2)准确写成
$$
\mathcal T=\sum_i u_i-4M,\qquad
\mathcal T_{\rm phys}/g=\mathcal T-4J_0.
\tag{7}
$$
因此 $(J_0,\mathcal T)$ 与原命名面及定义差是同一个普通理想。后文所有把定义量当独立变量的情况均保(6)–(7)。

## 3. 已有七值恢复的逐项误差

使用实际四基
$$
1,\quad q=(1,1,-1,-1),\quad
e_A=(b,-a,0,0),\quad e_B=(0,0,d_{\rm wt},-c)
$$
写
$$
v=\lambda_0\,1+\mu q+\xi e_A+y e_B,\quad
\omega=ky,\quad r=\frac{h\xi}{ky},\quad
c_A=\frac A{h^2},\quad c_B=\frac B{k^2},\quad E=c_A-c_B.
$$
旧单位给
$$
E=\frac{A-B}{4h^2k^2}\in R^\times,\qquad \omega\in R^\times.
\tag{8}
$$
定义
$$
\epsilon_\lambda=\lambda_0-\frac12=\frac{J_0}{2M},\quad
\epsilon_r=r+1,\quad
\epsilon_\mu=\mu-\omega/3.
$$
总和二稿的未商普通身份为
$$
\mathcal T=4J_0+2M\omega\epsilon_r,
$$
$$
3E\epsilon_\mu=
\frac{P_w+J_0\mathcal J_P}{2M^3\omega^2}
-c_A\epsilon_r\{3(r-1)\mu+\omega(r^2-r+1)\}.
\tag{9}
$$
没有反 r+1 或任何新线性头。

置
$$
v^\circ(\omega)=\frac12\,1+
\omega\left(\frac q3-\frac{e_A}{h}+\frac{e_B}{k}\right).
$$
从原四 H 的两个奇差得到
$$
\Delta_N=k^2\frac{n_C-n_D}{2k}
-h^2\frac{n_A-n_B}{2h},\qquad
\omega_*=\Delta_N/T_N,
$$
$$
\epsilon_\omega=\omega-\omega_*=-E_\Delta/T_N.
\tag{10}
$$
准确的 $E_\Delta$ 是
$$
E_\Delta=k^2Hodd_B-h^2Hodd_A,
$$
其中 Hodd 为
$$
\mathcal H_i^\circ
=H_i-4q_Mv_i^2+
2T_N(v_i-v_i^\circ)(v_i+v_i^\circ)
$$
的各块差除以 2h、2k。故(10)仍是原源及(9)的有限普通组合。

以下固定
$$
t_*=\frac q3-\frac{e_A}{h}+\frac{e_B}{k},\qquad
v^*=\frac12\,1+\omega_*t_*.
$$
完整恢复差是
$$
\boxed{v-v^*
=\epsilon_\lambda1+\epsilon_\mu q
+\frac{\omega\epsilon_r}{h}e_A+\epsilon_\omega t_*.}
\tag{11}
$$
四个 $v_i^*$ 逐项为
$$
\begin{aligned}
v_A^*&=\frac12+\omega_*\left(-\frac16-\frac1{4h}\right),&
v_B^*&=\frac12+\omega_*\left(-\frac16+\frac1{4h}\right),\\
v_C^*&=\frac12+\omega_*\left(\frac16+\frac1{4k}\right),&
v_D^*&=\frac12+\omega_*\left(\frac16-\frac1{4k}\right).
\end{aligned}
\tag{12}
$$
令 $J_*=4+18(c_A+c_B)$。旧七值的前两条给
$$
\omega_*\frac{J_*\omega_*}{9}
=1+e_\omega,\qquad
e_\omega=\frac{J_*F_1+3T_NF_2}{9T_N^2}.
\tag{13}
$$
这就是反向模型中 omega* 的普通付款。后文使用 omega* 逆时，使用(13)的原逆误差，不在裸参数环另删 omega*=0 的像。

同一七值的第七条是
$$
F_7=T_NL_*+\Delta_NQ_*,\qquad
N_G(v^*)=\frac{\omega_*}{T_N}F_7.
\tag{14}
$$
L*、Q* 还没有各自付款。

## 4. 同一个实际物理极式，含全部零点幅度

在零点的任一个合法射影局部图取真实参数 T，使 T=0 对应 w，并取曲线代表 $v_w(T)$。写
$$
\mathsf w=\gamma_w v_w(0),\qquad
\mathsf e(T)=\gamma_w v_w(T),\qquad \mathsf e(0)=\mathsf w.
$$
$\gamma_w$ 是原实际尺度单位。有限图可取 $v_w(T)=v(w+T)$，无穷远图用相反的齐次代表；本篇不令 w 或任何活动点有限。

令
$$
q_i(T)=K(\mathsf u_i,v_w(T)),\quad
R(T)=K(\mathsf w,v_w(T)),
$$
$$
\rho_i(T)=\frac{K(\mathsf u_i,\mathsf e(T))}{U_i},\qquad
\widehat R(T)=\frac{K(\mathsf w,\mathsf e(T))}{g}.
\tag{15}
$$
所有 Ui 已在当前四邻原图付款，故 $\rho_i$ 是准确实际五次多项式，$\rho_i(0)=1$。若
$\mathsf u_i=\gamma_i v_i^{\rm phys}$，则
$$
\rho_i(T)=\frac{K(v_i^{\rm phys},v_w(T))}
{K(v_i^{\rm phys},v_w(0))}.
\tag{16}
$$
两个真实幅度都消掉；分母是 Ui 除以两个旧尺度单位，不是未知 norm。

定义
$$
\mathcal V(T)=\frac1{2gM}
\bigl(K(\mathsf u_i,\mathsf e(T))\bigr)_{i=A,B,C,D}
=\bigl(v_i\rho_i(T)\bigr)_i.
\tag{17}
$$
原完整二十七个系数正是
$$
\mathcal P_{\rm phys}(T)=P(q(T))+R(T)^3,\qquad
\mathcal H_{\rm phys}(T)=N_{G^{\rm phys}}(q(T))
+m_{\rm phys}R(T)^2.
$$
完整尺度恒等式为
$$
\boxed{
P(\mathcal V(T))+\frac{\widehat R(T)^3}{8M^3}
=\frac{\gamma_w^3}{8g^3M^3}\mathcal P_{\rm phys}(T),}
$$
$$
\boxed{
N_G(\mathcal V(T))+
\frac{M+J_0}{4M^2}\widehat R(T)^2
=\frac{\gamma_w^2}{4g^3M^2}\mathcal H_{\rm phys}(T).}
\tag{18}
$$
第二式的 M+J0 是实际均值，未省定义差。

固定 K 的整曲线自极恒等式给
$$
\widehat R(0)=0,\qquad [T]\widehat R=0.
\tag{19}
$$
第二个等式直接来自 $2K(\mathsf e(0),\mathsf e'(0))=0$，不是另加的任意参数偏导条件。因此
$$
\widehat R^3\in(T^6),\qquad \widehat R^2\in(T^4).
\tag{20}
$$
原二重项可能进一步消失；本文没有反它的二阶系数，也没有丢该退化面。

于是(18)的 P 一至五阶、H 一至三阶全部来自同一实际原系数，且这些阶中没有零点幅度余项。六阶 P 和四阶 H 则继续保留(18)的 $\widehat R^3,\widehat R^2$，不能据本篇删去。

## 5. 将真实邻值恢复到同一点，并保全部有限多项式误差

固定
$$
\mathcal V^*(T)=\bigl(v_i^*\rho_i(T)\bigr)_i.
\tag{21}
$$
若 rho 按(15)字面定义，则
$$
\mathcal E(T):=\mathcal V(T)-\mathcal V^*(T)
=\left[
\epsilon_\lambda+
\epsilon_\mu q_i+
\frac{\omega\epsilon_r}{h}(e_A)_i+
\epsilon_\omega(t_*)_i
\right]\rho_i(T).
\tag{22}
$$
如果实际 K 比值另用独立坐标表示，保每个定义差
$$
E_{\rho,i}(T)=K(\mathsf u_i,\mathsf e(T))-U_i\rho_i(T).
$$
此时在(22)右侧再加 $E_{\rho,i}/(2gM)$。这个补偿是实际分子差，不把规范代表当未取商真实表达。

定义 P 的对称三线性极化
$$
\begin{aligned}
\mathfrak p(X,Y,Z)
={}&\frac12\tau(XYZ)
-\frac12\{\tau X\,\tau(YZ)+\tau Y\,\tau(XZ)+\tau Z\,\tau(XY)\}\\
&+\tau X\,\tau Y\,\tau Z,
\end{aligned}
$$
所以 $\mathfrak p(X,X,X)=P(X)$。另固定
$$
\mathfrak n_G(X,Y)
=\frac{N_G(X+Y)-N_G(X)-N_G(Y)}2
$$
为对称半极化。则准确误差为
$$
\mathcal D_P
=3\mathfrak p(\mathcal V^*,\mathcal V^*,\mathcal E)
+3\mathfrak p(\mathcal V^*,\mathcal E,\mathcal E)
+P(\mathcal E),
$$
$$
\mathcal D_N=2\mathfrak n_G(\mathcal V^*,\mathcal E)+N_G(\mathcal E),
\tag{23}
$$
并有 $P(\mathcal V)-P(\mathcal V^*)=\mathcal D_P$、
$N_G(\mathcal V)-N_G(\mathcal V^*)=\mathcal D_N$。

每项至少含(22)中一个已列原差。因为均是有限多项式，逐个 T 系数本身已有完整有限普通标签。

记
$$
P_j^*=[T^j]P(\mathcal V^*),\qquad
N_j^*=[T^j]N_G(\mathcal V^*).
$$
对 $1\le j\le5$ 及 $1\le l\le3$，有
$$
P_j^*=\frac{\gamma_w^3}{8g^3M^3}
[T^j]\mathcal P_{\rm phys}-[T^j]\mathcal D_P,
$$
$$
N_l^*=\frac{\gamma_w^2}{4g^3M^2}
[T^l]\mathcal H_{\rm phys}-[T^l]\mathcal D_N.
\tag{24}
$$
这就是八条值回到原十六最高、十一 H 及低源/定义差的逐项来源；不是先在零商写式，再称其“显然来自原系数”。

若使用 conic 的纯参数 Gram $G^\circ$，另保
$$
N_G(\mathcal V^*)-N_{G^\circ}(\mathcal V^*)
=N_{G-G^\circ}(\mathcal V^*).
\tag{25}
$$
这是因为(4)对 G 一次。所有 $G-G^\circ$ 的条目以既刊四 mean/trace 恢复差返回；T_N、DeltaN 及 v* 的随动差则按有限幂差和实际有理差逐项返回。不能只代行值而固定住原 D、d、f。

## 6. 全部五个 P jet 的有限三角恢复

从(21)提取真实系数多项式
$$
\lambda(T)=\tau\mathcal V^*(T),\qquad
\mu(T)=\tau(q\,\mathcal V^*(T)),
$$
$$
X(T)=2h(\mathcal V_A^*-\mathcal V_B^*),\qquad
Y(T)=2k(\mathcal V_C^*-\mathcal V_D^*).
\tag{26}
$$
这些并非可任择的自由 jets；它们全部由同一组四个实际 rho_i 给出。四基分解为
$$
\mathcal V^*=\lambda1+\mu q+\frac Xh e_A+\frac Yk e_B.
$$
其常项准确是
$$
\lambda_0=\frac12,\quad \mu_0=\frac{\omega_*}{3},\quad
X_0=-\omega_*,\quad Y_0=\omega_*.
\tag{27}
$$

为避免与原其他 D 符号混淆，定义
$$
\mathscr D(T)=c_AX(T)^2-c_BY(T)^2,\qquad
\mathscr C(T)=c_AX(T)^3+c_BY(T)^3.
$$
完整 P 字面给
$$
\boxed{\Phi(T):=4P(\mathcal V^*(T))
=3\mathscr D(T)\mu(T)+\mathscr C(T).}
\tag{28}
$$
平移坐标 lambda 在这里字面消失，没有用 mean 商。

由(8)、(13)支付
$$
\mathscr D_0=E\omega_*^2\in R^\times.
\tag{29}
$$
只在有限截断环 $R[T]/(T^6)$ 写
$$
Z(T)=\frac{\mathscr D(T)-\mathscr D_0}{\mathscr D_0},\qquad
I_{\mathscr D}(T)=\frac1{\mathscr D_0}
\sum_{j=0}^5(-Z(T))^j.
$$
字面
$$
\mathscr D I_{\mathscr D}=1-Z^6,\qquad Z^6\in(T^6).
\tag{30}
$$
这里没有反整多项式 D、其 norm 或任何新头。

令
$$
\mu^\sharp(T)=\operatorname{rem}_{T^6}
\left(-\frac{\mathscr C I_{\mathscr D}}3\right),\qquad
R_j=\mu_j-\mu_j^\sharp,\quad 1\le j\le5.
\tag{31}
$$
常项 $R_0=0$。从(30)逐项得
$$
\boxed{
\Phi_j=3\mathscr D_0R_j+
3\sum_{a=1}^{j-1}\mathscr D_aR_{j-a},
\qquad 1\le j\le5.}
\tag{32}
$$
所以五个 Phi_j 与五个 R_j 生成相同普通理想。反向乘子由 j=1 到5逐项递推，唯一反演为 $3E\omega_*^2$。

例如令 $S_j=c_AX_j+c_BY_j$。前两条完整身份是
$$
\Phi_1=\omega_*^2(3E\mu_1+S_1),
$$
$$
\boxed{
\Phi_2-\frac{\mathscr D_1}{\mathscr D_0}\Phi_1
=3E\omega_*^2
\left[
\mu_2+\frac{S_2}{3E}
+\frac{2c_Ac_B(X_1+Y_1)^2}{3E^2\omega_*}
\right].}
\tag{33}
$$
第二式中的平方不能删；它也没有要求 $X_1+Y_1$ 非零。其余三条由同一个有限式(31)–(32)完全定义，保所有重数。

若在未取七值商的参数环书写这些逆，先用(13)为 omega* 提供逆的原误差；任意有限幂的误差由
$x^j-y^j=(x-y)\sum x^{j-1-r}y^r$
运输。也可整体清实际 $\mathscr D_0$ 幂，再用其原单位付款。没有把(13)误当裸环恒等1。

## 7. 三个 H jet 的无新头消元

将实际 G 写成总和二稿的块坐标
$$
G_{AB}=(t_G+1)/A,\qquad G_{CD}=(t_G-1)/B,
$$
$$
G_{\rm cross}=\mathcal P+\mathcal Qe_A+\mathcal Re_B
+16z_Ge_Ae_B.
$$
完整 N 在 $(1,q,e_A,e_B)$ 中的对称矩阵为
$$
\begin{pmatrix}
0&1&a_N&b_N\\
1&2t_G&c_N&d_N\\
a_N&c_N&e_N&f_N\\
b_N&d_N&f_N&g_N
\end{pmatrix},
$$
$$
\begin{aligned}
a_N&=(t_G+1)h/4+A\mathcal Q/16,&
b_N&=(t_G-1)k/4+B\mathcal R/16,\\
c_N&=a_N+(t_G+1)h/2,&
d_N&=-b_N-(t_G-1)k/2,\\
e_N&=A(\mathcal P+8)/16+2ha_N,&
g_N&=B(\mathcal P-8)/16+2kb_N,\\
f_N&=ABz_G.
\end{aligned}
\tag{34}
$$
(34)在实际 Gram 上是字面展开，不先施四 mean。比如
$N_G(1)=0$、
$\mathfrak n_G(1,q)=\tau(dq)/4=1$，
因为两内边的已定义差使 $\tau(dq)=4$。

令
$$
\alpha_N=a_N/h,\quad \beta_N=b_N/k,\quad
\gamma_N=c_N/h,\quad \delta_N=d_N/k,
$$
$$
\varepsilon_N=e_N/h^2,\quad
\varphi_N=f_N/(hk),\quad \psi_N=g_N/k^2,
$$
并定义
$$
\mathscr A=\alpha_NX+\beta_NY,\quad
\mathscr B=\gamma_NX+\delta_NY,\quad
\mathscr Q=\varepsilon_NX^2+2\varphi_NXY+\psi_NY^2.
$$
则全二次型精确是
$$
N_G(\mathcal V^*)=
2\lambda(\mu+\mathscr A)+2t_G\mu^2+2\mathscr B\mu+\mathscr Q.
\tag{35}
$$

定义新的有限多项式
$$
\mathscr K=3\mathscr D\mathscr A-\mathscr C,
$$
$$
\mathscr R=2t_G\mathscr C^2-6\mathscr D\mathscr C\mathscr B
+9\mathscr D^2\mathscr Q,
$$
$$
\boxed{\mathscr F=6\lambda\mathscr D\mathscr K+\mathscr R,}
\qquad
\mathscr Z=6\mathscr D(\lambda+\mathscr B)
+2t_G(3\mathscr D\mu-\mathscr C).
\tag{36}
$$
这些符号只属于本篇低 jet 转换，不是旧 K0、旧首一环境或已冻结 norm 的重命名。

直接乘开(28)、(35)，不取任何商，得到
$$
\boxed{
9\mathscr D^2N_G(\mathcal V^*)-\mathscr F
=\mathscr Z\,\Phi.}
\tag{37}
$$
核对时，lambda 项是
$6\mathscr D\lambda(3\mathscr D\mu+\mathscr C)$，
二次 mu 项是
$2t_G(3\mathscr D\mu-\mathscr C)(3\mathscr D\mu+\mathscr C)$，
B 项是
$6\mathscr D\mathscr B(3\mathscr D\mu+\mathscr C)$；
Q 项字面消去。故没有隐藏的 mean 误差或未付逆。

常项 $\Phi_0=0$，并由(14)有
$$
\mathscr F_0
=9\mathscr D_0^2N_G(v^*)
=9\mathscr D_0^2\frac{\omega_*}{T_N}F_7.
\tag{38}
$$
令 $\mathscr F_j=[T^j]\mathscr F$。取(37)的一至三阶系数，按阶数逐一解回
$$
N_j^*=
\frac{
\mathscr F_j+\sum_{a=0}^{j}\mathscr Z_a\Phi_{j-a}
-9\sum_{a=1}^{j}[\mathscr D^2]_aN_{j-a}^*
}{9\mathscr D_0^2}.
\tag{39}
$$
这是有限三步普通返回；常项由(38)付款。因此在保留 F7 和五个 Pjet 的同一原商内，三个新值
$\mathscr F_1,\mathscr F_2,\mathscr F_3$
与原三个 $N_1^*,N_2^*,N_3^*$ 普通等价。

## 8. 尚未付头及整零纤维明确保留

由总和二稿
$$
L_*=\frac13-\alpha_N+\beta_N,\qquad
N_G(v^*)=\omega_*L_*+\omega_*^2Q_*.
$$
(36)的常项给
$$
\mathscr K_0=3E\omega_*^3L_*.
\tag{40}
$$
因而若将每阶 lambda 系数看成待恢复坐标，$\mathscr F_j$ 的该一次头是
$$
6\mathscr D_0\mathscr K_0=18E^2\omega_*^5L_*.
\tag{41}
$$
本篇没有 L* 的单位证明，故绝不除(41)。整个 L*=0 面和它与三条 Fjet 的非约化交都保留。在该面上，F7 以旧 DeltaN、TN 单位只给 Q*=0 的普通来源；这不是该面排除。

这种保留也覆盖更高系数头消失、原极式在 w 有三重或更高自极接触、某个 rho 导数为零、以及权二次环境的全部根。没有从一般位置的一阶解法删掉任何这些纤维。

## 9. 精确的八值原接口与实际物理约束

在同一个七值/尺度/真实定义基环上，固定八个新必要值的次序为
$$
\boxed{
\Phi_1,\Phi_2,\Phi_3,\Phi_4,\Phi_5,\quad
\mathscr F_1,\mathscr F_2,\mathscr F_3.}
\tag{42}
$$
这是纯定义的原系数接口，没有任何预执行或有限域检验。

令 I0 为总和二稿用于恢复的原低源、完整 mean/trace、命名面与全部实际定义误差。将其中七值及同一 $M^3+T_N/2$ 按总和二稿双向运输，则本篇给准确的所选 jet 理想等式
$$
\begin{aligned}
I_0+(&[T]\mathcal P_{\rm phys},\ldots,[T^5]\mathcal P_{\rm phys},
[T]\mathcal H_{\rm phys},\ldots,[T^3]\mathcal H_{\rm phys})\\
={}&I_0+(\Phi_1,\ldots,\Phi_5,\mathscr F_1,\mathscr F_2,\mathscr F_3).
\end{aligned}
\tag{43}
$$
左侧均为同一原二十七系数的线性组合；右侧反向由(24)、(32)、(38)–(39)给出。等式在原已付单位图及其 ordinary 逆误差回填下成立，保全 nil。

(15)–(16)使右侧八值只含同一实际五点位置、权、归一 Gram/mean 参数及原旧单位比值。M 的三个根和 gamma_w 的实际幅度不出现在八值的定义中，但仍是完整原模型的变量。实际 G 与 K 配对、真实 Ui、不同支撑、各尺度和七值的原单位像一项不删。

尤其不能任择四个五次 rho 或独立的 X、Y、lambda jets 来解(42)。它们必须由固定 K 的四个实际极式同时给出。原剩余最高六至十五阶、H 四至十阶及全部原节点/mean仍保留；(43)不是完整临界理想的有限呈示或空性结论。

## 10. 两个零点射影图、原单位正乘和结论边界

若 w 在有限图，使用该实际局部参数的平移；若 w 在无穷远图，使用反向齐次代表。两图之间的局部参数变换首项为单位，向量代表的变化也是单位。有限 jet 系数由对应的有限三角矩阵互相运输；常项及低于 j 的费用均在(9)–(14)、(24)、(38)中保留。

原十六/十一齐次系数在任一完整图中通过同一 Sym15/Sym10 系数变换给(18)。需要清图分母时，使用实际已付图坐标/尺度的有限正幂；不能把某个 affine 系数直接称作原齐次系数。两个标准图一起覆盖所有 w，包括 infinity，不选择某一位置根。

每次有理替换都使用
$$
\frac A d-\frac{A_*}{d_*}
=\frac{d_*(A-A_*)-A_*(d-d_*)}{dd_*},
$$
每次乘积替换使用
$$
AB-A_*B_*=(A-A_*)B+A_*(B-B_*).
\tag{44}
$$
右侧 B 保真实未取商表达。所有 d、d* 只来自本图旧付款或(13)、(29)已经展示的普通逆来源。没有未知位置 norm、K0 头、L* 或 Q* 的逆。

综上，本篇把尚未使用的同一物理低系数压成明确八值：五个 Pjet 有旧单位头的有限三角恢复，三个 Hjet 有不倒未知头的有限普通转换。这是总和二整面上的新实际位置输入；没有启动计算，没有续任何冻结尾，也没有声称整个四邻、该面或普通 ISP 已完成。
