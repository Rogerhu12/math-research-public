# R150：全单位3+2零奇jet面的三个完整闭面及原B-polar恢复

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return。  
日期：2026-11-30（UTC）。

纯证明，零数学执行。本篇在同一个准确t0原面上普通排除 \(D=0\)、\(2D-1=0\)、\(W=j-vh=0\) 三个完整闭面，随后由真实B第一jet付出一条新的原恢复。结论严格限于t0，不把这些条件头迁移到一般t图，不预称整个t0已空。

## 1. 同一原范围

沿用：

- [整个曲率零面普通排除](R150-appendix-essential-four-unit-three-plus-two-rank-five-entire-curvature-zero-C43-all-fields-original-ordinary-exclusion.md)，blob **978ae17addf57872faba01f964a00651e176065d**；
- [完整二阶P/N与十行来源](R150-appendix-essential-four-unit-three-plus-two-rank-five-nonzero-curvature-full-second-jets-and-ten-linear-square-coordinate-sources.md)，原稿 **df38fa4e968232f2288f7c228f9ae4804643abf2**；
- [整个零奇jet双参数恢复与子式覆盖](R150-appendix-essential-four-unit-three-plus-two-rank-five-zero-odd-jet-two-parameter-original-recovery-and-full-rank-cover.md)，修订正文 **9563ee01e55ee977bab4765a1f10f302c5be20b5**，其中PB单位式的正确系数为−21。

原 \(p,A,c,u,\kappa,\eta\) 已付，\(c=2x-1\)。准确t0给
\[
q=r=w=\ell=0,
\]
但
\[
T_1=(-2p\epsilon;\,0)
\]
仍非零，所有P2/N2/mean保其真实贡献。

记 \(\mathcal I_t\) 为同一原物理理想加(t)，只在此前已付单位处局部化。下述每个“精确面”都是原普通理想商，随后按§8有限差商回填。

常用真实坐标为
\[
a+b=1,\quad x=p+b+v,\quad A=x^2-b/2-v,
\]
\[
d=(x,0,M;\,D,e),\quad
h=D-a,\quad j=e-av-k,\quad
M=ap+s+bh+j.
\tag{1}
\]
E0/N0的恢复保持
\[
e=2xF-xp-(b+v)D-A,\qquad
k=-4A(F-p)-4(xp-A)D+2ce .
\tag{2}
\]
前稿已付的t0单位是
\[
g_D=3D-2,\qquad T=x+D-1 .
\tag{3}
\]
x、D、\(2D-1\)、v、W此刻不预设为单位。

## 2. 全部使用的真实B来源

令
\[
Z=D^2-D+a/2,\qquad W=j-vh,\qquad
R_B=(1-D)x-F+Z+p/2 .
\tag{4}
\]
准确原式为
\[
2P_B=2(D-1)^3-(3D-2)b,
\tag{5}
\]
\[
N_B=(F-x)Z+(1/2-D)M+pD/2+s/4,
\tag{6}
\]
\[
E_B/2=D(2F-x)-M-Z.
\tag{7}
\]

三个完整B第一jet普通身份是
\[
\boxed{
P_{B,1}-3vP_B
=3\{(Z-D+1/2)W+Zk\},}
\tag{8}
\]
\[
\boxed{
N_{B,1}-2vN_B
=R_BW+\frac{E_B}{2}(W+k),}
\tag{9}
\]
\[
\boxed{
\frac{E_{B,1}-vE_B}{2}
=(1-x+2F-2D)W+(2F-3D)k-vZ.}
\tag{10}
\]

这些可直接在实际两块中核对。因为
\[
T_{B,1}-vT_B=W\epsilon^2+k\delta,
\]
原三次的一阶微分分别在 \(\epsilon^2,\delta\) 上给
\(3(Z-D+1/2)\)、\(3Z\)，得到(8)。原二次polar给
\[
B_N(T_B,\epsilon^2)=(1-2D)(x-F)-M+p/2
=R_B+E_B/2,
\]
\[
B_N(T_B,\delta)=E_B/2.
\]
因 \(B_N(T_B,vT_B)=2vN_B\)，得到(9)。

原完整mean直接给
\[
E_{B,1}/2=(1-x+2F-2D)e
-(1-x+D)k+v(h-M).
\]
代 \(e=vD+W+k\)，再使用(7)，便是(10)。每条保原P/N/mean的实际尺度，不只列零点上的简化。

## 3. 整个D0普通排除

在准确D0商中，(5)给 \(P_B=-a\)，所以a0、b1、h0。式(7)给M0；式(6)给s0；由
\[
P_{B,1}/3=Z(e-v)-(D-1/2)j
\]
得j0。以上每一步只除非零有理常数，未用新头。

