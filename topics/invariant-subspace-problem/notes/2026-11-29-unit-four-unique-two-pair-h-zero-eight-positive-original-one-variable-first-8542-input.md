# FIRST 输入：唯一 2+2 半权的单块等权整面与八个正乘原一元来源

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29 UTC。  
状态：未执行。这里只准备第一次完整输入，没有 pilot 或数学预试。

## 1. 固定新范围及历史边界

本目标仅处理原四约化活动点、孤立零点四邻、$m\ne0$ 的唯一 2+2 半权图中的

$$
a=b=\frac14,\qquad h=b-a=0,\qquad c+d_{\rm wt}=\frac12.
$$

它是单块等权整面，不是活动权等于 $1/2$ 的旧单点半权图，不是两块都等权，也不是 U0、T0、S0 的改序重跑。

一般 weighted trace 与完整 N 节点迹的新纯证明已经给出其一参数恢复。固定的原条件是四个真 mean、四个真 $C_i$、四个真 $H_i$、零点 $E_w,P_w,N_w$ 与定义 $m=\tau U$。本目标没有以抽象任择节点函数代替它们。

保持 S0 首次源和输入原字节。当前源码不导入或执行任何旧数学文件；只有已使用过的有理系数/首一短除/ordinary DAG 静态算术实现被自含复用。

块交换准确给 $t\mapsto-t,\rho\mapsto-\rho,d\mapsto-d,z\mapsto-z$，$\eta,D,L,r$ 不变；因此只有在本次完整返回排空整个 $h=0$ 后，才可把结果运输到整个 $k=0$。不重复执行一个第二块目标。

## 2. 冻结源与资源

建议源码名：

notes/2026-11-29-unit-four-unique-two-pair-h-zero-eight-positive-original-one-variable-first-8542.py

源码字节及 SHA256 以本输入末节的冻结元数据为准。

固定 Python3.12 与 python-flint0.9.0；若 runtime 通过单独目录提供依赖，外层只设置已安装依赖目录的 PYTHONPATH。不得在 source 内重新设开始时钟。

源码的第一个时钟后立即设置：

- 绝对 120 秒墙时及 SIGALRM；
- 地址空间 1 GiB；
- 外层墙时至多 135 秒；
- 标准输出只保存小 profile、阶段、计数与 SHA，不把大可再生系数提交仓库。

没有第二算法、自动改序、附加因式域或试跑。已知实现错误按根规则12记录实际失败与修复次数；这不是预授权重复原样数学或改变固定目标。

## 3. 全部定义与旧分母付款

置

$$
t=\frac{\alpha+\beta}{\alpha-\beta},\quad
g=(\alpha-\beta)/2,\quad
L=t^2-1,
$$

$$
C_0=t^3-1,\quad C_1=2t^3+1,\quad
W_6=t^6+3t^4+7t^3-3t+1,\quad
C_2=2t^2+2t-1.
$$

完整原恢复是

$$
\eta=-\frac{t^3+2}{3t},\quad
D=\frac{2C_1}{3t},\quad n=D-2,\quad
\rho=-\frac{C_0}{3t},
$$

$$
X=16,\quad
Y=-\frac{16W_6}{3tLC_0},\quad
A=\frac1{16},\quad B=-\frac{3tLC_0}{16W_6},
$$

$$
r=d=-\frac{16C_1^2}{3tLC_0}.
$$

原已付 $t,L,D,x+\eta,Y,n$ 分别给 $t,L,C_1,C_0,W_6,C_2$。这里 $x=t^2$。$C_2$ 的准确付款用
$n=2(t-1)C_2/(3t)$。

唯一静态分母支撑为

$$
B_{\rm den}=tLC_0C_1W_6.
$$

所有实际目标分母、实际旧单位像分母和 final-source 分母必须用逐层 gcd/普通整除验证属于这个支撑；它们不是新的理想计算或额外数学目标。

没有反演 $t^3+2$、$2t+1$、$z$、$F$、cross 边或未知范数。特别 $z=0$ 与其厚度完整保留。

## 4. 真自由四元环境和 ordinary 商

在 $R_0=\mathbb Q[t,B_{\rm den}^{-1}]$ 上，

$$
q_k=k^2-\frac14+4B,\qquad
q_z=z^2-4\eta Y.
$$

源码严格使用

$$
R_0[k,z]/(q_k,q_z),\qquad (1,k,z,kz).
$$

先除 $q_z$ 再除 $q_k$；16 个基乘积全给两个普通商，并逐个完整乘回。整个环境是自由四元，不是把双二次代数冒作域。没有 $k,z$ 逆或任何根嵌入选择。

