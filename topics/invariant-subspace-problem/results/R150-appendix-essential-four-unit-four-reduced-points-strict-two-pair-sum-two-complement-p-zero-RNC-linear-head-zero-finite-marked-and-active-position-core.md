# R150：严格总和二 p=0 的 RNC 线性头共同零面、固定 K 两 jet 与有限 marked 位置核心

性质：完整纯数学后继；数学程序、导入、AST、试算和新的 FIRST 均为零。
本篇的模 7 运算均是纸面有限展开，不是程序试点。

## 1. 原范围与准确新结论

只沿严格总和二、唯一 2+2 四邻的一个 Ui=2m 互补分量。
继续在准确闭面 I+(p) 上工作。
4241 已使同图 q 成为普通单位；本篇不迁移这个单位到 p 非零图。

直接原来源：

- 4241 整三低 P 退化厚层普通排除，
  blob 377107bbb334f849eebc8c38585b20fcf6058bda。
- 4244 [完整 rest pencil 与纯位置必要式](R150-appendix-essential-four-unit-four-reduced-points-strict-two-pair-sum-two-complement-p-zero-rest-pencil-full-recovery-and-pure-position-constraint.md)。
- 全图 primitive 方向、首一二次与完整 28 行输入，
  blob 34b024c86cb373e0cbcdb7ea25cc081ae8c879b3，
  21801 B / 849 换行，SHA256
  36d1a0742ee4adf5aab0c85094b6f1a9ae1a3de8f075b7565e637fa0e24166a1。
- 4232 [全四真实 Hankel 方向子式的 ordinary 单位](R150-appendix-essential-four-unit-four-reduced-points-strict-two-pair-sum-two-complement-complete-four-Hankel-unit-and-all-primitive-last-query-recovery.md)，
  blob 2e96199747c5db7c82dbae1b6ca18d0eb157e61c。
  使用的是 run46623813759/job142560176752 已完整成功的实际四源单位身份，
  不重跑其源码或输入。

沿上述全图二次稿，实际 i 列为
$$
W(Z)=A+ZB,\qquad Z=c_\xi\chi,
$$
$$
Q_Z(Z)=Z^2+\alpha Z+\beta,
$$
且十个真实 RNC 有字面式
$$
R_{ab}(Z):=Q_{ab}(A+ZB)
=Q_{ab}(B)Q_Z(Z)+\ell_{ab}Z+c_{ab},
\quad 0\le a<b\le4.
\tag{1}
$$
这里
$$
Q_{ab}(W)=W_aW_{b+1}-W_{a+1}W_b.
$$
QZ 与四个原 i-RNC 的 ordinary 来源已在父稿全保。

本篇只研究新的准确共同头面
$$
\mathfrak L=(\ell_{ab}:a<b),\qquad
J=I+(p)+\mathfrak L.
\tag{2}
$$
这不是 4241 已排除的 (p²,pq,q²-tp)，也不是旧 JPhi。
不先假定某一个 ell_ab 是单位。
在两张原图上，mathfrakL 先按各自实际的 (1) 定义；
不因同名就把两个未回费的头理想认定相等。
第 9 节直接将第二图的真实方向送回同一固定 K 两 jet 线，
所以两图的必要式都具有各自原来源。

新增结论为：

1. 全部四个三阶 Hankel 子式 H(B) 普通属于 J；
2. J 上 d1、xi、g(xi)、k3、cxi 都有条件 ordinary 逆；
3. 一个固定 6×6 Sylvester 行列式 Rpos(w) 是 J 的非零纯单位置成员，
   次数至多 81；
4. 另一个真实首一三次恢复几何两 jet 的斜率 nu；
5. 因而投影到 (w,nu) 的完整常数核心维数至多 243。

最后一条只计 (w,nu)。
它不计 rho、rest 三点、权、幅度、自由 gamma_w 或原物理图的总维数。
全部 28 真实余式，包括原 EZ 的 FbarZ，仍须共同施加。

## 2. 实际方向及未付的头

