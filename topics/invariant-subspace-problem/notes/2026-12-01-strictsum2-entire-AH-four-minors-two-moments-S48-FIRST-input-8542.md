# R150：整个 AH 四子式与两条真实矩来源的唯一 S^48 FIRST — 完整固定输入与 ordinary 返回

AI-assisted research definition — 2026-12-01 UTC.

状态：执行前完整静态定义；本文成稿时执行、导入、AST、pilot 均为零。
只有 root 登记后的一次独立数学工作流可以运行。
不能将此源放入纯文字 publisher。

## 1. 冻结身份、范围与预算

候选 stem：
r150-strictsum2-entire-ah-four-minors-two-moments-s48-first-8542。

完整源：
f5207c1c8bf6692328811044830822fcf5e8e1c5，
41049 B，1106 换行，
SHA256 9e1b502dc4afbfdfa209d8629d054d763e5370d59dabe84907cbc5321af0925d。

固定参数 JSON：f2748f7c31cfcc5d5317934b74d1550812a96857，
3151 B / 94 换行，
SHA256 03272f671d136b27d35b131bb4a1c3cdd605e0324d2744a71d4929b6a6770827。
JSON 与本文分别保存。
源的所有参数已字面固定，源不读 stdin；
JSON 是外部核对件，不是另一个可变参数入口。

本次唯一目标是整个 QQ[w,nu] 上、十项实际支持乘积的 48 次。
总数学预算 900 秒，地址空间上限 6 GiB，外层总边界 960 秒。
所有来源形成、支持形成、GB、完整列、唯一目标、原返回、
证书哈希与输出都计入同一次预算。
没有隐藏预探、接口调用试验、换素数、换根、换算法或重启。

实际 runtime 固定 Python 3.12.14 / python-flint 0.9.0。
所用基础 mpoly API 只取自已实际成功的旧源前缀；
没有执行新接口预探。
新 GB、多除、矩阵与 DAG 算法在本文完整论证，
不声称因为 API 曾使用，新的数学目标就已经核成。

准确原范围仍是严格总和二、唯一二加二四邻 Ui=2m 补面：
$$
\mathfrak J=I+(p)+(\ell_{ab}:0\le a<b\le4).
\tag{I1}
$$
全部实际 P/H、四 mean、K/Gamma/query/self、
原二十八余式包括 FbarZ、以及实际尺度共同保留。

本次不是以下旧入口的重试或尾续：

- 3897/general-six、3971、3988、4049/S960；
- 4075/three-plus-two、4123/wholeQQn-PID；
- 4231 裸第五幂四 Hankel 单位的已完成单变量目标；
- 4267 J0=0 三纯源 S15 的已完成目标；
- 任何其它资源冻结尾。

新来源是 4279 两条真实高矩纯底式。
4231 的旧付款只作为已经成立的原物理父证书使用；
本次不再求那四个第五幂子式的 Bezout。

## 2. 准确数学父来源与有限性依据

源固定引用以下不可变正文。

- 4275：50ac4c2c0aa2778eecbfdc6286973666e66e127e。
  全四加一射影 Hankel 方案长度 48；
  全 affine AH 是它的开部，长度至多 48，包含全部 nil。
- 4279：399731b5d7db3d8fcbaeb73ae96d57689e991d59。
  eta_k、二次根差、C4 一次头的普通付款，
  两个真实纯底来源 EK/EQ 与全六矩双向。
- 4274：74ffa8f0790dc3e94021f552ab2a7d62a4de7994。
  四条实际 K、全 P/H/四 mean 与原尺度同点返回。
- 4248：0b194b04e817516b93cac9265ffe626e4698aa9f。
  六个真实矩、cj、点差、Gamma 的原付款与全部坐标差。

本次先保整个 AH，不挑其 QQ 因子、根、约化分量或最大半单商。
若 d=dim_QQ AH，则 0<=d<=48。
商中所有重数均属于这 d 个完整基坐标。

支持空性若成立，则支持乘法算子在整个有限商上幂零，
幂零指数至多商的 QQ 长度，故不超过 48。
这给固定目标 S^48 的合理性。
不能用这个论证预判本次目标一定属于原理想。

## 3. 固定 K、Sym5 与全部四个初始原子式

