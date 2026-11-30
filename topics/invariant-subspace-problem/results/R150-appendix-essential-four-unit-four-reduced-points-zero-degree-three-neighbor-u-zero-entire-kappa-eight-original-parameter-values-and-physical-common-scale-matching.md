# R150：κ 线性恢复后剩余两均值、同 m 节点与五条真实 K 匹配的普通参数模型

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

**结论与增量。** 承接整 κjet 的旧单位线性恢复，本篇把尚保留的两条完整 mean 与五条同 m 节点，运输为同一参数环中的七个实际值。连同已成的 Eκ，共为八个纯参数来源。全过程先保真实原式，再正乘已付线性头；不反某个参数范数，也不删除任一新系数零面。

另用一条真实 AD 边的旧单位值唯一恢复共同 Gram 尺度，并给其余五条 K 匹配和同一个物理 m 的准确普通式。三个实际邻点、四个真实幅度与原 K 均留在模型内，不以一个抽象自由 Gram 代替物理数据。

这是加入真实 κjet 后的新完整接口；3971 旧七源九十八列没有使用该 κ 条件。本篇不重开那个未返目标，也不运行或登记新数学程序。八值的共同零集是否为空、它们是否独立、任何进一步参数消元，均不在本篇宣称。

## 1. 原范围与准确依赖

仍只处理原四个约化单位活动点、孤立零点 w、恰三邻、完整活动 K4、u=0、w 真实分歧，并保整 κjet 条件。

直接引用：

1. [整 κ 的邻值一次恢复及全四 mean 参数式](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-entire-kappa-neighbor-weighted-eta-recovery-and-full-mean-scalar.md)，blob 4ba94597ce64480e9c8c461f0c4a5bd43e7932bb，以下称 κ-mean 稿；
2. [原三 mean 二次式](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-sum-one-three-original-quadratics-and-head-preserving-linear-source.md)，第2–6节；
3. [u0 稀疏完整 P/N](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-sparse-true-PN-positive-multiples-and-fourteen-seven-source-interface.md)，blob b1790a122c49263e7586df309320d5345c6b42ce，特别完整原函数、真实整行与 zN/z²P 正乘界；
4. [一般三邻完整原矩阵](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-nonzero-weight-sum-full-original-matrix-and-monic-quadratic-source.md)，blob 9f140b4d7024cff5cbe2fd2f08569e60eef5567f；
5. [非邻定义商的完整有限回填](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-entire-D-first-nonneighbor-finite-original-correction.md)，blob d40aebed7f34bcc6657d679fed6abbf2518d7be2。

所有下列显式参数式先在命名非邻/u/矩定义商中书写，第7节列出逐层普通回填。此约定不把原矩条件或者零点非邻条件冒称为全环字面恒等。

记
$$
d=1-n,\quad R=2n-1,\quad c=1+2d=3-2n,
$$
$$
e=v^2-v,\qquad
v^3-v^2+2nzv-z=0,\qquad
\tau_\triangle(1,v,e)=(n,1/2,0).
\tag{1}
$$
原 n,d,R,z、全部活动权、v_i、v_i−1及各邻值差已付。D 列仍为
$$
T=\alpha+\beta v+e,\qquad \mu=n\alpha+\beta/2.
$$
保同一实际三根，不选嵌入。

为避免记号混淆，本篇的 b=η/R是旧内部坐标，不是活动点权；Jop=z(h+d)也不是 D-star 的加权二次值。设
$$
a=-\frac d{2n},\qquad
\omega=\frac z2+\alpha\left(Rn\alpha+R\beta-\frac{d^2}{n}\right).
\tag{2}
$$
已刊 Nw、ED 恢复后，
$$
\lambda=Ra,\qquad J_{\rm op}=\beta b+\omega.
\tag{3}
$$

## 2. κ 的真实线性头与有限代入

沿 κ-mean 稿，置
$$
C=c\alpha-4nz,\qquad A_\eta=4ndC,
$$
$$
W=
R\left\{
2d^2z(c-4n\beta)+ncR[z(1-4\beta)-2d\alpha^2]
\right\},
$$
$$
L_\eta=R A_\eta=4ndRC.
\tag{4}
$$
κ 的同点一次原源准确为
$$
\boxed{\mathfrak b_\kappa=L_\eta b-W=K_\eta.}
\tag{5}
$$
Lη是原已付单位的像，未取商付款用 κ-mean 稿的真实 C_a及完整差。它不是未知参数范数。

