# R150：全单位3+2曲率零面的原平方厚度与九个线性二次坐标来源

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

**纯证明；零数学执行、零导入、零试算。** 本篇在一般3+2的原商中接用已证明的A、c单位，处理仍未闭的p0面。完成一个原平方厚度
$$
\boxed{K^2\in I_{3+2}+(p)}
\tag{1}
$$
及其准确K0商上的三个参数 \(c,D,V\) 模型；九个剩余真原来源对V均至多一次。这里 \(K=(1-x)D-F+A\)，\(V=U^2\)。没有把K删为零，没有排空整个p0，也没有反演c−1、V或任一行头。

## 1. 已付原范围和坐标

依赖：

- [原3+2模型及整个基点配对零面](R150-appendix-essential-four-unit-three-plus-two-rank-five-original-model-and-base-pairing-zero-exclusion.md)；
- [七参数原恢复与三条奇jet线性式](R150-appendix-essential-four-unit-three-plus-two-rank-five-seven-parameter-original-recovery-and-three-odd-jet-linear-identities.md)，原blob **1b39e715cf43c8362f58e21fa7edca657a7eebb4**；
- [中央半值整面与六参数恢复](R150-appendix-essential-four-unit-three-plus-two-rank-five-entire-central-half-original-exclusion-and-six-parameter-recovery.md)，blob **95c57dfbec1741d044c4a01cc213818b683af1a7**；
- [整个方差零面原N二jet排除](R150-appendix-essential-four-unit-three-plus-two-rank-five-entire-variance-zero-original-N-second-ordinary-exclusion.md)，blob **ae96cd6ae86d785cf2603599864b64b96b5b4d1e**。

同一完整自由扩张 \(\rho^2=\kappa\) 中的规范化是
$$
\tau=(a,0,1;\ b,1),\quad a+b=1,\qquad
G=\begin{pmatrix}
0&0&p&1&v\\
0&-2p&q&w&r\\
p&q&s&h&j\\
1&w&h&0&0\\
v&r&j&0&k
\end{pmatrix}.
\tag{2}
$$
记
$$
x=p+b+v,\quad A=x^2-b/2-v,\quad c=2x-1,
$$
$$
d=(x,\ell,M;\ D,e),\quad F=\tfrac12\tau d,\quad
U=\ell-xw,\quad S=r-vw.
\tag{3}
$$
A和c现在是整个同一原图中的普通单位。原u、κ、η的单位及自由扩张下降均沿前稿；其它条件头不因此全局可逆。

令 \(J=I_{3+2}+(p)\)。以下所有源均为完整原P/N/mean的真实jet，P2/N2含原T2及N(T1)，没有改成自由形式。

## 2. p0的无丢纤维trace恢复

由原P0多项式恢复，
$$
p=xc^2-2(3x-2)A.
$$
在p0商中，
$$
x(c^2-6A)=-4A.
\tag{4}
$$
A、c已付，所以(4)首先付款x；随后
\(2(3x-2)A=xc^2\)
付款3x−2。二者均有实际普通逆，不是用点集非零作替代。

记
$$
g=3c-1.
$$
准确恢复为
$$
\boxed{
x=\frac{c+1}{2},\quad
A=\frac{c^2(c+1)}{2g},\quad
a=\frac{(c-1)^3}{2g},}
$$
$$
\boxed{
b=1-a,\qquad
v=\frac{c(c^2-1)}{2g},\qquad p=0.}
\tag{5}
$$
所以本面已付的纯c支持可固定为
$$
S_0=c(c+1)(3c-1).
\tag{6}
$$
c−1、a、b、v仍保零面，没有用作分母。

前稿E0/N0恢复在此为
$$
e=2xF-xD-A,\qquad
k=-4A(F-D)+2ce,
$$
$$
h=D-a,\quad j=e-av-k,\quad
M=2F-ax-bD-e,\quad s=M-bh-j.
\tag{7}
$$
这些偶坐标只依c、D、F，与后面的U无关。

## 3. 全部奇坐标只含同一个U，保原P1/E1误差

