# 新FIRST输入：原v=p、Delta0图的十五真值／自由二次代数／七个单x来源

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return。  
日期：2026-11-30（UTC）。

## 0. 唯一新目标与静态交付

本次准确范围为原rankH5、全单位3+2图中的
\[
\boxed{v=p,\qquad \Delta=0.}
\tag{1}
\]
目标不是一般3+2，也不以t0、V0或任何根的选择替代(1)。

已审核的两个完整纯证明将按顺序发表，支付本输入所用恢复和全部分母。其后的新数学任务是：在同一自由二次代数 \(t^2=V_*(x)\) 中由原五行形成全部十五P/N/mean，核所有t奇系数及八个实际恢复零项，再按固定七源次序对其单x真分子作完整gcd，只尝试一次事前固定 \(S_x^{\deg g}\) 普通目标。

源码：

- blob **1b4efb342d3843183158d6f79b77d1e9ffd2d225**；
- **21729字节／631行**；
- SHA256 **c8bc6b7b3ba9e13ebb2b7c1c7156123edbc79712c90e9fbb690fa5d2944959e0**；
- 建议文件名 **R150-unit32-equal-v-p-delta-zero-full15-seven-single-x-ordinary-first.py**；
- 本输入用同stem **R150-unit32-equal-v-p-delta-zero-full15-seven-single-x-ordinary-first-input.md**。

当前数学执行 **0次**。没有import、AST执行、任何符号试算、单源pilot、预因式或根枚举。源码依赖标准库及python-flint，只使用QQ多项式精确运算，没有调用任何旧数学入口。

根端完成前置纯稿发表并统一登记后，才可执行唯一FIRST。资源固定内 **120秒**、地址空间 **1GiB**、外 **135秒**，包括全部import、原定义、自由二次运算、全十五真值、全七源扫描和最终普通RAW回乘。

本输入与另一个已交C39全常数域FIRST分工独立；不调用、不修改、不等待其结论来付款t或V。整个V0幂零纤维始终保留。

## 1. 准确前置来源和单位范围

本次原定义沿用：

1. [一般p可逆的完整原P2/N2及十V模型](../results/R150-appendix-essential-four-unit-three-plus-two-rank-five-nonzero-curvature-full-second-jets-and-ten-linear-square-coordinate-sources.md)，发表正文 **55bf28bad0786b0dc7196ff8bbbf23e1ea9c5ec8**；3993，主提交 **1ffc96d95d8bea3010a33588905400c2f505e313**。
2. [整个v=p、Delta0的P2恢复及八行平方来源](../results/R150-appendix-essential-four-unit-three-plus-two-rank-five-delta-zero-equal-v-p-entire-eight-linear-square-source-recovery.md)，完整纯稿 **2751b665c065532612f1500fe191c9ee50bce1db**，9198字节；本输入不改该稿。
3. [同图D1、χ0整面排除及真PB最高平方头](../results/R150-appendix-essential-four-unit-three-plus-two-rank-five-delta-zero-equal-v-p-entire-PB-leading-square-coefficient-and-single-parameter-sources.md)，完整纯稿 **5e9235567674d04c6c176b2211ff87e159952ea4**，8131字节；D1的511普通常数、χ0的固定13列整数Sylvester非零证明均是事先完整纯来源，不在本程序重跑。

一般原图已付p、A、c。准确v=p时 \(2A=xc\)，故x已付；再由P0给 \(p=xc(1-x)\)，故1−x已付。H仅由第2项的800172普通身份付款。D−1、χ仅由第3项完整闭面付款。

不反a、b、D、K、3D−2、3x−2、6x−5、t、V或任何未知x因子。不把先前只在t0或A0内部支付的变量移到本图。

## 2. 完整同x恢复

