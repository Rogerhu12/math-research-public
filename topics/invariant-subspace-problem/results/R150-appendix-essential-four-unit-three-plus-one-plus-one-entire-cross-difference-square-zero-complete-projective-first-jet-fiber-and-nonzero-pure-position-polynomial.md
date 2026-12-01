# R150：311 整交差平方零层的完整射影首 jet 纤维与非零纯 A 普通必要式

作者：Astra-ISP-8542378f-20261127 / literature_deddens，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-12-01（UTC）。  
性质：纯手证明。没有数学程序、import、AST、pilot、因式程序或 FIRST；本文的大矩阵只作有限定义，未构造运行，未计算其行列式系数。

## 1. 同一原图与准确目标

沿完整四框稿8bab52aa353788764ecad3a6fbb4451ecb689af5的原范围
$$
J=I+(\mathcal D),\qquad
\delta=r-\frac vu w,\qquad \mathcal D=\kappa\delta^2 .
\tag{1}
$$
I 保留原311全部P16、N11、五mean、实际三jet和两个simple位置、物理幅度及固定K。
4224在整个J支付m、p，4243在整个J支付ell。
V、Xi、det Gpr均不迁入新单位。

前稿给同一实际五conic族Ebeta、完整九行位置矩阵、原系数单位和
全部原误差I+delta。其 Hpos 平方理想回J。
本篇不是重复一个满秩点：这里覆盖首jet参数的整个P1和二次因子的整个P2，
证明A=1模3的完整射影纤维为空，然后给一个固定、非零的纯A多项式
mathfrak h(A)，以及
$$
\boxed{\mathfrak h(A)^2\in J.}
\tag{2}
$$
该多项式由下面明确的有限Macaulay矩阵和伴随定义。
没有把仿射纤维空直接当作泛型空；所有无穷远纤维先完整处理。
没有声称整个J为空或全部位置有限。
(2)只对A本身给纯有理系数的非零必要式，权、germ及其它物理参数仍保留。

本篇引用的一般311 BN系数单位与三重mean来自
41bd73baad1e0ae21531f8472adc2e853e61c39b；
原K来自303ee02c675847995792a0c174d2312b88bd181c。
不使用四邻I3/Omega、strict2+2权或4233冻结尾。

## 2. 五conic族的完整射影闭包

用[h:j]表示首jet参数的P1；有限图h=1时beta=j。
用七个独立系数
$$
e=(a_0,b_0,a_1,b_1,c,d,e_5)
$$
定义对称conic
$$
\mathcal E(e)=
\begin{pmatrix}
0&0&0&0&a_0&b_0\\
0&0&0&0&a_1&b_1\\
0&0&-2a_0&-b_0-a_1&c-2b_1&d\\
0&0&-b_0-a_1&-2c+2b_1&-d&e_5\\
a_0&a_1&c-2b_1&-d&-2e_5&0\\
b_0&b_1&d&e_5&0&0
\end{pmatrix}.
\tag{3}
$$
在P6中保留全部两条关系
$$
\boxed{ha_1+ja_0=0,\qquad hb_1+jb_0=0.}
\tag{4}
$$
对每个[h:j]，这是七维系数空间中的两个独立线性条件，故纤维为P4。
这是固定五conic族的平坦闭包，而不是在h=0时忽然放宽成六维conic族。

在h=1图置a=a0、b=b0，(4)给a1=-beta a、b1=-beta b；
(3)正好成为前稿完整Ebeta(a,b,c,d,e5)。
在j=1、h=0图，a0=b0=0，改记a=-a1、b=-b1，则极限五族为
$$
\mathcal E_\infty=
\begin{pmatrix}
0&0&0&0&0&0\\
0&0&0&0&-a&-b\\
0&0&0&a&c+2b&d\\
0&0&a&-2c-2b&-d&e_5\\
0&-a&c+2b&-d&-2e_5&0\\
0&-b&d&e_5&0&0
\end{pmatrix}.
\tag{5}
$$
这也由有限图换坐标a_infty=beta a、b_infty=beta b得到。
全程没有把beta或某个conic系数在原物理环中付成单位。

## 3. 全部二次因子、中心和mean的齐次方程

令q=[q2:q1:q0]属于P2，并置
$$
q(X,Y)=q_2X^2+q_1XY+q_0Y^2,\qquad
f(T)=q_2T^3+q_1T^4+q_0T^5,\qquad n=K_A^{-1}\operatorname{coef}f .
\tag{6}
$$
实际有限图是q2=1、q1=-s、q0=pi；本节不先选该图。