两原图参数 xi 分别是 w、sigma，固定帧为
$$
M_0(w)=
\begin{pmatrix}w&-1\\1&0\end{pmatrix},
\qquad
M_\infty(\sigma)=
\begin{pmatrix}1&0\\\sigma&1\end{pmatrix}.
$$
令 Kxi=S5(M)^t K0 S5(M)。
父稿已经给出
$$
B=K_\xi^{-1}(d_0e_0+d_1e_1),
$$
$$
d_0=\frac{2(tb-3qa)}{q^2},\qquad d_1=-\frac{2b}{q},
\tag{3}
$$
以及真实两个多项式对
$$
\begin{array}{c|cc}
\xi&a&b\\ \hline
w&12-6w-2w^2&w(w-2)(w+6)\\
\sigma&1+6\sigma-24\sigma^2&
\sigma(1-2\sigma)(1+6\sigma)
\end{array}.
$$
写 b=xi g，并有固定 U、V 使 Ua+Vb=1。
于是
$$
\kappa_0d_0+\kappa_1d_1=1,
\quad
\kappa_0=-qU/6,\quad
\kappa_1=-tU/6-qV/2.
\tag{4}
$$
这些都是完整多项式普通式，仅含已付 q 逆。

此时 d1、xi、g、k3、cxi 尚未付款。
它们的条件逆将在本篇第 5 节由实际旧四子式身份返回，
不是从 (3) 预先除去零头。

原 leading query 还给
$$
k^tA=2,\qquad k^tB=0,\qquad
k=K_\xi e_5,\qquad k_4=k_5=0.
\tag{5}
$$
第一式来自实际 Ui=2 的命名面及原列/幅度恢复；
第二式来自 (3) 第 5 分量。
这不是给自由 A,B 另加一个无来源的均值。
其未取商费用在第 10 节明列。

## 3. 只有 RNC 在整个辅助二次上成立

由 (1)，在 J 中实际 Z 的十个 RNC 与 QZ 都为零，ell_ab 为零。
因此
$$
c_{ab}
=R_{ab}(Z)-Q_{ab}(B)Q_Z(Z)-\ell_{ab}Z
\in J.
\tag{6}
$$
这是全部常数余式的普通来源。

现在另添一个与实际 Z 区别的虚变量 zeta，取
$$
\mathcal B=(\mathcal A/J)[\zeta]/(\zeta^2+\alpha\zeta+\beta).
\tag{7}
$$
它是系数底环上的真正自由二元代数。
由 (1)、(6)，
$$
Q_{ab}(A+\zeta B)=0\quad\text{在 }\mathcal B.
\tag{8}
$$
同时 (5) 给
$$
k^t(A+\zeta B)=2.
\tag{9}
$$

这里没有把其余 P/H/mean 或 FbarZ 换成 zeta 后设为零。
那些原来源只约束实际 Z。
本节对整个辅助二次使用的只有 (8)、(9)。
因此没有增添一个未获得的共轭物理来源。

### 3.1 在整个辅助二次上付款 W0

写 W=A+zeta B。
标准 Veronese 单项式移动给
$$
W_j^5-W_0^{5-j}W_5^j
\in (Q_{ab}(W)),\qquad 0\le j\le4.
\tag{10}
$$
具体每一步仍用
Wa Wb=W(a-1) W(b+1)-Q(a-1,b)，
所以全部乘子都是有限整系数多项式。

因 k5=0，由 (9)
$$
2=\sum_{j=0}^4k_jW_j.
$$
展开其 21 次幂。
五个指标中，每个次数 21 单项式必含某个 Wj^5。
用 (10) 代入，每项都含 W0。
因此有实际有限多项式 T、T_ab 使
$$
2^{21}=W_0T+\sum T_{ab}Q_{ab}(W).
\tag{11}
$$
若保留 (9) 的独立误差，先用 21 次差幂返回其完整乘子。
于是 W0 在整个辅助代数中有明确逆 T/2^21。

这不反 W0 的未知范数，也不是只使用实际选定根上的 Gamma_i 逆。
两个根相交、判别式为零或整个底环有 nil 时，(11) 仍成立。

### 3.2 一个全二阶递推

定义
$$
X=W_1W_0^{-1}=r+s\zeta
\quad\text{在 }\mathcal B,
\tag{12}
$$
其中逆严格采用 (11)，然后作首一余式。
由 Q0b(W)=0，依次得到
$$
W_j=W_0X^j,\qquad j=0,\ldots,5.
\tag{13}
$$
每一步乘回 W0 的费用仍是 (11) 和四个原 RNC。

