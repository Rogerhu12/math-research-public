# R150：唯一 2+2 全非零同块差的真 H 单位线性恢复与七个三参数原值

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。  
性质：完整纯证明；没有数学程序、导入、试算、因式预看或新执行。本篇不继续 run46335029892 的 FA1 gcd、六源总返回或未返纯 D 覆盖。

## 1. 准确新增范围与去重

当前原图仍是 essential-four、rank H=4、四个约化活动点、孤立零点四邻、m 非零的唯一 2+2 半权图。权记为
$$
a+b=c+d_{\rm wt}=\frac12,\quad
A=ab,\quad B=cd_{\rm wt},\quad
h=b-a,\quad k=d_{\rm wt}-c.
\tag{1}
$$
沿既刊全部原付款，四权、A、B、B−A、h、k、M 及完整加权节点值 TN 均为单位。

本篇使用已经实际完成的两步同块差排除：

- run46350226351 / job141621808974 关闭命名正图 Xi0 及其准确交换负图 Y0；
- run46354995529 / job141636927334 关闭缺图的两条完整曲线；配合原 conic 的 CRT 和开图有限幂运输，完整关闭 Xi0 与 Y0。

完整原排除见 [3947整Xi0与Y0普通返回](R150-appendix-essential-four-unit-four-unique-two-pair-entire-two-within-block-zero-differences-ordinary-exclusion.md)，blob **0b71e65d3ebcb7a83ea3ae83cf23c9dd7f05638b**。

因此在**当前完整原商**中
$$
\Xi=u_A-u_B,\qquad Y_0=u_C-u_D
$$
都为单位。此付款不来自旧 3830 的等块内边 U0 分量。它依赖新的全图普通返回与完整缺图运输，不能倒置历史范围。

既刊 3901：
[R150 原零点切向差单位与两根 PN 模型](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-zero-node-tangent-difference-unit-and-two-root-original-PN-model.md)，
正文 blob **2f9ea5ce33b660784c3cf4acbeb84c3395c1b166**，
已给 y 开图的原 Pw/Ew 首一二次、完整 Nzero 一次式及 E 单位。本篇不把那些结果换变量后重新称作新定理。

**新增内容**是：在全非零差范围，从完整 C/D 两个 H 节点的奇差，以真正单位系数1恢复整个二次坐标；保原二次残留，再用两 A-H、三条完整 PN 线性关系和完整 Nzero，得到七个纯参数原值。其全部普通正反来源及原三次尺度都保留。

## 2. 同一个完整原型与定义误差

令 G 为已刊真 mean/weighted-trace 恢复的归一 Gram，
$$
\tau Z=\sum_i a_iZ_i,\quad
\mathcal D=G\operatorname{diag}(a_i),\quad
\boldsymbol d=\mathcal D1,\quad f=\tau\boldsymbol d/2.
$$
完整原型仍为
$$
P(Z)=\frac{\tau Z^3}{2}
-\frac{3\tau Z\,\tau Z^2}{2}+(\tau Z)^3,
$$
$$
N(Z)=\frac{\tau[(\boldsymbol d-f)Z^2]}2
-\tau Z\,\tau(\boldsymbol dZ)+f(\tau Z)^2
+\frac{\tau(Z\mathcal DZ)}4.
\tag{2}
$$
记真实四行值
$$
p_i=P(G_{i\bullet}),\qquad n_i=N(G_{i\bullet}),\qquad T_N=\tau n_i.
$$
不以某个最高头或任意自由 Gram 替代这些值。