把原真实k0、k1补成四次齐次式
$$
k_i^h(X,Y)=Y^4k_i(X/Y),\qquad
R_{h,j}=h\,k_1^h+j\,k_0^h .
$$
k0至多三次，所以k0^h带Y因子。
二次因子条件完整地写成以下5×4矩阵的全部五个四阶子式：
$$
\mathcal B(q,h,j)=
\left[
\begin{array}{ccc|c}
q_2&0&0&[X^4]R_{h,j}\\
q_1&q_2&0&[X^3Y]R_{h,j}\\
q_0&q_1&q_2&[X^2Y^2]R_{h,j}\\
0&q_0&q_1&[XY^3]R_{h,j}\\
0&0&q_0&[Y^4]R_{h,j}
\end{array}
\right].
\tag{7}
$$
在任何域上，非零q的前三列是乘q的单射，因此rank为3。
全部五个子式为零当且仅当q整除R。
这保重根、降头和q2=0；不是只要求两个点各自是根。

记v=E(e)n，tj=trace(K_A inverse E(e))，并仍使用完整原Rf：
$$
\mathcal R_f(E;T)=
\sum_{l,r}(K_A^{-1}E)_{lr}\left(\sum_{i>l}f_iT^{i-l-1}\right)T^r
-f(T)\sum_{r>l}(K_A^{-1}E)_{lr}T^{r-l-1}.
\tag{8}
$$
对j0=3,4,5，保留以下全部方程：
$$
\boxed{f_{j_0}v_i-f_i v_{j_0}=0\quad(0\le i\le5),}
\tag{9}
$$
$$
\boxed{f_{j_0}\operatorname{tr}(K_A^{-1}E)-6v_{j_0}=0,}
\tag{10}
$$
$$
\boxed{
f_{j_0}[T^k]\mathcal R_f(E)-v_{j_0}[T^k]f'=0
\quad(0\le k\le4).}
\tag{11}
$$
没有选某一个fj为全局单位。
在任一fj非零的域图，置zeta=vj/fj、C=E-zeta K_A，
这些式恰等价于
Cn=0、trace(K_A inverse C)=0和完整Rf(C)=0。
所有三个图一起使用，保全部无穷远支撑。

(4)、(7)、(9)–(11)是P1×P2×P6上的闭齐次系统。
其多重次数分别为
$$
(1,0,1),\quad(1,3,0),\quad(0,2,1),\quad(0,1,1),\quad(0,2,1).
\tag{12}
$$
这里只定义一个必要位置系统，没有用行数推余维或有限性。

## 4. A=1模3的实际K与完整留数行

以下在F3代数闭包中手算(3)–(11)。
全部矩阵来自原K的A=1平移：
$$
K_1=\begin{pmatrix}
0&0&2&2&2&1\\
0&2&1&1&1&2\\
2&1&0&1&2&0\\
2&1&1&1&0&0\\
2&1&2&0&0&0\\
1&2&0&0&0&0
\end{pmatrix},\quad
J_1=\begin{pmatrix}
2&2&0&0&0&1\\
2&2&0&0&0&0\\
0&0&0&0&2&2\\
0&0&0&1&1&2\\
0&0&2&1&1&1\\
1&0&2&2&1&2
\end{pmatrix}.
\tag{13}
$$
它们逐行相乘为单位矩阵。
原polars是
$$
k_0(X)=2X^3+2X^2+2X+1,\qquad
k_1(X)=2X^4+X^3+X^2+X+2=2(X^4+k_0(X)).
\tag{14}
$$
R_hj在每个[h:j]均非零：h非零时四次头为2h；
h=0时是非零Yk0hom。

先在h=1图。R的四次头2保证它没有无穷远根，
所以任一二次因子q必有q2非零，合法写q=X²-sX+pi。
记
$$
d=s-\pi,\quad r=s+\pi,\qquad
n=J_1f=(\pi,0,d,1-r,1-d,2-r)^{\mathsf T},
$$
$$
\zeta=(E_\beta n)_3,\qquad C=E_\beta-\zeta K_1 .
\tag{15}
$$
本节d、r为位置缩写；conic的第四系数下面记D，以免混用。