定义
$$
b_*=\frac{W}{L_\eta},\qquad
J_*=\beta b_*+\omega.
\tag{6}
$$
下面所有正乘值都有不用 Lη逆的定义。

对任意 b次≤r的多项式 f(b)=Σj=0^r f_j b^j，定义
$$
f^{[\kappa]}=\sum_{j=0}^r f_j L_\eta^{\,r-j}W^j,
$$
$$
\mathscr D_f=
\sum_{j=1}^r f_jL_\eta^{\,r-j}
\sum_{\ell=0}^{j-1}(L_\eta b)^{j-1-\ell}W^\ell.
$$
则完整普通身份为
$$
\boxed{
L_\eta^r f(b)-f^{[\kappa]}
=\mathfrak b_\kappa\,\mathscr D_f.}
\tag{7}
$$
(7)包含整个头像与幂零，不是只在域中代根。实际头付款后，其反向同样普通成立。

## 3. 剩余两个 mean 的全系数

原三个 mean 组合为
$$
\mathcal M_0=\tau_\triangle E_\triangle-3dE_D,\qquad
\mathcal M_1=\frac{\tau_\triangle(vE_\triangle)}R,
$$
$$
\mathcal M_2=
\frac{\tau_\triangle((e+2zn)E_\triangle)-2zndE_D}{R}.
\tag{8}
$$
全部测试向量1,v,e+2zn属于同一个可逆三点基；因此连同ED，三M与全部三个活动 mean 普通等价。

先按(3)恢复Jop，写
$$
\mathcal M_i=A_i b^2+B_i b+C_i.
$$
此处 A_i,B_i,C_i只是系数，不是节点标签。余下两条的全部六项为
$$
\begin{aligned}
A_1={}&c-6\beta+8n\beta^2,\\
B_1={}&(16n\beta-6)\omega+a(c-3\beta)
-d(c\alpha+\beta)+2dz,\\
C_1={}&8n\omega^2-3a\omega+\frac{d^3\alpha}{n}
-\frac{dR}{2}\alpha(\alpha+\beta)\\
&+z\left[\frac{d^2(d-\tfrac14)}{n^2}-d\beta\right],
\end{aligned}
\tag{9}
$$
以及令 A*=R²−R+1后
$$
\begin{aligned}
A_2={}&c\beta(\beta-1)-2nRz,\\
B_2={}&c(2\beta-1)\omega+cd\alpha\beta
+z\left[\frac{dA_*}{n}-2d(R+2)\beta\right],\\
C_2={}&c\omega^2+cd\alpha\omega\\
&+z\left[\frac{dA_*\beta}{2n}-2d(R+2)\omega
-\frac{d^2c}{2n}-2d^2R\alpha-\frac{dR\beta^2}{2}\right]
+Rdz^2 .
\end{aligned}
\tag{10}
$$
这些是已刊原(8)的真实系数，不增添对参数的偏导条件。

新增 κ 限制下的两个普通参数值定义为
$$
\boxed{
\mathscr E_i=A_iW^2+B_iL_\eta W+C_iL_\eta^2
\qquad(i=1,2).}
\tag{11}
$$
它们与原式的完整差为
$$
\boxed{
L_\eta^2\mathcal M_i-\mathscr E_i
=\mathfrak b_\kappa
[A_i(L_\eta b+W)+B_iL_\eta].}
\tag{12}
$$
前一 κ-mean 稿的 Eκ同时满足
$$
\boxed{L_\eta^2\mathcal M_0(b_*)=E_\kappa/n^2.}
\tag{13}
$$
因为 τfullE=τ△E+dED、M0=τ△E−3dED，并且该稿的正乘是
n²R²Aη²=n²Lη²，(13)来自同一原trace恒等式，不依赖PD或ND。

故保旧恢复和(5)后，Eκ、𝓔₁、𝓔₂、ED完整恢复四个原mean。未知 A₁、A₂、各 B_i 均不取逆；尤其不能只保两个正乘值而丢掉 Eκ。

## 4. 同一点完整 P/N，保真第四列

为了固定后面五值的来源，给出全部有限形成规则。

