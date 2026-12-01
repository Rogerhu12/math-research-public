# R150：严格总和二平移 polar 零面的真实均值两二次分拆、普通 CRT 及第一整支排除

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root（AI-assisted）。
日期：2026-12-01（UTC）。
性质：完整纯推导；数学程序、导入、AST、pilot、FIRST 均为零。

## 1. 同一个原闭面，不改变真实尺度

本篇只继续
[4256：平移 polar 零面、真实边头单位与首一四次 Gram 比值输入](R150-appendix-essential-four-unit-four-reduced-points-strict-two-pair-sum-two-common-RNC-head-translation-polar-zero-edge-head-unit-and-monic-four-Gram-ratio-input.md)，
完整源 blob 22c5227142df52c9fcbc4f4a33543fd3d60211be，
19566 B /700 换行，SHA256
e9ab797d554eebd2db969a7b5d776d50381f7ffb0939098d2412c314d740f80f。

原理想仍是严格总和二、指定 i 的 Ui=2m 补面、准确 p=0、
十个真实 RNC 线性头共同零的 J，再加
$$
J_0=C_N(\mathbf1,U)=0.
$$
记这个完整理想为 I0。
CN 是未除二的交叉项。
它含全部原 P/H、四 mean、K/Gamma/查询/幅度、自项定义、
父稿 28 条真实余式及 FbarZ；不是一个自由 Gram 方程组。

4256 已普通支付 Ji、delta、k，并恢复 Li=0、a1=0。
使用
$$
\delta=2J_i/\alpha=d_i-2F,\qquad
\widetilde G=G/\delta,\quad f=F/\delta,\quad
\widetilde\chi=\chi/\delta^3,\quad z=f+1.
\tag{1}
$$
本篇计算的 G/D/d/F 均先取这个实际比值矩阵，故 F=f。
原物理矩阵仍是 delta G；原 K、Gamma、eta、tau0 都不重新归一。
所有 (1) 的定义差按第 10 节返回。

本篇新增同一点上的四件事：

- 全四 mean 的加权迹精确成为两个 f 二次的乘积；
- 同一个原 i 节点 P/H 普通排除这两二次的共同零层，
  因而给完整含 nil 的 CRT；
- 在第一支上，原加权 mean tau(U E) 支付一个系数头，
  恢复 f，并给一个头为 20160 的纯权六次；
- 同一个原节点 SN 再给纯权九次，固定十五阶伴随普通返回 1，
  关闭第一支的整个厚层，第二支仍完整保留。

不称第二支为空，不迁单位到 J0 开图，也不把这个比值结论
当作原全部位置或未列矩阵轨道的维数结论。第一支的普通排除在第 12 节给出。

## 2. 旧单位和真实四函数基

沿 4256 记
$$
t=U_b,\quad d_t=2t-1,\quad h=t-2,\quad
B=t^2(t+1),\quad s=1-2\alpha.
$$
置
$$
\omega=\alpha/s,\qquad \lambda=1+\omega,\qquad v_0=1-2\omega.
\tag{2}
$$
这些是实际旧比值。
字面关系为
$$
s=\frac1{1+2\omega},\quad
\alpha=\frac{\omega}{1+2\omega},\quad
\lambda=\frac3{2(t+1)},\quad
v_0=\frac{3t}{t+1},
$$
$$
t=\frac{1-2\omega}{2\lambda},\quad
B=\frac{3v_0^2}{8\lambda^3},\quad
d_t=-\frac{3\omega}{\lambda}.
\tag{3}
$$
omega、lambda、v0、1+2omega、B 都只用原四权及 t/h/dt/t+1 单位。
没有在本篇付一个新的纯权 norm。

三个 rest U 仍保整个有序二次：
$$
U_c+U_d=2-t,\quad U_cU_d=-2t(t+1),\quad
(U_c-U_d)^2=9t^2+4t+4.
\tag{4}
$$
未取 Ev 商时后两式分别加 -4e、16e，e=Ev/r²。
所有四权和三个 rest U 差都保持原 ordinary 见证。

在实际四维函数代数中，取基
$$
\mathcal B=(\mathbf1,U,E,W),\qquad
E=U^2-2U,\quad W=(e_i-\alpha U)/s.
\tag{5}
$$
这里 E 是函数，不是某个 mean；下文 mean 写作 Emean 或 Ej。

设 V 的第 j 行是这四个实际函数在 j 点的值。
从列变换直接有
$$
\det V=-\frac{(U_c-U_b)(U_d-U_b)(U_d-U_c)}s.
\tag{6}
$$
所以 V 在原支持上已经有实际逆，甚至无须先取 Ev 商。
(6) 不用 Ui 与其余点之间的新差。

在 e=0 的比较环中，加权 Gram 矩阵是
$$
H_{\mathcal B}=
\begin{pmatrix}
1&1&0&0\\
1&2&0&0\\
0&0&2B&0\\
0&0&0&\omega
\end{pmatrix}.
\tag{7}
$$
其行列式是 2B omega，旧单位。
全部等式也可从 (6) 的原逆核对；
没有由泛域非退化推全底环自由性。

