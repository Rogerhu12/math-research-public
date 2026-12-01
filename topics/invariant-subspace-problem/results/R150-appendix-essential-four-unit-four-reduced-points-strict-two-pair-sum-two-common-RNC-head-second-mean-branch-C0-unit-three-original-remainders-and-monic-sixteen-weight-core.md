# R150：严格总和二第二均值支的 C0 整付款、三条真实一次余式与首一十六次纯权核

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root（AI-assisted）。
日期：2026-12-01（UTC）。

性质：完整纯推导；数学程序、导入、AST、pilot、FIRST 均为零。

## 1. 准确原面和已成父稿

本篇仍在严格总和二、指定 i 的 Ui=2m 补面、准确 p=0、
十个真实 RNC 线性头共同为零的 J 上，
再取准确的平移 polar 零面
$$
I_0=J+(J_0),\qquad J_0=C_N(\mathbf1,U).
\tag{1}
$$
CN 始终是未除二的对称交叉项。
另一 J0 开图不使用本篇新增单位。

父稿为：

- 4256 的实际归一 Gram 恢复，
  blob 22c5227142df52c9fcbc4f4a33543fd3d60211be；
- 4258 的两均值二次 ordinary CRT 和第一整支排除，
  最终 blob 0a283dda7008e5149306f95cbdf2f54d58fa7af2，
  1008 换行，SHA256
  a41bed40cc495147958c33647ccbadb11a0478020e92f4e9c0804ec68f4cb940；
- 4261 的第二二次最高头整付款和纯权三十次必要式，
  最终 blob 5e47c568b98f21fbf922ebbc3ac7b07813ea28b2，
  469 换行，SHA256
  35934873cc97d39cccb03292bfde1e21d3d384797e45fce636eba1b83d679049。
  其数学原稿 c813f6c60f90a9594d3ed6b5a49dad068ab097e6
  仅增加署名和日期两行成为这个最终版本。

仍保全部原 P/H、四 mean、真实 K/查询/Gamma/幅度和 self 定义，
以及原 28 条真实余式、FbarZ、全部支撑和 nil。
本篇不把真实 Gram 视为可任意取值的对称矩阵。

本篇新增同一点上的完整输入：

- 支付整个 C0=0 面，给 C0 的实际 ordinary 逆；
- 保同一个实际 A，给真正首一二次和三条实际一次余式；
- 后两条分别来自尚未使用的 tau((U²−2U) Emean) 和原节点 SN；
- 四列伴随给一个头显式非零的纯权十六次多项式；
- 全部三行的六列模呈示保持两根、零头和所有 nil。

由此得到明列 normalized 权/Gram 比值核至多 64，
若再添实际相对幅度 eta/delta 的整三次，则至多 192。
delta、真实位置、Gamma、tau0 和未列轨道不计在这些数字内。
本篇没有证明第二支为空，也没有执行矩阵或新 FIRST。

## 2. 同一个实际比值矩阵和旧支持

沿父稿定义
$$
\delta=2J_i/\alpha,\qquad
\widetilde G=G/\delta,\qquad
f=F/\delta,\qquad
\widetilde\chi=\chi/\delta^3,\qquad z=f+1.
\tag{2}
$$
delta、Ji 和真实三边头 k 已在准确 (1) 上付款。
原 G 始终是 delta Gtilde；K、Gamma 不随意缩放。

记
$$
\omega=\alpha/s,\quad \lambda=1+\omega,\quad v=1-2\omega,
\quad B=\frac{3v^2}{8\lambda^3},\quad
\mathfrak r=Bk.
\tag{3}
$$
omega、lambda、v、1+2omega、B、rfrak 都是原已付单位。

三个实际算子比值为
$$
\mathfrak p=Bc_E,\quad
A=\lambda\mathfrak p-\omega,\quad
\mathfrak q=2\mathfrak p+\frac{\omega}{\lambda}(\mathfrak r-2).
\tag{4}
$$
父稿给完整定义身份
$$
\mathfrak p\mathfrak r=\mathfrak r^2/2+2B(f+1),
\qquad
f=\omega+\frac{\omega(2-\mathfrak r)}{B\lambda}.
\tag{5}
$$
独立呈示时不省略任何 (2)–(5) 的定义差。

