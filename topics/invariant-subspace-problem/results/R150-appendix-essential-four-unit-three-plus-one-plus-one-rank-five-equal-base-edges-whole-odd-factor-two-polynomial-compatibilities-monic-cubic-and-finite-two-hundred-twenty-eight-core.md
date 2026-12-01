# R150：311等基边全奇因子图的两原多项式相容、首一三次与至多228的纯基有限核心

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-12-01（UTC）。  
纯证明；零研究数学程序、导入、AST、pilot或执行。本篇不是FIRST源码或登记。

## 1. 精确原图与新增结论

本篇继续原rank H5、全单位 $3A+B+C$、等基边 $u=v$ 图。
只按已经付款的同一真实整体Gram尺度取 $u=v=1$，
保固定K、实际A三jet、两个实际simple点以及原全部P/N/mean。
$\kappa$ 保为原top权，不设为1，也不选择任何平方根。

记
$$
g=3m-1,\qquad h=2m-1,\qquad e=m-1.
\tag{1}
$$
旧 $m,g,h,e,n,z,\kappa,b,c,L$ 单位沿原等基边来源使用。
[第4154条整个交差零面普通排除](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-equal-base-edges-entire-zero-cross-difference-full-finite-m-ordinary-exclusion-and-global-odd-factor-recovery.md)
已真实返回 $\delta=w-r$ 单位及 $\Psi\in I$，canonical
**b3fdfdae819d98787fd7a386b195b2d74e9c00ad**，actual main
**b2a384106a7e2e3f77a9edf09bc70461ff8c3045**。
因此下面准确 $\Psi=0$ 图已适用于整个原等基边商。

直接前篇《全奇因子图的原P2一次D恢复、三xi线性来源及纯基Bezout消去》，修订canonical
**0e05aade8efcd410dfcadbb5da4ac78eca769785**，
给全部真实九源、三个xi线性原式及纯基系数的字面Bezout证书。
本篇不重报该三头覆盖，而从其两个实际minor继续得到：

1. 两条真正普通原来源 $\mathcal F(m,y),\mathcal G(m,y)$，对y分别至多3、4次；
2. 不反任何单头的全图首一y四次，以及完整首头付款后的全局首一y三次；
3. 固定七列伴随给非零纯m必要多项式 $\mathcal R_m$，次数至多76；
4. 纯Artin基先局部化实际纯基支持后，规范Gram/trace基核心总长度至多228；
5. 再加原 $\kappa^{\pm1}$ 及真实eta/delta两个首一二次，得到至多912个生成元的必要模型。

这些不是等基边或一般311排空。完整剩余原式、实际K和高系数仍保留。
本篇没有因式分解、选择常数域、平方自由化或启动任何新入口。

修订记录：未发表草稿e5b4df37和fb4905ba曾在N系数改写中遗漏(11a)的减项。
本canonical从已刊4162的真实AE1/AN1重新推导Nsharp、G及其全部最高系数、首一四次和t0表；旧204常数链撤回。
前篇4162本身不受影响。本文所有S7、Rm、r0、qR均按这里正确的G重新定义，不能拿旧错式的矩阵充作已核。
m2处该漏项恰为零，所以该见证只证明所述非恒零性，不代替一般原恒等式的核对。

## 2. 定义多项式与真实三行

使用可逆旧坐标
$$
y=\frac m2+\frac{e^2L}{m},\qquad
d_y=2y-m,\qquad s_y=3y-5m+1.
\tag{2}
$$
这里dy不是原向量d；它满足 $d_y=2e^2L/m$，故为旧单位。
sy只有在接入4154与原P2恢复后付款，前面的多项式构造不反它。