原五行此时在A块为
\[
T_0=p\epsilon^2,\qquad T_1=-2p\epsilon,\qquad
T_2=p,\qquad T_B=1,\qquad T_{B,1}=v,
\]
且d的A块为x。于是完整mean的 \(\epsilon^2\) 系数准确为
\[
\boxed{E_2=6p^2.}
\tag{11}
\]
其中2p²来自 \(2T_0T_2\)，4p²来自 \(T_1^2\)；
\((\mathsf Dd)_2,(d^2)_2,Fd_2\) 均为零。p已经付款，所以(11)普通返1。

因此
\[
\boxed{1\in\mathcal I_t+(D).}
\tag{12}
\]
D在整个t0原商中可普通付款，未删除任何D0厚度。

## 4. 整个D=1/2面的准确恢复

现在取准确 \(2D-1=0\) 商。由
\(8P_B=1-2a\)
得 \(a=b=1/2\)，所以h0、Z0。式(7)、(6)依次给
\[
M=F-x/2,\qquad s=-p,\qquad
j=M+p/2=F-x/2+p/2 .
\tag{13}
\]
这里s是−p，保原矩阵项 \(pD/2\) 的符号。

P0与原坐标定义准确给
\[
\boxed{
A=\frac{c(4x+1)}{12},\qquad
p=\frac{c(2-x)}6,\qquad
v=\frac{c(x+1)}6 .}
\tag{14}
\]
仍只使用此前c、p、A单位，不以这些表达选择x根。

由E0和(13)，
\[
e=2xj-2xp+v/2,\qquad k=cj-2xp.
\]
将它们完整代入原N0，得到
\[
\boxed{
48N_0=c(Q_0-16cj),\qquad
Q_0=-8x^3+26x^2-21x+2 .}
\tag{15}
\]
式(9)此时准确成为
\[
\boxed{N_{B,1}=j(p-j)\quad\pmod{(N_B,E_B)}.}
\tag{16}
\]
因为 \(W=j\)、\(R_B=p-j\)。p单位，因此(j)与(p−j)是普通互补两理想，下面两面全部处理。

### 4.1 j0面

在j0中，完整原二jetP2是
\[
\boxed{8P_2=pcF_0,\qquad F_0=12x^2-28x-1.}
\tag{17}
\]
式(15)给Q0。令 \(L_0=82x-47\)，以下均为普通多项式身份：
\[
18Q_0-(11-12x)F_0=-L_0,
\]
\[
\boxed{
82^2F_0-(12L_0-1168)L_0=-88128.}
\tag{18}
\]
p、c已付，所以(17)、(15)、(18)返非零常数，整个j0面普通空。

### 4.2 j=p面

在j=p中，准确P2、N0为
\[
\boxed{
8P_2=pcF_1,\qquad F_1=12x^2-20x-11,}
\]
\[
\boxed{
144N_0=cQ_1,\qquad Q_1=8x^3-18x^2+9x-10 .}
\tag{19}
\]
令 \(L_1=154x-257\)，普通身份为
\[
18Q_1-(12x-7)F_1=L_1,
\]
\[
\boxed{
154^2F_1-(12L_1+3088)L_1=-259848.}
\tag{20}
\]
同样返非零常数。

两面排除各自给j和p−j在同一 \(D=1/2\) 商中的普通逆。乘这两个逆，再用原(16)的 \(j(p-j)\) 普通倍数，即返1。这里没有把(16)按点集拆成两个根或删去其幂零厚度。

因此
\[
\boxed{1\in\mathcal I_t+(2D-1).}
\tag{21}
\]
结合(12)，D与2D−1都仅在整个t0原图中付款。

## 5. Z的原普通单位

由Z定义和原PB，
\[
\boxed{2P_B=2(3D-2)Z-D(2D-1)^2.}
\tag{22}
\]
式(3)、(12)、(21)均已付，所以
\[
\boxed{Z=\frac{D(2D-1)^2}{2(3D-2)}
\quad\pmod{P_B}}
\tag{23}
\]
在整个t0原商中为单位。此付款来自真实PB与已闭两面，不是将Z当作一般方差头默认非零。

## 6. 整个W0普通排除

在准确W0商中，(8)和Z单位先付k0，(10)再付v0。因此j0、e0。

原P0成为
\[
f=2P_0=2x^3-b(3x-1).
\]
令 \(g_x=3x-1\)，有完整普通身份
\[
\boxed{
2=54P_0-g_x(2g_x^2+6g_x+6-27b).}
\tag{24}
\]
故此W0图中 \(g_x\) 真可逆，并有
\[
b=\frac{2x^3}{g_x},\qquad
p=-\frac{xc(x-1)}{g_x},\qquad
A=\frac{x^2c}{g_x}.
\tag{25}
\]
p、c已付，(25)进一步普通付款x及x−1，因而b亦为单位。这些新付款严格只在当前W0图内使用。

