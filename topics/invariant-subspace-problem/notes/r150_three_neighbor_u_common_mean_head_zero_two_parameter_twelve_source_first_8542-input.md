# R150 新 FIRST：共同二次头 h0 的完整双参数四点模型与十二原来源纯 x 覆盖

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。  
状态：源码、数学输入与模型证明均为静态准备，数学执行 **0次**；没有 import、AST、样本、pilot、预消元或旧目标调用。

## 0. 事前完整目标与资源

固定源码：
[r150_three_neighbor_u_common_mean_head_zero_two_parameter_twelve_source_first_8542.py](r150_three_neighbor_u_common_mean_head_zero_two_parameter_twelve_source_first_8542.py)。

原图仍是原 m 非零的三邻完整活动 K4，只加
$$
u=0,\qquad \mathfrak h=4n\beta-c=0.
$$
此前原三个二次头的共同零面已整闭，并已普通排除 h0 上 B0=0。本次使用这两个真实结论，与原 PD 一次恢复组成同一双参数 x,y 模型。

**唯一目标：** 全部十二真实来源先形成，所有实际已付支持明确后，按第7节固定顺序，在 QQ(x)[y] 求带十二原标签的 gcd。目标为常数1；如果得到1，就清全部实际纯 x 分母，普通回到同一十二原分子及原分母，返回一个完整必要纯 x 覆盖。只有该覆盖全部由实际已付因子组成时才宣称整个 h0 原图为空。

固定 **120秒 / 1GiB，外135秒**，包括 time 之后的所有 import、完整原四点定义、实际支持、原桥、gcd和全部普通返回。仅标准库与 python-flint，无外部数学数据或程序依赖。

没有另选参数值、根、字段、源对、投影方向或目标幂。没有重新打开 C27、C3、C26 或旧 n0/κ 的计算。它们不作为本次执行入口。

## 1. 同源纯证明和准确依赖

本次完整模型证明：

- [h0 完整双参数原模型与十二来源](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-sum-one-common-head-zero-complete-two-parameter-original-model.md)，blob **024dea47a3198e8a49a2650222a5ab85dfa1efa1**，9890 B，SHA256 **160cd5053a0323ab9b79ef2ad0ad167e1b92133a0ad6847e525abfb196f36d91**。

直接前置：

- [u0 完整三 mean 与真实 D 节点](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-sum-one-three-original-quadratics-and-head-preserving-linear-source.md)；
- [共同二次头 ordinary1 与两张首一图](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-sum-one-common-mean-quadratic-head-exclusion-and-two-chart-cover.md)，原稿 ed390bc260e68a8c78d6bc96b716d07bf8306637；
- [h0 的第一 mean 一次头 B0 单位](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-sum-one-common-head-zero-first-linear-mean-leading-unit.md)，原稿 ef15e64a76269f63f64c1b0ed6d2f6bb5a3cde37；
- [一般 n 非零完整原矩阵](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-nonzero-weight-sum-full-original-matrix-and-monic-quadratic-source.md)；
- [beta0 的 c0 整头面普通1](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-sum-one-beta-zero-c-leading-face-exclusion.md)，实际 f01dab825fa66d2e5e51a6592ac0f9b81af5f554。

c 在 h0 的付款只来自最后一项和
$\beta=(\mathfrak h+c)/(4n)$，不借整个 beta0 新完成结果。
A2 来自共同头 ordinary1，B0 来自 h0 的整 B0 零面证明。
本次不使用一般 alpha 或 beta 单位，也不把条件图的某个单位移出其范围。

## 2. 实际坐标、原 PD 恢复及全厚度

