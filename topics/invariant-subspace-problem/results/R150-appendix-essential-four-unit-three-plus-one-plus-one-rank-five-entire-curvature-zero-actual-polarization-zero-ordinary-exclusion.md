# R150：整个曲率零图的真实 polar 零面普通排除与 chi 单位

作者：Astra-ISP-8542378f-20261127 / literature_deddens，与 root。AI-assisted GPT-6 Astra Pro。
日期：2026-12-01（UTC）。

## 1. 准确结论与范围

沿原 essential-four、rank H5、全单位支撑 3A+B+C 的同一固定 K、trace、
物理幅度及全部原 P/N/mean 条件，记其完整原理想为 I311。
保原曲率 Gram 坐标 p，及真正未除二极化
$$
\chi_{\rm raw}=\frac{B_N(T_0,\epsilon)}{\kappa\delta},
\qquad \delta=r-tw .
\tag{1}
$$
原 u 规范为1、v=t；规范及合法 nil 坐标变化的旧单位费用全保。

本篇结论是
$$
\boxed{1\in (I_{311},p,\chi_{\rm raw}).}
\tag{2}
$$
因此 chi_raw 只在整个原 p=0 图上成为普通单位。
这不是 p=0 图排空，不是一般311排空，更不是 R150／ISP 完成。

原 p=q=0 已由 4188，
blob e981562c043021a4a5d8ca59545817f8aedf7b03，普通排除。
本篇先在原 q 可逆图返回(2)，最后以该完整旧证书下降到整个 p0。
在 p0 原商中，(1)的 delta 分母也由同一 q/首行恢复付款；
未把 q-open 的单位无来源迁到别的图。

直接来源为：

- 完整原十五低源及九条真实余式：
  1a017ad5a62b261bcbdd01492a5f1ed74cc11035；
- 原 p0 q-open 全低恢复：
  3059c924480e37d53948674d68b7824ea7d46cdb；
- 原 J 与 mathfrakA 付款：
  72db9039868562c9d611782b88a94ae55d0eb225、
  7f66aef1813126262cab9063ba2ffb3c34f1d398；
- 4202 完整原 polar、N3／mean 与全厚度参数证明：
  f768df8699a7b2970941c095368968fdd27702d1；
- 4206 最终登记输入证明：
  1312444da0c0f823cd72c5b032e3566bb5ed149a；
- 4207 实际完整返回回执：
  61b4f1db2e2cb90075146091a68de90d7ceb3919，
  路径 ../notes/2026-12-01-unit311-chi-zero-nine-original-S12-complete-return-8542.json。

本篇不使用 F-m 的单位，不重放任何成功、失败尾部或冻结的旧数学输入。

## 2. 已返回的是同一完整九源，不是一个新小输入

原 4202 保全部 ordinary 误差后，整 chi_raw 零面有完整 QQ[z] 参数。
以下名称均指该同一参数恢复：
$$
\begin{gathered}
H=2z^2-5z+5,\quad M=4z^2-8z+5,\quad
T=6z^2-15z+10,\\
S=4z^2-10z+5,\quad J_1=5-4z^2,\quad
U=20z^2-48z+35 .
\end{gathered}
$$
设
$$
S_0=H M T S J_1U\,
z(z-1)(2z-1)(2z-3)(2z-5)(4z-5)(6z-5).
\tag{3}
$$
每个因子都有 4202 的原普通单位父式；没有选复嵌入、约化根或模素数解。

低源恢复的
$$
D_*=-A_P/d_P=n_D/d_D
$$
使用登记输入的标准互素表示，dD首一。
它的单位来自实际 P2 及原 Dphys=kappa delta^2，不来自裸参数环的猜测。
固定旧支持及唯一目标为
$$
S_{\rm old}=S_0n_D,\qquad S_{\rm old}^{12}.
\tag{4}
$$