置
$$
S_X=2r-\alpha s,\qquad
P_X=r^2-\alpha rs+\beta s^2.
$$
有字面式
$$
X^2-S_XX+P_X=s^2(\zeta^2+\alpha\zeta+\beta).
\tag{14}
$$
所以
$$
W_{j+2}-S_XW_{j+1}+P_XW_j=0,
\qquad j=0,1,2,3.
$$
对首一二次余式取 zeta 系数，得到
$$
\boxed{B_{j+2}-S_XB_{j+1}+P_XB_j\in J.}
\tag{15}
$$
这是基底上的普通成员。
取系数前所有首一商和原 (6)、(8)、(11) 标签均保留。

因此 Hankel 矩阵
$$
\mathscr H(B)=
\begin{pmatrix}
B_0&B_1&B_2&B_3\\
B_1&B_2&B_3&B_4\\
B_2&B_3&B_4&B_5
\end{pmatrix}
$$
的第三行减去 SX 倍第二行、再加 PX 倍第一行后，
四个条目均属于 J。
沿第三行展开每个 3×3 行列式，便得
$$
\boxed{\det\mathscr H(B)_I\in J,\qquad I=012,013,023,123.}
\tag{16}
$$
没有反二次判别式、r、s 或某个 Hankel 子式。

## 4. 全部 Sym5 运输的普通形式

对任意 2×2 矩阵 M，真实对称幂满足
$$
\mathscr H(S_5(M)V)
=S_2(M)\mathscr H(V)S_3(M)^t.
\tag{17}
$$
这是关于 V 和 M 条目的字面多项式恒等式。
可先在 V=v(T) 上逐项核，
再由六个 T 系数得到对任意 V 的线性身份。

本篇两个 M 都有行列式 1。
S2、S3 的行列式分别是 det(M)^3、det(M)^6，也都是 1。
所以 Cauchy–Binet 及逆矩阵给四个三阶子式理想的普通双向运输；
不反一个未知位置量。

在第一图，S5(M0)^(-t) 的两个实际多项式像为
$$
e_0\longmapsto-(T-w)^5,\qquad
e_1\longmapsto(T-w)^4.
\tag{18}
$$
故
$$
S_5(M_0)B
=K_0^{-1}\operatorname{coef}
\left[d_1(T-w)^4-d_0(T-w)^5\right].
\tag{19}
$$
这两个符号由
Tnew^5 f(w-1/Tnew) 的实际变换固定。

在第二图，相应像为
$$
e_0\longmapsto(1-\sigma T)^5,\qquad
e_1\longmapsto T(1-\sigma T)^4.
\tag{20}
$$
这些实际双列将与第 5 节旧四源付款一起覆盖整个 marked P1。

## 5. 旧四 Hankel 单位付 d1，保两个端点及全部厚层

记
$$
B^{(0)}_\xi=K_\xi^{-1}e_0,\qquad
B^{(1)}_\xi=K_\xi^{-1}e_1.
$$
4232 的实际全部四源返回及其真实 Sym 运输给
$$
1=\sum_I \tau_I^\xi\det\mathscr H(B^{(0)}_\xi)_I.
\tag{21}
$$
这是 4232 的同一全图结论，不是把别的物理 Gram 秩付款移来。

由 B=d0 B^(0)+d1 B^(1)，每个三次子式有字面有限差
$$
M_I(B)=d_0^3M_I(B^{(0)})+d_1D_I.
\tag{22}
$$
DI 由三列逐次替换构造，保全部混合项。

利用 (4) 的三次展开与 (21)、(22)，有完整普通式
$$
1=\sum_I\kappa_0^3\tau_I^\xi M_I(B)+d_1V_\xi,
\tag{23}
$$
其中
$$
V_\xi=
3\kappa_0^2\kappa_1d_0^2
+3\kappa_0\kappa_1^2d_0d_1+\kappa_1^3d_1^2
-\kappa_0^3\sum_I\tau_I^\xi D_I.
\tag{24}
$$
在 J 中，(16) 因而给
$$
\boxed{d_1V_\xi=1.}
\tag{25}
$$
这才是 d1 的条件 ordinary 付款。

