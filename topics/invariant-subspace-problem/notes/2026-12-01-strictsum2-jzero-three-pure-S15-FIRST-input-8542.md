# R150：严格总和二 J0 零面三个真实纯权源 / 唯一 S^15 FIRST 完整输入

AI-assisted static input — 2026-12-01 UTC.

状态：静态定稿，尚未登记或执行。
数学程序导入、AST、pilot、试算、目标执行均为零。
执行只有根统一登记后的同一次入口；本文件不是执行命令。

## I1. 唯一源身份与固定参数

完整可执行源码：

- blob 81098076601cb43b4671e16fc737668b3ddda191；
- 23353 B /707 换行；
- SHA256 e938433caff667c76ed9ab9dd3affaf7aafe3041ade83ca7c607bf121358a545；
- create→fetch 逐字一致，只做文本和 metadata 核对。

源码所有参数均内部固定，不读取 stdin。
因此 launcher 即使把本 Markdown 送到 stdin，也不会改变数学输入。
不存在运行后追加参数、系数、素数、分块、字段或目标的接口。

固定纯系数环为 QQ[omega]，另用形式变量 A 验证普通父行回返。
固定三原行次序是
$$
R_{16},\quad D_{14},\quad N_{34}.
$$
唯一目标是下面精确定义的字面 S^15。
不先试 1，不在失败后换幂、换支撑或改行序。

同一来源的预算：
绝对 120 秒、1 GiB 地址空间，外层 135 秒。
所有构造、检查、Euclid、目标形成、整数清分母和 hash 都在同一预算。
本会话根给出的直接授权为“默认沿本会话旧单次120s预算”；
更早同会话完整资源为“120s/1GiB/外135”。
本输入没有另引未读取的 README 条文来增加预算。
根登记前的真实 pull / 规则读取仍按原流程完成。

实际入口沿根统一的 Python 3.12 环境。
源码只用标准库 Fraction、整数、多项式和 hashlib，
不依赖 flint、外部 CAS、网络、缓存数学对象或旧运行结果。

## I2. 准确原范围与旧冻结输入隔离

只在严格总和二、指定活动点 i 的 Ui=2m 补面、
准确 p=0、十个真实 RNC 线性头共同零的 J 上，
再取准确 J0=0：
$$
I_0=J+(J_0),\qquad J_0=C_N(\mathbf1,U).
$$
CN 是未除二的交叉项。

全部原 P/H、四 mean、K/Gamma/查询/幅度、自项定义、
28 条真实余式、FbarZ、原单位和 nil 都保留。
另一 J0 开图不使用本目标的单位或结果。

本输入的新行包括真正未用剩余 weighted mean
tau((U²−2U)Emean) 和同点原节点 SN。
它不是旧 3897/general-six、3971、4049/S960、
4123 wholeQQn PID、4075 three-plus-two 或其它冻结尾
的重排、分段续、换资源或换算法。

程序只验证新的三个纯权多项式及四个整数父行的实际普通系数。
完整未取商的物理回填由下列已给的纯证明组合，
不能把运行范围描述成程序重新展开了全部 Gamma/K 坐标。

## I3. 完整纯来源 pins

固定引用：

1. 实际 normalized Gram / 原边头：
   22c5227142df52c9fcbc4f4a33543fd3d60211be。
2. 两 mean 二次 CRT / 第一整支排除：
   0a283dda7008e5149306f95cbdf2f54d58fa7af2。
3. 整 Theta 付款：
   5e47c568b98f21fbf922ebbc3ac7b07813ea28b2。
4. 整 C0 / 实际剩余 mean / 四列 R16：
   70b1a6712dddef87b01d4474dfe2e022d95f6750。
5. 本次全三源、ell1 普通逆、完整正反和所有物理费用：
   22bf413d87b5c8e25e4c3e1b4f94d49d19c4a45e，
   23272 B /874 换行，
   SHA256 51c068002976a4b5df688adbf306ecb924ebbcb29fce719b602d5553dcc8463b。