暂添独立原尺度 M，保
$$
J_0=\tau u-M,\quad
H_i=n_i+Mu_i^2,\quad C_i=p_i+u_i^3,
$$
$$
E_w=\tau u^2-2M^2,\quad
P_w=\frac{\tau u^3}{2}-\frac{3M\tau u^2}{2}+M^3,\quad N_w=N(u).
\tag{3}
$$
令 v=u/(2M)。则
$$
P(u)-P_w=J_0\mathcal J_P,\quad
\mathcal J_P=(\tau u)^2+M\tau u+M^2-\frac32\tau u^2.
$$
并有完整普通身份
$$
q_M:=M^3+\frac{T_N}{2}=\frac{\tau H-ME_w}{2},
$$
$$
E_{\rm tr}:=\tau p_i-2T_N
=\tau C-2\tau H-2P_w-ME_w.
\tag{4}
$$
本篇的参数基环保已刊四 mean 及 Etr=0 的准确普通来源。后面用到 Etr 时不把它增添为外部均值条件。

定义
$$
\mathcal H_i=n_i-2T_Nv_i^2,\qquad
\mathcal C_i=p_i-4T_Nv_i^3.
$$
不取 qM 商也有
$$
\boxed{H_i=\mathcal H_i+4q_Mv_i^2,\qquad
C_i=\mathcal C_i+8q_Mv_i^3.}
\tag{5}
$$
所以所有尺度误差始终带回同一原 qM。

## 3. 全非零差坐标；避免与旧 eta 混名

取真实四基
$$
1=(1,1,1,1),\quad q=(1,1,-1,-1),\quad
e_A=(b,-a,0,0),\quad e_B=(0,0,d_{\rm wt},-c)
$$
并写
$$
v=\lambda_0 1+\mu q+\xi e_A+y e_B,\qquad
\lambda_0-\frac12=\frac{J_0}{2M}.
\tag{6}
$$
由真实坐标
$$
\xi=\Xi/M,\qquad y=Y_0/M.
$$
此刻 xi、y 已由第1节全图结果付款。

为避免与原 mean 参数 eta=t²−D 混名，本篇用
$$
\boxed{\omega=ky,\qquad \mathfrak r=\frac{h\xi}{ky},\qquad
c_A=\frac A{h^2},\quad c_B=\frac B{k^2}.}
\tag{7}
$$
于是 omega、r、h、k 都为原单位，
$$
\xi=\frac{\mathfrak r\omega}{h},\qquad y=\frac{\omega}{k}.
$$
没有反 r−1、r+1 或其他未知 ratio 因子。

置
$$
\mathcal E=c_A\mathfrak r^2-c_B,\quad
\mathcal G=c_A\mathfrak r^3+c_B,\quad
\mathcal S=c_A\mathfrak r^2+c_B,\quad
\ell=-\frac{\mathcal G}{3\mathcal E}.
\tag{8}
$$
旧全局原切向差 E=Axi²−By² 满足
$$
E=\omega^2\mathcal E.
$$
因此 Ebar 也是已付原单位。这里不反 Gbar 或 Sbar。

## 4. 原 Pw/Ew 的完整二次来源

3901 的完整三次可在本坐标直接写成
$$
4P(v)=\omega^2L_P,\qquad
L_P=3\mathcal E\mu+\omega\mathcal G
=3\mathcal E(\mu-\ell\omega).
\tag{9}
$$
因 P 对共同平移不变，该式不要求 J0=0。且
$$
P(v)=\frac{P_w+J_0\mathcal J_P}{8M^3}.
$$

令
$$
Q_0=\mu^2+\frac{\omega^2\mathcal S}{2}-\frac14.
$$
未取定义商时
$$
\boxed{Q_0=\frac{E_w}{4M^2}
-\frac{J_0}{2M}\left(\lambda_0+\frac12\right).}
\tag{10}
$$
定义
$$
\mathcal C=4\mathcal G^2+18\mathcal E^2\mathcal S,\qquad
q_\omega=\mathcal C\omega^2-9\mathcal E^2.
\tag{11}
$$
平方差给准确普通身份
$$
\boxed{
q_\omega=36\mathcal E^2Q_0
+4(\omega\mathcal G-3\mathcal E\mu)L_P.
}
\tag{12}
$$
同时
$$
\mathcal C\,\frac{\omega^2}{9\mathcal E^2}
=1+\frac{q_\omega}{9\mathcal E^2}.
\tag{13}
$$
故 Cbar 在原零点二三矩商中为单位；这不是裸参数环先验单位。只在已有(9)–(13)普通付款后记
$$
b_\omega=\frac{9\mathcal E^2}{\mathcal C}.
\tag{14}
$$

