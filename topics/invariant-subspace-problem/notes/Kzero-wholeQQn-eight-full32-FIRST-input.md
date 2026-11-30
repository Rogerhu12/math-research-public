# R150 FIRST 输入：整 K=0 的 Q[n] 首一四元、八原值全三十二列与唯一 S^δ

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

**状态。** 本文与配套源只作静态准备，数学执行 0 次；没有 import、AST、接口预探、pilot、特化、试素数或先算某个小块。注册号、实际 source commit、调用时间由 root 在完整静审后填写。本输入不预报成功。

**固定目标。** 在同一个完整 Q[n] 首一四元代数中形成全部八个真实来源及全部 32 列，求整个 Q[n] 列模的扩展 Hermite 和双向变换。只有完整列模确有有限 Q 长度 δ 后，测试一次字面支持的 S^δ；δ=0 时目标是字面 1。全部返回通过实际分母、首一商和有限普通 DAG 回原。不得把 δ 预设为 4，不另测较低幂、其它目标、参数域或 root 嵌入。

预算从源最初 import time 后立即开始，包含标准库、FLINT 导入、全部定义、八原式、分母、支持、32 列、Hermite、目标和终端回返：**120 秒、1 GiB，外层 135 秒**。所有阶段共用一个绝对时钟。

## 1. 精确原范围与去重边界

只处理原 R150 四个约化活动单位点 A、B、C、D 加孤立零点 w，w 恰有三个非零邻值，D 为同一个非邻点，活动图完整 K4，u=0，w 的真实分歧图。整 D 分歧已由旧 4078/4080 普通排除；完整 κjet 条件因此在剩余原图成立。这里进一步保原 D 多项式 K=0，即与原 ν1 联立时的 K=L=0 面。

K 是 4101 的原 D 关系之头，不是物理双线性型 K_phys，也不是 Jop。本目标使用新增 4090 κ 线性恢复和 4109 三 mean 值、4093 的完整同 m P/N。旧 3971 七源 98 列未使用这项 κ 条件，且其未返尾已冻结。本输入不补那条尾；也不重做旧 R_K 的泛 Q(n) 必要覆盖，不复用 4075 的其它支撑、45 列或失败计算。

准确基础文本：

- canonical 静态数学方案与支持：fa9a41ba02ba51d4fe92b7dbb2be5761eb7b5c91；
- 全基首一四元与 q_W 原来源：608e337bc1934d9f2d3f8f372cc796c07fa9fd5d；
- 三 mean 的 6/7/7 正乘：97f187332044e6b6c9c7dc5da6641184edf6eead；
- 完整八值、同 m 和真实五条 K 匹配：48d15652419fe9a4f3888b97083805051ad6542e；
- κ 邻值恢复与完整四 mean：4ba94597ce64480e9c8c461f0c4a5bd43e7932bb；
- 真实 J_p 单位的原 P15/H10/D-mean 证书：399de54313590a7c3339b06689ed4e71255c4541；
- 非邻定义商向全原环的独立有限勘补：d40aebed7f34bcc6657d679fed6abbf2518d7be2。

所有同名量按这些当前同图来源区分；不用别图条件单位。特别整个当前 u0 的 c 已由完整 c=0 原图排除付款，h 亦为整个当前图的已付头。H∞ 未付。

## 2. 两个全 Q[n] 首一式及完整坐标误差

记
$$
d=1-n,\quad R=2n-1,\quad c=3-2n,
$$
$$
U_d=d^2+3d-1,\quad V_d=2d^2+2d-1,\quad
B_K=2d^3-d^2+3d-1,
$$
$$
H_\infty=8n^4-16n^3+32n^2-30n+9.
$$
n、d、R、c 都是原已付单位；H∞ 的整零面和厚度始终保留。

旧真实坐标 x=T_K^{-1}、W=x²z 有
$$
A_x=U_d+3d^2x,\quad B_x=-V_d-2d^2x,
$$
$$
q_x=x^2+2B_Kx/d+H_\infty/d,
$$
$$
q_W=W^2-E_xW-F_x,\quad
E_x=\frac{3(B_x^2+2dRA_xx-nRB_xx)}{8n^3R^2},\quad
F_x=\frac{dcA_x^2x}{16n^6R^2}.
$$
它们的原来源和独立 T_K 定义误差已在 4101/4106 给出。这里不将 q_x、q_W 当作额外自由方程。

