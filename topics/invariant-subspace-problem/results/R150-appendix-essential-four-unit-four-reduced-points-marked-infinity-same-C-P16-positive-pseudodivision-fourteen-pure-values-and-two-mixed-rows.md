# R150：唯一 2+2 总和二面的 marked∞ 同九元 P16 正乘伪除法、两个真实混合行与十四个无辅助 C 值

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-12-01（UTC）。  
性质：完整纯证明；数学程序、导入、AST、pilot 和执行次数均为 0。

## 1. 范围与不重复的来源

本篇只在 essential-four、rank H4、四个约化活动单位点与一个孤立零点、
四条零点邻边非零、实际 m 非零、唯一 2+2 半权分拆，以及实际总和二整面工作：
$$
a+b=c+d_{\rm wt}=\frac12,\qquad
\mathcal T_{\rm phys}=\sum_{i=A}^D U_i-4m=0.
\tag{1}
$$
两条半权是本篇命名面的原定义。不能把本篇原 P 的块公式迁到一般四权。

直接来源：

- 总和二整面七原值，blob **4c00165d90364e2dd2f443de877fddaa2ed9e43b**。
- 同面五 P/三 H jet，canonical **1eadcaa465b01b0b32bbebb42551baf1e2070593**。
- 同九元真实 P16/三十二行，blob **2feb72ea75d35ab2b37d6a7433b95e63b76a0961**，尤其(11)–(21)、(27)–(32)。
- 十三行零点位置模型，blob **3812a7c1dbefe5ec0ec02cf5e9e2f4459d8894aa**。
- marked∞ 的线性 g 十三行、十四行双向，canonical **ac8c7f4e2358234ba8a10e4244014efec557045e**。
- 全同块零差排除，canonical **0b71e65d3ebcb7a83ea3ae83cf23c9dd7f05638b**。

前五 P、前三 H 及其已付二次头都已经登记。
本篇不把它们重新列为新的原来源，也不重开任何冻结数学入口。

新增接口是：在同一 marked∞ 帧、同一实际权/幅度和同一九元 C 上，
先以六步正乘伪除法把全部十六 P 系数改写为三个混合 C 行与十三个不含辅助 C 的实际值；
第11节再用真实块方向，将其压成两个混合 C 行与十四个无辅助 C 值。
真实 N(1)=0 自项和真实块配对行均明确保留，不能在裸十四行自由 C 商中免费加入。

这些无 C 值仍依赖真实位置、权、幅度和固定 K。
本篇不称它们为纯位置方程，不声称独立、零维或排空。

## 2. 同一 marked∞ 原帧和全旧单位

沿 marked∞ 稿，原零点已经送到新无穷远：
$$
\mathsf w'=\gamma_w e_5,\qquad
\mathsf u_i'=\gamma_i'\mathbf v(x_i),\qquad
\mathbf v(T)=(1,T,\ldots,T^5)^{\mathsf T}.
\tag{2}
$$
仍写 K 代表该帧的真实 K′。这是同一原固定 K 的已刊可逆基变换，不是任取新 K。

四个活动点有限，取
$$
g(T)=\prod_i(T-x_i)=T^4+g_3T^3+g_2T^2+g_1T+g_0.
$$
所有 γ 和真实支撑差均是原旧单位。定义
$$
n_f=K^{-1}(g_0,g_1,g_2,g_3,1,0)^{\mathsf T},\qquad
n_w=K^{-1}(0,g_0,g_1,g_2,g_3,1)^{\mathsf T}.
\tag{3}
$$
支撑约定是正的 Yg，活动对偶使用正的 Y²g/(X−x_iY)。

为避免同一字母混淆，记
$$
A=ab,\quad B=cd_{\rm wt},\quad h=b-a,\quad k=d_{\rm wt}-c.
\tag{4}
$$
本图已付 A、B、A−B、h、k、γw 及实际同块邻差 U_A−U_B、U_C−U_D。
其中 A−B 和 h/k 的范围沿总和二稿所引整个唯一 2+2 原证明，
不从某个旧等内边分量迁移单位。

