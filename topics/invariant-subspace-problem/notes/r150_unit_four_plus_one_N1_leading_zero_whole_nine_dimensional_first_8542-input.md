# R150 FIRST：全单位4+1的N1线性头零面，完整9维与15×9原列

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。  
交付状态：**数学调用0次**。源码只静态成文；没有import、AST、pilot、样本、符号预执行或旧执行入口调用。

## 0. 固定新目标与预算

固定源码：
[r150_unit_four_plus_one_N1_leading_zero_whole_nine_dimensional_first_8542.py](r150_unit_four_plus_one_N1_leading_zero_whole_nine_dimensional_first_8542.py)。

源码blob **cb5ba0bee679edbb4f2da0d00bd3f416d7741b97**，22137B，689行，SHA256
**6d1acc7cabbb8a6e78308f286922692396eca925da1331afa871396773ffd25b**。

这是原外均值essential-four、rank H=5、准确支撑4A+B且A≠B、同一L在全支撑为单位的新完整闭面：
$$
\mathcal H=A^2/x+(5-g)z=0.
$$
不混三邻K4的h=4nβ−c，也不混rank H=4的单位四重点加孤立零点。

本次固定唯一数学目标为
$$
\boxed{1\text{ 属于完整九维代数中十五条真原来源生成的理想。}}
$$
只要成功，必须真实返回全部原十五分子、实际分母以及qX/qW余商，最后由已付单位清回ordinary1。失败或目标不可解，准确保留这一个未决闭面；不提高幂、不添加列、不换源或换顺序。

资源固定 **120秒、1GiB、外135秒**，含全部import、原物理定义、十五来源、首一呈示、135原列、完整扫描、实际普通回代和输出。time import后立即记时并固定绝对deadline；后续不重置。只用标准库与python-flint，无外部数学数据或旧源码导入。

## 1. 已成原来源与准确可使用的单位

直接依赖：

- [原4+1配对与完整mean/P/N](../results/R150-appendix-essential-four-unit-four-plus-one-rank-five-base-pairing-mean-and-half-root-units.md)，blob 7fe86788180ad10ff36db5a6dafe1a14afdb38f5；
- [整个q0原排除](../results/R150-appendix-essential-four-unit-four-plus-one-rank-five-entire-q-zero-original-exclusion.md)，blob de6433c3a5e2dbc1493b7f6732651cb6115018dc；
- [整个p0原排除](../results/R150-appendix-essential-four-unit-four-plus-one-rank-five-entire-p-zero-original-exclusion.md)，blob d54a2463d86f0d5f70fb55c408776b718b6c73cd；
- [同七原式完整三参数恢复](../results/R150-appendix-essential-four-unit-four-plus-one-rank-five-seven-original-sources-complete-three-parameter-recovery.md)，根方排版修订blob a4ed3a7b76cb0accfdb234ecbd1170a56ec3a20c；
- [真N1线性来源与完整EB首一三次](../results/R150-appendix-essential-four-unit-four-plus-one-rank-five-original-first-N-linear-source-and-single-mean-monic-cubic.md)，blob a827258be15b32503976392cc31c7ace6494970d；
- [本闭面的完整九维原呈示与十五来源](../results/R150-appendix-essential-four-unit-four-plus-one-rank-five-N1-leading-zero-whole-nine-dimensional-original-model.md)，blob 317b6542f9e416f1a94c50f06bdd8cff3832e07b，11195B，SHA256 8e423647423776929756938de6d8ecbb9d80787a6646411bebb2db778c18dc1d。

同七个原式为P0,P1,N0,E0,P2,E1,P3。其三角恢复的完整误差、真实单位分母及原乘子已在相应论文中给出，不取radical，不只在点上代入。

允许的旧原单位为κ,u,p,q,x,3x−1,2x−1,x−1以及由它们得到的A、z。保a=1−b、w及全部新线性头，不能直接反mathcalH。

