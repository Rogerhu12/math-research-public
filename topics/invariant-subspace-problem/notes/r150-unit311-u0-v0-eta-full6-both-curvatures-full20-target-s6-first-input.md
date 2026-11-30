# R150 NEW FIRST：3+1+1 两基边零面、两个完整曲率分量、全六维二十来源与固定 S⁶

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。  
日期：2026-11-30 UTC。  
状态：**完整静态输入；数学执行 0 次。没有 import、AST、pilot、预因式或试目标。**

## 1. 唯一新目标、范围与固定资源

本输入处理原 rank H5、全单位支撑 $3A+B+C$ 的准确条件图
$$
u=v=0.
$$
它属于原 $3+1+1$ Frobenius 代数，不移入 $3+2$、rank H4、unit211 或其它支撑的条件单位。

唯一新输入是已经纯证明的一个基参数、两个逐次首一关系的完整六维环境。完整保留两条原曲率分量：
$$
A_{\rm curve}=2,\qquad A_{\rm curve}=-6.
$$
次序事前固定为先 $2$、后 $-6$。**同一个 START、同一条闹钟、同一个 120 秒预算处理两个完整块。** 先形成全部四十个实际来源以及两个完整一百二十列块，才开始任一目标的成员判定。

每个块只有一个目标：
$$
\boxed{S^6.}
\tag{I1}
$$
$S$ 的确切旧单位支持在 §5 列出；两个块使用同一个字面支持。没有试更小幂、改变支持、选某一根、换列次序、添加源对或失败后补做第二块。

资源固定：

- 内部绝对时限 $120$ 秒，从首个时钟开始，包含 import、全部定义、输入生成、列形成、成员判定、普通回填和输出。
- 地址空间上限 $1$ GiB，外层最多 $135$ 秒。
- 主线程唯一登记和执行。本稿作者不执行源码。
- 确定性的实现错误若后续发生，只能由主线程按真实历史另行登记，不把已执行数学称 parse-only。数学资源尾、未返回阶段及未成员边界按实际保留。

成功在 $\mathbb Q(\eta)$ 中得到 (I1) 的成员证书，**只先给清实际参数分母后的必要纯 $\eta$ 覆盖**。未知参数因子的全部零纤维、重数和厚度仍未处理；不能把一个泛域成功改写为整个条件图已空。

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

## 7. 全一百二十列与唯一有限长度目标

每块每个 $n_i$ 乘整个六基：
$$
n_i,\ Un_i,\ U^2n_i,\ Zn_i,\ UZn_i,\ U^2Zn_i
\quad(0\le i\le19).
\tag{I21}
$$
列次序固定为先来源 $0,\ldots,19$，每源内部按 (I6)。每块一百二十列，两块共二百四十列。

余式只用两种首一除法：先按 $Z$ 的首一二次 $Q_\eta$ 降到 $Z$ 次数小于二，再按 $U$ 的首一三次 $G_\eta$ 降到 $U$ 次数小于三。每次实际返回
$$
F=r+g\,G_\eta+q\,Q_\eta
\tag{I22}
$$
及完整实际多项式 $g,q$；不存在有限代数元素求逆。

两块全部源列及普通 model cofactors 返回后，才形成字面 $S$ 和唯一 $S^6$。二十个生成元在六维代数中的理想，恰是 (I21) 的系数域列张成空间，因为所有环系数都在整个六基上展开。

### 指数 6 的合法性

对任意域上的整个六维代数，商掉这些来源后长度至多六。如果再局部化于 $S$ 得零，$S$ 在该有限商中幂零。链
$$
M\supset SM\supset S^2M\supset\cdots
$$
在非零下降时每次至少减少一个域维数，故 $S^6M=0$。反向 $S^6=0$ 使 $S$ 局部化为零。这个固定指数精确保全部长度和幂零厚度，不需要取 reduced 点。

没有先假定当前必要六维商在支持上为空。非成员只说明此确切必要商的固定目标没返回证书，不证明物理解存在。