新坐标
$$
X=dx,\quad L_s=8n^3R^2d,\quad Y=L_sW,
$$
$$
A=U_d+3dX,\quad B=-V_d-2dX
$$
给真正全 Q[n] 首一式
$$
Q_X=X^2+2B_KX+dH_\infty,
$$
$$
\widetilde E=3dB^2+6dRAX-3nRBX,\qquad
\widetilde F=4cR^2d^2A^2X,
$$
$$
Q_Y=Y^2-\widetilde E Y-\widetilde F.
\tag{I1}
$$
因此
$$
\mathcal B=\mathbf Q[n,X,Y]/(Q_X,Q_Y)
$$
在整个 Q[n] 上自由四元，固定基为 (1,X,Y,XY)。这是在原支持局部化以前的全基事实；后继取八原理想不宣称仍自由。

独立保
$$
\epsilon_X=X-dx,\quad\epsilon_Y=Y-L_sW,\quad
\epsilon_W=W-x^2z,
$$
$$
E_\alpha=2n^2cRx\alpha-cA_x,\qquad
E_\beta=2ncRx\beta-cB_x.
$$
令
$$
D_*=2n^2RX,\quad a_*=dA,\quad b_*=ndB,\quad z_*=\frac{ndY}{2},
$$
$$
R_\alpha=D_*\alpha-a_*,\quad R_\beta=D_*\beta-b_*,
\quad R_z=D_*^2z-z_*.
$$
源实际形成并逐项乘回
$$
R_\alpha=\frac d cE_\alpha+\epsilon_X(2n^2R\alpha-3d^2),
$$
$$
R_\beta=\frac{nd}{c}E_\beta+\epsilon_X(2n^2R\beta+2nd^2),
$$
$$
R_z=4n^4R^2\epsilon_X(X+dx)z-4n^4R^2d^2\epsilon_W-\frac{nd}{2}\epsilon_Y.
\tag{I2}
$$
只显式出现的 c 分母是旧单位。

若 Δ_X f=(f(X)-f(dx))/(X-dx) 表示有限多项式差商，则
$$
Q_X-d^2q_x=\epsilon_X(X+dx+2B_K),
$$
$$
Q_Y-L_s^2q_W
=\epsilon_Y(Y+L_sW-\widetilde E)
-\epsilon_X[L_sW\Delta_X\widetilde E+\Delta_X\widetilde F].
\tag{I3}
$$
两差商由实际多项式精确除法保存并乘回；不反 εX 或任何新头。

最终机器原标签包含
$$
(E_\alpha,E_\beta,\epsilon_X,\epsilon_Y,\epsilon_W,q_x,q_W)
$$
这七条完整 coordinate/model 来源，随后按已刊有限公式回原 K、q_z、ν1 及定义误差。

## 3. 同一点十原值与八个固定正乘来源

内部算子系数 a=-d/(2n)，b 是同一个原内部系数，另记
$$
\omega=\frac z2+\alpha(Rn\alpha+R\beta-d^2/n),\quad
J_{\rm op}=\beta b+\omega,\quad
h=4n\beta-c,
$$
$$
C=c\alpha-4nz,\quad
L_\eta=4ndRC,
$$
$$
W_\eta=R\{2d^2z(c-4n\beta)+ncR[z(1-4\beta)-2d\alpha^2]\},
\quad B_\kappa=L_\eta b-W_\eta.
\tag{I4}
$$
这里不反 b、β 或 Jop；Lη 的付款是既成原 κ 恢复，不能在裸 B 中倒其范数。

4109 三条完整原 mean 值记 M0,M1,M2。源完整逐项写出每个 Ai、Bi、Ci 和 Mi=Ai b²+Bi b+Ci，而不是只采用最高系数。设
$$
p_m=2\beta-1,\quad A_q=4n\beta-2n-1,
$$
$$
M_q=M_0-4nM_1=-2hb^2+B_qb+C_q,
$$
$$
\mathcal L=p_mM_0-2A_qM_1=\ell b+\ell_0,
$$
$$
\mathcal L_2=hM_2+\frac{A_2}{2}M_q=\ell_2b+\ell_{20}.
$$
所有 Bq、Cq、ℓ、ℓ0、ℓ2、ℓ20 在源中由完整实际 Mi 形成并精确核等。固定前三值
$$
F_L=\ell W_\eta+\ell_0L_\eta,\quad
F_Q=-2hW_\eta^2+B_qL_\eta W_\eta+C_qL_\eta^2,
$$
$$
F_T=\ell_2W_\eta+\ell_{20}L_\eta
$$
有未取 Bκ 商的普通式
$$
F_L=L_\eta\mathcal L-\ell B_\kappa,
$$
$$
F_Q=L_\eta^2M_q-B_\kappa[-2h(L_\eta b+W_\eta)+B_qL_\eta],
$$
$$
F_T=L_\eta\mathcal L_2-\ell_2B_\kappa.
\tag{I5}
$$

