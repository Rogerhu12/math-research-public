# R150：u0 全原 P/N 的稀疏同点公式、较低通用正乘界与十四元七源接口

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

**新增结论。** 在三邻、原 $m\ne0$、完整活动 $K_4$ 的 $u=0$ 原图中，本篇把真实 $P$ 写成六项三次式，把真实 $N$ 写成一个十项显式对称矩阵。$N$ 的系数对两个内部参数 $b,J$ 至多一次；尚未用 $E_D$ 恢复 $J$ 时公式已经成立。随后真实行的同一点代入给更低的通用分母界：
$$
zN(\mathcal G(v)),\qquad z^2P(\mathcal G(v))
$$
都是原三点代数中的多项式。这不是把普通单点 mean 套到另一种局部块；全部迹、第四点贡献和二次交叉都直接保留。

由此得到完整七个正乘余源，以及它们在已刊自由十四元环境中的全部九十八列。原 $N(w),E_D$ 差商、同一个 $m$ 的六条节点系数和三个实际 mean 均有普通来源。本文只给新的低度原接口，不声称一般 $u=0$ 图排空，不反演任何新的头、范数或判别式。

全文为纯代数证明，数学程序、导入、试跑与矩阵运算执行均为0次。

## 1. 原范围、同一点代数与恢复误差

引用：

- [一般三邻完整原矩阵与 D 二次源](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-nonzero-weight-sum-full-original-matrix-and-monic-quadratic-source.md)；
- [u0 的三个原 mean 与保头一次来源](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-sum-one-three-original-quadratics-and-head-preserving-linear-source.md)；
- [整个共同 mean 头零面的普通排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-entire-common-mean-head-zero-ordinary-exclusion.md)；
- [u0 两个首一原源的自由四元与三十二列](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-two-monic-original-four-environment-and-thirty-two-columns.md)；
- [两个 D 节点的全基自由七元、十四元及局部化长度界](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-full-base-free-seven-fourteen-and-original-localized-length.md)。

沿用
$$
d=1-n,\quad R=2n-1,\quad c=1+2d=3-2n,\quad
a=-\frac d{2n},\quad \mu=n\alpha+\frac\beta2.
\tag{1}
$$
这里 $a,b$ 是内部算子坐标，不能当作原节点权。旧 $n,d,R,z$ 均为单位。实际三点基为 $(1,v,e)$，其中
$$
v^2=v+e,\qquad ve=z-2znv,\qquad
e^2=-z+zv-2zne,
\tag{2}
$$
$$
\tau_\triangle1=n,\quad \tau_\triangle v=\frac12,\quad
\tau_\triangle e=0,\qquad
H=\begin{pmatrix}n&1/2&0\\1/2&1/2&0\\0&0&-zR/2\end{pmatrix}.
\tag{3}
$$
这始终是同一组原邻点及其原权的代数，包含三矩恢复的既刊普通误差；没有另选三个复数或三次式的某个根。

记原内部度数函数为
$$
s=\left(\frac\lambda R-b\right)
 +\left(2nb-\frac{2d\lambda}R\right)v+\vartheta e,
\qquad J=z(\vartheta+d).
\tag{4}
$$
原零点与 D mean 给
$$
\lambda_0=Ra,\qquad J_0=\beta b+\omega,\qquad
\omega=\frac z2+\alpha\left(Rn\alpha+R\beta-\frac{d^2}n\right),
\tag{5}
$$
以及完整未删除误差
$$
\boxed{\lambda-\lambda_0=-\frac{2N_w^0}{zn},\qquad
J-J_0=\frac{E_D}R-\frac{4d\alpha N_w^0}{znR}.}
\tag{6}
$$
其中 $N_w^0=N((v,0))$ 是实际零点 $N(U)$ 的旧单位缩放。

第2–4节只作第一项恢复 $\lambda=\lambda_0$，**仍让 $J$ 自由**。因此本文的显式矩阵先在原 $N_w^0$ 恢复商中成立，不把 $E_D$ 先藏入定义。全部 $E_D$ 误差在第7节统一回填。

## 2. 任意原四点函数的六项 P

