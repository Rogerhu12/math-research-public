# R150：等基边整 Ψ 图的唯一全常数域普通返回、整个等基边排除与一般基边差单位

日期：2026-12-01（UTC）。会话 Astra-ISP-8542378f-20261127。  
作者：stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。

本篇记录第4170条唯一实际数学调用的完整成功，并把它的最终普通证书接回原等基边理想。写作只读取已返回回执和已审 source/input；未运行、导入、AST、重播或另取系数。先前日志读器的内存中止不属于数学调用，未据此重跑数学。

## 1. 准确定理与原理想

令 $\mathscr R$ 为本题 essential-four、rank $H_5$、全单位真实支撑 $3A+B+C$ 的原坐标环，$I=I_{311}$ 为完整原条件所生普通理想。固定物理 $K$、三个实际位置、$A$ 的三阶 germ、原最高式、全部二阶式、mean、Gram、rank 和 essential 条件始终保留。

原 Frobenius 代数与 trace 是
$$
\mathscr A=\mathscr R[\epsilon]/(\epsilon^3)\times\mathscr R\times\mathscr R,
\qquad
\tau=(a,0,\kappa;b;c),\qquad a+b+c=1.
\tag{1}
$$
$\kappa,b,c$ 是原单位；不假定 $a$ 可逆。记两条基边为 $u,v$，并置
$$
\Delta=u-v,\qquad J=I+(\Delta).
\tag{2}
$$

第4136条已经给出整个原面上的两个普通排除
$$
1\in I+(u),\qquad 1\in I+(v).
\tag{3}
$$
因此 $u,v$ 各自在 $\mathscr R/I$ 普通可逆。本文证明进一步的
$$
\boxed{1\in I+(u-v).}
\tag{4}
$$
把这条有限普通身份按 $\Delta$ 收集，便得到
$$
\boxed{1=A_I+\Delta e_\Delta,\qquad A_I\in I.}
\tag{5}
$$
所以 $\Delta$ 在整个原311商中也成为普通单位。

结论关闭的是整个等基边面。一般 $u,v,u-v$ 都可逆的311图仍保原位置、高系数和其它相容条件；本篇不称整个311或普通 Hilbert ISP 已完成。等边证明内的 $m,g,h,e,\delta,L$ 等条件单位，也不作为单个单位迁入一般图；迁移的是完整身份(4)。

## 2. 直接依赖与同范围付款

本篇只组合以下已刊原证书和本次唯一返回。

1. 原十五源与全 Frobenius 环境：  
   R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-original-fifteen-source-recovery-and-monic-six-dimensional-environment.md，blob **e75f291baea3e8b5fa317966a8672289845d81d4**。
2. 第4136条整个单边零面和真实 $B/C$ 交换：blob **cadcf741678f3892c24068e3ea01a919e959e3b8**，给(3)。
3. 等基边六个低源及完整 odd 乘积：canonical **b4a4b6ada7cbd88e1079ebce84a772222f18e0bd**。
4. 第4150条整个 $\Psi=0$ 面九个实际一次 $D$ 来源：  
   R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-equal-base-edges-other-odd-factor-whole-face-nine-original-linear-D-sources-and-free-quadratic-recovery.md，canonical **aa6cb1d3a193bae20638d01aa68cb7180ba65663**。
5. 第4149条整个等基边的 $\ell,\Lambda,L$ 普通付款：  
   R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-equal-base-edges-other-odd-factor-cross-edge-zero-and-global-cross-edge-unit.md，canonical **a035029a7073854ab35d4730d8b829419a56d161**。
6. 第4154条整个交差零面排除及 $\Psi$ 回原理想：  
   R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-equal-base-edges-entire-zero-cross-difference-full-finite-m-ordinary-exclusion-and-global-odd-factor-recovery.md，canonical **b3fdfdae819d98787fd7a386b195b2d74e9c00ad**，actual main **b2a384106a7e2e3f77a9edf09bc70461ff8c3045**。
7. 第4162条真 $D/\xi$ 恢复、三个 $\xi$ 线性行和纯基头 Bezout：canonical **0e05aade8efcd410dfcadbb5da4ac78eca769785**。
8. 第4164条正确的两相容多项式、固定七列 $R$、首一三次及 $5m-2$ 付款：  
   R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-equal-base-edges-whole-odd-factor-two-polynomial-compatibilities-monic-cubic-and-finite-two-hundred-twenty-eight-core.md，canonical **b475de4971e3ca0d60f825dbe65366670c724656**，actual main **492abf3eefeb0866c730c6583bc5deb86fc0262a**。

