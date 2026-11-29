> **唯一实际结果（2026-11-29 UTC）：** edaf194e 源只执行一次，06:28:39.598605 至 06:30:39.680366，120.08162766799796 秒、SIGALRM −14。十二列及三十二个新 NP 必要式全部普通九原回返；仅首个 Pe norm 的61次首一化返回，首次 Pe/Po 联合 gcd 尚未返回。没有纯 e cover、整域终端或排空；整个未返回后尾冻结，不重排、不换算法、不补预算、不续域。见[正式完整结论](../results/R150-appendix-unit211-W-b0-f-zero-Gnu-zero-complete-twelve-columns-thirty-two-original-NP-minors-and-same-k-budget-boundary.md)和[小元数据](2026-11-29-unit211-W-b0-f-zero-entire-Gnu-zero-complete-NP-twelve-column-original-fibers-8542-execution-metadata.json)。下面保留原首次输入全文，源及数学目标未改。

# 首次输入：整 W/b0/f0/Gν0 的四个完整 NP、十二列与全部同点原纤维

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**状态：未执行；只有源码 AST 语法读取。** 本输入是整个新 $G_\nu=0$ 分支中四个此前未使用的 singleton N/P 原值。不是修复旧自由 f/mu0 失败输入，不续 JN、hatBN、Phi 或任何旧泛域/常数域尾。固定数学源零依赖，不读取旧源码、系数载荷或已成门的输出。

## 1. 唯一源码与资源

- 源 leaf：2026-11-29-unit211-W-b0-f-zero-entire-Gnu-zero-complete-NP-twelve-column-original-fibers-8542.py。
- Git blob：edaf194e45e3dba8daa71d1584d54e6b428c7114。
- 字节：39223；952行。
- SHA256：daad10f98a30c39686670c7ad8f0c31b440f95c2308c88e162b9da71112147ba。
- 仅本输入的一次数学启动：120秒、地址空间软硬界均1 GiB、外层135秒。
- 时钟在源码最前开始，导入和全部原定义重建同属该120秒；唯一 ITIMER_REAL，不重置、不嵌套、不延长。
- 固定 $\mathbb F_{1009}$，python-flint 0.9.0；无网络或文件输入。
- 本代理只执行了 ast.parse，未 import 或运行该数学源；源码已 create/fetch 逐字核回。

完整纯纸来源为[整 Gν0 的四个完整 NP 与十二列原模型](../results/R150-appendix-unit211-W-b0-f-zero-entire-Gnu-zero-four-complete-singleton-NP-and-twelve-column-original-model.md)，blob 0e577f618d6084b79df45f8b1ab647a18cf008f4；通用倒数模型为[完整 NV、三矩的二维原模型](../results/R150-appendix-unit211-W-b0-f-zero-inverse-mu-two-dimensional-original-NV-third-moment-model.md)，blob e6c45a237171801b03f2c492813acf70191680f4。两篇均只作证明来源，本源不读取它们的字节或任何数学输出。

## 2. 精确范围和旧单位

仍取当前真 W/b0/f0 图，令
$$
e=u-1,\quad Q=ek,\quad V_b=uk+2,\quad
\ell=\frac{u((k+2)^2-2ek)}{kV_b},\quad
m=u-\ell,\quad\delta=1-Q,\quad M=\delta\ell^2-m^2,
$$
$$
bc=M/(4\delta),\quad V_2=2u-\ell Q,\quad T_0=V_2-2u^2,\quad W=T_0/2,
$$
$$
J=2u(1-u)+\ell Q,\quad A_*=4uQ-J,\quad
P=(2-3u)V_2-Qu+2u^3,\quad
\Phi=T_0+4u-4+Q,\quad\kappa=uQ\ell/A_*.
$$
只用十八个原纯权单位
$$
u,e,k,Q,V_b,\delta,\ell,m,M,\Phi,
k+2,k+4,Q-2,T_0,A_*,J-Q,2u-1,P
\tag{1}
$$
及整个真 f0 上刚已付的 mu 单位。该1009许可来自[新 f–mu 赋值分离](../results/R150-appendix-unit211-W-b0-mu-1009-valuation-separation-and-f-zero-two-units.md)，不取旧特征零排除充当模1009单位。旧十八个单位的每个实际分母都会在源码中按 (1) 完整精除核回。