完整 P/N 用同一个三点首一代数
$$
v^3-v^2+2nzv-z=0,\quad e=v^2-v,\quad
\tau_\triangle(1,v,v^2)=(n,1/2,1/2)
$$
形成。真实第四点仍保留。核矩阵为
$$
K_{\rm tri}=
\begin{pmatrix}
4(J_{\rm op}-b)/R&
2a+2(2n+1)b/R-8nJ_{\rm op}/R&2a\\
*&-4a-8nb/R+16n^2J_{\rm op}/R&2J_{\rm op}/z\\
*&*&4(2nJ_{\rm op}-b)/(zR)
\end{pmatrix}.
$$
同点完整行是
$$
\mathcal G(v)=((1,v,e)K_{\rm tri},\,\alpha+\beta v+e).
$$
D 行是 (T,0)，不替成 (T,1)。

对完整四点函数 Z=(x0+x1v+x2e,yD)，X0=x0-yD，源采用完整真式
$$
8P(Z)/R=-4ndX_0^3-6dX_0^2x_1-6dzX_0x_2^2
-6zx_1^2x_2+3zx_1x_2^2+4nz^2x_2^3.
$$
N 使用 4093 的全部十项对称矩阵，等于原
$$
N_G(Z)=\tfrac12\tau((d_{\rm vec}-F)Z^2)-\tau Z\,\tau(d_{\rm vec}Z)
+F(\tau Z)^2+\tfrac14\tau(ZDZ).
$$
没有删掉第四列或最后交叉项。取同一首一余式系数
$$
N_G(\mathcal G(v))=N_0+N_vv+N_ee,\quad
P(\mathcal G(v))=P_0+P_vv+P_ee.
$$

对 b 次数≤3的任意 f=Σfj b^j，定义
$$
f^+=\sum_{j=0}^3f_j L_\eta^{3-j}W_\eta^j,\quad
D_f=\sum_{j=1}^3f_jL_\eta^{3-j}
\sum_{k=0}^{j-1}(L_\eta b)^{j-1-k}W_\eta^k.
$$
实际源精确返回 Lη³f-f+=BκDf。对 f=zNj,z²Pj 全六条形成
\(\mathsf N_j,\mathsf P_j\) 和真实普通商。

十个规范原标签固定为
$$
M_0,M_1,M_2,N_0,N_v+M,N_e+M,
P_0+2Mz,P_v+2M(1-2nz),P_e+2M,B_\kappa,
\tag{I6}
$$
M 是一个独立共同变量；物理回填 M=4m³，其中 m=mphys/γ 是同一个已付尺度，不能分别选立方根。

八个完整输入按顺序为
$$
F_L,F_Q,F_T,\mathsf N_0,\mathsf N_v-\mathsf N_e,
\mathsf P_0-2z^2\mathsf N_v,
\mathsf P_v-2z(1-2nz)\mathsf N_v,
\mathsf P_e-2z\mathsf N_v.
\tag{I7}
$$
权重 wt(α,β,z)=(1,1,2)，固定界
$$
(6,7,7,16,15,20,19,18).
$$
源先形成全部八值，实际逐项证明它们等于 I6 的十项普通组合，并保存全部 actual NUM、DEN。前三行组合是 I5，后五行用上述 Df；例如
$$
\mathsf P_0-2z^2\mathsf N_v
=L_\eta^3z^2(P_0+2Mz)-2L_\eta^3z^3(N_v+M)
+B_\kappa(-D_{z^2P_0}+2z^2D_{zN_v}).
$$
其它四行在源中保存同样完整的十项系数，先逐字乘回后才进入模块。

## 4. 实际分母和每个权值的未取商正乘

对一个完整 f，源先把各 α^iβ^jz^k 系数规范化为 Q(n) 的实际分子/分母，只允许原 n、R 因子。按这些实际分母求首一 LCM μf，并保每个 μf/den 的精确商；同时证明它与完整 Rat 的规范分母相同。此处只清原系数分母，不是在模块里倒一个未知 n 头。

定义
$$
\mathcal T_w(f)=\mu_f\sum f_{ijk}(n)a_*^ib_*^jz_*^k
D_*^{w-i-j-2k}\in\mathbf Q[n,X,Y].
\tag{I8}
$$
所有指数非负，逐单项检查。实际八个多项式 Fi=Tw(fi) 都先形成。

