# R150 NEW FIRST：共同 N2 的完整 Norm/adj 输入、全部 η 常数域与原重数、双曲率全二十来源 ordinary 返回

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。  
日期：2026-11-30 UTC。  
状态：**完整静态输入；本新目标数学执行 0 次。没有 import、AST、pilot、预因式或试目标。**

## 1. 真正新目标、既成边界及唯一资源

本输入只处理原 rank H5、全单位支撑 $3A+B+C$ 的准确条件图
$$
u=v=0.
$$
它使用原 $3+1+1$ Frobenius 代数及同一物理 $K$，不移入 $3+2$、rank H4、unit211 或其它支撑的条件单位。

旧 4110 的唯一实际程序已经完成：源 d8228a4ce40dc2ea5cbfe69d450e5575d4b6de57，在两个完整曲率块的泛 $\eta$ 六维环境中返回固定 $S^6$ 的普通证书；它清实际参数分母后只给必要覆盖，不是整个条件图排空。实际主登记 1dee825495fd7534e859ad3eeb65d712eb80a17a，run 46493665096 / job 142112650424。后继纯记录 ba0015214670c6389eb36a92040aba0151cd4d83 使用首块最终只有 7、8、9 三个 RAW 标签的准确身份，给整条件图共同 $C_{11}$ 必要性；原预登记两块积 $C_{22}$ 的机器历史仍保。

**本源码不调用、复算或重新生成旧泛 $\eta$ 的 $S^6$ 线性求解，不为索取 $C_{11}$ 系数而运行旧入口。** 既成结果只提供来源去重与边界。新的必要输入完全由下面这个不同且明确的原矩阵形成：

1. 共同真实 $n_7=\operatorname{NUM}(N_2)$ 在完整首一六维代数上的乘法矩阵。
2. 其有限 Laplace 行列式及完整 $\operatorname{adj}(M)e_0$。
3. 同一次运行内将该伴随身份经真实 $G,Q,H_{\rm model}$、二十 NUM/DEN 和 RAW 全部普通回返，形成新的必要多项式 $\mathfrak F(\eta)$。
4. 一次完整 $\mathbb Q$ 因式分解 $\mathfrak F$；每个不可约因子、原重数、两个完整曲率块、各二十源及一百二十列全部保。
5. 每个完整常数域中，每块仍只有字面目标 $S^6$。所有原模数 cofactor、实际 DEN、原重数和全积 ordinary 拼回均在同一调用内完成。

不预设 $\mathfrak F=C_{11}$，不根据次数、旧 hash 或某个预期因子筛选本次字段。允许 $\mathfrak F$ 含新的因子、额外重数或仅支持零的分量；它们均按本输入完整处理。

两个原曲率分量的固定次序仍为
$$
A_{\rm curve}=2,\qquad A_{\rm curve}=-6.
$$
每一个 $\eta$ 因子内部，**先形成两个完整一百二十列块，共二百四十列，才形成和测试任一 $S^6$ 目标**。秩达六不提前停止扫描；支持在某字段为零也不删除该字段或省略源列。

唯一资源：

- 一个 START 和一个绝对 $120$ 秒闹钟，包含 import、全部物理定义、Norm/adj、普通回返、一次完整因式分解、全部字段、原重数、DAG 和输出。
- 地址空间 $1$ GiB，外层 $135$ 秒。
- 根线程统一全文静审、登记和唯一执行。本稿作者不执行。
- 数学资源尾及尚未返回阶段按实际冻结；不换后端、幂、源序、支持、字段或资源补做。
- 非成员只是这个确切必要六维代数中固定目标未返回，不证明原物理解存在。仍在原预算内继续后面的预定字段，保其全部原重数。
- 实现错误如后续发生，根线程只可依真实执行历史决定后续；不把已经开始的数学称 parse-only。

下面保留原准确式号 (I2)–(I20) 与 (I29)–(I35)，新 Norm/字段公式另以 (N)、(F)、(T) 编号，避免与已刊来源混淆。

## 2. 已成原来源

本输入只接下列完整纯证明和原 ordinary 返回：

1. [原十五来源及首一六维环境](../results/R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-original-fifteen-source-recovery-and-monic-six-dimensional-environment.md)，blob **e75f291baea3e8b5fa317966a8672289845d81d4**。
2. [原三边覆盖与完整曲率厚度](../results/R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-original-base-edge-ideal-and-curvature-thickness-cover.md)，blob **1303ea2658629d83f2a7c34c532038f690034524**。
3. [完整第一 mean jet 单位](../results/R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-two-base-edges-zero-first-mean-jet-unit.md)，blob **36eab05e2886598a89f0c99e560df21c74dbe40b**。
4. [方差单位与精确曲率消去](../results/R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-two-base-edges-zero-variance-unit-and-exact-curvature-elimination.md)，blob **95964c60f4ba3a652e1b24ac677a140cf825f606**。
5. [三参数恢复与固定 Gram 关系](../results/R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-two-base-edges-zero-three-parameter-recovery-and-fixed-Gram-relations.md)，canonical blob **e85c16d55f074c1fcd04f81d8c80d75be76385d2**。
6. [完整 F 零面排除](../results/R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-two-base-edges-zero-entire-F-zero-ordinary-exclusion.md)，canonical blob **144d55cdfb5b639a89f4cceb51ead1a4a097cac9**。
7. [共同因子与完整高 jet 恢复](../results/R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-two-base-edges-zero-physical-common-factor-and-complete-higher-jet-recovery.md)，canonical blob **99f5308b1d1e53076b47d1c593aa6dcdd83b1d61**。
8. [节点线性退化整面排除](../results/R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-two-base-edges-zero-entire-node-linear-degeneracy-exclusion-and-three-parameter-recovery.md)，blob **93611be4b7c2a3b930cf295ef3bc682d52a3e3ec**；实际主提交 **1ca1e612eee73e21441b9544fbf6eb92c13fd16f**。
9. [完整一参数六维环境](../results/R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-two-base-edges-zero-node-separation-and-one-parameter-six-dimensional-environment.md)，blob **bf0e338bf1efd658cc44b98dc326f85ccc41df18**。
10. [无开根尺度运输及二十真实来源](../results/R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-two-base-edges-zero-unit-scale-transport-and-twenty-original-sources.md)，canonical blob **d053e3ab10650c11030987ac93d1ff96d0d0b165**。

旧未刊 **8eb8** 的 mean 短式不使用。原 $E_B,E_C$ 的 $-2\Lambda y,-2\Lambda yt$ 全部保留。

