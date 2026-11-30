# R150：全单位4+1的N1线性头零面，完整九维原呈示与十五来源

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

**新增范围。** 在准确rank H=5、原外均值essential-four、同一L在全部支撑为单位、支撑4A+B且A≠B的原图上，本篇把已刊N1线性头的整个零面恢复为一条完整QQ三次与一条首一w三次组成的秩9代数。给出无取根的真实参数运输、全部十五条保留的原来源以及普通双向恢复。

这不是空性定理。没有求字段、选择根、删去w的重复根或倒线性头；没有数学程序执行。后继若取得普通1，仍须完整返回这里的原十五标签及线性头零面的标签。

## 1. 准确依赖与同一参数

依赖：

- [原4+1的完整配对、mean和P/N](R150-appendix-essential-four-unit-four-plus-one-rank-five-base-pairing-mean-and-half-root-units.md)，blob 7fe86788180ad10ff36db5a6dafe1a14afdb38f5；
- [整个q0原排除](R150-appendix-essential-four-unit-four-plus-one-rank-five-entire-q-zero-original-exclusion.md)，blob de6433c3a5e2dbc1493b7f6732651cb6115018dc；
- [整个p0原排除](R150-appendix-essential-four-unit-four-plus-one-rank-five-entire-p-zero-original-exclusion.md)，blob d54a2463d86f0d5f70fb55c408776b718b6c73cd；
- [同七条原式的三参数恢复](R150-appendix-essential-four-unit-four-plus-one-rank-five-seven-original-sources-complete-three-parameter-recovery.md)，根方排版修订blob a4ed3a7b76cb0accfdb234ecbd1170a56ec3a20c，数学与6efda027相同；
- [真N1线性来源与完整EB首一三次](R150-appendix-essential-four-unit-four-plus-one-rank-five-original-first-N-linear-source-and-single-mean-monic-cubic.md)，blob a827258be15b32503976392cc31c7ace6494970d。

沿用原符号u=u0，κ为四重块trace的最高系数，p、q为实际Gram条目。此前原单位为κ,u,p,q,x,3x−1,2x−1,x−1；不反a=1−b或w。

在七原式P0,P1,N0,E0,P2,E1,P3的准确商中，置
$$
b=\frac{2x^3}{3x-1},\quad a=1-b,\quad Q=x-b,\quad
A=\frac{x^2(2x-1)}{3x-1},\quad H=\frac{x}{A},\quad g=xH,
$$
$$
z=\frac{\kappa^2p^3}{u^3},\qquad w=\frac{\kappa p u_1}{u^2},
\qquad R_c=2H^2-\frac1{2A}.
\tag{1}
$$
z和A均是已付单位。完整恢复的量为
$$
D=\frac x2-\frac H2w+z\frac H A(2g-\tfrac32),\qquad
\Phi=Q+xD+w-zR_c,
$$
$$
L=xw-2Hz,\qquad
C=a+(H-1)Q+2Hw-\frac{4H}{A}(g-1)z,
$$
$$
U=\frac{1-C}{x}
-\frac{2b(1+x-D)w+(4\Phi-4x-2b)L}{4xz}.
\tag{2}
$$

这里D=δ/u、Φ=F/u、u2=pU，全部含义保持前篇，不把同名字母改成其它权图的参数。

## 2. 同一U的完整显式二次式

由
$$
AH=x,\qquad H^2=g/A,\qquad b/A=2g-2,
$$
直接把(2)按w整理，得到
$$
\boxed{
U=-\frac{w^2}{2z}
+\left(\frac{A}{2z}+\frac{1-g}{A}\right)w
+5-H-3g+\frac{4g^2-3g-3}{A^2}z.}
\tag{3}
$$

给出逐项核对。写
$$
D=D_0-\frac H2w,\quad
\Phi=\Phi_0+(1-g/2)w,\quad C=C_0+2Hw.
$$
(2)分式分子的w平方系数是
$$
bH+4x(1-g/2)=2x,
$$
一次系数是
$$
b(1-2x)+4Hz(g-3),
$$
常数是
$$
-2Hz(4\Phi_0-4x-2b).
$$
又有b(2x−1)/(4x)=A/2，故分别给(3)的二次、一次和常数。此整理没有新增分母，也没有使用N1或线性头零面。