令 Dj(s,t)=Σr=0^(j-1)s^(j-1-r)t^r，D0=0。每个单项的完整普通身份是
$$
\begin{aligned}
&(D_*\alpha)^i(D_*\beta)^j(D_*^2z)^k-a_*^ib_*^jz_*^k\\
={}&R_\alpha D_i(D_*\alpha,a_*)(D_*\beta)^j(D_*^2z)^k\\
&+R_\beta a_*^iD_j(D_*\beta,b_*)(D_*^2z)^k\\
&+R_z a_*^ib_*^jD_k(D_*^2z,z_*).
\end{aligned}
\tag{I9}
$$
乘其实际系数和剩余 D* 正幂后相加，得到 μfD*^w f−Fi 的全部三个乘子。它们以完整有限 DAG 保存；不展开巨大终端乘子，不把只有 profile 的量当作真实系数。

## 5. 固定字面支持，逐项真实付款

唯一支持为
$$
\begin{aligned}
S={}&ndRc\,XY\,
\mathcal T_1(\alpha)\mathcal T_1(h)
\mathcal T_2(C)\mathcal T_2(J)\\
&\cdot\mathcal T_4(D_{\rm sep})
\mathcal T_5(P_T)\mathcal T_{14}(I_{\rm tri})
\mathcal T_{15}(\mathsf N_v).
\end{aligned}
\tag{I10}
$$
十四项都采用其真实完整多项式，未先在 B 取代表再声称单位。β、b、B、H∞、Jop、任何新的 Mi 头不列入支持。

这里
$$
J=R(n\alpha^2+\alpha\beta+z/2),
$$
$$
D_{\rm sep}=-4+(4n^2+36n-27)z-32n^3z^2,
$$
$$
\begin{aligned}
P_T={}&\alpha^3+(\beta-4nz)\alpha^2\\
&+z[4n^2z+2n\beta^2-(2n+3)\beta+1]\alpha\\
&+z\beta(\beta-1)^2+z^2(2n\beta-R).
\end{aligned}
$$
PT 是三个真实单位 Ti=α+βvi+vi²−vi 的同点乘积，特征系数未取商误差按有限对称展开返回，不取它的未知范数逆。

J 的准确来源是 4063 的真实 Jp，不是 Jop。令
$$
J_p=2\mu_p^2-\tau p^2,\quad
C_p=\sum p_i-2\mu_p,\quad V_p=\Lambda-R\delta\mu_p,
\quad W_p=n(p_Ap_Bp_C)\Lambda.
$$
原证明完整给
$$
1=(C_pV_p/W_p)J_p+\mathcal T_p
$$
且 Tp 是完整原 FP15、FH10、ED、ε0³、εmε0² 的普通组合。取真实
$$
\epsilon_i=p_i-g_DT_i,\quad \mu_a=\tau_\triangle T,\quad
J_a=2\mu_a^2-\tau_\triangle T^2,
$$
有未取商式
$$
\Delta J=J_p-g_D^2J
=4g_D\mu_a\tau\epsilon+2(\tau\epsilon)^2
-2g_D\tau(T\epsilon)-\tau\epsilon^2+g_D^2(J_a-J).
$$
于是
$$
1=g_D^2(C_pV_p/W_p)J+\mathcal T_p+(C_pV_p/W_p)\Delta J.
\tag{I11}
$$
所有 pi 由同一真实 K4 边、κi、vi 付款；gD、Λ 和 Wp 全为旧实际单位；不反 μp。

Dsep 的普通来源是实际三邻值差：
$$
\Delta_v^2=\operatorname{disc}\prod_i(v-v_i)=zD_{\rm sep}+\epsilon_{\rm sep}.
$$
εsep 是原 u、σ2−2nz、z 定义差的有限多项式；故
\(1-zD_{\rm sep}/\Delta_v^2=\epsilon_{\rm sep}/\Delta_v^2\)。
不把判别式在未限定模型上任意宣为单位。

