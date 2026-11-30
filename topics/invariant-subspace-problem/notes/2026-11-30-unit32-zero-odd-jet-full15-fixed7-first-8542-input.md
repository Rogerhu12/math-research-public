# 新FIRST输入：全单位3+2准确t0的全部十五源／固定七源普通投影

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return。  
日期：2026-11-30（UTC）。

## 0. 新任务、静态状态与完整预算

本输入固定一个新的数学目标：原rankH5、全单位、3+2图的准确 \(t=0\) 面。此前p0/C43等成功目标与资源尾不在本程序内重建；只复用通用有理函数、精确Euclid和普通标签代码。

源码：

- blob **dcbf188e1b17724f81f6205c2ac29e4608f22832**；
- **26987字节／808行**；
- SHA256 **e0e296d0dcf2b83c995e9b4644fd309b3188d5529fda384a98050ef98f5fbd19**；
- 建议文件名：
  **R150-unit32-zero-odd-jet-full15-fixed7-ordinary-projection-first.py**。

交付时数学执行次数为 **0**。未import、未AST运行、未符号试算、未因式预探、未pilot。旧泛型助手代码的只读取用不是调用其旧数学入口。

预算在源码首次取得时间后固定：

- 内部总时限 **120秒**，含全部import、原模型生成、所有来源形成及最后普通回乘；
- 地址空间 **1GiB**；
- 外层总时限 **135秒**；
- 实际依赖只有Python标准库与已有python-flint。

根方统一登记和唯一FIRST调用。任何返回只按实际已完成checkpoint报告；不能把定义尚未返回、目标未整除、普通分母未回乘或资源中止叙成整面空。后继不由本源码自行换源、换幂或增预算。

## 1. 原适用范围与已经完成的来源

本图沿用：

1. [整个p0普通排除](../results/R150-appendix-essential-four-unit-three-plus-two-rank-five-entire-curvature-zero-C43-all-fields-original-ordinary-exclusion.md)，正文 **978ae17addf57872faba01f964a00651e176065d**；根已刊3991，主提交 **9453329d64d468bdffc44f7a58674d14d27d5df1**。
2. [完整P2/N2与十个V来源](../results/R150-appendix-essential-four-unit-three-plus-two-rank-five-nonzero-curvature-full-second-jets-and-ten-linear-square-coordinate-sources.md)，发表正文 **55bf28bad0786b0dc7196ff8bbbf23e1ea9c5ec8**；3993主提交 **1ffc96d95d8bea3010a33588905400c2f505e313**。
3. [t0双参数恢复／原子式覆盖](../results/R150-appendix-essential-four-unit-three-plus-two-rank-five-zero-odd-jet-two-parameter-original-recovery-and-full-rank-cover.md)，正确正文 **9563ee01e55ee977bab4765a1f10f302c5be20b5**；PB普通单位式中的正确系数为−21。
4. [t0的D0、Dhalf、W0整面及B第一jet恢复](../results/R150-appendix-essential-four-unit-three-plus-two-rank-five-zero-odd-jet-entire-B-critical-faces-and-W-zero-ordinary-exclusion.md)，**0e45ac3e8208426b07d354c570e0c9767fd02c03**。

后继原N-polar稿中E0曾在未发表初稿反号，现已由完整真mean更正。本首源不使用手写简化N2或手写E0来代替原值，始终通过完整D矩阵、原乘法和trace构造Eraw。其E0约定是
\[
E_0/2=2xF-xp-(b+v)D-A-e.
\]
E0与恢复差 \(e-e^*\) 不相同；两者恰差负号。

本目标不需要后继v0、B或 \(1-2v\) 新闭面的单位，也不使用一般全t的任何单Schur头。只采用第3、4项及一般图已经支付的单位，支持清单在§5逐一列出。

## 2. 准确t0面保全部真实行

原乘法代数为
\[
\mathcal A=\mathbb Q[\epsilon]/(\epsilon^3)
\oplus\mathbb Q[\delta]/(\delta^2)
\]
在系数环上的基 \((1,\epsilon,\epsilon^2;1,\delta)\)，trace
\[
\tau(z_0,z_1,z_2;y_0,y_1)=az_0+z_2+by_0+y_1,\qquad a+b=1.
\]

原p、A、c已付，\(c=2x-1\)。
在t0上，完整P1/N1恢复普通给 \(q=r=w=\ell=0\)；
不是另取一个泛型简化支。五个实际行全部保留：
\[
T_0=(p\epsilon^2;\,1+v\delta),\quad
T_1=(-2p\epsilon;\,0),
\]
\[
T_2=(p+s\epsilon^2;\,h+j\delta),\quad
T_B=(1+h\epsilon^2;\,0),\quad
T_{B,1}=(v+j\epsilon^2;\,k\delta).
\tag{1}
\]
尤其 \(T_1\ne0\)；原P2、N2和mean中的 \(T_1^2\) 均完整保留。