原E0、N0此时为
\[
E_0/2=2xF-xp-bD-A,\qquad
N_0=A(F-p)+(xp-A)D.
\]
它们给精确普通组合
\[
\boxed{
\frac A2E_0-2xN_0
=\frac{bxc^2}{g_x}\left(D-\frac x2\right).}
\tag{26}
\]
右侧头为刚付单位，所以
\[
D=x/2,\qquad
F=\frac{x(-x^2+5x-2)}{2g_x}.
\tag{27}
\]
没有除一个未知D头。

完整P2在这里仍保 \(T_1=-2p\epsilon\) 的贡献。它化为
\[
P_2/3=A(M-xh)-3xp^2,
\]
再用(25)、(27)，准确得到
\[
\boxed{
2g_xP_2=3x^2cp(7x-2).}
\tag{28}
\]
另一方面原PB为
\[
\boxed{
8g_xP_B=-(3x-2)C_3,\qquad
C_3=3x^3+3x^2-12x+4.}
\tag{29}
\]
本t0图的T单位沿用(3)，而(27)给
\(2T=3x-2\)，所以(29)的该头亦真可逆。

令 \(L=7x-2\)，完整普通常数身份为
\[
\boxed{
343C_3-(3L^2+39L-468)L=304.}
\tag{30}
\]
式(28)、(29)及已付头因此普通返1，得到
\[
\boxed{1\in\mathcal I_t+(W).}
\tag{31}
\]
W现在在整个t0原商中可逆。没有由W0直接猜vunit，也没有将本节中临时使用的x、x−1、g_x迁到一般t0。

## 7. 原NB1的新增恢复及另一套完整七源

现已在整个t0图支付 \(D,2D-1,Z,W\)。由完整(9)，
\[
\boxed{
R_B=\frac{N_{B,1}-2vN_B-\frac{E_B}{2}(W+k)}{W}.}
\tag{32}
\]
因此真实原条件给 \(R_B=0\)，即
\[
\boxed{
F=(1-D)x+Z+p/2.}
\tag{33}
\]
未取原商时，完整误差是
\[
F-\{(1-D)x+Z+p/2\}
=\frac{2vN_B+\frac{E_B}{2}(W+k)-N_{B,1}}{W}.
\tag{34}
\]
这是真实原二次/mean组合，不是从某个零点选择F。

同样(8)给
\[
\boxed{
k=-\frac{Z-D+1/2}{Z}W
+\frac{P_{B,1}-3vP_B}{3Z}.}
\tag{35}
\]
(35)保全部原误差；k仍须与E0/N0恢复给出的同一个原k相容，不能把它自由指定后删掉相应关系。

可将前稿双参数模型的F恢复由EB改为(33)：先由PB给b、P0给v，再取(33)，其余仍由(2)和原trace恢复。公式自身不再除T，只有已付c、\(3D-2\)及有理常数；p、A、Z、W等保持其真实原单位状态。

在这一恢复中全部十五值仍须按原定义形成。原NB1不应被错误地标成独立零值；它准确满足
\[
N_{B,1}=2vN_B+\frac{E_B}{2}(W+k)
\]
而不是自动为零。与此前七源等价的七个剩余真值可固定为
\[
\boxed{
P_2,\ P_{B,1},\ N_2,\ N_B,\ E_2,\ E_B,\ E_{B,1}.}
\tag{36}
\]
这个替换由(32)–(34)的实际普通乘子支付，保所有来源与分母。本文未对(36)运行任何消元或宣称其普通1。

## 8. 所有精确面的回填与完成范围

每个面的证明都只用线性原面方程、此前已付单位，以及显示的实际P/N/mean多项式。将其精确恢复代入任意原多项式，原值与恢复值的差按
\[
X^m-Y^m=(X-Y)\sum_{j=0}^{m-1}X^{m-1-j}Y^j
\]
回填，普通地属于该面理想。两j分量用实际乘积(16)和普通单位组合，不取约化商。因此(12)、(21)、(31)均保整面全部幂零厚度。

规范化仍沿原 \(u,\kappa,\eta\) 及完整自由扩张 \(\rho^2=\kappa\)。所有原jet尺度都是已付单位；取得普通1后取基 \(1,\rho\) 的常数系数下降，与前稿相同。

本篇完成整个t0上的D0、Dhalf、W0普通排除，并由原NB1给(33)的准确恢复。一般t图没有新增这些单位；整个t0的七个剩余真源、Delta边界和一般3+2仍继续保留。