令 Ktri 的前三个独立项为 u0,u1,u2，j=Jop，a=-d/(2n)。实际
$$
F_{\rm tri}=z^2\det K_{\rm tri}
=\frac{4z(2nj-b)}R(u_0u_2-u_1^2)-4u_0j^2
+8au_1jz-4a^2u_2z^2.
\tag{I12}
$$
源独立乘回完整三阶行列式并形成其 b≤3 的正乘 Itri，保存
\(L_\eta^3F_{\rm tri}-I_{\rm tri}=B_\kappa D_{\rm tri}\)。
原三条实际边给
$$
\Delta_v^2\det K_{\rm tri}
=2L_{AB}L_{AC}L_{BC}/\gamma_{\rm Gr}^3+\epsilon_{\det},
$$
εdet 保全部真实行差、λ、矩、Jop 和 κ 恢复费用。这才支付 Itri；不是由未知参数 norm 支付。Ftri 的 wt≤8，正乘后 Itri 的 wt≤14。

最后，真实同 m 式
$$
\mathsf T_m=\mathsf N_v+4m^3L_\eta^3z
$$
给
$$
1=-\mathsf N_v/(4m^3L_\eta^3z)+\mathsf T_m/(4m^3L_\eta^3z).
\tag{I13}
$$
X=dx、Y=Ls x²z 的原定义费用也保留，不能在裸代数里反 X 或 Y。

### 5.1 规范支持与真实支持的区别

对每个 Tw(f) 同时保存
$$
T_{\rm true}=\mu_fD_*^w f,\qquad
T_{\rm true}-\mathcal T_w(f)=\sum R_\bullet Q_\bullet.
$$
将 I10 中的八个 Tw 换成对应 Ttrue，得到实际原单位表达式 Strue。固定乘积差逐项保存
$$
S_{\rm true}-S
=\sum_i(T_{i,\rm true}-T_i)
\prod_{j<i}T_{j,\rm true}\prod_{j>i}T_j.
\tag{I14}
$$
Strue 的旧付款包括全部 I11–I13 和实际 X/Y 定义。即使规范 S 在商中等于零，也不能凭零代表称其为原单位；必须使用 I14。

## 6. 全部三十二列，准确理想而非八向量线性包

八源、实际分母、I9 和全部十四个支持先形成，之后按 i=0,…,7、基 (1,X,Y,XY) 固定顺序形成全部
$$
F_i,\ XF_i,\ YF_i,\ XYF_i.
$$
每列先除 Y 的首一 QY，再除 X 的首一 QX，保存
$$
b_jF_i=\sum_{\ell=0}^3M_{\ell,ij}(n)b_\ell
+A_{ij}Q_X+B_{ij}Q_Y.
\tag{I15}
$$
所有系数在 Q[n]，所有普通余商在 Q[n,X,Y]。没有逆新 n 头、位置范数、X、Y 或 H∞。全部 32 列完成才进入任何 Hermite。

因为初始 B 真为 Q[n] 自由四元，M 的 Q[n] 列模等于八 Fi 在 B 中生成的完整理想，不是只保八个标量的线性包。

## 7. 固定完整 Hermite 与真正的有限 Q 长度

按行 3、2、1、0 自下而上。每行取尚活动列中第一条非零列，交换到最后活动位；随后按原位置顺序扫描所有其它活动列。

对当前行 a,b，完整 Q[n] Euclid 给
$$
g=sa+tb,\quad a=ga',\quad b=gb',
$$
并作两列变换
$$
(P,C)\longmapsto(sP+tC,-b'P+a'C).
$$
行列式 sa'+tb'=1。Euclid 只除非零 Q 常数首项来首一化；不进入 Q(n) 求主元逆。保每步全部余式、商及 32 维原列标签。

处理所有活动列后首一化该主列，以同一规则递归余行。最后作上三角普通多项式余式整理。完整保两向
$$
MV=H,\qquad HT=M.
\tag{I16}
$$
第二式逐一将原 32 列对 H 作普通短除，全部余量必须为零。第一式四列逐项实际乘回。每个 H 列再用 I15 返回八 Fi、QX、QY；其系数是完整多项式，不只是秩记号。

如果实际秩小于4，报告完整已成列模和无有限长度，不擅取 δ 或测试替代目标；不能据此宣原物理图非空。旧非零必要 R_K 仅作为固定输入的先验背景，本次不重新生成或求解那个目标。

实际秩4时，
$$
\delta=\sum_{i=0}^3\deg H_{ii}
$$
是整个 Q 商的确切维数，原参数厚度全部保留。固定 Q 基由第 i 行 n^j，0≤j<deg Hii 给出。不能用初始自由四元代数把最终长度误写成4。

在该有限代数，S 局部化为零当且仅当 S 幂零，幂零指数≤δ。因此唯一测试 S^δ 完整保支持的 nil 厚度；δ0=1 的约定是目标 S^0=1，不是另开目标。

