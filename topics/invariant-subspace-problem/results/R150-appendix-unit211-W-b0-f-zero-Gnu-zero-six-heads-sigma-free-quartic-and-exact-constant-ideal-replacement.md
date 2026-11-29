# 六个 Gν 一次头全零：五原 σ-free 四次的固定二次余式与精确常数理想替换

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**状态：完整纯代数证明，没有数学源执行。** 本篇把已有完整 singleton N/P 的五原 $\sigma$ 消去恒等式接到整个六头零模型。新增结论是四次的两个明确常数余式、完整普通九原加头来源，以及一个行列式为旧单位的常数生成元替换。未知常数理想及全部厚度保留；没有宣布它为单位理想，也没有续算已经冻结的同 $k$ 目标。

## 1. 范围、原环与无歧义记号

采用以下完整纯来源：

- [整 Gν 的四个 singleton N/P 与十二列原模型](R150-appendix-unit211-W-b0-f-zero-entire-Gnu-zero-four-complete-singleton-NP-and-twelve-column-original-model.md)；
- [六头全零的固定二次代数与常数理想平方](R150-appendix-unit211-W-b0-f-zero-Gnu-zero-all-six-linear-heads-fixed-quadratic-algebra-and-original-unit.md)；
- [完整 singleton N/P 的五原 σ 消去与四次](R150-appendix-unit211-W-b0-f-zero-full-singleton-NP-five-original-sigma-elimination-and-quartic.md)，原正文对象 ad34be89e02a220e0e20a0a1595dbce7826a238b。

系数域是 $\mathbf k=\mathbb Q$ 或 $\mathbb F_{1009}$。$\mathcal A$ 是上述正确 W 权图的同一个十八旧纯权单位环：
$$
u,e,k,Q,V_b,\delta,\ell,m,M,\Phi,\,
k+2,k+4,Q-2,T_0,A_*,J-Q,2u-1,P,
\tag{1}
$$
其中 $P=P_{02}$，$M=\delta\ell^2-m^2=4bc\delta$，$\kappa=uQ\ell/A_*$。各权式及其旧分母与来源页完全一致。

仍令
$$
\mu=2\lambda-3,\quad T=\kappa\mu,\quad
P_{\rm err}=3\{P(T+\ell)+T_0S+bc\Phi t\},
$$
$$
S=\frac{(1-u)T_0-\lambda P}{Q},\quad
G_\nu=M\sigma-u\mu(\kappa-\ell),\quad
\xi_0=\frac{u(\kappa-\ell)}{M},\quad
t_P=-\frac{P(T+\ell)+T_0S}{bc\Phi}.
\tag{2}
$$
九原理想 $I_9$ 由
$$
G_\nu,\ P_{\rm err},\ E_2,\ E_{3,c},\ NV,\
F_{Ne},F_{No},F_{Pe},F_{Po}
\tag{3}
$$
生成。按固定原纯权尺度清分母后，以下每一理想声明都同样有普通原分子版本。

为避免第三矩的 $A_3,B_3$ 与数组下标冲突，本篇把六行写作
$$
L_i=\alpha_i+\beta_i\nu,\qquad
i\in\{NV,3,Ne,No,Pe,Po\},
$$
$$
(\alpha_3,\beta_3)=(B_3,A_3),\qquad
\nu=\mu^{-1}.
\tag{4}
$$
二次环境是
$$
q=\nu^2+a\nu+\beta,\quad a=\frac45,\qquad
\beta=\frac{22}{175}+\frac27A_3.
\tag{5}
$$
六头理想、纯权基及常数理想分别为
$$
\mathfrak h=(\beta_{NV},A_3,\beta_{Ne},\beta_{No},
             \beta_{Pe},\beta_{Po}),
\quad R=\mathcal A/\mathfrak h,
$$
$$
\mathfrak c=(\overline\alpha_{NV},\overline B_3,
 \overline\alpha_{Ne},\overline\alpha_{No},
 \overline\alpha_{Pe},\overline\alpha_{Po})\subset R.
\tag{6}
$$
这始终是整个六头零商，没有选某个一次头补图。

已刊普通身份
$$
F_\mu:=22\mu^2+140\mu+175
=-70E_2+\frac{70(\sigma+\mu\xi_0)}{\ell}G_\nu
 -50\mu^2A_3