定义
$$
\begin{gathered}
n=\frac{2m^3}{g},\quad a=1-n,\quad
z=-\frac{mhe}{g},\quad V=\frac{m^2h}{g},\\
k=\frac{h^2d_y}{g},\quad
\sigma=\frac{h^2d_y}{2e^2},\quad
\Lambda=\frac{nk}{2},\\
F=\frac{m^2y}{g}-\frac{mh(m-2)}{2g},\quad
T=y-a-k,\quad d_t=2F-am-ny,\\
D_0=\frac{4h^2s_y}{g}.
\end{gathered}
\tag{3}
$$
与前篇完全相同，$\xi=\eta^2/(1-\eta^2)$；
原P2已给 $D=\kappa\delta^2=D_0(1+\xi)$，保其完整来源差
$$
Z=D-D_0(1+\xi)=-\frac{8\kappa P_2}{3en(1-\eta^2)}.
\tag{4}
$$

以下三个辅助多项式取第4156条的同一明确公式，但这里只作为m、y的定义，
绝不把等权条件面上的方程 $Q_P=Q_E=J=0$ 移到一般eta图。
置
$$
E_s=-2y^2+(4F-2e+2n)y+ah-4F+\frac{2k^2}{n}+2k(e-y),
$$
$$
Q_P=E_s+\frac{h^2s_y}{g},
$$
$$
Q_E=\frac{6z^2}{n}+2T(m+1-y)
+\frac{2(2F-3m-z)d_t}{n}-E_s,
$$
$$
J=-6(5m-2)y^2+(88m^2-47m+4)y
-58m^3+27m^2+10m-5.
\tag{5}
$$
共同清分母给
$$
P=m^3gQ_P,\qquad Q=m^3gQ_E,\qquad U=P+Q.
\tag{6}
$$
P、Q、J均是 $\mathbb Q[m,y]$ 中的实际定义多项式。
特别在本篇中P、Q不各自作为原标签。

前篇三个真实来源为
$$
R_E=\mathsf E_0+\mathsf E_1\xi,\qquad
R_N=\mathsf N_0+\mathsf N_1\xi,\qquad
R_W=\mathsf W_0+\mathsf W_1\xi.
$$
它们的实际原标签完整为
$$
\begin{aligned}
\kappa E_2&=R_E+B_{E2}Z,\\
\kappa N_2&=R_N+B_{N2}Z,\\
bE_B+cE_C&=R_W+B_{Ew}Z,
\end{aligned}
\tag{7}
$$
其中完整D系数可在这里直接固定为
$$
\begin{aligned}
B_{E2}&=j_0[n/4+2V(m-2)L^2\xi],\\
B_{N2}&=j_0[B_n/8+K_N\xi],\\
B_{Ew}&=nj_0(1/4-hL^2\xi),\\
B_n&=n(y-F-2z)-\Lambda,\\
K_N&=m^2h^2L/(2g)+m^3h^2eL^2/g^2,\qquad j_0=(1+\xi)^{-1}.
\end{aligned}
$$
N2始终包含 $B_N(T_0,T_2)+N(T_1)$ 两项，E2是原完整mean的epsilon2系数。

三个常数系数准确简化为
$$
\boxed{
\mathsf E_0=\frac{2U}{g^2},\qquad
\mathsf W_0=\frac{2P}{g^2},\qquad
\mathsf N_0=\frac{m^3h^2e}{2g^3}J.}
\tag{8}
$$
第一、二式只是 $n=2m^3/g$ 与(6)的字面代入。
第三式来自原完整N2常项加其D头的 $D_0$ 部分；
它不是添加J为独立原方程。

## 3. 三个xi头的整系数写法

定义
$$
\begin{aligned}
E^\sharp&=h^2(m-3)+2m(m-2)s_y,\\
W^\sharp&=h[2e^4-m^3(g+2e^2)]-2m^5s_y,\\
N^\sharp&=md_yh^2(m-3)+hs_y(eg+m^2d_y)\\
&=md_yE^\sharp+s_y(heg+3m^2d_y).
\end{aligned}
\tag{9}
$$
这些都是整多项式，对y分别至多一次、一次、二次。