## 3. 初始六维代数：没有有限代数逆

源码先在 $\mathbb Q[\eta,U,Z]$ 的三变量有理表达中保存全部实际分子和分母。为定义初始关系，暂以 $P$ 为形式变量：
$$
q_\eta=2-3\eta,\qquad e_\eta=\eta-6P,
$$
$$
\begin{aligned}
a_3&=-12\eta^2q_\eta,\\
a_2&=-(12\eta^2+2\eta-2)e_\eta+4\eta q_\eta(2\eta-1),\\
a_1&=4\eta e_\eta(2\eta-1)-(\eta-1)q_\eta(\eta+2P),\\
a_0&=-\eta(\eta-1)e_\eta.
\end{aligned}
\tag{I2}
$$
定义
$$
F_\eta(P)=a_0^2-a_0a_2P+a_3a_1P^2-a_3^2P^3
=A_0+A_1P+A_2P^2+A_3P^3.
\tag{I3}
$$
全部系数在同一次运行中由该固定定义形成，不调用旧入口；完整常数头为 $A_0=\eta^4(\eta-1)^2$。只倒已付的 $\eta,\eta-1,2-3\eta$，不反 $A_3$。首一三次为
$$
G_\eta(U)=U^3+\frac{A_1}{A_0}U^2+\frac{A_2}{A_0}U+\frac{A_3}{A_0}.
\tag{I4}
$$
置
$$
\begin{aligned}
a_{00}&=-\eta^2(\eta-1),&a_{01}&=6\eta(\eta-1),\\
a_{20}&=-2\eta(18\eta^2-13\eta+3),&
a_{21}&=6(12\eta^2+2\eta-2),
\end{aligned}
$$
$$
T_\eta(U)=
\frac{a_{00}U^2+(a_{01}-a_{20})U-a_{21}}{a_3},
\qquad
Q_\eta(U,Z)=Z^2-T_\eta(U)Z+U.
\tag{I5}
$$
初始完整代数是
$$
\mathcal A_\eta=\mathbb Q(\eta)[U,Z]/(G_\eta,Q_\eta),
$$
按固定顺序使用整个基
$$
\boxed{1,\ U,\ U^2,\ Z,\ UZ,\ U^2Z.}
\tag{I6}
$$

在这个代数中**绝不倒 $U,Z$、某个根、某个首项或任何未知 Norm**。源层的 $B=1/Z,C=Z/U$ 只作为三变量有理表达保其实际 NUM/DEN；进入 (I6) 前先清实际分母。所有幂零和未知 $A_3=0$ 纤维仍在整个首一输入里。

## 4. 同源物理恢复与二十原来源

### 4.1 节点恢复，保两个三节点头的零面

在源层记
$$
B=Z^{-1},\quad C=Z/U,\quad P=BC=U^{-1},\quad S_0=B+C,
$$
$$
\alpha=1-2B,\quad\beta=1-2C,\quad a_B=1-3B,\quad a_C=1-3C,
$$
$$
R_B=\eta-6P+q_\eta B,\qquad R_C=\eta-6P+q_\eta C,
$$
$$
t=\frac{\beta R_C}{\alpha R_B},\quad
\Theta=a_C\beta-ta_B\alpha,\quad
g=\eta\alpha\beta,\quad\Lambda=g/t,
$$
$$
L_0=1-2B-2C+2BC,\qquad f=(g-L_0)/2.
\tag{I7}
$$
**没有反演 $a_B,a_C$。**

定义完整五行逆的分子
$$
P_* =3C\Lambda t^2-2C^3,\quad Q_* =3B\Lambda-2B^3,
$$
$$
R_*=-\Lambda(t^2-t)-4f(C-tB)+2C^2-2tB^2.
$$
实际两权取
$$
\boxed{
b=\frac{\beta P_*-ta_BR_*-t^2\beta Q_*}{\Theta},
\qquad
c=\frac{\alpha P_*-a_CR_*-t^2\alpha Q_*}{t\Theta}.}
\tag{I8}
$$
这是已刊五行逆的两条完整伴随式，分母仅已付 $t,\Theta$。源码实际核对
$$
a_Cb=P_*,\quad a_Bc=Q_*,\quad \alpha b-t\beta c=R_*.
$$
相容式由 $t\alpha R_B-\beta R_C=0$ 原封给出，不需要某个 $a_B,a_C$ 的逆。

再取
$$
q_y=\frac{\Lambda+\beta c+4fB-2B^2}{2},\quad
y=q_y/\Lambda,\quad a=1-b-c,
$$
$$
m=b+ct,\quad z=y-m,\quad d_*=b+ct^2,\quad V=y^2-d_*/2,
$$
$$
H=t-2y(1+t)+2y^2+d_*.
\tag{I9}
$$

### 4.2 无开根的实际尺度运输

原 $w,\ell$ 继续为旧单位。令 $\lambda_0=\ell/w$、
$\phi(\epsilon_{\rm old})=\lambda_0\epsilon_{\rm new}$。真实 trace 为
$$
\tau_{\rm new}=\tau_{\rm old}\circ\phi^{-1}
=(1-b-c,0,\Lambda;b;c),\qquad \Lambda=\kappa w^2/\ell^2.
$$
同一个物理 $K$ 的原列保在 $\mathcal X$ 内：
$$
G_{\rm new}=\ell^{-1}(\mathcal X S)^{\mathsf T}K(\mathcal X S),
\quad S=\operatorname{diag}(1,\lambda_0,\lambda_0^2,1,1).
$$
这里不任选新曲线、不把矩阵当另一个任意 Gram，不取 $\sqrt\ell$。
完整运输为
$$
D_{\rm new}=\ell^{-1}S D_{\rm old}S^{-1},\quad
d_{\rm new}=\phi(d_{\rm old})/\ell,\quad F_{\rm new}=F/\ell,
$$
$$
e_{\rm new}=\phi(e_{\rm old})/\ell^2,\qquad
E_{\rm new}=\phi(E_{\rm old})/\ell^2.
\tag{I10}
$$
物理第 $j$ 个 A 系数满足
$$
P^{\rm new}_{A,j}=\lambda_0^jP^{\rm old}_{A,j}/\ell^3,\qquad
N^{\rm new}_{A,j}=\lambda_0^jN^{\rm old}_{A,j}/\ell^3.
\tag{I11}
$$
mean 第 $j$ 坐标为 $\lambda_0^j/\ell^2$；simple 的 $P/N$ 和 mean 分别为 $\ell^{-3}$、$\ell^{-2}$。

### 4.3 全部原矩阵与原形式先成