再用 d1=-2xi g/q，得到 xi、g 的实际条件逆，
从而 k3=xi²g 和 cxi=xi^5g²也成为 J 上的单位。
例如 xi 的逆为 -2g Vxi/q；
原正乘误差直接由 (23) 返回。

因此该共同头面没有遗留的 xi=0 或 g=0 层，
也没有只在几何点上删去这些层。
若实际保留 J 加这些元素的任意给定幂，
(23) 的有限几何和同样给 ordinary 1。

特别是两个 primitive 图都落在真实重叠 w sigma=1。
这只是新条件面 J 的付款，不迁到整个 p0 图。

## 6. 一个固定的纯 w Sylvester 多项式

先在第一图定义完整两 jet 线
$$
V(w;\nu)=
K_0^{-1}\operatorname{coef}\left[(T-w)^4-\nu(T-w)^5\right].
$$
取固定两源
$$
m_0(w,\nu)=\det\mathscr H(V)_{012},
\qquad
m_2(w,\nu)=\det\mathscr H(V)_{023}.
\tag{26}
$$
二者对 nu 至多三次。
不因某一纤维降度而改变定义或删源。

将它们按固定三次齐次化为
$$
\widehat m_j(w;x,y)=y^3m_j(w,x/y),\qquad j=0,2.
$$
定义固定 6×6 矩阵 S(w)：
前三列分别为 x²、xy、y² 乘 mhat0，
后三列为相同三个单项式乘 mhat2，
行基固定为 x5,x4y,...,y5。
令
$$
\boxed{\mathcal R(w)=\det S(w).}
\tag{27}
$$
全部系数在 QQ[w] 中，只含 K0^-1 的固定有理分母。
本篇没有执行或展开 S 的行列式。

伴随矩阵给完整 ordinary 系数，特别是
$$
\mathcal R(w)x^5=A_0\widehat m_0+A_2\widehat m_2,
$$
$$
\mathcal R(w)y^5=B_0\widehat m_0+B_2\widehat m_2,
\tag{28}
$$
其中四个乘子对 x,y 齐次二次。
这同时保射影斜率的无穷端，不能只用一个有限 nu 的除法代替 (28)。

在实际第一图取 x=d0,y=d1。
由 (19)、(17)、(16)，两 mhat 原值均普通属于 J。
再将
$$
1=(\kappa_0d_0+\kappa_1d_1)^9
$$
作完整二项展开：
每项必含 d0^5 或 d1^5。
逐项代入 (28)，得到
$$
\boxed{\mathcal R(w)\in J.}
\tag{29}
$$
这一步不需要另外除 d0 或 d1。

### 6.1 可复核的次数界

(T-w)^4 的每个系数对 w 次数至多 4，
(T-w)^5 的次数至多 5。
所以 m_j 的 nu^r 系数对 w 次数至多
$$
4(3-r)+5r=12+r.
$$
在 S 的每个行列式单项中，六个系数的 r 之和恰为 9：
输出次数 0+...+5=15，减去两组输入平移 0+1+2 共 6。
故
$$
\boxed{\deg_w\mathcal R\le6\cdot12+9=81.}
\tag{30}
$$
这是固定原三次矩阵的计数，不是假设一般纤维不降度。

## 7. 原 K、全部有限系数与模 7 非零见证

K0 的分母及逆分母只含 2、5，所以都在 Z_(7) 中可用。
在 w=1，模 7 有
$$
(T-1)^4=(1,3,6,3,1,0),
$$
$$
(T-1)^5=(6,5,4,3,2,1)
$$
的升幂系数。
因此真实查询输入为
$$
f=(1+\nu,\ 3+2\nu,\ 6+3\nu,\ 3+4\nu,\ 1+5\nu,\ 6\nu).
$$
实际 K0 逆给
$$
\boxed{
V=(1+5\nu,\ 6+3\nu,\ 3,\ 3+5\nu,\ 2+6\nu,\ 2+\nu).}
\tag{31}
$$
完整六行乘回可直接读为
$$
\begin{array}{c|c}
\text{Kbar0 行作用}&\text{结果}\\ \hline
5V_4+6V_5&1+\nu\\
3V_3+5V_4+6V_5&3+2\nu\\
5V_2+3V_3+5V_4&6+3\nu\\
3V_1+3V_2+6V_3&3+4\nu\\
5(V_0+V_1+V_2)&1+5\nu\\
6(V_0+V_1)&6\nu
\end{array}.
\tag{32}
$$
这里不是自由取一个 Hankel 表。