取
$$
\mu=2\lambda-3,\quad T=\kappa\mu,\quad w=\lambda-1-T,\quad
\nu=\mu^{-1},\quad
G_\nu=M\sigma-u\mu(\kappa-\ell).
$$
整新支由 $G_\nu=0$ 给
$$
\xi_0=\frac{u(\kappa-\ell)}M,\qquad \sigma=\mu\xi_0 .
\tag{2}
$$
不倒 $\kappa-\ell$、$\xi_0$、任何新的 NV 或 N/P 头。不额外使用原 $t,\sigma,D$、两个 NV 头的单位像。

## 3. 九个真正原式、实际 Gram 和同点代入

固定原列表为
$$
[G_\nu,\ P_{\rm err},\ E_2,\ E_{3,c},\ NV,\
 F_{Ne},F_{No},F_{Pe},F_{Po}].
\tag{3}
$$
其它原 N1、均值等仍保在物理系统中；(3) 只作为必要子系统，不宣布对整个原问题充分。

同一点原恢复：
$$
S=\frac{(1-u)T_0-\lambda P}{Q},\quad
L_P=P(T+\ell)+T_0S+bc\Phi t=P_{\rm err}/3,
$$
$$
t_P=-\frac{P(T+\ell)+T_0S}{bc\Phi},\quad
V=S+bct,\quad
x=\frac{(u-\ell Q)V-mW}{M},\quad
y=\frac{\ell W-uV}{M},\quad A_1=-2S.
$$
整个 $\rho^2=\delta$ 双列代数保留。源直接使用
$$
g_0=(0,0,p,q),\quad g_1=(0,A_1,r_B,r_C),\quad
g_B=(p,r_B,0,t),\quad g_C=(q,r_C,t,0)
$$
的真实双数乘法，$r_B=X-(1-\ell)p-ct$ 等，并完整构造原 N4 与中心 P3。N4 中两个 $F_2$ 项是
$-F_2\tau(v^2)+2F_2\tau(v)^2$；本图再核 $F_2=0$。真 dual E1 的字面式是两交叉
$2\tau(g_0g_1)-2(Kd)_1-4d_0d_1+2F_2d_1$，没有把 $\tau(g_1^2)$ 用作 dual 系数；E1 本身不进入 (3)。

原方向
$$
h_B=1+(T+m\sigma)/\ell-\rho\sigma,\qquad
h_C=1+(T+m\sigma)/\ell+\rho\sigma
$$
给四个新增完整值
$$
N4(g_B)-2\lambda P h_B^2=F_{Ne}+\rho F_{No},
$$
$$
P3(g_B)-P h_B^3=F_{Pe}+\rho F_{Po}.
\tag{4}
$$
共轭两 singleton 也完整核回，不挑一个 $\rho$ 根。二、三矩采用
$$
E_2=(T^2+M\sigma^2)/\ell-(2\lambda^2-2\lambda+1),
$$
$$
E_{3,c}=(T^3+3TM\sigma^2+2mM\sigma^3)/\ell^2
 -(4\lambda^3-6\lambda^2+3\lambda-1).
\tag{5}
$$

对每个 NV、E3 和四 NP，源码先用普通 $t$ 差商，再用普通 $\sigma$ 差商：
$$
F^*=F-\frac{D_tF}{3bc\Phi}P_{\rm err}
       -\frac{Q_\sigma F}{M}G_\nu
=F(t_P,\mu\xi_0).
\tag{6}
$$
每个差商先逐式乘回，不把代入当来源。$F^*$ 的 $\mu$ 次数至多3、分母纯权，因此
$\mu^{-3}F^*=\sum_{j=0}^3c_j\nu^j$ 的系数由实际普通 $\mu$ 系数反向读取。该做法等价于把所有四个 Gram 行同时除 $\mu$，包括 $g_0/\mu$，没有漏掉首行尺度。