停用的未刊 e5b4/fb490 草稿不在本证明中。其 $N_\sharp$ 漏项已经在4163记录；本次源码只用 b475 的正确完整系数。

以下在 $J$ 中按同一真实 Gram 整体除以共同单位 $v$，写 $u=v=1$。这是单位尺度运输，原 trace 权不变，不选平方根或新物理曲线。此规范中的
$$
\delta=w-r,\qquad
\Psi=g\ell(c-b)-2e^2(B-C)
\tag{6}
$$
与未规范变量的关系在第10节完整回填。

第4154条已给
$$
1=S_J+\delta r_\delta,\qquad S_J\in J,\qquad
\delta\Psi=R_\Psi\in J.
\tag{7}
$$
因此未取约化商就有
$$
\boxed{\Psi=r_\delta R_\Psi+\Psi S_J\in J.}
\tag{8}
$$
这正是本次全 $\Psi$ 模型可以接回整个等基边面的来源，而非选择乘积的一个约化分量。

## 3. 固定源码、实际执行和完整回执

事前冻结源码和输入没有在运行中变更。

| 项目 | 准确值 |
|---|---|
| 唯一登记 | 第4170条，main 466d980b88e0cecb94897a7e9f733821ffd21eca |
| invocation | ISP-8542-20261201-unit311-equal-base-whole-Psi-entire-R-all-fields-24-columns-first |
| Actions run / job | 46560598931 / 142346774008 |
| source blob | 226bd647d97d86f1b92f4ee345567bae4f835d28 |
| source UTF-8 bytes / 换行 | 152251 / 3439 |
| source SHA256 | 1cc72fc8e9eb5d229d51908d7ed7a113df9c3beb47296acc8205ee3a43b8c457 |
| input blob | 0f15269c0a779c0c596de1f684395af5a96d669c |
| input UTF-8 bytes / 换行 | 40946 / 1323 |
| input SHA256 | ae2e1fd1793a7b055c4dfdb5d2da12c5a9f91364daf3885bf69a4b7cbb7bf1b7 |
| 固定资源 | 单 PID；内层120秒；RLIMIT_AS 1 GiB；外层135秒 |
| 固定依赖 | python-flint 0.9.0 |
| startUTC | 2026-12-01T02:22:59.102344+00:00 |
| endUTC | 2026-12-01T02:23:32.240677+00:00 |
| 实际 elapsedSeconds | 33.091377805 |
| returncode / peakRSSKiB / stderrBytes | 0 / 794096 / 0 |
| 数学 stdout bytes | 109732396 |
| 数学 stdout SHA256 | 466104043040b396c9080e95a039ec4ab853b841f0a7fc067ba333f0dd205243 |
| 原完整 job log bytes | 109817854 |
| 原完整 job log SHA256 | cb34f76ec9600a83dadaf855ed2ec3d7b28ed34fed005595ae79b8b425994a42 |

数学前实际 pull/read 于 **2026-12-01T02:22:58.837547+00:00** 读取同一登记提交。
根 README blob **99c5ad8d06e939e6cfbbab1afdeffa5463f15f18**，
本题 README blob **5fbd905291dd044c88d35bd9c07ac0e586ff795a**，两者均未变。

完整有界回执、25个非 chunk 阶段、全部因子 profiles 和原恢复根见
[2026-12-01-unit311-entire-equal-base-Psi-FIRST-complete-return-8542.json](../notes/2026-12-01-unit311-entire-equal-base-Psi-FIRST-complete-return-8542.json)，
immutable blob **609a1040a49fda94d6a11817a2a8ddea80264b16**，85239字节。
本篇已只读该回执，并与冻结 source/input 的对应终端公式核齐。
98.9 MB 原 DAG 流未重复纳入课题仓库；其完整原日志和串接身份按以下记录保留。

完整输出不是只有最后一条成功旗标。原运行给出连续编号的 **2014** 个完整 DAG 块，合并字节数 **98946568**，原流 SHA256 为
$$
\texttt{f91a2ae94440ac646f03fa35787b8de8ef5286b7d390f424e1567ff22b6910b7}.
\tag{9}
$$
连续索引、实际串接 SHA 与 END、FINAL 所列值完全一致。

最终阶段准确为
$$
\texttt{FINAL\_ENTIRE\_EQUAL\_BASE\_EDGE\_PSI\_ORIGINAL\_ORDINARY\_UNIT}.
$$
最终实际 ordinary 目标节点为 **988308**；16个实际标签节点依次为 **988277,988279,...,988307**。它们对应全部15个原 RAW 和最后的 $u-v$，不是删减过的必要来源列表。