## 8. 唯一目标及有限 ordinary DAG

只在全 Hermite 后用二进制幂形成 S^δ；每次乘法同时作 I15 的首一余式和完整 H 余式，不先展开无限 n 环中的巨大 S 幂。

每份证书准确记
$$
A=a+\sum_iA_iG_i,\quad B=b+\sum_iB_iG_i
$$
其中 Gi 是八 Fi、QX、QY。乘法标签用
$$
AB-ab=\sum_i(A_iB+aB_i)G_i.
\tag{I17}
$$
第一项中的 B 是完整真实表达式，不是规范代表 b。再加实际 ab 的模型/H 余商。这防止零代表导致原费用丢失。

固定 S 的每一因子先取得这样的证书，再按原顺序相乘；目标的字面 DAG 必须等于同一 SUPPORT_NODE 的 δ 次二进制表达式。δ0 的 literal1 由完整 H 返回。

若余量非零，报告整个八源必要商与 Sδ 非成员，不尝试增加幂、换支持、换顺序、拆 n 因子或加入新源，也不把“八源非空”解释为完整原 P/N/physical K 非空。

若余量零，得到
$$
S^\delta=\sum_{i=0}^7C_iF_i+C_XQ_X+C_YQ_Y.
\tag{I18}
$$
用 I9、I2、I3，全部返回十个规范原值与七个坐标/model 原费用。特别 Fi 的替换号为
$$
F_i=\mu_iD_*^{w_i}f_i-\sum R_\bullet Q_{i,\bullet}.
$$
三个误差乘子取负号，不能只回正乘主项。

随后用 I14 和有限幂差
$$
S_{\rm true}^\delta-S^\delta
=(S_{\rm true}-S)\sum_{j=0}^{\delta-1}
S_{\rm true}^{\delta-1-j}S^j
\tag{I19}
$$
回同一指数的真实旧单位目标。幂差和以二进制有限 DAG 形成，δ0 时为0。零代数也走这条原来源，不以裸 0=1 代原证书。

## 9. actual NUM/DEN、普通清分母和全原环恢复

机器回返首先保 I6 的十个真实规范 Rat 值和 I2–I3 的七个 coordinate/model 值。每个都分别保存完整 NUM、actual DEN，并实际核 DEN·RAW=NUM。

从一个 RAW 乘子 A 返回 NUM 时，系数取 A/actual DEN，不能把规范代表的分母替成另一个仅模 Q 相等的量。随后对全部 17 个乘子和真实目标同时清实际分母。

### 9.1 全实际分母的有限结构性返回

终端每个 DAG 叶的实际分母只允许下列原已付首一原子：
$$
n,\quad n-1=-d,\quad n-\tfrac12=R/2,\quad
n-\tfrac32=-c/2,\quad z.
\tag{I20}
$$
对每个完整叶逐次精确整除并乘回，剩余必须是1。任何其它因子都会令本次明确失败，不能临时加入支持。

加法处取这五个实际指数的逐项最大值，保存左右精确倍数；乘法处指数相加。这里的“分母”是该有限表达式的完整结构性分母，未宣称巨大最终表达式已做全局公因子约除；它足够清除每条实际叶的分母，所有普通等式都保留。只在叶处取消原 Rat 的实际共同因子。

统一 common 分母 Dcom 为目标和全部 17 标签的有限结构性 LCM。最终得
$$
D_{\rm com}\,S_{\rm true}^{\delta}
=\sum_{i=0}^{16}A_i\,\operatorname{NUM}(G_i)
\tag{I21}
$$
的完整普通多项式 DAG。Dcom 全部由 I20 的真实原单位正乘构成；每个 Ai 为同一个真实 DAG 的实际多项式分子及精确倍数，不能拿 hash 代系数。

大型展开不写入仓库，也不声称本次展开了巨大终端乘子。运行时保所有实际叶、除式、两向 H 变换、DAG 节点及有限规则；stdout 只 profiles/hashes/counts/时间。结果若成功，普通1由 I21 和已有各单位的完整原证书相乘/有限幂差得出，不需要追加数学运行。

### 9.2 矩、非邻、λ 与实际 K 不省略

I6 的 Mj、Nj、Pj 在命名参考矩商中形成。其完整原环回填沿 4090 §9、4093 §7 与独立非邻勘补，不能把本次规范等式叫作未取商的自由 Gram 恒等式。

