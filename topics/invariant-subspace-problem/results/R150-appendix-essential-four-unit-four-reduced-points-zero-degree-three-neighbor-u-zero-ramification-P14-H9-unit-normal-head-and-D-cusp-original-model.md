# R150：真 P14/H9 的单位法向头、完整分支乘积与 D 处原二三阶分歧

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

## 1. 范围与增量

仍只在原四约化单位活动点、孤立零点、三邻完整 K4、u=0、零点真实分歧图工作。K、实际五列、权、邻值、三根、全部尺度保持同点。

引用：

1. [完整27物理系数及共同尺度](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-ramification-full-twenty-seven-physical-coefficients-and-common-cubic-scale.md)，blob 2260f9a068dbe59acc14247c4a307fb033a342a9；
2. 《真实 D 均值与 Nw 的旧单位线性头——三边二元呈示及 P13/H8 的完整普通降次》，blob 93b3b20fb570381bab51fc07c49ddfc4f4f5d1b7，已刊4060；
3. 《真实 R0 四次头的普通付款与三角幅度二次、共同尺度三次的精确六元环境》，blob 495c524ce055a76b707e6cad81f26e82382ff9ca，已刊4061；
4. 《真实最高 P/N 与 D 均值的普通三角恒等式——Jp 单位及 P13 的全原尺度一次恢复》，blob 399de54313590a7c3339b06689ed4e71255c4541。

本篇使用来源4支付的 Jp；不提前把它当作裸位置环的单位。

新增的是相邻两条真实原系数 P14/H9。它们给：

- 一个行列式为旧单位加真实 ED 误差的完整法向2×2矩阵；
- 一个保持两零面及全部厚度的普通分支乘积；
- 在其中的真实 D 投影分歧整面上，原全多项式给精确二阶、三阶，并给两个实际 jet 的单位2×2评价行列式。

D 分歧面仍保留。没有宣称这个面或整个原图空，也没有把只有几何纤维的奇点类型当成原基底上的无误差同构。本篇0数学程序、0导入、0新 FIRST，不继续4049或其它冻结尾。

## 2. 原矩阵、原函数与真实相邻系数

四权为 $(a_A,a_B,a_C,d)$，总迹1；$n=1-d,R=1-2d$。使用同一个实际分解
$$
M=M^\triangle+\delta(pe_D^{\mathsf T}+e_Dp^{\mathsf T}),\qquad p_D=0,
$$
$$
p=[t^5]Q,\qquad q=[t^4]Q,\qquad q_D=0.
\tag{1}
$$
$M^\triangle$ 的 D 行列为零、三角对角为零。每个 $p_i=v_i[t^5]f_i$ 由真实 K4、原 vi、κi 及尺度付款；不需要 p 的两两差为单位。

记
$$
\mu=\tau p,\quad J=J_p=2\mu^2-\tau p^2,\quad
\Lambda=\tau d_\triangle,\quad
L=\Lambda\mu-\tau(d_\triangle p).
$$
$d,n,R,\delta,J,\lambda=\lambda_{\rm sc}$、各 p_i、c3、r4 都在当前原图有已刊或来源4的普通单位证书。这里不付 μ 或任何单个 p 差。

原函数为
$$
P(X)=\frac12\tau X^3-\frac32\tau X\,\tau X^2+(\tau X)^3,
$$
$$
N_M(X)=\frac12\tau((d_M-F_M)X^2)
-\tau X\,\tau(d_MX)+F_M(\tau X)^2
+\frac14\tau(XD_MX).
\tag{2}
$$
写
$$
\Pi=P(p),\qquad \mathcal N=N_M(p),\qquad
\mathsf P_1=DP(p)[q],\qquad \mathsf N_1=DN_M(p)[q].
\tag{3}
$$
这里 D 表示普通多项式微分的线性记号；以下两项来自实际原系数，不添加任意参数偏导为原条件。