## 3. 无取根的真实归一化

定义旧单位
$$
\lambda=\frac{\kappa p}{u}.
$$
在原局部代数中写ε=λe，并把真实物理核行单位缩放为
$$
\Gamma^\sharp(\xi)=u^{-1}\Gamma(\lambda\xi).
\tag{4}
$$
这只作同一原参数和核的可逆单位运输，不选择u、p、κ的平方根或立方根。

新的trace仍是同一个原trace：
$$
\tau^\sharp(f)=a f_0+z^{-1}f_3+b f_B,
\qquad \frac{\kappa}{\lambda^3}=\frac1z.
\tag{5}
$$
令
$$
\mathcal R=\frac{Qw}{z}-2H,\quad
M=xU+C,\quad T=M-a-bU,
$$
$$
V=2[Q(b+D)+w-zR_c],\quad J=2\Phi-ax-bD.
\tag{6}
$$
由七原式恢复的\(\mathcal S\)定义为
$$
\mathcal S=-\mathcal K/(6x),
$$
$$
\begin{aligned}
\mathcal K={}&
\frac3z\{A(J-Q)+b(\tfrac12-x)(D-a-Q)
 +(2xL-bw)(M-1)\\
&\hspace{18mm}+b[(1-x)w-L](U-1)-xQ^2-QL\}\\
&+\frac{L^3-\tfrac32bLw^2+\tfrac12bw^3}{z^2}
-3x\mathcal R+6M-10.
\end{aligned}
\tag{7}
$$
这只是前篇P3恢复式的同一完整Kcal，使用M−1与J−Q改写，没有改其常数项。

归一后的全部五行是
$$
\begin{aligned}
T_0^\sharp&=(ze^2+zQe^3,\ 1),\\
T_1^\sharp&=(-2ze-zQe^2+z^2\mathcal R e^3,\ w),\\
T_2^\sharp&=(z-zQe+z^2\mathcal S e^2+z^2T e^3,\ zU),\\
T_3^\sharp&=(zQ+z^2\mathcal R e+z^2T e^2+z^2V e^3,\ z(D-a)),\\
T_B^\sharp&=(1+we+zUe^2+z(D-a)e^3,\ 0).
\end{aligned}
\tag{8}
$$

确切的原Gram运输为
$$
G^\sharp_{ij}=\frac{\lambda^{i+j}}uG_{ij}\quad(0\le i,j\le3),
\qquad
G^\sharp_{iB}=\frac{\lambda^i}uG_{iB}.
\tag{9}
$$
它是已付单位对角矩阵的同余再乘原单位。这里没有声称换了一个任意物理核；只是在原普通方程中作可逆有理坐标变换。

相应mean元素和标量为
$$
d^\sharp=(x+Le+zMe^2+zJe^3,\ D),\qquad F^\sharp=\Phi.
\tag{10}
$$
同一有限乘法给完整算子
$$
\mathsf D^\sharp Z=
a z_0T_0^\sharp+
z^{-1}(z_0T_3^\sharp+z_1T_2^\sharp+z_2T_1^\sharp+z_3T_0^\sharp)
+b z_BT_B^\sharp.
\tag{11}
$$
(10)也可直接由(11)作用1核出。

## 4. 所有真实来源的尺度，不增自由jet