实际回执还给出：

| 完整对象 | 数量或状态 |
|---|---:|
| 全 QQ 因子 | 5 |
| 原指数总和 | 43 |
| 纯支持整面块 / 完整非支持字段 | 3 / 2 |
| 每个非支持字段完整列数及扫描数 | 24 / 24 |
| 两字段扫描最终 rank / 目标成员 | 各为3 / true |
| 全 actual modulus 返回 | 432 |
| 字段逆 Bezout | 8 |
| 最终 UF 指数 / S 指数 | 2 / 47 |
| Fopen | 1 |
| flat expression nodes | 991843 |
| 实际 QQ[m,y] polynomial leaves | 6817 |
| external leaves | 61 |
| shared containers | 591539 |
| source rules / original recovery rules | 307 / 8 |
| literal certificate maps | 2 |
| fraction rules | 195772 |
| old-unit operand returns | 56 |

实际完整系数对象在该次运行内保留并作对应局部精确回乘；输出保存全部有限 DAG 结构、操作数、同态映射和有界叶 profile。
后续只读解析又对591539个容器、991843个表达式、叶和外多项式引用、
全部表达式操作数拓扑、56个 paid-inverse 索引及两份同态表作完整结构检查，引用错误数为0。
这是对已有回执的读取和结构核查，不是再次执行数学源码。
第二份 literal map 明确含16个 unit-certificate bindings、837个证书操作数像和508个支持证明像；
第一份是无 paid-inverse 子节点的原 template 同态。243个实际 CP 支持付款均有记录。本文不把 profile/hash 当作代数验证，也不声称所有最终高次乘子已经另导出成全系数表。

后续日志读器曾因把 stage 记录误按 kind 分组并累积大 payload 而内存中止；这是成功数学之后的读取问题。本篇没有将其记为数学失败，亦没有用再次数学调用补取日志。

## 4. 实际十五源、两个完整首一关系与八行

记
$$
g=3m-1,\quad h=2m-1,\quad e=m-1,\quad t=5m-2,
\qquad d_y=2y-m,\quad s_y=3y-5m+1,
$$
$$
L=\frac{md_y}{2e^2},\quad
n=\frac{2m^3}{g},\quad a=1-n,\quad
z=-\frac{mhe}{g},\quad V=\frac{m^2h}{g}.
\tag{10}
$$
再置
$$
\sigma=\frac{h^2L}{m},\quad k=\frac{2e^2\sigma}{g},\quad
\Lambda=\frac{nk}{2},\quad M=ny,
$$
$$
F=\frac{m^2y}{g}-\frac{mh(m-2)}{2g},\qquad
D_0=\frac{4h^2s_y}{g}.
\tag{11}
$$
$F$ 始终是同一原 $D1$ 的 half trace；相容多项式另写 $\mathcal F,\mathcal G$。

第4162条的纯基头 Bezout 给既约
$$
\xi_*=\frac{A_\xi}{B_\xi},\qquad H_\xi=A_\xi+B_\xi.
$$
程序保完整环境
$$
\mathbb Q(m,y)[\kappa,\kappa^{-1},\eta,\delta]/
\left(\eta^2-\frac{A_\xi}{H_\xi},
\ \delta^2-\frac{D_0H_\xi}{\kappa B_\xi}\right),
\tag{12}
$$
初始基为 $1,\eta,\delta,\eta\delta$。不选根、嵌入或约化商。
$\eta=0$ 推出 $\xi=0$；$\xi=0$ 的拉回是 $\eta^2=0$，不能把这两个普通理想等同。