原三次和四矩给
$$
UE=2B(U-\mathbf1-W),\quad UW=2W-\omega E,
$$
$$
E^2=4B\mathbf1-2BU+2B\lambda E,
$$
$$
EW=2\omega B(\mathbf1-U+W),\quad
W^2=\omega U+\omega^2E+(1-2\omega)W.
\tag{8}
$$
例如第一式的未商误差明确是
4e[U-t\mathbf1-(2-t)e_i]，另保 Ui-2。
其它乘法的 Ev 差由同一完整三次和有限乘法给出。

## 3. 同一个真实 D 的四乘四矩阵

仍用归一后的 D=G diag(a)，d=D1。
原 J0=0、Ji=alpha/2 和 F 定义先给
$$
d=2f\mathbf1+c_E E+W.
\tag{9}
$$
实际 i 行为 4256 的
$$
g=4z\mathbf1-(2f+3)U+kE+2W.
\tag{10}
$$
原 i mean 的完整恢复在比较环内恰是
$$
E_i=8z+2Bk^2-4Bk\,c_E.
$$
因此用已支付的 Bk，
$$
c_E=\frac k2+\frac{2z}{Bk}.
\tag{11}
$$
其未恢复差为 -Ei/(4Bk)，再加原 i 行、自项和 Ev 费用。
这与 4256 的三边 Vandermonde 恢复相同，不再消费另一份 mean。

为写矩阵，定义三个实际算子比值
$$
\mathfrak r=Bk,\quad
\mathfrak p=Bc_E,\quad
\mathfrak q=2\mathfrak p+\frac{\omega}{\lambda}(\mathfrak r-2),
\qquad A=\lambda\mathfrak p-\omega.
\tag{12}
$$
这些花体字不指旧 p=0 面或旧 r=2u-1。
mathfrak r 是旧单位；mathfrak p、mathfrak q、A 不取逆。

由 k 的原定义，
$$
\mathfrak p\mathfrak r=\frac{\mathfrak r^2}{2}+2Bz,
\qquad
f=\omega+\frac{\omega(2-\mathfrak r)}{B\lambda}.
\tag{13}
$$
每条是实际定义身份，独立呈示时保其完整差。

在基 (5) 中，真实 D 的比较矩阵为
$$
\mathcal D=
\begin{pmatrix}
2f&4f+4\mathfrak p&4\mathfrak p-2\mathfrak q&4\omega(1-\mathfrak p)\\
0&-2f-4\mathfrak p&2\mathfrak q-2\mathfrak p&\omega(4\mathfrak p-3)\\
\mathfrak p/B&\mathfrak q/B&4A&\omega(\mathfrak r-\mathfrak q)/B\\
1&4\mathfrak p-2&2(\mathfrak r-\mathfrak q)&4\omega(1-\mathfrak p)
\end{pmatrix}.
\tag{14}
$$
列是 D 对相应基函数的像。

下面给出 (14) 的实际来源，避免只把它当一张抽象矩阵：

- 第一列是 (9)。
- 原 N(U)=0 给 tau(U D U)=-4 mathfrak p；
  连 tau(DU)=2f、(DU)i=-2，确定第二列除 E 系数外的三项。
- D ei=alpha g 及 ei=sW+alpha U 给第四列。
- D 对原加权配对自伴，给第三列的 1/U/W 三项。
- 原四 self 给 Tr D=0，确定第三列 E 系数为 4A。
- 另一个真实 self 收缩 Tr(M_U D)=0 给
  lambda mathfrak q-2lambda mathfrak p-omega(mathfrak r-2)=0，
  用旧 lambda 恢复 mathfrak q。

实际未取商时
Tr D=sum aj Gjj、Tr(M_U D)=sum aj Uj Gjj，
都保为原 self 费用；不把四个对角独立来源遗漏。

U 的乘法矩阵是
$$
M_U=
\begin{pmatrix}
0&0&-2B&0\\
1&2&2B&0\\
0&1&0&-\omega\\
0&0&-2B&2
\end{pmatrix}.
\tag{15}
$$
(6) 的 V^-1 D V 和 (14)、(15) 的差逐项有上述原标签。

## 4. 全四 mean 的精确二次乘积分解

对同一个真实 D，有普遍身份
$$
\tau_a(Emean)=\operatorname{Tr}(D^2)-4\tau_a(d^2)+8F^2.
\tag{16}
$$
在 (14) 中
$$
\tau_a(d^2)=4f^2+2\mathfrak p^2/B+\omega.
$$
直接按两两对称条目展开矩阵 trace，
$$
\begin{aligned}
\operatorname{Tr}(\mathcal D^2)={}&
8f^2+16f\mathfrak p+32\lambda^2\mathfrak p^2
-16\omega(5+4\omega)\mathfrak p+4\omega(8\omega+5)\\
&+\frac4B[2\mathfrak p^2-2\mathfrak p\mathfrak q+
\mathfrak q^2+\omega(\mathfrak r-\mathfrak q)^2].
\end{aligned}
\tag{17}
$$
代 (12)、(13)，得到完整身份
$$
\boxed{\tau_a(Emean)=
16A\left[2A+\frac{\omega(A+1-\mathfrak r)}{B\lambda^2}\right].}
\tag{18}
$$
这里所有源使用同一 G、D、d、F。
没有把某一平方项或非对角变化先设为零。