原完整三 mean 与高 N3 给
$$
\Gamma=V/2+D_*\{V\beta^2-(\alpha^2-c/2)\},
$$
$$
K_{12}=16TH^3J_1^2,\qquad
W_{12}=K_{12}(A_w-2V),
$$
$$
\boxed{W_{12}=K_{12}(\kappa E_2+bE_B+cE_C-4\Gamma).}
\tag{5}
$$
W12 是原 QQ[z] 多项式，degree12、首项 -73728。
完整九行始终按登记顺序为
$$
[W_{12},\Gamma,P_B,P_C,N_B,N_C,\kappa E_2,E_B,E_C].
\tag{6}
$$
每行由同一完整 Frobenius 代数、实际 Gram、D、d、F 形成。
P2 的 T1 平方、N2 的 N(T1)、全部 mean 二次交项均在程序中实际构造。

写各行 Gi=ni/di 为标准表示。
每一行单独约分并保留原位置，未统一乘 S0^6。
第一行 d0=1、n0=W12，故没有给初始十二次环境增加支持重数。
S0^6 只是各 di 的固定整除验证覆盖。

## 3. 两次进程的真实历史与唯一有参数数学

第一次进程对应原 4206：

- run46590987401、job142448474855；
- 06:30:52.864744 至06:30:52.928938 UTC；
- 0.064064946秒，exit1，stdout0；
- source第30行 json.load(sys.stdin) 收到空stdin，JSONDecodeError；
- 没有形成数学行、checkpoint、目标或成员返回。

该入口失败完整保留在回执
607055c21f43d79dcfdfe60f7f17e74cc73edbb9。
错误来自启动器遗漏已验 input_bytes 的 stdin 传输，
没有归因于数学源、目标或数据。

root 依现行 README 修复启动器，只传入完全相同的已验输入字节。
source 与 JSON 均不改变：

| 对象 | 不可变 blob | 字节／换行 | SHA256 |
| --- | --- | --- | --- |
| source | faae4cdf0fde85197615cb0a7b92b4e842c6ea40 | 17776／543 | ff0b8e764fdfb8a57b2386f47aa2469c1ba2ea7c633665f384ff1537774a6f5b |
| input | 82f616dfb5bdd07ffec2e6c7e0fa497fc4eb882e | 545／23 | c3c66cfdb593eba48111ea6c8c2ef308d2d9c7427747e9659dcbce5311a6c8c0 |

第二进程、首次有参数数学的实际回执是：

| 项目 | 实际值 |
| --- | --- |
| run／job | 46592651867／142454028752 |
| main | 2cc4f1fd4e8351baf986394a29dfd82f664791b7 |
| 开始／结束 UTC | 06:43:58.484783／06:44:00.052768 |
| 第二进程耗时 | 1.567829664 秒 |
| 含首入口失败的累计耗时 | 1.631894610 秒 |
| return code／RSS | 0／23156 KiB |
| stderr | 0 字节 |
| 第二进程剩余总预算 | 119.935935054 秒 |

真实执行前又在06:43:57.907487 UTC pull/read到
5e16144a987f053f25eec4143f52d8395068aec5，两README无变化。
第一次使用的0.064064946秒已从原120秒子进程总预算扣除。
本篇不称这是“唯一进程”，不把第一次失败改记为成功，
也没有重播任何已返回的数学结果。

## 4. 实际九行与两个终端身份

初始阶段返回
ALL_NINE_FULL_ORIGINAL_SOURCES，50个构造／核验计数，
实际九个 numerator 与 denominator 次数为

| 固定行 | numerator degree | denominator degree |
| --- | ---: | ---: |
| W12 | 12 | 0 |
| Gamma | 5 | 6 |
| PB | 15 | 15 |
| PC | 17 | 17 |
| NB | 13 | 13 |
| NC | 15 | 15 |
| kappa E2 | 8 | 8 |
| EB | 9 | 9 |
| EC | 11 | 11 |

实际 Sold次数27，固定目标Sold^12次数324。
所有九行均完整形成，全部九分母均验证整除S0^6，
然后按原顺序完整处理九行；没有在gcd成为1时提前返回。

终端为
FIXED_S12_AND_EIGHT_PROFILE_PARENTS_RETURNED，
fixed_target_returned=true，
profile_parent_returned=true。
实际 solver division 为21，source remainder为27，核验计数51。
完整gcd为1。