因此原二次环境可以暂写为 omega²=bomega，完整保两根。但本篇下一步使用真实活动 H 条件线性消去这个坐标，不选一个二次根。

## 5. 新 H 奇差的系数1恢复；完整原误差

保完整节点平均与奇差：
$$
n_{0A}=\frac{n_A+n_B}{2},\quad p_{0A}=\frac{p_A+p_B}{2},\quad
n_{0B}=\frac{n_C+n_D}{2},
$$
$$
n_{1A}=\frac{n_A-n_B}{2h},\quad
p_{1A}=\frac{p_A-p_B}{2h},\quad
n_{1B}=\frac{n_C-n_D}{2k},\quad
p_{1B}=\frac{p_C-p_D}{2k}.
\tag{15}
$$
仅 h、k 是先前旧单位；没有反任何单个 node 值。

设
$$
p_A^\circ=\ell+\frac{\mathfrak r}{2},\qquad
p_B^\circ=\frac12-\ell,\qquad
D_B=\frac{2k^2n_{1B}}{T_N}.
$$
原 C/D 值的差和为
$$
v_C-v_D=\frac{\omega}{2k},\qquad
v_C+v_D=2\lambda_0-2\mu+\omega.
$$
故完整 H 奇差给
$$
\frac{k}{T_N}(\mathcal H_C-\mathcal H_D)
=D_B-\omega(2\lambda_0-2\mu+\omega).
\tag{16}
$$
定义纯参数恢复值
$$
\boxed{\Omega=D_B-2p_B^\circ b_\omega.}
\tag{17}
$$
把 lambda、mu 的误差完整保留，(16)直接化成
$$
\boxed{
\Omega-\omega
=\frac{k}{T_N}(\mathcal H_C-\mathcal H_D)
+\frac{\omega}{M}J_0
+\frac{2p_B^\circ}{\mathcal C}q_\omega
-\frac{2\omega}{3\mathcal E}L_P.
}
\tag{18}
$$
其中 Hcal 回真 H 的误差已由(5)明确给出。

式(18)的 omega 线性系数是1。没有倒 H 奇差、n1B、Omega 的未付分子，或一个新参数 norm。它把整个二次坐标唯一恢复，同时保原二次为
$$
\boxed{F_Q=\mathcal C\Omega^2-9\mathcal E^2.}
\tag{19}
$$
其普通运输为
$$
F_Q-q_\omega=\mathcal C(\Omega-\omega)(\Omega+\omega).
\tag{20}
$$
并且
$$
\boxed{\Omega\,\frac{\mathcal C\Omega}{9\mathcal E^2}
=1+\frac{F_Q}{9\mathcal E^2}.}
\tag{21}
$$
所以 Omega 在最终原商中自动为单位。式(21)是后继反向模型的普通单位证书，不是再开一个未经排除的 Omega 非零图。

## 6. 全部恢复零点值在同一点；两 A-H 低式

设所有后继均在同一个 omega=Omega、mu=ell Omega、lambda0=1/2 上评价。四值为
$$
v_A^*=\frac12+\Omega\left(p_A^\circ+\frac{\mathfrak r}{4h}\right),\quad
v_B^*=\frac12+\Omega\left(p_A^\circ-\frac{\mathfrak r}{4h}\right),
$$
$$
v_C^*=\frac12+\Omega\left(p_B^\circ+\frac1{4k}\right),\quad
v_D^*=\frac12+\Omega\left(p_B^\circ-\frac1{4k}\right).
\tag{22}
$$
不能把四个 node 分别选不同的 omega 根。