置 R=QQ[w,nu]。
K0 与六系数升幂基完全采用 4279 式(2)。
程序显式保存 K0 的有理逆，并完整核 K0*K0inv=I。
不在运行时选择一个参数主元来倒入 K 的未知头。

令 S_n 为 Mw=[[w,-1],[1,0]] 的第 n 对称幂。
所有系数按升幂齐次基，程序用有限二项式公式形成 S5 与其逆，
并核全 36 条矩阵乘积恒等。
然后
$$
K=S_5^tK_0S_5,\qquad J=K^{-1}=S_5^{-1}K_0^{-1}S_5^{-t}.
$$
定义
$$
u=Je_0,\quad v=Je_1,\quad b=v+\nu u,
$$
$$
V_0=K_0^{-1}\operatorname{coef}\bigl((T-w)^4-\nu(T-w)^5\bigr).
\tag{I2}
$$
程序核 S5 b=V0。

取 H(V)=(V_{r+c})，0<=r<=2、0<=c<=3。
固定全部四个初始来源
$$
M_0=M_{012}(V_0),\ M_1=M_{013}(V_0),\
M_2=M_{023}(V_0),\ M_3=M_{123}(V_0).
\tag{I3}
$$
顺序不变；没有先筛其中两个或选一个点域。

同一个实际坐标协变给
$$
H(b)=S_2^{-1}H(V_0)S_3^{-t}.
$$
程序完整核该矩阵和四个 Cauchy–Binet 子式组合。
因 det S2=1，当前帧每个三子式都是四个原 Mj 的显式多项式组合。
这些实际系数保在普通记录中。

## 4. 递推与 h/k 的唯一正清分子

记
$$
\Delta=b_0b_2-b_1^2,\quad
S_N=b_0b_3-b_1b_2,\quad
P_N=b_1b_3-b_2^2.
$$
于是 S=SN/Delta，P=PN/Delta，Q=T²-ST+P。

程序核
$$
\Delta b_2-S_Nb_1+P_Nb_0=0,\qquad
\Delta b_3-S_Nb_2+P_Nb_1=0,
$$
$$
\Delta b_4-S_Nb_3+P_Nb_2=M_{012}(b),
$$
$$
\Delta b_5-S_Nb_4+P_Nb_3=M_{013}(b).
\tag{I4}
$$
最后两条通过第 3 节完整 Cauchy–Binet 返回全部四原标签。
不省略这层帧运输。

置 k_r=K5r，h_r=K4r，aw=12-6w-2w²，bw=w(w-2)(w+6)。
真实 K 给 k3=w*bw、k4=k5=h5=0、h4=-2k3。
这些在源中逐条核验。

按 4279 同一个首一 Q 短除，固定正清分子
$$
K_0^\flat=\Delta^2k_0-P_N\Delta k_2-S_NP_Nk_3,
$$
$$
K_1^\flat=\Delta^2k_1+S_N\Delta k_2+(S_N^2-P_N\Delta)k_3,
$$
$$
H_0^\flat=\Delta^3h_0-P_N\Delta^2h_2-S_NP_N\Delta h_3
-P_N(S_N^2-P_N\Delta)h_4,
$$
$$
H_1^\flat=\Delta^3h_1+S_N\Delta^2h_2+
(S_N^2-P_N\Delta)\Delta h_3+
(S_N^3-2S_NP_N\Delta)h_4.
\tag{I5}
$$
程序不执行有参数除法来构造它们。
全部正清短除身份以三元 T 系数的有限数组逐项回乘核验。

再定义
$$
\mathsf K=b_2K_1^\flat+b_1K_0^\flat,\qquad
\mathsf H=b_2H_1^\flat+b_1H_0^\flat,\qquad
\mathsf D=\Delta\mathsf K.
\tag{I6}
$$
于是
$$
\eta_k=\mathsf K/\Delta^3,\quad
\eta_h=\mathsf H/\Delta^4,\quad
f_*=\mathsf H/\mathsf D.
$$
这些等式的原单位来自 4279 式(12)–(17)；
程序没有将数学上的短除分母当作自由参数单位。

## 5. 真四次、rho 与 C4 的固定完整分子