定义
$$
\Psi=16\omega^2-8\omega+3,\quad
\Theta=16\omega^2-16\omega+3,\quad
C_0=2B\lambda^2+\omega=\frac{\Psi}{4\lambda},
\tag{6}
$$
$$
a=\mathfrak r A
=\frac{\lambda}{2}\mathfrak r^2-3\omega\mathfrak r+C_0+3\omega,
\qquad
b=C_0a+\omega\mathfrak r(1-\mathfrak r).
\tag{7}
$$
4258 已普通排除第一整支 a=0，因而 a、A 是本 I0 上的实际单位，
且 b 属于 I0。
父稿 c813 已在本图普通支付整个 Theta。
本篇不重新证明这两项，也不迁入另一图的同名字头。

## 3. 仍是原加权 mean 的完整来源

置
$$
H=4\omega^2+4\omega+9,\quad
K=22\omega^2+7\omega+3,
$$
$$
M_3=12+8\omega+16\omega^2+128\omega^3,\quad
L_0=10+56\omega-8\omega^2.
\tag{8}
$$
M3 是固定三次多项式，不是实际公共矩 m_raw。

令
$$
\Phi=H\lambda\mathfrak r-2vK
-A\left(\frac{M_3}{\omega}A+L_0-24\lambda\mathfrak r\right).
\tag{9}
$$
父稿从同一真实 D 的完整矩阵给
$$
\boxed{\Phi=-\frac{2B\lambda^4}{\omega}\,
\tau_a(U\,Emean).}
\tag{10}
$$
其乘子是已付单位。
全部 self、Ev、D/d/F 变化和原幅度费用沿父稿保留。
所以 Phi 是一个完整原行，不能把它的某些系数另当作原零源。

## 4. 整个 C0 面的短普通付款

不除 C0。
由 (7) 字面有
$$
R_1:=\mathfrak r-1=\frac{C_0a-b}{\omega\mathfrak r},
$$
$$
R_2:=A-\lambda/2
=\frac{C_0}{\mathfrak r}
+R_1\left(\frac{\lambda}{2}-\frac{3\omega}{\mathfrak r}\right).
\tag{11}
$$
独立 a/A 定义时第二式保该定义差。

定义固定有限差商
$$
D_1=\lambda(H+12\lambda),\qquad
D_2=-\frac{M_3}{\omega}(A+\lambda/2)-L_0+24\lambda\mathfrak r.
\tag{12}
$$
直接展开 (9)，得到
$$
\Phi-\Phi(1,\lambda/2)=R_1D_1+R_2D_2.
\tag{13}
$$
这里第一参数是 rfrak，第二参数是 A，omega 未特化。
完整评价恰为
$$
\Phi(1,\lambda/2)=-F_C/\omega,
$$
$$
F_C=32\omega^5-28\omega^4+62\omega^3+9\omega^2-2\omega+3.
\tag{14}
$$
这是有理式的字面有限差，未选择 C0 的一个根。

为显示原乘子，记
$$
T_C=D_1+\left(\lambda/2-3\omega/\mathfrak r\right)D_2,
\qquad
Z_C=\frac{\omega D_2+aT_C}{\mathfrak r}.
$$
由 (11)–(14) 逐项得到
$$
\boxed{F_C=C_0Z_C-\frac b{\mathfrak r}T_C-\omega\Phi.}
\tag{15}
$$
所有分母只含原 omega 和 rfrak。

两个固定整数身份为
$$
64F_C=(128\omega^3-48\omega^2+200\omega+145)\Psi
+27(16\omega-9),
$$
$$
57=16\Psi-(16\omega+1)(16\omega-9).
\tag{16}
$$
因此令
$$
Q_C=128\omega^3-48\omega^2+200\omega+145,
$$
便有
$$
1539=[432+(16\omega+1)Q_C]\Psi-64(16\omega+1)F_C.
\tag{17}
$$
把 Psi=4lambda C0 和 (15) 代入，得完整 ordinary 身份
$$
\begin{aligned}
1539={}&
C_0\{4\lambda[432+(16\omega+1)Q_C]
-64(16\omega+1)Z_C\}\\
&+64(16\omega+1)
\left(\frac b{\mathfrak r}T_C+\omega\Phi\right).
\end{aligned}
\tag{18}
$$
故大括号除以 1539 是 C0 在原 I0 中的实际逆。
独立呈示产生的差按第 11 节回填。