令
$$
R_0(t)=\epsilon_0t^5+r_4t^4+r_3t^3+\cdots,\qquad
\epsilon_m=M_1+d\delta\epsilon_0,\qquad C_m=1+2\epsilon_m.
$$
由同一个 Q 的最高两行，完整未取商系数为
$$
\begin{aligned}
\widehat F_{P,15}&=\lambda^3\Pi+\epsilon_0^3,\\
\widehat F_{H,10}&=2\lambda^3\mathcal N+C_m\epsilon_0^2,\\
\widehat F_{P,14}&=\lambda^3\mathsf P_1+3\epsilon_0^2r_4,\\
\widehat F_{H,9}&=2\lambda^3\mathsf N_1+2C_m\epsilon_0r_4.
\end{aligned}
\tag{4}
$$
特别 H9 中的 $2C_m\epsilon_0r_4$ 不省略。ε0 仍通过真实非邻定义
$U_D^{\rm phys}=\lambda\gamma_w^2\delta\epsilon_0$ 返回，εm 中的原 M1 也保留。

## 3. 完整梯度与真实 D 均值

令 $e=e_D,\ e_\triangle=(1,1,1,0)$，定义
$$
g_i=DP(p)[e_i],\qquad h_i=DN_M(p)[e_i].
$$
对任意 X，原(2)给
$$
DP(p)[X]=\frac32\tau\big((p^2-2\mu p+J)X\big),
\tag{5}
$$
$$
\begin{aligned}
DN_M(p)[X]={}&\tau((d_M-F_M)pX)-\tau X\,\tau(d_Mp)\\
&-\mu\tau(d_MX)+2F_M\mu\tau X+\frac12\tau(pD_MX).
\end{aligned}
\tag{6}
$$
因 M 对称，故对三邻 i，
$$
g_i=\frac32a_i(p_i^2-2\mu p_i+J),
$$
$$
h_i=a_i\left[(d_{M,i}-F_M)p_i-\tau(d_Mp)-\mu d_{M,i}
+2F_M\mu+\frac12(D_Mp)_i\right].
\tag{7}
$$
所有系数都由原矩阵确定。

真实 D 活动均值的既刊字面身份是
$$
E_D=\delta(2L-R\delta J).
\tag{8}
$$
它来自全部原六均值与五个实际列的左逆，不是新添的方程。

由(5)，
$$
G:=DP(p)[e_\triangle]=-\frac32dJ,\qquad DP(p)[e]=\frac32dJ=-G.
\tag{9}
$$
由(6)及真实交叉块，先有
$$
DN_M(p)[e]=dL+d(d-\tfrac12)\delta J,
$$
$$
DN_M(p)[e_\triangle]=-(d+\tfrac12)L-d^2\delta J.
$$
再只用(8)重排，得到完整误差式
$$
\boxed{
h_D=\frac d{2\delta}E_D,\qquad
H:=DN_M(p)[e_\triangle]
=-\frac{\delta J}{4}-\frac{2d+1}{4\delta}E_D.}
\tag{10}
$$

## 4. 单位法向矩阵及未取商恢复

在两个指定方向 $(e_\triangle,e)$ 上，原两梯度组成
$$
\mathcal A=
\begin{pmatrix}
G&-G\\
H&dE_D/(2\delta)
\end{pmatrix}.
$$
逐项乘开给
$$
\boxed{
\det\mathcal A
=\frac{3d\delta J^2}{8}+\frac{3dJ}{8\delta}E_D.}
\tag{11}
$$
置 $U_N=3d\delta J^2/8$；它只由已付单位组成。准确付款为
$$
\boxed{1=U_N^{-1}\det\mathcal A-\frac{E_D}{\delta^2J}.}
\tag{12}
$$
因此矩阵在完整原商上可逆；在未施 ED 的裸环上，不把第二项直接删掉。

这个法向恢复也可以完全不用倒 $\det\mathcal A$。对
$$
X=x\,e_\triangle+y\,e+Z,\qquad Z\in\operatorname{span}(e_A,e_B),
$$
定义
$$
x_0=-\frac4{\delta J}\{DN_M(p)[X]-DN_M(p)[Z]\},
$$
$$
y_0=x_0+\frac2{3dJ}\{DP(p)[X]-DP(p)[Z]\}.
\tag{13}
$$
由(9)、(10)直接乘回，
$$
\boxed{
x-x_0=y-y_0=
\frac{E_D}{\delta^2J}\{2dy-(2d+1)x\}.}
\tag{14}
$$
所以保 ED 后，(13)是原两线性值的准确恢复，且(14)写出全部普通误差。