定义两个真正二次
$$
a=\mathfrak r A
=\frac{\lambda}{2}\mathfrak r^2-3\omega\mathfrak r
+2B\lambda^2+4\omega,
$$
$$
b=(2B\lambda^2+\omega)a+\omega\mathfrak r(1-\mathfrak r).
\tag{19}
$$
rfrak 是 f 的一次式且其头 -B lambda/omega 是旧单位，
所以 (19) 也确是两个 f 次数至多二的多项式。
所有原定义差保持，不把 a,b 当作另选自由参数。

由 (18)
$$
\boxed{k^2\tau_a(Emean)=\frac{16}{B^3\lambda^2}\,ab.}
\tag{20}
$$
因此 ab 属于完整 I0，包含全部原 mean/恢复/自项/尺度费用。
在下一节证明 (a,b) 生成单位理想前，不能把这个乘积拆成 a=0 或 b=0。

## 5. 同一节点 P/H 普通排除两因子的交层

令
$$
S_N=2N_G(g)-P(g).
$$
它是同一原 i 节点两倍 H 减 P 的实际来源：
两个标签分别是 delta^-3 Gamma_i² Hfull(xi) 与
delta^-3 Gamma_i³ Pfull(xi)，Ui²/Ui³ 的全部定义差另保。

从完整 N 和 (8)、(14) 可逐项算出
$$
N(E)=B(f+4A+2\omega),\quad
C_N(\mathbf1,E)=\mathfrak p,
$$
$$
C_N(U,E)=-B(f+\omega),\quad
C_N(e_i,E)=\alpha(\mathfrak r-2\mathfrak p).
\tag{21}
$$
例如 N(E) 用 tau(E³)=4B²lambda、
tau(dE²)=4Bf+4Blambda mathfrak p 和
tau(EDE)=8BA；没有新增 N(E)=0 条件。

再用 N(g0)=6omega z，得到
$$
\begin{aligned}
N(g)={}&8z^2-2\omega z
+\mathfrak r(f+\omega)(2f+3+2\omega)\\
&+\frac{\mathfrak r^2}{B}(3f+2+2\omega+4A),
\end{aligned}
$$
$$
\begin{aligned}
P(g)={}&-12\omega z-2\omega(4\omega+1)
+3\mathfrak r(2f+3+2\omega)^2\\
&+\frac{\mathfrak r^2}{B}[3(2f+3)+2\lambda\mathfrak r].
\end{aligned}
\tag{22}
$$
于是
$$
\begin{aligned}
S_N={}&16z^2+8\omega z+2\omega(4\omega+1)\\
&-\mathfrak r(2f+3+2\omega)(4f+9+4\omega)\\
&+\frac{\mathfrak r^2}{B}(8A+4\omega-5-2\lambda\mathfrak r).
\end{aligned}
\tag{23}
$$

现在只研究完整交层 I0+(a,b)，保所有厚度。
置
$$
\epsilon_r=\mathfrak r-1,\quad
a_0=1+3\omega,\quad
C_\cap=a_0+4B\lambda^2.
$$
下列全是字面普通身份：
$$
\epsilon_r=\frac{(2B\lambda^2+\omega)a-b}{\omega\mathfrak r},
\qquad A=a/\mathfrak r,
$$
$$
C_\cap=2a-\epsilon_r[\lambda(\mathfrak r+1)-6\omega],
$$
$$
K_\cap:=18\omega^2-4\omega+5=2\lambda C_\cap.
\tag{24}
$$
分母只有旧 omega、rfrak 和 lambda。
特别这里没有倒 a0。

f 的完整差也有直接表达：
$$
\epsilon_f:=a_0 f+\omega(\omega+3)
=(f-\omega)C_\cap+4\omega\lambda\epsilon_r.
\tag{25}
$$
z 的相应差 a0 z-(1-omega²) 恰是同一个 epsilon_f。

为明确返回固定一元式的每项误差，设
$$
b_0=-\omega(\omega+3),\qquad
C_f=(2f+3+2\omega)(4f+9+4\omega),
$$
$$
T_r=-C_f+
\frac{(\mathfrak r+1)(4\omega-5)-2\lambda(\mathfrak r^2+\mathfrak r+1)}B.
$$
直接按 (23) 的 rfrak 次幂作有限差，有
$$
\begin{aligned}
a_0^2S_N-H_\cap={}&
\frac{8a_0^2\mathfrak r^2}{B}A
+\epsilon_r a_0^2 T_r\\
&+[8(a_0f+b_0)+a_0(2-8\omega)]\epsilon_f\\
&+\frac{a_0(2\omega-7)}B C_\cap,
\end{aligned}
\tag{26}
$$
其中完整固定多项式为
$$
\boxed{H_\cap=8\omega^4-30\omega^3+13\omega^2+40\omega+17.}
\tag{27}
$$
所以 Kcap、Hcap 都有 I0+(a,b) 的完整普通乘子。
(26) 只乘 a0²，从未将 a0 当全图单位。
如需交层上的逆，它也仅由 a0=-4Blambda²+Ccap 支付。