定义
$$
\mathsf L=2k_3\mathsf D,\qquad
G_r=\mathsf H k_r-\mathsf D h_r,\quad 0\le r\le4.
\tag{I7}
$$
G(T)=sum G_r T^r，程序核 G4=L。
所以真正的首一四次 g=G/L。

接着
$$
\mathsf A=b_w\mathsf D,\qquad
\mathsf R=(6a_w-2\nu b_w)\mathsf D-3b_w\mathsf H,
$$
$$
N_r=\mathsf A v_r+\mathsf R u_r,\quad0\le r\le5,
\qquad \mathsf Z_\rho=\mathsf R-\nu\mathsf A.
\tag{I8}
$$
rho* =R/A，n*=N/A。
rho*-nu=Zrho/A 的付款来自原 rho-nu 及 4279 的完整差；
不是新的裸参数逆。

C4 的分母 LA，升幂四个分子固定为
$$
U_3=\mathsf L N_0,\qquad
U_2=\mathsf L N_1+G_3N_0,
$$
$$
U_1=\mathsf L N_2+G_3N_1+G_2N_0,
$$
$$
U_0=\mathsf L N_3+G_3N_2+G_2N_1+G_1N_0.
\tag{I9}
$$
这里 G3/L=-sigma1，G2/L=sigma2，G1/L=-sigma3，
故四个正号与 4279 的前四矩式完全一致。

对这个三次按同一个 Q 再短除：
$$
\widehat C_0=\Delta^2U_0-P_N\Delta U_2-S_NP_NU_3,
$$
$$
\widehat C_1=\Delta^2U_1+S_N\Delta U_2+
(S_N^2-P_N\Delta)U_3,
\qquad \mathsf B=\mathsf L\mathsf A\Delta^2.
\tag{I10}
$$
于是 C0=C0hat/B，C1=C1hat/B。
源完整核 Delta² U=Qclear*Qquot+C0hat+C1hat T。

## 6. 两个真实原来源，不是自由附加行

固定新增两个多项式
$$
\boxed{
N_K=\sum_{r=0}^4G_r u_{r+1},}
$$
$$
\boxed{
N_Q=\Delta\widehat C_0^2+
S_N\widehat C_0\widehat C_1+
P_N\widehat C_1^2.}
\tag{I11}
$$
它们满足准确的真实分母身份
$$
N_K=\mathsf L\,\mathcal E_K,\qquad
N_Q=\Delta\mathsf B^2\,\mathcal E_Q.
\tag{I12}
$$
两个分母都是已付款的实际多项式乘积。