原 $p$ 的完整 ordinary 返回给本条件图 $p=0$。定义
$$
q_*=\frac z\Lambda,\quad h_*=\frac{B-c}{\Lambda},\quad
j_*=\frac{C-b}{\Lambda},\quad
s_*=\frac{2(f-bB-cC+bc)}{\Lambda^2}.
$$
原五行的准确归一像是
$$
T_0=0,\quad T_1=(q_*\epsilon^2;1;t),\quad
T_2=(q_*\epsilon+s_*\epsilon^2;h_*;j_*),
$$
$$
T_B=(\epsilon+h_*\epsilon^2;0;1),\qquad
T_C=(t\epsilon+j_*\epsilon^2;1;0).
\tag{I12}
$$
原配对和完整算子为
$$
\tau(Z)=aZ_0+\Lambda Z_2+bZ_B+cZ_C,
$$
$$
DZ=T_0(aZ_0+\Lambda Z_2)+\Lambda Z_0T_2+\Lambda Z_1T_1
+bZ_BT_B+cZ_CT_C.
$$
源码实际先成
$$
d=D1,\quad e=aT_0^2+2\Lambda T_0T_2+\Lambda T_1^2+bT_B^2+cT_C^2,
\quad E=e-2Dd-2d^2+4fd,
$$
并实际核对
$$
d=\left(y\epsilon+\frac{2f-bB-cC}{\Lambda}\epsilon^2;B;C\right),
\qquad \tau d=2f,\quad\tau1=1.
$$
完整原形式没有缩成节点短式：
$$
P(X)=\frac12\tau X^3-\frac32\tau X\,\tau X^2+(\tau X)^3,
$$
$$
N(X)=\frac12\tau((d-f)X^2)-\tau X\,\tau(dX)
+f(\tau X)^2+\frac14\tau(XDX).
\tag{I13}
$$

二十个标签固定如下。

|序号|真实来源|
|---|---|
|0,1,2|$P_{A,0},P_{A,1},P_{A,2}$|
|3,4|$P_B,P_C$|
|5,6,7|$N_{A,0},N_{A,1},N_{A,2}$，含完整 $N(T_1)$|
|8,9|$N_B,N_C$|
|10,11,12|完整 $E_0,E_1,E_2$|
|13,14|完整 $E_B,E_C$|
|15|真正第三物理系数 $P_{A,3}$|
|16|真正第四物理系数 $P_{A,4}$|
|17|真正第三物理系数 $N_{A,3}$|
|18|第一条同曲率真 $K$ 关系|
|19|第二条同曲率真 $K$ 关系|

前十八项全部先从 (I12)–(I13) 形成；恰为零的来源也保原标签、NUM/DEN 和六列。没有把必要低组合替代 $N_B,N_C$ 自身。当前 $T_0=0$ 商中的三个高式分别为
$$
P(T_1),\qquad DP(T_1)[T_2],\qquad B_N(T_1,T_2).
$$
未取商的完整差见 §10；不是假设物理 germ 只有三阶。

### 4.4 两个完整原 K 分量

定义
$$
X=t(B-c)-(C-b),\quad Y=t(B-c)+(C-b),\quad
\mathcal D=bB+cC-bc,
$$
$$
\mathcal K_1=X^2-\rho z^2,\qquad
\mathcal K_2=2t(f-\mathcal D)-zY-kz^2.
\tag{I14}
$$
事前完整两块为

|次序|完整曲率分量|$\rho$|$k$|
|---|---|---|---|
|1|$A_{\rm curve}=2$|$961/36673$|$2491/2821$|
|2|$A_{\rm curve}=-6$|$52441/2905$|$-525937/72625$|

这些常数来自同原 $K$ 的全位置/尺度比例；两个 simple 点的整个二次分量都保留，没有挑根。两块前十八项共用同一已形成值，但二十标签及各一百二十列分别返回；共享精确值不省第二块的真实标签。

## 5. 固定支持及实际分母付款

$S$ 是下表二十一项三变量有理表达的**实际约分分子**按顺序的字面乘积。没有预因式或按结果挑支持；即使有公共因子也不另试更小支持。

|次序|旧单位表达|准确付款|
|---|---|---|
|1–3|$\eta,\eta-1,2-3\eta$|bf0e 完整普通零面排除|
|4–5|$U,Z$|实际 $1/(BC),1/B$；$B,C$ 已付|
|6–7|$\alpha,\beta$|bf0e 完整节点组合|
|8|$B-C$|bf0e 整节点相等面排除|
|9–10|$R_B,R_C$|bf0e 单位差及完整 $\mathcal L$|
|11–12|$t,t-1$|e85c 原 $r/w$ 与整等值面排除|
|13|$\Theta$|93611 完整节点 ordinary 退化面排除|
|14|$\Lambda$|原 $\kappa w^2/\ell^2$|
|15|$f$|144d 整 $F=0$ 普通排除|
|16–17|$b,c$|原两个 simple 权|
|18|$y$|原 $\nu/w$|
|19|$z$|原 $\kappa q/w$|
|20|$V$|原方差 $\mathcal V_1/w^2$|
|21|$H$|e85c 真第四最高恢复头|

各项分母先只相对于此前已加入的单位分子作逐次 gcd 和准确整除。每次实际保
$$
d=g\,d_{\rm next},\qquad f_i=g\,q_i,
\tag{I15}
$$
直到剩下非零有理常数。源码保完整实际 $g,d_{\rm next},q_i$，不只保 profile。若分母不能这样付款，立即报准确失败，不反未知量。

全部物理定义、四十原来源分母、模型回填分母也按同一支持返回。它们没有在自由六维代数中求逆。$S$ 允许在初始整个六维代数中为零因子；这正是保全部纤维的必要部分。

最终纯参数只允许剥除预先已付的
$$
\eta(\eta-1)(2-3\eta)
\tag{I16}
$$
的实际 gcd 因子。没有以 $U/Z$、其它支持的 Norm 或未知首项支付新纯 $\eta$ 因子。

## 6. 两条模型关系确实回同一 NB/NC

此部分先在完整三变量源层成立，随后才进入自由六维商。

令 $Z_\eta(X)=a_3X^3+a_2X^2+a_1X+a_0$，其中 (I2) 在 $P=1/U$ 评估。由于 (I7)–(I8) 是完整五行的精确恢复，源码实际返回
$$
Z_\eta(B)=\frac{4ta_BR_B}{\alpha\beta^2}N_B,\qquad
Z_\eta(C)=\frac{4a_CR_C}{t\alpha^2\beta}N_C.
\tag{I17}
$$
同时实际核对完整 $P_B,P_C,E_B,E_C$ 为恢复零式；没有凭 low table 替代原 $N$。