## 6. 固定六阶伴随与真正的全厚 CRT

固定 QQ 线性映射
$$
(A_0+A_1\omega)H_\cap+
(B_0+B_1\omega+B_2\omega^2+B_3\omega^3)K_\cap
$$
到次数至多五的升幂系数，其矩阵是
$$
S=
\begin{pmatrix}
17&0&5&0&0&0\\
40&17&-4&5&0&0\\
13&40&18&-4&5&0\\
-30&13&0&18&-4&5\\
8&-30&0&0&18&-4\\
0&8&0&0&0&18
\end{pmatrix}.
\tag{28}
$$
这里不运行行列式程序。

模 5，两个原最高系数 8、18 都保持非零，并有完整短除
$$
\overline H_\cap=(\omega^2+3\omega)\overline K_\cap+2,
$$
$$
\overline K_\cap=3\omega^2+\omega.
\tag{29}
$$
故两多项式互素。
若一个列组合为零，互素迫 Kcap 整除次数小于二的 A；
继而 A=B=0。
所以 (28) 模 5 可逆，det S 是固定非零整数。

令向量 u=adj(S)e0/det S，按前两项和后四项构造 Ucap、Vcap。
它们是完全固定的 QQ 多项式，并字面满足
$$
U_\cap H_\cap+V_\cap K_\cap=1.
\tag{30}
$$
这给有限可复核的普通常数证书，无需选任何复根。
将 (24)–(27) 和真实 SN 来源代回，得到
$$
\boxed{1\in I0+(a,b).}
\tag{31}
$$

令 Aphys 是保全部原源、支持和独立定义的 I0 坐标商。
由 (20)、(31)，在该环中 (a)+(b)=Aphys、ab=0。
因此
$$
\boxed{
Aphys\simeq Aphys/(a)\times Aphys/(b).
}
\tag{32}
$$
若 ua+vb=1 为 (31) 的实际返回，则 vb、ua 就是两个互补幂等元；
它们平方减自身分别是 -uvab。
这也给 (32) 的完整普通逆。

(32) 保留两支所有 nil、原重数和剩余方程。
它不是只在几何点上分情况，也不声称某一支非空或为空。

## 7. 两条二次的零头和初始有限环境

第一支 a=0 由 (19) 给头 lambda/2 的真正二次；
lambda 是旧单位，所以初始完整环境为首一二次。
仍须保 rfrak 的原单位及全部剩余物理来源。

第二支不倒其最高系数。
记
$$
C_0=2B\lambda^2+\omega,\qquad
b=b_2\mathfrak r^2+b_1\mathfrak r+b_0,
$$
$$
b_2=\lambda C_0/2-\omega,\quad
b_1=\omega(1-3C_0),\quad
b_0=C_0(C_0+3\omega).
\tag{33}
$$
直接乘法给系数理想的完整常数身份
$$
\boxed{
14=54b_2+\frac{15C_0+14+54\omega}{\omega}b_1+45b_0.
}
\tag{34}
$$
只反旧 omega；全部最高头零面仍保。

因此在任意给定 Artin 底环的每个局部分量，
(33) 的最高非零残留系数至少有一个单位。
高于该次数的系数都在幂零极大理想中。
有限多项式除法/几何级数将 b 化成一个单位多项式
乘以次数至多二的首一多项式；每步保其普通差和原支持。

若残留次数为零，原 b 已是单位多项式而该商为零；
若为一或二，完整商长度至多一倍或两倍底环长度。
随后支持局部化的 Fitting 直和因子与取商不会增加长度。

这只给每条 Artin 纤维的该比值环境至多二倍，
不称第二支在整个正维权底环上全局自由二元。
全 CRT 的四倍上界与 4256 的首一四次一致；
新内容是实际原源给出的互补两支与零头完整返回。

## 8. 第一支再用一个完整原加权 mean

本节在完整 I0+(a) 上继续，不把第二支的来源移来。
令
$$
M_1=\tau_a(U\,Emean).
$$
这是原四 mean 的实际加权组合，没有新增一个 mean。

同一 D 给
$$
M_1=\operatorname{Tr}(M_U D^2)-8f^2-\frac{4\mathfrak p\mathfrak q}{B}.
\tag{35}
$$
为核这个减项，直接用 (8)、(14)：
$$
\tau_a(U Dd)=4f^2+\frac{2\mathfrak p\mathfrak q}{B}
+\omega(4\mathfrak p-2),
$$
$$
\tau_a(Ud^2)=4f^2-4\omega\mathfrak p+2\omega,\qquad
\tau_a(Ud)=2f.
$$
代完整 mean 即得 (35)。