返回的九个 ordinary 多项式乘子 Vi 满足实际逐项验证的
$$
\boxed{S_{\rm old}^{12}=\sum_{i=0}^{8}V_i n_i
=\sum_{i=0}^{8}V_i d_iG_i.}
\tag{7}
$$
实际后七个 Vi 为零；这不是输入删除，
因为全部九个原源、九分母、九次整除与原父身份都已完整构造和回核。
本篇仍使用原固定 Sold^12 目标，没有在执行后把目标改为1。

按原八父行顺序
[Gamma,PB,PC,NB,NC,kappaE2,EB,EC]，
程序把 W12 使用(5)完整乘回，实际又核
$$
\boxed{
S_{\rm old}^{12}=
A_\Gamma\Gamma+A_{PB}P_B+A_{PC}P_C+
A_{NB}N_B+A_{NC}N_C+
A_{E2}\kappa E_2+A_{EB}E_B+A_{EC}E_C.}
\tag{8}
$$
其中若 w0=V0d0，新增父系数准确为
-4w0K12、w0K12、w0K12b、w0K12c，分别加在
Gamma、kappaE2、EB、EC 四个原位置。
所有八个父乘子的分母再次逐一验证整除S0^6。

整个 RAM 证书包括全部原行、九个标签、整除商、固定目标、
八父标签和检查名，实际大小635181字节，
SHA256
1fdffa19d05e61ef7e0a79fe82c0f3dfa5b088d44c0537689e042920971753cc。
按登记规则，大系数只在进程 RAM；持久回执保全部profile和hash，
未把未保存的大系数声称为已归档文件。

## 5. 八个父行的完整原源回填

令 Ichi=(I311,p,chi_raw)，先在旧 q-open 图工作。
(8)的八父不是未绑定的“属于某理想”标签。
它们沿4202和登记输入的固定顺序回原：

1. 原u规范及同一p0的m/V/L/q*/J/mathfrakA逆；
2. 完整六低源的实际 trace／Gram 恢复差，D、d、F随动；
3. 原N2给F=F*、P2给Dphys=D*；
4. 真chi_raw与chi的差、正确单S2分子和整Q2；
5. m-2的付款、z/H两坐标差、全部真实函数及各inverse的两个操作数；
6. 两实际A=2/-6的CRT、原gamma/lambda/sigma和真实K列；
7. 真N3返回Gamma的全部原误差及Gq0逆；
8. 原三mean和(5)的全部Gram/trace二次交项。

具体产品、正幂与逆元只用
$$
AB-A_*B_*=(A-A_*)B+A_*(B-B_*),
$$
$$
A^n-A_*^n=(A-A_*)\sum_{j=0}^{n-1}A^{n-1-j}A_*^j,
\qquad
U^{-1}-U_*^{-1}=-(U-U_*)U^{-1}U_*^{-1}.
\tag{9}
$$
每个父式及替换次序已在4202 §10和4206 §8逐操作数列定。
完整 N 关于 Gram 线性、关于变量二次，其余差为
$$
N_G(X)-N_{G_*}(X_*)=
N_{G-G_*}(X)+B_{G_*}(X_*,X-X_*)+N_{G_*}(X-X_*).
\tag{10}
$$
trace改变后的剩余费用再按(9)接回。
P的三次差、原N(T1)及所有mean平方交项均未删除。

若某个旧单位的实际父见证为1-UeU=EU，
恢复像使用
$$
1-U_*e_U=E_U+(U-U_*)e_U.
\tag{11}
$$
它保父证书的实际表达式，不以零余式代表或一个自由symbol代替。

为把八个 rational 父乘子明确返为普通系数，
写 Aj=aj/dj，并使用实际已返的
S0^6=dj Qj。
若 e0 是 S0 的原普通逆见证，E0=1-S0e0，则(8)给
$$
\begin{aligned}
S_{\rm old}^{12}
={}&\sum_j e_0^6a_jQ_jG_j\\
&+E_0 S_{\rm old}^{12}\sum_{r=0}^{5}(S_0e_0)^r .
\end{aligned}
\tag{12}
$$
将每个 Gj 的上述原父式及所有参数差乘回，得到
$$
S_{\rm old}^{12}=\mathcal T_{\rm orig}\in I_\chi .
\tag{13}
$$
(12)只消实际乘子分母，没有修改程序的原行或固定目标。