实际参数是
$$
b=\frac n2(1-\eta),\quad c=\frac n2(1+\eta),
$$
$$
B=y+\sigma\xi_*+\sigma(1+\xi_*)\eta,\quad
C=y+\sigma\xi_*-\sigma(1+\xi_*)\eta,\quad
\ell=\frac{2k}{n}(1+\xi_*),
$$
$$
\theta=\eta(1-2L),\quad
w=\frac{1+\theta}{2}\delta,\quad
r=\frac{\theta-1}{2}\delta,\quad
\nu=-mL\eta\delta,\quad q=-zL\eta\delta/\kappa.
\tag{13}
$$
$p=z/\kappa$，并由实际 $B,C,d_2$ 反向恢复 $h_{\rm G},j,s$。
五行是
$$
\begin{aligned}
T_0&=(p\epsilon^2;1;1),&
T_1&=(-2p\epsilon+q\epsilon^2;w;r),\\
T_2&=(p+q\epsilon+s\epsilon^2;h_{\rm G};j),&
T_B&=(1+w\epsilon+h_{\rm G}\epsilon^2;0;\ell),\\
T_C&=(1+r\epsilon+j\epsilon^2;\ell;0).
\end{aligned}
\tag{14}
$$
程序由(1)(14)完整形成
$$
D(X)=(aX_0+\kappa X_2)T_0+\kappa X_1T_1+\kappa X_0T_2+bX_BT_B+cX_CT_C,
\quad d=D1,\quad F=\tau d/2,
$$
$$
P(X)=\frac12\tau X^3-\frac32(\tau X)\tau X^2+(\tau X)^3,
$$
$$
N(X)=\frac12\tau((d-F1)X^2)-(\tau X)\tau(dX)
+F(\tau X)^2+\frac14\tau(XDX),
$$
$$
E=aT_0^2+2\kappa T_0T_2+\kappa T_1^2+bT_B^2+cT_C^2
-2Dd-2d^2+4Fd.
\tag{15}
$$
特别保留 $T_1$ 的 $-2p\epsilon$ 曲率项，
$P_2=DP(T_0)T_2+D^2P(T_0)[T_1,T_1]/2$，
$N_2=B_N(T_0,T_2)+N(T_1)$ 的全部两项。

固定十五原标签顺序为
$$
(P_0,P_1,P_2,P_B,P_C,N_0,N_1,N_2,N_B,N_C,E_0,E_1,E_2,E_B,E_C).
\tag{16}
$$
只对指标 $2,7,12$ 乘 $\kappa$，其余不乘，得到 $\kappa^{w_i}{\rm RAW}_i$。
全部15值先形成，7个实际零标签仍完整留位；
每项保真实分母
$$
\kappa^{w_i}{\rm RAW}_i=(a_i+b_i\eta)/d_i,\qquad
a_i,b_i,d_i\in\mathbb Q[m,y].
\tag{17}
$$
这里 $b_i$ 是分子系数，与 trace 权 $b$ 分开。

固定八行按顺序是
$$
\begin{aligned}
J_0&=\kappa E_2|_*,&J_1&=\kappa N_2|_*,&
J_2&=bE_B|_*+cE_C|_*,\\
J_3&=bP_B|_*+cP_C|_*,&
J_4&=bN_B|_*+cN_C|_*,\\
J_5&=\eta(P_B-P_C)|_*,&
J_6&=\eta(N_B-N_C)|_*,&
J_7&=\eta(E_B-E_C)|_*.
\end{aligned}
\tag{18}
$$
星号表示完整 $D,\xi$ 恢复。前三是恢复后的真 $K_E,K_N,K_W$；
后三值为 $\xi_*O_P,\xi_*O_N,\xi_*O_E$，保留
$\eta^2(1+\xi_*)=\xi_*$ 的全部费用，不反 $\eta$。

写 $J_i=N_i/D_i$，所有八个实际分子、分母保顺序。
源码精确返回
$$
U_8N_i=\sum_{j=0}^{14}(A_{ij}+B_{ij}\eta)(a_j+b_j\eta)
+Q_i(H_\xi\eta^2-A_\xi).
\tag{19}
$$
$U_8$ 是实际分母 lcm 的已付正乘，不是省略的形式常数。
常数、$\eta$、$\eta^2$ 三个系数都已经精确回乘。

## 5. 原 R 来源、支持与一次完整因式

正确4164两相容多项式 $\mathcal F,\mathcal G$ 的全部系数由同次输入形成。
特别使用
$$
N_\sharp=md_yh^2(m-3)+hs_y(eg+m^2d_y)
=md_yE_\sharp+s_y(heg+3m^2d_y),
\tag{20}
$$
不能回到停用草稿的漏项形式。

完整普通桥为
$$
U_F\mathcal F=\sum_i f_iN_i,\qquad
U_G\mathcal G=\sum_i g_iN_i.
\tag{21}
$$
固定七列
$$
\mathcal F,y\mathcal F,y^2\mathcal F,y^3\mathcal F,
\mathcal G,y\mathcal G,y^2\mathcal G
$$
的完整伴随第一列返回
$$
A_R\mathcal F+B_R\mathcal G=R.
$$
故
$$
U_R=U_FU_G,\quad r_i=A_RU_Gf_i+B_RU_Fg_i,\qquad
\boxed{U_RR=\sum_i r_iN_i.}
\tag{22}
$$
$R$ 的理论次数上界76只是输入界；本篇不由上界或项数猜测实际因子。