令 t 为原非邻值除实际 2m 尺度，u=Σvi−1，σ=Σi<j vi vj，z 为同三根乘积。真实基础差为
$$
r_2=E_w/(4m^2),\qquad
r_3=(2C_w+3mE_w)/(8m^3),
$$
$$
m_1=\tfrac12-dt,\quad m_2=\tfrac12+r_2-dt^2,\quad
m_3=\tfrac12+r_3-dt^3,
$$
$$
\sigma-2nz
=u+2(1+u)r_2-2r_3+2dt[\sigma-(1+u)t+t^2],
$$
$$
m_{j+3}=(1+u)m_{j+2}-\sigma m_{j+1}+zm_j.
\tag{I22}
$$
所有高矩和特征短除费用按 I22 在同一三个实际根上返回，不选嵌入、不额外添加均值。

真实
$$
H_a=\begin{pmatrix}
n&m_1&m_2-m_1\\
m_1&m_2&m_3-m_2\\
m_2-m_1&m_3-m_2&m_4-2m_3+m_2
\end{pmatrix}
$$
与参考 H 的逆差
$$
H_a^{-1}-H^{-1}=-H_a^{-1}(H_a-H)H^{-1}
$$
用原权和真实邻值差付款。真实 X_a 的六项、E_s、εmat、εD、εN 在 4090(45)–(52) 明列；特别它们是同点原矩误差的有限式，不是新自由方程。

在已取非邻/矩定义商内，
$$
\lambda-Ra=-2N_w^0/(zn),\qquad
J_{\rm op}-(\beta b+\omega)=E_D/R-4d\alpha N_w^0/(znR).
\tag{I23}
$$
尚未取商时 I23 再保 4090 的 u、εN、εD 费用，和
$$
N_w^0=H_w/(4m^2)-t\,DN((v,0))[e_D]
-t^2\,dR(\mu_a-F)/2.
$$
完整 D 节点仍为
$$
P_D=C_D-8m^3t^3,\qquad N_D=H_D-4m^3t^2.
$$
任何源对 λ、Jop 的替换都用上述真实差的有限逐坐标差商。

Bκ 的来源沿整 κ 的三边原恢复，保全部 ED/RD/moment/physical coordinate 费用。q_x、q_W、Eα、Eβ 的反向来源沿 4101/4106；εx=T_Kx−1 的独立定义费也保留。上述七个 coordinate/model 标签不是额外扩大原理想的无来源项。

实际共同 Gram 尺度由同一条真 AD 边恢复
$$
\gamma=L_{AD}/T_A,\qquad m=m_{\rm phys}/\gamma,
$$
其余五条真实 K 匹配保 4093(30)–(31)，不删第三条内部边。真实同 m 式保
$$
\mathscr M_{\rm phys}
=4m_{\rm phys}^3T_A^3L_\eta^3z+L_{AD}^3\mathsf N_v,
$$
$$
\begin{aligned}
\gamma^3\mathscr M_{\rm phys}
={}&L_{AD}^3[\gamma^3\mathsf N_v+4m_{\rm phys}^3L_\eta^3z]\\
&-4m_{\rm phys}^3L_\eta^3z\,\epsilon_{AD}
[L_{AD}^2+L_{AD}\gamma T_A+\gamma^2T_A^2].
\end{aligned}
\tag{I24}
$$
这样 I13 使用同一个物理 m，未给各点另选立方根。

### 9.3 对已返回实际 DAG 的纯有限回填

回填时固定坐标次序，每个多项式单项用
$$
A^j-B^j=(A-B)\sum_{k=0}^{j-1}A^{j-1-k}B^k.
$$
实际有理叶用
$$
\frac A d-\frac{A_*}{d_*}
=\frac{d_*(A-A_*)-A_*(d-d_*)}{dd_*}.
$$
每次乘法保
$$
AB-A_*B_*=(A-A_*)B+A_*(B-B_*).
\tag{I25}
$$
实际旧分母均有已列普通付款。对任何已返回的有限 DAG，I22–I25、I2–I5 和固定旧原证书构成完整、有限的原环普通回填算法；不需要后续未知消元，也不把未执行的旧费用展开冒记为这次机器已核。

两层声明必须区分：

1. 本次机器实际形成、精确核对并返回的十规范源、七 coordinate/model 源、全部 NUM/DEN、32 列、H 双向及 I21；
2. 以上准确已刊普通原身份提供的有限原 K、尺度、非邻、矩、λ/κ 回填。

即使只使用八个必要值，成功的普通单位证书足以排原命名 K0 图；反向非成员不说明完整原图存在。

## 10. 固定执行阶段与可返回边界