在整个代数\(\mathscr R[e]/e^4\times\mathscr R\)上使用
$$
e^\sharp=a(T_0^\sharp)^2+2z^{-1}T_0^\sharp T_3^\sharp
+2z^{-1}T_1^\sharp T_2^\sharp+b(T_B^\sharp)^2,
$$
$$
E^\sharp=e^\sharp-2\mathsf D^\sharp d^\sharp-2(d^\sharp)^2+4\Phi d^\sharp.
\tag{12}
$$
原P、N的同一有限公式是
$$
P^\sharp(Z)=\frac12\tau^\sharp Z^3
-\frac32(\tau^\sharp Z)(\tau^\sharp Z^2)+(\tau^\sharp Z)^3,
$$
$$
N^\sharp(Z)=\frac12\tau^\sharp((d^\sharp-\Phi)Z^2)
-(\tau^\sharp Z)\tau^\sharp(d^\sharp Z)
+\Phi(\tau^\sharp Z)^2+\frac14\tau^\sharp(Z\mathsf D^\sharp Z).
\tag{13}
$$
不是任意行值取代局部jet。令
$$
\Gamma_3^\sharp(\xi)=T_0^\sharp+\xi T_1^\sharp+\xi^2T_2^\sharp+\xi^3T_3^\sharp.
$$
只取P、N的0至3次系数；真实Γ的O(ξ4)不贡献这些项。因此
$$
P_j^\sharp=\frac{\lambda^j}{u^3}P_j,\quad
N_j^\sharp=\frac{\lambda^j}{u^3}N_j\quad(0\le j\le3),
$$
$$
E_j^\sharp=\frac{\lambda^j}{u^2}E_j\quad(0\le j\le3),
\qquad E_B^\sharp=u^{-2}E_B.
\tag{14}
$$
单点值则为
$$
P^\sharp(T_B^\sharp)=u^{-3}P(T_B),\qquad
N^\sharp(T_B^\sharp)=u^{-3}N(T_B).
\tag{15}
$$
N中d、F和原D各有一个核尺度，故N与P同为u的三次；不能误当u二次。

固定十五个原来源的顺序为
$$
\boxed{
P_0^\sharp,P_1^\sharp,N_0^\sharp,E_0^\sharp,
P_2^\sharp,E_1^\sharp,P_3^\sharp,N_1^\sharp,E_B^\sharp,
E_2^\sharp,E_3^\sharp,N_2^\sharp,N_3^\sharp,
P^\sharp(T_B^\sharp),N^\sharp(T_B^\sharp).}
\tag{16}
$$
它们全部来自原方程；无需物理第四阶或更高jet。完整原的更高P/N、真实位置、rank和essential条件仍然保留，(16)只是一个明确的必要子系统，不宣称等于全部原方程。

## 5. 可直接核对的三个新原展开

下列式子从(8)–(13)完整相乘得到，保原S、Dop d、单点trace权。首先
$$
\boxed{
\begin{aligned}
E_2^\sharp={}&bw^2-2L^2-2zL\mathcal S\\
&+z\{4Q-2J+2b(1-D+x)U+(2Q-6x+4\Phi)M\},
\end{aligned}}
\tag{17}
$$
以及
$$
\boxed{
\begin{aligned}
E_3^\sharp/z={}&-4z\mathcal S+(4-2M)z\mathcal R+4Q^2\\
&+2b[(D-a)(1-D+x)+(w+L)U]
+2aL-6LM+J(4\Phi-6x-2Q).
\end{aligned}}
\tag{18}
$$
例如真实(DD)二、三次系数分别是
$$
z[ax+xT+L\mathcal S-QM+J+bDU],
$$
$$
axzQ+zxV+zLT+z^2M\mathcal R+zJQ+bDz(D-a).
$$
用T=M−a−bU及V=J−aQ−bD+ab，便得到(17)–(18)。

单点最高值则精确为
$$
\boxed{
P^\sharp(T_B^\sharp)=
\frac{w^3}{2z}-3w(D-1)U
+(D-1)^3-\frac{3b}{2}(D-1)-\frac b2.}
\tag{19}
$$
这里真实\(z_B-z_0=-1\)，\(m_Z=D-1\)，因此最后常数符号为−b/2。

这些是完整原式，不是仅比较最高次数。N2、N3和单点N按(13)整体形成即可，不需把它们替换为未知代理多项式。

## 6. 线性头零面与完整三次的双向普通恢复

前篇给
$$
N_1^\sharp=\mathcal H w+K_2z^2-K_0z,
$$
$$
\mathcal H=\frac{A^2}{x}+(5-g)z,\quad
K_0=\frac{x(7x^2+1)}{3x-1},\quad
K_2=\frac{4g^2-5g-5}{A},
$$
及完整身份
$$
\mathcal H[(5-g)w+K_2z]-(5-g)N_1^\sharp
=\frac{zx}{(3x-1)(2x-1)}J_3(x),
$$
$$
J_3(x)=49x^3-42x^2+28x-10.
\tag{20}
$$
全部误差有此前七原式标签。因此在整个\(\mathcal H=0\)面，J3是普通原来源。