由 (31) 的两个原 3×3 行列式，逐项手展得
$$
m_0=3\nu^3+2\nu^2+3\nu+6,
\qquad
m_2=5\nu^3+3\nu^2+\nu.
\tag{33}
$$
令 R2=nu²+5nu+2，L=3nu+2，则三条完整短除为
$$
R_2=5m_0-3m_2,
$$
$$
m_2=(5\nu+6)R_2+L,
\qquad
R_2=(5\nu+3)L+3.
\tag{34}
$$
等价的普通常数身份是
$$
\boxed{
1=(2\nu^2+5\nu+6)m_0+(3\nu^2+1)m_2
\quad\pmod7.}
\tag{35}
$$
两条真实三次的最高头分别为 3、5，均保持非零。

因此固定六阶矩阵 S(1) 在 F7 可逆：
若 A m0+B m2=0 且 deg A,deg B<3，
互素性迫 m0 整除 B，而 deg m0=3，故 B=0，再 A=0。
这证明原方阵核为零，而不是只检查有限几个 nu 值。
保持的三次头也排除了射影 nu 无穷端的度数遗漏。

由 (32)–(35) 和分母在 7 整环中可用，
$$
\boxed{\mathcal R(1)\ne0\text{ in QQ},\qquad \mathcal R\not\equiv0.}
\tag{36}
$$
本篇只用手算模 7 证一个新定义的 ordinary 必要式非零。
没有从该点推任何原物理解存在或全图排空。

在 w=0、nu=1/5，真实输入
T4-T5/5=K0 v(0)/5，
故 V=v(0)/5，两个子式都为零。
所以 R(0)=0，R 实际不是非零常数。
这个不物理的 w=0 根没有被从定义中删去；
第 5 节另有真实条件单位付款。

## 8. 全部四源给斜率首一三次

在共同头面，由 (25) 定义真实
$$
\nu=d_0/d_1.
\tag{37}
$$
其逆仅用 (23) 的原条件来源。

4232 在有限图实际已经返回
$$
1=\sum_I c_I(w)h_I(w),\qquad
h_I(w)=\det\mathscr H\left(K_0^{-1}\operatorname{coef}(T-w)^5\right)_I.
\tag{38}
$$
全部四个原标签都保留，即使两个实际乘子为零。
它们的精确定义、唯一运行和完整回乘身份见 4232；
本篇不再生成或验证一次旧目标。

令 mI 是 (26) 的全部四个三次子式。
其 nu³ 头为 -hI。
所以
$$
\boxed{\Phi(w,\nu)=-\sum_Ic_I(w)m_I(w,\nu)}
\tag{39}
$$
是一个真正首一三次，并且 Phi 属于 J。
准确地，d1³·mI(w,nu) 是 (19) 的真实方向子式，
经 (17) 普通返回 (16)。
再用 (25) 的三次有限乘回，而不是新取一个范数逆，
即可将每条 mI 返 J。
没有反任何单独最高头或某个子式。

将 R 的非零最高有理系数归一为 1，记其次数 D。
(30)、(36) 及 R(0)=0 给
$$
1\le D\le81.
$$
完整初始常数核心
$$
\mathbb Q[w,\nu]/(\mathcal R^{\rm monic}(w),\Phi(w,\nu))
\tag{40}
$$
是逐次首一的自由 QQ 模，维数恰 3D。
其全部原重数、全部根和所有 nil 都在内。

任何实际旧支撑局部化或增加其余原来源只会得到它的商或 Artin 局部化，
不会增加这个 (w,nu) 投影核心的总维数。
因此准确的界是
$$
\boxed{\dim_{\mathbb Q}(\text{完整 }(w,\nu)\text{ 核心})\le243.}
\tag{41}
$$
这不声称保留 rho 或所有实际位置已经有限。

实际斜率仍必须满足
$$
\nu=\frac{3a(w)}{b(w)}-\frac tq,
\qquad
\boxed{\rho+3b_1=\frac{6a(w)}{b(w)}-2\nu.}
\tag{42}
$$
第二式使用父稿真实 t/q=(rho+3b1)/2。
b1 是真实 rest 查询系数，不是新自由参数。
全部旧 q、t、rho、b1 定义差保留；不把 (42) 丢掉后只研究抽象核心。

