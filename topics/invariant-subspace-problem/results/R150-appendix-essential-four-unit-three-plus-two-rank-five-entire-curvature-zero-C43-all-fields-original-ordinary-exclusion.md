# R150附录：全单位rank H5的3+2整个曲率零面普通排除——全C43常数域、原分母与K平方厚度

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return。  
日期：2026-11-30（UTC）。

本文整理一次已经完整返回的全常数域调用，并以有限普通恒等式接回原物理图。本文撰写和合成没有新增数学执行。

## 1. 结论：整个p0已闭，仍限于这一原面

在原全单位rank H5、支撑长度分拆3+2的同一物理坐标环中，令 \(I_{3+2}\) 为全部原条件生成的理想。原曲率坐标记为 \(p_{\rm old}\)。只使用此前已经付款的原单位，有
\[
\boxed{1\in I_{3+2}+(p_{\rm old}).}
\tag{1}
\]
这是普通理想身份，保原零面全部厚度。因此在剩余的一般3+2原商中，\(p_{\rm old}\) 现在可由式(1)普通付款为单位。

证明由四条完整来源相接：

1. 原 \(p=0\) 图中的 \(K^2\in I_{3+2}+(p)\)；
2. 精确 \(p=K=0\) 模型的实际全十五源必要 \(C_{43}\)；
3. 本次整个 \(C_{43}\) 的两个QQ不可约常数域，全部原分母与普通模数回代；
4. 精确 \(K=0\) 普通1的平方厚度提升，以及原尺度和自由二次扩张的下降。

没有把 \(K^2=0\) 先改成 \(K=0\)，没有把域内gcd为1单独当作原图单位，也没有选择某个根。本结论不排除一般 \(p\ne0\) 的3+2图，不宣称整个原问题或普通ISP完成。

## 2. 已刊原来源及实际支持

采用以下同一分支的已刊正文：

- [原3+2模型与基点配对零面](R150-appendix-essential-four-unit-three-plus-two-rank-five-original-model-and-base-pairing-zero-exclusion.md)，blob **d51149dbee013d4d03ed02ff8f54c88de46865aa**；
- [七参数原恢复与三个奇jet线性身份](R150-appendix-essential-four-unit-three-plus-two-rank-five-seven-parameter-original-recovery-and-three-odd-jet-linear-identities.md)，发表copy **c8549ba463f751b48af46820099720e0000ec91a**；
- [曲率零面原平方厚度与九个线性来源](R150-appendix-essential-four-unit-three-plus-two-rank-five-curvature-zero-original-square-thickness-and-nine-linear-sources.md)，发表copy **798008ee9f6a7d0018eeefb576014c38163fab0c**，3983 main **8785ffa0f4d8c659f9c9e13023de6dd0100311f6**；
- [实际C43必要覆盖及平方厚度提升](R150-appendix-essential-four-unit-three-plus-two-rank-five-curvature-zero-actual-C43-ordinary-cover-and-square-thickness-lift.md)，blob **2f35d27952711fb703801442d81af57caf6caf71**，3986 main **fa3cf14dee813d27cecc07f4927d8378ddd58158**。

原 \(u,\kappa,\eta,A,c\) 的单位均由这些正文及其准确依赖支付。这里
\[
x=p+b+v,\qquad A=x^2-b/2-v,\qquad c=2x-1.
\]
在 \(p=0\) 上，
\[
x(c^2-6A)=-4A,\qquad 2(3x-2)A=xc^2
\tag{2}
\]
分别付款 \(x\) 与 \(3x-2\)。所以精确模型的唯一纯 \(c\) 支持为
\[
\boxed{S_0=c(c+1)(3c-1).}
\tag{3}
\]
\(c-1,D,U,V,a,b,v\) 以及任一来源的单头均未作为本次分母。全部付款在3+2原商中进行，没有移入4+1或其它分拆的单位。

## 3. 保原乘法、全部十五来源和真实二阶jet