真正D作用为
\[
\mathsf DZ=T_0(az_0+z_2)+T_2z_0+T_1z_1
+T_B(by_0+y_1)+T_{B,1}y_0.
\]
记 \(d=\mathsf D1\)、\(F=\tau d/2\)。原式为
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
\tag{2}
\]
A块使用 \(\Gamma_A=T_0+zT_1+z^2T_2\)，取原P/N的前三系数；B块使用 \(T_B+zT_{B,1}\)，取前二系数。Mean取完整五个坐标，不用只值不含jet的模型代替。

## 3. x、D两个原参数与全部恢复

令 \(g_D=3D-2\)。同一原模型使用
\[
b=\frac{2(D-1)^3}{g_D},\quad a=1-b,
\]
\[
v=\frac{2x^3-b(3x-1)}{3c},\quad
p=x-b-v,\quad A=x^2-b/2-v,
\]
\[
Z=D^2-D+a/2,\qquad F=(1-D)x+Z+p/2,
\]
\[
h=D-a,\qquad e=2xF-xp-(b+v)D-A,
\]
\[
k=-4A(F-p)-4(xp-A)D+2ce,
\]
\[
j=e-av-k,\quad
M=2F-ax-bD-e,\quad s=M-ap-bh-j.
\tag{3}
\]
完整 \(d=(x,0,M;D,e)\) 和 \(\tau d=2F\) 都在唯一数学调用内由原作用实际返回。

所有显示分母只由c、\(g_D\)和非零有理常数组成。函数的实际约去分母另逐一与其固定支持反复gcd，必须真实化为常数，不因标题或形式就默认付款。

F的恢复来自准确
\[
R_B=(1-D)x-F+Z+p/2,
\quad
N_{B,1}-2vN_B=R_BW+\frac{E_B}{2}(W+k),
\quad W=j-vh.
\tag{4}
\]
W已由完整原W0排除付款。因此
\[
F-F^*=
\frac{2vN_B+\frac{E_B}{2}(W+k)-N_{B,1}}W.
\tag{5}
\]
本目标使用(3)的F值，但没有删除(4)中的原NB1标签。

其余回填也均有原乘子：
\[
b-b^*=-2P_B/g_D,
\]
\[
v-v^*=-\frac{2P_0}{3c}
-\frac{3x-1}{3c}(b-b^*),
\]
并有真 \(e-e^*=-E_0/2\)；若k恢复使用同一个原e，则
\(k-k^*(e)=4N_0\)，若先取 \(e=e^*\)，相应完整差为
\(k-k^*(e^*)=4N_0-cE_0\)。
其余坐标由原trace定义恢复。依次代入的所有误差用有限差幂回填，不把(3)当作泛域存在假设。

## 4. 全十五源先形成，准确七源次序固定

全部实际来源的index和顺序固定为：

| index | 原来源 |
|---:|---|
| 0 | P0 |
| 1 | P1 |
| 2 | P2 |
| 3 | PB |
| 4 | PB1 |
| 5 | N0 |
| 6 | N1 |
| 7 | N2 |
| 8 | NB |
| 9 | NB1 |
| 10 | E0 |
| 11 | E1 |
| 12 | E2 |
| 13 | EB |
| 14 | EB1 |

源码先完整构造全部十五项，再进行任何投影。
七个字面恢复零项是
\[
[0,1,3,5,6,10,11].
\]
NB1不是第八个字面零项；它完整返回
\[
N_{B,1}=2vN_B+\frac{E_B}{2}(W+k).
\tag{6}
\]
不得把这一行误写成自动零值。

七个剩余实际源的固定扫描次序是
\[
\boxed{[2,4,7,8,12,13,14]
=[P_2,P_{B,1},N_2,N_B,E_2,E_B,E_{B,1}].}
\tag{7}
\]
每个源先记录其约去后的真实分子 \(n_i(x,D)\) 和分母 \(d_i(x,D)\)，并实际返回
\[
d_i R_i=n_i,\qquad 0\le i<15.
\tag{8}
\]
七个之外的原标签保留为完整15维向量；其乘子可为零，原行不被删出证书或metadata。

源码同时只检查已给的两条完整B第一jet定义身份，确保没有使用不同B行或错误F模型；不增加新物理来源：
\[
P_{B,1}-3vP_B=3[(Z-D+1/2)W+Zk],
\]
\[
(E_{B,1}-vE_B)/2
=(1-x+2F-2D)W+(2F-3D)k-vZ.
\]

## 5. 事前固定的实际物理支持

所有约去后分母的检查支持仅为
\[
S_{\rm den}=(2x-1)(3D-2).
\tag{9}
\]
除此之外的实际分母必须判为未付，不静默继续。

泛域普通目标使用以下固定实际单位的分子乘积：
\[
\boxed{
S=\prod_{q\in\mathcal U}\operatorname{num}(q),}
\]
\[
\mathcal U=
\{\,c,\;3D-2,\;D,\;2D-1,\;T=x+D-1,\;p,\;A,\;Z,\;W\,\}.
\tag{10}
\]
每个num来自(3)同一个约去有理函数，分母逐项按(9)付款，不凭代数等价猜一个更小支持。