定义
$$
b=\frac{2x^3}{3x-1},\quad a=1-b,\quad Q=x-b,\quad
A=\frac{x^2(2x-1)}{3x-1},\quad H=x/A,\quad g=xH.
$$
本闭面才可用
$$
1=\frac{x}{A^2}\mathcal H-\frac{xz}{A^2}(5-g)
$$
付款5−g，因而7x−4在此面为单位。
$$
z=z_*(x)=-\frac{x^3(2x-1)^3}{(3x-1)^2(7x-4)},\qquad
z-z_*=\frac{\mathcal H}{5-g}.
\tag{1}
$$
这是真普通有理恢复，不删mathcalH零面或其它纤维。

所有程序中实际分母只允许非零有理数及五个线性因子
$$
\boxed{x,\quad x-1,\quad2x-1,\quad3x-1,\quad7x-4.}
\tag{2}
$$
每个实际分母通过与(2)乘积逐次gcd、实际整除及乘回付清。没有仅凭名称或某次采样接受分母。

## 2. 无取根的原尺度与完整五行

令λ=κp/u，作同一原参数变换ε=λe与
$$
\Gamma^\sharp(\xi)=\Gamma(\lambda\xi)/u.
$$
trace精确成为
$$
\tau(f_A,f_B)=a f_0+z^{-1}f_3+b f_B.
\tag{3}
$$
这是可逆单位运输，不把p选择为z的一个立方根。

在完整有理环QQ(x,w)中定义
$$
R_c=2H^2-\frac1{2A},\quad
D=\frac x2-\frac H2w+z\frac H A(2g-\tfrac32),
$$
$$
\Phi=Q+xD+w-zR_c,\quad
L=xw-2Hz,\quad
C=a+(H-1)Q+2Hw-\frac{4H}{A}(g-1)z,
$$
$$
U=\frac{1-C}{x}
-\frac{2b(1+x-D)w+(4\Phi-4x-2b)L}{4xz}.
\tag{4}
$$
完整U也等于
$$
-\frac{w^2}{2z}
+\left(\frac{A}{2z}+\frac{1-g}{A}\right)w
+5-H-3g+\frac{4g^2-3g-3}{A^2}z.
$$
源码在全部十五原值形成后核这一同源身份；不是另一个数学目标。

再定义
$$
\mathcal R=Qw/z-2H,\quad M=xU+C,\quad T=M-a-bU,
$$
$$
V=2[Q(b+D)+w-zR_c],\quad J=2\Phi-ax-bD,
$$
$$
\begin{aligned}
\mathcal K={}&
\frac3z\{A(J-Q)+b(\tfrac12-x)(D-a-Q)
 +(2xL-bw)(M-1)\\
&\qquad+b[(1-x)w-L](U-1)-xQ^2-QL\}\\
&+\frac{L^3-\tfrac32bLw^2+\tfrac12bw^3}{z^2}
-3x\mathcal R+6M-10,\qquad
\mathcal S=-\mathcal K/(6x).
\end{aligned}
\tag{5}
$$
M−1和J−Q是真P3恢复式中的两个量，不能误改成M和J；常数为−10。

全部真实五行是
$$
\begin{aligned}
T_0&=(ze^2+zQe^3,1),\\
T_1&=(-2ze-zQe^2+z^2\mathcal R e^3,w),\\
T_2&=(z-zQe+z^2\mathcal S e^2+z^2T e^3,zU),\\
T_3&=(zQ+z^2\mathcal R e+z^2T e^2+z^2V e^3,z(D-a)),\\
T_B&=(1+we+zUe^2+z(D-a)e^3,0).
\end{aligned}
\tag{6}
$$
有限代数始终是e4=0的整个四重块与一个单点，不选择其中的某个向量或假自由Gram。

## 3. 全十五原值必须先形成

原算子由同五行完整给出：
$$
\mathsf DZ=
a z_0T_0+z^{-1}(z_0T_3+z_1T_2+z_2T_1+z_3T_0)+b z_BT_B.
$$
令d=𝒟1，并用完整
$$
e_0=aT_0^2+2z^{-1}T_0T_3+2z^{-1}T_1T_2+bT_B^2,
$$
$$
E=e_0-2\mathsf Dd-2d^2+4\Phi d.
\tag{7}
$$
所得d须真实等于(x,L,zM,zJ;D)，trace为2Φ。