同一面上
$$
1=\frac{x}{A^2}\mathcal H-\frac{xz}{A^2}(5-g)
$$
支付5−g。由此
$$
\boxed{
z=z_*(x):=
-\frac{x^3(2x-1)^3}{(3x-1)^2(7x-4)}.}
\tag{21}
$$
未取商误差是
$$
z-z_*=\frac{\mathcal H}{5-g}.
\tag{22}
$$
反过来，代入(21)后mathcalH恒等为0，(20)再由5−g单位给
$$
\boxed{
N_1^\sharp=
-\frac{z_*x}{(3x-1)(2x-1)(5-g)}J_3(x).}
\tag{23}
$$
所以(20)–(23)是保全厚度的双向普通恢复，不是仅在三次根上成立的关系。

## 7. 整QQ三次、全部单位与首一w三次

在(21)代入后，所有显示分母只含非零有理数以及
$$
x,\quad x-1,\quad 2x-1,\quad 3x-1,\quad 7x-4.
\tag{24}
$$
前四个是原已付单位；最后一个由本闭面的(22)付款。其在整个J3商中的普通单位也可直接核对：
$$
J_3(0)=-10,\quad J_3(1)=25,\quad
J_3(1/2)=-3/8,
$$
$$
J_3(1/3)=-95/27,\qquad J_3(4/7)=10/7.
\tag{25}
$$
对每一个线性因子cx−d作有限多项式差商，
\(J_3=(cx-d)Q+J_3(d/c)\)，即给显示非零常数的普通Bézout返回。没有借点集不为零代替有限环单位。

可保整个首一三次
$$
q_X=J_3/49.
$$
它确为QQ不可约：mod11为5x³+2x²+6x+1，在0至10的值依次为
$$
1,3,6,7,3,2,1,8,9,1,3.
$$
三次无根，故不可约。此处只是一个自含有限手算证明，不涉及任何程序或求根；后继仍使用整个三次域，不选嵌入。

前篇从完整原EB得到首一w三次
$$
q_W(w)=\frac{z_*}{2x-1}E_B^\sharp,
$$
$$
E_B^\sharp=
a(2x-1)+2(1-Q)D-2D^2+4\Phi(D-1)
+2[(1-2x)w+2Hz_*]U-2Cw.
\tag{26}
$$
式(3)给唯一三次头\((2x-1)/z_*\)，故qW确首一；没有用N1的未知头逆。

因此在整个闭面可用
$$
\boxed{
\mathcal B=
\bigl(\mathbb Q[x]/(q_X)\bigr)[w]/(q_W),
\qquad
\dim_{\mathbb Q}\mathcal B=9.}
\tag{27}
$$
基可固定为\(x^i w^j\)，0≤i,j≤2，i最快。qW全部根和重复根、非约化结构都保；不作qW平方自由化。

## 8. 原标签、全列与可证明范围

(16)的十五个原值均先由(8)–(13)完整形成，包括已恢复为零的标签。它们在(27)中各乘全部九个基单项，共135列。任何线性代数所得关系必须先返回：
$$
1=\sum_{\ell=1}^{15}A_\ell R_\ell+B_Xq_X+B_Wq_W,
\tag{28}
$$
其中每个模数余商和实际分母都保，不能只报告九维矩阵rank。

qW按(26)回原EB；qX按(20)回原N1及mathcalH；z恢复误差按(22)回mathcalH；十五源在七恢复商外的全部差商由前篇原P0/P1/N0/E0/P2/E1/P3标签回填。所有有限分母再按原单位身份清回。因此如果(28)实际成立，得到的才是
$$
1\in(I_{\rm original},\mathcal H).
$$
本篇没有生成或宣称(28)成立。

若后续固定目标1未能返回，只说明这套必要子系统尚未付普通1，不能据九维有限代数宣称存在原解。全部实际位置及原更高系数仍需保留。本文只完成(27)和完整来源运输；没有数学执行、字段运行或重新进入任何已关闭的旧目标。