记右两式为 $Z_B,Z_C$，定义
$$
R_1=\frac{Z_B-Z_C}{B-C},\qquad R_0=Z_B-BR_1.
$$
源码核对
$$
R_1=a_3((B+C)^2-P)+a_2(B+C)+a_1,
\qquad R_0=a_0-P(a_3(B+C)+a_2),
$$
$$
F_\eta(P)=a_3P^2R_1+(a_3(B+C)P+a_0)R_0,
$$
$$
G_\eta(U)=\frac{U^3}{A_0}F_\eta(P),\qquad
Q_\eta(U,Z)=-\frac{U^2Z}{a_3}R_0.
\tag{I18}
$$
因此得到二十维原 RAW 标签 $g_i,q_i$，非零项只可能在 8、9，且两块都实际核对
$$
G_\eta=\sum_{i=0}^{19}g_i\,{\rm RAW}_i,\qquad
Q_\eta=\sum_{i=0}^{19}q_i\,{\rm RAW}_i.
\tag{I19}
$$

设每个真实来源的实际约分对为 $\mathrm{RAW}_i=n_i/d_i$。对 $g_i/d_i,q_i/d_i$ 的全部实际分母取真正最小公倍数 $H_{\rm model}$，先按 (I15) 付款。继而实际返回
$$
\boxed{
H_{\rm model}G_\eta=\sum_i \widetilde g_i n_i,\qquad
H_{\rm model}Q_\eta=\sum_i \widetilde q_i n_i,}
\tag{I20}
$$
$\widetilde g_i,\widetilde q_i$ 是真实三变量多项式，不只是余式或 hash。全部二十标签包括零项都保；第二曲率块再核其实际 NUM。$H_{\rm model}$ 没有被假定为新单位，其旧支持整除证明全部保留。


## 7. 新共同 N2 Norm：完整六列、无除法伴随与原 ordinary 必要式

本节的 $\mathfrak F(\eta)$ 与 (I3) 的形式三次 $F_\eta(P)$ 是不同对象；代码分别使用 FETA 和 F_SYMBOL，不混用。

### 7.1 准确乘法矩阵

设 (I6) 的六基依次为 $e_0,\ldots,e_5$。取已经从完整原 $N$ 形成的
$$
n_7=\operatorname{NUM}(N_{A,2}),\qquad
d_7=\operatorname{DEN}(N_{A,2}).
$$
源码先核两个曲率块的这两个完整多项式逐字数学相同。每个 $n_7e_j$ 只按首一 $Q,G$ 除法，实际返回
$$
n_7e_j=\sum_{i=0}^5M_{ij}e_i+g_jG_\eta+q_jQ_\eta,
\qquad 0\le j\le5.
\tag{N1}
$$
所有 $M_{ij}\in\mathbb Q(\eta)$、完整 $g_j,q_j\in\mathbb Q(\eta)[U,Z]$ 和输入多项式都保在运行内；六列全部普通等式逐项核对。这里只形成 N2 的六列，**没有重建旧泛 $\eta$ 的二百四十列或旧目标成员判定**。

旧实际 4110 返回的 pivot/solution 列为 42–47，准确是同一 N2 的整个六基，因此已知这六列在 $\mathbb Q(\eta)$ 上满秩。这只说明新 Norm 输入不是猜选的零矩阵；本次仍实际形成全部 (N1)，独立返回下面的矩阵身份，不读取旧解或旧分母。

### 7.2 固定有限 Laplace 公式，无 Norm 逆

对相同长的行列索引集递归定义
$$
\det M[I,J]
=\sum_{j\in J}(-1)^{\operatorname{pos}(j)}
M_{I_0j}\det M[I\setminus I_0,J\setminus j],
\qquad\det M[\varnothing,\varnothing]=1.
\tag{N2}
$$
每个子式按索引缓存完整值及全部实际项。它不选择 pivot，不反任何子式或 Norm。

定义
$$
\mathcal D=\det M,\qquad
a_j=(-1)^j\det M[\{1,\ldots,5\},\{0,\ldots,5\}\setminus\{j\}].
$$
源码完整核对六个等式
$$
\boxed{M(a_0,\ldots,a_5)^T=\mathcal D\,e_0.}
\tag{N3}
$$
$\mathcal D=0$ 若实际发生，准确报此新输入失败；不改用另一个原源或另一个目标。没有将 $\mathcal D^{-1}$ 用作物理单位。

取
$$
A_{\rm adj}=\sum_j a_je_j,\quad
R_G=\sum_j a_jg_j,\quad R_Q=\sum_j a_jq_j.
$$
(N1)–(N3) 字面给
$$
\boxed{n_7A_{\rm adj}-R_GG_\eta-R_QQ_\eta=\mathcal D.}
\tag{N4}
$$
这条完整三变量有理等式在本次实际展开核对，不只记录 determinant profile。

### 7.3 同源模型及全部实际 DEN 回填

将 (N4) 乘 (I20) 的真实旧单位 $H_{\rm model}$：
$$
H_{\rm model}\mathcal D=\sum_{i=0}^{19}
\left(H_{\rm model}A_{\rm adj}\mathbf1_{i=7}
-R_G\widetilde g_i-R_Q\widetilde q_i\right)n_i.
\tag{N5}
$$
再逐项乘实际 $d_i$，用真实 $n_i=d_i{\rm RAW}_i$。记所得 RAW 乘数为 $R_i$。本次实际展开核对
$$
\sum_iR_i{\rm RAW}_i=H_{\rm model}\mathcal D.
\tag{N6}
$$
全部二十标签包括零项都保。代码还明确核对 $i\notin\{7,8,9\}$ 时 $R_i=0$。这是实际乘数恒等式，不由两个结果 hash 相等推得。因此本节 Norm 必要式本身不依赖两条附加曲率常数。

写 $\mathcal D=N_{\mathcal D}/d_{\mathcal D}$ 为实际约分对。对 (N6) 所有 $R_i$ 的实际纯 $\eta$ 分母取真实 lcm $E_{\rm norm}$，逐项保准确商。于是完整多项式标签
$$
O_i=d_{\mathcal D}E_{\rm norm}R_i
$$
满足本次实际展开返回
$$
\sum_iO_i{\rm RAW}_i
=E_{\rm norm}H_{\rm model}N_{\mathcal D}.
\tag{N7}
$$
所有 Norm/adj 系数及这里的分母只由首一关系的已付 $\eta,\eta-1,2-3\eta$ 产生；程序仍逐个作准确付款，不仅凭类型假设。