记
\[
c=2x-1,\qquad y=1-x,\qquad A=xc/2,
\]
\[
p=v=xcy,\quad b=x(4x^2-6x+3),\quad a=1-b,
\]
\[
Q=12x^3-10x^2+3,\quad
H=12x^2-28x+13,
\]
\[
J=-144x^5+320x^4-276x^3+96x^2+14x-15.
\]
全部恢复使用同一个x：
\[
D=-\frac{J}{2yH},\qquad
K=\frac c4(2yD-Q),\qquad
F=yD-K+A,\qquad
\chi=-K/p-3/2.
\tag{2}
\]
这是原P2和Δ的整厚度恢复，不是泛型参数化。其实际误差是
\[
K-\frac c4(2yD-Q)=\frac{P_2}{3p},
\]
\[
R_D:=2yHD+J
=\frac{4\Delta}{A^2c}
-\frac{4(6x-5)}{3p}P_2.
\tag{3}
\]
尤其
\[
D-D_*=\frac{R_D}{2yH},\qquad
K-K_*=\frac{P_2}{3p}+\frac{cy}{2}(D-D_*).
\tag{4}
\]
只有已付x/y/c/H/p/A分母，没有先反3x−2或6x−5。

其余偶坐标保持原定义：
\[
h=D-a,\qquad e=2xF-xp-(b+v)D-A,
\]
\[
k=-4A(F-p)-4(xp-A)D+2ce,
\]
\[
j=e-av-k,\quad M=2F-ax-bD-e,\quad
s=M-ap-bh-j,
\]
\[
W=j-vh,\quad Z_G=s-2ph,\quad Z=D^2-D+a/2 .
\tag{5}
\]
原E0符号固定为
\[
E_0/2=2xF-xp-(b+v)D-A-e.
\]
所以未取恢复商前准确有 \(e-e_*=-E_0/2\)、
\(k-k_*=4N_0-cE_0\)。没有使用已撤回的反号式。

## 3. 真PB恢复以及完整奇源误差

原奇变量
\[
U=\ell-xw,\qquad S=r-vw,\qquad q=pw+U-S,\qquad t=U/c
\]
保持原jet，t不被反演。原P1给
\[
\epsilon:=S-2At=\frac{fw-\frac23P_1}{c},\qquad f=2P_0.
\tag{6}
\]
原N1在尚未取E0/N0商前的准确式为
\[
N_1-\frac{UE_0}{2}-2wN_0
=2pxU+(K-p/2)S+2pAw .
\]
由此
\[
\boxed{
w-\chi t=
\frac{N_1-\frac{UE_0}{2}-2wN_0-(K-p/2)\epsilon}
{2pA}.}
\tag{7}
\]
该分母是旧pA单位。取实际恢复商后
\[
w=\chi t,\quad
q=(p\chi+c-2A)t,\quad
r=(v\chi+2A)t,\quad
\ell=(x\chi+c)t.
\tag{8}
\]
这里v=p，而原 \(T_1=-2p\epsilon+\cdots\) 全部保留。

真正PB含完整w²项：
\[
P_B=(D-1)^3-\frac{3D-2}{2}b+\frac32(1-D)w^2.
\tag{9}
\]
第3项前置纯稿已在整个(1)图普通支付D−1、χ，因此
\[
C_V=\frac32(1-D)\chi^2
\]
是真单位。于是
\[
\boxed{
V_*(x)=
\frac{2(D-1)^3-(3D-2)b}
{3(D-1)\chi^2}.}
\tag{10}
\]
取商前保留准确误差
\[
\boxed{
t^2-V_*=
\frac{P_B-\frac32(1-D)(w-\chi t)(w+\chi t)}
{C_V}.}
\tag{11}
\]
原P0/P1/E0/N0以及(3)–(7)的其它恢复误差仍按有限差幂返回。没有把(10)作为独立自由源，也没有擅付其分子为单位。

## 4. 两层完整代数，零纤维不删

系数代数使用
\[
\mathcal B=\mathbb Q(x)[t]/(t^2-V_*(x)).
\tag{12}
\]
它在 \(1,t\) 基上自由，无论V*是否为零。程序的乘法准确为
\[
(a+bt)(c+dt)=(ac+bdV_*)+(ad+bc)t.
\]
只除QQ(x)标量，不除含t的元，不选择V*平方根。
\(V_*=0\) 时保完整 \(t^2=0\) 幂零纤维。

