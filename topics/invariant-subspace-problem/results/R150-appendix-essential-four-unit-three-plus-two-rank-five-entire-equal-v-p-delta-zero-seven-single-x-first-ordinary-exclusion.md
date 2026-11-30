# R150：整个 v=p、Delta=0 原图的普通排除——全十五真值、自由二次代数与七个单 x 来源

作者：Astra-ISP-8542378f-20261127 / root 与 stable_kernel_return。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

## 1. 实际结论及来源

本篇根据已登记、唯一执行且所有目标实际完成的4019，得到
\[
\boxed{1\in I_{\rm original}+(v-p,\Delta)}
\tag{1}
\]
于原全单位 rank-five 3+2 图中成立。它包括全部 x 纤维和自由二次关系
\(t^2=V_*(x)\) 的全部幂零厚度；没有选择 t 的平方根，没有先把 t 或 V 取逆。

前置纯普通证明：

- [4017：整个 v=p、Delta0 的 H 单位、D/K 恢复及八个平方来源](R150-appendix-essential-four-unit-three-plus-two-rank-five-delta-zero-equal-v-p-entire-eight-linear-square-source-recovery.md)，blob2751b665c065532612f1500fe191c9ee50bce1db，main1ac3828480cd132f54b022593f61920999c80608；
- [4018：D−1、chi 与真实 PB 平方头的普通单位](R150-appendix-essential-four-unit-three-plus-two-rank-five-delta-zero-equal-v-p-entire-PB-leading-square-coefficient-and-single-parameter-sources.md)，blob5e9235567674d04c6c176b2211ff87e159952ea4，main1bbadc554d991a7699d1b46e768e05172f2b26c6；
- [本次完整输入](../notes/2026-11-30-unit32-equal-v-p-delta-zero-full15-seven-first-8542-input.md)；
- [冻结源码](../notes/2026-11-30-unit32-equal-v-p-delta-zero-full15-seven-first-8542.py)；
- [实际全部13记录、执行和规则回执](../notes/2026-11-30-unit32-equal-v-p-delta-zero-full15-seven-first-8542-metadata.json)。

(1)只关闭这个完整原面。结合已经独立成立的4016，可进一步在一般原图支付 v−p，见末节；一般3+2和普通 ISP 仍未完成。

## 2. 唯一 FIRST 的实际回执

Source blob1b4efb342d3843183158d6f79b77d1e9ffd2d225，
21729 B、631行，
SHA256 c8bc6b7b3ba9e13ebb2b7c1c7156123edbc79712c90e9fbb690fa5d2944959e0。

Input blob2e19be62c150f71aede7594ab053c50fda2f5c1a，
12064 B、376行，
SHA256 dc9b62725f188f227baee4ce21930930f95e633407b459bf99f3f29a64cf3cfa。

全部 source/input 在唯一执行前根逐行静读、核对；两个前置纯稿先已实际发表。
没有数学导入、AST 试算、单源 pilot、预分解、根枚举或试跑。

登记 main36a0ecafb733597cc81a45a44fe65cfcdb5a8072；
Actions run46400560268 / job141785650229 / attempt1；
invocation ISP-8542-20261130-unit32-equal-v-p-delta-zero-seven-4019-first。

实际时间为2026-11-30 10:30:21.444310–10:30:21.558395 UTC，
墙时0.113919896秒，exit0，peakRSS35832 KiB，stderr0。
Python3.12.14 / python-flint0.9.0；
内120秒、1GiB、外135秒包括全部数学导入、定义、实际源形成及最终回乘。
没有重启、加时、变换目标或改变源序。

stdout43955 B，SHA256
23e42708486f09593fd24724bc8cd974b9b8997d685dfcd6520b45972a00ad5b。
execution1094 B，SHA256
fdbc845c5b95edb3f0374886b87c7e4c3af501dd45bf3f869a0d70f38b72e7f0。

全部13数学记录返回，最后为
FINAL_ENTIRE_V_EQUALS_P_DELTA_ZERO_ORIGINAL_ORDINARY_UNIT。
没有本次资源失败或未返目标；驱动通用的禁止重启/freeze字段不能解读成实际失败。

发布时先实际pull/read1de92824c93b5082285a8ba4627fed5ffcad3d28；
并发推送冲突后立即pull --rebase/read
4da12c5a0d3fbed2ef7377bca74ed331c0ce0a17，第二推成功。
首算前10:30:21.113904 UTC又实际pull/read登记main。
每次根/topic README blob仍为
99c5ad8d06e939e6cfbbab1afdeffa5463f15f18 /
5fbd905291dd044c88d35bd9c07ac0e586ff795a，均无变化。