仅以 (I16) 逐次实际 gcd/准确整除剥除 $N_{\mathcal D}$，然后除非零有理最高系数使余式首一：
$$
N_{\mathcal D}=K_{\rm norm}\ell_{\rm norm}\mathfrak F(\eta),
\qquad
U_{\rm norm}=E_{\rm norm}H_{\rm model}K_{\rm norm}\ell_{\rm norm}.
$$
本次最后明确返回
$$
\boxed{\sum_{i=0}^{19}O_i{\rm RAW}_i
=U_{\rm norm}\mathfrak F(\eta).}
\tag{N8}
$$
$U_{\rm norm}$ 的每个因子都有实际旧支持付款，$\mathfrak F$ 的未知因子一概不倒。若 $\mathfrak F$ 恰为非零常数，这条实际 ordinary 返回本身即足以闭该条件图；否则完整进入下一节的所有字段。它不被预设为旧 $C_{11}$。

## 8. 完整 η 因式、整个常数域、双块全 240 列与唯一 S⁶

### 8.1 一次完整 QQ 因式分解

由新实际 (N8) 形成
$$
\mathfrak F(\eta)=c_{\rm fac}\prod_{j=1}^s\phi_j(\eta)^{m_j}.
\tag{F1}
$$
一次完整 $\mathbb Q$ 分解后，固定排序为次数在先、再按完整升幂有理系数字符串的字典序。每个 $\phi_j$ 首一不可约，原重数 $m_j\ge1$ 保留。全部原乘积实际乘回 $\mathfrak F$。

不先筛 $\eta$ 的某个值、不选复根或实根、不选嵌入，不以支持零筛字段，不平方自由化，不预设次数或重数。这里只能剥除 (N8) 前已经准确返回的 (I16) 因子；所有其它因子仍在 (F1)。

若完整 $\mathfrak F$、全部因子和原重数的精确有理系数表 JSON 不超过 16384 bytes，则一次全部输出，便于后续复用；超过固定上限则只输出完整 profiles 和明确缺省原因，不打印任意系数子集冒充完整输入。

### 8.2 整个常数域，实际物理分母不求逆

每个因子独立使用
$$
K_j=\mathbb Q[\eta]/(\phi_j),\qquad
\mathcal A_j=K_j[U,Z]/(\overline G_\eta,\overline Q_\eta).
\tag{F2}
$$
这保整个 $K_j$ 及整个自由六维代数，未选根。$\mathfrak F$ 与 (I16) 已互素，故首一关系的纯参数系数分母在 $K_j$ 中合法；程序仍以全 Euclid 等式实际返回每一个用到的系数逆：
$$
a(\eta)a^{-1}(\eta)+b(\eta)\phi_j(\eta)=1.
\tag{F3}
$$
完整 Euclid 过程、逆的多项式代表和模数 cofactor 都保留。**这仅是常数域系数运算，不把任何 $U/Z$ 多项式、物理 DEN、$H_{\rm model}$、支持、未知 Norm 或有限代数元素当成单位。**

每个字段在任何目标前实际形成：

- 两块二十来源的全部 40 个 NUM 及全部 40 个实际 DEN，共 80 个模数返回。
- 全部 21 个固定支持因子的模数返回。
- $G_\eta,Q_\eta,H_{\rm model}$ 的三个完整模数返回。

因此每个字段先有准确 **104** 个输入级模数 cofactor。每条是原完整多项式或纯参数系数有理多项式的身份
$$
f=\widehat{\bar f}+\phi_j C_f.
\tag{F4}
$$
实际 DEN 可以在 $\mathcal A_j$ 中为零因子或零，仍只作为原多项式保留；不逆它、不删除该字段。源层普通单位性通过后面的支持目标及完整 DEN 回乘处理。

### 8.3 固定双块列序与全部模数误差

每块按来源 $0,\ldots,19$，每源按整个基 (I6) 形成
$$
n_i,\ Un_i,\ U^2n_i,\ Zn_i,\ UZn_i,\ U^2Zn_i.
\tag{F5}
$$
两块的全部 240 列先形成并返回，才开始任一块的目标。

字段内仍只按 $Z^2$、$U^3$ 两个首一关系降次。将系数的整个 $K_j$ 代表提升回 $\mathbb Q[\eta]$ 后，每一实际列返回
$$
F=r+gG_\eta+qQ_\eta+\phi_jh.
\tag{F6}
$$
这里完整 $r,g,q,h$ 都保存为实际 CP 多项式，CP 只允许已付纯 $\eta$ 分母。$h$ 不是存在性符号：程序将 $F-r-gG-qQ$ 的实际分子准确除以 $\phi_j$，并乘回核对。

支持的每次乘法也保同一规则。若
$$
A=r_A+Gg_A+Qq_A+\phi h_A,\quad
B=r_B+Gg_B+Qq_B+\phi h_B
$$
而 $r_Ar_B=r+Gg_0+Qq_0+\phi h_0$ 是实际局部展开返回，则
$$
\begin{aligned}
g_{AB}&=g_0+g_AB+r_Ag_B,\\
q_{AB}&=q_0+q_AB+r_Aq_B,\\
h_{AB}&=h_0+h_AB+r_Ah_B.
\end{aligned}
\tag{F7}
$$
有限 DAG 保存全部完整 CP 叶、父结点和规则；不是只存 profile/hash 后丢弃 quotient。

### 8.4 唯一目标和完整固定扫描

两个块都齐列后，以 (F7) 形成同一个字面支持乘积及唯一
$$
\boxed{S^6.}
\tag{F8}
$$
没有更小幂试探，没有补一个幂，也没有因支持在字段里为零而省略列形成。

理想的系数域列空间正是 (F5) 的全 120 列空间，因为任意有限代数乘数都在六基中展开。对任何源商，长度最多六。若局部化于 $S$ 后为空，$S$ 在该有限商中幂零；其严格下降像链长度至多六，所以 $S^6=0$。反向由 $S^6=0$ 可知 $S$ 局部化为空。故固定六次目标保完整幂零厚度，并非只检查 reduced 点。

程序不预设当前必要商为空。每块按固定列序完整扫描全部 120 列，pivot 取当前余列最早非零坐标；所有除法仅在 $K_j$。即使达到 rank 6 也继续全扫描。每个依赖列、pivot 和目标还原都保原 120 列稀疏标签，并实际回代六坐标。