前篇的三个xi头现在完全写成
$$
\boxed{
\begin{aligned}
\mathsf E_1&=\frac{m^3h^3d_y^2}{e^4g^2}E^\sharp,\\
\mathsf W_1&=\frac{h^3d_y^2}{e^4g^2}W^\sharp,\\
\mathsf N_1&=\frac{m^3h^3d_y}{e^3g^3}N^\sharp.
\end{aligned}}
\tag{10}
$$
例如
$$
\sigma-k=-\frac{h^3(m-3)d_y}{2e^2g},\qquad
L=\frac{md_y}{2e^2},
$$
从原 $A_{E1}=-2n\sigma(\sigma-k)$ 及
$2V(m-2)D_0L^2$ 立即得到第一式。
第三式必须保真实 $A_{N1}=(me/g)A_{E1}$，而不是把AE1误写成E1：
$$
A_{E1}=\frac{m^3h^5(m-3)d_y^2}{e^4g^2},\qquad
\mathsf N_1=\frac{me}{g}A_{E1}+D_0K_N,
$$
$$
K_N=\frac{m^3h^2d_y}{4e^3g^2}(eg+m^2d_y).
\tag{11}
$$
因为 $\mathsf E_1=A_{E1}+2V(m-2)D_0L^2$，等价的完整写法是
$$
\mathsf N_1=\frac{me}{g}\mathsf E_1+
D_0\left[K_N-\frac{me}{g}\,2V(m-2)L^2\right].
\tag{11a}
$$
(9)中的两种Nsharp由(11)或(11a)分别得到，且字面相等。
因此(10)保全了完整N2交项，而非只算一个最高系数。

## 4. 两条真正原多项式及完整minor比例

定义
$$
\boxed{
\mathcal F=UW^\sharp-m^3PE^\sharp,}
$$
$$
\boxed{
\mathcal G=4UN^\sharp-m^3h^2d_yJE^\sharp.}
\tag{12}
$$
由(8)(10)，字面有
$$
\boxed{
M_{EW}:=\mathsf E_0\mathsf W_1-\mathsf W_0\mathsf E_1
=\frac{2d_y^2h^3}{e^4g^4}\mathcal F,}
$$
$$
\boxed{
M_{EN}:=\mathsf E_0\mathsf N_1-\mathsf N_0\mathsf E_1
=\frac{m^3h^3d_y}{2e^3g^5}\mathcal G.}
\tag{13}
$$
同时
$$
M_{EW}=\mathsf W_1R_E-\mathsf E_1R_W,\qquad
M_{EN}=\mathsf N_1R_E-\mathsf E_1R_N.
\tag{14}
$$
所以 $\mathcal F,\mathcal G$ 确实属于同一原来源理想。
只需反旧dy、m、g、h、e；不反任何xi头、sy、eta、xi或F。

将(7)代回(14)，可把两条新增来源直接写为
$$
\begin{aligned}
\mathcal F={}&\frac{e^4g^4}{2d_y^2h^3}
\bigl[\mathsf W_1\kappa E_2-\mathsf E_1(bE_B+cE_C)\\
&\hspace{30mm}-(\mathsf W_1B_{E2}-\mathsf E_1B_{Ew})Z\bigr],\\
\mathcal G={}&\frac{2e^3g^5}{m^3h^3d_y}
\bigl[\mathsf N_1\kappa E_2-\mathsf E_1\kappa N_2\\
&\hspace{30mm}-(\mathsf N_1B_{E2}-\mathsf E_1B_{N2})Z\bigr].
\end{aligned}
\tag{15}
$$
最后以(4)返回P2，得到全部实际原乘子。
这就是为何不能把(5)的三个定义多项式本身当作一般图原方程。

## 5. 全部次数账与两个最高系数

按y次数j计，(3)(5)每项乘 $m^3g$ 后都成为多项式，且
$$
\deg_m [y^j]P,\ \deg_m[y^j]Q\le7-j\qquad (0\le j\le2).
\tag{16}
$$
例如 $2k^2/n$ 乘该分母成为 $h^4d_y^2$；
$2(2F-3m-z)d_t/n$ 的两个g分母同样准确清除。
不清未知参数头。