取任意原四点函数
$$
Y=(x_0+x_1v+x_2e,\ y_D),\qquad X=x_0-y_D.
$$
原全权和是1，因此三次式
$$
P(Y)=\frac12\tau Y^3-\frac32\tau Y\,\tau Y^2+(\tau Y)^3
$$
在共同平移 $Y\mapsto Y+\zeta1$ 下不变。将 $y_D$ 平移到0后，令 $M=nX+x_1/2$。由(2)–(3)，
$$
\tau Y^2=nX^2+Xx_1+\frac{x_1^2}2-\frac{zR\,x_2^2}2,
$$
$$
\begin{aligned}
\tau Y^3={}&nX^3+\frac32X^2x_1+\frac32Xx_1^2+\frac{x_1^3}2\\
&-\frac32zR\,Xx_2^2-\frac32zR\,x_1^2x_2
+z^2nR\,x_2^3.
\end{aligned}
\tag{7}
$$
将(7)直接代入 $2P=\tau Y^3-3M\tau Y^2+2M^3$，得到
$$
\boxed{
\frac{8P(Y)}R=
-4ndX^3-6dX^2x_1-6dzXx_2^2
-6zx_1^2x_2+3zx_1x_2^2+4nz^2x_2^3.}
\tag{8}
$$
所有 $Xx_1^2$ 与 $x_1^3$ 项确实抵消。式(8)没有使用任何 mean 或 D 节点零值。

例如原 D 行是 $(T,0)$，$T=\alpha+\beta v+e$。式(8)立即给
$$
-\frac{4P_D}R
=d\alpha^2(2n\alpha+3\beta)
+z(3d\alpha+3\beta^2-\tfrac32\beta)-2nz^2.
\tag{9}
$$
这正是已刊真首一 $q_z=2P_D/(nR)$ 的原普通来源，而不是另一份 D 行定义。

## 3. 完整 N 的十项显式矩阵

仍只用 $\lambda=\lambda_0$。真实度数与全 scalar 为
$$
d_\triangle=s+dT=x+yv+\frac Jz e,\qquad d_D=\mu,
$$
$$
x=a-b+d\alpha,\qquad
y=2nb-2da+d\beta,\qquad F=\frac{Ra}2+d\mu.
\tag{10}
$$
记真实内部算子为 $\mathsf A$，完整算子为
$$
\mathsf D=\begin{pmatrix}\mathsf A&d(\alpha,\beta,1)^{\mathsf T}\\
(\mu,(\alpha+\beta)/2,-zR/2)&0\end{pmatrix}.
$$
原二次式是
$$
N(Y)=\frac12\tau((d_{\rm vec}-F1)Y^2)
-\tau Y\,\tau(d_{\rm vec}Y)+F(\tau Y)^2
+\frac14\tau(Y\mathsf DY).
\tag{11}
$$
第四点贡献和最后的完整二次交叉均未删掉。

对 $Y_c=(x_0,x_1,x_2,y_D)^{\mathsf T}$，有
$$
\boxed{\frac{8N(Y)}R=Y_c^{\mathsf T}\mathcal N Y_c,}
\tag{12}
$$
其中 $\mathcal N$ 对称，其十个上三角条目为
$$
\begin{array}{ll}
\mathcal N_{00}=2cd\,a-4d^2\mu,
&\mathcal N_{01}=cb-2d^2\alpha,\\[2pt]
\mathcal N_{02}=-cJ+dz,
&\mathcal N_{03}=-4d^2a-2dR\mu,\\[2pt]
\mathcal N_{11}=0,
&\mathcal N_{12}=z[(4d-1)a-4nb-2d\beta],\\[2pt]
\mathcal N_{13}=-d(2b+R\alpha),
&\mathcal N_{22}=z[8nJ-ca-2d^2\alpha+d\beta],\\[2pt]
\mathcal N_{23}=d(2J-z),
&\mathcal N_{33}=4dn\mu-2dRa.
\end{array}
\tag{13}
$$
特别它对 $b,J$ 至多一次。$b-d\alpha$、$J$、$\mu-a$ 均未付款，不取它们的逆。