p0商的第一奇jet式及c单位给
$$
S=\frac{2A}{c}U\quad\pmod{P_1}.
$$
第二条mean奇式因A单位给
$$
w=\chi_F U,\qquad
\chi_F=\frac{-3x+2F}{A}+\frac{2(1+x-D)}c
\quad\pmod{(P_1,E_1)}.
\tag{8}
$$
未取商误差分别为
$$
S-\frac{2A}{c}U=-\frac{2P_1}{3c},\qquad
w-\chi_FU=-\frac{E_1}{2A}
+\frac{1+x-D}{A}\left(S-\frac{2A}{c}U\right),
\tag{9}
$$
其中前稿已恢复P0/E0/N0的误差仍按其有限差商保留。

于是
$$
q=U-S,\quad r=vw+S,\quad \ell=xw+U
\tag{10}
$$
全部是同U的真实倍数，没有选择某个非零奇头。令
$$
K=(1-x)D-F+A,\qquad W=j-vh.
\tag{11}
$$
原N1准确给
$$
\boxed{N_1=\frac{2A}{c}KU
\quad\pmod{(P_0,E_0,N_0,P_1,E_1,p)}.}
\tag{12}
$$

## 4. U0上的两个真实二jet式及全U普通误差

先只把(8)–(10)中的U精确置零，则
$$
q=r=w=\ell=0.
$$
原P2的完整二阶系数为
$$
\frac{P_2}{3}=A(M-h)-\frac c2j.
$$
用 \(M=s+xh+W,\ j=W+vh\) 及由(4)得到的
$$
A(x-1)-cv/2=0,
$$
准确化成
$$
\boxed{P_2=3As+3(A-c/2)W\quad\pmod U.}
\tag{13}
$$

同一U0商中T1=0，所以原
\(N_2=B_N(T_0,T_2)+N(T_1)\)
的第二项是零，而不是被省略。直接按原乘法，
$$
T_0=(0,1+v\delta),\quad T_2=(s\epsilon^2,h+j\delta).
$$
所需真实trace为
$$
\begin{aligned}
\tau[(d-F)T_0T_2]&=(D-F)(xh+j)+eh,\\
\tau(dT_2)&=xM+(D-x)(bh+j)+eh,\\
\tau(dT_0)&=xD+e,\\
\tau(T_0\mathsf DT_2)&=(b+2v)s+hk.
\end{aligned}
\tag{14}
$$
代原polar并用(7)，M系数精确消去；剩余是
$$
\boxed{N_2=K(j-vh)=KW\quad\pmod U.}
\tag{15}
$$
例如合并后的 \((bh+j)\) 系数为K，另一个h系数为−xK；这给(15)的符号。

(7)的偶条目不含U，(8)–(10)的奇条目均为U倍数。把ε同时换成−ε，实际Gram只使q、w、r反号，而P2/N2作为真实第二jet系数不变。每个原P/N关于Gram总次至多三，故恢复后的P2/N2对U为次数至多二的偶多项式。因此存在由原有限乘法唯一给出的有理多项式 \(R_P,R_N\)，使
$$
\boxed{
P_2=3As+3(A-c/2)W+U^2R_P,}
$$
$$
\boxed{N_2=KW+U^2R_N.}
\tag{16}
$$
这里 \(R_P,R_N\) 是明确原式的U²系数，分母只用(6)及非零有理常数。不需要求它们的零点或反演它们。

## 5. 真实四阶子式给(U,W)覆盖，再付K平方

原真实六列Gram的单位行列式已普通支付
$$
I_4(G)=(1).
\tag{17}
$$
在p0及(8)–(10)下，A1整行/列的所有非零项均含U。所以所有包含该行或列的四阶子式都属于(U)。唯一同时删掉该行、该列的四阶子式是
$$
\boxed{\Delta_4=(j-vh)^2-sk=W^2-sk.}
\tag{18}
$$
由(16)第一式及A单位，
$$
s=(c/(2A)-1)W+\frac{P_2}{3A}-\frac{U^2R_P}{3A}.
$$
因此
$$
\Delta_4
=W\{W-(c/(2A)-1)k\}
-\frac{kP_2}{3A}+\frac{kU^2R_P}{3A}.
\tag{19}
$$
把(19)与(17)的实际子式普通组合代回，得到
$$
\boxed{1=J_0+\alpha U+\beta W,\qquad J_0\in J.}
\tag{20}
$$
没有把某一个四阶子式、U或W单独付为单位。