## 4. 六条同 nu 一次式与全部十二列

固定
$$
a=4/5,\quad
\beta_0=1/5-\frac{2(M\xi_0^2+\kappa^2)}{5\ell},\quad
q_\nu=\nu^2+a\nu+\beta_0.
$$
完整原标签是
$$
q_\nu=-\frac{2E_2}{5\mu^2}
+\frac{2(\sigma+\mu\xi_0)}{5\ell\mu^2}G_\nu.
\tag{7}
$$
按首一二次除法，对实际四个系数 $c_j$ 固定
$$
Q_F=c_3\nu+c_2-ac_3,
$$
$$
A_F=c_0-\beta_0c_2+a\beta_0c_3,\qquad
B_F=c_1-ac_2+(a^2-\beta_0)c_3.
$$
所以
$$
\mu^{-3}F^*=Q_Fq_\nu+(A_F+B_F\nu).
\tag{8}
$$
这同时运输 (6)、(7) 的全部九原标签。固定六行次序：
$$
[L_0,L_1,L_2,L_3,L_4,L_5]
=[NV,\ E3,\ Ne,\ No,\ Pe,\ Po]\text{ 的实际一次余式}.
$$
NV 行还独立核完整二次项确在整 $G_\nu=0$ 消失，以及纯稿的显式 $n_0,n_1$；E3 行独立核对应准确 $A_3,B_3$。不反任何 $A_i$ 或 $B_i$。

对于每个 $L_i=A_i+B_i\nu$，两个完整列为
$$
(A_i,B_i)^{\mathsf T},\qquad
(-\beta_0B_i,A_i-aB_i)^{\mathsf T}.
\tag{9}
$$
后一列来自 $\nu L_i-B_iq_\nu$，其普通 q 商和全部九原标签完整返回。十二列均实际构造、清实际旧分母、逐原分子乘回后才登记 ready。环境 $\mathcal A[\nu]/q_\nu$ 为真自由二元，但六行商不假自由；实际 mu 图另局部化 $\nu$。$\beta_0=0$、两根合并、所有一次头零全部保留。

## 5. 固定三十二个新增必要纯权子式

令 $\omega=\nu+a/2$、$d=a^2/4-\beta_0$、$C_i=A_i-aB_i/2$。
只取至少含一个新增 NP 行的子式：
$$
N_i=C_i^2-dB_i^2,\quad
X_{ij}=C_iB_j-C_jB_i,\quad
Y_{ij}=C_iC_j-dB_iB_j.
$$
它们的普通来源逐条为
$$
N_i=(C_i-B_i\omega)L_i+B_i^2q_\nu,
$$
$$
X_{ij}=B_jL_i-B_iL_j,\qquad
Y_{ij}=C_iL_j-B_j\omega L_i+B_iB_jq_\nu.
\tag{10}
$$
固定顺序绝不后选：

1. 四 norm：$i=4,5,2,3$，即 Pe、Po、Ne、No。
2. 十四 cross，pair 次序
$(2,3),(2,4),(2,5),(3,4),(3,5),(4,5),
(0,2),(0,3),(0,4),(0,5),(1,2),(1,3),(1,4),(1,5)$。
3. 同一十四 pair 的 mixed。

这32个只是必要权条件，不宣称它们的理想等于完整模的 annihilator；没有重开只含原 NV/E3 两行的四个旧类目标。无论第几个同 k gcd 已成为1，全部32个原值和九原标签都已先构造。

对每个标量 $V_i=n_i/d_i$，设九个真实原式为 $R_j=N_j/D_j$。先合实际标签，再取
$$
D_i^{\rm act}n_i=\sum_{j=0}^8 B_{ij}N_j,
\tag{11}
$$
所有 $D_i^{\rm act}$ 仅含 (1) 与已付 mu。共同因子只在目标与全部九个普通乘子之间一起精除：先移除其中整除 $D_i^{\rm act}$ 的旧单位部分，再对剩余纯权目标和全部乘子约除。每次完整普通身份重新乘回。因此共同因子零面不丢。

