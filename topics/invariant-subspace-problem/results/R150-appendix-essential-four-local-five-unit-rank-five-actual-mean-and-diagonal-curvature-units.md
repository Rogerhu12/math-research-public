# R150：rank H=5 单五重支撑的原点均值与对角曲率单位

日期：2026-11-30 UTC。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**完整纯证明；没有数学程序、试算或字段计算。** 本篇开始处理外均值 essential-four 归约中仍开放的 rank H=5、单个长度五单位局部块。新增结论是：原支撑点上的实际均值不为零，而且固定 K 的对角二阶系数为单位。因此支撑不能位于原参数的 0、2、−6 或无穷远。全部证明在原条件环中给普通来源，保留本精确五重支撑图内的幂零厚度。

本篇不排空整个单五重支撑，也不把不同除子分拆的交界增厚拆开。其余 rank H=5 六种单位分拆、rank H=4 余图以及普通 Hilbert ISP 继续开放。

## 1. 原有限代数与唯一合法归一

使用已刊：

- [外均值长度五代数及 rank 缺陷](R150-appendix-essential-four-outer-mean-length-five-algebra-and-rank-defects.md)，尤其 (3.1)、(3.2)、(4.1) 和完整物理方程；
- [完整原低梯度](R150-appendix-four-jet-complete-low-gradients-and-projected-quadric.md)，其中第三矩和均值张量身份不依赖支撑维数；
- [固定原 K 与完整立方 Schur 式](R150-appendix-six-mode-cubic-bell-third-moment-schur-reduction.md)。

本篇始终假设原 mean catalecticant 为三、ess(T3) 维四、mean 在其外，以及 rank H=5。单个支撑点记为 A。准确代数是
\[
\mathcal A=\mathscr R[\delta]/(\delta^5),
\]
其中 \(\mathscr R\) 为本原图的参数环，含全部原尺度和原方程。没有将一般长度五除子替换为这个单块。

原归约给同一个单位 \(L\in\mathcal A^\times\) 及非退化函数 \(\nu\)，满足 \(\nu(L^3)=1\)。置
\[
\tau(f)=\nu(L^3f),\qquad X(\delta)=u(\delta)/L(\delta).
\]
于是
\[
\tau1=1,\qquad
y=\tau X,\quad H=\frac14\tau(XX^{\mathsf T}),\quad
V=\frac18\tau(X^{\otimes3}).
\tag{1}
\]
这里 \(u\) 是原六维曲线在支撑点附近的真实齐次代表；\(L\) 的提升取原 \(\lambda^{\mathsf T}u\)，其常数项是单位。只在点附近使用其逆，不要求它在整条曲线上无零点。

原 top 值
\[
\kappa=\tau(\delta^4)
\]
为单位。可不用根式就规范化局部生成元。令
\[
\epsilon=\delta+a\delta^2+b\delta^3+c\delta^4,
\]
依次取
\[
a=-\frac{\tau\delta^3}{3\kappa},\quad
b=-\frac{\tau\delta^2+2a\tau\delta^3+a^2\kappa}{2\kappa},\quad
c=-\frac{\tau\delta+a\tau\delta^2+b\tau\delta^3}{\kappa}.
\]
这是首项为一的可逆三角换元，并且精确给
\[
\boxed{\tau1=1,\quad \tau\epsilon=\tau\epsilon^2=\tau\epsilon^3=0,
\quad \tau\epsilon^4=\kappa\in\mathscr R^\times.}
\tag{2}
\]
其形式逆 \(\delta=\delta(\epsilon)\) 逐阶只除数值常数和已付 \(\kappa\)。本篇所需阶数有限，没有引入分析收敛或新的代数根。

同时在两个物理变量使用这个相同的局部参数及原 \(L\)，定义真实对称核
\[
G(x,z)=X(x)^{\mathsf T}KX(z)=G(z,x).
\tag{3}
\]
在第一个变量按 \(x^5=0\) 取迹；第二个变量仍是实际物理曲线的形式参数，不截成四阶。特别后文的第五个物理系数来自原完整最高式，而不是从长度五代数擅自补出的矩。

固定原 K 是
\[
K=\begin{pmatrix}
0&0&0&0&5&-1\\
0&0&0&-32&5&-1\\
0&0&54&-4&5&0\\
0&-32&-4&-8&0&0\\
5&5&5&0&0&0\\
-1&-1&0&0&0&0
\end{pmatrix}.
\tag{4}
\]
原关系 \(u(z)^{\mathsf T}Ku(z)=0\) 给整个形式身份 \(G(z,z)=0\)。

## 2. 原六条 mean 给完整局部均值式