特别对实际 q，取
$$
x=q_C,\quad y=0,\quad
Z=(q_A-q_C)e_A+(q_B-q_C)e_B.
$$
(4)、(13)、(14)构成一个全局原一jet模型。没有反某个未知三邻梯度系数。

## 5. 不倒任何单差的全局分支乘积

以下给两实际一jet的更紧凑普通来源。置
$$
u=p_C,\quad \Delta_A=p_A-p_C,\quad \Delta_B=p_B-p_C,
$$
$$
x=q_A-q_C,\qquad y=q_B-q_C,\qquad
\mathscr D=\Delta_Bx-\Delta_Ay.
\tag{15}
$$
u 为旧单位，两个 Δ 不先付。

先支付差值对生成的单位理想，且保全部误差。因为三角常数向量的权和为 n，
$$
T_c:=P(u e_\triangle)=-\frac12dnR\,u^3
\tag{16}
$$
是旧单位。用固定顺序的有限多项式差商定义
$$
C_A=
\frac{P(u+\Delta_A,u+\Delta_B,u,0)-P(u,u+\Delta_B,u,0)}
{\Delta_A},
$$
$$
C_B=
\frac{P(u,u+\Delta_B,u,0)-P(u,u,u,0)}
{\Delta_B}.
\tag{17}
$$
这里除号只是多项式差商的写法：每个 $X^j-Y^j$ 都按
$(X-Y)\sum_{r=0}^{j-1}X^{j-1-r}Y^r$ 展开，不反 ΔA、ΔB。字面
$$
\Pi=T_c+C_A\Delta_A+C_B\Delta_B.
$$
令
$$
U_A=-C_A/T_c,\quad U_B=-C_B/T_c,\quad
B_\Delta=U_A\Delta_A+U_B\Delta_B=1-\Pi/T_c.
\tag{18}
$$
这在保原 P15、ε0 后支付 $(\Delta_A,\Delta_B)=1$，并非支付每个单差。

现在定义
$$
\ell_i=G h_i-H g_i,\quad i=A,B,C.
$$
因三邻和分别为 G、H，
$$
\ell_A+\ell_B+\ell_C=0
$$
字面成立。Euler 恒等式给
$$
\ell_A\Delta_A+\ell_B\Delta_B=2G\mathcal N-3H\Pi,
$$
$$
\ell_Ax+\ell_By=G\mathsf N_1-H\mathsf P_1.
\tag{19}
$$
取唯一预定的普通标量
$$
\boxed{\kappa_{\rm jet}=U_B\ell_A-U_A\ell_B.}
\tag{20}
$$
直接二阶行列式恒等式得到
$$
\boxed{
\begin{aligned}
\kappa_{\rm jet}\mathscr D
={}&B_\Delta(G\mathsf N_1-H\mathsf P_1)\\
&-(U_Ax+U_By)(2G\mathcal N-3H\Pi).
\end{aligned}}
\tag{21}
$$
(4)逐项把右侧回到真实 P15/H10/P14/H9 和 ε0、εm；(7)、(10)保原矩阵及 ED 误差。未引入外部微分方程。

(21)保的是乘积本身。κjet 未付单位，$\mathscr D$ 也未付单位；不能从它直接删除其中一面，更不能丢掉两面相交处的幂零厚度。

## 6. D 投影分歧的原理想与纯位置二阶子式

令
$$
R_A=u q_A-p_Aq_C,\qquad
R_B=u q_B-p_Bq_C.
\tag{22}
$$
原梯度的 Euler 恒等式和(15)给以下全部普通乘回：
$$
\boxed{
\begin{aligned}
G R_A&=3x\Pi-\Delta_A\mathsf P_1-g_B\mathscr D,\\
G R_B&=3y\Pi-\Delta_B\mathsf P_1+g_A\mathscr D,\\
u\mathscr D&=\Delta_B R_A-\Delta_A R_B.
\end{aligned}}
\tag{23}
$$
G、u 都已付。因而是准确理想等式
$$
\boxed{
(\Pi,\mathsf P_1,\mathscr D)
=(\Pi,\mathsf P_1,R_A,R_B).}
\tag{24}
$$
结合(4)的完整 ε0 来源，$\mathscr D=0$ 在当前原图精确等价于真实 D 投影一jet全零，包含全部厚度。