按 (14)、(15) 的实际条目计算其 trace，
$$
\begin{aligned}
M_1={}&8f(3\mathfrak p-\mathfrak q)
+16\lambda(1+2\omega)\mathfrak p^2-64\omega\lambda\mathfrak p\\
&+8\omega(4\omega+3)+8\omega\mathfrak q-12\omega\mathfrak r\\
&+\frac{2\mathfrak q^2-4\mathfrak p\mathfrak q
+4\omega(\mathfrak r-\mathfrak q)^2}{B}.
\end{aligned}
\tag{36}
$$
这与 (17) 是两个不同的原 mean 收缩，不能只由前者替代。

定义
$$
H_A=4\omega^2+4\omega+9,\quad
K_A=22\omega^2+7\omega+3,\quad
Y=\lambda\mathfrak r.
\tag{37}
$$
用 (13) 固定消去 pr，再用 f 的实际一次式，
(36) 给未取 A 商的完整身份
$$
H_A Y-2v_0K_A+\frac{2B\lambda^4}{\omega}M_1=A\,T_A,
\tag{38}
$$
$$
T_A=
\left[\frac{32B\lambda^3(1+2\omega)}{\omega}+32\lambda^2\right]A
-16B\lambda^3+16\lambda^2-24\lambda\mathfrak r.
\tag{39}
$$
因此
$$
L_A:=H_A Y-2v_0K_A
$$
在 I0+(a) 中具有完整普通来源。
没有把 A=0 仅作一个几何点条件。

## 9. 第一支的真实头付款和纯权首一六次

两固定二次满足字面 QQ 身份
$$
\boxed{1314=(153-55\omega)H_A+(10\omega-21)K_A.}
\tag{40}
$$
它也可由
2KA-11HA=-3(10omega+31)、
25HA-(10omega-21)(10omega+31)=876 逐项核对。

v0 是 (3) 的旧单位。
所以在第一支定义实际 ordinary 逆
$$
H_A^\#=
\frac{153-55\omega+(10\omega-21)Y/(2v_0)}{1314}.
$$
完整误差为
$$
H_AH_A^\#-1=\frac{10\omega-21}{2628v_0}L_A.
\tag{41}
$$
这支付整个 HA=0 层及其厚度；不是把某个未知二次头泛型倒入。

因此实际
$$
Y=\frac{2v_0K_A}{H_A},\quad
\mathfrak r=Y/\lambda,\quad
f=\omega+\frac{\omega(2-\mathfrak r)}{B\lambda}
\tag{42}
$$
全部有普通反向，包含 k、Ei 和原幅度定义费。

第一二次 a=0 正乘 4lambda，恰给
$$
2Y^2-12\omega Y+28\omega^2+4\omega+3=0.
\tag{43}
$$
(43) 来自整个 a，不选择它的一个根。
乘 HA² 并代 (42)，得到纯权必要源
$$
\boxed{
P_A=
8v_0^2K_A^2-24\omega v_0K_AH_A
+(28\omega^2+4\omega+3)H_A^2.
}
\tag{44}
$$
它有显式原误差：令 DeltaY=HA Y-2v0KA=LA，则字面
$$
H_A^2(2Y^2-12\omega Y+28\omega^2+4\omega+3)-P_A
=L_A(2H_A Y+4v_0K_A-12\omega H_A).
\tag{44a}
$$
没有除 DeltaY，全部平方差保留。

完整展开为
$$
\boxed{
P_A=20160\omega^6-1216\omega^5+11088\omega^4
-1632\omega^3+2708\omega^2-60\omega+315.
}
\tag{45}
$$
最高系数 20160 是非零有理常数。
故 PA/20160 是真正原来源的纯权首一六次；
没有以一个模素数点代替原多项式非零证明。

在第一支，初始完整 omega 环因此由六个幂生成，
其后的原单位局部化与取商保所有零纤维/nil。
给定 Artin 系数底环时，这个纯权输入长度至多六倍；
整个 DeltaU 二次另保，不能选一个 c/d 根。

这里 f 和 normalized Gram 已由 omega 普通恢复，
不再重复计一个 f 二次或四次。
实际 delta、K/位置/Gamma、共同 tau0、eta 与全剩余 P/H/mean
仍要同点满足；本节不计这些未由六次控制的坐标。

单独 (45) 仍只是原第一支必要式，不能由非零六次宣称空性。
第 12 节将它与同一节点 SN 的完整九次来源结合，普通排除第一整支。

## 10. 全部实际定义差、self、Ev 和尺度回返

本节说明每一步等式如何返回同一个未取商原环境。

### 10.1 基变换和算子误差

用真实 (6) 的逆定义
Dact=V^-1(G diag(a))V。
这是实际同态，detV 只含三个已付 rest 差和 s。
无需把 (7) 的比较配对当作原定义。