(18) 排除整个 C0=0 层，含全部 nil；
不把固定二次 Psi 的约化点当作原证据。
此后 Psi 也由 4lambda C0 付款，没有倒未知 norm。

## 5. 实际 A 的整个首一二次

令
$$
c=C_0/\omega,\quad
\mathfrak r_*=1+cA,\quad
f_0=\omega+\frac{\omega}{B\lambda},\quad
h_*=\frac{C_0}{B\lambda}.
\tag{19}
$$
这里 c 是本节固定比值，不是原 C 点的权。

原 b 给准确差
$$
\mathfrak r-\mathfrak r_*=-\frac b{\omega\mathfrak r},
\qquad
f-(f_0-h_*A)=\frac b{B\lambda\mathfrak r}.
\tag{20}
$$
第二式还保 (5) 的独立定义费。
不付 b 的逆。

定义
$$
q(\mathfrak r,A)=
\lambda\mathfrak r^2-2(A+3\omega)\mathfrak r
+4B\lambda^2+8\omega.
\tag{21}
$$
它恰为 2(a-rfrak A)，所以是原定义身份。
在 rfrak* 处
$$
q(\mathfrak r_*,A)=h_2A^2+h_1A+h_0,
$$
$$
h_2=\frac{C_0\Theta}{4\omega^2},\quad
h_1=\frac{2(C_0v-\omega)}{\omega},\quad
h_0=\lambda+2C_0.
\tag{22}
$$
h2 的逆只使用 (18)、父稿 Theta 逆和原 omega 逆。

完整有限差为
$$
q(\mathfrak r_*,A)=q(\mathfrak r,A)
+\frac b{\omega\mathfrak r}
[\lambda(\mathfrak r+\mathfrak r_*)-2(A+3\omega)].
\tag{23}
$$
故
$$
q_A=A^2+q_1A+q_0,\qquad q_1=h_1/h_2,\quad q_0=h_0/h_2
\tag{24}
$$
是整个原来源的首一二次。
没有删 A=0 的规范代表；实际 A 单位仍由 4258 的原见证返回。
两根和全部重根/nil 均保在 (24) 中。

## 6. 第一条真实一次余式

在 (19) 的真实恢复后，(9) 成为
$$
\Phi_*=\Phi(\mathfrak r_*,A)
=u_2A^2+u_1A+u_0,
$$
$$
u_2=\frac{-128\omega^3+80\omega^2-56\omega+6}{\omega},
$$
$$
u_1=\lambda(16\omega^2-1)+\frac{27}{4\omega},\qquad
u_0=92\omega^3-8\omega^2+11\omega+3.
\tag{25}
$$
例如 u2=24lambda c-M3/omega，
u1=Hlambda c-L0+24lambda，u0=Hlambda-2vK；
这些式直接核出所有系数。

未恢复的 ordinary 桥明确是
$$
\boxed{\Phi_*=\Phi+
\frac{\lambda(H+24A)}{\omega\mathfrak r}\,b.}
\tag{26}
$$
因此不能在未取商环把 Phi* 冒称字面 Phi。

按同一个首一 (24) 短除，得到
$$
L_U=(u_0-u_2q_0)+(u_1-u_2q_1)A,
$$
$$
\boxed{\Phi_*=u_2q_A+L_U.}
\tag{27}
$$
(10)、(20)、(23)、(26)、(27) 给全部正反普通乘子。
没有把 LU 的常数和一次系数分别设为零。

## 7. 新用的完整剩余 mean：tau((U²−2U) Emean)

仍取父稿的真实四函数基
$$
\mathcal B=(\mathbf1,U,E,W),\qquad
E=U^2-2U,\quad W=(e_i-\alpha U)/s.
\tag{28}
$$
E 是函数，mean 仍写 Emean。
原 V 的行列式是
$$
-\frac{(U_c-U_b)(U_d-U_b)(U_d-U_c)}s,
$$
已付；故以下不是在泛域臆造的基。

父稿比较环中的 Gram 矩阵为
$$
\begin{pmatrix}
1&1&0&0\\1&2&0&0\\0&0&2B&0\\0&0&0&\omega
\end{pmatrix}.
\tag{29}
$$
乘法 UE、E²、EW 给 E 的完整乘法矩阵
$$
M_E=
\begin{pmatrix}
0&-2B&4B&2\omega B\\
0&2B&-2B&-2\omega B\\
1&0&2B\lambda&0\\
0&-2B&0&2\omega B
\end{pmatrix}.
\tag{30}
$$
全部 Ev/Ui-2 误差保到第 11 节。