固定支持恰为
$$
\boxed{S=(mgh e\,t)d_y s_yH_\xi.}
\tag{23}
$$
每个实际分母、$U_F,U_G,U_R,U_8$ 都先完成有限准确整除
$$
dQ=S^r.
\tag{24}
$$
其中 $d_y=2e^2L/m$；$s_y$ 由原 $P_2$ 和已付 $\delta$ 支付；
$B_\xi$ 先由更小旧支持付款，$H_\xi$ 再由真实 $\xi-\xi_*$ 原误差付款。
没有用 $H_\xi$ 循环证明 $B_\xi$，也没有倒未知 $\eta,\xi,F$、某个原头或 norm。

唯一完整 QQ 分解实际给
$$
\boxed{
R=c_{\rm fac}\,
\phi_1^4\phi_2^{15}\phi_3^{22}\phi_4\phi_5,\qquad
c_{\rm fac}=-911571542599532544.}
\tag{25}
$$
$\phi_j$ 按原程序固定完整有理因子次序标记，均保完整不可约字段；本篇不另求其系数或给它们重新命名。
实际 $R$ 为66次、45项，SHA256为
**99907648ea544f43242084697864f27f88725a2f0f9d4cf88951da9dd6aa5f17**。
五个完整因子的实际 profile 为：

| 本篇因子 | 次数 | 原指数 | 项数 | 返回类型 |
|---|---:|---:|---:|---|
| $\phi_1$ | 1 | 4 | 2 | 纯支持整面 |
| $\phi_2$ | 1 | 15 | 2 | 纯支持整面 |
| $\phi_3$ | 1 | 22 | 1 | 纯支持整面 |
| $\phi_4$ | 5 | 1 | 6 | 完整五次常数域 |
| $\phi_5$ | 20 | 1 | 21 | 完整二十次常数域 |

次数按原幂合为66，原指数合为43；这两个计数不混同。
全部 profile 和乘积来自原日志的只读提取，没有另作因式或系数计算。

前三因子是固定纯 $m$ 支持整面块，指数分别4、15、22。
各块先保全部实际模数余商，然后用
$$
S=\phi_jq_j,\qquad S^{e_j}=q_j^{e_j}\phi_j^{e_j}.
\tag{26}
$$
它们没有构造分母未定义的三维商，也没有假报24列扫描。

后两因子分别保整个
$$
K_{\phi_j}=\mathbb Q[m]/(\phi_j),\qquad j=4,5,
$$
以及首一三次
$$
q_3=\overline{\mathcal F}/\operatorname{lc}_y(\overline{\mathcal F}),
\qquad K_{\phi_j}[y]/(q_3).
\tag{27}
$$
真正首项
$$
[y^3]\mathcal F=-24m^4h^2e^2(5m-2)
$$
在这些字段由已付纯支持保证。没有对 $y$ 再分解、选根或去除重根。

## 6. 两个完整三维字段与唯一 S³ 目标

每个非支持字段全基固定为 $1,y,y^2$；24列为
$$
N_0,yN_0,y^2N_0,\ldots,N_7,yN_7,y^2N_7.
\tag{28}
$$
每列保 $\mathcal F$ 模型 cofactor 和完整 $\phi_j$ 余商。
全部24列先形成并核回，随后完整扫描所有24列；
两字段都实际得到 rank3，唯一字面目标 $S^3$ 为成员。
五次字段主元列为 $(0,1,3)$，24次扫描的秩依次为 $1,2,2$ 后21个3；
二十次字段主元列为 $(0,1,9)$，扫描秩为1、其后8个2、最后15个3。
提前出现满秩没有删去后续列或标签。

在整个三维 Artin 商中，局部化于 $S$ 为零即 $S$ 乘法算子幂零，
Cayley–Hamilton 因维数至多3给 $S^3=0$。
这个理由不假设约化，且先在完整字段使用，再回升 $\phi_j$ 原指数；
没有把厚系数环的自由秩3误当成相同 nil 指数。

每个字段实际 expanded 返回
$$
S^3=\sum_i a_iN_i+b\mathcal F+c\phi_j
\quad\text{于 }\mathbb Q[m,y].
\tag{29}
$$
所有系数域逆均伴随完整 QQ[m] Bezout 和实际模数 cofactor；
域逆不被称为原物理单位。

由(21)正乘 $U_F$，得到
$$
\boxed{U_FS^3=\sum_i(U_Fa_i+bf_i)N_i+U_Fc\phi_j.}
\tag{30}
$$
这一步保完整模型费用，不能用“域内 rank3”代替它。
两份(29)(30)都实际返回，连同全部真实 NUM/DEN 和后续原桥。
五次字段 expanded base 在1.3968666649999975秒返回，
二十次字段在2.1624748189999963秒返回。
完整六低源操作数在3.43201071秒、完整物理尺度/逆元/十六项操作数在4.198493880999997秒返回；
完整流 END 在30.704554423999994秒，FINAL 在30.704619941000004秒返回。
这些是在同一个120秒内的阶段记录，未另开证书输出预算。