定义
$$
V_A=(p_A^\circ)^2+\frac{\mathfrak r^2}{16h^2},
$$
$$
F_{H0}=n_{0A}-\frac{T_N}{2}
-2T_Np_A^\circ\Omega-2T_NV_A b_\omega,
$$
$$
F_{H1}=n_{1A}
-\frac{T_N\mathfrak r\Omega}{2h^2}
-\frac{T_N\mathfrak r p_A^\circ b_\omega}{h^2}.
\tag{23}
$$
原平方展开及(19)给完整短除
$$
\boxed{
\frac{\mathcal H_A^*+\mathcal H_B^*}{2}
=F_{H0}-\frac{2T_NV_A}{\mathcal C}F_Q,
}
$$
$$
\boxed{
\frac{\mathcal H_A^*-\mathcal H_B^*}{2h}
=F_{H1}
-\frac{T_N\mathfrak r p_A^\circ}{h^2\mathcal C}F_Q.
}
\tag{24}
$$
C/D 的原奇差自动成为
$$
\boxed{
\frac{\mathcal H_C^*-\mathcal H_D^*}{2k}
=-\frac{T_Np_B^\circ}{k^2\mathcal C}F_Q.
}
\tag{25}
$$
即使 pA°、pB° 或 V_A 为零，(24)–(25)仍是完整普通式，没有删头。

还必须恢复 B 两 H 的均值。直接由(22)，
$$
\tau v^*=\frac12,\qquad
\tau(v^*)^2-\frac12=\frac{F_Q}{36\mathcal E^2},\qquad
\tau(v^*)^3-\frac12=\frac{F_Q}{24\mathcal E^2}.
\tag{26}
$$
第三式用(9)的三次恒等，未另加一个矩条件。因此
$$
\tau\mathcal H^*=-\frac{T_N}{18\mathcal E^2}F_Q.
\tag{27}
$$
若 H0A、H1A、H1B 分别为(24)、(25)的左端，则
$$
\boxed{
\frac{\mathcal H_C^*+\mathcal H_D^*}{2}
=2\tau\mathcal H^*-H0A+2h^2H1A+2k^2H1B.
}
\tag{28}
$$
故 FQ、FH0、FH1 保留全部四个真实 H 节点，没有只保一个范数。

## 7. 三条真正 PN 线性式与其余全部 P 节点

使用完整原组合
$$
R_i=C_i-2v_iH_i
=\mathcal C_i-2v_i\mathcal H_i
=p_i-2v_i n_i.
\tag{29}
$$
式(29)未取 qM 商，三次尺度项直接相消。这是本篇降低次数的真实原来源，不是对 p/n 独立选根。

在(22)同一点定义
$$
F_{R0}=p_{0A}-n_{0A}
-2p_A^\circ\Omega n_{0A}
-\frac{\mathfrak r\Omega}{2}n_{1A},
$$
$$
F_{R1}=p_{1A}-(1+2p_A^\circ\Omega)n_{1A}
-\frac{\mathfrak r\Omega}{2h^2}n_{0A},
$$
$$
F_{R2}=p_{1B}-(1+2p_B^\circ\Omega)n_{1B}
-\frac{\Omega}{2k^2}n_{0B}.
\tag{30}
$$
直接乘开两个 node 的均值与差：
$$
\boxed{
F_{R0}=\frac{R_A^*+R_B^*}{2},\quad
F_{R1}=\frac{R_A^*-R_B^*}{2h},\quad
F_{R2}=\frac{R_C^*-R_D^*}{2k}.}
\tag{31}
$$
三式对恢复点 Omega 都只有一次；没有把任何 ni 当分母。