给出全部条目的同一原推导。令
$$
t_0=Ra+d\mu,\quad
t_1=\frac{R(a+b)}2+\frac{d(\alpha+\beta)}2,\quad
t_2=-\frac{RJ}2.
$$
乘法二次矩阵 $H_d$ 的内部块为
$$
H_d^\triangle=
\begin{pmatrix}
t_0&t_1&t_2\\
t_1&t_1+t_2&z(t_0-2nt_1)\\
t_2&z(t_0-2nt_1)&z(-t_0+t_1+nRJ)
\end{pmatrix};
\tag{14}
$$
它的第四对角是 $d\mu$，其它跨块条目为0。

原 $X=H\mathsf A$ 的六项则是
$$
X_{00}=Ra,\quad X_{01}=\frac{R(a+b)}2,\quad
X_{02}=-\frac{RJ}2+\frac{zRd}2,
$$
$$
X_{11}=RJ,\quad X_{12}=-\frac{RJ}2-\frac{zRa}2,\quad
X_{22}=zR(2nJ-b).
\tag{15}
$$
完整 $H_{\rm full}\mathsf D$ 的跨块列为
$d(\mu,(\alpha+\beta)/2,-zR/2)^{\mathsf T}$，第四对角为0。

令
$$
\mathbf t=(n,1/2,0,d)^{\mathsf T},\qquad
\mathbf c=(t_0,t_1,t_2,d\mu)^{\mathsf T}.
$$
式(11)的精确系数阵为
$$
\frac12H_d-\frac F2H_{\rm full}
-\frac12(\mathbf t\mathbf c^{\mathsf T}+\mathbf c\mathbf t^{\mathsf T})
+F\mathbf t\mathbf t^{\mathsf T}
+\frac14H_{\rm full}\mathsf D.
\tag{16}
$$
将(14)–(15)代入(16)，逐项乘 $8/R$ 就是(13)。例如
$$
\frac8R N_{11}=\frac8R(t_2/2+RJ/4)=0,
$$
而 $(1,2)$ 与 $(2,2)$ 两项分别具有(13)所列的完整 $z$ 因子。它们是下一节降低分母的真实原因，不来自取某个零点商。

作为原式的直接推论，
$$
N(1)=N((v,0))=0,\qquad
N_B(1,(v,0))=\frac R8(b-d\alpha),\quad
N_B(1,(e,0))=-\frac{RJ}8.
\tag{17}
$$
式(17)不支付右侧任何新线性头。

## 4. 真实整行与更低的正乘生成

原内部核准确为
$$
\mathcal K=\mathsf A H^{-1}=
\begin{pmatrix}
4(J-b)/R&
2a+2(2n+1)b/R-8nJ/R&2a\\
2a+2(2n+1)b/R-8nJ/R&
-4a-8nb/R+16n^2J/R&2J/z\\
2a&2J/z&4(2nJ-b)/(zR)
\end{pmatrix}.
\tag{18}
$$
实际原行是
$$
g(v)=(1,v,e)\mathcal K,\qquad
\mathcal G(v)=(g_0(v),g_1(v),g_2(v),T(v)).
\tag{19}
$$
记
$$
G_0=g_0,\qquad G_1=zg_1,\qquad G_2=zg_2,\qquad X_0=G_0-T.
\tag{20}
$$
由(18)，三者都在未反演 $z$ 的多项式三点代数内：
$$
\begin{aligned}
G_0&=\mathcal K_{00}+\mathcal K_{01}v+2ae,\\
G_1&=z\mathcal K_{01}+z\mathcal K_{11}v+2Je,\\
G_2&=2az+2Jv+\frac{4(2nJ-b)}R e.
\end{aligned}
\tag{21}
$$
这里仅 $\mathcal K_{00},\mathcal K_{01},\mathcal K_{11}$ 出现在(21)，它们不含 $z^{-1}$。