P、N使用原完整有限乘法：
$$
P(Z)=\frac12\tau Z^3-\frac32(\tau Z)(\tau Z^2)+(\tau Z)^3,
$$
$$
N(Z)=\frac12\tau((d-\Phi)Z^2)
-(\tau Z)\tau(dZ)+\Phi(\tau Z)^2+\frac14\tau(Z\mathsf DZ).
\tag{8}
$$
取Γ3=T0+ξT1+ξ2T2+ξ3T3，形成P、N的0至3次全部系数。原Γ的O(ξ4)对这些系数无影响；N1并不是N(T1)，N2也不是仅N(T1)。

固定十五原来源顺序：
$$
\begin{array}{c|l}
0&P_0\\
1&P_1\\
2&N_0\\
3&E_0\\
4&P_2\\
5&E_1\\
6&P_3\\
7&N_1\\
8&E_B\\
9&E_2\\
10&E_3\\
11&N_2\\
12&N_3\\
13&P(T_B)\\
14&N(T_B)
\end{array}
\tag{9}
$$
它们全部形成、实际分子/分母全部保存后，才进入首一呈示和列运算。前七项按已完成恢复确为0，仍保零原标签；不在生成前跳过。

原尺度准确为
$$
P_j^\sharp=\lambda^jP_j/u^3,\quad
N_j^\sharp=\lambda^jN_j/u^3,\quad
E_j^\sharp=\lambda^jE_j/u^2,
$$
单点P/N各为u−3，EB为u−2。该原尺度及七原式的所有差商在引用纯稿中完整支付。程序返回的是此固定必要子系统；没有冒充已经施加原全部高阶P/N、真实位置及rank条件。

## 4. 两条真正首一来源与完整余式

固定
$$
q_X=\frac{49x^3-42x^2+28x-10}{49}.
$$
原N1的完整身份给
$$
\boxed{
q_X=A_X N_1,\qquad
A_X=-\frac{(5-g)(3x-1)(2x-1)}{49zx}.}
\tag{10}
$$
这是已经代入z*后的真实有理普通式；未代入时的mathcalH误差按(1)保留。

另一条固定为
$$
\boxed{q_W=A_W E_B,\qquad A_W=\frac{z}{2x-1}.}
\tag{11}
$$
全部EB先由(7)产生，再(11)形成qW，严格检查其w次为3且头等于1。程序不以外部三次替换EB，不只抽取其最高项。

qX也是首一三次。完整代数为
$$
\mathcal B=(\mathbb Q[x]/q_X)[w]/q_W,\quad\dim_{\mathbb Q}\mathcal B=9.
$$
固定QQ基为
$$
1,x,x^2,w,xw,x^2w,w^2,xw^2,x^2w^2.
\tag{12}
$$
不用qW的平方自由部分，不选择w根或复嵌入。

qX的不可约性已有纯手mod11证明，本程序不需要一次新的分解。事实上它只对(2)所生成的实际系数分母做完整x多项式Euclid，与qX回乘1；从不反任意未付款x多项式。由
$$
J_3(0)=-10,\ J_3(1)=25,\ J_3(1/2)=-3/8,\
J_3(1/3)=-95/27,\ J_3(4/7)=10/7
$$
可直接给每个允许线性因子的普通单位来源。

## 5. 固定135列的实际普通基转换

对每个原Rℓ和每个(12)基单项m，列顺序固定为原索引ℓ外层，基索引内层，共135列。

首先在QQ(x)[w]只按首一qW长除：
$$
mR_\ell=r(w)+B_Wq_W,\qquad \deg_w r<3.
$$
保全部实际系数，不在这一步反w多项式。