以下写
\[
d(x)=\tau_zG(x,z),\qquad
F=\frac12\tau d,\qquad
(\mathsf Df)(x)=\tau_z(G(x,z)f(z)),
\]
\[
e(x)=\tau_zG(x,z)^2.
\]
注意 \(e(x)\) 在这里表示真实行平方，和局部生成元 \(\epsilon\) 不同。定义完整 mean 元素
\[
\boxed{\mathcal E=e-2\mathsf Dd-2d^2+4Fd.}
\tag{5}
\]

为说明它确实是原来源，置
\[
Q=F^2-\frac12\tau d^2+\frac18\tau_x\tau_zG(x,z)^2.
\]
将 (1) 代入原完整六均值公式，直接得到
\[
\frac13K^{-1}\nabla_y\mathcal Q_3
=\tau_x\!\left[X(x)\left(Q-\frac14\mathcal E(x)\right)\right].
\tag{6}
\]
具体四项为 \(-F\tau(Xd)\)、\(\frac12\tau(X\mathsf Dd)\)、
\(\frac12\tau(Xd^2)\)、\(-\frac14\tau(Xe)\)，加 \(Qy\)。
这些系数由原 \(H= \tau XX^{\mathsf T}/4\)、\(V=\tau X^3/8\) 给出。

六个 \(X\) 分量张成整个五维代数，且 \(\tau\) 的乘法配对非退化。它们的实际 jet 左逆只用旧 \(L(0)\)、三角换元和 \(\kappa\) 的单位。因此 (6) 的六个原均值等价于
\(Q-\mathcal E/4=0\) 这个代数元素。又有未取商身份
\[
\tau\mathcal E
=\tau_x\tau_zG^2-4\tau d^2+8F^2=8Q.
\]
故取迹给 \(Q=0\)，进而
\[
\boxed{\mathcal E=0.}
\tag{7}
\]
这一恢复是原完整向量的普通线性组合，不是仅保某个 trace。

对任意 \(Z\in\mathcal A\)，原中心三次为
\[
P(Z)=\frac12\tau Z^3-\frac32(\tau Z)(\tau Z^2)+(\tau Z)^3.
\tag{8}
\]
原全部十六个最高系数给真实物理身份
\[
\boxed{\mathcal P(z)=P(G(\epsilon,z))=0.}
\tag{9}
\]
以 \(L(z)^{-3}\) 及可逆形式参数改写原最高多项式，只作普通有限三角系数组合；所有下面用到的
\[
P_j=[z^j]\mathcal P(z),\qquad E_j=[\epsilon^j]\mathcal E
\]
均属于同一原理想。本篇只用 \(P_0,P_1,P_2,P_4,P_5,E_0,E_2\)，其余原条件全部保留。

## 3. 同一个真实核的九个局部系数

写 \(G(x,z)=\sum g_{ij}x^iz^j\)。对称性和 \(G(z,z)=0\) 给
\[
g_{00}=g_{01}=0,\quad g_{11}=-2g_{02},\quad
g_{12}=-g_{03},\quad g_{22}=-2g_{04}-2g_{13}.
\]
简记
\[
p=g_{02},\ q=g_{03},\ h=g_{04},\ r=g_{13},\
s=g_{14},\ t=g_{24},\ w=g_{34},\ v=g_{44},
\]
并令 \(j=g_{23},k=g_{33}\)。这些全是真实核的系数，不是新自由 Gram。前五列在 \(\mathcal A\) 中恰为
\[
\begin{aligned}
T_0&=p\epsilon^2+q\epsilon^3+h\epsilon^4,\\
T_1&=-2p\epsilon-q\epsilon^2+r\epsilon^3+s\epsilon^4,\\
T_2&=p-q\epsilon-2(h+r)\epsilon^2+j\epsilon^3+t\epsilon^4,\\
T_3&=q+r\epsilon+j\epsilon^2+k\epsilon^3+w\epsilon^4,\\
T_4&=h+s\epsilon+t\epsilon^2+w\epsilon^3+v\epsilon^4.
\end{aligned}
\tag{10}
\]
所以
\[
d=T_0+\kappa T_4,\quad
d(0)=\kappa h,\quad F=\kappa h+\frac{\kappa^2v}{2}.
\tag{11}
\]
特别 \(d(0)=X(A)^{\mathsf T}Ky\) 是原支撑点上的实际均值。本篇要付的 \(h\) 正与这个原量相差旧单位。

由 (8)、(10) 不作额外假设即有
\[
\boxed{P_0=\kappa^2h\left(\kappa h^2-\frac32p^2\right).}
\tag{12}
\]

## 4. 固定 K 支付 \((p,q,h)=(1)\)，并处理无穷远