同一个归一后 D 的矩阵仍是
$$
\mathcal D=
\begin{pmatrix}
2f&4f+4\mathfrak p&4\mathfrak p-2\mathfrak q&4\omega(1-\mathfrak p)\\
0&-2f-4\mathfrak p&2\mathfrak q-2\mathfrak p&\omega(4\mathfrak p-3)\\
\mathfrak p/B&\mathfrak q/B&4A&\omega(\mathfrak r-\mathfrak q)/B\\
1&4\mathfrak p-2&2(\mathfrak r-\mathfrak q)&4\omega(1-\mathfrak p)
\end{pmatrix},
\qquad
d=2f\mathbf1+(\mathfrak p/B)E+W.
\tag{31}
$$
其全部条目沿原 H0/J0/Li/Ji、i mean、self 和实际边恢复而来。
不新增一个任意 D。

由 (29)–(31) 可逐项算出
$$
\tau(E d)=2\mathfrak p,
$$
$$
\tau(E Dd)=4f\mathfrak p+8A\mathfrak p+
2\omega(\mathfrak r-\mathfrak q),
$$
$$
\tau(E d^2)=8f\mathfrak p+4\lambda\mathfrak p^2+2B\omega^2.
\tag{32}
$$
例如 tau(E Dd) 是 Dd 的 E 系数乘 2B；
最后一式也由 E³=4B²lambda、tau(E²W)=0、
tau(EW²)=2Bomega² 直接得出。

对任意真实函数 E，完整 mean 定义给
$$
\tau(E\,Emean)=
\operatorname{Tr}(M_E D^2)-2\tau(E Dd)-2\tau(E d^2)+4f\tau(E d).
$$
因此新的原行是
$$
\boxed{
\begin{aligned}
M_{\!E}={}&\operatorname{Tr}(M_E\mathcal D^2)
-16f\mathfrak p-24\lambda\mathfrak p^2+16\omega\mathfrak p\\
&-4\omega(\mathfrak r-\mathfrak q)-4B\omega^2.
\end{aligned}}
\tag{33}
$$
下标 ME 的矩阵与标量由上下文区分。
(33) 用同一个 D、d、f；没有新增 mean 或删掉 cross 项。

### 7.1 三个实际二次系数的有限定义

代入 (19)(20)，以及
$$
\mathfrak p=p_0+p_1A,\quad p_0=\omega/\lambda,\quad p_1=1/\lambda,
$$
$$
\mathfrak q=q^{op}_0+q^{op}_1A,\quad
q^{op}_0=\omega/\lambda,\quad q^{op}_1=(2+\omega c)/\lambda,
\tag{34}
$$
得到同一个
$$
\mathcal D_*=\mathcal D_0+A\mathcal D_1.
$$
D0、D1 就是 (31)(34) 的固定常数/一次系数；
无需选根或另解线性系统。

定义
$$
M_{\!E,*}=e_0+e_1A+e_2A^2,
\tag{35}
$$
其中完整有限公式为
$$
\begin{aligned}
e_0={}&\operatorname{Tr}(M_E\mathcal D_0^2)
-16f_0p_0-24\lambda p_0^2+16\omega p_0\\
&-4\omega(1-q^{op}_0)-4B\omega^2,\\
e_1={}&\operatorname{Tr}(M_E[\mathcal D_0\mathcal D_1+\mathcal D_1\mathcal D_0])
-16(f_0p_1-h_*p_0)-48\lambda p_0p_1\\
&+16\omega p_1-4\omega(c-q^{op}_1),\\
e_2={}&\operatorname{Tr}(M_E\mathcal D_1^2)
+16h_*p_1-24\lambda p_1^2.
\end{aligned}
\tag{36}
$$
这些是明确四阶矩阵的有限乘积，不是未定义的“存在系数”。
qop 不指首一二次的 q0/q1，也不指旧 p=0 面。

第二条实际一次余式为
$$
L_E=(e_0-e_2q_0)+(e_1-e_2q_1)A,
$$
$$
\boxed{M_{\!E,*}=e_2q_A+L_E.}
\tag{37}
$$
(20) 的 b 差和所有真实原费用一起保；
不把 (36) 三个系数当作分别为零的原源。