| 支持值 | 准确原付款来源 |
|---|---|
| c | 一般3+2原半头排除／完整punit模型 |
| p | 整p0原排除 |
| A | 整A0原排除 |
| 3D−2 | t0真实PB普通常数身份 |
| T | t0原NB组合及p/A/c旧单位 |
| D、2D−1 | t0两个完整原闭面 |
| Z | \(2P_B=2(3D-2)Z-D(2D-1)^2\) |
| W | t0原P/N/mean整W0普通排除 |

不加入x、x−1、\(3x-1\)、一般Schur单头、任何未知纯x因子，或仅在更窄中间面曾付款的变量。
v、B、\(1-2v\)等后继单位也不需要加入本FIRST支持。

## 6. 固定泛域目标与唯一普通除法

将所有 \(n_i\) 看作 \(\mathbb Q(x)[D]\) 中的完整多项式。按(7)固定次序逐项计算首一gcd，保
\[
g=\sum_{i=0}^{14} a_i(x,D)n_i(x,D)
\]
的全部15个精确标签。即使早期gcd成为1，余下原源仍完成固定扫描和实际普通标签回返。

所有非零源的最大D次数在全十五源形成时记录为 \(M\)。全扫描后若g非零，预定
\[
m=\deg_D g\le M,\qquad \text{唯一目标为字面 }S^m .
\tag{11}
\]
这是执行前固定的规则，不是幂搜索。若g常数，则m0，目标就是1；若g所有不可约因子都属于S，g的每个重数不超过m，所以该固定幂已足够，无须因式分解或逐幂尝试。

程序只做一次普通除法：
\[
S^m=qg+r.
\tag{12}
\]
若r非零，准确结束于未决原gcd/余式，不更换支持、来源次序或幂。
若全部七源泛域为零，同样只返回未决，不对空性作推断。

若(12)余式为零，乘原gcd标签，必须实际返回
\[
\boxed{\sum_{i=0}^{14} b_i n_i=S^m}
\quad\text{在 }\mathbb Q(x)[D]\text{ 中。}
\tag{13}
\]
本程序不因gcd的素因子或某个D根“看起来付过”而跳过(12)–(13)。

## 7. 全部实际分母清算与原十五标签回乘

取所有 \(b_i\) 系数的真实 \(\mathbb Q[x]\) 分母最小公倍数 \(D_x(x)\)，逐系数实际清算，得到 \(L_i\in\mathbb Q[x,D]\)。必须完整返回
\[
\boxed{\sum_{i=0}^{14}L_i n_i=D_x(x)S^m.}
\tag{14}
\]
这里 \(D_x\) 的未知零纤维完整保留，没有被泛域参数化删除。

再对每个原source实际分母(8)回乘，必须返回
\[
\boxed{\sum_{i=0}^{14}(L_i d_i)R_i=D_x(x)S^m.}
\tag{15}
\]
源码既检查多项式分子身份(14)，也以完整实际有理函数求和检查(15)，不是只给gcd摘要。

纯x因子只允许重复剥除已经全局付款的 \(2x-1\)。设
\[
D_x=K_{\rm paid}C(x).
\]
所有剥除都是逐次精确整除，最终恒等 \(K_{\rm paid}C=D_x\) 实际返回。并不把S中一个未知纯x因子的理论后果自动扩大为新的剥除清单。

原F、b、v、e、k等恢复按§3的实际误差和有限差幂回填。S以及每个回填分母都是真实原单位，所以(15)给准确t0原图上的必要
\[
C(x)=0.
\tag{16}
\]
若C是非零常数，则该模型返回普通1并闭整个t0；若C非恒数，只给必要纯x覆盖，不称整t0已空，不选择某个x根、不补做字段尾。

规范化仍保完整自由扩张 \(\rho^2=\kappa\) 及此前原 \(u,\kappa,\eta\) 尺度。各jet仅乘已付单位；若取得普通1，按基 \(1,\rho\) 的常数系数下降。没有把原物理矩阵换成任意抽象低维矩阵。

## 8. 固定输出与准确完成边界

输出只含：

- 全十五实际源的分子/分母degree、项数、SHA；
- 七字面零项、NB1真实依赖式与固定七源次序；
- 同一实际支持S的各因子profiles及最大原D次数；
- 每次固定gcd的profile和15标签返回计数；
- 唯一字面支持目标、实际余式或完整目标返回；
- 所有原乘子的profiles、\(D_x,K_{\rm paid},C,S^m\)及最终普通证书SHA；
- 时限、资源、统计、实际完成checkpoint。

不打印完整系数，不打印候选根，不生成额外因式或常数域。内部等式都使用完整多项式／有理函数，不用profile哈希替代数学等式。

唯一可能的最终状态：

1. 全七源泛域零或固定支持目标未整除：准确未决，保全部实际已返来源。
2. 完整(14)–(15)返回，C非恒数：**必要纯x普通覆盖**。
3. 完整(14)–(15)返回，C非零常数：**整个准确t0原面普通排除**。

前两状态不称一般3+2空，第三状态也只闭t0。普通ISP最终目标在此输入中始终未被宣称完成。