由两半权定义，
$$
h^2=\frac14-4A,\quad k^2=\frac14-4B,\quad
Ak^2-Bh^2=\frac{A-B}{4}.
\tag{5}
$$

以下先用圆圈表示由(2)及同一个 K 形成的精确实际几何：
$$
q_i^\circ(T)=K(\mathsf u_i',\mathbf v(T)),\quad
R^\circ(T)=K(\mathsf w',\mathbf v(T)),
$$
$$
G^\circ_{ij}=K(\mathsf u_i',\mathsf u_j'),\quad
U_i^\circ=K(\mathsf u_i',\mathsf w'),\quad
m^\circ=\tau U^\circ.
\tag{6}
$$
固定曲线自极给 K55=K54=0，故 R° 的次数至多三；本文保全部降头面。

## 3. 真 P 张量、完整 C 和实际误差

取
$$
D^\circ=G^\circ\operatorname{diag}(a,b,c,d_{\rm wt}),\quad
d^\circ=D^\circ1,\quad F^\circ=\tau d^\circ/2.
$$
P 和 N 始终为已刊完整原型：
$$
P(Z)=\frac12\tau Z^3-\frac32(\tau Z)\tau Z^2+(\tau Z)^3,
$$
$$
N_{G^\circ}(Z)=\frac12\tau[(d^\circ-F^\circ)Z^2]
-\tau Z\,\tau(d^\circ Z)+F^\circ(\tau Z)^2
+\frac14\tau(ZD^\circ Z).
\tag{7}
$$
令 B_N 为未除二的 cross polar。真实矩阵 C° 定义为
$$
X^{\mathsf T}C^\circ Y
=B_N(q^\circ(X),q^\circ(Y))
+2m^\circ R^\circ(X)R^\circ(Y).
\tag{8}
$$

保同一个辅助九元：
$$
C^\flat=\lambda'\sum_\nu c_\nu D'^\nu,\qquad
\lambda'=2m\gamma_w^2,\qquad
C^\circ=C^\flat-\mathcal E,\qquad
\mathcal E=\Delta C'-\Xi_C'.
\tag{9}
$$
这里 m 允许暂独立，Δm=m−m°；
所有 ΔC、Xi、原 H/四 mean 以及列/Gram 定义差都照 marked∞ 稿完整保留。

特别 ΔC 的原运输含：
$$
\begin{aligned}
X^{\mathsf T}\Delta C\,Y={}&
B_{N,G^\circ}(\Delta q(X),q^\circ(Y))
+B_{N,G^\circ}(q^\circ(X),\Delta q(Y))\\
&+B_{N,G^\circ}(\Delta q(X),\Delta q(Y))
+B_{N,\Delta G}(q(X),q(Y))\\
&+2\Delta m R(X)R(Y)\\
&+2m^\circ\{\Delta R(X)R(Y)+R^\circ(X)\Delta R(Y)\}.
\end{aligned}
\tag{10}
$$
不丢二次列差，也不固定住随原 G 变化的 D、d、F。

记原完整十五次式为 $\mathcal P$，精确几何式为
$$
\mathcal P^\circ(T)=P(q^\circ(T))+R^\circ(T)^3,\qquad
E_P=\mathcal P-\mathcal P^\circ.
$$
若 P3 为对称三线性极化，则完整误差是
$$
\begin{aligned}
E_P={}&3P_3(q^\circ,q^\circ,\Delta q)
+3P_3(q^\circ,\Delta q,\Delta q)+P_3(\Delta q,\Delta q,\Delta q)\\
&+\Delta R\{R^2+RR^\circ+(R^\circ)^2\}.
\end{aligned}
\tag{11}
$$

## 4. 六个真实对偶及字面 N(1) 自项

取
$$
z_i=\frac{K^{-1}\operatorname{coef}(g(T)/(T-x_i))}
{\gamma_i'g'(x_i)},\qquad h_1=\sum_i z_i.
\tag{12}
$$
全部分母是原尺度和支撑差。准确有
$$
q_i^\circ(z_j)=\delta_{ij},\quad R^\circ(z_i)=0,\quad
q_i^\circ(h_1)=1,\quad R^\circ(h_1)=0.
\tag{13}
$$
因此 h1 不是新的自由方向。

对任意原 G，τ1=1 和 τd=2F 直接给
$$
N_G(1)=\frac F2-2F+F+\frac F2=0.
\tag{14}
$$
于是，未施 H/mean 零理想就有
$$
n_f^{\mathsf T}C^\circ h_1=0,\qquad
n_w^{\mathsf T}C^\circ h_1=0,\qquad
h_1^{\mathsf T}C^\circ h_1=0.
\tag{15}
$$
第一式来自 q°(nf)=R°(nf)=0。
第二式来自 C°nw=2m°γw²Ke5 及 h1ᵗKe5=0。
第三式是(14)，不是由曲线上 H 消失推出任意外部方向的导数条件。

所以 Cflat 的三个准确费用为
$$
v^{\mathsf T}C^\flat h_1=v^{\mathsf T}\mathcal E h_1,
\qquad v=n_f,n_w,h_1.
\tag{16}
$$
对 nw，旧整零列里的 −2Δmγw²Ke5 项与 h1 配对字面为零。
其余原归一行仍完整保 Δm；本文没有删掉该定义误差。

尤其如果把 Cflat 暂当自由九元矩阵，则必须保真实额外行
$$
h_1^{\mathsf T}C^\flat h_1=h_1^{\mathsf T}\mathcal E h_1.
\tag{17}
$$
仅有裸 marked∞ 十四行，并不在本篇被宣称自动给出(17)。

## 5. 最高 Q 头的准确旧付款，不反规范代表

按真 q° 定义
$$
\xi=q_A^\circ-q_B^\circ,\qquad \upsilon=q_C^\circ-q_D^\circ,\qquad
Q=A\xi^2-B\upsilon^2.
\tag{18}
$$
其 T10 系数记 q：
$$
\xi_\infty=(U_A^\circ-U_B^\circ)/\gamma_w,\quad
\upsilon_\infty=(U_C^\circ-U_D^\circ)/\gamma_w,\quad
q=A\xi_\infty^2-B\upsilon_\infty^2.
$$
本节 q 是标量最高系数，不是四维测试向量 q°。

令
$$
\Theta=h\xi_\infty+k\upsilon_\infty.
$$
由两半权定义逐项相加，
$$
2\gamma_w\Theta
=\sum_iU_i^\circ-4m^\circ
=\mathcal T_{\rm phys}-\sum_i\Delta U_i+4\Delta m.
\tag{19}
$$
故 Θ 是实际命名面及原定义差的有限组合。

由(5)有完整字面式
$$
k^2q-\frac{A-B}{4}\xi_\infty^2
=B(h\xi_\infty-k\upsilon_\infty)\Theta.
\tag{20}
$$
保真正的旧单位
$$
\Delta=U_A-U_B,\quad
\Delta^\circ=U_A^\circ-U_B^\circ,\quad
E_\Delta=\Delta-\Delta^\circ.
$$
定义只含旧逆的见证
$$
e_q=\frac{4k^2\gamma_w^2}{(A-B)\Delta^2}.
$$
则未取原定义商的准确付款是
$$
\boxed{
1-qe_q=
\frac{E_\Delta(\Delta+\Delta^\circ)}{\Delta^2}
-\frac{4B\gamma_w^2(h\xi_\infty-k\upsilon_\infty)}
{(A-B)\Delta^2}\Theta
=:\epsilon_q.}
\tag{21}
$$
这不是把 q 的规范代表直接宣布为单位。
q 的每个后续正幂都以(21)作有限普通返回。
本篇实际伪除法完全不使用 q 的逆。

## 6. 与同一 C h1 相接的十五次式

令
$$
\mathfrak u^\circ=AG^\circ_{AB}-BG^\circ_{CD},\qquad
E=A(d_A^\circ-d_B^\circ)\xi+B(d_C^\circ-d_D^\circ)\upsilon,
$$
$$
S_3=Ah\xi^3+Bk\upsilon^3,\qquad
\mathscr M=2(aq_A^\circ+bq_B^\circ-cq_C^\circ-d_{\rm wt}q_D^\circ).
$$
这里 $\mathscr M$ 是真实两块均值差，仍是六维线性型。
两半权的完整原公式是
$$
P(q^\circ)=\frac32\mathscr M Q+2S_3,\qquad
(C^\circ h_1)^{\mathsf T}X=\frac{\mathfrak u^\circ}{2}\mathscr M(X)+E(X).
\tag{22}
$$
立方项加号对应本篇 h=b−a、k=dwt−c，不能换用相反约定。
第一式可直接把 P 写成 τ(q−τq)³/2，按两块展开；
第二式沿完整(7)，使用
$$
B_N(Z,1)=\frac12\tau[(d^\circ-2F^\circ)Z],\qquad
a d_A^\circ+b d_B^\circ-F^\circ=\mathfrak u^\circ.
$$
两条都在精确几何定义中成立，未先施 mean 或 P 的零理想。

定义不含 C 的真实十五次多项式
$$
F_{15}=QE-\frac{2\mathfrak u^\circ}{3}S_3
-\frac{\mathfrak u^\circ}{3}(R^\circ)^3.
\tag{23}
$$
沿曲线，(22)给字面式
$$
\boxed{
Q(C^\circ h_1)^{\mathsf T}\mathbf v-F_{15}
=\frac{\mathfrak u^\circ}{3}\mathcal P^\circ.}
\tag{24}
$$
这就是 2feb(17)，全真实权/幅度不变。

若 g_scale 暂作为独立原尺度，保原
$$
\mathfrak u^\circ=2g_{\rm scale}-\epsilon_u,\qquad
\iota=(2g_{\rm scale})^{-1},\qquad
\iota\mathfrak u^\circ=1-\iota\epsilon_u,
\tag{25}
$$
其中 $\epsilon_u$ 是 2feb(31) 的 Eg、ΔG_AB、ΔG_CD 的准确组合。
不额外反 $\mathfrak u^\circ$ 的规范代表。

## 7. 固定六步正乘伪除法

对任意次数至多十五的 S(T)，定义两个线性多项式算子 D#、Rem#：
初置 A0=S、B0=0，依 j=5,4,…,0 顺序，每一步令
$$
c_j=[T^{10+j}]A,\qquad
A_{\rm new}=qA-c_jT^jQ,\qquad
B_{\rm new}=qB+c_jT^j.
\tag{26}
$$
六步后记 D#S=B、Rem#S=A。全部只是加、乘、系数提取：
$$
\boxed{
q^6 S=Q\,D^\#S+\operatorname{Rem}^\#S,\quad
\deg D^\#S\le5,\quad \deg\operatorname{Rem}^\#S<10.}
\tag{27}
$$
该式在任意底环、包括 q=0 与所有 nil 上字面成立。
算子对 S 的十六个系数线性，系数是 Q 的完整系数多项式。

对任意次数至多五的 L，还字面有
$$
D^\#(QL)=q^6L,\qquad \operatorname{Rem}^\#(QL)=0.
\tag{28}
$$
可逐个单项 L=T^j 沿(26)验证，或在通用整数多项式环作同一六步归纳；
未用商环无零因子。

对(23)取
$$
L^\#=D^\#F_{15},\qquad R^\#=\operatorname{Rem}^\#F_{15},
\qquad \ell^\#=\operatorname{coef}_{0..5}L^\#.
\tag{29}
$$
系数向量 ell# 不依赖九个辅助 C 坐标。

定义完整混合残差向量
$$
\rho^\#=q^6 C^\flat h_1-\ell^\#.
\tag{30}
$$
对(24)应用(27)(28)，准确得到
$$
\boxed{
\rho^\#=q^6\mathcal E h_1+
\frac{\mathfrak u^\circ}{3}
\operatorname{coef}_{0..5}D^\#(\mathcal P-E_P),}
\tag{31}
$$
$$
\boxed{
R^\#=-\frac{\mathfrak u^\circ}{3}
\operatorname{Rem}^\#(\mathcal P-E_P).}
\tag{32}
$$
这给全部六个混合系数与十个余式系数的实际原标签。
特别不是只在 P=0 商中声称这些新值来自 P。

反向的完整正乘式是
$$
\boxed{
\mathfrak u^\circ q^6\mathcal P
=3Q(\rho^\#)_{\rm pol}-3R^\#
-3q^6Q(\mathcal E h_1)^{\mathsf T}\mathbf v
+\mathfrak u^\circ q^6 E_P.}
\tag{33}
$$

## 8. 无新头的全六方向重建

对任意六维协向量列 rho，直接由四个 Lagrange 对偶及 g4=1 得
$$
\begin{aligned}
\rho={}&\sum_{i=A,B,C}\rho^{\mathsf T}z_i\,K(\mathsf u_i'-\mathsf u_D')
+(\rho^{\mathsf T}h_1)K\mathsf u_D'\\
&+(\rho^{\mathsf T}n_f)K(e_4-g_3e_5)
+(\rho^{\mathsf T}n_w)Ke_5.
\end{aligned}
\tag{34}
$$
这里 K 作用于列向量，不是再添一个 K 配对标量。

证明也可不诉诸任何新行列式：
先减去 Σ_i rhoᵗz_i K ui′。
剩余协向量与四个 z_i 配对都为零。
这些 z_i 的 K 像是次数≤3的全 Lagrange 基，所以剩余向量为
K(c4e4+c5e5)。
与 nf、nw 配对依次给 c4=rhoᵗnf、c5=rhoᵗnw−g3rhoᵗnf。
最后用 z_D=h1−z_A−z_B−z_C 即得(34)。
唯一分母已经在(12)付款，未反任何新的 minor。

现在置
$$
r_i=(\rho^\#)^{\mathsf T}z_i,\quad i=A,B,C,
$$
$$
t_f=(\ell^\#)^{\mathsf T}n_f,\quad
t_w=(\ell^\#)^{\mathsf T}n_w,\quad
t_1=(\ell^\#)^{\mathsf T}h_1,
$$
$$
\beta_v=v^{\mathsf T}\mathcal E h_1,\qquad v=n_f,n_w,h_1.
\tag{35}
$$
由(16)完整有
$$
(\rho^\#)^{\mathsf T}v=q^6\beta_v-t_v.
\tag{36}
$$
因此(34)对 rho# 给
$$
\begin{aligned}
\rho^\#={}&
\sum_{i=A,B,C}r_iK(\mathsf u_i'-\mathsf u_D')
+(q^6\beta_{h_1}-t_1)K\mathsf u_D'\\
&+(q^6\beta_{n_f}-t_f)K(e_4-g_3e_5)
+(q^6\beta_{n_w}-t_w)Ke_5.
\end{aligned}
\tag{37}
$$
正反向均是有限普通组合，所有定义差与 nil 保留。

三个 t 值不含九个辅助 C；三个 r_i 对同一 Cflat 一次。
若要显式写其矩阵行，沿(9)为
$$
r_i=q^6\lambda'\sum_\nu c_\nu z_i^{\mathsf T}D'^\nu h_1
-(\ell^\#)^{\mathsf T}z_i.
\tag{38}
$$
没有另取新的 C 或共同尺度。

## 9. 普通双向与真实自项行的保留

在全部原 H/四 mean、实际定义差、命名面及旧单位证书下，
(31)(32)(36)给
$$
(\operatorname{coef}_{0..15}\mathcal P)
\Longleftrightarrow
(\operatorname{coef}_{0..9}R^\#,\ t_f,t_w,t_1,\ r_A,r_B,r_C)
\tag{39}
$$
作为与那些原来源合并后生成的普通理想相同。

反向具体先以(37)恢复 rho#，再用(33)。
为了清除(33)左侧的正乘头，取
$$
v_*=\iota e_q^6,\qquad
\epsilon_*=1-\mathfrak u^\circ q^6v_*
=\iota\epsilon_u+
(1-\iota\epsilon_u)\epsilon_q
\sum_{j=0}^5(1-\epsilon_q)^j.
\tag{40}
$$
由(21)(25)，epsilon* 是旧原来源的显式有限组合。
故对(33)右侧记 B_P，完整普通回返就是
$$
\boxed{\mathcal P=v_* B_P+\epsilon_*\mathcal P.}
\tag{41}
$$
末项的原生成元是 epsilon_q/epsilon_u，其乘子允许含 P；
这不是循环论证。
没有局部化一个未付位置头，也没有平方自由化任何命名面。

若只保自由辅助 C 的必要矩阵，须把(17)另列为实际行。
在 marked∞ 的十四行、该自项行、三个(38)上，
再接十三个不含 C 的值 R#十系数及 t_f,t_w,t_1，
得到本节的完整中间呈示；第11节再用一个真实块配对行替换一个 mixed 行。
不以裸十四行中的某个未证关系代替(17)。

这些行与值的数目不意味着独立，也不自动给位置维数界。
本篇不会从它们的数目宣称有限或空性。

## 10. 原层范围、交换及未完成问题

(39)只改变原 P16 的呈示。
原零点第二矩、全部真实 K 边、四个活动 C/H 同 m、
其余 mean、rank、尺度、唯一半权分拆和总和二条件继续完整保留。

所有构造都在同一 marked∞ 帧的真实四个点上进行。
四个标签仍带原两块；没有选一个根、一个数域嵌入或一条复分支。
旧六个 R 图和 marked∞ 的普通覆盖继续有效，
不用 Q 的判别式、整多项式 norm 或任何新支持逆。
交换块或重新选择活动对偶，依旧以实际原列及中心误差运输。

到本节，完整 P16 已有十三个无辅助 C 值和三个 mixed 行的全正乘呈示。
下面保同一原来源，利用第二个准确块配对再减少一个 mixed 行。
所有值仍含原权与实际幅度，其与 marked∞ 十三位置行及固定 K 的进一步相容仍开放。

## 11. 真实块配对将最终接口压成十四个无 C 值与两个 mixed 行

### 11.1 两个真实 C 行及全部定义费用

取同一组已付实际对偶的块方向
$$
h_E=z_A+z_B-z_C-z_D.
\tag{42}
$$
其四个真实 q 值是 (1,1,−1,−1)，R°(hE)=0。
因此第6节的块均值差满足 $\mathscr M(h_E)=2$，而 $E(h_E)=0$。
由完整(22)，未施 P 或 mean 零理想，就有
$$
\boxed{h_E^{\mathsf T}C^\circ h_1=\mathfrak u^\circ.}
$$
保(9)后，准确回到同一个辅助九元是
$$
\boxed{
h_E^{\mathsf T}C^\flat h_1-\mathfrak u^\circ
=h_E^{\mathsf T}\mathcal E h_1.}
\tag{43}
$$
右端是实际 ΔC−Xi 的双向旧费用，不是新添的裸零关系。
这是继(17)之后的第二个实际行。两行都必须跟同一实际定义相接；
裸 marked∞ 十四行在本文没有被宣称自动给它们。

作为可用的普通单位核，精确实际 C° 在 (h1,hE) 上的二阶 Gram 行列式是
$$
\det
\begin{pmatrix}
h_1^{\mathsf T}C^\circ h_1&h_1^{\mathsf T}C^\circ h_E\\
h_E^{\mathsf T}C^\circ h_1&h_E^{\mathsf T}C^\circ h_E
\end{pmatrix}
=-(\mathfrak u^\circ)^2.
\tag{44}
$$
这里不需要对右下角另作归一或取逆。
若记 e11=h1ᵗ𝓔h1、e12=hEᵗ𝓔h1，以及 d22=hEᵗCflat hE，
则辅助矩阵的行列式加 $(\mathfrak u^\circ)^2$ 准确等于
$e_{11}d_{22}-2\mathfrak u^\circ e_{12}-e_{12}^2$。
故(44)也有保全平方误差的普通回返；
$\mathfrak u^\circ$ 的逆仍只使用(25)的旧见证。

### 11.2 新纯值与完整六方向恢复

新增不含辅助 C 的值
$$
t_E=(\ell^\#)^{\mathsf T}h_E-q^6\mathfrak u^\circ,\qquad
\beta_E=h_E^{\mathsf T}\mathcal E h_1.
$$
由(30)(43)，
$$
\boxed{(\rho^\#)^{\mathsf T}h_E=q^6\beta_E-t_E.}
\tag{45}
$$
特别，(31)给 tE 的原 P 来源为
$$
t_E=-\frac{\mathfrak u^\circ}{3}
h_E^{\mathsf T}\operatorname{coef}_{0..5}
D^\#(\mathcal P-E_P).
$$
全部原 H/mean/定义费用已经在(43)(45)中保留，
不把一个取商后的 C 配对反称为全原字面式。

由 h1±hE=2(zA+zB)、2(zC+zD)，
同一六方向重建(34)可以准确写成
$$
\begin{aligned}
\rho={}&
(\rho^{\mathsf T}z_A)K(\mathsf u_A'-\mathsf u_B')
+(\rho^{\mathsf T}z_C)K(\mathsf u_C'-\mathsf u_D')\\
&+\frac{\rho^{\mathsf T}h_1+\rho^{\mathsf T}h_E}{2}K\mathsf u_B'
+\frac{\rho^{\mathsf T}h_1-\rho^{\mathsf T}h_E}{2}K\mathsf u_D'\\
&+(\rho^{\mathsf T}n_f)K(e_4-g_3e_5)
+(\rho^{\mathsf T}n_w)Ke_5.
\end{aligned}
\tag{46}
$$
这仍是任意协向量的字面式，分母只新增有理数 2。
没有选一个块内差的新逆，也没有取任何新 minor。

令 β1=βh1。代(36)(45)，得完整正乘恢复
$$
\begin{aligned}
\rho^\#={}&
r_AK(\mathsf u_A'-\mathsf u_B')
+r_CK(\mathsf u_C'-\mathsf u_D')\\
&+\frac{q^6(\beta_1+\beta_E)-t_1-t_E}{2}K\mathsf u_B'\\
&+\frac{q^6(\beta_1-\beta_E)-t_1+t_E}{2}K\mathsf u_D'\\
&+(q^6\beta_{n_f}-t_f)K(e_4-g_3e_5)
+(q^6\beta_{n_w}-t_w)Ke_5.
\end{aligned}
\tag{47}
$$
正向所有配对由(31)取得，反向由(47)和(33)取得。
旧第三 mixed 行完全恢复为
$$
r_B=\frac{q^6(\beta_1+\beta_E)-t_1-t_E}{2}-r_A.
$$
另一块 D 行相同地由带减号的式子恢复。
原厚度和两块全部标签均未丢失。

### 11.3 最终同原理想、真实头及自由呈示边界

和(39)相同的全部原 H/四 mean、定义差、命名面及旧单位证书合并后，
最终得到普通理想的双向相等：
$$
\boxed{
(\operatorname{coef}_{0..15}\mathcal P)
\Longleftrightarrow
(\operatorname{coef}_{0..9}R^\#,\
t_f,t_w,t_1,t_E,\ r_A,r_C).}
\tag{48}
$$
反向以(47)代(33)，仍使用完全相同的(40)(41)返回。
不需另付一个位置头，也不把某个规范零值当作原单位。

还可以记录一个只用既有来源的准确见证。
设 $H_E=(\ell^\#)^{\mathsf T}h_E$。由 $t_E=H_E-q^6\mathfrak u^\circ$ 以及(40)，
$$
\boxed{1-v_*H_E=\epsilon_*-v_*t_E.}
\tag{49}
$$
故 HE 在完整原图有普通逆见证 v*。
这是(48)的后果，不是独立的新物理条件，
也没有将它提前用于伪除或六方向恢复。

在自由辅助 C 的必要呈示中，必须同时保：
marked∞ 的十四行、真实自项(17)、真实块行(43)、两个(38)的 A/C 行，
以及十四个无辅助 C 值。
这十八个仿射 C 行与十四个实际值都依赖同一个 C、同一个 λ′和同一组物理参数；
数目本身不表示独立，也不把(48)提升成位置有限性或全图空性。

本篇全部工作是纯普通恒等式及同点原来源运输。
数学运行、导入、AST、pilot 和新增 FIRST 均为 0；任何旧冻结尾保持不动。