(9) 的三项由 F/J0/Ji 的实际差给出；
(10) 的差是 4256 完整 i 行恢复、(16) Ev 费用及 Ui-2。
(11) 的头是原 Bk，误差为原 Ei 和这些行差。
第二列分别保 H0、J0、Li 的完整费用；
第三、四列保 D ei-alpha g 的真实定义差和全部 self。

因此 Dact-Dcal 的每个条目都有原普通标签。
特别 TrD、Tr(MUD) 的两次使用分别保
sum aj Gjj、sum aj UjGjj，不能只写“zero diagonal”而删源。

MU 的实际乘法矩阵保 (8) 的全部 Ev/Ui 差。
若原 U/权/比值参数独立，按 4256 的完整四矩递推先形成实际矩，
再逐坐标作有限差。
不把一个自由矩阵等式冒称原曲线定义。

### 10.2 两个 trace 收缩的全部二次差

设 Dact=Dcal+epsilonD。
则
Tr(Dact²)-Tr(Dcal²)=2Tr(Dcal epsilonD)+Tr(epsilonD²)。
若 MUact=MU+epsilonU，则
$$
\begin{aligned}
&\operatorname{Tr}(MUact\,Dact^2)-\operatorname{Tr}(MU\,Dcal^2)\\
={}&\operatorname{Tr}(MU[Dcal\,epsilonD+epsilonD\,Dcal+epsilonD^2])\\
&+\operatorname{Tr}(epsilonU[Dcal+epsilonD]^2).
\end{aligned}
\tag{46}
$$
不把两个不交换的混合项合并遗漏。

d、F、权也随同一 G 变化。
四 mean 的完整差仍为
$$
\begin{aligned}
\Delta E={}&\Delta evec-2D\Delta d-2(\Delta D)d
-2(\Delta D)(\Delta d)\\
&-4d\Delta d-2(\Delta d)^2
+4F\Delta d+4(\Delta F)d+4(\Delta F)(\Delta d).
\end{aligned}
\tag{47}
$$
tau(U E) 还保 U 和权本身的差：
先用旧 aU 乘 (47)，再加
sum[a DeltaU+Deltaa U+Deltaa DeltaU](E+DeltaE)。
所以 (16)、(35) 均是原四 mean 的完整普通组合。

### 10.3 原矩和真正节点

所有 e=0 的乘法表都由父稿固定递推回原：
m0=m1=1、m2=2+2e、m3=4+6e，
m4..m6 逐项用原四次特征关系；
rest 非加权三次使用 -3t²-4e 和 2B+4te。
有限多项式 F(e)-F(0) 以其全部 e 次系数正乘返回，
e²、e³ 和独立 self 平方一项不删。

(21)–(23) 的 N 使用同一个实际 D。
N 对查询的完整差为 CN(V,epsilon)+N(epsilon)，
D 改变时再加 N_DeltaG(V+epsilon)。
P 的三次差是
3TP(V,V,epsilon)+3TP(V,epsilon,epsilon)+P(epsilon)。

原节点有真正 Gamma_i³ P 与 Gamma_i² H 两个倍率。
Ui 的平方/立方差分别为
4DeltaUi+DeltaUi²、
12DeltaUi+6DeltaUi²+DeltaUi³。
它们和原 K/Gamma/节点查询定义差全按父稿保留。
chitilde=chi/delta³ 的单位来自原 eta³ 和已付 delta，
不把 normalized chi 当作新的独立非零常数。

### 10.4 本篇有限代数每步的差商

固定恢复顺序为
omega/lambda/v0/B，
再 (9)–(13) 的 cE/p/r/q/A，
再 a/b，最后第一支的 Y/HA 逆。
独立呈示时，对每个有限多项式使用
X^n-Y^n=(X-Y)sum X^(n-1-j)Y^j。
乘法和平方保持全部交叉项。

所有有理式先正清旧单位的完整幂；
逆的差用 uv-1 的实际原见证，不省略该误差。
本篇新增 HA 的逆仅按 (41)，仅在第一支；
cap 的 a0 从未作全图局部化。

(26) 是 cap 提升的完整误差式，(28)–(30) 给固定原乘子。
(34)、(38)、(40)、(41) 也是字面普通恒等。
所以 CRT 幂等元、第一支恢复和六次全部可逐项回到原源，
没有依赖约化点、选根或程序因式。

两 primitive 图继续按父稿真实 Sym5/Gamma/公共尺度运输。
所有无穷端、28/56 源和 FbarZ 保留在每一支。
本篇不新增数学执行，也不重开任何冻结计算尾。

## 11. 最终范围

在准确 I0 上，原四 mean 给 ab，而同一 i 节点 P/H 给 (a,b)=1；
这是整个原坐标商的含 nil 两支 CRT。

第一支的原 tau(U E) 再支付 HA，恢复真实 Gram 比值，
并给纯权首一六次 (45)。
第二支保完整 primitive 二次的全部零头，不预排它。