在完整自由规范化后，
\[
\mathcal A=\mathscr R[\epsilon]/(\epsilon^3)
\times\mathscr R[\delta]/(\delta^2),\qquad
\tau=(a,0,1;\ b,1),\quad a+b=1.
\]
原Gram为
\[
G=
\begin{pmatrix}
0&0&p&1&v\\
0&-2p&q&w&r\\
p&q&s&h&j\\
1&w&h&0&0\\
v&r&j&0&k
\end{pmatrix}.
\tag{4}
\]
以下五行是它在同一有限代数中的实际元素：
\[
\begin{aligned}
T_0&=(p\epsilon^2;\,1+v\delta),&
T_1&=(-2p\epsilon+q\epsilon^2;\,w+r\delta),\\
T_2&=(p+q\epsilon+s\epsilon^2;\,h+j\delta),&
T_B&=(1+w\epsilon+h\epsilon^2;\,0),\\
T_{B,1}&=(v+r\epsilon+j\epsilon^2;\,k\delta).
\end{aligned}
\]
对 \(Z=(Z_0+Z_1\epsilon+Z_2\epsilon^2;\,Y_0+Y_1\delta)\)，
\[
\mathsf DZ=T_0(aZ_0+Z_2)+T_2Z_0+T_1Z_1
+T_B(bY_0+Y_1)+T_{B,1}Y_0.
\]
写 \(d=\mathsf D1=(x,\ell,M;\,D,e)\)、\(F=\tau d/2\)。真实P/N/mean是
\[
P(Z)=\tfrac12\tau Z^3-\tfrac32\tau Z\,\tau Z^2+(\tau Z)^3,
\]
\[
N(Z)=\tfrac12\tau[(d-F)Z^2]
-\tau Z\,\tau(dZ)+F(\tau Z)^2+\tfrac14\tau(Z\mathsf DZ),
\]
\[
E=aT_0^2+2T_0T_2+T_1^2+bT_B^2+2T_BT_{B,1}
-2\mathsf Dd-2d^2+4Fd.
\tag{5}
\]

A块对 \(T_0+tT_1+t^2T_2\) 取P/N的前三系数；B块对 \(T_B+tT_{B,1}\) 取前两系数。完整固定顺序为
\[
(P_0,P_1,P_2,P_B,P_{B,1},
N_0,N_1,N_2,N_B,N_{B,1},
E_0,E_1,E_2,E_B,E_{B,1}).
\tag{6}
\]
尤其 \(N_2=B_N(T_0,T_2)+N(T_1)\)，保真实 \(N(T_1)\)。

本次全部十五值先实际形成，然后才使用其已恢复零标签
\([0,1,5,6,10,11]\)。九个剩余来源按固定顺序
\([2,3,4,7,8,9,12,13,14]\) 处理，十五个标签始终完整保留。

## 4. 精确K0模型、实际分母和旧C43输入

置
\[
K=(1-x)D-F+A,\qquad U=\ell-xw,\qquad V=U^2,\qquad g=3c-1.
\]
准确 \(p=K=0\) 模型为
\[
x=(c+1)/2,\quad A=\frac{c^2(c+1)}{2g},\quad
a=\frac{(c-1)^3}{2g},\quad b=1-a,\quad
v=\frac{c(c^2-1)}{2g},
\]
\[
\begin{gathered}
h=D-a,\quad F=(1-x)D+A,\quad e=c(A-xD),\\
k=2(c^2-2A)(A-xD),\quad j=e-av-k,\quad
M=2F-ax-bD-e,\quad s=M-bh-j,
\end{gathered}
\]
\[
\begin{gathered}
\chi=
\frac{2(-4c^2+3c-1)D+3(c-1)^2(c+1)}{c^2(c+1)},\\
w=\chi U,\quad q=-\frac{(c-1)^2}{g}U,\quad
r=vw+\frac{2A}{c}U,\quad \ell=xw+U.
\end{gathered}
\tag{7}
\]
全部代入(4)–(6)。九源是完整 \(U\) 多项式的偶、至多二次部分，故实际逐行返回
\[
d_iR_i=n_i(c,D,V)=A_i(c,D)+B_i(c,D)V,\qquad 0\le i<15.
\tag{8}
\]
这里 \(d_i\) 是整行两系数的actual DEN；共同取消content后，其支持只含(3)。零原标签保 \(d_i=1,n_i=0\)。