由(9)有
$$
\begin{aligned}
\deg_m[y^j]E^\sharp&\le3-j,\\
\deg_m[y^j]W^\sharp&\le6-j,\\
\deg_m[y^j]N^\sharp&\le5-j,
\end{aligned}
$$
而J的相应界为 $3-j$。
所以
$$
\boxed{
\deg_y\mathcal F\le3,\quad
\deg_m[y^j]\mathcal F\le13-j,}
$$
$$
\boxed{
\deg_y\mathcal G\le4,\quad
\deg_m[y^j]\mathcal G\le12-j.}
\tag{17}
$$

为付整图首一头，不只记录上界。令
$$
P_3=-3m^3+14m^2-10m+2.
$$
(5)的全部二次头直接是
$$
[y^2]P=2heP_3,\qquad
[y^2]Q=4ghe^3,\qquad
[y^2]U=6m^3he.
\tag{18}
$$
其中第二式也可由第4156条真正QE头恒等
$m^3(3m-2)-h^3=ge^3$ 直接得到。
这里仍只使用定义系数，不使用eta0方程。

其余所需完整头是
$$
[y]E^\sharp=6m(m-2),\quad
[y]W^\sharp=-6m^5,\quad
[y^2]N^\sharp=6m^2h,\quad
[y^2]J=-6(5m-2).
\tag{19}
$$
代(18)(19)入(12)，有
$$
\boxed{
[y^3]\mathcal F=-24m^4h^2e^2(5m-2),}
$$
$$
\boxed{
[y^4]\mathcal G=72m^4h^2\,\Theta,\quad
\Theta=7m^2-14m+4.}
\tag{20}
$$
为核全部常数，两个收项分别是
$$
3m^4+(m-2)P_3=2he(5m-2),
$$
$$
2me+(5m-2)(m-2)=\Theta.
\tag{21}
$$
这些都是全多项式恒等，未在某个m纤维先除头。

## 6. 无单头逆的全图首一y四次

仅用旧单位规范
$$
\mathcal F_0=-\frac{\mathcal F}{24m^4h^2e^2},\qquad
\mathcal G_0=\frac{\mathcal G}{72m^4h^2}.
$$
它们的y最高系数分别是
$$
t=5m-2,\qquad \Theta.
$$
t与Theta均不单独反演。完整普通常数身份是
$$
\boxed{
25\Theta-(7t-42)t=-12.}
\tag{22}
$$
故
$$
\boxed{
q_y=\frac{(7t-42)y\mathcal F_0-25\mathcal G_0}{12}}
\tag{23}
$$
是
$$
q_y=y^4+q_3(m)y^3+q_2(m)y^2+q_1(m)y+q_0(m)
\in\mathbb Q[m,(mghe)^{-1}][y].
$$
由(15)(23)，qy具有完整原普通乘子。
这一首一四次保两个最高头为零的所有允许纤维及其nil厚度。
它的系数不反dy或sy；取得其原来源时只用了已经付款的dy，sy付款留到后续。
没有在两头开图选根或只保泛型次数。

## 7. 固定七列伴随的非零纯m原来源

固定七列
$$
\mathcal F,\ y\mathcal F,\ y^2\mathcal F,\ y^3\mathcal F,\quad
\mathcal G,\ y\mathcal G,\ y^2\mathcal G
\tag{24}
$$
在升幂基 $1,y,\ldots,y^6$ 中的系数矩阵记为S7。
所有条目均在 $\mathbb Q[m]$。
令
$$
\mathcal R_m(m)=\det S_7.
\tag{25}
$$
由(17)，四个F列的行权是 $13,14,15,16$，三个G列是 $12,13,14$；
每个行号从相应权中扣除。故
$$
\boxed{
\deg_m\mathcal R_m
\le(13+14+15+16)+(12+13+14)-(0+1+\cdots+6)=76.}
\tag{26}
$$
这是逐项行列式次数账，不以计算输出估计次数。