取 $D_{\rm all}=\operatorname{lcm}D_i^{\rm act}$，把32式统一到这个实际旧单位尺度。它不包含未知首项的逆。

## 6. 唯一泛阶段：新 NP 同 k gcd 与必要时的整个两根模块

系数域先为 $\mathbb F_{1009}(e)$，主变量 $k$。按 §5 的固定顺序对32个新必要标量作一次联合 gcd；每一步都返回当前 monic gcd 与32个原种子的完整 Bézout 标签。实际 $k$ 降头和零输入都先 trim。只在 gcd 已为1时停止后续同序合并。

若所有输入零，保整图并停止，不构造 cover。若 gcd 为1，转终端九原返回。否则令完整 gcd 为 $g$。

令 $S_{\rm old}$ 是十八旧纯权分子的去重乘积，**不包括 mu、t 或任何新的几何像**。反复对 $g$ 和 $S_{\rm old}$ 作整多项式 gcd/精除，写
$$
g=g_{\rm bad}g_{\rm good},\qquad
\gcd(g_{\rm good},S_{\rm old})=1.
$$
只删整个旧单位主分量，保全部重数；实际核
$$
g_{\rm bad}\mid S_{\rm old}^{r},\quad
r=\deg g\text{（有非平凡 bad 时），否则 }r=0.
\tag{12}
$$
若 good 为1，原目标固定为 $S_{\rm old}^r$，用完整 g 标签返回。

若 $d_k=\deg g_{\rm good}>0$，不把残余 $k$ 商当成域。形成
$$
\mathcal E=\mathbb F_{1009}(e)[k]/(g_{\rm good})[\nu]/(q_\nu),
\qquad \dim\mathcal E=2d_k.
\tag{13}
$$
$q_\nu$ 的纯权分母 $D_q$ 是旧单位，故仅对 $D_q$ 在完整 good 商中作真 xgcd 逆。源码同时返回普通身份
$$
q_{\rm monic}=D_q^{-1,\rm rep}q_{\rm ordinary}
                  +Q_g g_{\rm good}.
\tag{14}
$$
这里的代表逆不被误称全 $\mathbb F(e)[k]$ 单位；(14) 的每个系数差都由 $g_{\rm good}$ 精除并乘回。

六行先清各自旧纯权分母成为普通 $(k,\nu)$ 多项式。固定行顺序 Pe、Po、Ne、No、NV、E3，每行乘所有 $k^j\nu^\epsilon$，$0\le j<d_k,\epsilon=0,1$，共 $12d_k$ 列。每列先用首一 $\nu^2$、再用完整 monic $g_{\rm good}$ 降次，保两个普通商并逐式乘回。不是截断容器，也不是只取一个根。

固定列序、固定首个非零坐标主元，做一次完整线性张成。仅尝试两个预定目标：
$$
1,\qquad \nu^{\,2d_k}.
\tag{15}
$$
这两个目标不因失败更换。第二目标是真 mu 单位像的正幂，不是几何分母逆。有限维商中若局部化 $\nu$ 后为零，则 $\nu$ 幂零指数至多 $2d_k$；故它保完整两根和幂零，不需要选择某个根。

成功时先得到普通双变量身份
$$
\nu^a=\sum_i U_i(k,\nu)L_i^{\rm ordinary}
       +U_q q_{\rm ordinary}+U_g g_{\rm good}.
$$
然后用 (12) 正乘，并以
$$
S_{\rm old}^r g_{\rm good}
=(S_{\rm old}^r/g_{\rm bad})\,g
$$
运输回全部新 NP 标量及九个原式。任何“满秩”记录都不是终端成功；源码明确在之后仍须完成普通九原返回。两个目标都未返时，保完整未解商并停止，无 pure-e cover 或后选输入。

## 7. 只有最终九原乘子决定新的 pure-e cover