先取原有限支撑 \(A=[a:1]\)、原参数 \(\delta=t-a\)，\(u(t)=(1,t,\ldots,t^5)\)。由显示矩阵 (4) 直接乘出
\[
\boxed{
u(a)^{\mathsf T}Ku(a+\delta)
=\delta^2\{f(a)+q_0(a)\delta+5\delta^2-(a+1)\delta^3\},
}
\tag{13}
\]
其中
\[
f(a)=a^2(a-2)(a+6),\qquad
q_0(a)=2a(a^2+3a-6).
\]
式 (13) 是固定普通多项式身份，不涉及一次数学程序。

令 \(L_0=L(A)\)，并写相同的规范参数及真实单位倒数
\[
\delta(x)=x+v_2x^2+v_3x^3+O(x^4),\qquad
\frac{L_0}{L(\delta(x))}=1+r_1x+r_2x^2+O(x^3).
\]
在 (13) 中代入，准确得到
\[
p=L_0^{-2}f(a),\quad
q=L_0^{-2}\{q_0+(2v_2+r_1)f\},
\]
\[
h=L_0^{-2}\{5+(3v_2+r_1)q_0+
(v_2^2+2v_3+2v_2r_1+r_2)f\}.
\]
因此存在显示的普通单位返回
\[
\boxed{
h-(3v_2+r_1)q-
(-5v_2^2+2v_3-3v_2r_1+r_2-r_1^2)p
=\frac5{L_0^2}.}
\tag{14}
\]
尤其 \((p,q,h)=(1)\)。不能单独从这个三元关系倒掉 \(p\) 或 \(q\)。

原 \(A=\infty=[1:0]\) 则用 \(\delta=Y/X\)，
\(u_\infty(\delta)=(\delta^5,\delta^4,\ldots,1)\)。
同一个 K 给
\[
u_\infty(0)^{\mathsf T}Ku_\infty(\delta)=-\delta^4-\delta^5.
\]
首项为一的规范换元和 \(L_0\) 单位不改变最低项，所以
\[
p=q=0,\qquad h=-L_0^{-2}\in\mathscr R^\times.
\]
由 (12)，\(P_0=\kappa^3h^3\) 是单位，故整个精确无穷远支撑图已排空，包括其原厚度。下面只须在有限图证明 \(h\) 为单位。

## 5. 整个 \(h=0\) 面上，\(p^4\) 有普通原来源

本节取精确商 \(h=0\)，不取根理想。由 (10) 和 (5)、(8) 得
\[
\boxed{\begin{aligned}
P_1&=-\frac32\kappa^2p^2s,\\
P_2&=6\kappa p^3+9\kappa^2pqs-\frac32\kappa^2p^2t,\\
E_0&=-\kappa p^2-2\kappa^2(pt+qs).
\end{aligned}}
\tag{15}
\]
例如 \(\tau T_0^2=\kappa p^2\)、\(\tau(T_0T_1)=-3\kappa pq\)；
\(E_0\) 由
\[
(\mathsf Dd)(0)=\kappa p^2+\kappa^2(pt+qs+h^2)
\]
及 (11) 给出，最后才令 \(h=0\)。因此没有把未付的 \(s,t,q\) 删除。

三式有完整普通组合
\[
\boxed{
pP_2-\frac34p^2E_0+7qP_1=\frac{27}{4}\kappa p^4
\qquad\bmod(h).}
\tag{16}
\]
所有被省略的 \(h\) 差均为相应有限多项式除以 \(h\) 的差商；未除 \(p\)。
若原全理想记为 \(I\)，(16) 精确给
\[
p^4\in I+(h).
\tag{17}
\]

## 6. \(p=h=0\) 的整个余面由原第五最高系数排除

现在只加 \(p=h=0\)。式 (14) 先支付 \(q\) 为单位；它的 inverse 来自同一显示普通关系，未删任何余点。

(15) 的 \(E_0=-2\kappa^2qs\) 给 \(s=0\) 于这个原商。于是 \(G(x,z)\) 最低的总次数为三，其完整三次齐次部分是
\[
\boxed{G_3(x,z)=q(x-z)^2(x+z).}
\tag{18}
\]
这是由 \(g_{03}=q,g_{12}=-q\) 及对称性给出的真实最低项。

在 \(p=h=s=0\) 商中，
\[
\boxed{P_4=\frac32\kappa^2q^2t.}
\tag{19}
\]
说明：\(\tau G\) 的前两系数为零，第二系数为 \(\kappa t\)；
\(\tau G^2\) 的前两系数为零，第二系数为 \(-\kappa q^2\)。
而 \([\!x^4z^4\!]G^3=0\)，因为三个因子的总次数至少九。
\((\tau G)^3\) 的次数也至少六。所以 (8) 的第四系数正是 (19)。
由旧单位 \(\kappa,q\)，原 \(P_4\) 支付 \(t=0\)。