原真实 K/查询/位置/尺度及其它 P/H/mean 仍继续共同施加。
这些结论不迁到 J0 开图，不是整个严格总和二图的 ordinary1。


## 12. 同一个原节点 SN 使第一整支普通排空

本节不求新的运行目标。
使用前文已经保留的同一 i 节点 P/H，
在 I0+(a) 的整层中构造第二个固定纯权多项式，
再用完整 QQ 常数矩阵的模 11 证明返原 ordinary1。
所有根、最高头和 nil 都在同一计算中，未选择某个权根。

### 12.1 原 SN 的未取商有限多项式

为免与实际算子 D 混淆，另记
$$
\mathscr D=3v_0^2,\qquad
C=28\omega^2+4\omega+3,\qquad
T=C-8\omega Y,
$$
$$
q_Y=Y^2-6\omega Y+C/2.
\tag{48}
$$
Dscr 是旧单位的有理倍数；只用于正乘清分母。
由 (3)、(13) 与 Y=lambda rfrak，
$$
z=\frac{\lambda T}{\mathscr D},\qquad
q_Y=2\lambda a.
\tag{49}
$$
这两式都在独立定义差回返后字面成立；
不需要先删去 a 的 nil。

固定整系数多项式
$$
\begin{aligned}
\mathscr S(\omega,Y)={}&
8\lambda^2(2\lambda-Y)T^2\\
&+\lambda\mathscr D[8\omega\lambda-(14+16\omega)Y]T\\
&+\lambda\mathscr D^2(8\omega^2+2\omega)
-Y\mathscr D^2(5+14\omega+8\omega^2)\\
&+8\lambda^2\mathscr D\,Y^2(4\omega-5-2Y).
\end{aligned}
\tag{50}
$$
由完整 (23) 直接代 (49)，有未取 a 商的普通身份
$$
\boxed{
\mathscr S=\lambda\mathscr D^2S_N
-\frac{8\lambda\mathscr D^2\mathfrak r}{B}\,a.
}
\tag{51}
$$
(51) 的全部实际误差，就是第 10 节已保留的
SN 节点、delta/Gamma、Ev、自项与 (49) 两定义差。
分母只有旧 B，清分母和两个高节点倍率没有遗漏。

### 12.2 只有两步的首一短除，保完整原乘子

写
$$
\mathscr S=s_0+s_1Y+s_2Y^2+s_3Y^3.
$$
为固定完整输入，四系数明确为
$$
\begin{aligned}
s_0={}&16\lambda^3C^2+8\omega\lambda^2\mathscr DC
+\lambda\mathscr D^2(8\omega^2+2\omega),\\
s_1={}&-256\lambda^3\omega C-8\lambda^2C^2\\
&-\lambda\mathscr D[64\omega^2\lambda+(14+16\omega)C]
-\mathscr D^2(5+14\omega+8\omega^2),\\
s_2={}&1024\lambda^3\omega^2+128\lambda^2\omega C\\
&+\lambda\mathscr D(112\omega+128\omega^2)
+8\lambda^2\mathscr D(4\omega-5),\\
s_3={}&-512\lambda^2\omega^2-16\lambda^2\mathscr D.
\end{aligned}
\tag{52}
$$
这些是原 (50) 的系数，不作任何域扩张。

首一 qY 的短除全部可显式写出：
$$
R_0=s_0-\frac C2s_2-3\omega Cs_3,\qquad
R_1=s_1+6\omega s_2+(36\omega^2-C/2)s_3,
$$
$$
Q_Y=s_3Y+s_2+6\omega s_3,
$$
$$
\boxed{\mathscr S=R_0+R_1Y+q_YQ_Y.}
\tag{53}
$$
这来自
Y²=6omega Y-C/2、
Y³=(36omega²-C/2)Y-3omega C 的两次字面除法。
所有系数在 QQ[omega]，只出现固定常数分母 2。

定义第二个真正纯权源
$$
\boxed{Q_A=H_A R_0+2v_0K_A R_1.}
\tag{54}
$$
其完整普通返回为
$$
Q_A=H_A(\mathscr S-q_YQ_Y)-R_1L_A.
\tag{55}
$$
因此 QA 属于 I0+(a)。
这里甚至不需要 HA 逆；(55) 只正乘原源。

取权 deg omega=deg Y=1，(50) 每项总次数至多七。
首一 (53) 不增加该次数，
所以 deg R0≤7、deg R1≤6，继而 deg QA≤9。
这是整个固定多项式的次数界，不依赖某个物理点或选定根。

### 12.3 全部模 11 系数表和固定短除

下面仅为固定 QQ 多项式的纸算模 11 证据；
没有运行程序，没有在物理图挑一个模素数点。