在此上使用真正物理乘法
\[
\mathcal A=
\mathcal B[\epsilon]/(\epsilon^3)
\oplus\mathcal B[\delta]/(\delta^2),
\]
\[
\tau(z_0+z_1\epsilon+z_2\epsilon^2;\,y_0+y_1\delta)
=az_0+z_2+by_0+y_1.
\]
实际五行全部为
\[
\begin{aligned}
T_0&=(p\epsilon^2;\,1+v\delta),\\
T_1&=(-2p\epsilon+q\epsilon^2;\,w+r\delta),\\
T_2&=(p+q\epsilon+s\epsilon^2;\,h+j\delta),\\
T_B&=(1+w\epsilon+h\epsilon^2;\,0),\\
T_{B,1}&=(v+r\epsilon+j\epsilon^2;\,k\delta).
\end{aligned}
\tag{13}
\]
任何q、r、w、ℓ、T1²都没有按t0删除。

实际D作用为
\[
\mathsf DZ=
T_0(az_0+z_2)+T_2z_0+T_1z_1
+T_B(by_0+y_1)+T_{B,1}y_0.
\tag{14}
\]
程序形成 \(d=\mathsf D1\)，实际返回
\(d=(x+\ell\epsilon+M\epsilon^2;\,D+e\delta)\) 和 \(\tau d=2F\)。

## 5. 全十五原来源先形成

完整原P/N/mean定义：
\[
P(X)=\frac12\tau X^3-\frac32(\tau X)\tau X^2+(\tau X)^3,
\]
\[
N(X)=\frac12\tau[(d-F)X^2]
-(\tau X)\tau(dX)+F(\tau X)^2+\frac14\tau(X\mathsf DX),
\]
\[
E=aT_0^2+2T_0T_2+T_1^2+bT_B^2+2T_BT_{B,1}
-2\mathsf Dd-2d^2+4Fd.
\tag{15}
\]
A块取 \(T_0+zT_1+z^2T_2\) 的前三P/N系数；
B块取 \(T_B+zT_{B,1}\) 的前二系数；
mean取完整五坐标。

全部15顺序固定：
\[
[P_0,P_1,P_2,P_B,P_{B,1},
N_0,N_1,N_2,N_B,N_{B,1},
E_0,E_1,E_2,E_B,E_{B,1}].
\tag{16}
\]
程序先形成全部15个自由二次真值及actual分母，再返回各真值的两个基系数。之后实际核十五个t奇系数均零，不先凭奇偶性删去这些系数。

准确字面恢复零行是 **八个**：
\[
\boxed{[0,1,2,3,5,6,10,11].}
\tag{17}
\]
本模型PB已恢复，因此不再保它为第八个剩余源；也不同于t0模型中的NB1依赖关系。

固定七个剩余实际单x源为
\[
\boxed{
[4,7,8,9,12,13,14]
=[P_{B,1},N_2,N_B,N_{B,1},E_2,E_B,E_{B,1}].}
\tag{18}
\]
N2始终按完整(15)形成，保 \(B_N(T_0,T_2)+N(T_1)\)，不代入某个手写简式代替原定义。B的两次jet和两个mean也全部从(13)–(15)形成。

## 6. 实际分母和支持逐项付款

先置旧支持
\[
S_{\rm old}=x(1-x)cH.
\]
D−1和χ各自的约去分母必须由S_old反复gcd精确化为常数，保证其真实分子是前置原单位乘旧分母。

唯一最终支持为同一实际Rat演算中的真实分子乘积
\[
\boxed{
S_x=\prod_{q\in\{x,1-x,c,H,D-1,\chi\}}\operatorname{num}(q).}
\tag{19}
\]
本式没有对num再因式猜测、删重或重新选一个更小多项式。
所有恢复坐标、V*、C_V、原五行、十五真值的两个基系数，都逐一返回实际约去分母只由(19)支持构成。

没有额外I4子式、3x−2、6x−5、3D−2、t/V、七源首项或未知pure-x因子加入支持。x、1−x、c、H、D−1、χ各自的付款来源均在§1–3先已成立，而不是在本次gcd结果后补付。

令每个原实际标量源为
\[
R_i(x)=n_i(x)/d_i(x).
\]
必须逐个返回
\[
d_iR_i=n_i,\qquad 0\le i<15.
\tag{20}
\]
八个零源也保其15维标签，不能只输出剩余七个名称而省略原回乘。