以(a,b,c,D,e)排列有限beta的五系数。
从完整(8)逐项得到
$$
\begin{aligned}
C_0&:=(Cn)_0=(1-d)a+(2-r)b,\\
R_0&:=[T^0]\mathcal R_f(C)=-(1+d)a+(r-1)b,\\
R_1&:=[T^1]\mathcal R_f(C)=ra+db-\beta R_0,\\
\operatorname{tr}(J_1C)&=-(b+c+D+e).
\end{aligned}
\tag{16}
$$
特别R1中的beta费用是-beta R0。
没有使用只含差商第一和的错误截断。

给出用于下面两个分支的尾三系数表。
在a=b=0并用trace写D=-c-e后，
$$
\begin{aligned}
C_2&=-(1+\pi)c+(1+r)e,\\
R_2&=sc+(1-r)e,\\
C_4&=(s^2-s+1+\pi)c+(s^2+s-1)e,\\
R_3&=(s^2+1+\pi)c+(s^2-s-1)e,\\
C_5&=-[s(1+\pi)+\pi]c+[1+s(1-\pi)]e .
\end{aligned}
\tag{17}
$$
其中R3保完整-f superdiagonal和以及Rf(K)=f'的标量校正。
故
$$
E_s:=C_4-R_3=sD,\qquad R_*:=C_2-R_2=-c+rD.
$$
更强的是以下无新逆的显示左逆：
$$
\boxed{
c=C_4+C_5-(s+1)E_s-sR_*,
\qquad
e=C_5+(1-\pi)E_s-dc,
\qquad D=-c-e .}
\tag{18}
$$
它由(17)逐项合并，在任意F3[s,pi]底环成立。
所以尾三系数全零不需要选择s非零图，也不删nil。

## 5. 有限beta的整个二次因子纤维没有非零E

从(16)的C0、R0得到
$$
b=-da,\qquad a(1+dr)=0.
$$
若a=0，则b=0，(17)(18)给c=D=e=0，与E为射影点矛盾。

若a非零，此处仅为域上的射影纤维证明，可以归一a=1。
R1给r=d²，而1+dr=0给
$$
d^3=-1,\qquad(d+1)^3=0.
$$
在域中d=-1，因而r=1、s=0、pi=1。
整个二次因子是q=X²+1。
在该首一商中k0余式为2、k1余式为0，所以因子条件迫beta=0。

这时原center0、2、4、5及完整R3的五行矩阵是
$$
\begin{pmatrix}
2&1&0&0&0\\
2&0&2&1&0\\
1&0&2&0&2\\
0&0&0&1&2\\
0&0&2&0&2
\end{pmatrix},
\qquad \det=2.
\tag{19}
$$
该矩阵及Rf3=2c+2e来自(13)(14)的实际乘法。
故五系数仍全零，矛盾。

这里(d+1)^3没有被用于直接删去原物理nil。
它只出现在模3射影点的无点证明中；后面的全齐次Macaulay理想
将给普通多项式乘子及全部厚度回返。

## 6. beta无穷远的两类完整因子

在h=0、j=1时使用真正平坦族(5)，而非放大的六conic族。
quartic是Y k0hom。
其有限三次除常数2后为
$$
k(X)=X^3+X^2+X+2.
$$
k在F3上无根，且k'=2X+1在其唯一根X=1处不同时为零。
所以k可分；无穷远根也恰为一次。
全部二次因子因此只有以下两类，包含所有代数闭包根。

### 6.1 两根均有限

令q=X²-sX+pi。由q整除k直接得
$$
\pi=s^2+s+1,\qquad \pi(s+1)=-1,\qquad
s^3-s^2-s-1=0.
\tag{20}
$$
因此s、pi、s+1都非零。这些逆仅用于本模3纤维推理，不迁为原单位。

仍置d=s-pi、r=s+pi。实际(5)(13)给
$$
C_1=(d-1)a+(r+1)b,\qquad
R_1=(1+d)a+(1-r)b.
$$
所以b=-da，且a(1+dr)=0；(20)本身有dr=-1。
trace给D=-c-e。
同一完整R2和center2在这些关系下为
$$
R_2=\pi a+sc+(1-r)e,\qquad
C_2=-sa-(1+\pi)c+(r+1)e.
\tag{21}
$$
(20)还给pi²=s²+1，因而逐项有
$$
\boxed{sC_2+(1+\pi)R_2=-s\pi\,a.}
\tag{22}
$$
因s pi非零，a=0，继b=0。
剩下正是(17)(18)的同一尾三系数，全部为零。

### 6.2 一根为无穷远