定义两项正乘原值
$$
\widehat{\mathcal N}(v)=\frac{8z}R N(\mathcal G(v)),\qquad
\widehat{\mathcal P}(v)=\frac{8z^2}R P(\mathcal G(v)).
\tag{22}
$$
式(8)给无需任何 $z$ 逆的完整公式
$$
\boxed{
\widehat{\mathcal P}
=-4ndz^2X_0^3-6dzX_0^2G_1-6dzX_0G_2^2
-6G_1^2G_2+3G_1G_2^2+4nzG_2^3.}
\tag{23}
$$
令
$$
U_{12}=(4d-1)a-4nb-2d\beta,\qquad
U_{22}=8nJ-ca-2d^2\alpha+d\beta.
$$
式(12)–(13)则给
$$
\boxed{
\begin{aligned}
\widehat{\mathcal N}={}&
z(\mathcal N_{00}G_0^2+2\mathcal N_{03}G_0T+\mathcal N_{33}T^2)\\
&+2\mathcal N_{01}G_0G_1+2\mathcal N_{02}G_0G_2
+2U_{12}G_1G_2+U_{22}G_2^2\\
&+2\mathcal N_{13}G_1T+2\mathcal N_{23}G_2T .
\end{aligned}}
\tag{24}
$$
所以 $zN$ 与 $z^2P$ 确为多项式。这里“较低通用正乘界”指(23)–(24)直接显示的统一分母阶；不声称每个特殊系数都必须具有该最大阶，也不排除其它原组合还能约低。

全部乘法使用(2)，所需的三次归约可显式写为
$$
v^3=z+(1-2zn)v+e,\qquad
v^2e=-zRv-2zne,
$$
$$
ve^2=-2nz^2+4n^2z^2v+ze,
$$
$$
e^3=(1+2n)z^2-4nz^2v+(4n^2z^2-z)e.
\tag{25}
$$
(25)各式都是(2)的普通多项式组合。没有选择三根、忘记原重数或对任何乘法矩阵取逆。

## 5. 二次节点系数的矩阵抽取

为了避免把“基常数系数”错作在 $v=0$ 的任意评价，令
$$
\mathcal W=[\,\mathcal K\mid(\alpha,\beta,1)^{\mathsf T}\,],
\qquad \mathcal B=\mathcal W\mathcal N\mathcal W^{\mathsf T}.
$$
则
$$
\frac8R N(\mathcal G(v))=(1,v,e)\mathcal B(1,v,e)^{\mathsf T}.
$$
把它按(2)归约，准确得到
$$
\boxed{\begin{aligned}
\frac8R N_0&=\mathcal B_{00}+2z\mathcal B_{12}-z\mathcal B_{22},\\
\frac8R N_v&=2\mathcal B_{01}+\mathcal B_{11}
-4zn\mathcal B_{12}+z\mathcal B_{22},\\
\frac8R N_e&=2\mathcal B_{02}+\mathcal B_{11}-2zn\mathcal B_{22}.
\end{aligned}}
\tag{26}
$$
第一式中的两项归约贡献不能删掉。使用(24)直接形成 $\widehat N_0,\widehat N_v,\widehat N_e$ 与使用(26)再乘 $z$ 完全相同；这只是完整原二次式的两个普通表达，不是两次数学运行。

三次节点同样由(23)、(25)唯一抽取
$\widehat P_0,\widehat P_v,\widehat P_e$。

## 6. 七个实际正乘来源

现在按(5)代入 $J=J_0$。写
$$
\mathcal N(v)=N_0+N_vv+N_ee,\qquad
\mathcal P(v)=P_0+P_vv+P_ee .
$$
原同尺度 $M=4m^3$ 的六条节点系数是
$$
H_0=N_0,\quad H_v=N_v+M,\quad H_e=N_e+M,
$$
$$
C_0=P_0+2Mz,\quad
C_v=P_v+2M(1-2zn),\quad C_e=P_e+2M.
\tag{27}
$$
因此
$$
W_0=H_0,\quad W_1=H_v-H_e,\quad
W_2=C_0-2zH_v,
$$
$$
W_3=C_v-2(1-2zn)H_v,\qquad W_4=C_e-2H_v
\tag{28}
$$
正是已刊的五项同一个 $m$ 来源。反向由(28)和 $H_v=M+N_v$ 恢复(27)，没有分别给三点选一个立方根。

采用更低正乘值
$$
\boxed{\begin{aligned}
S_0&=\widehat N_0=\frac{8z}R W_0,\\
S_1&=\widehat N_v-\widehat N_e=\frac{8z}R W_1,\\
S_2&=\widehat P_0-2z^2\widehat N_v=\frac{8z^2}R W_2,\\
S_3&=\widehat P_v-2z(1-2zn)\widehat N_v=\frac{8z^2}R W_3,\\
S_4&=\widehat P_e-2z\widehat N_v=\frac{8z^2}R W_4 .
\end{aligned}}
\tag{29}
$$
它们全部是(27)的普通正乘组合；没有先局部化一个未知节点值。