这还给新纯位置接口。仍令
$$
k_i=[t^5]f_i,\qquad l_i=[t^4]f_i,
\quad p_i=v_i k_i,\quad q_i=v_i l_i.
$$
则
$$
R_A=v_Av_C(k_Cl_A-k_Al_C),\qquad
R_B=v_Bv_C(k_Cl_B-k_Bl_C).
\tag{25}
$$
所有 vi 已付；故这两个实际固定 K 子式是同一分歧理想的准确位置形式。仍保持全部三根，不选嵌入或单个根。

在原最高值商中，梯度叉积满足
$$
p\times(g\times h)=2\mathcal N\,g-3\Pi\,h.
\tag{26}
$$
由(18)–(20)可见 $g\times h=\kappa_{\rm jet}p$ 在该商成立。因此 κjet=0 正是三邻平面内两梯度降秩的整条件；G 已付保证第一行不为零。若局部化 κjet，则(21)、(24)给真实 D 分歧。若在 $\mathscr D$ 开图，则(21)给 κjet=0。整图上只保(21)及全部原源，不用几何并集替换原理想。

## 7. 真 D 局部参数与全部原幅度

用实际 D 位置的局部参数 $h=1/t$，定义
$$
Z(h)=h^5Q(1/h)=p+qh+(r+\delta c_3e)h^2+\cdots,
$$
$$
\mathcal R(h)=h^5R_0(1/h)=\epsilon_0+r_4h+r_3h^2+\cdots.
\tag{27}
$$
因为 $Z_C(0)=u$ 已付，取
$$
X(h)=Z(h)/Z_C(h)=X_0+X_1h+X_2h^2+X_3h^3+\cdots,
$$
$$
b(h)=\mathcal R(h)/Z_C(h)=b_0+b_1h+b_2h^2+b_3h^3+\cdots .
\tag{28}
$$
计算到有限 h 次数时，倒数只用 u 的幂；例如
$$
b_0=\epsilon_0/u,\qquad
b_1=r_4/u-\epsilon_0q_C/u^2.
\tag{29}
$$
没有反未知形式级数头。

一阶项准确为
$$
(X_1)_A=R_A/u^2,\quad (X_1)_B=R_B/u^2,\quad
(X_1)_C=(X_1)_D=0.
\tag{30}
$$
因此(24)是真实投影曲线的全一jet理想。δc3 为旧单位还给
$$
(X_2)_D=\delta c_3/u.
\tag{31}
$$

完整物理多项式在这个局部参数下仍为
$$
F_P^D(h)=h^{15}\widehat F_P(1/h)
=\lambda^3P(Z(h))+\mathcal R(h)^3,
$$
$$
F_H^D(h)=h^{10}\widehat F_H(1/h)
=2\lambda^3N_M(Z(h))+C_m\mathcal R(h)^2.
\tag{32}
$$
归一后
$$
\mathcal E_P(h)=Z_C(h)^{-3}F_P^D(h)
=\lambda^3P(X(h))+b(h)^3,
$$
$$
\mathcal E_H(h)=Z_C(h)^{-2}F_H^D(h)
=2\lambda^3N_M(X(h))+C_mb(h)^2.
\tag{33}
$$
每个 $\mathcal E_{P,j}$、$\mathcal E_{H,j}$ 都是原系数的有限普通组合。例如 j≤3 只涉及 P15至P12、H10至H7，分母仅 u 的旧单位幂。原 λ、实际 γ 定义、ε0 与 εm 都保持；没有换一个独立尺度。

## 8. 分歧面上精确二阶、三阶的普通 jet 证书