## 8. 原 i 节点 SN 的第三条一次余式

父稿已经从真正 i 节点 P/H 给
$$
S_N=2N_{\widetilde G}(g)-P(g),
$$
$$
\begin{aligned}
S_N={}&16z^2+8\omega z+2\omega(4\omega+1)\\
&-\mathfrak r(2f+3+2\omega)(4f+9+4\omega)\\
&+\frac{\mathfrak r^2}{B}(8A+4\omega-5-2\lambda\mathfrak r).
\end{aligned}
\tag{38}
$$
这里
$$
g=4(f+1)\mathbf1-(2f+3)U+kE+2W
$$
是实际 Gtilde 的 i 行，不是一个新自由查询。

代入 (19)(20)，完整多项式为
$$
S_{N,*}=n_0+n_1A+n_2A^2+n_3A^3.
\tag{39}
$$
各 nj 固定定义为 (38) 经该字面替换后的 A 系数。
最高系数可直接核为
$$
n_3=-8c h_*^2+\frac{c^2}{B}(8-2\lambda c).
\tag{40}
$$
本篇不支付 n3、任何判别式或新低头。

同一个 (24) 的完整短除给
$$
\begin{aligned}
L_N={}&n_0-n_2q_0+n_3q_1q_0\\
&+[n_1-n_2q_1+n_3(q_1^2-q_0)]A,
\end{aligned}
$$
$$
\boxed{S_{N,*}=(n_3A+n_2-n_3q_1)q_A+L_N.}
\tag{41}
$$
这保一条实际行及其全根二次环境，绝不拆其两个系数。

## 9. 全三行的同一个二元模与原 mean/节点反向

写
$$
L_j=B_j+A_jA,\qquad j=U,E,N.
$$
在完整首一二次环 (24) 中，理想 (LU,LE,LN)
作为系数底环模精确由六列给出：
$$
\mathcal M=
\left[
\begin{array}{cc|cc|cc}
B_U&-q_0A_U&B_E&-q_0A_E&B_N&-q_0A_N\\
A_U&B_U-q_1A_U&A_E&B_E-q_1A_E&A_N&B_N-q_1A_N
\end{array}
\right].
\tag{42}
$$
每一对是 Lj、A Lj 在基 (1,A) 中的完整系数。
这里是乘 1 和 A，没有除 A。
因为 A²=-q1A-q0，任意更高 A 倍数仍由这六列生成。

式(43)先指首一二次环境中的这三行商；原 A/r 的支持局部化及其它实际源随后同点施加。
所以这个三行商作为系数底环模精确为
$$
R^2/\operatorname{im}\mathcal M.
\tag{43}
$$
不声称六列满秩，不倒任何子式，也不将 Aj=Bj=0 当成原条件。

反向回到完整四 mean 时，i mean 的原头 Bk 已在父稿恢复，
tau(Emean)=0 恰由 b=0 和已付 a 返回。
(27)、(37) 返回原 tau(U Emean)、tau(E Emean)。
此外有字面的真实函数关系
$$
\tau(W\,Emean)
=\omega\,[E_i-\tau(U\,Emean)].
\tag{44}
$$
实际 V 与四权均已付，因此四个加权配对
tau(Emean)、tau(U Emean)、tau(E Emean)、tau(W Emean)
通过原 V 伴随返回四个 Ej。
这一步保全部原权和 Ui 定义差，不需要新的 mean 头。

原节点仍是
$$
F_{P,i}=P(g)+8\widetilde\chi,\qquad
F_{H,i}=N_{\widetilde G}(g)+4\widetilde\chi.
\tag{45}
$$
沿 (38) 有
$$
2F_{H,i}-F_{P,i}=S_N.
\tag{46}
$$
所以在保 FP,i 时，(41) 普通返回完整 FH,i，反之亦然。
不能只保 SN 而删 (45) 的 P 或真实相对幅度定义。
其它所有原 P/H/K/RNC/28 源继续共同保留。

## 10. 固定四列给真正首一十六次纯权源