B 块最后一个均值有完整原来源。由(26)及定义，
$$
\boxed{
\tau R^*=E_{\rm tr}-2\tau(v^*\mathcal H^*)
-\frac{T_N}{6\mathcal E^2}F_Q.
}
\tag{32}
$$
于是
$$
\boxed{
\frac{R_C^*+R_D^*}{2}
=2\tau R^*-F_{R0}+2h^2F_{R1}+2k^2F_{R2}.}
\tag{33}
$$
在(24)–(28)全 H 返回后，(32)–(33)把最后两个 R 节点返回。因此
$$
\mathcal C_i^*=R_i^*+2v_i^*\mathcal H_i^*
$$
返回全部四个三次节点；(5)再回真 Ci。没有把 weighted trace 用作外部均值，也没有省去任何 P 节点。

## 8. 完整 Nzero 的第七个值

为自含，引用3901的完整 N 四基矩阵：
$$
N\ \leftrightarrow\
\begin{pmatrix}
0&1&a_N&b_N\\
1&2t&c_N&d_N\\
a_N&c_N&e_N&f_N\\
b_N&d_N&f_N&g_N
\end{pmatrix}.
\tag{34}
$$
这些系数由同一原 G 定义。若
$$
G_{AB}=(t+1)/A,\quad G_{CD}=(t-1)/B,\quad
G_{\rm cross}=\mathcal P+\mathcal Qe_A+\mathcal Re_B+16z_Ge_Ae_B,
$$
则
$$
\xi_A=\frac{2(t+1)h}{A}+\frac{\mathcal Q}{2},\quad
\xi_B=\frac{2(t-1)k}{B}+\frac{\mathcal R}{2},
$$
$$
a_N=A\xi_A/8,\quad b_N=B\xi_B/8,\quad
c_N=a_N+(t+1)h/2,\quad d_N=-b_N-(t-1)k/2,
$$
$$
e_N=A(\mathcal P+8)/16+2ha_N,\quad
g_N=B(\mathcal P-8)/16+2kb_N,\quad f_N=ABz_G.
\tag{35}
$$
这里 z_G 是原 mean 的边坐标，不是新的零点变量。

定义
$$
L_N^\circ=\ell+\frac{\mathfrak r a_N}{h}+\frac{b_N}{k},
$$
$$
Q_N^\circ=
2t\ell^2+2\ell\left(\frac{\mathfrak r c_N}{h}+\frac{d_N}{k}\right)
+\frac{\mathfrak r^2e_N}{h^2}
+\frac{2\mathfrak r f_N}{hk}+\frac{g_N}{k^2}.
\tag{36}
$$
完整 N 在 lambda0=1/2、mu=ell omega 时准确为
$$
N_*(\omega)=\omega L_N^\circ+\omega^2Q_N^\circ.
$$
因此第七值取
$$
\boxed{F_N=L_N^\circ+\Omega Q_N^\circ,\qquad
N(v^*)=\Omega F_N.}
\tag{37}
$$
L_N°、Q_N° 的零面及两头同时零全部保留。

为明确回原，令
$$
B_\mu=1+2t(\mu+\ell\omega)
+2\omega\left(\frac{\mathfrak r c_N}{h}+\frac{d_N}{k}\right).
$$
矩阵(34)的平方差给未取定义商普通式
$$
\boxed{
\frac{N_w}{4M^2}-N_*(\omega)
=\frac{J_0}{M}
\left(\mu+\frac{\mathfrak r\omega a_N}{h}
+\frac{\omega b_N}{k}\right)
+\frac{L_P}{3\mathcal E}B_\mu.
}
\tag{38}
$$
再有
$$
N_*(\omega)-N_*(\Omega)
=(\omega-\Omega)
[L_N^\circ+(\omega+\Omega)Q_N^\circ].
\tag{39}
$$
所以(18)、(21)、(37)–(39)给 FN 的完整正反原标签。不把完整 Nzero 替换成某个旧必要式。

## 9. 七个纯三参数原值与准确双向模型