将(33)直接按 h 展开。P3 是对称三线性极化，NB 是半极化。未取分歧商时，完整式为
$$
\begin{aligned}
\lambda^3DP(X_0)[X_2]
={}&\mathcal E_{P,2}
-3\lambda^3P_3(X_0,X_1,X_1)\\
&-3b_0^2b_2-3b_0b_1^2,
\end{aligned}
\tag{34}
$$
$$
\begin{aligned}
\lambda^3DP(X_0)[X_3]
={}&\mathcal E_{P,3}
-\lambda^3\{6P_3(X_0,X_1,X_2)+P(X_1)\}\\
&-b_1^3-6b_0b_1b_2-3b_0^2b_3,
\end{aligned}
\tag{35}
$$
$$
2\lambda^3DN_M(X_0)[X_2]
=\mathcal E_{H,2}-2\lambda^3N_M(X_1)
-C_m(b_1^2+2b_0b_2),
\tag{36}
$$
$$
2\lambda^3DN_M(X_0)[X_3]
=\mathcal E_{H,3}-4\lambda^3N_{M,B}(X_1,X_2)
-C_m(2b_1b_2+2b_0b_3).
\tag{37}
$$
这四式保所有 X1、b0、εm 的普通乘子，不能只在约化分歧点写一个无误差阶数。

在完整原图再施真实分歧理想(24)后，$X_1=0,b_0=0,C_m=1$。由(29)，
$b_1=r_4/u$ 为旧单位。于是
$$
DP(X_0)[X_2]=0,\qquad
DP(X_0)[X_3]=-\frac{r_4^3}{\lambda^3u^3},
$$
$$
DN_M(X_0)[X_2]=-\frac{r_4^2}{2\lambda^3u^2}.
\tag{38}
$$
因此两个实际 jet 的评价矩阵满足
$$
\boxed{
\det
\begin{pmatrix}
DP(X_0)[X_2]&DP(X_0)[X_3]\\
DN_M(X_0)[X_2]&DN_M(X_0)[X_3]
\end{pmatrix}
=-\frac{r_4^5}{2\lambda^6u^5}.}
\tag{39}
$$
右侧是实际旧单位，不是某个未知位置范数。

(39)也有完整未取商返回。令矩阵条目为 a,b,c,e，令
$b_*=-r_4^3/(\lambda^3u^3)$、$c_*=-r_4^2/(2\lambda^3u^2)$。
则字面
$$
(ae-bc)-(-b_*c_*)=ae-(b-b_*)c-b_*(c-c_*).
\tag{40}
$$
a、b−b*、c−c* 的全部误差由(29)、(34)–(36)给出，逐项属于原 P/H、ε0、εm、真实分歧理想。因而这个单位 jet 证书在任意 nil 底环仍成立。

## 9. 几何纤维的含义与保留范围

在完整原图中，(33)准确给
$$
P(X(h))=-\lambda^{-3}b(h)^3,\qquad
N_M(X(h))=-(2\lambda^3)^{-1}b(h)^2,
$$
其中 $b(h)=h(r_4/u+\cdots)$。所以 P 与 N 沿真实 D 曲线分别恰三阶、二阶。

若再位于真实 D 投影分歧面，(30)使所有投影坐标的一阶项为零，(38)–(39)却使两个实际 jet 独立。这在每个特征零几何纤维给精确(2,3)型。其完成局部像是普通 cusp：先把非零二阶函数规范为局部参数的平方，再以三阶函数消去偶次项并除其单位偶级数，得到参数的立方；其余坐标从二阶起，均属于该完成子环。这里仅解释几何纤维的类型，未用它替换底环上的(21)、(24)和(34)–(40)。

原 Q 曲线一般不在 $P=N=0$ 中。原 $R_0^3$、$R_0^2$ 正是(32)的实质部分；不能用一个光滑完全交曲线的论断提前删除 D 分歧面。

本篇给出的新低次接口是：全原单位法向头、普通乘积 $\kappa_{\rm jet}\mathscr D$、两项真实固定 K 位置子式，以及分歧面上的单位二三阶 jet。两条件面、相交厚度、全部原 K 定义和未用原系数仍完整保留。没有新增数学执行，也没有恢复任何冻结计算尾。