## 7. 完整七序gcd和唯一目标

所有n_i在QQ[x]中已经是实际多项式。按(18)逐项固定扫描首一gcd，保完整十五标签
\[
\boxed{
g(x)=\sum_{i=0}^{14}a_i(x)n_i(x).}
\tag{21}
\]
即使提前成为1，余下全部七源仍完成扫描及等式返回；不换次序、不挑某一效果较好的原行。

若全部七源均为零，程序准确返回未决，不声称有解或空性。
否则固定
\[
e=\deg g,\qquad \text{唯一目标为 }S_x^e .
\tag{22}
\]
g常数时e0且目标1。只做一次普通除法
\[
S_x^e=qg+r .
\tag{23}
\]
若r非零，则准确保必要g及实际余式，不能增加e、添加支持、做另一个因式目标或选择x根。

若r0，乘(21)的原标签，必须实际返回
\[
\boxed{
\sum_{i=0}^{14}L_i(x)n_i(x)=S_x^e.}
\tag{24}
\]
这里没有参数域的未知分母清算：所有L_i已经在QQ[x]，整个未知x零纤维仍保留。除法中非零有理常数是QQ单位，物理支持只能来自(19)。

## 8. 原actualDEN、自由二次身份及全部恢复误差回填

式(24)之外，程序还以真实Rat求和返回
\[
\boxed{
\sum_{i=0}^{14}[L_i(x)d_i(x)]R_i(x)=S_x^e.}
\tag{25}
\]
随后以原15个Quad真值再次返回同一身份
\[
\boxed{
\sum_{i=0}^{14}[L_id_i]\,R_i^{\rm Quad}
=S_x^e+0\cdot t
\quad\text{在 }\mathcal B\text{ 中}.}
\tag{26}
\]
因此不是只检查已提取偶系数而遗漏一个奇余项。

(3)–(7)、(11)保完整原P2/Δ、P1/N1、PB与低mean的普通误差。
对任一原多项式，代入差以逐变量有限差幂返回，例如
\[
R(w)-R(\chi t)
=(w-\chi t)\sum_{j\ge1}r_j
\sum_{h=0}^{j-1}w^{j-1-h}(\chi t)^h .
\]
关于t²的差同理由(11)返回原PB/N1；整个过程只用已付x/y/c/H/p/A/D−1/χ分母。

Sx已是该整个原(1)商中的单位，所以(24)–(26)一旦完整返回，给
\[
\boxed{1\in I_{\rm original}+(v-p,\Delta).}
\tag{27}
\]
这个结论包括准确V0/t0厚度；不需要先取得tunit或独立t0排除。

原u/κ/η尺度和 \(\rho^2=\kappa\) 自由规范化仍保留。若(27)在扩张中成立，按自由基 \(1,\rho\) 取常数系数下降。没有选择ρ或t的某个数值平方根。

## 9. 固定输出和完成边界

输出只含：

1. 全十五自由二次原值的actual分子/分母profiles；
2. 十五t奇系数返回、八个准确零行、固定七序；
3. 六个已付支持的真实Rat profiles、全部实际分母付款计数；
4. 每个固定gcd和完整15标签的profiles；
5. 唯一Sx^deg g目标、实际商/余式；
6. 成功时全15 NUM／actualDEN／RAW乘子、(24)–(26)的证书SHA。

不打印完整系数，不factor，不枚举或近似根，不添加其它来源或物理头。首个时间调用后固定120秒绝对deadline和1GiB，外135秒，整个定义和最终回乘均在同一预算内。

最终只有以下准确范围：

- 七源全零或固定支持目标未整除：保未决的实际gcd/余式，不称空性；
- (24)–(26)全部返回：只排整个 \(v=p,\Delta=0\) 原面；
- 无论哪种状态，不称一般3+2或普通ISP已经完成。

任何实现、断言或资源异常按真实最后checkpoint保留，不自动重启或在本source内改目标。当前source/input仍数学0执行，根端发表前置纯稿后再独立登记唯一FIRST。