若父稿随后只补作者/日期或范围说明，不改变这些数学式。
本源不循环 pin 自己；源码 SHA 在 I1 外部明确固定。
程序 START 给内部固定参数和 proofPins 的规范 JSON SHA256。

## I4. 实际旧比值与两个整数二次

以下所有多项式完全固定：
$$
w=\omega,\quad \lambda=1+w,\quad v=1-2w,\quad
B=\frac{3v^2}{8\lambda^3},
$$
$$
\Psi=16w^2-8w+3,\quad
\Theta=16w^2-16w+3,\quad C_0=\Psi/(4\lambda).
$$
这里 w 只是纯权 omega 的短写，不是原曲线标记零点。

定义
$$
Q=q_2A^2+q_1A+q_0,\quad
U_\star=u_2A^2+u_1A+u_0,
$$
$$
q_2=\Psi\Theta,\quad
q_1=8w(\Psi v-4w\lambda),\quad
q_0=8w^2(2\lambda^2+\Psi),
$$
$$
\begin{aligned}
u_2&=-512w^3+320w^2-224w+24,\\
u_1&=64w^4+64w^3-4w^2-4w+27,\\
u_0&=368w^4-32w^3+44w^2+12w.
\end{aligned}
\tag{I4}
$$
这些是完整整数系数，不取泛域规范代表。

令
$$
\ell_1=q_2u_1-u_2q_1,\quad
\ell_0=q_2u_0-u_2q_0,\quad
\ell_2=q_1u_0-q_0u_1,\quad L=\ell_1A+\ell_0.
$$
则
$$
L=q_2U_\star-u_2Q
\tag{I5}
$$
在未取商的 Z[w,A] 中字面成立。

## I5. 更正后的真实 weighted mean 整数 E

本次源按完整十条实际 trace 的正确展开形成 E。
旧未执行 source 1b10f64fb06b0747cf310e749da75f86adf676a2
与未发表 763 行证明中的错误 f²/f 系数均停用；
它们没有执行过，不能成为本次输入来源。

正确未恢复式为
$$
\begin{aligned}
M_E={}&B[8f^2+32fA+8wf+64\lambda A^2-32wA+18w]\\
&+4f(2\mathfrak q-4\mathfrak p)+4\mathcal C.
\end{aligned}
$$
完整 C、两个实际比较矩阵、十个 D² 条目及 mean 校正，
均明确列于本次 874 行证明 (24a)–(26)。

令
$$
F_*=w(3v^2+8\lambda^2)-2\lambda\Psi A,
$$
$$
J_E=\Psi^2+16w(1+12w+8w^2)-24w\Psi,\qquad
K_E=5\Psi-56w-32w^2.
$$
定义完整七项整数二次
$$
\begin{aligned}
E_\star={}&96wv^2F_*(w+2A)+1152w\lambda v^4A^2
-576w^2v^4A+324w^2v^4\\
&+12\lambda v^2J_EA^2+48w\lambda v^2K_EA
+192w^2\lambda v^2(4-w^2).
\end{aligned}
\tag{I6}
$$

真实正清桥是
$$
E_\star=48w v^2\lambda^3 M_{E,*},
\qquad M_{E,*}=\tau_a((U^2-2U)Emean)
$$
在同点 rfrak/f 恢复后的表达。
未恢复 b 差与全部物理定义费见 I12，不把比较矩阵叫作原字面矩阵。

令 D*=B lambda、y=F*/(8lambda²)，正确分式是
$$
\begin{aligned}
E_\star=128w\lambda^4\{&
8y^2+8y[(4D_*+C_0)A+(D_*-1)w]\\
&+64D_*^2\lambda A^2-32D_*^2wA+18D_*^2w
+4B\mathcal Q_E(A)\}.
\end{aligned}
$$
前两项完整合成 (I6) 的第一项；
其余六项保所有原系数，不使用旧错误的 32y²/4y 表达。