继续在这个准确原商中，\(d\) 的最低项是
\[
d=(q+\kappa w)\epsilon^3+\kappa v\epsilon^4.
\]
故
\[
\boxed{E_2=\kappa q^2+2\kappa^2qw.}
\tag{20}
\]
其中 \(e_2=-\kappa q^2\)，
\((\mathsf Dd)_2=-\kappa q(q+\kappa w)\)，
\(d^2\) 与 \(4Fd\) 的第二系数都为零。

原最高式的**第五**系数仍必须使用；它没有从有限代数任意延拓。
由 (18)，
\[
[x^4z^5]G^3=q^3[x^4z^5](x-z)^6(x+z)^3=-6q^3.
\]
这个整数系数可直接写为 \(-6+45-60+15=-6\)。
任何总次数更高的核项都不贡献总次数九。由 (2)，
\[
[z^5]\frac12\tau G^3=-3\kappa q^3.
\]
另一方面，\(\tau G\) 的第三系数是 \(q+\kappa w\)，
\(\tau G^2\) 的第二系数是 \(-\kappa q^2\)，其更低项已为零。因此
\[
\boxed{
P_5=\frac32\kappa q^2(\kappa w-q).}
\tag{21}
\]
再作一个普通原组合，
\[
\boxed{
P_5-\frac34qE_2=-\frac94\kappa q^3.}
\tag{22}
\]
右端是已经支付的单位。这在整个 \(p=h=0\) 原商中返 \(1\)，没有经过几何约化。式 (15)、(19) 的 \(s,t\) 恢复误差均用有限差商回填，故
\[
\boxed{1\in I+(h,p).}
\tag{23}
\]

## 7. 不丢 \(p\) 的幂零厚度：有限几何级数合成

令 \(J=I+(h)\)。由 (17)，\(p^4\in J\)；由 (23)，可写
\(1=U+pV\)，其中 \(U\in J\)，\(V\) 是前节普通来源给出的环元素。
于是固定有限身份
\[
\boxed{
1=(1-pV)(1+pV+p^2V^2+p^3V^3)+p^4V^4
}
\tag{24}
\]
把 \(1\) 直接送进 \(J\)。这里 \(1-pV=U\in J\)，后项也由 (17) 返回。
因此整个 \(h=0\) 面普通排空，且
\[
\boxed{h\in(\mathscr R/I)^\times.}
\tag{25}
\]
特别没有从 \(p^4=0\) 错推 \(p=0\)；(24) 正是所需的幂零运输。

再由原 \(P_0=0\) 和 (12)，现在才可用新付的 \(h\) 得
\[
\boxed{\kappa h^2=\frac32p^2,\qquad
p^{-1}=\frac{3p}{2\kappa h^2}.}
\tag{26}
\]
所以 \(p\) 也是原单位。由 (11)，原实际均值
\[
X(A)^{\mathsf T}Ky=\kappa h
\]
为单位；乘回 \(L(A)\) 也给原 \(u(A)^{\mathsf T}Ky\) 为单位。

有限图中的 \(p=L_0^{-2}a^2(a-2)(a+6)\) 再支付
\[
\boxed{a,\ a-2,\ a+6\text{ 都为单位。}}
\tag{27}
\]
加上第4节的无穷远排除，这完整关闭了支撑点
\(0,2,-6,\infty\) 及原点均值为零的全部精确单五重支撑图。

## 8. 后继可用的一个原第一阶恢复及准确边界

同一直接展开在未令 \(h=0\) 时给
\[
P_1=\frac32\kappa^2\{(2\kappa h^2-p^2)s+6hpq\}.
\]
因此有准确普通身份
\[
\boxed{
P_1-\frac{3s}{h}P_0
=3\kappa^2p(ps+3hq).}
\tag{28}
\]
仅在 (25)–(26) 已付款后，(28) 恢复
\[
s=-3hq/p
\]
并保其显示的原误差。这里未支付 \(q\) 在整个单五重图的逆；第6节中的 \(q\) inverse 只用于 \(p=h=0\) 的排空论证，不可搬到余图。

本篇给出的是 rank H=5 单五重单位块的一组新原单位及特殊位置排除。余图仍须保整个真实 \(L,\tau,K\)、全部物理最高及二阶梯度、六 mean、rank 和 essential 条件。没有以一个自由 Gram、自由 Taylor 核或单独必要最高系数替代它们。其它六种 rank H=5 分拆以及整个 Bell 非零问题仍开。

全部显示式仅是固定有限乘法、系数比较、三角换元和有限差幂合成；没有执行任何数学程序，也没有续算 rank H=4 的已冻输入。
