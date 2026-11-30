# R150：全单位3+2的原Delta边界——两个真实线性头的普通覆盖与无丢纤维恢复

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return。  
日期：2026-11-30（UTC）。

本篇为纯证明，零数学程序执行。它在同一个已经支付 \(u,A,c,p,\kappa,\eta\) 的3+2原图中，给 \(\Delta=0\) 边界的完整两头普通覆盖、两个线性恢复图和实际原误差。两个单头均不被独立宣称为单位；整个3+2仍未由本篇排空。

## 1. 原来源、已付单位及未删掉的奇关系

依据：

- [整个曲率零面普通排除](R150-appendix-essential-four-unit-three-plus-two-rank-five-entire-curvature-zero-C43-all-fields-original-ordinary-exclusion.md)，blob **978ae17addf57872faba01f964a00651e176065d**；
- [曲率可逆图完整二阶P/N与十行平方坐标来源](R150-appendix-essential-four-unit-three-plus-two-rank-five-nonzero-curvature-full-second-jets-and-ten-linear-square-coordinate-sources.md)，原稿blob **df38fa4e968232f2288f7c228f9ae4804643abf2**；
- [七参数原恢复及三个奇jet身份](R150-appendix-essential-four-unit-three-plus-two-rank-five-seven-parameter-original-recovery-and-three-odd-jet-linear-identities.md)，发表copy **c8549ba463f751b48af46820099720e0000ec91a**。

保同一原坐标
\[
x=p+b+v,\quad A=x^2-b/2-v,\quad c=2x-1,\quad f=2P_0.
\]
原P0的完整多项式误差是
\[
\boxed{p=xc^2-2(3x-2)A+f.}
\tag{1}
\]
c、A、p均已付；x、\(3x-1\)、\(1-x\) 未全局付款。

在前稿准确P0/E0/N0/P1恢复中，
\[
U=ct,\quad S=2At,\quad K=(1-x)D-F+A.
\]
定义同一真实N1/E1系数
\[
H=pxc+A(K-p/2),
\]
\[
L=c(2p-3x+2F)+2A(1+x-D),
\]
\[
\boxed{\Delta=pAL-(2px-A)H.}
\tag{2}
\]
原两条奇来源为
\[
N_1=2(Ht+pAw),\qquad
E_1=2[Lt+(2px-A)w],
\]
并有
\[
\boxed{pAE_1-(2px-A)N_1=2\Delta t.}
\tag{3}
\]
原E0/N0/P1取商前的完整误差沿上述正文，不另丢掉。只解N1得
\(w=-Ht/(pA)\)，没有除 \(\Delta\) 或t。

## 2. 两个新头与原P0的完整误差

定义
\[
\boxed{\Gamma=2p(3x-1)-A,\qquad J=c(1-x)-A.}
\tag{4}
\]
这里J只是一个具体多项式，不是原理想的记号。

令
\[
Q=24x^2-29x+9,\qquad R=27x^2-40x+14.
\tag{5}
\]
从(1)直接得到两条完整普通恒等式：
\[
\boxed{
c^2(9p-x)=2(3x-2)\Gamma+f,}
\tag{6}
\]
\[
\boxed{
c^2Q=\Gamma-9c^2J-2(3x-1)f.}
\tag{7}
\]
例如(6)只用
\[
9c^2-4(3x-2)(3x-1)=1;
\]
将 \(Q+9J=2x(3x-1)-9A\) 与(6)合并即得(7)。

这些是原坐标的多项式身份，不要求先取 \(\Gamma=0\)，也不通过 \(p=x/9\) 反演未付x。

## 3. Delta的完整二头余式

设
\[
B_J=p\{2A(D-3x)-c(p+3x-6x^2)\},
\]
\[
B_\Gamma=-H-6p(3x-2)(1-x)(1-2x).
\tag{8}
\]
则真实(2)满足
\[
\boxed{
\Delta=
2c^2p^2R+J B_J+\Gamma B_\Gamma
-3pf(1-x)(1-2x).}
\tag{9}
\]

证明可以保每一项而不进行任何根选择。首先
\[
2px-A=\Gamma-2pc,
\]
所以
\[
\Delta=pA[L+2cK-cp]+2p^2xc^2-\Gamma H.
\]
由K与L的定义，
\[
L+2cK-cp=c(p-3x)+6Ax+2JD.
\]
再以 \(A=c(1-x)-J\) 改写，
\[
\Delta=
pc^2\{p(1+x)+3x(1-x)(1-2x)\}
+J B_J-\Gamma H.
\]
而
\[
(1+x)-2R=-27(1-x)(1-2x).
\]
所以减去 \(2c^2p^2R\) 后，剩余非J、Γ项恰为
\[
3pc^2(x-9p)(1-x)(1-2x).
\]
最后用(6)，正好给(9)，包括原f项的负号与系数3。

## 4. 显式普通常数1352及完整三头身份

由(5)有
\[
L_*:=9Q-8R=59x-31.
\]
直接展开得
\[
\boxed{
3481Q-(24L_*-223)L_*=1352.}
\tag{10}
\]
例如代 \(x=(L_*+31)/59\) 后，\(3481Q\) 恰为
\(24L_*^2-223L_*+1352\)；(10)本身是有理多项式恒等式，不使用该变量代换作新的局部化。