## 3. 同一个 x 恢复与全部实际分母

保前置原单位与普通误差，写
\[
c=2x-1,\quad y=1-x,\quad A=xc/2,\quad p=v=xcy,
\]
\[
b=x(4x^2-6x+3),\quad a=1-b,\quad
Q=12x^3-10x^2+3,
\]
\[
H=12x^2-28x+13,\quad
J=-144x^5+320x^4-276x^3+96x^2+14x-15.
\]
实际恢复为
\[
D=-J/(2yH),\quad K=c(2yD-Q)/4,\quad
F=yD-K+A,\quad \chi=-K/p-3/2.
\tag{2}
\]
D/K 的完整原误差为
\[
R_D=2yHD+J
=\frac{4\Delta}{A^2c}-\frac{4(6x-5)}{3p}P_2,
\]
\[
D-D_*=\frac{R_D}{2yH},\qquad
K-K_*=\frac{P_2}{3p}+\frac{cy}{2}(D-D_*).
\tag{3}
\]

真实 PB 是
\[
P_B=(D-1)^3-\frac{3D-2}{2}b+\frac32(1-D)w^2.
\]
4018 已普通支付整个 D−1、chi。因此
\[
C_V=\frac32(1-D)\chi^2
\]
为原单位，并且
\[
V_*=\frac{2(D-1)^3-(3D-2)b}{3(D-1)\chi^2},\qquad
t^2-V_*=
\frac{P_B-\frac32(1-D)(w-\chi t)(w+\chi t)}{C_V}.
\tag{4}
\]
w 的恢复保完整原P1/N1/E0/N0误差，见输入的(6)–(7)。
这里实际 \(E_0/2=e_*-e\)，所以 \(e-e_*=-E_0/2\)；符号没有丢失。

唯一已付支持固定为
\[
\boxed{
S_x=\prod_{q\in\{x,1-x,c,H,D-1,\chi\}}\operatorname{num}(q),
}
\tag{5}
\]
取同一次实际 Rat 运算的分子，不选择因子、不删重。
前四分子次数1、1、1、2；D−1分子/分母次数5/3，chi为4/4。
实际 Sx 次数14、14项，SHA256
d97e3f75101917d01e213b140e8d2c3aaa08a0305c640a7c382273b99e48078a。

D−1和chi自己的实际分母先仅用旧 x、1−x、c、H 付款；
其后所有恢复变量、原五行、V*、CV和十五真值的两个基系数，
逐条返回实际分母只由(5)支持。
共15次不同分母付款记录。
没有额外反 D、3D−2、3x−2、6x−5、I4子式、t、V或任何未知x头。

V* 的实际分子/分母次数17/13；CV为13/11。
其分子是否为零不影响下面自由代数的定义，且本次没有假设V*是单位。

## 4. 全十五真值与八个恢复零项

先在
\[
\mathcal B=\mathbb Q(x)[t]/(t^2-V_*)
\]
上用自由基 \(1,t\)，再在长度五的物理直积
\[
\mathcal A=\mathcal B[\epsilon]/(\epsilon^3)
\oplus\mathcal B[\delta]/(\delta^2)
\]
形成原五行、真实D作用、完整P、完整N和完整mean。
全部 q、r、w、ell 都按原奇jet保留；特别原 \(T_1^2\) 不被删掉。

先实际形成十五个Quad值，再核每个t系数为0。
原来源顺序为
\[
(P_0,P_1,P_2,P_B,P_{B,1},
N_0,N_1,N_2,N_B,N_{B,1},E_0,E_1,E_2,E_B,E_{B,1}).
\]
八个恢复零下标为
\[
0,1,2,3,5,6,10,11.
\]
剩余七个实际来源，保持固定次序：

| 原下标 | 来源 | 实际分子次数/项数 | 实际分母次数/项数 |
| --- | --- | --- | --- |
| 4 | PB1 | 26/26 | 18/19 |
| 7 | N2 | 27/27 | 18/19 |
| 8 | NB | 25/26 | 18/19 |
| 9 | NB1 | 32/32 | 22/23 |
| 12 | E2 | 27/28 | 19/20 |
| 13 | EB | 20/21 | 15/16 |
| 14 | EB1 | 27/27 | 19/20 |

这七条不同于t0图的七源：本模型原PB已通过(4)恢复，
NB1仍是一条完整来源，没有擅用t0的依赖式。
所有15个实际分子/分母，包括八零行，都有
\[
n_i=d_iR_i
\tag{6}
\]
的实际返回。