证明Rm非恒零只需一个定义环境的精确见证，不能把它当实际临界点。
在QQ中取m2，(5)(9)(12)字面合成
$$
\mathcal F(2,y)=216f_3(y),\qquad
\mathcal G(2,y)=2592g_4(y),
$$
$$
f_3=-128y^3+752y^2-1190y+329,
$$
$$
g_4=16y^4-142y^3+434y^2-532y+229.
\tag{27}
$$
例如此时
$$
\begin{gathered}
P=12(7y^2+16y-73),\quad Q=12(5y^2-58y+100),\\
U=36(4y^2-14y+9),\quad J=-48y^2+262y-341,\\
E^\sharp=-9,\quad W^\sharp=6(69-32y),\\
N^\sharp=9(8y^2-31y+13),
\end{gathered}
$$
直接给(27)，不需要运行原来源或做预因式。

对已经在QQ中完整特化的两个整数多项式模7首一化，得到
$$
\bar f=y^3+2y^2,\qquad
\bar g=y^4+6y^3+6,\qquad \bar q=y^2+1.
$$
完整三短除为
$$
\begin{aligned}
\bar g&=(y+4)\bar f+6\bar q,\\
\bar f&=(y+2)\bar q-(y+2),\\
\bar q&=(y-2)(y+2)+5.
\end{aligned}
\tag{28}
$$
所以三次、四次次数保持且模7互素。
216、2592在模7也非零，因此S7在m2的特化非退化。
于是
$$
\boxed{\mathcal R_m\ne0.}
\tag{29}
$$
此处只证明一个固定矩阵的非零，不选择原问题的m纤维。

取 $\operatorname{adj}(S_7)e_0$，其前四、后三坐标定义
$A(m,y),B(m,y)\in\mathbb Q[m,y]$，有完整固定普通式
$$
\boxed{
A(m,y)\mathcal F(m,y)+B(m,y)\mathcal G(m,y)=\mathcal R_m(m).}
\tag{30}
$$
$y$ 次数分别至多3和2。没有反Rm，也没有反任何未知m因子。
将(15)代回就得到同一原P2/E2/N2/EB/EC的全部有限乘子。
未知Rm根及其原重数全保。

## 7a. 原三次头整零面的普通付款与全局首一三次

前述七列矩阵保持原样，不改列或目标。现研究准确的原头整面
$$
t=5m-2=0,\qquad m_0=2/5.
$$
这不是只排一个点后忽略其厚度。下面先证明同一必要多项式在m0取非零值，
再以完整差商返回t的普通逆。

在m0处，旧m/g/h/e分别为
$$
2/5,\quad1/5,\quad-1/5,\quad-3/5.
$$
它们在模7均有定义且非零，依次是6、3、4、5。
(3)(5)(6)(9)(12)的全部有理分母在这个特化下均为7单位；
P/Q/F/G本来对y为多项式，不反任何未知y头或dy。
逐项模7所得完整表为
$$
\begin{gathered}
n=4,\quad a=4,\quad z=2,\quad V=6,\quad
k=6y+3,\quad F=5y+5,\quad T=2y,\quad d_t=6y,\\
P=5y^2+y+5,\quad Q=y^2+6y,\quad U=6y^2+5,\quad J=6y,\\
E^\sharp=4y,\quad W^\sharp=6y+2,\quad
N^\sharp=3y^2+4y,\\
\mathcal F=2y^2+y+3,\quad
\mathcal G=2y^4+3y^3+3y^2+3y.
\end{gathered}
\tag{30a}
$$
所有等号仅此显示表按模7解释。
由(20)在QQ中的准确t0，F的三次头为零；(30a)的二次头非零，
所以特化F确为二次。G的四次头也非零。

令 $\bar f=4\mathcal F=y^2+4y+5$。两个完整短除是
$$
\begin{aligned}
\mathcal G&=(2y^2+2y+6)\bar f+(4y+5),\\
\bar f&=(2y+2)(4y+5)+2.
\end{aligned}
\tag{30b}
$$
故特化F/G在模7互素，且二次/四次全保。

特别要说明原七列为何没有因F降到二次而失效。
若在此域上
$$
A(y)\mathcal F+B(y)\mathcal G=0,\qquad
\deg A\le3,\quad\deg B\le2,
$$
则互素迫G整除A。由于G的次数4而A至多3，只能A0，继而B0。
所以原七列线性映射仍单射；它是7行7列，故S7在m0的特化可逆。
没有换成别的矩阵或删除一个最高行。因此
$$
\boxed{r_0:=\mathcal R_m(2/5)\ne0.}
\tag{30c}
$$
r0是由原固定七列定义的非零有理常数，未计算或猜其值。