(12)已付 \(KU\in J\)，而(16)第二式给
$$
K^2W=K N_2-(KU)U R_N\in J.
$$
乘(20)以K²，完整普通返回
$$
\boxed{
K^2=K^2J_0+\alpha K(KU)
+\beta\{K N_2-(KU)UR_N\}\in J.}
\tag{21}
$$
这就是(1)的来源，保留真正二次厚度。

## 6. 准确K0商的三个参数与完整十五原式

现在只研究精确商 \(J+(K)\)，并保留(21)供最终回原使用。它给
$$
F=(1-x)D+A.
\tag{22}
$$
定义
$$
\chi(c,D)=
\frac{2(-4c^2+3c-1)D+3(c-1)^2(c+1)}
{c^2(c+1)}.
$$
则(5)、(7)和(8)完整成为
$$
\begin{gathered}
p=0,\quad x=(c+1)/2,\quad
A=\frac{c^2(c+1)}{2g},\quad
a=\frac{(c-1)^3}{2g},\quad b=1-a,\quad
v=\frac{c(c^2-1)}{2g},\\
h=D-a,\quad F=(1-x)D+A,\quad
e=c(A-xD),\\
k=2(c^2-2A)(A-xD),\quad
j=e-av-k,\quad
M=2F-ax-bD-e,\quad s=M-bh-j,\\
w=\chi U,\qquad
q=-\frac{(c-1)^2}{g}U,\qquad
r=vw+\frac{2A}{c}U,\qquad
\ell=xw+U.
\end{gathered}
\tag{23}
$$
这里保留所有c−1、D和U的零纤维，唯一分母支持是(6)。

用(23)填入同一真实五行、\(\mathsf D\)、P、N、E，即得到完整十五个原值，次序固定为
$$
(P_0,P_1,P_2,P_B,P_{B,1};
N_0,N_1,N_2,N_B,N_{B,1};
E_0,E_1,E_2,E_B,E_{B,1}).
\tag{24}
$$
P0、P1、N0、N1、E0、E1由刚给的实际恢复为零。其余九个，按固定顺序为
$$
\boxed{
P_2,\ P_B,\ P_{B,1},\
N_2,\ N_B,\ N_{B,1},\
E_2,\ E_B,\ E_{B,1}.}
\tag{25}
$$
这九式都是ε反号不变的真实来源。它们关于Gram总次至多三，(23)的奇条目对U一次、偶条目不含U。因此每一式严格且唯一地写成
$$
R_i(c,D,U)=A_i(c,D)+B_i(c,D)U^2,\qquad i=1,\ldots,9.
\tag{26}
$$
各 \(A_i,B_i\) 的定义就是完整原有限乘法的常数项和U²系数；不截断高次余式，也不把某行的B_i假设非零。

## 7. 完整二次扩张、普通投影和后继边界

令V为一个新坐标，使用整个首一扩张
$$
\mathscr S[U]/(U^2-V),\qquad
\mathscr S=\mathbb Q[c,D,V,S_0^{-1}].
\tag{27}
$$
它以 \(1,U\) 为自由模基，保留V0及所有重数，没有选择U的一个根。九个原来源就是
$$
A_i+B_iV.
\tag{28}
$$
每一对都有无需任何行头逆的普通组合
$$
\boxed{
B_i(A_j+B_jV)-B_j(A_i+B_iV)
=B_iA_j-B_jA_i.}
\tag{29}
$$
所以全部九行的三十六个二阶消去式都来自原标签。它们可以作为真正新固定有限输入；没有预言其必返单位或某个必要覆盖。

若以后在这个准确K0图得到普通1，则先回填(5)–(10)、(22)的实际误差，得到
$$
1=J_1+KT,\qquad J_1\in J.
$$
T是这条普通身份的实际乘子。准确提升是
$$
\boxed{1=J_1(1+KT)+K^2T^2.}
\tag{30}
$$
结合(21)才关闭整个p0。当前尚无这样的K0普通1，不能提前用(30)宣称p0空。

若后继只返回纯c必要式C(c)，同样只得到相应有限幂的原必要覆盖；不能把泛域付款或某一行的非零头迁到全部c纤维。所有未知因子和原重数须保留。

本篇完成原K平方厚度和整个三参数九线性来源，未执行任何源程序。原自由ρ扩张仍按两基系数下降；没有移入4+1或其它支的单位。p0、一般3+2与普通ISP均继续开放。