仍在基(1,v,e)中，内部算子为
$$
\mathsf A=
\begin{pmatrix}
a-b&a+b-2J_{\rm op}&-zRa\\
2nb-2da&-a-b+4nJ_{\rm op}&-RJ_{\rm op}\\
J_{\rm op}/z-d&a+J_{\rm op}/z&2b-4nJ_{\rm op}
\end{pmatrix}.
\tag{14}
$$
真实行核
$$
\mathcal K=\mathsf A H^{-1}=
\begin{pmatrix}
4(J_{\rm op}-b)/R&
2a+2(2n+1)b/R-8nJ_{\rm op}/R&2a\\
2a+2(2n+1)b/R-8nJ_{\rm op}/R&
-4a-8nb/R+16n^2J_{\rm op}/R&2J_{\rm op}/z\\
2a&2J_{\rm op}/z&4(2nJ_{\rm op}-b)/(zR)
\end{pmatrix}
\tag{15}
$$
给出
$$
\mathcal G(v)=\bigl((1,v,e)\mathcal K,\ T(v)\bigr).
\tag{16}
$$
D行是(T,0)，不是(T,1)。

对任意完整四点函数Y=(x₀+x₁v+x₂e,y_D)，令X=x₀−y_D。真三次为
$$
\frac{8P(Y)}R
=-4ndX^3-6dX^2x_1-6dzXx_2^2
-6zx_1^2x_2+3zx_1x_2^2+4nz^2x_2^3.
\tag{17}
$$
真二次仍是
$$
N_G(Y)=\frac12\tau((d_{\rm vec}-F)Y^2)
-\tau Y\,\tau(d_{\rm vec}Y)+F(\tau Y)^2
+\frac14\tau(YDY),
\tag{18}
$$
保整个第四点和最后交叉。为把全部正乘界写明，(18)的对称系数阵𝒩定义为8N/R=Y_c^T𝒩Y_c，其十项为
$$
\begin{array}{ll}
\mathcal N_{00}=2cda-4d^2\mu,
&\mathcal N_{01}=cb-2d^2\alpha,\\
\mathcal N_{02}=-cJ_{\rm op}+dz,
&\mathcal N_{03}=-4d^2a-2dR\mu,\\
\mathcal N_{11}=0,
&\mathcal N_{12}=z[(4d-1)a-4nb-2d\beta],\\
\mathcal N_{13}=-d(2b+R\alpha),
&\mathcal N_{22}=z[8nJ_{\rm op}-ca-2d^2\alpha+d\beta],\\
\mathcal N_{23}=d(2J_{\rm op}-z),
&\mathcal N_{33}=4dn\mu-2dRa.
\end{array}
\tag{19}
$$
矩阵的N₁₁=0以及N₁₂、N₂₂的完整z因子不删除。用(15)、(17)、(19)直接可见
$$
zN_G(\mathcal G(v)),\qquad z^2P(\mathcal G(v))
\tag{20}
$$
在未反z的三点多项式代数中形成。这里只需将(1)的首一三次取普通余式，不选择其根。

按(3)恢复Jop后，(15)每项对b至多一次，(19)对b至多一次。因此(20)对b均至多三次。此具体次数界不靠一次试算，也不预估消元秩。

写
$$
N_G(\mathcal G(v))=N_0+N_vv+N_ee,\qquad
P(\mathcal G(v))=P_0+P_vv+P_ee.
\tag{21}
$$
这些是同一首一余式的三个系数；“常数系数”不是把某个非物理v取0的任意评价。

## 5. 五个同 m 参数值与全六节点的反向

以(7)的r=3定义
$$
\mathsf N_j=L_\eta^3\,zN_j(b_*),\qquad
\mathsf P_j=L_\eta^3\,z^2P_j(b_*)\quad(j=0,v,e).
\tag{22}
$$
(22)的右端只作显示；真正定义是(7)的正幂和，因(20)不含Lη或z的新逆。全部值在同一
Q[n,α,β,z,(nR)⁻¹]
系数环中给出；实际物理支持随后完整保留。

固定五个新值为
$$
\boxed{
\begin{aligned}
\Psi_0&=\mathsf N_0,\\
\Psi_1&=\mathsf N_v-\mathsf N_e,\\
\Psi_2&=\mathsf P_0-2z^2\mathsf N_v,\\
\Psi_3&=\mathsf P_v-2z(1-2nz)\mathsf N_v,\\
\Psi_4&=\mathsf P_e-2z\mathsf N_v.
\end{aligned}}
\tag{23}
$$
所有z幂都按相同的(20)保留。