以下向量均按 omega 的升幂系数写，所有未列高项为零。
由 (52) 逐项相乘：
$$
\begin{array}{c|l}
s_0&(1,4,4,10,1,5,7,5)\\
s_1&(10,10,4,0,7,7,10)\\
s_2&(1,0,0,6,10,5)\\
s_3&(7,8,6,5)
\end{array}
\tag{56}
$$
这里 lambda=1+omega、
Dscr=omega²+10omega+3、
C=6omega²+4omega+3（均模 11）。

代完整 (53) 得
$$
\overline R_0=(5,5,10,0,10,6,9,1),\qquad
\overline R_1=(5,1,1,8,0,1,7).
\tag{57}
$$
又
HA=4omega²+4omega+9、
2v0KA=5omega²+2omega+6（模 11），所以
$$
\boxed{
\overline Q_A=
4\omega^9+9\omega^8+2\omega^6+8\omega^5+8\omega^4
+5\omega^3+9\omega^2+4\omega+9.
}
\tag{58}
$$
(58) 头 4 非零，故 QA 的真实次数正是九。
PA 的原头 20160 模 11 为 8，也不降次。

置
$$
P=\overline P_A/8
=\omega^6+2\omega^5+5\omega^3+3\omega^2+9\omega+5,
$$
$$
Q_5=\omega^5+7\omega^4+\omega^3+8\omega^2+\omega+3,
$$
$$
R_4=\omega^4+2\omega^3+9\omega^2+9,\quad
R_3=\omega^3+10\omega^2+9\omega+6,
$$
$$
R_2=\omega^2+8,\qquad R_1^\circ=\omega+3.
\tag{59}
$$
完整六条普通短除为
$$
\begin{aligned}
\overline Q_A&=(4\omega^3+\omega^2+9\omega+8)P+8Q_5,\\
P&=(\omega+6)Q_5+R_4,\\
Q_5&=(\omega+5)R_4+4R_3,\\
R_4&=(\omega+3)R_3+3R_2,\\
R_3&=(\omega+10)R_2+R_1^\circ,\\
R_2&=(\omega+8)R_1^\circ+6.
\end{aligned}
\tag{60}
$$
每行都是 F11[omega] 的字面多项式身份，
末余 6，证明完整 P 与 QA 互素。
没有只核有限多个 omega 值，也没有丢掉无穷最高头。

### 12.4 固定十五阶 ordinary 常数返回

取 QQ 线性映射
$$
\sum_{j=0}^8 u_j\omega^j P_A+
\sum_{j=0}^5 v_j^\star\omega^j Q_A
$$
到次数至多十四的升幂系数。
它的十五列顺序固定为先九个 PA 倍，再六个 QA 倍，
记完整十五乘十五矩阵为 S15。

(56)–(60) 证明其模 11 核为零：
若 UP+VQA=0，互素迫 QA|U，
但 deg U<9；继而 U=V=0。
两个原次数 6/9 都保持，因此 S15 模 11 可逆。
故 det S15 是固定非零有理常数。

定义实际固定乘子向量
$$
(u_0,\ldots,u_8,v_0^\star,\ldots,v_5^\star)^t
=\operatorname{adj}(S15)e_0/\det S15.
$$
于是有完全指定的 QQ 普通身份
$$
\boxed{U_A P_A+V_A Q_A=1.}
\tag{61}
$$
这里带星的 vj 是固定矩阵乘子，不指前面的旧单位 v0。

将 (44a)、(49)、(51)、(53)、(55) 以及 LA 的原 (38)
依次代入 (61)，所有派生多项式逐个消去，
返回同一原 I0、原 i 节点 P/H、原四 mean 和 a 的普通乘子。
因此
$$
\boxed{1\in I0+(a).}
\tag{62}
$$
这关闭第一二次整支，包含其全部根、重数、最高头零层和 nil。
没有以一个泛域 gcd 代替未取商原证书。

### 12.5 对完整原 I0 的准确后果

(62) 可写为 1=SI+a\,a^\#，
SI 是全部实际原来源的有限组合。
所以 a 在 I0 中有真实 ordinary 逆；
rfrak 已付，A=a/rfrak 也因而有普通逆。

再用 (20) 的 ab 来源，
$$
b=a^\#(ab)-b(a^\#a-1)
$$
给
$$
\boxed{b\in I0.}
\tag{63}
$$
因此原 I0 商精确等于保全源的第二二次商；
没有另取根，没有把 b 的最高系数当作单位。

第 7 节的系数身份 (34) 仍完整有效，
给任意指定 Artin 权底上的该比值环境至多二倍长度。
这只替代原 f 的四次/两支输入；
不重复计 f，不把其它实际位置、delta、共同幅度或未列轨道计入二倍。

第二支及其余真实 P/H、四 mean、K/RNC/幅度、28 条原余式和 FbarZ
仍保持同点。J0 开图亦未动。
本篇最终只新增第一整支 ordinary 排除和第二完整二次必要输入，
没有宣称整个 I0 或原严格总和二图为空。

全部过程是固定有限有理恒等、矩阵伴随和纸算模 11 短除；
没有数学程序、导入、AST、pilot、FIRST 或旧冻结尾重播。