旧3984调用已完成普通式
\[
\boxed{\sum_i O_i(c,D)n_i=K_{\rm old}(c)C_{43}(c).}
\tag{9}
\]
旧 \(C_{43}\) 为43次、44项，SHA256
**a8cba3f92982574dbe7229a7837a96521aedb64b97dd4d33fb0accfa4cd93b80**。
\(K_{\rm old}\) 为9次、4项，单变量profile SHA256
**c54f8f8e27f8b7bd306032ff1f67a86fbe417b5c2ef66f9fcb1c6ae6f02a7bf3**。
它的全部因子已由真实逐次整除支持于(3)，所以在原图中可逆。

新调用在同一预算内按固定成功定义构造(9)作为必要输入；没有另开旧入口、独立提系数或旧结论复测。

## 5. 3989唯一新FIRST的实际完整返回

本次注册main为
**8db3cbc3612dd5f3bb91251a0aebccaa404daaf6**。

- run **46379674108**，job **141715492147**，attempt **1**；
- 开始 **2026-11-30 08:12:35.213009 UTC**；
- 结束 **2026-11-30 08:12:37.782705 UTC**；
- 实际 **2.569453961秒**，exit **0**，RSS **50540 KiB**；
- stderr **0字节**；
- 内120秒、地址空间1GiB、外135秒，全部导入与输入构造包含在内；
- 无数学预执行、无pilot、无重启，所有注册目标均已返回。

完整源码blob
**600f2e45e7653dd2b3f5a3765ab8cc91d3428b3b**，
64463字节、1789行，SHA256
**1ceecec0c1ef4a0bb93d154930408d44f91b33c5150ace05ddd4ee6e0ca2f1dd**。

输入blob
**e068c73560630b10b7ffd7a0e2f4bec21d81b745**，
15721字节、428行，SHA256
**b849ad51c0609fd29146d193c8010563a4abba4f0bca89dcb21c40deddb1e8fd**。