## 7. 原重数、全积与八源目标

对任何已返 base
$$
T=\sum_i A_iN_i+B\phi
$$
及其原指数 $q$，使用
$$
G_q=\sum_{j=0}^{q-1}T^{q-1-j}(B\phi)^j,
\qquad
T^q=\sum_i A_iG_qN_i+B^q\phi^q.
\tag{31}
$$
所有底数、整数 $q$、几何和及标签都是实际有限 DAG 操作数。
原指数4、15、22、1、1没有平方自由化。

全积更新保
$$
T_{\rm acc}=\sum_iL_iN_i+B_{\rm acc}F_{\rm closed}.
$$
加入新原幂块后，字面
$$
T_{\rm acc}T_{\rm new}
=\sum_i[T_{\rm new}L_i+B_{\rm acc}F_{\rm closed}A_i]N_i
+B_{\rm acc}B_{\rm new}F_{\rm closed}\phi^q.
\tag{32}
$$
不需要反任何未知 CRT cofactor。

实际所有五块都完成，$F_{\rm open}=1$；
前三原指数和41、后两原指数和2，故
$$
T_{\rm acc}=U_F^2S^{47},\qquad R=c_{\rm fac}F_{\rm closed}.
\tag{33}
$$
再用(22)得
$$
\boxed{
U_RU_F^2S^{47}
=\sum_i\left(U_RL_i+\frac{B_{\rm acc}}{c_{\rm fac}}r_i\right)N_i.}
\tag{34}
$$
(33)只是中间积目标，(34)也只是八源层；
二者都不能裸称为最终原常数1。

## 8. 全十五 RAW、两模关系与真实 ξ/D 费用

将(19)逐项接入(34)，原十五层的目标先变为
$$
U_8U_RU_F^2S^{47}.
\tag{35}
$$
每个实际 $a_i+b_i\eta$ 再乘自己的 $d_i\kappa^{w_i}$ 回到(16)。
每个原电路节点都保完整四系数 normal form 和两个首一 cofactor，
不是仅在商(12)中核零。

令
$$
q_\eta=\eta^2-A_\xi/H_\xi,\quad
q_\delta=\delta^2-D_0(1+\xi_*)/\kappa,
$$
$$
E_\eta=\eta^2-\xi j_0,\qquad E_j=j_0(1+\xi)-1.
$$
完整普通恒等式为
$$
q_\eta=\frac{B_\xi j_0}{H_\xi}(\xi-\xi_*)
+E_\eta+\frac{A_\xi}{H_\xi}E_j,
$$
$$
q_\delta=\frac{Z+D_0(\xi-\xi_*)}{\kappa},
\qquad Z=D-D_0(1+\xi).
\tag{36}
$$
两个坐标费不被漏掉。最终实际坐标是
$$
j_0=1-\eta^2,\qquad \xi=\eta^2/(1-\eta^2),
\tag{37}
$$
所以 $E_\eta,E_j$ 的字面拉回严格为零；原运行在未施两首一关系的独立参数环中实际核了此事。

三个真实行保
$$
\kappa E_2=R_E+\alpha_EZ,\quad
\kappa N_2=R_N+\alpha_NZ,\quad
bE_B+cE_C=R_W+\alpha_WZ,
$$
$$
\xi-\xi_*=u_ER_E+u_NR_N+u_WR_W,
\qquad
Z=-\frac{8\kappa(1+\xi)}{3en}P_2.
\tag{38}
$$
所有 $\alpha_i,u_i$ 都是已付纯基上的实际完整系数。
因此(36)逐条回原十五源，不将 $D$ 或 $\xi$ 恢复免费加入理想。

全部原电路的 $\xi\to\xi_*$ 差使用有限乘积、幂差与两个实际逆操作数。
trace、$D,d,F$ 及五行同时变化。
星值十五标签保快照，后继没有用原位覆盖掩掉此前费用。

## 9. 六个低源的完整普通下降