设r的某个w系数为n(x)/d(x)。实际Euclid给
$$
d\,v+q_X t=1.
$$
固定c=rem_qX(nv)，再实际整除、乘回
$$
n-dc=q_X b.
$$
于是该系数的完整普通关系是
$$
\frac nd=c+\frac b d q_X.
$$
三项相加给每列精确返回
$$
\boxed{
mR_\ell=\mathrm{NF}_{\ell,m}+B_{X,\ell,m}q_X+B_{W,\ell,m}q_W.}
\tag{13}
$$
每条(13)都在原QQ(x)[w]实际乘回，而不是只验证九维坐标。所有B的实际分母仍通过(2)核算。

**全135条(13)完成后**，才开始固定QQ线性扫描。源码输出所有列profiles的散列、计数及完整余商返回事实，不输出大系数。

## 6. 唯一固定目标1和全部列扫描

九行向量以(12)顺序排列。按0至134全部扫描列；每次用已有主元的最小行消去，新的非零行取首个，所有主元只是非零QQ常数。

每个枢轴组合都实际回原九维列，零列关系也回乘。即使早已满rank，也不提前丢掉剩余原列。

固定目标为(1,0,…,0)。若余量非零，只输出本完整目标尚未解决，不改支持幂、来源、顺序、参数图或算法，不宣存在原解。

若解出固定有理常数cℓ,m，使
$$
\sum c_{\ell,m}\mathrm{NF}_{\ell,m}=1,
$$
(13)直接给
$$
1=\sum_\ell T_\ell R_\ell-B_Xq_X-B_Wq_W.
$$
使用(10)–(11)把标签只作
$$
T_7\leftarrow T_7-B_XA_X,\qquad
T_8\leftarrow T_8-B_WA_W,
$$
即得到并实际乘回
$$
\boxed{\sum_{\ell=0}^{14}T_\ell R_\ell=1.}
\tag{14}
$$
这里十五标签全部保留，包括真零乘子。未将qX或qW作为额外不明来源。

## 7. 原实际分母、清算和ordinary终端

设Rℓ=nℓ/dℓ为形成阶段保存的实际约分值。对每个(14)乘子，约分Tℓ/dℓ，取这些实际分母的固定lcm为Dclear。

逐个实际整除得到
$$
M_\ell=D_{\rm clear}\,\frac{T_\ell}{d_\ell}\in\mathbb Q[x,w],
$$
并完整普通乘回
$$
\boxed{\sum_{\ell=0}^{14}M_\ell n_\ell=D_{\rm clear}.}
\tag{15}
$$
Dclear必须只由(2)已付因子及非零有理数组成，每次gcd剥除均有实际商与乘回。它不是新猜测支持，不把求解后出现的任意头当成原单位。

程序保实际Dclear，不把它再膨胀为某个不必要的支持幂。原目标一直为1，Dclear仅是(14)实际分母的普通清算。

(15)回原来源的最后有限运输为：

1. 实际Dclear的全部因子由旧原单位及本闭面(1)支付；
2. 所有Rℓ在七源恢复前的误差按固定逐变量差商回P0/P1/N0/E0/P2/E1/P3；
3. z−z*按(1)回mathcalH；
4. (14)的QX、QW已回真N1、EB；
5. (14)的单位缩放按原κ,u,p及λ的准确整数幂清回。

因此，只有最后完整(15)成功才可报告
$$
1\in(I_{\rm original},\mathcal H).
$$
这只关闭N1线性头零面，并不关闭整个一般4+1；成功后mathcalH才可在一般原图付款。

## 8. 输出与执行边界

源码仅输出有界profiles：全部十五来源、qX/qW、135列余商散列、完整列扫描rank、实际非零解列、最后十五乘子profiles和Dclear。没有完整系数输出或数学文件。

必须分别保：
原十五先成 → 整首一呈示 → 135普通列全返 → 固定目标解 → 十五原有理回乘 → 实际分母清算ordinary。

若预算或实现错误中止，按实际最后阶段记账。仅九维求解成功而(15)未返，不得称原闭面已空。没有备用目标、采样、方根、分拆后挑域、加时或资源尾重跑。

本程序不调用三邻K4、C22、C27、C51、C65、h0或其它旧执行入口；复用的有理数/有限乘法/普通长除只是自含通用代码。交付时数学执行0次，由root完成首次登记后统一执行。