阶段顺序固定如下，不自适应换源：

1. START；完整真实 P/N 与三 mean；六条 b≤3 正乘；全部八值、十原标签和 actual NUM/DEN 先成。
2. 全 Q[n] 初始 QX/QY；完整 I2/I3；所有八个加权多项式及 μ；固定十四项支持、J/Dsep/Itri/Tm 真实来源及 I14。
3. 全部 32 列，按八源外循环、基 (1,X,Y,XY) 内循环；全部 I15 先返回。另保存基乘法的全部16模型返回。
4. 全 QQ[n] Euclid/扩展列 Hermite，处理所有活动列；两个完整变换 I16、H 各列到八源+两模型的实际回返；实际 δ。
5. 唯一 Sδ；每次乘法全部模型/H 余商与原 tags，δ0 literal1；不测试其它幂。
6. 成员时八源正乘/坐标全部回退、真实支持幂差、全 actual NUM/DEN、实际 I20 清分母和 I21。非成员时完整报告必要商，停止这一固定目标。
7. FINAL 准确范围；不把完整 R150 或普通 ISP 宣称完成。

所有 phases、打印、分母计算共用绝对120秒和1GiB。内时钟异常、SIGALRM、内存、assert、类型或其它错误都保真实退出/已成前缀；外135只作外部回收。未返回阶段不视为已成，不续旧尾或分段补模块。若是具体已知实现错误，只由 root 按根规则保存原失败并明确修复次数；本输入不自设绕过记录的重试。

## 11. 输出和归档边界

stdout 只打印 metadata：阶段、真实用时、源/列/矩阵和实际分母 profiles/SHA、H 对角度、两向 map hashes、δ、唯一目标余量、DAG数、原标签及实际旧因子指数。无可再生大系数 payload。

机器保留的全部数学内容是实际对象，不是 profile：
- 完整 Rat 源、NUM/DEN、实际 μ 与每个精确商；
- 八值正乘商、全部单项有限差；
- 全32列及模型商、全部 Euclid 记录、H两个完整变换；
- 16个基乘法返回、目标每次乘法的真表达式与有限 tags；
- 全原17个实际多项式标签、actual denominator factor-return、完整多项式 DAG。

仓库只存源、输入、真实 run/job/attempt、源/input身份、退出/资源/阶段/hash 等小 metadata。完整临时 stdout 由 root 按规则处理，不把大乘子展开入仓库。

若返回 SUCCESS，准确结论是该原 u0/κ/K0 命名面 ordinary unit，含所有 H∞/权/支持零纤维与 nil 厚度；其它 K 非零原图继续保留。若非成员或资源中止，严格按真实已成范围登记。

## 12. 文本身份与入口

候选源文件：Kzero-wholeQQn-eight-full32-FIRST.py  
Git blob：15e522488a27eeaf5ac08e626a836bd2bb91e0b1  
UTF-8：51,245 bytes，1,206 行。  
SHA256：7f2b9d3908ac29b2bae366a3495a4590cf782322230b8bf55eba0e970cceafd6。

首次执行前静态修订仅为原源第 1003–1004 行的两组普通乘子显式 list 快照，避免后续 Strue 幂差的原位更新改写早期 S^δ 记录。数学来源、目标、算法、次序和预算未变；原候选没有登记或执行。

另一次执行前静态修订仅把 clear_dag 的递归 DFS 改为显式 stack：先压父返回帧、再右子帧、再左子帧，故实际仍按左、右、父的同一后序形成。已缓存节点直接跳过；每个首次访问节点先 tick；leaf、实际 LCM-add、乘积分母三种公式及全部普通返回规则不变。此改动消除 Python 默认递归深度的人为限制，不调整数学输入、Hermite 算法、唯一目标或预算，未设置 recursionlimit，亦未执行数学代码。

源已仅用文本方式保存、哈希并逐字 fetch 比对，未 import、AST 或执行。对应本输入的 Git blob/SHA 在保存后另报 root；它不写入自身内容形成循环身份。

root 在注册时填写唯一 invocation、固定 source commit、实际 runtime 与 PYTHONPATH。不得为探接口预运行任何源段。FLINT 采用本会话已成功 runtime 的固定版本，由 root 使用既有依赖；本 agent 不下载/试装/导入探测。

这份 source/input 的新数学来源是新增 κ 条件后的原八值及整个 Q[n] PID 商，不是冻结3971、4075、4049、3988等入口的算法/预算替换。已成旧页只作为完整普通定义和付款支持，不重报其已成数学。