未恢复坐标取 $(m,n,M,F,X,W,\nu,L,\eta,\delta,\kappa)$，
令
$$
b=n(1-\eta)/2,\quad c=n(1+\eta)/2,\quad
z=m-n,\quad V=m^2-n/2,\quad \Lambda=2z_*^2L,
$$
其中 $z_*=-mhe/g$；在未恢复 $n$ 前不把实际 $z$ 当 $z_*$。
完整反向参数
$$
B=(M+cX)/n,\quad C=(M-bX)/n,\quad\ell=\Lambda/(bc),
$$
$$
w=(W+c\delta)/n,\quad r=(W-b\delta)/n,\quad q=(\nu-W)/\kappa
\tag{39}
$$
和原 $p,h_{\rm G},j,s$ 都按同一真实 trace 形成。

六个完整原低恒等式为
$$
P_0=m^3-gn/2,\quad
E_0=n(1+2m)-4m^2-2M+4mF,
$$
$$
2N_0=-hM+2V(F-z)+\Lambda,\qquad
2P_1/3=2V\nu-hW,
$$
$$
E_1/2=(2F+2z-3m)\nu+(m+1)W-T,
$$
$$
N_1=\nu E_0/2+2zm\nu-eT+(-F-z/2+V)W+\Lambda(w+r)/2,
\quad T=bBw+cCr.
\tag{40}
$$
$\nu E_0/2$ 和 $\ell$ 交项均保。

恢复顺序固定为 $n,M,F,\nu,X,W$。写
$$
n_*=\frac{2m^3}{g},\quad V_*=\frac{m^2h}{g},\quad
M_*(F)=2mF+V_*(m-2),
$$
$$
K_F=\frac{2mh^2}{g},\quad
K_0=\frac{m^2h^2(m^2-5m+2)}{g^2},\quad
F_*=\frac{2z_*^2L-K_0}{K_F}.
$$
逐步在此前的准确像中，
$$
n-n_*=-2P_0/g,\quad M-M_*(F)=-E_0/2,\quad
F-F_*=-2N_0/K_F,
$$
$$
\nu-\frac g{2m^2}W=P_1/(3V_*).
\tag{41}
$$
例如未取商的 $M$ 差还含 $(1+2m)(n-n_*)/2$；
$\Lambda$ 差保
$$
\Lambda-(K_FF+K_0)
=2N_0+h(M-M_*)-(n-n_*)[2V_*-F+z_*-(n-n_*)].
\tag{42}
$$
这里 $F$ 是当前未恢复值，二次 $n$ 差没有被删掉。

前四步后，原 odd 乘积给
$$
\Psi\delta=\frac{2ng}{bc}N_1+
\frac{ng(z_*^2-ehV_*)}{bc\,hV_*}E_1.
\tag{43}
$$
因此用已付 $\delta$ 得
$$
X-X_*=-\frac1{2e^2\delta}
\left[\frac{2ng}{bc}N_1+
\frac{ng(z_*^2-ehV_*)}{bc\,hV_*}E_1\right],
\quad X_*=\frac{g\ell(c-b)}{2e^2}.
$$
最后
$$
W-W_*=-\frac n{2hV_*}E_1,\qquad
W_*=-\frac{\Lambda(c-b)}{2z_*^2}\delta.
\tag{44}
$$
每次都用当前真实源和完整 $15\times15$ 原标签矩阵；
所有前步差经实际有限差商运输，绝非把(41)当成未取商的无误差等式。

程序在五个独立变量 $m,L,\eta,\kappa,\delta$ 上核了13个物理参数的准确匹配；
未施 $R,\phi,\mathcal F,\eta^2,\delta^2$ 或特化数值。
完整电路同余因此连接恢复前后十五源。

## 10. 真实 v 尺度、全部分母与第十六原标签

对任意实际表达式，有限差分使用
$$
AB-A_*B_*=(A-A_*)B+A_*(B-B_*),
$$
$$
A^q-A_*^q=(A-A_*)\sum_{j=0}^{q-1}A^{q-1-j}A_*^j,
$$
$$
U^{-1}-U_*^{-1}=-(U-U_*)U^{-1}U_*^{-1}.
\tag{45}
$$
逆节点含原 $U,U_*$、两个逆、差商和原标签；
同态后的逆见证绑定为父见证的实际像，原误差同样绑定，
不是新造未解释的自由见证。运行返回两份完整 literal certificate map。

先对完整原电路作 $u\to v$，定义实际
$$
{\rm RAW}_i(u,v)-{\rm RAW}_i(v,v)=(u-v)Q_i.
\tag{46}
$$
再对同一 Gram 除共同 $v$，原 $P/N$ 乘 $v^{-3}$，mean乘 $v^{-2}$；
$\kappa,a,b,c$ 不按几何尺度变化。
原运行核了完整电路的结构齐次度。