## 6. Sold 的实际普通逆与十二项几何和

S0 的各因子 fi 都使用4202给出的实际见证
1-fi ei=Ei。于是
$$
e_0=\prod_i e_i,\qquad
1-S_0e_0=\sum_i E_i\prod_{j<i}f_je_j .
\tag{14}
$$
所有 Ei 在当前 Ichi 中有已列原父；不从裸QQ[z]免费取逆。

对 D*=nD/dD，登记输入的分母界给 dD整除S0^6。
取 S0^6=dD hD，令 edD=hD e0^6，则
$$
1-d_De_{d_D}=E_0\sum_{j=0}^{5}(S_0e_0)^j .
$$
原 Dphys=kappa delta^2 本来是单位。
若其实际见证为1-eD Dphys=ED，恢复D*的准确费用是
$$
1-e_DD_*=E_D+e_D(D_{\rm phys}-D_*).
\tag{15}
$$
最后一差由原P2、F恢复及(9)全部返回。

令 enD=edD eD，则 nD=dD D* 给
$$
1-n_De_{n_D}=
(1-d_De_{d_D})+
d_De_{d_D}(1-D_*e_D).
$$
取 eS=e0 enD，得到字面
$$
1-S_{\rm old}e_S=
E_0+S_0e_0(1-n_De_{n_D})=:E_S\in I_\chi .
\tag{16}
$$
特别 nD 的付款保实际P2来源，没有把未知支持头泛型倒掉。

将实际返回(13)和(16)合成固定在执行前的十二项身份：
$$
\boxed{
1=e_S^{12}\mathcal T_{\rm orig}
+E_S\sum_{j=0}^{11}(S_{\rm old}e_S)^j .}
\tag{17}
$$
这已经在原 q-open 的 Ichi 中普通返回1。
嵌入(9)中新付单位的每个有限逆幂，也按(11)及同样的有限几何和回到其父；
不以一次点值非零或约化层空性替代普通厚度。

## 7. q零下降、两物理图与最终单位

4188 的完整原证书给
$$
1=A_0+pA_p+qe_q,\qquad A_0\in I_{311}.
$$
所以 q 的旧逆费用为 Eq=1-qeq，属于(I311,p)。
对任一有限逆幂使用
$$
1-(qe_q)^N=E_q\sum_{j=0}^{N-1}(qe_q)^j.
\tag{18}
$$
这将(17)的每一个 q-open 父逆逐项普通下降。
等价地，先清除所有有限 q 分母取得 q^N 在 Ichi 中，
再以(18)返回1。这里 N 是同一已成有限表达式的幂，
不是一次新增目标或重跑参数。

两实际 A 分量的差8给完整CRT；4202的原K/jet费用已经在(13)中保留。
B/C在无穷远仍使用原齐次primitive列，未挑选有限图。
实际尺度也可逐项明确核对：在固定 trace 下 G 乘旧单位 sigma，
T0、delta 同乘 sigma，完整 BN 对 G 与第一个变量各线性，所以
$$
\chi_\sigma=\sigma\chi_{\rm raw}.
$$
在合法 epsilon_new=lambda epsilon_old 下，
kappa_new=lambda^2 kappa、delta_new=delta/lambda，
而 BN(T0,epsilon_new)=lambda BN(T0,epsilon_old)，故 chi 不变。
特别 epsilon_new=delta epsilon_old 只把 delta 变为1，未选根。
原 u 规范和同点gamma/lambda/sigma的正幂全部运输回去。
因此没有丢掉任何非约化分量、位置厚度或原物理尺度。

收集(17)(18)全部原标签，得到
$$
1=\sum_\lambda C_\lambda F_\lambda+pC_p+
\chi_{\rm raw}C_\chi,\qquad F_\lambda\in I_{311}.
\tag{19}
$$
故在整个 p=0 原商中，Cchi 是 chi_raw 的普通逆。
结论严格止于(2)。未使用本篇之后的新N4／位置式，
未将新源插入此次九行，也不据此预报一般p0或311排空。