\tag{7}
$$
使 $\mu$ 在仅有 $I_9+\mathfrak h$ 的较大模型中可逆。因此这里不用先借完整物理图的 $\mu$ 或 $\sigma$ 单位。

## 2. 五个完整原来源及同点四次

令 $\gamma=m/\ell$，谱参数
$$
a_{\rm sp}=\frac{T+\ell}{\ell},\qquad
U_T=(T+\ell)\gamma^2+\delta(T-3\ell).
$$
使用同一个 $\rho^2=\delta$ 原代数中未减谱目标的完整 $N_o,P_e,P_o$，定义
$$
\begin{aligned}
C_{NP}={}&6\lambda\ell MP_e+2\lambda mMP_o
 +3mMa_{\rm sp}N_o-6\lambda\ell MPa_{\rm sp}^3\\
&+6\lambda P U_TD
 +8\lambda P\delta(T^3-\ell^2B_{3,\rm sp}),
\end{aligned}
\tag{8}
$$
其中
$$
D=\ell(2\lambda^2-2\lambda+1)-T^2,\qquad
B_{3,\rm sp}=4\lambda^3-6\lambda^2+3\lambda-1.
$$
$B_{3,\rm sp}$ 与 (4) 的一次余式常数 $B_3$ 是不同对象。

五原普通身份为
$$
\boxed{
C_{NP}=6\lambda\ell M F_{Pe}
 +2\lambda mM F_{Po}+3mMa_{\rm sp}F_{No}
 -6\lambda\ell P U_TE_2
 +8\lambda P\delta\ell^2E_{3,c}.}
\tag{9}
$$
它在全部 $\sigma$ 上成立，既不反演 $m,\lambda,\mu,D$，也不把独立范数拼成同根条件。谱分母可按原文的 $\ell^2C_{NP}$ 五分子身份完全清除。

再令
$$
\Pi(\lambda)=C_{NP}(\lambda,t_P).
$$
普通幂差商给
$$
C_{NP}(\lambda,t)-\Pi(\lambda)
=(t-t_P)Q_{t,C},
$$
故
$$
\Pi=C_{NP}-\frac{Q_{t,C}}{3bc\Phi}P_{\rm err}.
\tag{10}
$$
已刊全原次数论证给 $\deg_\lambda\Pi\le4$。定义其反齐次多项式
$$
\widehat\Pi(\nu)
=\mu^{-4}\Pi\!\left(\frac{\mu+3}{2}\right)
=\sum_{j=0}^{4}p_j\nu^j\in\mathcal A[\nu].
\tag{11}
$$
右边只定义四次的普通系数变换；没有给原环添加 $\mu$ 逆。若要把左边当作原变量等式，乘回 $\mu^4$ 即为普通身份。实际次数可以下降，全部 $p_j$ 包括零系数均保留。

## 3. 同一首一短除给完整未取商关系

令
$$
n=1+3\nu,\qquad
h=\nu+\frac{\kappa}{\ell},\qquad
\overline U=\kappa(\gamma^2+\delta)
              +\ell(\gamma^2-3\delta)\nu,
$$
$$
Q_3=\frac72\nu+\frac{16}{5}.
\tag{12}
$$
在同点 $t=t_P,\sigma=\mu\xi_0$，四个完整 N/P 缩放值均有已刊首一除法
$$
\mu^{-3}F_i^*=Q_iq+L_i,\qquad i=Ne,No,Pe,Po,
\tag{13}
$$
其中 $Q_i$ 至多 $\nu$ 一次。第三矩为
$$
\mu^{-3}E_{3,c}^*=L_3-Q_3q,\qquad
\mu^{-2}E_2^*=-\frac52q.
\tag{14}
$$