## 9. 第二 primitive 图与全厚度

在第二图，(20) 的真实原查询是
$$
d_0(1-\sigma T)^5+d_1T(1-\sigma T)^4.
$$
由第 5 节，sigma 和 d1 都已在 J 上 ordinary 付款。
令 w=1/sigma，字面展开为
$$
\sigma^3d_1(T-w)^4
+\sigma^4(d_1-\sigma d_0)(T-w)^5.
\tag{43}
$$
因此第一图的两齐次斜率可取
$$
x=\sigma^5d_0-\sigma^4d_1,\qquad
y=\sigma^3d_1,
$$
其有限 nu 为
$$
\boxed{\nu_0=\sigma^2\nu_\infty-\sigma.}
\tag{44}
$$
全部因子只在已证明的同一条件面 J 上取逆；
每个逆误差按 (23) 保留。

将 (28) 的两齐次伴随式代 (43)，并以真实 Sym5/Cauchy–Binet 返回，
得到同一 R(w)。
乘适当 sigma 正幂，也可把它写成第二图的完整纯 sigma 多项式。
两端 xi=0 已由 (23) 普通排除，故没有遗漏任一 marked 无穷层。

本篇主要结论是完整普通成员
$$
\mathcal R(w)\in I+(p)+\mathfrak L.
$$
若后继使用联合厚层 mathfrakL^N，
不允许把它先换成 mathfrakL=0。
固定本篇实际返回
$$
\mathcal R=J_0+pA+\sum U_{ab}\ell_{ab},
\qquad J_0\in I,
$$
其 N 次有限多项式差给
$$
\boxed{\mathcal R(w)^N\in I+(p)+\mathfrak L^N.}
\tag{45}
$$
每个多项式乘子由有限多项展开保留，原重数不减少。
这里 N 是后继明确给定的厚度，不是本篇私自挑选的新目标。

## 10. 原物理费用和双向范围

本篇所用新增成员只有：

- (6) 的实际 RNC 常数余式；
- 虚变量二次的首一商与两个线性投影；
- (11) 的 21 次内容返回；
- (14) 的整二次身份及四条递推；
- (17) 的真实 Sym5/Cauchy–Binet；
- 已实际返回的 4232 四源身份；
- 固定 Sylvester 伴随与九次二项展开；
- 最终常数 R 的固定非零有理归一。

没有新增外部均值，也没有对整个辅助二次额外施加实际 P/H/mean。

若 k、A、B、K 或 q 原来独立，
记
$$
\epsilon_A=k^tA-2,\qquad \epsilon_B=k^tB.
$$
(9) 的差是 epsilonA+zeta epsilonB。
epsilonB 由原 KB-d0e0-d1e1 的第 5 分量，
epsilonA 由实际 Ui=2、原 i 列、Z/cxi/chi 及幅度定义返回。
(11) 中 21 次差幂保留两项及它们全部混合幂。

若原 RNC 尚只保四式，则使用实际 Gamma_i 原逆与
$$
W_0Q_{ab}(W)=W_aQ_{0b}(W)-W_bQ_{0a}(W)
$$
得到十式。
这一步仅发生在实际原列的来源回填；
辅助二次 W0 的逆则独立由 (11) 构造，不借某一根的 Gamma_i。

(13) 的每一步乘回 W0，保 (11) 完整误差。
(14) 不反判别式。
(15) 取首一余式的 zeta 系数是自由二元模的真实线性投影，
所有余商的两个系数均有 (6)、原定义和 ell 的普通标签。
不是把实际一条 r0+r1Z=0 拆成两个来源。

(19)、(20) 的逆矩阵费用可明确写为
$$
K_0(SB)-S^{-t}(d_0e_0+d_1e_1)
=S^{-t}E_K+\bigl(K_0S-S^{-t}K_\xi\bigr)B.
\tag{46}
$$
后一项是原 Kxi-S^tK0S 的实际定义差。
完整 Hankel 行列式差沿三列逐项替换保留全部项，
不只线性化数值矩阵。

原 q 条件逆最终仍按 4241
1=J+A p²+Bpq+C(q²-tp) 返回；
本篇新 d1、xi、g 条件逆按 (23) 返回。
没有任何未知 norm 分母付款。