本节不执行任何消元。
把 (22) 正乘实际旧单位，定义两个完整整数多项式
$$
Q=16\omega^2\lambda\,q(\mathfrak r_*,A)
=\Psi\Theta A^2+8\omega(\Psi v-4\omega\lambda)A
+8\omega^2(2\lambda^2+\Psi),
\tag{47}
$$
$$
\begin{aligned}
U={}&4\omega\Phi_*\\
={}&(-512\omega^3+320\omega^2-224\omega+24)A^2\\
&+(64\omega^4+64\omega^3-4\omega^2-4\omega+27)A\\
&+368\omega^4-32\omega^3+44\omega^2+12\omega.
\end{aligned}
\tag{48}
$$
U 在此只是整数多项式名；原四向量 U 的含义在其它节不变。

原未恢复桥必须保为
$$
Q=16\omega^2\lambda\,q(\mathfrak r,A)
+\frac{16\omega\lambda}{\mathfrak r}b
[\lambda(\mathfrak r+\mathfrak r_*)-2(A+3\omega)],
$$
$$
\boxed{U=4\omega\Phi+\frac{4\lambda(H+24A)}{\mathfrak r}\,b.}
\tag{49}
$$
故 Q、U 的全部原乘子明确，非只商中成立。

固定 S4(omega) 的列顺序为
$$
Q,\ AQ,\ U,\ AU
$$
在 1,A,A²,A³ 上的升幂系数。
定义
$$
\mathcal R_{16}(\omega)=\det S4(\omega)\in\mathbf Z[\omega].
\tag{50}
$$
每列的 omega 次数至多四。
伴随第一列给字面
$$
\mathcal R_{16}=(c_0+c_1A)Q+(d_0+d_1A)U.
\tag{51}
$$
只正乘 det，不反 det 或其因子。

最高 omega 四次层的两多项式分别是
$$
Q_4=16(16A^2-16A+9),\qquad U_4=16(4A+23).
$$
因此 omega16 的系数是
$$
16^4\det
\begin{pmatrix}
9&0&23&0\\
-16&9&4&23\\
16&-16&0&4\\
0&16&0&0
\end{pmatrix}.
\tag{52}
$$
沿末行展开，内行列式等于
$$
16\,[9\cdot16+23\cdot432]=161280.
$$
所以
$$
\boxed{[\omega^{16}]\mathcal R_{16}
=2^{25}\,3^2\,5\,7\ne0.}
\tag{53}
$$
这是真正整数最高层证明，不是只在某个参数点观察非零。

因此 (51) 除以 (53) 这个非零 QQ 常数，
给整个 I0 上的真实首一十六次纯权必要式。
其低次、重根和全部参数纤维均保留；
没有付一个新未知参数最高头。

### 10.1 明列有限核的准确界

先取完整 Q[omega]/(R16)。
长度恰为 16，支持局部化是有限 Artin 代数的 Fitting 直和因子，
长度不增加，所有 nil 保留。

其上原纯权 omega/lambda/v/(1+2omega)、Dt、
已付款的 Theta/Psi 等支持均依法返回。
再添整个 (24) 首一 A 二次，保原 A 和 rfrak 的实际支持。
随后添完整有序二次
$$
\Delta_U^2=9t^2+4t+4,\quad
t=\frac v{2\lambda},\quad
U_{c,d}=(2-t\pm\Delta_U)/2,
$$
$$
a_{c,d}=1/4\pm3t/(4\Delta_U).
\tag{54}
$$
所得 normalized 权/Gram 比值核长度至多
$$
\boxed{16\cdot2\cdot2=64.}
\tag{55}
$$
f/k/pfrak/qfrak/全部六边由同点公式恢复，不再重复计数。
再取 (42) 的完整商和其余原源只会减少这个明列核。

若把实际相对幅度
$$
\zeta=\eta/\delta
$$
也列入，原 chi=eta³ 与 (2) 给 chitilde=zeta³；
(45) 给整个首一三次
$$
\zeta^3+P(g)/8=0.
\tag{56}
$$
保原 eta/delta 单位和全部定义差后，该明列核长度至多
$$
\boxed{3\cdot64=192.}
\tag{57}
$$
不选择三个根中的一个。
原 P(g) 的单位是由 (45) 与旧 chitilde 支付，不是先假定。

(55)(57) 不包括 delta 本身、实际位置 w/四活动点、Gamma、tau0、
实际 K 列匹配或未列矩阵轨道。
任意固定 Artin 系数底环的相同明列核，长度界再乘该底环长度。
支持局部化及任意后续商通常不自由，本篇没有称其自由 64 或 192。

## 11. 完整原费用、尺度和同点回填