置
$$
m_{Pe}=3\ell M n,\quad
m_{Po}=mM n,\quad
m_{No}=3mM h,\quad
m_3=4P\delta\ell^2 n.
$$
由 (9) 每项按 $\mu^4$ 缩放，并代入 (13)–(14)，得到**未作任何头商**的恒等式
$$
\boxed{\widehat\Pi=Vq+
m_{Pe}L_{Pe}+m_{Po}L_{Po}+m_{No}L_{No}+m_3L_3,}
\tag{15}
$$
其中
$$
\boxed{
V=m_{Pe}Q_{Pe}+m_{Po}Q_{Po}+m_{No}Q_{No}
+\frac{15}{2}\ell Pn\overline U
-4P\delta\ell^2nQ_3.}
\tag{16}
$$
所有 $m_i$ 对 $\nu$ 至多一次，$V$ 至多二次。特别地，(15) 没有省略二矩或第三矩的 q 商，也没有只在某个 $\nu$ 根上成立。

## 4. 固定二次的两个常数余式

令
$$
q_*=\nu^2+\frac45\nu+\frac{22}{175},
\qquad a_*=\frac45,\quad \beta_*=\frac{22}{175}.
\tag{17}
$$
则 $q=q_*+2A_3/7$。按首一 $q_*$ 除法，在任意系数环上都有
$$
\nu^2\equiv-\frac45\nu-\frac{22}{175},
$$
$$
\nu^3\equiv\frac{18}{35}\nu+\frac{88}{875},
\qquad
\nu^4\equiv-\frac{272}{875}\nu-\frac{396}{6125}
\pmod{q_*}.
\tag{18}
$$
所以 $\widehat\Pi$ 的完整余式是
$$
\boxed{
R_0=p_0-\frac{22}{175}p_2+\frac{88}{875}p_3
                    -\frac{396}{6125}p_4,}
$$
$$
\boxed{
R_1=p_1-\frac45p_2+\frac{18}{35}p_3
                    -\frac{272}{875}p_4.}
\tag{19}
$$
这些等式保任意四次降头；没有只在一般首项非零处计算。

把四个 $m_i$ 写成 $a_i+b_i\nu$，并写
$$
V\equiv v_0+v_1\nu\pmod{q_*}.
$$
(15) 逐系数给**全权环上的准确恒等式**
$$
\boxed{
R_0=\sum_{i=Pe,Po,No,3}
 (a_i\alpha_i-\beta_*b_i\beta_i)
 +\frac27A_3v_0,}
$$
$$
\boxed{
R_1=\sum_{i=Pe,Po,No,3}
 \bigl[b_i\alpha_i+(a_i-a_*b_i)\beta_i\bigr]
 +\frac27A_3v_1.}
\tag{20}
$$
这里并未先令 $A_3$ 为零；最后两项是 $q$ 与 $q_*$ 的真实差。若
$V=V_2\nu^2+V_1\nu+V_0$，则
$v_0=V_0-\beta_*V_2$、$v_1=V_1-a_*V_2$，
没有额外除法。

## 5. 整六头零时的生成元替换

在 $R=\mathcal A/\mathfrak h$ 中，(20) 化为
$$
\boxed{
\overline R_0=
3\ell M\overline\alpha_{Pe}
+mM\overline\alpha_{Po}
+\frac{3mM\kappa}{\ell}\overline\alpha_{No}
+4P\delta\ell^2\overline B_3,}
\tag{21}
$$
$$
\overline R_1=
9\ell M\overline\alpha_{Pe}
+3mM\overline\alpha_{Po}
+3mM\overline\alpha_{No}
+12P\delta\ell^2\overline B_3.
$$
于是
$$
\boxed{
\overline R_1-3\overline R_0
=3mM\left(1-\frac{3\kappa}{\ell}\right)
 \overline\alpha_{No}.}
\tag{22}
$$

因为 $3\ell M$ 是旧单位，准确常数理想可改写为
$$
\boxed{
\mathfrak c=
(\overline\alpha_{NV},\overline B_3,
 \overline\alpha_{Ne},\overline\alpha_{No},
 \overline\alpha_{Po},\overline R_0)\subset R.}
\tag{23}
$$
证明是 (21) 两向求解 $\overline\alpha_{Pe}$。等价地，对常数向量按
$(NV,3,Ne,No,Po,Pe)$ 排序，前五个生成元不变，最后一个换成 $R_0$；
所得三角系数矩阵的行列式是 $3\ell M$，在整个 $R$ 中可逆。