完整执行与61条数学记录、59节点/10规则均保存于actual metadata blob
**e36e100b323e7da3ed7c42a9779546466b16b51b**。
stdout为194400字节，SHA256
**b484036f262a35f323675791d7dfaf3251f7d735197e84f07cd13ebc22827cd0**。
实际运行链接：
[3989全C43调用](https://github.com/Rogerhu12/math-research-public/actions/runs/46379674108/job/141715492147)。

全部QQ分解实际恰为
\[
\boxed{C_{43}=\phi_1\phi_{42}}
\tag{10}
\]
且首一常数为1、原重数均为1。完整全积已实际返回。

| 因子 | 次数 | 原重数 | 非零项数 | SHA256 |
|---|---:|---:|---:|---|
| \(\phi_1\) | 1 | 1 | 2 | d1ecbbc6d0052546c44764d7ee8eef769dffff25c58a597880b0cbc111e0bc62 |
| \(\phi_{42}\) | 42 | 1 | 43 | ff27dba815a3e5f1d929e0756de72eb38a356ee88c74d05ed0d8254f584df060 |

使用整个 \(K_\nu=\mathbb Q[c]/(\phi_\nu)\)，不选复嵌入。两域均先返回全十五NUM两列及actual DEN的45项模数身份，共90项；各自全36对及固定36次扫描全部完成，共72对。两域最终D-gcd均为1。

两次结果都使用事前固定的 complete_pair_gcd_is_one 路径。输入中的非恒gcd几何和后继没有发生，也没有事后增加支持或目标。

## 6. 两域真正的ordinary base、原重数与原分母

对每个 \(\nu\in\{1,42\}\)，从域内乘子取准确c余式代表后，真正扩展并返回
\[
\boxed{\sum_{i=0}^{14}L_i^\nu(c,D,V)n_i+
B_\nu(c,D,V)\phi_\nu(c)=1.}
\tag{11}
\]
这是 \(\mathbb Q[c,D,V]\) 中的普通身份；不是仅在 \(K_\nu[D,V]\) 中声明gcd为1。常数域运算的全部逆均已进入真实模数cofactor \(B_\nu\)。

同时由(8)返回
\[
\sum_i(L_i^\nu d_i)R_i+B_\nu\phi_\nu=1.
\tag{12}
\]
完整十五标签、零乘子及全部实际DEN均保留。

实际两个base证书分别为：

| 域 | 实际非零原标签 | ordinary base证书SHA256 |
|---|---|---|
| \(\phi_1\) | \(P_B,P_{B,1},N_2\) | f13c380a9d60e3dd8044de2487e632a8aa0a936e44aa5c558a9ee5f787a0245f |
| \(\phi_{42}\) | \(P_2,P_B,P_{B,1},N_2\) | 2f2c280246ec6a18eaea494fda882215ca53528dffd7c3f51137cc30221c596e |

这是固定全源运算返回的非零乘子分布，不是事后改成较少来源另算。

主要实际时间：

| 普通返回 | 秒 |
|---|---:|
| 完整QQ分解与全积 | 0.338013932 |
| 一次域全36扫描 | 0.404448641 |
| 一次域expanded base及actual DEN | 0.410747595 |
| 一次域原重数与累计积 | 0.411074924 |
| 四十二次域全36扫描 | 2.390247830 |
| 四十二次域expanded base及actual DEN | 2.489208803 |
| 四十二次域原重数与累计积 | 2.489898669 |
| 最终精确K0普通单位记录 | 2.491690900 |

原重数算法保一般有限恒等式
\[
1-(B_\nu\phi_\nu)^m
=(1-B_\nu\phi_\nu)\sum_{j=0}^{m-1}(B_\nu\phi_\nu)^j.
\tag{13}
\]
本次实际两个m均为1，全部原重数记录仍实际返回。没有先取平方自由部分，也没有遗失原商的其它幂零方向。

## 7. 全C43拼合与字面Kold最终目标

从两个(11)作普通拼合。定义
\[
A_i^{\rm acc}=L_i^1+B_1\phi_1 L_i^{42},
\qquad B^{\rm acc}=B_1B_{42}.
\]
则直接有
\[
\boxed{\sum_i A_i^{\rm acc}n_i+
B^{\rm acc}\phi_1\phi_{42}=1.}
\tag{14}
\]
这是源码累计DAG的实际规则。先成每域expanded base，再成原重数与全积，最终累计闭积为整个C43，未闭积 \(F_{\rm open}=1\)。

将(9)、(10)代入(14)，得到
\[
\boxed{
\sum_i\{K_{\rm old}A_i^{\rm acc}+B^{\rm acc}O_i\}n_i
=K_{\rm old}.}
\tag{15}
\]
每个最终标签再乘其actual DEN：
\[
\boxed{
\sum_i\{K_{\rm old}A_i^{\rm acc}+B^{\rm acc}O_i\}d_iR_i
=K_{\rm old}.}
\tag{16}
\]
最终实际非零标签为 \(P_2,P_B,P_{B,1},N_2\)，其余十一标签及其零乘子保留。

末字面目标正是原 \(K_{\rm old}\)，没有额外清分母因子。嵌入 \(\mathbb Q[c,D,V]\) 后目标profile次数 \((9,0,0)\)、4项，SHA256
**ec94eb747866f0e0713295e98cc3965c806b20c4e8de48b2564f68c77a0d2844**。
它与§4的单变量profile采用不同序列化，所以hash不同不表示目标多项式改变。

最终ordinary证书SHA256：
**8293c09e274552986d50fc6b0f009c16ca903c1d7e4c31e59e9f25ac16463486**。

完整有限普通DAG含 **59节点、31多项式叶、10规则**，SHA256：
**9c24f726a14305a53d89ee4bafba9ece9bb5327dda4f8fd1857032e2cb1da5c5**。
每个base已经展开真实回乘；全积规则只使用加、乘及有限幂恒等式。metadata保存全部规则、叶profile及原标签，完整源规定其准确有理系数构造。profile用于识别，不能代替(11)、(15)、(16)的实际回乘。

因 \(K_{\rm old}\) 在同一原支已付，式(16)给精确 \(p=K=0\) 图中的普通1。

## 8. 恢复全部原误差，有限提升回整个p0

令
\[
\mathcal J=I_{3+2}+(p).
\]
§4模型不是任意参数的物理实现。它只由原P0/E0/N0/P1/E1与K的已付头恢复；所有原物理关系仍被拉回。前稿逐变量有限差商给每一原来源与恢复值的误差，普通地属于这些来源及(p,K)。

把(16)的完整十五标签逐条回填，先用已付Kold逆，再保这些真实误差，得到
\[
\boxed{1=J_*+KT,\qquad J_*\in\mathcal J.}
\tag{17}
\]
这里T是普通身份的实际乘子；没有凭点集空性代替(17)。

既刊K平方身份的来源可再简列如下。由原P1/E1恢复，
\[
N_1=\frac{2A}{c}KU,\qquad
N_2=KW+U^2R_N,\qquad W=j-vh.
\]
真实四阶子式理想 \(I_4(G)=(1)\) 和完整P2给
\[
1=J_0+\alpha U+\beta W,\qquad J_0\in\mathcal J.
\]
因此
\[
K^2=K^2J_0+\alpha K(KU)
+\beta\{KN_2-(KU)UR_N\}\in\mathcal J.
\tag{18}
\]
此过程没有把U或W单独付款。

现在只用两项有限恒等式：
\[
\boxed{
1=J_*(1+KT)+K^2T^2\in\mathcal J.}
\tag{19}
\]
确实 \(J_*=1-KT\)，所以右端为
\((1-KT)(1+KT)+(KT)^2=1\)。
(19)正是保全部K平方厚度的普通提升，并非把精确K0图直接当作整个p0。

## 9. 原κ/η/u尺度与自由二次下降

原trace为
\[
\tau_{\rm old}=(a,0,\kappa;\ b,\eta),\qquad
a+b=1,\quad \kappa,\eta,u\text{ 均为已付原单位}.
\]
沿已刊规范化作完整自由扩张
\[
\mathscr R'=\mathscr R[u^{-1}][\rho]/(\rho^2-\kappa),
\]
保基 \(1,\rho\)，并以 \(\rho^{-1}=\rho/\kappa\) 表示逆。真实Gram运输是
\[
G=u^{-1}J^{\mathsf T}G_{\rm old}J,\qquad
J=\operatorname{diag}(1,\rho,\rho^2,1,\eta).
\]
特别
\[
p=\kappa p_{\rm old}/u.
\tag{20}
\]
所以规范化p与原曲率为同一零面且只差原单位，不会产生新分量。

P/N在Gram上三次齐次、mean二次齐次；A块第i jet的缩放分别为
\(\rho^i/u^3,\rho^i/u^2\)，B块分别为
\(\eta^i/u^3,\eta^i/u^2\)。全部都是同一原单位，十五来源和原子式身份均由真实运输而来。

将(19)代回原变量，用既刊普通单位身份替各逆，并将ρ多项式约为
\(R_0+\rho R_1\)。右端是原理想生成元的扩张组合，取自由基中1的系数，得到
\[
1\in I_{3+2}+(p_{\rm old})
\]
的原环普通身份。这里利用有限自由基而不是选一个平方根或一个分量，故保原全部幂零厚度。

## 10. 完成范围

本次新调用的两域、90项输入模数、72个二行扫描、两个expanded base、两个原重数、两个累计积以及末原十五分母回乘全部返回；不存在本次未返回的数学尾。

经(17)–(20)的纯有限合成，整个原3+2曲率零面已普通排除。因此后继可以在一般3+2原商中支付p，并继续该原图的完整P/N/mean与其它物理条件。

本篇不将任何域内中间头、\(D,V,c-1\) 或其它坐标变成全局单位；一般 \(p\ne0\) 的3+2与普通ISP仍需后继原来源。