### 11.1 真函数基、矩恢复和 self

V 由 (28) 的实际四个函数形成。
其 inverse 使用旧 rest 差和 s 的原 ordinary 见证。
Dact=V^-1(Gtilde diag(a))V 是实际矩阵；
(31) 与它的差逐项沿父稿 i 行、四低 H、i mean、
TrD=sum aj Gjj、Tr(M_U D)=sum aj UjGjj 返回。

MEact 是实际 E=U²−2U 的乘法矩阵。
(30) 与 MEact 的差不设为零：
它由真实四矩、rest 三次及
Ev/r²=e、Ui-2 的有限差给出。
例如 UE 的比较误差是
4e[U-t1-(2-t)ei]，其余逐项用同一实际乘法。
e²/e³、独立 self 和它们的混合乘积全部保。

### 11.2 新 trace 的完整非交换二次差

设 Dact=Dcal+epsilonD，MEact=ME+epsilonE。
则
$$
\begin{aligned}
&\operatorname{Tr}(MEact\,Dact^2)-\operatorname{Tr}(ME\,Dcal^2)\\
={}&\operatorname{Tr}(ME[Dcal\,epsilonD+epsilonD\,Dcal+epsilonD^2])\\
&+\operatorname{Tr}(epsilonE[Dcal+epsilonD]^2).
\end{aligned}
\tag{58}
$$
两不交换的混合项不能少一项。

d、F 随同一实际 G 改变。
完整 mean 差为
$$
\begin{aligned}
\Delta Emean={}&\Delta evec-2D\Delta d-2(\Delta D)d
-2(\Delta D)(\Delta d)\\
&-4d\Delta d-2(\Delta d)^2
+4F\Delta d+4(\Delta F)d+4(\Delta F)(\Delta d).
\end{aligned}
\tag{59}
$$
新加权函数的差也必须保：
$$
\Delta(U^2-2U)=2(U-1)\Delta U+(\Delta U)^2.
\tag{60}
$$
先用旧 aE 乘 (59)，再加实际新旧 aE 的有限乘积差乘新 mean。
这给 (33)(35)(37)(44) 全部原标签，包含所有平方费用。

### 11.3 b 恢复和三次节点

固定恢复顺序是：
omega/lambda/v/B/C0，
再 rfrak/A/pfrak/qfrak/f，
最后 (19)(24) 与三条余式。
每次用
X^n-Y^n=(X-Y)sum X^(n-1-j)Y^j
作有限差，并保所有混合项。

(20) 先给 rfrak、f 的真实差；
(34) 给 pfrak、qfrak 的真实差。
将它们代入 (31)，得到逐条 epsilonD，
再由 (58)(59) 正乘返回。
(38) 的三次差也按同一顺序处理，不只在 zero-mean 商中引用。

原 P 的查询差是
3T_P(V,V,epsilon)+3T_P(V,epsilon,epsilon)+P(epsilon)；
N 的差是 CN(V,epsilon)+N(epsilon)，
矩阵改变时再加 N_DeltaG(V+epsilon)。
所以 (41)(45)(46) 都保完整原 i 节点费用。

原 i 节点的实际倍率仍是 Gamma_i³ P 与 Gamma_i² H。
从 G 到 Gtilde 的比较再保 delta³；
Ui²/Ui³ 的差和真实 Gamma/K/查询定义差不省略。
原公共矩仍是 m_raw=tau0²/eta，tau0=gamma_w，
本篇 M3、ME 或 zeta 不代替它们。

### 11.4 新逆和所有未知零头

唯一新逆 C0 由 (18) 明确给出。
h2 只用它、父稿 Theta 与旧 omega 支付。
其它一切逆仍用原实际 inverse-error；
没有倒 R16、任一六列子式、Aj/Bj、n3 或判别式。

(42) 始终保一个实际 A 和整个 qA。
所有头共同零、重根、nil 以及不同原 primitive 图都保留。
两图按父稿完整 Sym5/K/Gamma/公共尺度同态运输；
本篇 normalized 比值不改变原全无穷覆盖。

最终原输入包含 qA、三条实际余式及原节点 P，
连同原剩余 P/H/四 mean/K/RNC/全部 28 源和 FbarZ 的同点恢复。
没有删除 EZ/FbarZ，没有把未列坐标算入 (55)(57)，
也没有以必要有限核代替整个原图的 ordinary 排空。