在 h0 中设
$$
x=\frac{8n^2\alpha}{3c},\qquad
y=-\frac{32n^3z}{3c^2},\qquad
q=x(3x+2)-y,
$$
$$
f=3x^3+3x^2-3xy-2y-y^2,\quad Y=y(y-1),
$$
$$
W=9x^3+9x^2+6x^2y+3xy-y-2y^2.
\tag{1}
$$
原量与来源是
$$
\beta=\frac c{4n},\quad
\alpha=\frac{3cx}{8n^2},\quad
z=-\frac{3c^2y}{32n^3},
$$
$$
A_2=\frac{3c^2R}{16n^2}(y-1),\quad
Q=\frac{3Rc^2}{128n^3}q,\quad
\kappa=\frac{3c^2}{8n^2}(x+y),
$$
$$
\mathcal F=2df-Y=-\frac{2048n^5}{9Rc^3}P_D.
\tag{2}
$$
所以 f 的实际普通单位是
$1=(2d/Y)f-\mathcal F/Y$。
恢复值固定为
$$
d=\frac Y{2f},\quad n=\frac{2f-Y}{2f},\quad
R=\frac{f-Y}{f},\quad c=\frac{f+Y}{f}.
\tag{3}
$$
恢复前的误差恰
$$
d-d_0=\frac{\mathcal F}{2f},\quad
n-n_0=-\frac{\mathcal F}{2f},\quad
R-R_0=-\frac{\mathcal F}{f},\quad
c-c_0=\frac{\mathcal F}{f}.
\tag{4}
$$
所有后继有理表达式对(4)的差，先清实际已付分母再用有限差商。没有把 PD 的只点集后果当整模型，也不选择任何二次或三次根。

定义
$$
\Theta=Y^2W-2f^2q(x+y).
$$
准确普通来源为
$$
\mathcal H=\frac{2048n^5}{9Rc^3}(N_D-2dP_D)
=2d^2W-q(x+y),
$$
$$
\boxed{\Theta=2f^2\mathcal H-(2df+Y)W\mathcal F.}
\tag{5}
$$
在(3)中 PD 已有实际恢复，因此
$$
\Theta=\frac{4096f^2n^5}{9Rc^3}N_D.
\tag{6}
$$
源码先形成真 ND，之后才核(6)。同样
$$
\Theta(x,y)+2y^2(y-1)^3=(x+1)\Theta_1(x,y)
$$
用一次实际多项式整除完整乘回，付 x+1，绝不是选择 x=−1 作为试算点。

## 3. 原 M0 的线性恢复和真正分母

定义
$$
w=Rcq-2dcy-8d^2x,\quad U=w+2Rd,\quad
T_0=nq+d(1-y),
$$
$$
E=3U^2-8RdU+4R^2dT_0.
$$
实际
$$
\omega=\frac{3c}{64n^3}w,\qquad
B_0=-\frac{3Rc}{4n^2}U,
$$
$$
\mathcal M_0=\frac{3c^2}{128n^4}
\left(E-U\frac{32Rn^2b}{c}\right).
$$
因此同一恢复是
$$
\boxed{b=\frac{cE}{32Rn^2U},\qquad
b-b_0=\frac{\mathcal M_0}{B_0}.}
\tag{7}
$$
先恢复 d 再恢复 b；顺序差由(4)及有限差商返回。没有反演 beta、alpha、x 或另一个未付线性头。

设
$$
N=2f-Y,\quad R_n=f-Y,\quad C=f+Y.
$$
事前基支持准确为下列十个实际分子：
$$
\boxed{f,\ y,\ y-1,\ N,\ R_n,\ C,\ \operatorname{num}U,\
q,\ x+y,\ x+1.}
\tag{8}
$$
前六先付 U 的实际分母，才取完整约分 $\operatorname{num}U$。前六、q、x+y 分别来自旧 f/z/A2/n/R/c/Q/kappa；U 来自真正 B0；x+1 来自(5)的差商 ordinary1。

所有原有理值的实际分母，逐次 gcd/整除核只含(8)。没有凭“有理函数模型”接受额外分母。若某个新实际分母有未付余因子，则断言失败如实记录，不能跳过其零面。

## 4. 同一完整四点模型和全部十二来源先形成

真实三点代数保持
$$
v^2=v+e,\quad ve=z-2znv,\quad e^2=-z+zv-2zne,\qquad
\tau1=n,\ \tau v=1/2,\ \tau e=0.
$$
取
$$
a=-d/(2n),\quad J=\beta b+\omega,\quad
\lambda=Ra,\quad \mu=n\alpha+\beta/2,\quad F=\lambda/2+d\mu,
$$
$$
A=\begin{pmatrix}
a-b&a+b-2J&-zRa\\
2nb-2da&-a-b+4nJ&-RJ\\
J/z-d&a+J/z&2b-4nJ
\end{pmatrix},
$$
$$
H^{-1}=\begin{pmatrix}
2/R&-2/R&0\\-2/R&4n/R&0\\0&0&-2/(zR)
\end{pmatrix},
$$
$$
D_{\rm full}=
\begin{pmatrix}
A&d(\alpha,\beta,1)^{\mathsf T}\\
\mu&(\alpha+\beta)/2&-zR/2&0
\end{pmatrix}.
\tag{9}
$$
原行、完整四点迹、原 P/N、mean 都按模型证明第5节直接形成。
特别保第四点末行 $(\alpha+\beta)/2$，不能误用 beta0 的 alpha/2。