## 8. 固定线性算法与完整源标签

只在系数域 $\mathbb Q(\eta)$ 上按固定列次序 Gaussian 消元。新 pivot 取当前列最先非零行；不反演 $U$ 或 $Z$ 多项式。完整扫描一百二十列，秩达六也不提前停。

每次 pivot/依赖列保存原索引、六坐标、前 pivot 的实际系数、原一百二十列的完整稀疏标签、新头及实际参数分母，并实际回代线性组合。

唯一目标把同一个 $S^6$ 六坐标对该 basis 消元。余量非零则保存完整余量，该块记未决，在同一既定预算内继续另一个已形成的独立块，不改目标。资源时限或断言失败按真实阶段结束，不重新启动剩余块。

余量零时得到完整 $\lambda_{ij}(\eta)$，形成
$$
L_i=\sum_{j=0}^5\lambda_{ij}M_j(U,Z).
$$
结合每个 (I22) 得真正普通关系
$$
\boxed{S^6=\sum_iL_i n_i+R_GG_\eta+R_QQ_\eta.}
\tag{I23}
$$
全部零标签仍保；$R_G,R_Q$ 保完整有限多项式 DAG，不是只由 profile 指认的存在系数。

## 9. 实际 ordinary DAG、全部 DEN 与纯参数回返

### 9.1 大乘积的完整有限表示

每个叶结点保存完整 $\mathbb Q(\eta)[U,Z]$ 多项式，包括真实分子和参数分母。每个加法/乘法结点保两个父结点。没有只存 hash 后丢弃 quotient。

若已有
$$
A=r_A+g_AG+q_AQ,\quad B=r_B+g_BG+q_BQ
$$
和实际首一除法 $r_Ar_B=r+g_0G+q_0Q$，新乘积准确用
$$
AB=r+G(g_0+g_AB+r_Ag_B)+Q(q_0+q_AB+r_Aq_B).
\tag{I24}
$$
这是程序字面乘法规则。支持乘积及其六次幂按完整有限规则表示；不先展开全局高次式，也不声称最后高次乘数已经展开。

### 9.2 两模型关系消回全部二十 NUM

将 (I23) 乘真实 $H_{\rm model}$，用实际 (I20)：
$$
\boxed{
H_{\rm model}S^6
=\sum_i(H_{\rm model}L_i+
R_G\widetilde g_i+R_Q\widetilde q_i)n_i.}
\tag{I25}
$$
每个 $n_i=d_i{\rm RAW}_i$ 再按实际分母回乘，得到二十 RAW 乘数
$$
(H_{\rm model}L_i+R_G\widetilde g_i+R_Q\widetilde q_i)d_i.
$$
原 $d_i$ 全保，不以必要低关系的分母代替它。

### 9.3 每一实际 η 分母清算

对 CP 叶 $n/d$ 保完整 $d\in\mathbb Q[\eta]$；加法取实际 lcm 并保两项准确除商；乘法取两实际分母乘积。全过程给每个最后 RAW 标签的真实参数分母。

它们的实际 lcm 为 $D_\pm(\eta)$。计算核心精确是
$$
\boxed{
D_\pm(\eta)H_{\rm model}S^6
=\sum_{i=0}^{19}A_i(\eta,U,Z){\rm RAW}_{\pm,i},}
\tag{I26}
$$
全部 $A_i$ 是完整有限普通多项式 DAG。$\pm$ 对应两个完整曲率块。没有把未知 pivot 头当物理单位；全部这样的分母留在 $D_\pm$。

### 9.4 旧支持的 ordinary 取消