源内同时实际形成并逐字多项式回核
$$
E_\star=12v^2\widehat E,
$$
$$
\begin{aligned}
[\widehat E]_{A^0}&=144w^5+124w^4+44w^3+91w^2,\\
[\widehat E]_{A^1}&=-256w^5+192w^4+144w^3-244w^2+60w,\\
[\widehat E]_{A^2}&=256w^5-384w^4-224w^3+312w^2-95w+9.
\end{aligned}
$$
并实际形成 V_E=Ehat-wQ 的完整三系数
$$
\begin{aligned}
[V_E]_{A^0}&=156w^4+4w^3+91w^2,\\
[V_E]_{A^1}&=-32w^4+288w^3-268w^2+60w,\\
[V_E]_{A^2}&=-448w^3+384w^2-104w+9.
\end{aligned}
$$
以上是同一次输入构造中的恒等核验，不是新增目标。
原实际 E 始终仍用 (I6) 的七项形成，未以最高层替代全多项式。

因此
D14=12v²det(Q,Ustar,V_E)，并在源内核验完整字面式。
E 的 w7 层为48Q4，所以旧十五次头确实抵消；
D14的真实十四次头来自升幂三向量
(144,-256,256)、(368,64,0)、(156,-32,0)，
绝不沿用旧错误的 D15 预期。

## I6. 原 i 节点 SN 的实际整数三次

定义
$$
Z_*=F_*+3v^2,\quad R_*=4w\lambda+\Psi A,
$$
$$
H_*=(16w-\Psi)A+4w^2-14w.
$$
完整整数三次为
$$
\begin{aligned}
S_\star={}&
64w^3\lambda Z_*^2+96w^4\lambda v^2Z_*
+72w^4\lambda v^4(4w+1)\\
&-w^2R_*[2F_*+3v^2(3+2w)]
[4F_*+3v^2(9+4w)]\\
&+3\lambda^2v^2R_*^2H_*.
\end{aligned}
\tag{I7}
$$
它恰是
$$
36w^3\lambda v^4\,S_N(f_*,\mathfrak r_*,A),
$$
其中
$$
f_*=\frac{F_*}{3v^2},\quad
\mathfrak r_*=\frac{R_*}{4w\lambda},
$$
$$
\begin{aligned}
S_N={}&16(f+1)^2+8w(f+1)+2w(4w+1)\\
&-\mathfrak r(2f+3+2w)(4f+9+4w)\\
&+\frac{\mathfrak r^2}{B}(8A+4w-5-2\lambda\mathfrak r).
\end{aligned}
$$
所有乘子均为已付旧单位；实际未恢复误差见 I12。
写 Sstar=sum(j=0..3) sj A^j，全部 sj 的 degree w≤10。

## I7. 三个 RAW 必须先完整实际形成

固定四乘四矩阵的列为
$$
Q,\ AQ,\ U_\star,\ AU_\star
$$
在 (1,A,A²,A³) 的升幂系数。
固定三乘三矩阵的列为
$$
Q,\ U_\star,\ E_\star
$$
在 (1,A,A²) 的升幂系数。

定义
$$
R_{16}=\det S4,\qquad D_{14}=\det S3,
$$
$$
N_{34}=s_0\ell_1^3-s_1\ell_0\ell_1^2
+s_2\ell_0^2\ell_1-s_3\ell_0^3.
\tag{I8}
$$
所有 determinant 都按固定排列展开，只有 24、6 项。
不选子式、不筛参数、不选择根。