EK 的来源是 4279 式(41)–(43)：
n*(Tg) 的完整六矩误差，减 b(Tg) 的原方向递推误差，
只除原 rho*-nu。
EQ 的来源是 4279 式(29)–(39)：
前四矩/四次系数全误差、真实 C4(xi') 单位、
原 i 二次和 C4(xi) 的完整差。

反向完整六矩用该稿式(45)–(49)；
没有把未恢复的 n3、n4、n5 留作“自动相容”。

程序先完整形成固定六原序
$$
(M_0,M_1,M_2,M_3,N_K,N_Q)
\tag{I13}
$$
并记录每个实际多项式的全部系数、degree、SHA。
之后才开始任何理想运算。
没有先做全四 AH 的一个分支，看到结果再决定形成哪条高矩源。

## 7. 固定十项 S 的全部实际付款

S 严格是下列十项按固定顺序的乘积：

1. w；
2. bw；
3. Delta；
4. Knum=mathsf K；
5. Zrho=mathsf R-nu mathsf A；
6. C1hat；
7. DQhat=SN²-4PN Delta；
8. HN=det(N_{r+c})，0<=r,c<=2；
9. DG=Res_T(G,G')；
10. RK=Res_T(G,k)。

其中前两项由 4246/4248 的全图两 primitive 原证书支付。
Delta 来自真实方向 DeltaB/d1²。
Knum=Delta³ eta_k，用 4279 式(15) 的实际 k(xi)/u_xi 见证。
Zrho=A(rho*-nu)；
C1hat=B C1，用真实三 rest 的 cj*g_phys'(xj) Lagrange 逆；
DQhat=Delta²(S²-4P)，用原两根差平方和 Q(xi) 全误差。

后三项不是未知范数：
$$
H_N=\mathsf A^3\det H(n_*),
\qquad
\det H(n_\rho)=c_bc_cc_d\prod_{j<l}(x_l-x_j)^2+\text{原误差},
$$
$$
D_G=\mathsf L^7\prod_{i<j}(x_i-x_j)^2+\text{原误差},
$$
$$
R_K=\mathsf L^3\prod_{j=i,b,c,d}k(x_j)+\text{原误差}.
\tag{I14}
$$
n*-nρ 的差用真实 rho 恢复；
g-g_phys 的差用完整四点 Lagrange；
k(xj) 用实际 Uj/Gammaj 及完整查询定义差。
因此每一个值均是此前实际旧单位乘积加原来源，
没有在一个自由根扩张上假定所有共轭值都非零。

源以固定升幂系数构造两个 7×7 Sylvester 行列式。
Bareiss 的中间除法每次均验证商乘原多项式除数等于原分子，
这是 QQ[w,nu] 整环中的精确多项式除法，
不是在参数除数非零纤维上局部化。
所有零头纤维继续保留在最终实际多项式中。

A、L、B 所有因子由 w、bw、Delta、Knum 和非零 QQ 常数构成。
不反 Hnum、C0hat、xi 或某个尚未付款的 mean 头。

源保存十个实际因子的完整系数。
S 本体以这些实际因子的有限乘积 DAG 保存，
不必展开 S 的大二维系数，更不展开 S^48。
这个 DAG 不用任何因子的规范余式代替实际因子。

## 8. 完整 AH 的固定 QQ 算法与普通标签

源只对四个 Mj 构建整个 AH 的 Groebner 基。
约定单项式 w^a nu^b 的次序键为 (a+b,b,a)，取最大者为首项。
这是固定的分次字典序，不在运行中切换顺序。

初始四行全部按 (I3) 顺序加入。
每个非零余式只除它的非零 QQ 首系数；
不除任何参数多项式来使一行首一。

新 S-pair 按
(lcm 总次数、nu 次数、w 次数、原两行编号)
的固定优先队列处理。
每个非零余式严格扩大首项理想，故标准 Buchberger 过程终止。
若预算先到，则只报告已返回前缀，整个未返尾冻结。

每次多除都同时保存完整商：
$$
p=r+\sum_i q_iG_i.
\tag{I15}
$$
程序在实际 QQ[w,nu] 中展开右端并核等于 p。
r 的每个单项均再次验证不被任何当前首项整除。

每条 Gi 带六个普通原标签，后两标签在这个阶段为零。
因此 (I15) 逐步返回原四 M，而不是只属于某个中间 GB 理想。
原列表/字典的后续原位变化不作为已存证书的依据；
记录中的标签与操作数都作不可变 tuple 快照。

完成后，对最终每对基行的 S-pair 再作完整余式零验证，
并逐条核四个原 M 的余式为零。
这些是同一次预算内的 GB 正确性核验，
不是新的数学目标或第二次尝试。

若首项理想含 1，另完整返回
$$
1=\sum_{i=0}^3U_iM_i.
\tag{I16}
$$
这是原 QQ 多项式的结构性单位证书，不能写成零代数中的“0=1”。

否则，从首项理想枚举全部 standard monomial。
两个纯变量首项幂必须都存在；
程序核 d<=48，保全部 d 个基坐标。
不选一个场、一个 Jordan 块或一个约化点。

## 9. 全两源乘法列与完整残余代数

先将 NK、NQ 对整个四 M 基取普通余式。
若 rK=NK-sum q_iGi，rK 的六原标签为
第 4 个单位标签减这次普通余商；
rQ 同理。
这里“第 4”按源码的从 0 开始编号。

对全部 d 个 standard monomial e_j，
固定先列 K 后列 Q，形成完整 2d 列
$$
\operatorname{NF}(e_jN_K),\quad
\operatorname{NF}(e_jN_Q).
\tag{I17}
$$
程序实际可乘已带普通误差的 rK/rQ，
每列的原六标签同步减去本次余商。
全部 2d 列必须先形成，才进入任何 QQ 消元。
即使前列已经包含 1，仍扫描后面所有列。

这完整列空间恰是 AH 中的理想 (NK,NQ)：
AH 的任意元素都由全部 d 基坐标表示，
故全部倍数已经包含，无需猜一个次数截断。

按固定列序执行完整 QQ 列消元。
每个新主元只除实际非零有理数，
并把新主元列对全部原 2d 列的组合实际回乘核验。
完成后所有 2d 原列均再次回返，不删除依赖列或零列。

源还形成整个残余商的 w、nu 两个乘法矩阵。
每个矩阵列附四 M 普通余商和两源全部列的实际组合；
核理想空间在 w、nu 下稳定，并核两乘法矩阵交换。
因此必要商的剩余域次数和 nil 都保留。
这些矩阵不是对实际物理环的非空性证明；
全 P/H/mean 等其它来源尚未计入这个新小输入。

## 10. 唯一 S^48 目标及真实表达式误差

对一个实际多项式表达 x，记录
$$
x=r+\sum_{\ell=0}^5\epsilon_\ell F_\ell,
\qquad F=(M_0,M_1,M_2,M_3,N_K,N_Q).
\tag{I18}
$$
r 是整个 AH 的规范代表。
x 本身的 DAG 节点必须绑定实际多项式叶及所有实际操作数。

乘两个这样的记录时，
$$
\begin{aligned}
xy-r_{\rm new}
={}&x(y-r_y)+r_y(x-r_x)\\
&+(r_xr_y-r_{\rm new}).
\end{aligned}
\tag{I19}
$$
第一项明确乘真实 x，不是规范 r_x。
第三项由 (I15) 完整 QQ 回乘验证。
程序逐节点记录 (I19) 的实际两输入、规范两输入、
全部误差标签和实际输出节点。

先按固定十项顺序形成 S，
再只用固定二进制乘法形成 S^48。
代码独立构造实际表达式的相同二进制乘积节点，
核二者引用同一个 actualTarget。
整个过程中从未展开高次 S^48 的二维系数。

如果某个实际支持的规范代表为零，
(I19) 仍完整保留它与实际支持的差；
不能把规范 0 冒称原已付单位。

若 AH 本身为零，
先取得独立的 (I16)，再将该原 1 证书整体乘真实 S^48：
$$
S^{48}=\sum_i(S^{48}U_i)M_i.
\tag{I20}
$$
单独保存原 1 余商、真正 target 节点和正乘规则。
两个真实源和十项支持仍在此前已经完整形成；
零底环不是省略实际输入的理由。

若实际 S 多项式本身字面为零，源码单独输出该标志。
它不以这个事实单独宣称物理排空；
原支持单位及其定义误差仍必须按第 12 节接回。
这与“规范余式为零”明确区分。

## 11. 完整列空间中的一次目标返回

对规范 target 使用已完成的整个 2d 列空间，
只解这一次固定目标。
实际 QQ 回乘验证
$$
r_{\rm target}-r_{\rm remainder}
=\sum_{j=0}^{2d-1}c_j\,\operatorname{column}_j.
\tag{I21}
$$
c_j 全是实际 QQ 数值，不含未知参数逆。

结合每列普通标签和 (I18) 得
$$
\boxed{
S^{48}=r_{\rm remainder}+
\sum_{i=0}^3A_iM_i+B_KN_K+B_QN_Q.}
\tag{I22}
$$
所有乘子是有限多项式 DAG，有完整实际 QQ 叶，
可依有限 add/multiply 规则唯一展开。
最后的巨大二维式不另做无必要整体展开；
每个非形式步骤已有 (I15)、(I21) 的完整 QQ 回乘。

程序再核全部 DAG 子节点在父节点前已经定义，
每个多项式叶绑定实际系数，每个终端标签都有效。
没有 fresh witness 只挂名字或 parent/mapping 而没有实际像的缺口。

若 remainder 非零：
返回完整余商、余式 SHA、完整乘法矩阵、d 与列空间秩。
member=false 不排空原物理图；
不改 S、次数、顺序、资源或算法再试同一个输入。

若 remainder 为零：
(I22) 是唯一请求目标的 ordinary 证书。
它不要求裸 AH 商为零，也不要求两真源在不施支持时产生 1。

## 12. 实际分母正乘及原物理来源

终端必须使用 (I12) 的实际多项式分母：
$$
\boxed{
S^{48}=\sum_{i=0}^3A_iM_i+
(B_K\mathsf L)\mathcal E_K+
(B_Q\Delta\mathsf B^2)\mathcal E_Q.}
\tag{I23}
$$
程序将两个系数 DAG 分别右乘实际 L 和实际 Delta B² 的叶。
它们不是在 AH 中规范化后的分母代表。

四 M 通过 4246/4275 的真实 Sym5/Hankel 组合返回
原方向 B=d1b、原四子式、十个实际 RNC 线性头。
每个方向/帧定义差保留，不能把当前 b 的三子式直接叫原固定系数。

EK 的全原返回依次是：

1. G/L 是同一个实际 g，h/k 和 fi 的差由 eta_k 付款返回；
2. rho* 的差保原 rho、第一平移 a1、b1、Ui 与 Gamma 定义费；
3. n*(Tg) 保全部六个真实矩和四实际点的 g 值；
4. b(Tg) 保四条方向递推及 h/k 余式；
5. 只使用原 rho-nu 与其完整恢复差付 rho*-nu。

EQ 的全原返回依次是：

1. C4-Ctilde 的前四矩/四次系数差按 4279 式(29)；
2. C4(xi)=DeltaC(xi)；
3. C4(xi') 的逆是三 actual 值
   cj g_phys'(xj) 的旧逆 Lagrange，不是自由范数；
4. C1 的单位证书保 Q(xi) 和两 qC 值之差；
5. 直接用
   EQ=C1² Q(xi)-(C1xi+C0)(C1xi-C0-SC1)，正号不变。

所有新逆均用各原 aa#-1 误差有限下降，
不是只在原理想饱和中返回。
D1、实际幅度、真实点差、原 K 与 raw 尺度的费用，
逐项取上述父稿同一分量的证书，不能迁其它图的同名头。

S 的普通单位证书用第 7 节十项的实际证书相乘。
记 SS#=1-E_S。
当 (I22) 的余式为零时，
$$
\boxed{
1=(S^\#)^{48}
\left[\sum_iA_iM_i+(B_KL)E_K+(B_Q\Delta B^2)E_Q\right]
+E_S\sum_{j=0}^{47}(SS^\#)^j.}
\tag{I24}
$$
全部实际坐标和 raw 尺度替换差在同一个有限 DAG 上施多项式差商，
因此真正返回 1 属 J。

这一最后物理桥是已完成纯证明的应用；
源不冒称数值程序另外展开了所有原 Gamma/K/raw 变量。
程序实际核验范围是 QQ[w,nu] 的全六来源、支持多项式、
完整 AH/列空间以及 ordinary 有限 DAG。

## 13. 支持、厚度与失败边界

本输入没有反任何未付款的 Groebner 参数头：
所有首一化只除 QQ 常数，
Bareiss 只做可核的全多项式整除。
没有用 det 非零猜满秩，也没有把 rank 缺陷猜成一个物理解。

整个 AH、完整 2d 列、完整剩余乘法矩阵保全部 nil。
没有把 a1=0、十头零或 p=0 的条件搬到外面；
它们就是本次准确命名面。

任一时限、内存、实现或输出边界使完整 FINAL 未返回，
均按实际最后 stage 记录缺失尾。
不把前缀的来源形成、局部秩或某个余式当作全部普通闭合。
不提高资源、换算法、换素数、删源、改支持或分段重播这条尾。

该一次新输入有自己冻结的 900 秒 / 6 GiB 总预算。
没有挪用或重置旧 FIRST 的资源记录。

## 14. 输出与证书保管

stdout 固定上限 65536 B，只含阶段、维数、次数、
实际回乘数量、member 标志和哈希。
全部实际多项式叶的系数、GB 普通商、完整列变换、所有乘法矩阵、
实际多项式叶、普通系数 DAG 与最终六标签均留在同次 RAM 证书。

最终对完整数据作无损规范 JSON 流式 SHA256，
不导出系数 payload，不另写一个有数学内容的巨大仓库文件。
共享叶和表达式只以不可变 ID 引用，
哈希覆盖全部原数据，不能删去未用源或未使用的列来缩证书。

JSON 核对件与源都先 create/fetch 核字节。
源不读 stdin，从而不存在由空 stdin 意外改掉输入的途径。
root 在单独数学工作流登记真实 source、JSON、本文与预算后，
才可进行唯一首次实际执行。