全部后继操作保普通 DAG：加法、正乘及幂由这16个已经回返的基乘法商复合。最后大乘子可以不展开，但其每个 ordinary quotient 已完全定义，不是只比四个余坐标后声称原回返。

## 5. 完整真实 Gram 与全部原身份

权为

$$
(1/4,1/4,1/4-k/2,1/4+k/2).
$$

两内边为 $(t+1)X,(t-1)Y$。取实际块坐标
$e_A=(1/4,-1/4)$、$e_B=(d_{\rm wt},-c)$，四 cross 边完整为

$$
\mathcal P+\mathcal Qe_A+\mathcal Re_B+\mathcal Se_Ae_B,
$$

$$
\mathcal P=\frac{8(t^3+3t^2-1)}{3t(t+1)},\quad
\mathcal Q=-8\frac{(t-1)^2(2t+1)}{C_1}kz,\quad
\mathcal R=4\frac{C_0}{C_1}kY,\quad
\mathcal S=16z.
$$

对这个真 $\widehat G=G/g$，源码首先形成全部四行、完整
$\widehat D=\widehat G\operatorname{diag}(a_i)$、
$\boldsymbol d=\widehat D1$、$f=\tau\boldsymbol d/2$，并返回

$$
\widehat E_i=\sum_j a_j\widehat G_{ij}^2
-2(\widehat D\boldsymbol d)_i-2d_i^2+4fd_i=0.
$$

它也完整回返参数定义、权乘积、$\eta=4ABz^2$、原剩余 mean
$8D^2+L(x+\eta)r=0$、新 $t(x+3\eta)+2=0$、
$\rho Ld=4D^2$ 和 $Q_\rho=0$。

始终采用完整原型

$$
\widehat P(Z)=\tau Z^3/2-3\tau Z\,\tau Z^2/2+(\tau Z)^3,
$$

$$
\widehat N(Z)=\tau[(\boldsymbol d-f)Z^2]/2
-\tau Z\,\tau(\boldsymbol dZ)+f(\tau Z)^2
+\tau(Z\widehat DZ)/4.
$$

所有 $p_i,n_i$ 是在同一实际行上的值。源码真实检查

$$
f=n(2t+1)/L,\qquad
\tau p_i-2\tau n_i=0,\qquad
T_N=\frac{2n^2\Psi_N}{DL^2\rho^2},
$$

其中 $\Psi_N=tA_4+3B_3\rho$ 与其完整一般纯来源保持相同定义。没有把这条新单位身份当作原值的替代定义。

## 6. 固定八原来源与实际纯标量

先形成全部 $S_i=2n_i^3-T_Np_i^2$。固定头四式为

$$
F_{A0}=(S_A+S_B)/2,\quad
F_{A1}=kz(S_A-S_B)/2,\quad
F_{B0}=(S_C+S_D)/2,\quad
F_{B1}=k(S_C-S_D)/2.
$$

源码实际检查每式仅有四元基的常数坐标。理由是两原标签交换
$(k,z)\mapsto(k,-z)$ 与 $(k,z)\mapsto(-k,-z)$ 的共同不变量。第一奇式必须用 $kz$，不能改成仅乘 $z$。

它们只作为必要正乘原组合；在 $z=0$ 处不宣称可以反求全部 $S_i$。源码明确不称两理想相等。

再令

$$
L_N=\prod_i 2n_i,\quad D_i=\prod_{j\ne i}2n_j,\quad V_i=p_iD_i.
$$

后四式为

$$
M_1=\tau V-L_N/2,\quad
M_2=\tau V^2-L_N^2/2,\quad
M_3=\tau V^3-L_N^3/2,\quad
N_0=\widehat N(V).
$$

它们也全部实际返回纯 $t$ 坐标。固定唯一顺序：

FA0, FA1, FB0, FB1, M1, M2, M3, Nzero。

全部八式、其实际分母、所有普通原定义返回必须先形成，才开始理想的 extended gcd。不先只算三式或按实际结果选换顺序。

## 7. 真原节点、零点与恢复差的标签

明确的原标签是

$$
C'_i=p_i+u_i^3,\quad
H'_i=n_i+Mu_i^2\quad(i=A,B,C,D),
$$

$$
E'_w=\tau u^2-2M^2,\quad
P'_w=\tau u^3/2-3M\tau u^2/2+M^3,\quad
N'_w=\widehat N(u),\quad M=m/g=\tau u.
$$

四个 true mean 与参数恢复误差另保；不是泛称一个固定数量标签而省掉零点源。普通身份为