全 P/H/四 mean 的尺度、epsilon_m、Gamma、Ev、半权误差以及自项平方，
都保父稿 849 行的完整 (50)–(53)；
它们不因为本篇只用 RNC 推位置成员就从实际输入中删除。
父稿的 FbarZ 仍是第 28 行。

## 11. 下一实际相容的边界

本篇给出一个完整的原条件面结论，
不只是某一个点的两个三次互素：

- 在真实十 RNC 线性头共同零的整面上，
  方向的四个三阶 Hankel 子式有原普通来源；
- 旧四方向单位使两个 primitive 端点与 d1 零面普通排除；
- 固定 Rpos 与首一 Phi 保所有位置根和重数，
  给 (w,nu) 核心至多 243；
- rho+3b1 的实际关系与全部 28 同点来源继续保留。

在某一个 ell_ab 开图上，则只可按其真实余式恢复
Z=-cab/ell_ab，并保这个逆的原开图范围。
不把所有 ell_ab 共同零面排除；
本篇也没有付款它们的全图单位理想。

因此后继有具体两类输入：
线性头开图的真实 Z 恢复，以及本篇完整有限 (w,nu) 核心上的整共同头面。
它们都必须继续与实际 rest 三点、rho、权、完整 P/H、四 mean 和支撑共同使用。

## 12. 实际 i 点的整个二次恢复与至多 486 的位置投影

本节是同一共同头面的实际几何加强。
原 (41) 的 243 仍只计 (w,nu)；
下面把一个真实活动点加入，其他三个位置、rho、权及原尺度仍不计。

### 12.1 十个方向二次付 DeltaB

沿第 3 节实际构造的 SX、PX，令
$$
h_j=B_{j+2}-S_XB_{j+1}+P_XB_j,\quad j=0,1,2,3,
$$
$$
\Delta_B=B_0B_2-B_1^2=Q_{01}(B).
\tag{47}
$$
全部 hj 已有 J 的普通来源。

定义整多项式
$$
U_0=0,\quad U_1=1,\qquad U_{r+1}=S_XU_r-P_XU_{r-1}.
$$
将列 Cj=(Bj,B(j+1))^t 写成
$$
C_{j+1}=
\begin{pmatrix}0&1\\-P_X&S_X\end{pmatrix}C_j
+\binom0{h_j}.
$$
有限迭代并逐列展开两阶行列式，得到
$$
Q_{ab}(B)
=P_X^aU_{b-a}(S_X,P_X)\Delta_B
+\sum_{j=0}^3D_{abj}h_j.
\tag{48}
$$
其中所有 D 都是有限多项式；
不反 PX，不排除 PX=0 的任何厚层。
这也保第 0 列递推的误差，
因为 det(C0,MC0)=DeltaB-B0 h0。

父稿的全图 primitive 方向已给完整字面恒等式
$$
1=\sum_{a<b}\Lambda_{ab}Q_{ab}(B).
$$
代 (48)，定义
$$
\Delta_B^\#=\sum_{a<b}\Lambda_{ab}P_X^aU_{b-a}.
$$
便有实际普通身份
$$
\boxed{
1=\Delta_B\Delta_B^\#
+\sum_{a<b,j}\Lambda_{ab}D_{abj}h_j.}
\tag{49}
$$
所以 DeltaB 在本条件面 J 上成为单位。
这不是从某一个非零点或自由参数范数得到的逆。

### 12.2 递推系数由方向本身恢复

前两条递推给准确式
$$
Q_{02}(B)=S_X\Delta_B+B_0h_1-B_1h_0,
$$
$$
Q_{12}(B)=P_X\Delta_B+B_1h_1-B_2h_0.
\tag{50}
$$
因而可把 SX、PX 普通恢复为
$$
S_B=\frac{Q_{02}(B)}{\Delta_B},
\qquad
P_B=\frac{Q_{12}(B)}{\Delta_B}.
\tag{51}
$$
这里分母使用 (49) 的实际逆；
(50) 以及 DeltaB·DeltaB#-1 的完整误差都保留。