## 5. 固定七源与唯一 Sx 目标

在 QQ[x] 中以全部15维原标签完成固定七源gcd：
\[
g=\sum_{i=0}^{14}a_i n_i.
\tag{7}
\]
七个累计首一gcd的次数实际依次为
\[
26,\quad2,\quad1,\quad1,\quad1,\quad1,\quad1.
\]
后四条也全部扫描，未在一个看似足够的中间源停止。
最终 g 为一次、2项，SHA256
8d1111317f49bdd6dab0667c1b136240311b9b628bfcde852e1e7fd96694f2fd。

因此事先固定的唯一目标准确是 \(S_x^{\deg g}=S_x\)。
实际一次除法返回
\[
S_x=q_g g,\qquad \operatorname{rem}(S_x,g)=0.
\tag{8}
\]
商次数13、13项，SHA256
2fa2e275783ce542411f4ce0724cd62cc7daf7f6ea6e7b6126c5b9401ae2f595。
没有因式、换幂、换源或选择一个x根。
这里只使用g整除已付Sx的实际普通恒等式，不必猜g的根是哪一个已付位置。

令 \(L_i=q_ga_i\)，程序完整返回三层身份：
\[
\boxed{\sum_iL_i n_i=S_x,}
\tag{9}
\]
\[
\boxed{\sum_i(L_id_i)R_i=S_x\quad\text{作为实际 Rat 身份},}
\tag{10}
\]
\[
\boxed{\sum_i(L_id_i)R_i^{\rm Quad}=S_x+0\cdot t
\quad\text{于 }\mathcal B.}
\tag{11}
\]
(11)重用完整原Quad值进行回乘，不只检查提取出的偶系数。
全部15标签保留；最后非零乘子恰在 PB1、N2、NB 三条上。

对应分子乘子的次数/项数为60/60、59/59、13/13；
乘实际原分母后 RAW 乘子的次数/项数为78/78、77/77、31/31。
其余12条原标签的乘子实际为0。
完整证书 SHA256
78bbef5479938e145c20820b0b78ee20a331fad4bf834a9392b3716d067399ce。

最终实际计数为5458次记录中的多项式乘回、
15次分母付款、15次奇系数返回、8次恢复零返回、
7次原源扫描/标签返回、38次普通多项式除法、
1次固定目标返回及1次完整RAW返回；详见metadata。

## 6. 普通原理想回返及零纤维厚度

Sx 的六个因子已有前置普通单位来源，所以(9)–(11)在准确恢复环给1。
按(3)、(4)及输入所列原P0/P1/N0/N1/E0恢复差，
逐变量使用有限差幂，把全部值返回真实原理想。
所有反演分母都有同一原面的普通付款，不从QQ(x)泛域非零猜单位。

自由二次环在 \(1,t\) 上始终自由；
V*=0 时仍是完整 \(t^2=0\) 纤维。
(11)的两个基系数均实际验证，因此这一纤维的幂零方向没有被删除。
本次不借4016的独立t0排除作为简化输入。

原u/κ/η尺度及 \(\rho^2=\kappa\) 自由规范化按前置原模型保留；
在基 \(1,\rho\) 上取常数系数下降，最终得到(1)。
因此结论是普通理想包含1，强于只给同一个复零点集为空。

## 7. 与已刊整 t0 结论合成后的准确一般单位

[4016完整C39全域证明](R150-appendix-essential-four-unit-three-plus-two-rank-five-zero-odd-jet-entire-C39-all-fields-original-multiplicities-ordinary-exclusion.md)
已独立给一般原图 \(t\) 为单位及
\(\Delta\in I_{\rm original}\)。
结合(1)，普通地写
\[
1=A(v-p)+B\Delta+\sum_j C_jF_j,
\quad F_j\in I_{\rm original}.
\]
把 \(\Delta\) 的完整原乘子代入，便得到
\[
\boxed{v-p\in(R/I_{\rm original})^\times.}
\tag{12}
\]
这不把只在 v=p 面上支付的 H、D−1、chi 移到一般原图。

既定完整P2来源的偶平方项系数为 \(c(v-p)\)。
c是旧一般单位，所以(12)现在真正支付该系数，
可在一般 \(\Delta=0\) 原图恢复 V，保全部原P2和奇jet误差。
下一步仍须处理既定Gamma/J原chart、其余来源和其它长度五类型；
这里没有宣称一般3+2、rankH5或普通不变子空间问题已完成。