$$
\begin{aligned}
S_i={}&
2H'_i(n_i^2-Mu_i^2n_i+M^2u_i^4)
-(\tau H'-ME'_w)u_i^6\\
&-T_NC'_i(p_i-u_i^3),
\end{aligned}
$$

$$
\varepsilon_i=2MV_i-L_Nu_i
=2D_i(MC'_i-u_iH'_i).
$$

三个矩按有限幂差给

$$
\begin{aligned}
(2M)^jM_j={}&
\sum_i a_i\varepsilon_i
\sum_{\ell=0}^{j-1}(2MV_i)^{j-1-\ell}(L_Nu_i)^\ell\\
&+L_N^j[\tau u^j-2^{j-1}M^j].
\end{aligned}
$$

最后括号依次为原定义、$E'_w$、$2P'_w+3ME'_w$。二次式按

$$
(2M)^2N_0=L_N^2N'_w+B_N(\varepsilon,2MV+L_Nu)
$$

普通运输。$M$ 是旧单位，不反演任意未知头。

前面的参数恢复按一般四 mean、原 weighted trace 的显示余商一步步回返。本分支的两条新增恢复
$L(x+\eta)r+8D^2=0$ 与 $t(x+3\eta)+2=0$
也保其普通原乘子；每个有理代换用有限幂差而非点集声明。最后原比例 $g$ 一律按齐次次数乘回。

## 8. 唯一普通一元目标

设实际八式为 $F_i=N_i/D_i$。先逐一回返

$$
D_iF_i=N_i
$$

及每个实际 $D_i$ 的旧支持。然后固定全部八分子在 $\mathbb Q[t]$ 中完整 extended gcd。每个 ordinary division 检查 $a=qb+r$，每个 prefix 检查完整八乘子返回。

最终

$$
g=\sum_i U_iN_i=\sum_i (U_iD_i)F_i
$$

必须完整回乘。这最后一步使用实际分母，不以一个未付款的统一 norm 代替。

若 $g=1$，本命名图已得到完整普通 1。若 $g\ne0$ 非恒，唯一目标是

$$
W_{\rm old}^{\deg g},
$$

其中 $W_{\rm old}$ 是以下九个真实旧单位像的实际分子之积：

$$
t,\ L,\ C_0,\ C_1,\ W_6,\ C_2,\ T_N,\ L_N,\ \prod_i p_i.
$$

若某个实际旧单位像恒零，直接由已经完成的真实定义返回排除整个命名图；不能把未知多项式恒零当付单位。

正幂采用固定二分乘法的普通多项式除法 DAG。若余式零，则完整
$W_{\rm old}^{\deg g}=gQ$
与上述同一个八原 Bézout 相乘。大 $Q$ 与首一二次的复合商不展开；全部普通 DAG 已足够给原单位正幂返回。

若正幂余式非零，则保留整个必要 $g=0$ 及其原重数，不挑根、不临时 factor、不追加新目标。若所有八式为零，则保整个参数图。这里没有隐藏的泛 $\mathbb Q(t)$ 理想阶段；$\mathbb Q(t)$ 只用于已付系数分母的算术。

## 9. 全范围、厚度和数据记录

所有旧参数分母零面按已付原单位排除；其余每个有限 $t$ 根和每个 $k,z$ 重根全部在 ordinary 一元与自由四元环境中。$t=T/U$ 的原分母 $U$ 已整图付款；不存在偷偷漏掉的 $U=0$ 无穷远面。

正幂指数取 $\deg g$：若 $g$ 的全部素因子都在 $W_{\rm old}$ 支持中，每个原因子重数至多 $\deg g$，故这个固定正幂覆盖全部厚度。源码仍实际短除这个字面正幂；不能只根据支持推测成功。

输出仅存 source/input 的字节与 SHA、runtime/run、UTC、资源、阶段 profiles、次数和 ordinary-return 标志。无需把可再生 raw stdout 或大系数数组提交仓库。

任何超时或未回前缀都按实际记录，不预告完整图空性。只在固定八原目标和所有普通返回真正完成后才作该结论。

## 10. 冻结元数据


源码 19832 B，524 行。SHA256：8dbcaf28dcf6de049ec53f5a968438b6be48e80a3438ed7a5f0f36ef4694fbe5。

本次准备阶段只做文本构造、全段静态读取、字节及 SHA；没有 import 源码、没有执行数学、没有运行 pilot。原生环境不可用时不为 AST 检查另探执行环境；root 可在登记前只读解析源码，真正数学仍由 root 唯一启动。