固定十二来源与 index：
$$
\begin{array}{c|l}
0&N_w^0\\1&E_D\\2&P_D\\3&N_D\\4&E_0\\5&E_v\\6&E_w\\
7&N_0\\8&N_v-N_e\\9&P_0-2zN_v\\
10&P_v-2(1-2zn)N_v\\11&P_e-2N_v
\end{array}
\tag{10}
$$
E0、Ev、Ew 分别是真 $\tau E,\tau(vE),\tau((e+2zn)E)$。
五个末节点保持原 $N_v=-4m^3$，没有独立取根。所有零源保原 index。

全部12的真实
$$
RAW_i=NUM_i/DEN_i
$$
及每个实际分母付款，必须先完成并输出 checkpoint；之后才检查恢复的零与(6)、(7)，再开始任何 projection。

原 Nw 与 ED 恢复的完整前置误差仍为
$$
\lambda+dR/(2n)=-2N_w^0/(zn),\qquad
J-\beta b-\omega=E_D/R.
$$
它们与(4)、(7)确保最终模型证书能返原理想的全厚度。

## 5. 实际物理支持与零支持边界

全12先形成后，另外形成下列四个实际值：
$$
N_v=-4m^3,\quad
\det A=2a_1a_2a_3G_{12}G_{13}G_{23},
$$
$$
\det M_T=\prod_iT(v_i),\quad T=\alpha+\beta v+e,
$$
$$
\mathcal D_v=z[-4+z(4n^2+36n-27)-32n^3z^2].
\tag{11}
$$
其单位来源为原 m、内部三边与原权、原 D 三边、原邻值差。
所有实际分母先以(8)支付，再取准确约分分子，不能反演某个共轭 norm 或新主元。

S 是(8)十项与(11)四项分子之积。它是当前原 h0 图的真实单位支持。

若四个真实物理分子之一在完整恢复中成为零多项式，程序仍须已经形成全12、原桥及全部分母。此时 S 本身就是零多项式，普通目标 S=0 由十二个0乘子返回；结合该实际原单位的既刊付款，局部化原图为空。输出必须明确是这个零实际单位边界，不冒称执行了后续 QQ(x)[y] 目标。若 S 非零，严格按下面固定流程继续。

## 6. 只除真已付因子的十二普通生成元

对每个实际 NUMi，固定反复取
$$
g=\gcd(\text{当前剩余},S)
$$
并只在 g 非常数时作一次准确整除、乘回。最终得到
$$
\boxed{NUM_i=U_i\,P_i,}
\tag{12}
$$
U_i 的每个除因子都是实际 S 的因子，因此 U_i 真实付款。
NUMi=0 时 P_i=0、U_i=1，保原位置。

完整12个(12)必须全部实际完成后才进入 field-polynomial gcd。没有 factorization，也不假设某个无关首项或系数非零。数值有理常数只作准确标量处理。

这一普通关系意味着在原已付环中，十二个 Pi 与十二原 NUM 生成同一个理想。第8节将把所有 U_i 以正乘子带回；不会仅在口头说它们可逆。

## 7. 固定 QQ(x)[y] 顺序及唯一目标

仅把 x 暂作为 QQ(x) 的系数，y 为唯一多项式变量。顺序事前固定：
$$
\boxed{3,\ 5,\ 6,\ 7,\ 8,\ 9,\ 10,\ 11,\ 0,\ 1,\ 2,\ 4.}
\tag{13}
$$
没有按 degree、成功率或返回值选择源对；0源只跳过算术，全部标签仍在。

每次欧几里得除法 $a=qb+r$ 都完整乘回。每个 x 系数的有理算术也以真实分子/分母约分并记录精确除法。gcd 的十二标签逐次满足
$$
G(y)=\sum_iT_i(x,y)P_i(x,y),
\qquad T_i\in\mathbb Q(x)[y],
\tag{14}
$$
全式在该系数域中实际乘回。