本次源码在进入任何 gcd 或目标之前，
必须真实形成三个完整整数多项式，
并逐项检查
$$
\deg(R_{16},D_{14},N_{34})=(16,14,34),
$$
$$
\operatorname{lc}(R_{16})=2^{25}3^2 5\,7,
$$
$$
\operatorname{lc}(D_{14})=-2^{20}3\,5\,17,
$$
$$
\operatorname{lc}(N_{34})=2^{53}3^3 5\,7\,23.
\tag{I9}
$$
D14 的负号来自明确升幂行顺序。
这些是纯证明的预先固定值，不是本次试算后挑出的预期。

还检查三个 RAW 每个系数均为整数。
全部实际原多项式和 source profile 先进入 certificate hash，
之后才开始固定三次 Euclid。

## I8. 实际正乘 DAG 返回四个整数父源

程序不只形成三个 determinant 后丢掉来源。

S4 的实际伴随第一列给实际 bivariate 系数 RQ、RU：
$$
R_{16}=R_Q Q+R_U U_\star.
\tag{I10}
$$
S3 的实际伴随第一列给 dQ、dU、dE：
$$
D_{14}=d_Q Q+d_U U_\star+d_E E_\star.
\tag{I11}
$$

令
$$
\begin{aligned}
V_S={}&s_1\ell_1^2+
s_2(\ell_1^2A-\ell_1\ell_0)\\
&+s_3(\ell_1^2A^2-\ell_1\ell_0A+\ell_0^2).
\end{aligned}
$$
程序字面检查
$$
N_{34}=\ell_1^3S_\star-LV_S
=u_2V_SQ-q_2V_SU_\star+\ell_1^3S_\star.
\tag{I12}
$$
这保正确两个符号。