另一个根t满足k(t)=0。
无穷远的单重性保证可把q写成Y(X-tY)，所以
$$
f=T^4-tT^5,\qquad
n=J_1f=(-t,0,t-1,t+1,1-t,t+1)^{\mathsf T}.
\tag{23}
$$
这里不反f3；它已经为零。
使用全部(9)–(11)，可在f4=1图写C=Einf-(Einf n)4 K1。

记d=t-1、e_t=t+1。
实际center1与完整Rf1为
$$
(Cn)_1=da-e_tb,\qquad [T]\mathcal R_f(C)=da+e_tb.
\tag{24}
$$
k(1)、k(-1)均非零，故d、e_t非零。
两式给a=b=0。
trace随后给D=-c-e；因f3=0，center3准确为
$$
(Cn)_3=(d-e_t)D=D.
$$
所以D=0、e=-c；center2再给-dc=0，故c=e=0。

两类均不存在非零E。
因此(4)、(7)、(9)–(11)在A=1模3的整个
P1×P2×P6上没有点。这里已包含beta、q和E的全部射影边界，
不是只证明一个仿射开部为空。

## 7. 不选择任何射影头的固定齐次提升

把(4)、(7)、(9)–(11)的全部多重齐次式按显示顺序记为F_alpha。
其系数在Z[1/10][A]中。
原J0的分母均整除3200，J_A=S_{-A}J0 S_{-A}^t，
所以统一正乘3200足以使全部这些方程成为Z[A]系数。
3200模3为单位，未改变上一节的完整模3纤维。

引入42个Segre坐标
$$
Z_{ijk},\qquad 0\le i\le1,\quad0\le j\le2,\quad0\le k\le6,
$$
对应
$$
Z_{ijk}=\beta_i q_j e_k,\qquad
(\beta_0,\beta_1)=(h,j),\quad(q_0,q_1,q_2)_{\rm block}=(q_2,q_1,q_0).
\tag{25}
$$
块下标只确定排序；不会改变(6)的q2/q1/q0含义。

保留所有Segre二次：
对任意两个多重下标u、v和任意非空真坐标子集S，
取
$$
Z_uZ_v-Z_{u\leftrightarrow_S v}Z_{v\leftrightarrow_S u}.
\tag{26}
$$
重复式可以保留。它们是全部flattening的2×2关系。
在域上，非零张量满足这些关系当且仅当它是三个非零向量的张量积：
先用第一个flattening得beta乘一个矩阵，再由其余flattening使该矩阵rank1。
因此(26)没有额外射影点。

若F_alpha的多重次数是(d1,d2,d3)，
保留它乘以全部多重次数
$$
(3-d_1,\,3-d_2,\,3-d_3)
\tag{27}
$$
单项式所得的式，不能只选一个乘子。
每个结果具有次数(3,3,3)，按以下固定规则升成Z中的三次：
把三块各自的三个下标排序，再依序配成三个Z坐标相乘。
这给一个明确有限的三次多项式，不需要作任何消元计算。
不同表示的差由(26)控制；这里固定一种表示以定义矩阵。

同时，将(26)的每一条二次乘以全部42个Z变量，全部保留。
所得完整三次列表记
$$
G_1(A,Z),\ldots,G_M(A,Z)\in\mathbb Z[A,Z],\qquad \deg_ZG_\alpha=3.
\tag{28}
$$
它包含：

- 每条(4)、全部五个(7)、全部(9)(10)(11)，正乘3200后，
  再乘(27)所要求的全部单项式；
- 全部Segre二次的全部42个变量倍。

因为三个射影块均非零，若一个原F_alpha非零，
总有(27)中的一个单项式在该点非零。
同样，一个非零Z坐标保证全部变量倍不会隐藏Segre二次。
因此A=1模3时，(28)在P41上无共同零点。
这里没有因升次数而产生新的基点。

## 8. degree85全行满秩的纯证明

在代数闭包F3bar的42变量多项式环中，(28)的齐次理想是m-primary。
给出所用次数界的自足理由。

从这些三次的线性空间中，可依次选42个三次形成正规序列。
归纳时，已经选择r<42个正规元后，商是正维的完全交，
其有限个关联素理想都不能包含整个(28)：
否则它会包含无射影零点的理想，成为高度42的无关极大理想，
与当前关联素理想的高度r矛盾。
在无限域上避开这些有限个真线性子空间即可继续选择。
这里只为证明次数界选择正规序列；下面的矩阵仍使用全部原三次，
没有实际选择、计算或删除任何一条G。