若余量非零，该整因子连原重数在该块保为 open；在同一预算内继续另一个已形成块和后面的固定因子，不换目标。若支持余式为零，仍在全部列已形成且扫描后，以同一个目标的零六坐标及完整 (F6)–(F7) 返回普通证书，不额外开目标。

## 9. 字段 ordinary base、原重数、全积与 Norm 的完整拼接

### 9.1 同一次返回全部 NUM、实际 DEN 与原 RAW

成员时将全 120 标签提升为
$$
L_i=\sum_{j=0}^5\widehat\lambda_{ij}e_j.
$$
字段六坐标等式的提升误差也实际除以 $\phi$；结合 (F6)–(F7) 得完整 ordinary 恒等式
$$
S^6=\sum_iL_i n_i+R_GG_\eta+R_QQ_\eta+\phi R_\phi.
\tag{T1}
$$
其 $R_\phi$ 包括目标 cofactor、全部列 cofactor，以及“提升后六坐标差”的准确 $\phi$ 商；不能仅以字段余式为零省去最后一项。

乘实际 $H_{\rm model}$ 并用 (I20)：
$$
H_{\rm model}S^6
=\sum_i\left(H_{\rm model}L_i+R_G\widetilde g_i+R_Q\widetilde q_i\right)n_i
+H_{\rm model}R_\phi\phi.
\tag{T2}
$$
每个 $n_i=d_i{\rm RAW}_i$ 使用其**实际完整二变量 $U,Z$ 分母多项式**，不以模型或某个低源的分母替代。

对所有 RAW 标签及 $\phi$ cofactor 的有限 DAG 逐叶返回真实纯 $\eta$ 分母：叶保原分母，加法取实际 lcm 并保两准确缩放商，乘法保实际分母乘积。全 lcm 为 $E_{\phi,\pm}$，程序逐项证明它只含 (I16) 的已付因子。系数域求逆提升到 $\mathbb Q[\eta]$ 后不引入新的物理参数逆。

得到
$$
\boxed{
T_{\phi,\pm}:=U_{\phi,\pm}S^6
=\sum_{i=0}^{19}A_{\phi,\pm,i}{\rm RAW}_{\pm,i}
+B_{\phi,\pm}\phi,}
\tag{T3}
$$
$$
U_{\phi,\pm}=E_{\phi,\pm}H_{\rm model}.
$$
每个 $A_{\phi,\pm,i}$ 和 $B_{\phi,\pm}$ 都是完整有限普通多项式 DAG，零标签也保。$U_{\phi,\pm}$ 的旧支持付款实际返回。

**本次 Norm base (N4)–(N8) 与每个局部 (F4)/(F6)/(F7) 等式实际展开核对；高次全局支持和 (T3) 保完整有限 ordinary DAG。** 不把后者写成“巨大最终乘数已全局展开”。所有实际 CP 值、Euclid 商、模数 cofactor 和 DAG 叶均保在运行内，输出只作 bounded profiles。

### 9.2 原重数由完整差幂保留

对 (F1) 中原重数 $m$，不把字段成功当成厚化自动完成。字面定义
$$
\mathcal G_m=\sum_{\ell=0}^{m-1}
T_{\phi,\pm}^{\,m-1-\ell}(B_{\phi,\pm}\phi)^\ell.
$$
(T3) 给完整普通身份
$$
\boxed{
T_{\phi,\pm}^{\,m}
=\sum_i A_{\phi,\pm,i}\mathcal G_m\,{\rm RAW}_{\pm,i}
+B_{\phi,\pm}^{\,m}\phi^m.}
\tag{T4}
$$
支持指数准确为 $6m$；原 $\phi^m$ 和其 cofactor 真正生成。没有平方自由化或只挑一个共轭。

### 9.3 所有已完成因子的普通累积