记
\[
\Theta=24L_*-223,\qquad M_*=3481-9\Theta.
\]
则(10)等价 \(1352=M_*Q+8\Theta R\)。将(7)、(9)逐项代入，得到完整原普通身份
\[
\boxed{
\begin{aligned}
1352c^2p^2={}&
\{M_*p^2-4\Theta B_\Gamma\}\Gamma\\
&+\{-9M_*c^2p^2-4\Theta B_J\}J\\
&+4\Theta\Delta\\
&+\{-2M_*p^2(3x-1)
+12\Theta p(1-x)(1-2x)\}\,f .
\end{aligned}}
\tag{11}
\]
所有显示乘子都是原坐标多项式。最后一项是 \(f=2P_0\) 的实际普通倍数，故并未在取商前省略原P0。

c、p已经在同一原图中付款，1352是非零有理常数。因此
\[
\boxed{(I_{3+2},\Gamma,J,\Delta)=(1).}
\tag{12}
\]
在准确 \(\Delta=0\) 原商中，得到
\[
\boxed{(\Gamma,J)=(1).}
\tag{13}
\]
这是完整普通开覆盖；不能从(13)推任一单头自己可逆，也不需要基环约化。

## 5. Delta0上的两张真实线性恢复图

用 \(x,A,D,K\) 作为偶坐标，并保持
\[
F=(1-x)D+A-K.
\]
置
\[
L_0=c(2p-3x+2A)+2A(1+x),
\]
\[
C_0=pA L_0-(2px-A)(pxc-Ap/2).
\tag{14}
\]
直接由(2)得到
\[
\boxed{\Delta=-A\Gamma K+2pAJD+C_0.}
\tag{15}
\]
这里(15)是全式，而非只读某个最高系数。

因此，在(13)的两张图上可分别恢复：

### 5.1 Gamma可逆图

\[
\boxed{
K=\frac{2pAJD+C_0}{A\Gamma}.}
\tag{16}
\]
可保 \(x,A,D\) 为三个偶参数，再以真实
\(F=(1-x)D+A-K\) 返回F。未取 \(\Delta=0\) 时准确误差为
\[
K-\frac{2pAJD+C_0}{A\Gamma}
=-\frac{\Delta}{A\Gamma}.
\tag{17}
\]

### 5.2 J可逆图

\[
\boxed{
D=\frac{A\Gamma K-C_0}{2pAJ}.}
\tag{18}
\]
可保 \(x,A,K\) 为三个偶参数。未取商误差为
\[
D-\frac{A\Gamma K-C_0}{2pAJ}
=\frac{\Delta}{2pAJ}.
\tag{19}
\]
式(14)的 \(C_0\) 不含D或K，所以(16)、(18)都是实际线性恢复，没有在右端留下待解变量。

p、A、c原本已付；(16)、(18)只分别在各自图局部化Γ或J。两图在交集上由同一(15)相容，(11)保证它们覆盖整个Delta0原商。没有删 \(x=0\)、\(1-x=0\)、\(3x-1=0\) 或其它未付零纤维。

## 6. 全部九个原偶来源及有限差商回填

前稿先由真实N1恢复
\[
w=-\frac{H}{pA}t,\quad
q=(p\chi+c-2A)t,\quad
r=(v\chi+2A)t,\quad
\ell=(x\chi+c)t,\qquad \chi=-H/(pA).
\]
每张(16)或(18)图中都代入同一原Gram、\(\mathsf D\)、P、N与mean，再形成完整十五来源。

P0/P1/N0/N1/E0及当前Delta0上的E1为已恢复来源；其余九个真实来源固定为
\[
P_2,P_B,P_{B,1},N_2,N_B,N_{B,1},E_2,E_B,E_{B,1}.
\tag{20}
\]
每项仍为完整 \(A_i+B_iV\)，其中 \(V=t^2\)。原N2保
\(B_N(T_0,T_2)+N(T_1)\)，不能只用纯偶块删除真实 \(T_1\)。

(17)、(19)及已刊P0/E0/N0/P1/N1误差，全都通过逐项有限差幂送回原标签。特别任一原有理来源与其本图恢复值的差，分母只用原p、A、c及该图头；取共同实际分母后是这些原来源的普通倍数。这里没有实际执行新的来源构造或消元，也不把(20)理想先称为单位理想。

## 7. 与t0边界的精确关系

(12)并不意味着两头在一般t图中已经共同付款，因为 \(\Delta\) 还不为零。但它给一个保厚度的准确后继：

把(11)乘t，使用 \(f=2P_0\) 和原奇来源(3)，得到
\[
\boxed{t\in I_{3+2}+(\Gamma,J)}
\tag{21}
\]
在已付单位局部化及准确原恢复中的普通包含。

因此在共同头零面 \(\Gamma=J=0\)，原来源准确迫t0，不只是点集意义的二择。整个t0面目前仍由其双参数七真源模型继续处理，不能据(21)提前删除这个共同头零面。

若以后整个t0被普通排除，则t可由该原身份付款，(3)才会全局付出 \(\Delta=0\)，再由(11)把一般剩余图完整分成Γ或J可逆两图。本篇只给这个条件推论，不声称t0排除已经完成。

## 8. 原尺度和完成范围

本篇所有身份只在前稿同一原坐标内使用P0、真实N1/E1以及它们的普通恢复。原 \(u,\kappa,\eta\) 尺度继续保留，\(\rho^2=\kappa\) 为完整有限自由扩张；取得任何普通1时仍取基 \(1,\rho\) 的常数系数下降，不选根。

新增完成的是(11)的显式普通常数证书、整个Delta0的两头覆盖与两张线性原恢复，以及(21)的共同头边界。两个单头不被单独付款；t0、九个偶来源的一般相容性和整个3+2仍待原来源继续。