到 G=1 即完成固定目标；此时所有原来源早已形成，所以未使用标签仍是准确0。若完整顺序后 G 仍有正 y 次数，则输出 INCONCLUSIVE_NONCONSTANT_QQX_Y_GCD，保原图未决；不换源、参数、目标、幂、域或算法。该输出不能宣称存在真实物理点。

QQ(x) 中出现的未知 x 首项只允许用于生成(14)这个暂时域身份，**不会付款**。下一节必须逐一清出，才有整个原图的必要覆盖；x=0等未知纤维没有被删除。

## 8. 实际 x 分母、十二原分子与每个真实原分母

若 G=1，取所有 T_i 每个 y 系数的实际分母的首一 lcm 为 D_x(x)。准确多项式
$$
A_i=D_xT_i\in\mathbb Q[x,y]
$$
必须逐项清算，随后实际展开乘回
$$
\boxed{\sum_iA_iP_i=D_x(x).}
\tag{15}
$$
这里的 D_x 是真实返回的全部分母，不用事前猜测的头乘积代替。

设 H 为所有非零 A_i 的原 index，固定
$$
U_{\rm acc}=\prod_{i\in H}U_i.
$$
对每个 i∈H，令
$$
L_i=A_i\prod_{\substack{j\in H\\j\ne i}}U_j,
$$
其余 L_i=0。由(12)、(15)逐项得到完整普通恒等式
$$
\boxed{\sum_{i=0}^{11}L_iNUM_i=U_{\rm acc}D_x(x).}
\tag{16}
$$
每个真实原分母也完整返回：
$$
\boxed{\sum_{i=0}^{11}(L_iDEN_i)\,RAW_i
=U_{\rm acc}D_x(x).}
\tag{17}
$$
(12)、(15) 是本次实际展开乘回的基身份；(16)–(17) 用有限普通乘法 DAG 保存所有因子，不展开没有数学必要的巨大 Uacc 乘积。这里没有除任何 U_i，也没有新增分母。十二原分子、十二原分母与0乘子都保留。

## 9. 只去实际已付纯 x 因子并保全部剩余覆盖

把 D_x 嵌回 QQ[x,y]。固定反复剥其与**同一实际 S**的非常数 gcd，每次整除实际乘回，得
$$
D_x(x)=K_{\rm paid}(x)\,C_{\rm open}(x).
\tag{18}
$$
虽然 S 可含 y，D_x 只含 x，所以剥出的因子仍只含 x。
它们的付款来自它们实际整除 S，不来自“是消元头”或根类型。

(16)–(18)的最终字面 ordinary 目标是
$$
\boxed{U_{\rm acc}\,K_{\rm paid}\,C_{\rm open}(x).}
\tag{19}
$$
所有未知 x 因子和原重数仍在 Copen：

- Copen 非常数：只付其必要纯 x 覆盖，whole h0 仍未闭；
- Copen 常数：结合实际已付 Uacc、Kpaid，付整个 h0 原面 ordinary1；
- 程序在任一阶段中止：只使用真实完成的来源、带标签或普通 checkpoint，后尾未付。

没有分解 Copen、进入其常数域、剥平方自由或另行求根。本次也不会据 h0 完成宣称整个 u0、一般三邻或普通 ISP 已完成。

## 10. 输出、静态历史与不可变源码

仅输出固定阶段、计时、次数/项数、散列、原来源数、使用 index、实际支持/分母 profiles、DAG节点和proof-rule数量。不输出系数、编码系数、文件artifact或选定点。

本源保完整真实四点定义，所有程序检查都是本次固定来源/ordinary 证书本身的一部分，不另设 mathematical preflight。注册前不 import、不作AST、不运行。无旧已闭或冻结入口调用。

源码 blob：**1bfc3683b7acdcd1f23b5ed5566ba211d5740650**。  
字节数：**30710 B**。  
SHA256：**6ab2efd04a242e8f035af9622d8fad314e848313f79794fa734e7ded2e6fabf6**。

发生可定位实现错误时保留真实历史，由 root 明确修订续行；不自动更改数学目标或预算，不自设无依据的永久禁止修复规则。注册与唯一数学调用由 root 统一完成。