对每个曲率块独立初始化空积身份 $1=0+1\cdot1$。若已有
$$
T_{\rm old}=\sum_iA_i{\rm RAW}_i+B_{\rm old}C_{\rm old}
$$
和下个原重数完整身份
$$
T_{\rm new}=\sum_iA'_i{\rm RAW}_i+B_{\rm new}\phi^m,
$$
准确更新
$$
\begin{aligned}
T_{\rm old}T_{\rm new}
={}&\sum_i\left(T_{\rm new}A_i+B_{\rm old}C_{\rm old}A'_i\right){\rm RAW}_i\\
&+B_{\rm old}B_{\rm new}C_{\rm old}\phi^m.
\end{aligned}
\tag{T5}
$$
实际保完整 $C_{\rm closed}$ 多项式及全部二十 multiplier DAG，不只保其次数。未成员字段以完整 $\phi^m$ 留在 $C_{\rm open}$。完整乘积每次乘回，最终实际核
$$
\mathfrak F=c_{\rm fac}C_{\rm closed}C_{\rm open}.
\tag{T6}
$$
资源中止前未返回的 base、重数或累积都不能作为已完成因子。

### 9.4 新 Norm 必要式与全字段结果相接

每块全流程结束后，(T5) 写成
$$
T_{\rm acc}=\sum_iL_i{\rm RAW}_i+B_{\rm acc}C_{\rm closed}.
$$
乘 $U_{\rm norm}c_{\rm fac}C_{\rm open}$，用 (N8)、(T6)，得到字面 ordinary 终端
$$
\boxed{
U_{\rm norm}c_{\rm fac}C_{\rm open}T_{\rm acc}
=\sum_i\left(
U_{\rm norm}c_{\rm fac}C_{\rm open}L_i+B_{\rm acc}O_i
\right){\rm RAW}_i.}
\tag{T7}
$$
$T_{\rm acc}$ 是已付单位乘 $S^{6\sum_{\rm closed}m_j}$；所有付款按 (I15)、完整实际商和下节原误差执行。故每块准确得到必要 $C_{\rm open}$。只有该块 $C_{\rm open}=1$ 才是整块 ordinary 排空。

这里没有重跑旧 generic $S^6$ 求解，没有借旧 $C_{11}$ 因子，没有通过未知 Norm 倒数省略任何参数面。

## 10. 从规范源回完整原环的误差规则

### 10.1 p、u、v 与高物理系数

未取 $p,u,v$ 商时，
$$
p=\frac{P_2-(d_2-3m_0/\kappa)P_1/\nu}{3\kappa\mathcal V_1}
\quad\bmod (u,v)
$$
是既成普通返回，不只点集陈述。

标准对称三次极式给
$$
P_{A,3}-P(T_1)
=3P^{[3]}(T_0,T_0,T_3)+6P^{[3]}(T_0,T_1,T_2),
$$
$$
\begin{aligned}
P_{A,4}-DP(T_1)[T_2]
={}&3P^{[3]}(T_0,T_0,T_4)
+6P^{[3]}(T_0,T_1,T_3)\\
&+3P^{[3]}(T_0,T_2,T_2),
\end{aligned}
$$
$$
N_{A,3}-B_N(T_1,T_2)=B_N(T_0,T_3).
\tag{I29}
$$
还保实际 $T_1,T_2,D,d,F$ 减其同时 $\sigma(p=u=v=0)$ 评估的全部差。不能只列含 $T_0$ 项而漏真实 $p$ 费。

### 10.2 五节点逆与 t、f 的误差

真实五行矩阵为
$$
M=
\begin{pmatrix}
-3B&0&a_B&0&0\\
-3Ct^2&a_C&0&0&0\\
-t&0&0&2&0\\
1&0&\beta&4B&-2\\
t^2&\alpha&0&4C&-2t
\end{pmatrix},\quad\det M=-4t\Theta.
$$
这里先保持同一个尚未替换的原 $t$。准确记
$$
h(B,C)=(2B^3,2C^3,L_0,-2B^2,-2C^2)^T,\qquad
U_{{\rm node},*}(t)=-M(t)^{-1}h(B,C).
$$
于是对原向量 $U_{\rm node}=(\Lambda,b,c,f,q_y)^T$，字面身份是
$$
M(t)\bigl(U_{\rm node}-U_{{\rm node},*}(t)\bigr)
=(2P_B,2P_C,D_0,E_B,E_C)^T=:\mathcal F_{\rm node}.
\tag{I30}
$$
只有随后才作 $t\longmapsto t_*$。程序所用节点 $U_{{\rm node},*}(t_*)$ 与原 $M(t)$ 的完整差准确为
$$
\begin{aligned}
M(t)\bigl(U_{\rm node}-U_{{\rm node},*}(t_*)\bigr)
={}&\mathcal F_{\rm node}\\
&+\bigl(M(t_*)-M(t)\bigr)U_{{\rm node},*}(t_*)
+\bigl(h(B,C)-h(B,C)\bigr).
\end{aligned}
\tag{I30a}
$$
最后一项为零，因为这里 $h$ 不依赖 $t$。矩阵差的每项由 $t_*-t$ 的有限幂差给出，再用 (I32) 回原 $\mathcal L$；也可直接按 (I33)–(I34) 运输 $-M(t)^{-1}h$。不能把程序在 $t_*$ 的节点直接塞进 (I30) 而丢这项。$\Theta,t$ 的 ordinary 付款保留，不反任一 $a_B,a_C$。

$D_0$ 本身是原来源：
$$
bcD_0=bP_B+cP_C+\frac{bB E_B+cC E_C}{2}
-2(bN_B+cN_C)+\Lambda N-\Lambda yE,
$$
$$
E=2fy-(bB+ctC),\qquad
N=bB+ct^2C-2y(bB+ctC)+2fV+bct.
\tag{I31}
$$
$E,N$ 分别是原 $E_1,N_2$ 的准确旧单位倍数。

bf0e 给
$$
t-t_*=\frac{\mathcal L}{\alpha R_B},\qquad
f-\frac{\Lambda t-L_0}{2}=\frac{D_0}{2}.
\tag{I32}
$$
$\mathcal L$ 是同原 $P_B,P_C,E_B,E_C,D_0$ 的已列普通组合。先恢复 $t$、再恢复五节点，差都回原标签；不能因程序直接用 (I7)–(I8) 就丢误差。

### 10.3 对任意实际 DAG 叶的字面回填

多项式叶按固定坐标次序逐一替换，每个幂差用
$$
X^j-Y^j=(X-Y)\sum_{i=0}^{j-1}X^{j-1-i}Y^i.
\tag{I33}
$$
实际有理叶用
$$
\frac A d-\frac{A_*}{d_*}
=\frac{d_*(A-A_*)-A_*(d-d_*)}{dd_*}.
\tag{I34}
$$
分母由实际旧支持整除链付款。加法加两项误差，乘法用
$$
AB-A_*B_*=(A-A_*)B+A_*(B-B_*).
\tag{I35}
$$
每个 DAG 有限、每个叶实际保留，故 (I29)–(I35) 是对已成 RAW 乘数的有限普通返回算法，不需要新的数学执行或泛域闭包。

最后用 (I10)–(I11) 真实尺度乘回原源；原 $\gamma,L,K$ 仍在同一物理表达，未选 $\sqrt\ell$。两条真 $K$ 只在各自完整曲率分量用 e85c 比例回填，其余零头和 simple 二次厚度全保。


## 11. 普通单位取消、两曲率及准确完成范围

### 11.1 只取消实际已付单位

所有 field/Norm 清算因子均有实际逐次商 (I15)。若旧 ordinary 证书为
$$
1=fv_f+E_f,\qquad E_f\in I+(u,v)
$$
且本次实际返回 $f=gq$，则
$$
1=g(qv_f)+E_f.
\tag{T8}
$$
有限积用
$$
1-\prod_jg_jv_j
=\sum_j(1-g_jv_j)\prod_{i<j}g_iv_i.
\tag{T9}
$$
这明确给 $H_{\rm model}$、$S$、Norm 实际旧单位因子及字段的纯参数清算因子的普通逆来源。没有从相同谱、一般位置、点集非零或未知 Norm 推出付款。

本次最终计算层是 (T7) 的完整有限 ordinary DAG；(I29)–(I35)、(T8)–(T9) 是已刊来源上的有限原环回填。输出明确区分这两层，不以一个 True 旗标冒称本次重新展开了全部旧单位或未规范物理 $K$ 的原多项式。

### 11.2 保两完整曲率与原厚度

所有字段结束后分别得到
$$
C_{{\rm open},+}(\eta)\in I+(u,v,A_{\rm curve}-2),
$$
$$
C_{{\rm open},-}(\eta)\in I+(u,v,A_{\rm curve}+6)
\tag{T10}
$$
的普通返回，零/未成员字段已带原 $\phi^m$ 留在各自的 $C_{\rm open}$。两个完整分量的原恢复来自同一实际 $K$，没有更换物理输入。

既成原曲率关系及其 nil 回填给两因子乘积，差为 8；因此整条件图的合法必要覆盖是
$$
\boxed{
C_{{\rm open},+}(\eta)C_{{\rm open},-}(\eta)\in I+(u,v).}
\tag{T11}
$$
不因为两个输出 profile 相同就把重数削掉，也不把两个 reduced 点等同完整原分量。既成的 simple 点交换、二次代数和原 $p$ 误差按 §10 保全。

只有两个完整块的最终 $C_{\rm open}$ 均为 1，才可由本次实际 ordinary 返回宣
$$
1\in I+(u,v).
$$
任一完整扫描非成员则保其必要因子，不称 whole graph 空；任一阶段资源中止则只登记已经真实完成的 Norm、字段 base、厚化或累计，未返回尾不能算作完成。

一般 $3+1+1$ 仍有 $u,v$ 其它图，本输入即使闭本条件图也不等于整个支撑或普通 ISP 已完成。

## 12. 完整源文件、静态复用边界与审读定位

建议文件名：

**R150-three-plus-one-plus-one-uv-zero-common-N2-norm-all-eta-fields-both-curvatures-FIRST.py**

完整新源 blob：

**c1a5187d9f1094bccc29004c81160f019002ef4a**，**84493 bytes / 2045 行**。  
create_blob 后已 fetch 回全文并作静态字节相等比较；源码全 ASCII。  
最终注册使用根全文静审后的准确完整字节。源码未 import、未 AST、未执行。

### 12.1 静态复用的精确文本范围

旧成功源 d8228a4ce40dc2ea5cbfe69d450e5575d4b6de57 只作为文字来源。下列范围已静态逐字匹配：

|旧源行|新源行|准确内容|
|---|---|---|
|82–644|96–658|bpoly/BRat、完整物理恢复、21支持、40原值、G/Q/Hmodel普通来源|
|645–730|659–744|六基、CP类型、整个首一模型除法及实际cofactor|
|993–1070|838–915|完整DAG叶的实际η分母清算、只剥三旧η因子、DAG fingerprint|

新源 36–95 的启动壳保同一首个时钟、绝对闹钟和 1GiB；只为新目标更新 START 说明和 counters，并增加 fmpq_poly 导入。没有另一个 START 或第二次闹钟预算。

旧源的 **泛 $\mathbb Q(\eta)$ 全120列 Gaussian 求解、旧目标 S6 形成/成员判定、旧纯覆盖形成及末关闹钟均未复制或调用**。本次直到新最终 FINAL 输出完毕才关闭同一闹钟。旧源码只是静态文本，未 import 旧文件或调用旧 entry。

新源完整区段：

|新源行|功能|
|---|---|
|1–35|新目标、旧入口隔离、资源和输出说明|
|36–658|启动、真实物理定义、全部旧支持及两块20原源、模型普通来源|
|659–744|完整六基/首一模型除法|
|745–837|全值有限ordinary DAG，叶完整保存而非仅profile|
|838–915|全部实际η分母与精确付款|
|916–994|§10原恢复规则，含同t节点逆及M差，不含数学执行入口|
|995–1216|新N2六列、无除法Laplace/adj、完整20RAW Norm返回、全QQ因式|
|1217–1511|完整常数域、精确Euclid逆、FP首一除法及实际phi cofactors|
|1512–1739|完整局部DAG、全120扫描、唯一S6及20实际DEN/RAW普通base|
|1740–2045|每字段双240列前置、全部原m、全部闭积、Norm接回、两曲率最终范围|

BRat 类经旧 d8228 静态继承成功源 755084002d7cde8baa12e652c74f4507baec361c 的 110–175 行。新字段 CF/FP 仅借该源完整 QQ[x]/phi 的明确欧几里得算术结构；新增 FP 是整个 $K_\phi[U,Z]$、两条首一模型及实际 $\phi$ 商，并不调用该源旧 C54 数学入口。

本次恢复规则还精确修正旧源码字符串的同 $t$ 约定：nodeStar 先是同一未替换 $t$ 的 $-M(t)^{-1}h$；实际 $t_*$ 程序节点只在 (I30a) 加完整 $M(t_*)-M(t)$ 差后代入。原最终输入 246d2 已正确列此式，本次源码将这项也明确保存；不是新增数学目标。

### 12.2 全值保存及有界输出

运行内保留：

- 所有 Norm 子式、实际 Laplace 项、六条伴随行、普通 Norm 乘数和必要 $\mathfrak F$。
- 每个字段的完整 Euclid 过程及实际模数 cofactor。
- 每字段全部 104 个输入模数 cofactor；所有 240 源列和支持乘法的完整局部 ordinary 返回。
- 每块全部 120 列的坐标、原稀疏标签、pivot/依赖返回、唯一目标余量。
- 所有完整 CP DAG 叶和清分母商，全部二十真实 NUM/DEN/RAW 标签及原重数/全积节点。
- 整个 $\mathfrak F$ 的实际因子及原重数，而非只记录 profile。

输出分阶段给计数、固定索引、profiles、hash、原标签节点和精确完成范围。完整 $\mathfrak F$/全因子有理系数表仅按预定 16384-byte 全表阈值一次输出；超过则明确不给系数，不局部挑选。

DAG 的完整叶保存在运行内，fingerprint 只用于记录身份。算法不根据 fingerprint 做数学相等判断。高次全局乘数只称有限 polynomial DAG，所有被声称“实际展开”的等式都是源码中逐项形成并回乘核对的局部或 Norm 等式。

## 13. 固定执行顺序和失败边界

本新目标的确定顺序是：

1. 同一次 START 后设120秒绝对闹钟及1GiB，再导入依赖。
2. 全40原来源、实际分母、G/Q/Hmodel真实普通返回先成。
3. 只用共同N2六列形成新Norm/adj，完整六条伴随及20RAW返回；形成并准确付款 $U_{\rm norm}\mathfrak F$。
4. 一次完整QQ分解 $\mathfrak F$，全乘积和所有原重数先返回。
5. 逐预定因子：104模数来源先成，两块全部240列先成，同一字面S6形成；先A2全120扫描/普通base/原m/累积，再A−6同序；未成员保完整原因子。
6. 所有因子后分别用新Norm返回 (T7)，再按原两曲率和§10恢复报告 (T11)。

没有预算外生成所需输入，没有一次“只提系数”的执行，也没有先检查目标好坏再注册。代码任何实际断言失败或资源中止，都只报已返回的精确阶段；不会捕获后改目标、重启下一块或自动追加资源。未成员不是原图存在证据，也不是未来修改目标的授权。

**本源码和本输入迄今数学执行 0 次。** 只做了静态书写、既成文本读取、Git blob 保存及全文字节回读。根线程完整静审和准确登记后才允许该唯一新 FIRST；4110 的成功旧目标与其数学历史保持原样。