泛阶段无论走哪个固定路径，真正返回的是
$$
T=\sum_{j=0}^8\Omega_jR_j,\qquad
T=S_{\rm old}^r\nu^a .
\tag{16}
$$
所有实际 $\Omega_j$ 合并后才变成原分子系数
$\Omega_j\,\operatorname{den}(T)/D_j$。取这九个最终系数的 LCM，一次清成普通
$$
Z=\sum_{j=0}^8\widehat\Omega_jN_j.
\tag{17}
$$
再将 (17) 的目标和全部九个实际乘子共同因子一起精除并重新普通乘回。最后只从目标 $Z$ 精确剥十八个旧纯权单位和已付 mu，留下新的
$$
C(e)\in\mathbb F_{1009}[e].
$$
必须实际核 $C\ne0$ 且纯 e，才能登记新 cover。中间 Bézout 分母不各自当新零分支，最终未知分母也不丢：它们全包含在实际 (17) 的 cover 中。

若 $C$ 非零常数，只有此完整原身份之后才能认整命名图排空。否则只首次分解这个新 C，保全部不可约因子和原重数，逐因子乘回完整 C。禁止取旧 cover、旧因子或哈希载荷。

## 8. 所有新常数域及普通九原加 phi 返回

对每个新不可约因子 $\phi(e)$，取整个
$$
K_\phi=\mathbb F_{1009}[e]/(\phi).
$$
按固定 factor 排序（次数、系数序）处理，不挑单个嵌入。若某个旧单位分子整条被 $\phi$ 整除，则只在普通 $U=\phi Q$ 乘回后排该完整域。

其余域全部按原32新标量顺序重建实际同 k gcd，然后按 §§6–7 同样的整 good 商与完整六行模块处理。所有 $k$ 头下降、零输入、q 重根、完整 good 重数都保留。系数域逆只是真整个 $K_\phi$ 逆；$\mathcal E$ 的 good 商从不假定为域。

末端将全部九个真正原乘子合并，提升为 e 的普通代表，再清所有实际旧分母。必须得到
$$
U(e,k,\mu)
=\sum_{j=0}^8A_j(e,k,\mu,\sigma,t)N_j
 +\phi(e)\Theta(e,k,\mu,\sigma,t),
\tag{18}
$$
并完整精除/乘回 $\phi$。$U$ 只含 (1) 与已付 mu；源码会对这个最终目标重新做旧单位分解。只有 (18) 返回后才把该域列为 closed。fullrank 或仅域中 gcd1 不会自行写成 closed。

若 C 含 $\phi^m$，(18) 在原局部化商中使 $\phi$ 为单位，故其整个 $\phi^m$ 主分量也关闭。或者在 $R/(I,\phi^m)$ 中把 $\phi$ 项作有限几何级数提升，再 CRT 合并。原 multiplicity 始终保留，不用“各约化点为空”跳过厚度。

任一域未返回则其完整剩余块保留；不会从后面某域成功推此前未返域为空。

## 9. 记录与冻结边界

源码按完整原返回分阶段输出小 profile、SHA 和是否已回到原式；不保存可再生系数载荷。以下状态分别记录，不能互换：

- 真 Gram/六一次/全部12列原返回；
- 某个新增 NP 必要子式的全部九乘子；
- 同 k 某个已成 Bézout 步；
- good 商全部双变量列和 rank；
- 固定目标的双变量组合；
- 泛终端普通九原 cover；
- 整常数域的普通九原加 phi；
- 全部因子与原重数处理后的命名图结果。

到120秒、1 GiB或实现断言边界即保最后完整记录，所有未返尾冻结。不改顺序、算法、目标、素数或预算重放；不按剩余域拆成后续续轮。任何后继必须是不同且新增的原输入。

当前无数学实际输出，不预报 cover 次数、factor、generic gcd、rank、任一目标成功或整 Gν0 空性。即使全部模1009目标完成，结论也只指本命名 Fp 图，不能直接抬成特征零排空或整个 W/f0 排空。