已刊三个实际 mean $M_0,M_1,M_2$ 给
$$
q_b=\frac{M_0-4nM_1}{-2\mathfrak h},\quad
L_1=M_1-(2\beta-1)\mathfrak h\,q_b,
$$
$$
L_2=M_2-[c\beta(\beta-1)-2nRz]q_b,\qquad
\mathfrak h=4n\beta-c .
\tag{30}
$$
$\mathfrak h$ 的整个零面已经普通排除，故是原单位。三 mean 与 $(q_b,L_1,L_2)$ 的双向来源仍由(30)给出。

本文的完整七源于是固定为
$$
\boxed{L_1,L_2,S_0,S_1,S_2,S_3,S_4.}
\tag{31}
$$
原图 $z$ 为单位，故(31)与以前用 $z^3W_i$ 的七源在**原局部化环**生成相同理想；在未局部化的裸环不把正乘的不同 $z$ 厚度抹掉。

## 7. 普通差商回原与十四元九十八列

对任一剩余原值 $Z(\lambda,J)$，其分母只含已经付款的原量，定义有限普通差商
$$
Z_\lambda=\frac{Z(\lambda,J)-Z(\lambda_0,J)}{\lambda-\lambda_0},
\qquad
Z_J=\frac{Z(\lambda_0,J)-Z(\lambda_0,J_0)}{J-J_0}.
$$
它们是多项式差商，不以 $\lambda-\lambda_0$ 或 $J-J_0$ 为新逆元。由(6)得到
$$
\boxed{
Z(\lambda_0,J_0)
=Z(\lambda,J)
+\left(\frac{2Z_\lambda}{zn}
+\frac{4d\alpha Z_J}{znR}\right)N_w^0
-\frac{Z_J}R E_D.}
\tag{32}
$$
(23)–(31)可逐项乘入(32)。所以它们含完整真实 mean、两 D 节点、零点及同尺度节点来源；恢复误差没有通过某个隐含商丢失。

沿已刊定义
$$
q_z=\frac{2P_D}{nR},\qquad
\nu_1=\frac{8n}{R}(N_D-P_D)
+\frac{2n\kappa}{R}E_D-\frac{4\Delta}{zR}N_w^0,
\tag{33}
$$
以及(30)，在 $N_w^0,E_D$ 恢复后环中取
$$
\mathcal B_{14}=\mathcal A_{\mathfrak h}[\alpha,z,b]/(q_z,\nu_1,q_b),
\qquad
\mathcal A=\mathbb Q[n,\beta,(ndR)^{-1}].
$$
其完整全基自由基已经纯证为
$$
\mathcal E_{14}
=\{1,\alpha,\alpha^2,\alpha^3,\alpha^4,z,\alpha z\}\{1,b\}.
\tag{34}
$$
以(31)的每一源乘(34)的每一项，形成**全部九十八列**。该矩阵的 cokernel 精确是
$$
\mathcal B_{14}/(L_1,L_2,S_0,S_1,S_2,S_3,S_4)
$$
的系数模。其每次归约保 $q_z,\nu_1,q_b$ 三个普通商；再用(33)、(30)、(32)全部回到原条件。没有仅凭一般参数域秩推全环自由，没有省略某个基倍，也不假设局部化后的十维上界对应自由十元。

还须把原图的其它实际单位像局部化，并保 $M=4m^3$ 与 $M+N_v=0$。全十一条物理 $H$ 与十六条最高方程、实际位置和 Gram 限制仍作为进一步原条件，不由这九十八列自动满足。

## 8. 后继边界

本文允许后继 source 从(23)–(25)一次形成全部真实节点，减少不必要的分母幂和中间矩阵展开。任一后继普通返回都必须先形成全部(31)，保持全部原标签、实际分母与旧单位像，并明确它是必要参数覆盖、某条件域排除还是整图排除。

未知 $L,K,r_\alpha$、$b-d\alpha$、$J$、$\mu-a$、任意参数头和范数均未反演。本文不重复任何冻结的泛域尾、不新增试算，也不把本篇较低分母界记作一次已完成的计算结果。