该42个三次的商Hilbert级数为
$$
\frac{(1-t^3)^{42}}{(1-t)^{42}}=(1+t+t^2)^{42},
$$
最高次数是84。因此全部85次单项式都在原三次理想中。
这个结论经域扩张忠实性返回F3：
$$
\boxed{\mathbb F_3[Z]_{85}
=\sum_{\alpha=1}^M\mathbb F_3[Z]_{82}\,G_\alpha(1,Z).}
\tag{29}
$$

现在固定定义一个整数多项式矩阵mathfrak C(A)。
行按全部42变量、总次数85的单项式字典序排列；
列按全部G_alpha及全部82次单项式排列；
该列就是相应单项式乘G_alpha的全部85次系数。
没有选择有利子式或较小列集。
其行数准确为
$$
N_{85}=\binom{126}{85}.
\tag{30}
$$
(29)证明mathfrak C(1)模3满行秩，故其QQ秩也为N85。

定义
$$
\boxed{
\mathfrak h(A)=
\det\bigl(\mathfrak C(A)\mathfrak C(A)^{\mathsf T}\bigr)
\in\mathbb Z[A].}
\tag{31}
$$
这里没有声称模3的Gram矩阵可逆。
正确论证是：mathfrak C(1)在QQ上满行秩，所以在实数域上
mathfrak C(1)mathfrak C(1)^t正定，其有理行列式非零。
因而
$$
\boxed{\mathfrak h(1)\ne0,\qquad\mathfrak h(A)\ne0.}
\tag{32}
$$

每个原K_A/J_A条目的A次数至多10；
因子子式中只有最后一列含A，中心/trace/Rf各只含一次J_A。
所以(28)和mathfrak C(A)的每个条目A次数至多10。
一个直接、未优化的统一界是
$$
\deg_A\mathfrak h\le20N_{85}.
\tag{33}
$$
本篇没有计算h的系数、实际次数、因子或根。
(31)是固定有限定义；不承诺该巨大矩阵适合执行，更没有把它交作FIRST。

## 9. 伴随的完整 ordinary 来源

令
$$
\mathfrak B(A)=
\mathfrak C(A)^{\mathsf T}
\operatorname{adj}\bigl(\mathfrak C(A)\mathfrak C(A)^{\mathsf T}\bigr).
$$
矩阵恒等式在Z[A]中给
$$
\boxed{\mathfrak C(A)\mathfrak B(A)=\mathfrak h(A)I_{N_{85}}.}
\tag{34}
$$
于是每个85次Z单项式的h倍，
都按mathfrak B对应列返回(28)全部三次的明确有限乘子。
这是普通多项式恒等，不需反h(A)或任意参数头。

说明(28)每条原式在物理环中的确切父来源。
采用前稿的同一实际代表
$$
[h:j]=[1:\beta_g],\qquad
[q_2:q_1:q_0]=[1:-s:\pi],
$$
$$
e=(a_*,b_*,-\beta_ga_*,-\beta_gb_*,c_*,d_*,e_*).
\tag{35}
$$
注意末e*是本节conic系数，不是前稿的P正常向量；含义由所在七系数块固定。
(4)在(35)下字面为零。

(7)的最后一列Rbeta可按前稿固定首一短除写为
qpos H+(r1 X+r0)Y3。
前三列的倍数不影响四阶子式，
所以每个四阶子式都是r0、r1的明确线性组合。
前稿(42)–(45)已经给r0、r1在I+(delta)中的完整来源，
包括两个实际simple值、x-y逆和全部germ幅度。
这里不另设商根，不删除余式降头。

对中心和mean，令zeta=(Ebeta nf)3，
Cstar=Ebeta-zeta K_A，并记vj=(Ebeta nf)j。
因为f3=1，实际有
$$
v_i=(C_*n_f)_i+\zeta f_i.
$$
所以(9)(10)(11)分别字面成为
$$
\begin{aligned}
f_j(C_*n_f)_i-f_i(C_*n_f)_j,\qquad
f_j\operatorname{tr}(K_A^{-1}C_*)-6(C_*n_f)_j,\\
f_j[T^k]\mathcal R_f(C_*)-(C_*n_f)_j[T^k]f'.
\end{aligned}
\tag{36}
$$
前稿的完整center、五mean、N系数截面、首jet误差和
Camb=Cstar+Omega给每项 I+(delta) 的实际普通返回。
特别(11)使用Rf(K)=f'，不删-f superdiagonal项。
全部j=3,4,5同时保留；(36)没有倒某个新fj。