十三个实际反向参数保
$$
m=b+c+\kappa p_{\rm raw}/v,\quad
\delta=(w_{\rm raw}-r_{\rm raw})/v,\quad
\nu=(\kappa q_{\rm raw}+bw_{\rm raw}+cr_{\rm raw})/v,
$$
$$
B=a+(\kappa h_{\rm raw}+c\ell_{\rm raw})/v,\quad
C=a+(\kappa j_{\rm raw}+b\ell_{\rm raw})/v,\quad F=F_{\rm eq}/v.
\tag{47}
$$
$d_2,s$ 使用真正 $2F=am+\kappa d_2+M$，没有额外自由 $F$。

令清分母前目标为 $T=t_{\rm num}/t_{\rm den}$，
完整16系数为 $A_i/d_i$，实际 $D_{\rm coeff}=\prod_{i=0}^{15}d_i$。
源码以 prefix/suffix 保存每个字面 $D_{\rm coeff}/d_i$，
并返回
$$
\boxed{
D_{\rm coeff}t_{\rm num}
=\sum_{i=0}^{15}
t_{\rm den}A_i(D_{\rm coeff}/d_i)\,\mathcal R_i,}
\tag{48}
$$
其中 $\mathcal R_0,\ldots,\mathcal R_{14}$ 是原(16)，
$\mathcal R_{15}=u-v$。这是最终目标节点988308的确切定义方式。

该目标继承 $U_R,U_8,U_F^2S^{47}$、各层 actualDEN 正清、原坐标代入和尺度因子；
它不是裸 $U_F^2S^{47}$，也不是先验常数1。
每个高次 QQ[m,y] 叶有完整运行内值，代入用固定双齐次有限式正清，
没有展开一个无法控制的全局巨型乘子再冒称已检查。

## 11. 从最终已付目标到原普通1

所有实际分母和(48)目标的因子均有同范围旧单位证书及本次实际支持付款。
每个原证书形式为
$$
1-Ue_U=E_U,\qquad E_U\in J.
\tag{49}
$$
若变量经恢复或尺度同态变化，使用父 $e_U,E_U$ 的实际像，
并加(45)所列完整旧/新差；本次56份 old-unit operand 返回对此保实际操作数。

有限乘积和幂按
$$
1-(UV)(e_Ue_V)=(1-Ue_U)+(Ue_U)(1-Ve_V),
$$
$$
1-(Ue_U)^q=(1-Ue_U)\sum_{j=0}^{q-1}(Ue_U)^j
\tag{50}
$$
逐条给最终目标 $T_{\rm raw}$ 的见证
$$
1-T_{\rm raw}e_{\rm raw}\in J.
\tag{51}
$$
(24)若 $dQ=S^r$，则可取 $e_d=Qe_S^r$；
其误差就是(50)的有限几何和。
所以实际分母付款不是未知头的形式反演，也不使用无限级数、根理想或点集覆盖。

(48)同时给 $T_{\rm raw}\in J$，于是
$$
1=T_{\rm raw}e_{\rm raw}+(1-T_{\rm raw}e_{\rm raw})\in J.
\tag{52}
$$
这就是(4)。在只先命名为 $J+(\Psi)$ 的模型层也成立：
先得 $1\in J+(\Psi)$，再用(8)逐项代回，同样得到(52)。

原 local 三阶 nil、两首一关系、全部 $\phi_j^{e_j}$、$\eta^2=0$ 的可能厚度、原实际位置及无穷远运输都未删去。证明只把必要原来源组合成普通1，额外真实条件始终保在完整原理想中。

## 12. 一般基边差付款与后继范围

由(52)展开有限普通表达式，按所有 $I$ 生成元与唯一额外生成元 $\Delta$ 收集，得到(5)。
不需要只在 $m=0$ 或 $p=0$ 图先付 $\Delta$；
也不把等边图任一内部均值头付款到一般不等图。

第4136条的(3)和本篇(5)共同允许后继在整个原311商使用
$$
u^{-1},\qquad v^{-1},\qquad (u-v)^{-1}.
\tag{53}
$$
对应逆均有原 ordinary 误差和有限乘子来源。
这正好接一般非零不等基边的真实六低源、三 minor cover 和九个一次 $D$ 原行；
那些新必要模型本身仍需其余原条件，不能由(53)称为空。

本次数学只有已登记的4170一次。全部五因子、原重数、局部 expanded base、完整积、两模型费用、$\xi$、六低源、actualDEN、$\kappa$、共同 $v$、原 $u-v$ 以及旧逆普通下降都实际返回。本文没有把此前或其它支撑的资源尾解释成成功，也没有增加数学调用。