同时核验非必要但直接检出基序/符号错误的有限身份：
$$
R_{16}=\ell_0^2-\ell_1\ell_2,
$$
$$
\ell_1^2Q=q_2R_{16}
+L(q_2\ell_1A-q_2\ell_0+q_1\ell_1),
$$
$$
\ell_1q_2E_\star=-q_2D_{14}+\ell_1e_2^\#Q+
(q_2e_1^\#-e_2^\#q_1)L.
\tag{I13}
$$
它们均在 Z[w,A] 中核验，不在一个已为零的商环冒验 0=1。

## I9. 完整 S 与每个因子的真正付款

唯一支撑为字面十因子乘积
$$
\boxed{
S=w\lambda v(1+2w)\Psi\Theta
(12w^2-4w+11)\ell_1\ell_0\rho_\ell,
}
\tag{I14}
$$
$$
\rho_\ell=4w\lambda\ell_1-\Psi\ell_0.
$$
固定因子顺序就是 (I14)。
程序检查 degree S=36、头 2^55·3·11·23。
不追加执行后发现的因子。

十个因子分别有如下本图的原 ordinary 付款：

1. w=alpha/s；alpha 是原第 i 权，s=1-2alpha=2a_b。
   原四权已付，所以 w 只用同图旧逆。
2. lambda=3/[2(t+1)]；
   t=U_b=-2/(2u-1)，t+1=(2u-3)/(2u-1)，
   由原 a_b/u/(2u-1) 支持付款。
3. v=3t/(t+1)，由同一 t/t+1 旧支持付款。
4. 1+2w=1/s，准确由 s=1-2alpha 与 w=alpha/s 付款。
5. Psi=4lambda C0；
   C0 逆由 4263 的完整 1539 普通身份给出。
6. Theta=(4w-1)(4w-3)；
   逆由 4261 两整个头层的原 mean/b 费用及有限乘积 (20) 给出。
7. 12w²-4w+11；
   令 Dt=9t²+4t+4，字面 Dt=3(12w²-4w+11)/(4lambda²)。
   原 DeltaU²-Dt=16e、DeltaU 是原真实 Uc-Ud 旧单位，
   因而 1-Dt DeltaU^-2=16e DeltaU^-2，
   给完整 inverse-error，不借未知 norm。
8. ell1；
   本次 874 行纯稿固定十六阶伴随 (14)(15) 给
   ell1(Rell-Sell A)/Dell=1-(Sell/Dell)L，
   Dell 是固定非零 QQ 常数。
9. ell0；
   原 A 已由 4258 第一整支排除付款，ell0=L-ell1 A，
   所以 -A# ell1# 是其普通逆，
   误差是原两个 inverse-error 与 L 的有限乘积。
10. rhoell；
    其真实桥为
    rhoell=4wlambda ell1 rfrak-Psi L+4lambda ell1 b/rfrak。
    首项是实际旧单位，后两项有原标签，
    故其普通逆由首项旧逆与完整误差给出。

原单位见证中所有 Gamma/尺度/self/Ev 费用沿父证明完整保留。
这里不把规范代表 S 是否为零当作原单位证据。

设第 j 因子 fj fj#=1-epsilonj，
取 S#=prod fj#。
有限乘积给 epsilon=1-SS#∈I0，含全部 nil。
若本次真实返回
$$
S^{15}=C_RR_{16}+C_DD_{14}+C_NN_{34},
$$
则原完整普通 1 为
$$
\boxed{
1=(S^\#)^{15}
(C_RR_{16}+C_DD_{14}+C_NN_{34})
+\epsilon\sum_{k=0}^{14}(SS^\#)^k.
}
\tag{I15}
$$
因此最终排空不依赖把 S 的某个商代表误称成单位。

## I10. 为什么唯一指数固定为十五

D14 已有正确的非零 QQ 常数头 -2^20·3·5·17。
三个 RAW 的完整 QQ 一元 gcd g 因而非零且 degree g≤14。

完整必要代数 QQ[w]/(g) 的长度至多十四，
保所有原重数。
在此有限 Artin 代数中，S 的局部化为零
当且仅当 S 是幂零；
其 nil 指数至多该长度。
因 15≥14，所以仍固定 S^15 作为同一个唯一完整支撑目标。
该依据是正确十四维首一商，不是旧错误十五次行。

指数不根据本次返回的 gcd 改小或改大。
也不先试其它幂再选择十五。
若 g=1，仍保持同一个字面 S^15，并完整回乘。
若 S^15 非成员，则只保完整必要 gcd/非零余式的准确结果，
不声称原物理解存在，更不重新跑其它目标。

## I11. 固定 QQ Euclid 与完整普通系数

所有多项式为升幂 Fraction tuple，尾零规范去掉，
原多项式本身保持 immutable。

算法固定：

1. 全三个 RAW、四父源、实际伴随、support 先形成并核。
2. 初始 g=0、三个 RAW 标签均为 0。
3. 按 R16、D14、N34 三次完整扩展 Euclid。
   每步的除法商和余式、两个局部 Bezout 系数实际形成。
   每步核 remainder=s*a+t*b。
   新三标签等于 left 乘旧三标签，再在当前行加 right。
4. 每次扫描后逐项核 g=sum tag_i RAW_i。
   即使前一 gcd 已为 1，仍完整扫描下一原行。
5. 最终对全部三个原 RAW 分别实际正除 g，
   余式必须全为零并逐项回乘。
6. 只形成一次字面 target=S^15，检查次数 540；
   对 g 正除得 target=qg+r。
   三 RAW 终端系数是 q 乘三个原标签。
   实际核 target-r=sum C_i RAW_i。

算法不因某条行等于零而删除后续固定扫描；
本次已知三个 RAW 非零，若构造反而给零会如实失败。
无泛 QQ(w) 系数逆；所有 Euclid 除数只是实际非零 QQ 最高系数。

## I12. 四父行到真实原 P/H/mean 的同点普通组合

程序的机器核验层到 (I10)–(I13) 的实际 Q/Ustar/Estar/Sstar。
以下物理层是固定纯证明，不宣称本标量程序重新执行它。

### I12.1 Q 与原定义 / b

原
q(rfrak,A)=2(a-rfrak A) 保独立定义费。
rfrak*=1+C0A/w，原 b 给
rfrak-rfrak*=-b/(w rfrak)。
因此
$$
\begin{aligned}
Q={}&16w^2\lambda\,q(\mathfrak r,A)\\
&+\frac{16w\lambda}{\mathfrak r}b
[\lambda(\mathfrak r+\mathfrak r_*)-2(A+3w)].
\end{aligned}
\tag{I16}
$$
所有分母仅旧 w/rfrak。
b 的原来源是完整 tau(Emean) 与已付第一二次 a，
不是任意新的二次条件。

### I12.2 Ustar 与原 weighted mean

原 Phi=-2B lambda4 tau(U Emean)/w，
并保完整自项、实际 D/d/F、Ev 和尺度误差。
恢复后的 Phi* 满足
$$
U_\star=4w\Phi+\frac{4\lambda(H+24A)}{\mathfrak r}b.
\tag{I17}
$$
所以程序的 Ustar 不是无误差的裸 Phi。

### I12.3 Estar 与新剩余 mean

实际基 (1,U,E,W)，E=U²-2U、
W=(ei-alpha U)/s 的 Vdet 由旧 rest 三差支付。
Dact=V^-1(Gtilde diag(a))V；
MEact 是实际乘 E 的矩阵。

父稿保 Dact-Dcal=epsilonD、MEact-ME=epsilonE，
新完整 trace 差为
$$
\begin{aligned}
&\operatorname{Tr}(MEact Dact^2)-\operatorname{Tr}(ME Dcal^2)\\
={}&\operatorname{Tr}(ME[Dcal\,epsilonD+epsilonD\,Dcal+epsilonD^2])
+\operatorname{Tr}(epsilonE[Dcal+epsilonD]^2).
\end{aligned}
\tag{I18}
$$
d、F 和权随同一 G 改变，保
DeltaD Deltad、(Deltad)²、DeltaF Deltad；
还保 Delta(U²-2U)=2(U-1)DeltaU+(DeltaU)²。

先按原 b 恢复 rfrak/f，再恢复 pfrak/qfrak，
这些完整差按固定有限 difference-return 进入 (I18)。
随后 (I6) 恰是实际旧单位 48w v²lambda³ 正乘，
给完整原 tau(E Emean) 来源。

### I12.4 Sstar 与原两个节点

原归一是实际
G=delta Gtilde、F=delta f、chi=delta³ chitilde，
delta=2Ji/alpha。
原 K/Gamma 不随意缩放。
实际 i 节点有不同的 Gamma_i³ P、Gamma_i² H 倍率；
所有 Ui²/Ui³、Gamma/K/查询差均保父费用。

原两个恢复行是
FP,i=P(g)+8chitilde、FH,i=N_Gtilde(g)+4chitilde。
所以 SN=2FH,i-FP,i，正确的 chi 项恰抵消。

P 的全部三次差为
3TP(V,V,epsilon)+3TP(V,epsilon,epsilon)+P(epsilon)。
N 的查询差为 CN(V,epsilon)+N(epsilon)，
D 改变再加 N_DeltaG(V+epsilon)。
将同一原 b 差代入之后，(I7) 是实际旧单位
36w³lambda v4 的完整正乘。
没有将独立原 m_raw=tau0²/eta 或真实 eta³ 定义删除。

### I12.5 最终 actual 四父系数

若机器返三 RAW 系数 CR、CD、CN，
实际四父系数必须完整形成并回乘：
$$
\begin{aligned}
T_Q&=C_RR_Q+C_Dd_Q+C_Nu_2V_S,\\
T_U&=C_RR_U+C_Dd_U-C_Nq_2V_S,\\
T_E&=C_Dd_E,\qquad
T_S=C_N\ell_1^3.
\end{aligned}
\tag{I19}
$$
程序核
target-remainder=TQ Q+TU Ustar+TE Estar+TS Sstar
于完整 QQ[w,A]，不取 A 商。

再按 (I16)–(I18) 与本节节点差，
每个实际 T 系数正乘原父来源，最后用 (I15)。
这就是原 ordinary 结果的完整组合；不会把某个改写后的规范分母
替代真正出现的物理分母。

## I13. 实际 QQ 清分母、记录和输出

最终共同正整数 Dclear
是实际三 RAW 系数和实际四父系数的全部 Fraction 分母的 lcm。
不是一个预猜上界，也不是某个商中的代表。

程序实际形成所有 Dclear 乘后的整数系数，
核其每个系数分母为一，
并分别再核
$$
Dclear\,(target-remainder)
=\sum C_i^{int}RAW_i
=\sum T_j^{int}Parent_j .
\tag{I20}
$$
左端也检查全部整数。
Dclear 是非零 QQ 常数，不是新的参数逆。

完整系数只存在于 RAM。
不写 coefficients、payload、矩阵 dump 或证书大文件。
每个实际 polynomial/Bivariate/cofactor 以规范分帧方式进入 SHA256：

- 每个 ASCII 字段编码为“十进制字节数:字段字节”；
- univariate 记录类型 poly、tuple 长度和全部分数的分子/分母；
- bivariate 记录 A-coefficients 和全部按 A 升幂的 univariate；
- 每项有固定 label，记录顺序固定；
- Fraction 分母保持正号，尾零已规范，零多项式长度为零。

程序记录完整检查计数、record 数和规范 payload 字节数及最终 SHA；
但 payload 本身不存储或输出。
单个输出事件只包含度数、项数、SHA、系数 bit 上界等小摘要。

stdout 总量上限 65536 B。
source START 固定源参数/proof pins；
ALL_THREE_FORMED、三 GCD_SCAN、ALL_ROWS_DIVIDED、
唯一 FIXED_TARGET、ORDINARY_RETURN 和 FINAL 顺序明确。
不会把 workflow success 当作数学成功。

## I14. 完整返回、非成员和失败边界

只有当以下所有步骤实际完整返回时才有数学目标结果：

- 三个 RAW 的全部实际系数与精确 degree/head；
- 全三扫描及全三原行整除回核；
- 唯一 S^15 的完整商、余式和三原系数；
- 实际四父行普通回乘；
- 全部 actual Dclear 的两次整数回乘；
- 完整最终 hash/FINAL。

若 member=true，(I15) 和所有父费用给本准确 I0 的原 ordinary1。
若 member=false，完整必要商继续保，
只报告真实 gcd/余式的 degree、hash 和检查范围；
不删除旧 nil，不选根，不扩大到原物理解存在。

若任一步因时间、内存、异常或未返字段而失败，
整个该输入未返尾按旧规则记录并冻结。
不调算法、行序、目标、资源、字段、分段或另开重试。
源内无自动 restart，也无预筛/小块试跑。

它不是旧失败输入的一次恢复，
而是由新真正 mean 和节点源导出的新完整 QQ 一元目标。
本次静态交付只做源码/输入文本保存；
唯一执行由根沿现有授权统一登记，不新增用户确认流程。

## I15. 本次执行前修订身份

本输入只指 I1 的修正 707 行源及 I3 的正确 874 行纯证明。
旧 687 行源 1b10f64f 和旧 763 行证明 01e8ea 已明确停用，
均没有数学执行；未注册的旧输入草案也不执行。

此次静态改动限于：

- 真实 M_E 的 f²/f 系数、正确 E 与全部 Ehat/VE 系数；
- D 的真实 degree14、负头及相应原逆/14维依据；
- 修正 proof pin 和版本说明。

R16、N34、ell 付款、全部十因子 S、三行顺序、
固定 S^15、全三 Euclid/全原整除/全部实际普通返回、
120s/1GiB/外135 与 stdout/hash 边界全部保持。
没有进行数学导入、AST、pilot 或任何源执行。