定义唯一有限差商
$$
q_R(m)=\frac{\mathcal R_m(m)-r_0}{5m-2}\in\mathbb Q[m].
\tag{30d}
$$
它不反5m−2：若 $\mathcal R_m=\sum_i r_i m^i$，则字面
$$
q_R=\frac15\sum_{i\ge1}r_i
\sum_{j=0}^{i-1}m^{i-1-j}(2/5)^j.
$$
故
$$
\boxed{
1=\frac{\mathcal R_m}{r_0}
-t\,\frac{q_R}{r_0}.}
\tag{30e}
$$
结合(30)，这就是原t0整面的普通1与t的全厚度付款。
它不是只在reduced零点上删掉t因子。

还可避免在首一式中显式写t逆。定义
$$
\boxed{
q_{y,3}=\frac{\mathcal R_m(m)y^3-q_R(m)\mathcal F_0(m,y)}{r_0}.}
\tag{30f}
$$
由于 $\mathcal F_0$ 的三次头是t，而
$\mathcal R_m-tq_R=r_0$，(30f)在整个旧单位环上就是
$$
q_{y,3}=y^3+\widetilde q_2(m)y^2+
\widetilde q_1(m)y+\widetilde q_0(m).
\tag{30g}
$$
系数属于 $\mathbb Q[m,(mghe)^{-1}]$，未另反未知参数头。
(30f)同时列出其全部原普通乘子：只用旧F原标签及固定七列的Rm原标签。
原首一四次(23)仍完整保留为另一个正确的全局过桥来源。

## 8. 纯Artin基、228长度及真实支持顺序

先取
$$
A_0=\mathbb Q[m,(mghe)^{-1}]/(\mathcal R_m).
\tag{31}
$$
由(26)(29)，这是有限Artin的Q代数，允许为零环，且
$$
\operatorname{length}_{\mathbb Q}A_0\le76.
$$
不取根、不约化、不作平方自由化。
原首一四次先给中间自由环境 $A_4=A_0[y]/(q_y)$，
其Q总长度至多304；这个正确过桥不撤回。
现在使用同一原来源中更强的首一三次(30f)，取
$$
A_1=A_0[y]/(q_{y,3}).
\tag{32}
$$
它在 $1,y,y^2$ 上对A0自由，因而
$$
\boxed{\operatorname{length}_{\mathbb Q}A_1\le228.}
\tag{33}
$$
实际原商还要加入原四次qy、F、G和其它相容条件；
这些都只作A1的商，不会增加长度。

现在才处理本图其余实际纯基支持。
dy已由旧L付款；4154加(4)付款 $D_0=4h^2s_y/g$，故sy也按原源付款。
前篇三个xi头的字面Bezout证书只在
$$
\mathbb Q[m,L,(mgheLD_0)^{-1}]
$$
中取系数；把 $L=md_y/(2e^2)$ 代回后，全部是A1中仅反旧dy、sy及m/g/h/e的实际纯基有理式。

因此先对这个有限Artin基局部化dy、sy，再形成前篇的 $\xi_*(m,L)$。
原(29)式xi恢复和旧 $1+\xi$ 单位准确付款 $1+\xi_*$；
再对此纯基元素局部化并加全部纯基原相容条件。
有限Artin环的任何这类局部化都是其有限商的直因子，全部nil仍保。
所得纯基必要代数记为Acore，则
$$
\boxed{\operatorname{length}_{\mathbb Q}A_{\rm core}\le228.}
\tag{34}
$$

这个顺序不能反过来：在还未证明Artin有限以前，对未知参数头局部化并不自动保有限性。
本篇的纯基有限界正依赖(30)和全图首一式(30f)先完成；(23)仍给其独立中间过桥。
未知支持零面按其原单位证书支付，而非删除多项式因子后忘掉其厚度。