(I15) 给 $H_{\rm model}$ 的真实旧单位付款。若旧证书
$$
1=fv_f+E_f,\qquad E_f\in I+(u,v),
$$
且程序实际返回 $f=gq$，则
$$
1=g(qv_f)+E_f.
\tag{I27}
$$
有限个因子的积用
$$
1-\prod_j(g_jv_j)
=\sum_j(1-g_jv_j)\prod_{i<j}g_iv_i.
\tag{I28}
$$
据此取消 (I26) 的 $H_{\rm model}$，得到 $D_\pm S^6$ 原普通组合。再按同一规则取消 $S$、(I16) 的已付因子，只留下必要参数覆盖 $C_\pm(\eta)$。

**实际计算核心是 (I26)，旧付款是 (I27)–(I28)。** 输出区分两层，不用 True 旗标冒称所有旧理想系数在本次重新展开或重新运行。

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

## 11. 两块的最终范围与未知参数厚度

若两块都返回，得到准确必要覆盖
$$
C_+(\eta)\in I+(u,v,A_{\rm curve}-2),\qquad
C_-(\eta)\in I+(u,v,A_{\rm curve}+6),
$$
原单位因子按前节处理。

既成原曲率两因子差为 $8$。两个完整分量可按 ordinary CRT 合并，或取两个必要多项式乘积：
$$
C_+(\eta)C_-(\eta)\in I+(u,v)
$$
在既成完整曲率关系及其原幂零回填下成立。这不是挑两个 reduced 点；simple 点交换及全部其余变量的厚度均保。

任一块未返回成员，就不能形成整条件图的新必要乘积。两块都返回而乘积非恒数时，未知 $\eta$ 因子和原重数仍未处理；本输入不另因式、不进入字段、不筛根、不改预算。

只有两块实际 ordinary 返回且剥去 (I16) 后联合覆盖为非零常数时，才可结合既成单位证书宣该准确条件图排空。否则只得必要覆盖或未决边界。一般 $3+1+1$ 和普通 ISP 不因本输入自动完成。

## 12. 源码、复用边界及输出

建议源码文件名：

**R150-three-plus-one-plus-one-uv-zero-eta-free-six-both-curvature-twenty-source-FIRST.py**

完整静态源码 blob：

**d8228a4ce40dc2ea5cbfe69d450e5575d4b6de57**，53245 bytes，1318 行；  
SHA256 **7d296efd11596fc922146fdd5d1d157fc929ee199ebf6da156e964ff6b0dc12b**。

最终注册以主线程全文静读后的准确最终字节为准。

唯一逐字复用的是成功源 **755084002d7cde8baa12e652c74f4507baec361c** 的 **110–175** 行 BRat 算术类。其本次上下文真正是三变量 $\mathbb Q[\eta,U,Z]$。其余物理定义、关系、支持、二十标签、两个块、列形成和目标都是新输入；没有复制或调用旧数学入口。

旧 4075 三加二 45 列 Hermite 的资源未返尾与本输入无关；不得借本次任务重建、换后端或提高预算续跑旧尾。

源码输出限于：

- 两块所有二十实际源的 NUM/DEN profiles。
- 旧支持分子清单与实际分母返回计数。
- 两个真实 monic 模型全部二十标签及 $H_{\rm model}$。
- 两块完整一百二十列的准确索引、计数和 hashes。
- 固定全列扫描、实际 rank、pivot 来源及唯一 $S^6$ 余量。
- 成功时二十 RAW 标签、真实 $D_\pm$、已付因子、必要纯参数覆盖。
- 完整有限 DAG 的结点、实际叶、规则数量和 hash。
- 两分量准确完成/未决范围及可合法形成的联合覆盖。

输出键 syntacticallyNonzeroOriginalTagNodes 只列未被语法规则消成零结点的 DAG 标签，不断言其全局展开后必非零。尺度说明分别写 P 与 N 各自原系数的同一单位比例，不写两类原值相等。

不输出巨大系数载荷。所有完整实际叶、quotient、标签、变换系数和逐次实际分母均在运行内保留，不是只存 profiles。

本输入与源码均未执行。主线程全文静审和准确登记后才有一次统一 FIRST。任何失败依真正阶段报告；不把未返回的 ordinary 模数、分母、原回填或参数纤维算完成。