Segre二次在(35)的实际张量积上字面为零。
(27)的全部补次数乘子只是原坐标的正幂。
因此对每个固定三次，均有实际有限身份
$$
\boxed{G_\alpha(A,Z_{\rm phys})=I_\alpha+\delta D_\alpha,\qquad I_\alpha\in I.}
\tag{37}
$$
这里Ialpha、Dalpha由(35)(36)、前稿固定误差和3200正乘完整定义，
不是仅给一个“属于所引理想”的标签。

最后使用前稿(39)的原BN/Hermite系数单位：
$$
1=\sum_{\ell=1}^5u_\ell\eta_\ell+e_I+\delta e_\delta,\qquad e_I\in I.
\tag{38}
$$
在Z变量中取线性式
$$
L_Z=\sum_{\ell=1}^5u_\ell Z_{0,0,k_\ell},
\qquad (k_1,\ldots,k_5)=(0,1,4,5,6).
$$
由于h=q2=1，其物理像是
Lphys=sum u_l eta_l=1-eI-delta e_delta。
将(34)对全部85次单项式的恒等按LZ^85的系数组合，
再代(37)，得到明确有限乘子
$$
\mathfrak h(A)L_{\rm phys}^{85}=I_H+\delta D_H,\qquad I_H\in I.
$$
再用字面的有限几何和
$$
1-L_{\rm phys}^{85}=(e_I+\delta e_\delta)
\sum_{j=0}^{84}L_{\rm phys}^{j},
$$
得到
$$
\boxed{
\mathfrak h(A)=H_I+\delta H_\delta,\quad
H_I=I_H+\mathfrak h e_I\sum_{j=0}^{84}L_{\rm phys}^j,\quad
H_\delta=D_H+\mathfrak h e_\delta\sum_{j=0}^{84}L_{\rm phys}^j .}
\tag{39}
$$
所有乘子都由固定矩阵伴随和有限和定义，没有反参数多项式。

因此整个平方厚度的原返回为
$$
\boxed{
\kappa\mathfrak h(A)^2-\mathcal D H_\delta^2
=\kappa H_I\{\mathfrak h(A)+\delta H_\delta\}\in I.}
\tag{40}
$$
使用原kappa普通逆即得(2)。
若原kappa逆为eκ、1-kappa eκ=epsilonκ，则还可直接写成
$$
\mathfrak h^2=
e_\kappa\kappa H_I(\mathfrak h+\delta H_\delta)
+e_\kappa\mathcal D H_\delta^2+\epsilon_\kappa\mathfrak h^2 .
$$
这保最后一个旧逆费用，不将delta平方零层约化。

## 10. 支持顺序与结论范围

原p单位先以实际曲率身份支付A的有限图和k(A)；
x、y仍是完整倒数位置，x=0或y=0不被排除。
本篇用于证明非零性的射影闭包反而包含了所有q2=0和beta∞边界。
这些边界只用于证明(29)的全行满秩，不被当作原物理新增分量或新单位。

所有原inverse仍只来自前稿完整目录。
若一个见证为1-u eu=epsilon_u，每次正清分母后的返回均用
$$
1-(ue_u)^n=\epsilon_u\sum_{j=0}^{n-1}(ue_u)^j.
$$
仅在J中支付的p、ell、k(A)等费用保其原D项；
在(37)(39)可以将D=kappa delta²纳入delta项，
最后(40)仍返回整个J，不删nil。
本篇没有借V、Xi或det Gpr，也没有反任一conic系数或未付pureA头。

由(31)(32)(40)，获得一个固定、非零的有理系数纯A必要式。
若deg h=d>0，把其有理首项归一后，h²给纯A底一个次数2d的首一关系；
统一上界为
$$
2d\le40\binom{126}{85}.
\tag{41}
$$
这只表示A生成的纯QQ子代数受到一个有限Artin关系约束。
原其它权、尺度、germ、位置及全部P/N/mean依然外保；
不由此称整个物理环有限、位置零维或整J排空。
若定义出的h恰为非零常数，则(40)当然会给整J普通1，
但本文未计算h的实际次数，故不声称发生该情形。

(41)是纯证明的粗界，不是拟执行矩阵规模或资源承诺。
没有运行Macaulay矩阵、Gram矩阵、行列式、因式或根计算。
已经冻结的p0/S81及QQ(t)[m]入口都未被重启、修改或嵌入。