## 9. kappa尺度外的912生成界与准确限制

在(34)之后才加真实尺度 $\kappa,\kappa^{-1}$，
并保前篇的两个完整首一二次
$$
\eta^2=\frac{\xi_*}{1+\xi_*},\qquad
\delta^2=\frac{D_0(1+\xi_*)}{\kappa}.
\tag{35}
$$
初始环境在 $(1,\eta,\delta,\eta\delta)$ 上自由秩四。
所以作为 $\mathbb Q[\kappa,\kappa^{-1}]$ 模，
它由至多
$$
\boxed{4\cdot228=912}
\tag{36}
$$
个元素生成。加入全部剩余奇式、实际九源及其它可在该环境中表达的原方程，只形成商，生成界仍成立。

两simple权的实际逆没有被遗漏：
$$
b=\frac{n(1-\eta)}2,\quad c=\frac{n(1+\eta)}2,\quad
(1-\eta)(1+\eta)=(1+\xi_*)^{-1},
$$
故其逆在该首一环境内由已付纯基元素显式给出，不另作任意开部。
旧ell、Lambda、p、dy等也由已说明的纯基/κ单位表达。
eta可以为零或幂零；xi0拉回是eta²0，不能与eta0的普通商混同。
delta逆由(35)和已付D0、$1+\xi_*$、kappa给出。

(34)(36)只约束此处明确的规范Gram/trace核心。
它不计实际支撑位置、原germ额外坐标和已提出去的共同v尺度，
不把实际固定K的实现条件自由化。
任意后来才引入的kappa依赖局部化或额外物理位置变量，
不无条件继承912界。那些条件必须另给实际有限性或新的原普通来源。

同样，Rm的非零不意味着原图已空，228/912也不是reduced点的个数。
这些界包括全部允许m纤维、y/eta/delta的nil厚度。
本篇保全部原剩余方程，未用必要曲线替换整个原理想。

## 10. 未恢复原环的完整ordinary费用

全部原来源有明确的顺序：

1. 原五个低恢复及Psi恢复，按第4150条的完整误差返回；
2. 原P2的一次D差Z，由(4)返回；
3. (13)–(15)把两个真正minor返回原E2/N2和加权mean；
4. (23)、固定七列伴随(30)及完整差商/首一三次(30d)–(30f)只作有限普通组合；
5. 前篇的纯基xi恢复用于第8、9节模型，不用于伪造(12)的原标签。

原低恢复中 $\delta_n^2,\nu E_0/2$、trace/D/d/F随动和全部五行差都保留。
对每个本篇有限表达式，沿既定恢复顺序使用
$$
X^r-Y^r=(X-Y)\sum_{j=0}^{r-1}X^{r-1-j}Y^j,
$$
$$
AB-A_*B_*=(A-A_*)B+A_*(B-B_*),\qquad
U^{-1}-U_*^{-1}=-\frac{U-U_*}{UU_*}
\tag{37}
$$
给字面的有限差商乘子。
(15)已显示本篇新增的全部Z费用；十列和七列伴随也都是有限多项式DAG，
不需要执行才能定义其系数。

所有逆仅属旧原单位或第8节明确回原付款的纯基支持。
任何有限负幂以
$$
1-(e_UU)^N=(1-e_UU)\sum_{j=0}^{N-1}(e_UU)^j
\tag{38}
$$
返未局部化ordinary证书。
没有倒F/G的最高头、Rm、未知范数、F、eta或xi。

最后按真实共同Gram尺度v回原图时，P/N原值乘 $v^{-3}$、mean乘 $v^{-2}$，
实际 $u-v$ 的差按(37)回填，kappa始终保原top权。
全部有限/无穷位置和真实K约束继续成立于原条件图，未在本文另换参数化。

因此(23)(30)(30f)是全Psi条件图、并经4154适用于整个等基边原图的真实普通必要式；
(34)(36)是精确限定范围内的完整保厚有限核心。
它们均由同一原来源给出，没有研究数学执行，没有FIRST登记，也没有称等基边或一般311已排空。