固定七值为
$$
\boxed{
F_Q,\ F_{H0},\ F_{H1},\
F_{R0},\ F_{R1},\ F_{R2},\ F_N.}
\tag{40}
$$
在某张已刊原 mean conic 图上，原权/Gram 的基参数是(D,s)；新比值 r 提供第三个参数。七值都是同一点上的真实原有理函数，不再含自由 omega 或一个被选根。

其纯性来自真实标签交换。A/B 交换时 h、xi 同时变号，C/D 交换时 k、y 同时变号；所以 omega、r、cA、cB 不变。所有(15)的平均/归一奇差、aN/h、bN/k、cN/h、dN/k、eN/h²、fN/(hk)、gN/k²都不变。因此(40)在完整两个二次权环境中属于纯(D,s,r)基环。没有靠软件把非纯量强行取基底常数。

精确反向模型为：

- 在同一真实 mean/weighted-trace 参数基环上，保全部旧物理单位像；
- 施全部七值(40)；
- 保首一三次 $q_M=M^3+T_N/2$ 的全部根；
- 用(17)、(22)恢复同一个四元 v，再令 $u_i=2Mv_i$。

正向由(4)、(9)–(20)、(24)–(25)、(29)–(31)、(38)–(39)给出。反向由(21)付 Omega，(22)使 J0=0、LP=0；(26)返回
$$
E_w=\frac{M^2}{9\mathcal E^2}F_Q,\qquad P_w=0.
\tag{41}
$$
(24)–(28)返回全部 Hcal，(31)–(33)返回全部 R 和 Ccal；(5)与 qM 再返回全部真 Hi/Ci。最后
$$
N_w=4M^2\Omega F_N.
\tag{42}
$$

在暂不消元的普通坐标环中，可以等价地保
$$
J_0,\ q_M,\ L_P,\ \omega-\Omega
$$
与(40)，所有单位由(13)、(21)等原证书支付。每次从 u、mu、omega 到恢复值的评价差都是一次差或有限幂差，(18)、(38)、(39)已经给出最关键的完整误差。故该等价保原非约化厚度，不只是几何点集重建。

对实际四邻 $v_i^*$ 和其他尚未自动恢复的物理单位，反向模型仍按原来源局部化；不能删掉其零像，也不能以某个参数 norm 代替。公式本身只倒已付 h,k,M,TN,Ebar,Cbar，没有倒个别 pi/ni、Omega 的未知裸参数分子、r±1、pA°、pB°、LN° 或 QN°。

## 10. 两块交换及新旧结论边界

真实块交换下
$$
(c_A,c_B,\mathfrak r,\omega,\mu)\mapsto
(c_B,c_A,\mathfrak r^{-1},\mathfrak r\omega,-\mu),
$$
$$
\mathcal E\mapsto-\mathcal E/\mathfrak r^2,\quad
\mathcal G\mapsto\mathcal G/\mathfrak r^3,\quad
\ell\mapsto-\ell/\mathfrak r,\quad
\mathcal C\mapsto\mathcal C/\mathfrak r^6,\quad
b_\omega\mapsto\mathfrak r^2b_\omega.
\tag{43}
$$
这些使用的是已付 r；不选择新 chart 分量。

但 Omega 是用指定 B-H 奇差恢复，交换后的 Omega 并非在未施节点条件的裸参数环里自动等于 rOmega。准确误差为
$$
\boxed{\Omega^{\rm swap}-\mathfrak r\Omega
=\frac{2h^2}{T_N}F_{H1}.}
\tag{44}
$$
所以完整七值模型按普通原节点理想运输，而不是仅比较某两个必要多项式的根集。

本篇新增的是完整 H 奇差的单位线性恢复、全二次残留、三条真 PN 线性来源与七值双向模型。它不是对已冻结六来源联合 gcd 换排序或换预算；没有运行新三参数消元，也没有把(40)称作全图有限或为空。完整原十一 H、最高 P 的其余系数、真实五次极式与支撑关联仍保留。以后若设计新的原输入，必须明确新增来源、全部实际分母和准确返回；本文没有启动这样的数学程序。