令M=4m³，真实同尺度节点的六系数是
$$
N_0,\quad N_v+M,\quad N_e+M,
$$
$$
P_0+2Mz,\quad P_v+2M(1-2nz),\quad P_e+2M.
\tag{24}
$$
在κ恢复后，再保一条实际尺度式
$$
\boxed{\mathsf T_m=\mathsf N_v+4m^3L_\eta^3z.}
\tag{25}
$$
则(23)、(25)反向恢复全部(24)，因为相应正乘分子准确为
$$
\begin{array}{c|c}
\text{原节点}&\text{κ恢复后的正乘分子}\\ \hline
N_0&\Psi_0\\
N_v+M&\mathsf T_m\\
N_e+M&\mathsf T_m-\Psi_1\\
P_0+2Mz&\Psi_2+2z^2\mathsf T_m\\
P_v+2M(1-2nz)&\Psi_3+2z(1-2nz)\mathsf T_m\\
P_e+2M&\Psi_4+2z\mathsf T_m
\end{array}
\tag{26}
$$
前三行分母是Lη³z，后三行是Lη³z²，全部为已付实际单位像。恢复前再加(7)的Bκ差商及第7节旧λ/Jop费用。此反向保所有幂零，不给三个节点分别选立方根。

因此整κ模型中的完整原均值和节点要求为：
$$
\boxed{
E_\kappa,\ \mathscr E_1,\ \mathscr E_2,\
\Psi_0,\Psi_1,\Psi_2,\Psi_3,\Psi_4,}
\tag{27}
$$
再保(25)、原P_D/N_D、Nw/ED、原基础及尺度定义。这里(27)是八值，不是将旧3971七源换一种算法重新执行。

## 6. 五条真实 K 匹配与物理共同尺度

令
$$
L_{ij}=\gamma_i'\gamma_j'
K_{\rm phys}(\bar v(t_i),\bar v(t_j))
$$
为实际物理Gram值；所有活动K4边均为旧单位。所有点和幅度仍为原实际数据。

从(15)–(16)取κ恢复的G*，其D列为T_i。内部三条边对b至多一次，所以
$$
\widetilde G_{ij}=L_\eta G_{ij}^*\quad(i,j\in\{A,B,C\})
\tag{28}
$$
也可按(7)的r=1正幂形式定义。原头付款沿 κ-mean 稿，不能在裸参数商里额外倒某个旧支持的norm。

固定选择原AD边，不根据任何计算结果选择枢轴。T_A是原D边的旧单位，故
$$
\gamma_0=L_{AD}/T_A
\tag{29}
$$
是唯一真实共同Gram尺度。保其原定义差
ε_AD=L_AD−γT_A，准确有γ−γ₀=−ε_AD/T_A。

其余五条完整匹配可普通写成
$$
\boxed{
\mathscr K_B=T_AL_{BD}-T_BL_{AD},\qquad
\mathscr K_C=T_AL_{CD}-T_CL_{AD},}
$$
$$
\boxed{
\mathscr K_{ij}=L_\eta T_A L_{ij}
-L_{AD}\widetilde G_{ij}\quad
(ij=AB,AC,BC).}
\tag{30}
$$
没有省掉第三条内部边。

若ε_ij=L_ij−γG*ij，则
$$
\mathscr K_B=T_A\epsilon_{BD}-T_B\epsilon_{AD},\qquad
\mathscr K_C=T_A\epsilon_{CD}-T_C\epsilon_{AD},
$$
$$
\mathscr K_{ij}
=L_\eta T_A\epsilon_{ij}
-\widetilde G_{ij}\epsilon_{AD}.
\tag{31}
$$
反向只除已付Lη,T_A。κ恢复前的G−G*差按(7)和原λ/Jop差返回。故(30)和εAD正是全部真实六条K定义的完整同点替换，不是由抽象Gram秩代替物理K。