这是整个常数理想的等式，不只是根式相等。$R_1$ 在 (23) 中已冗余，
但这依赖继续保留 $\alpha_{No}$。**没有反演
$1-3\kappa/\ell$，也没有据 (22) 把 $\alpha_{No}$ 删除。**
该因子的整零面和一切幂零厚度仍在 (23) 中。

作为相同结论的二次代数版本，在 $R[\nu]/q_*$ 内有
$$
\operatorname{Norm}(1+3\nu)
=1-\frac{12}{5}+\frac{198}{175}
=-\frac{47}{175},
$$
$$
(1+3\nu)^{-1}=\frac{245+525\nu}{47}.
\tag{24}
$$
故 (15) 在六头零后还可直接用 $\widehat\Pi$ 替换 Pe 那一完整行，
同时保留其它五行；这无需先借完整物理图的 $\lambda$ 单位。
(24) 针对整个二次代数，两根和基环厚度都保留，不取单个嵌入。

## 6. 两个常数余式的普通九原加头来源

(20) 还给出严格普通回返，不能把 $\nu$ 换元后的有理来源当作已经普通。

先将其第一式乘 $\mu^3$。对每一行有
$$
\mu^3\alpha_i=\mu^3L_i-\mu^2\beta_i.
\tag{25}
$$
原 Gν 稿已经逐条给出 $\mu^3L_i$ 的普通九原组合；它用
$t$ 的普通差商、$\xi$ 总次至多2的普通差商和 (7) 所对应的二矩 q 身份。
因此 (20)、(25) 直接得到
$$
\mu^3R_0\in I_9+\mathfrak h
\quad\text{于}\quad \mathcal A[\mu,\sigma,t].
\tag{26}
$$
全部头乘子都明确在 (20) 中，不能漏掉
$-\beta_*b_i\beta_i$ 或 $2A_3v_0/7$。
对第二式同理得到 $\mu^3R_1\in I_9+\mathfrak h$。

为去掉左端的 $\mu^3$，只用已经普通的 (7)。令
$$
\widehat\nu=-\frac{22\mu+140}{175}.
$$
有普通恒等式
$$
1-\mu\widehat\nu=\frac{F_\mu}{175},
$$
$$
1-(\mu\widehat\nu)^3
=\frac{F_\mu}{175}
 [1+\mu\widehat\nu+(\mu\widehat\nu)^2].
\tag{27}
$$
所以对 $j=0,1$，
$$
\boxed{
R_j=\widehat\nu^3(\mu^3R_j)
+\frac{F_\mu}{175}
 [1+\mu\widehat\nu+(\mu\widehat\nu)^2]R_j.}
\tag{28}
$$
把 (7) 与 (26) 的普通标签代入，(28) 给
$$
R_0,R_1\in I_9+\mathfrak h
$$
的完整普通九原加六头来源；所有分母仍仅为 (1) 与可逆有理常数。
没有引入新的 $\mu$ 逆、没有选谱根，也不调用任何同 k 的数值输出。

## 7. 保持完整代数与 Fitting 厚度

已刊六头模型的真实原商为
$$
(R/\mathfrak c)[z]/(z^2-42),\qquad z=35\nu+14.
\tag{29}
$$
以 (23) 代入 $\mathfrak c$ 后，(29) 是**同一个**原商：
其常数条件现在含有一个来自完全 $\sigma$-free 同点四次的 $R_0$，
仍保 NV、第三矩、Ne、No、Po 五个原常数条件。

完整十二列在 $R$ 上的 cokernel 为 $(R/\mathfrak c)^2$，因而
$$
\operatorname{Ann}_R=\mathfrak c,\qquad
\operatorname{Fitt}_{0,R}=\mathfrak c^2.
\tag{30}
$$
生成元替换不改变这两个理想；不能以只取某些必要子式替代 (30)，
更不能把 $\mathfrak c^2$ 与 $\mathfrak c$ 当成同一个方案结构。

本篇没有计算 $R_0$ 的实际权次数、因式或非零性，没有证明
$\mathfrak c=R$。新增的是完整五原四次通往六头零常数理想的明确桥、
两项普通余式、普通原回返，以及行列式为旧单位的精确替换。
它独立于 edaf 唯一执行的十二列/三十二子式记录及其未完成同 k 后尾；
没有续算该后尾，也没有重算其它已完成或已冻结的来源。