注意第 3 节的 (13)、(14) 不只给 B 的 zeta 系数递推。
其常数系数也给
$$
a_j:=A_{j+2}-S_XA_{j+1}+P_XA_j\in J,
\qquad j=0,1,2,3.
\tag{52}
$$
两个投影的普通来源采用同一首一除法和相同的 (6)、(11) 标签。
不能只保 B 的递推而略去 A 的实际常数来源。

在真实 Z 处，
$$
W_2-S_XW_1+P_XW_0=a_0+Zh_0\in J.
\tag{53}
$$
令实际有限活动坐标为 xi，
Wj=Gamma_i xi^j+epsilon_j。
原 Gamma_i 是实际旧单位。
则
$$
\Gamma_i(\xi^2-S_X\xi+P_X)
=a_0+Zh_0-\epsilon_2+S_X\epsilon_1-P_X\epsilon_0.
\tag{54}
$$
再用 (50) 的两条实际差，得到
$$
\boxed{\xi^2-S_B\xi+P_B\in J.}
\tag{55}
$$
这里没有反二次判别式，没有选择一个简单根。
epsilon_j 的来源是原 i-RNC、幅度、K 与实际列恢复，
按父稿完整平方差返回。

### 12.3 只有有限位置核心中的纯分母

按第 6、8 节的真实有限斜率，定义
$$
\widetilde V(w,\nu)=S_5(M_0(w))^{-1}V(w;\nu).
$$
由 (19)、d1 的实际条件付款，
$$
B=d_1\widetilde V.
\tag{56}
$$
令
$$
\widetilde\Delta=Q_{01}(\widetilde V).
$$
那么
$$
\Delta_B=d_1^2\widetilde\Delta,
$$
$$
S_B=\frac{Q_{02}(\widetilde V)}{\widetilde\Delta},
\qquad
P_B=\frac{Q_{12}(\widetilde V)}{\widetilde\Delta}.
\tag{57}
$$
两个比值已不含 q、d1、权或原公共尺度，
只依 (w,nu)。

widetildeDelta 的逆来自已有的 (49)：
可取 d1² DeltaB#。
所有原坐标不完全恢复时的差由 (56) 的实际矩阵定义差返回。
没有因它是某个纯位置多项式，就预先把它在所有常数域上取逆。

设第 8 节的完整常数核心为
$$
A_0=\mathbb Q[w,\nu]/(\mathcal R^{\rm monic},\Phi).
$$
它是维数 3D<=243 的 Artin 代数。
其实际支持
$$
A_1=A_0[\widetilde\Delta^{-1}]
$$
仍是整个 Artin 局部化，维数不增加；
所有未被该真实单位排除的分量与原幂零厚度都保留。
不把 A1 重新叫成自由 243 元代数，不选一个 QQ 因子或根。

在 A1 上添完整首一二次
$$
\boxed{X^2-S_BX+P_B=0.}
\tag{58}
$$
所得位置环境的 QQ 维数至多
$$
\boxed{2\cdot3D\le486.}
\tag{59}
$$
物理 xi 是 X 的实际像，(54)、(55) 给其原乘子。
全部两个根、重根及底环 nil 都在 (58) 内。

### 12.4 原 i 无穷端、幅度与范围

xi 是把 marked 点送到无穷后的有限活动坐标。
在原固定坐标中，实际 i 点表示为
$$
(w\xi-1:\xi).
\tag{60}
$$
因为 M0 行列式为 1，这个齐次对是 primitive。
xi=0 正是原 i 点的无穷端，完整保留；
本篇不取 xi 逆。

实际 Ui=2 给
$$
\Gamma_i\,k_w(\xi)=2.
\tag{61}
$$
所以在保留原 k_w(xi) 支撑后，
规范幅度也按 Gamma_i=2/k_w(xi) 恢复。
这个支撑只作有限 Artin 代数上的真实局部化，
不增加 (59) 的长度。
其普通单位见证就是 (61) 和原 Gamma_i 付款。

raw 幅度还需父稿 s_act=m/gamma_w 的实际尺度；
eta³=chi 与自由 tau=gamma_w 未被固定。
其他三点、rho、权、所有其余 P/H/四 mean 以及 FbarZ 也仍须施加。

因此 (59) 的准确结论是：
本共同头面的 marked 点、几何两 jet 斜率和一个实际活动点，
具有一个完整常数位置核心，长度至多 486。
它不是整个原物理商的长度，也不宣布该面为空。