最后保原物理mphys，不能把(25)当成独立可选的立方根。由m=mphys/γ及(29)，实际尺度式的无γ分母代表为
$$
\boxed{
\mathscr M_{\rm phys}
=4m_{\rm phys}^3T_A^3L_\eta^3z
+L_{AD}^3\mathsf N_v.}
\tag{32}
$$
其完整普通来源为
$$
\begin{aligned}
\gamma^3\mathscr M_{\rm phys}
={}&L_{AD}^3
[\gamma^3\mathsf N_v+4m_{\rm phys}^3L_\eta^3z]\\
&-4m_{\rm phys}^3L_\eta^3z\,\epsilon_{AD}
[L_{AD}^2+L_{AD}\gamma T_A+\gamma^2T_A^2].
\end{aligned}
\tag{33}
$$
右边第一括号为γ³倍(25)，第二行为完整立方差。γ、LAD、TA都原已付，故(32)与真实同m条件普通等价。原mphys=τUphys定义及全部真实五列尺度仍保留。

## 7. 逐层普通运输，不把规范代表误作真单位

所有后继量按以下顺序形成并回原；这不是程序运行次序，而是有限纯恒等式的依赖顺序。

首先保原λ、Jop两个恢复误差。非邻和矩商内准确有
$$
\lambda-Ra=-\frac{2N_w^{\,0}}{zn},\qquad
J_{\rm op}-(\beta b+\omega)
=\frac{E_D}{R}-\frac{4d\alpha N_w^{\,0}}{znR}.
\tag{34}
$$
任何(8)、(17)–(24)对λ、Jop的替换都用有限逐变量差商乘(34)。不把某个独立参数的偏导当成额外原条件。

其次应用(7)，它逐项给全部Mi、Ni、Pi及Gij的Bκ乘子；三点余式只是原首一特征式的普通余商。最后保真实尺度εAD、全部其他边定义，并用(31)、(33)乘回。

若尚未取非邻或矩商，使用 κ-mean 稿第9节的完整
H_a/X_a、σ−2nz、高矩递推、εmat/εD/εN及t差商。特别
$$
t=\frac{K(w,u_D)}{2\gamma m},\quad
N_w^0=\frac{H_w}{4m^2}-t\,DN((v,0))[e_D]
-t^2\frac{dR}{2}(\mu_a-F),
$$
$$
P_D=\mathcal C_D-8m^3t^3,\qquad
N_D=\mathcal H_D-4m^3t^2.
\tag{35}
$$
所以本篇的两个D值和Nw没有在未取商时少一个非邻标签。

参数C、Lη只是实际已付 C_a及头的像。所有普通回返先在(7)、(12)、(31)、(33)中正乘，保C_a−C的有限误差，再用真实旧逆证书付款；不能以一个规范代表恰为0就声称原旧单位为0。合并全部乘子后，只需实际旧分母的共同正乘。

## 8. 同三真实根的一个简便原权核对

以下只简化坐标检查，不声明新单位。设
$$
p(X)=X^3-X^2+2nzX-z.
$$
对完整三点Lagrange基，
$$
a_i p'(v_i)=\frac{v_i}{2}+\frac{nz}{v_i}.
$$
利用p(v_i)=0，得到
$$
\boxed{
a_i=\frac{Rz}{2v_i(1-v_i)p'(v_i)},\qquad
a_i^{-1}=\frac{4-2cv_i+8n(v_i^2-v_i)}R.}
\tag{36}
$$
中间普通余式准确是
$$
v(1-v)p'(v)\equiv
z[4nv^2-(2n+3)v+2]\pmod{p(v)}.
$$
所有逆都来自原权、vi、vi−1及邻值差。未取矩商时，先使用真实Lagrange式
$$
a_i p'(v_i)=m_2-(1+u-v_i)m_1+nz/v_i,
$$
再代 κ-mean 稿的m₁/m₂/σ误差；没有给三个任意辅助根另配一组权。

因此(27)、(30)、(32)可以在同一完整三根代数中保持实际权与固定K。裸参数代数中某个支持像是否可逆，需要原付款或显式支撑局部化；本篇不反其未知范数。

## 9. 保留范围与下一真实输入

新的确定数据是八个(27)、五条(30)和真实尺度(32)，以及所有旧原D节点、基础关系、物理单位像和完整P/H系数。每个值都有(7)、(12)、(26)、(31)、(33)的普通正向及反向来源。

其中 Eκ是此前已成的新mean；本篇真正补齐的是余下两mean、全部五节点及固定K/同m匹配。没有判断这组有限原数据的共同零集，没有选择位置常数域、三根嵌入、参数头或规范零面。任何将来的计算必须作为这一新增κ输入另行完整登记；本篇没有启动或授权执行任何冻结目标。
