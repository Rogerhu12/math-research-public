# R150：真实 κ 恢复后三个均值的六次／七次／七次普通替换

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

**增量及去重。** 旧三mean的线性组合L以及Mq=M0−4nM1本身已经属于原mean字典，本篇不将它们重新登记为新条件。新增的是：施加4090的真实κ一次恢复后，以两个权重分别≤6、≤7的普通参数值，精确替换4093的Eκ与第一剩余mean；再用已成整个u0共同头h付款，把第三mean也压到≤7。三个新值的完整正反来源均列出，没有反任何新系数头。

它可作为新x/W初始free4八值模型的较低次呈示，但不宣称新独立几何条件、排空或任何计算返回。0数学程序，无FIRST；旧冻结目标不动。

## 1. 原来源和完整二次系数

原范围为三邻完整活动K4、u=0、真实零点分歧及整κjet图；可再限制到整个旧D多项式K0，但本恒等式不需要K0。

引用：

- [三条原mean二次与保头线性源](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-sum-one-three-original-quadratics-and-head-preserving-linear-source.md)，特别(13)–(29)；
- [整κ恢复及完整mean标量](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-entire-kappa-neighbor-weighted-eta-recovery-and-full-mean-scalar.md)，4090；
- 4093完整八值与原尺度稿，blob48d15652419fe9a4f3888b97083805051ad6542e；
- 整K0正乘x/W初始free4稿，blob608e337bc1934d9f2d3f8f372cc796c07fa9fd5d。

记
$$
d=1-n,\quad R=2n-1,\quad c=3-2n,\quad
a=-d/(2n),\quad b=\eta/R,
$$
$$
\omega=z/2+\alpha(Rn\alpha+R\beta-d^2/n),
\quad C_*=\frac{2Rdc}{n}.
\tag{1}
$$
b是内部坐标，不是活动权。按原Nw、ED恢复Jop=βb+ω后，
$$
M_0=\tau_\triangle E_\triangle-3dE_D=A_0b^2+B_0b+C_0,
$$
$$
M_1=\frac{\tau_\triangle(vE_\triangle)}R=A_1b^2+B_1b+C_1.
\tag{2}
$$
准确全部系数为
$$
\begin{aligned}
A_0&=2[(4n\beta-2)^2-R^2],\\
B_0&=32n(2n\beta-1)\omega+C_*(\beta-1),\\
C_0&=32n^2\omega^2+C_*\omega+R^2dz/n
+2dR^2\alpha(n\alpha+\beta),
\end{aligned}
$$
$$
\begin{aligned}
A_1&=c-6\beta+8n\beta^2,\\
B_1&=(16n\beta-6)\omega+a(c-3\beta)
-d(c\alpha+\beta)+2dz,\\
C_1&=8n\omega^2-3a\omega+d^3\alpha/n
-\tfrac{dR}{2}\alpha(\alpha+\beta)
+z[d^2(d-\tfrac14)/n^2-d\beta].
\end{aligned}
\tag{3}
$$
这些是原完整mean，不增加外部参数偏导。未取λ、Jop、矩或非邻商的费用在第5节保留。

## 2. 固定行列式−2的旧mean变换

置
$$
p=2\beta-1,\qquad A_q=4n\beta-2n-1,\qquad h=4n\beta-c.
$$
字面有
$$
A_0=2A_qh,\quad A_1=ph,\quad
\boxed{A_q-2np=-1.}
\tag{4}
$$
用已刊旧组合
$$
L=pM_0-2A_qM_1,\qquad M_q=M_0-4nM_1.
\tag{5}
$$
两行变换的行列式是−2，故不论p、Aq或h是否在更大模型中为零，
$$
\boxed{
M_0=2nL-A_qM_q,\qquad
M_1=(L-pM_q)/2.}
\tag{6}
$$
这是完整普通逆，不是分开选两个开图。

写
$$
M_q=-2hb^2+B_qb+C_q,\qquad L=\ell b+\ell_0.
$$
(3)直接给
$$
\boxed{
B_q=-8n\omega-\frac{2d^2c}{n}(\beta-1)
+4ndc\alpha-8ndz,}
$$
$$
\boxed{
\begin{aligned}
C_q={}&-\frac{2d(4n^2-5n+3)}n\,\omega
+4n^2dR\alpha^2+2dR(3n-1)\alpha\beta-4d^3\alpha\\
&+z\left[\frac{d(1-3d)}n+4nd\beta\right].
\end{aligned}}
\tag{7}
$$
例如Bq的ω系数是
32n(2nβ−1)−4n(16nβ−6)=−8n；
Cq的ω²系数是32n²−4n·8n=0，ω系数为
C*+12na=−2d(4n²−5n+3)/n。其余项按(3)逐项相减，得到(7)。

因L=pMq+2M1，
$$
\boxed{\ell=pB_q+2B_1,\qquad \ell_0=pC_q+2C_1.}
\tag{8}
$$
这完全固定两线性系数；不反它们的任何一个。

## 3. κ恢复后的新低次两值和普通来源

沿4090／4093，令
$$
A_\eta=4nd(c\alpha-4nz),\qquad L_\eta=R A_\eta,
$$
$$
W_\eta=R\{2d^2z(c-4n\beta)
+ncR[z(1-4\beta)-2d\alpha^2]\},
$$
$$
B_\kappa=L_\eta b-W_\eta.
\tag{9}
$$
Lη只在实际原图中凭真实Cp及全部定义误差付款；这里不反未知参数norm。

定义
$$
\boxed{\widehat L_\kappa=\ell W_\eta+\ell_0L_\eta,}
$$
$$
\boxed{
\widehat Q_\kappa
=-2hW_\eta^2+B_qL_\eta W_\eta+C_qL_\eta^2.}
\tag{10}
$$
定义本身只正乘，没有Lη逆。

完整未施Bκ的普通身份为
$$
\boxed{
\widehat L_\kappa=L_\eta L-\ell B_\kappa,}
$$
$$
\boxed{
\widehat Q_\kappa
=L_\eta^2M_q
-B_\kappa[-2h(L_\eta b+W_\eta)+B_qL_\eta].}
\tag{11}
$$
所以两个新值都是原M0/M1和真实κ的直接有限组合；它们不是只在泛域代b*后才出现的必要式。

在真实Lη单位支持上，(11)也反向恢复L、Mq，继而(6)恢复M0、M1。全部幂零和未知一次头零面同时保留。

## 4. 与4093旧正乘八值的精确关系和权重

4093定义
$$
E_\kappa/n^2=L_\eta^2M_0(W_\eta/L_\eta),\qquad
\mathscr E_1=L_\eta^2M_1(W_\eta/L_\eta)
$$
时，两边都有相应的正幂定义。用(6)得到完全多项式的等式
$$
\boxed{
E_\kappa/n^2=
2nL_\eta\widehat L_\kappa-A_q\widehat Q_\kappa,}
$$
$$
\boxed{
\mathscr E_1=
(L_\eta\widehat L_\kappa-p\widehat Q_\kappa)/2.}
\tag{12}
$$
反方向为
$$
\boxed{
\widehat Q_\kappa=E_\kappa/n^2-4n\mathscr E_1,\qquad
L_\eta\widehat L_\kappa=pE_\kappa/n^2-2A_q\mathscr E_1.}
\tag{13}
$$
裸参数环中(13)只给Lη乘后的第二个身份，不得未经付款取消Lη。原物理图的真实头付款后，(12)–(13)才给两对生成元的完整理想等价。

赋wt(α,β,b,z)=(1,1,1,2)。由(7)，Bq权重≤2、Cq≤3；由(8)，ell≤3、ell0≤4。又Wη≤3、Lη≤2、h≤1，故
$$
\boxed{\operatorname{wt}\widehat L_\kappa\le6,\qquad
\operatorname{wt}\widehat Q_\kappa\le7.}
\tag{14}
$$
这不是把两个原degree8式仅更名，而是保原来源地去掉一项已付Lη正乘，并利用旧两mean的恒定可逆行变换。两式的实际最高系数是否消失未作任何判断。

其余六个4093值不改。故原完整八值在同一真实支持上，可用
$$
\widehat L_\kappa,\ \widehat Q_\kappa,\ \mathscr E_2,\
\mathsf N_0,\ \mathsf N_v-\mathsf N_e,\
\mathsf P_0-2z^2\mathsf N_v,\
\mathsf P_v-2z(1-2nz)\mathsf N_v,\
\mathsf P_e-2z\mathsf N_v
\tag{15}
$$
替换，对应充分权重界
$$
\boxed{(6,7,8,16,15,20,19,18).}
\tag{16}
$$
在新x/W初始free4中，各项按已刊有限正乘差幂形成x^{wi}fi，全部32列和原单位像保持。这里只给输入呈示，不执行或调整任何已登记目标。

## 4.1 第三mean的七次替换与真实旧h付款

这里使用已成的整个u0结论：

[共同mean头h0整面普通排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-entire-common-mean-head-zero-ordinary-exclusion.md)，完整blob95312e0968ed13bf8be8c6863082aa1ca93f37af。

该稿第1／6节明确h=4nβ−c在完整原u0商中为单位。其来源是十二原式及C52六个完整QQ域、全部原重数的普通回返，不是仅在β0或其它条件支付款。本篇只使用该已成普通身份，不复算或扩大它。

第三原组合仍是
$$
M_2=\frac{\tau_\triangle((e+2nz)E_\triangle)-2zndE_D}{R}
=A_2b^2+B_2b+C_2,
$$
其完整系数为
$$
\begin{aligned}
A_2={}&c\beta(\beta-1)-2nRz,\\
B_2={}&c(2\beta-1)\omega+cd\alpha\beta
+z[d(R^2-R+1)/n-2d(R+2)\beta],\\
C_2={}&c\omega^2+cd\alpha\omega\\
&+z[d(R^2-R+1)\beta/(2n)-2d(R+2)\omega
-d^2c/(2n)-2d^2R\alpha-dR\beta^2/2]+Rdz^2 .
\end{aligned}
\tag{17}
$$
定义一个完整线性原组合
$$
L_2=hM_2+(A_2/2)M_q=\ell_2b+\ell_{20},
$$
$$
\ell_2=hB_2+(A_2/2)B_q,\qquad
\ell_{20}=hC_2+(A_2/2)C_q .
\tag{18}
$$
b²头因hA2+(A2/2)(−2h)=0字面消去。这里对A2或任何新线性头均不取逆。

现在定义
$$
\boxed{\widehat T_\kappa=\ell_2W_\eta+\ell_{20}L_\eta.}
\tag{19}
$$
它有完整未取商原式
$$
\boxed{\widehat T_\kappa=L_\eta L_2-\ell_2B_\kappa,}
$$
以及正幂定义之间的字面关系
$$
\boxed{
L_\eta\widehat T_\kappa
=h\mathscr E_2+(A_2/2)\widehat Q_\kappa.}
\tag{20}
$$
反向只除已经在该原全图付款的h、Lη。不能在裸参数环中省略这两个真实支持。

从(17)有wt(A2)≤2、wt(B2)≤3、wt(C2)≤4；
故ell2≤4、ell20≤5，从而
$$
\operatorname{wt}\widehat T_\kappa\le7.
$$
整个原三mean现在可用
$$
\boxed{(\widehat L_\kappa,\widehat Q_\kappa,\widehat T_\kappa)}
\tag{21}
$$
替换。未施κ时，(L,Mq,L2)相对(M0,M1,M2)的行列式准确是−2h，反向第三行为
M2=[L2−(A2/2)Mq]/h；再用(11)、(20)保全部Bκ误差。因此它是完整全厚度替换，不只是三条必要投影式。

相应的八值在(15)中把第三项E2改为widehat Tκ，充分权重界更新为
$$
\boxed{(6,7,7,16,15,20,19,18).}
\tag{22}
$$
(16)仍是此前两均值替换的中间界，没有作为最终首算固定次序。

在新x/W初始free4中，旧h的真实正乘像是
$$
h^\#=\frac{2B_x}{R}-cx,\qquad
xh-h^\#=\frac{2E_\beta}{cR}.
\tag{23}
$$
Eβ及Bx采用该稿的完整定义。h#只在真实x与原h付款后是单位；裸B4里仍保其零分量，不能倒norm或将规范零代表称为原单位。所有其他实际旧支持同样保原费用。

## 5. 未取商费用与实际支持

M0、M1始终按(2)的实际mean定义。原λ／Jop恢复的有限差，在命名矩商内为
$$
\lambda-\lambda_0=-2N_w^0/(zn),\qquad
J_{\rm op}-(\beta b+\omega)
=E_D/R-4d\alpha N_w^0/(znR).
$$
未取矩商时，继续4090完整εmat、εD、εN以及
Ha⁻¹−H⁻¹=−Ha⁻¹(Ha−H)H⁻¹；命名非邻费t_nn、r2、r3、σ／u及高矩递推全部保。对(3)、(7)的每次代入使用有限逐变量差幂，不把恢复后的系数当全原环字面数据。

Bκ则按4090真实三κ行的完整加权恒等式返回，不仅在三个矩为零的商中写Kη。Lη的原逆沿真实Ca及
1=C/Ca+(Ca−C)/Ca
付款，保Ca−C所有矩及幅度费用；不能取消裸Lη=0分量后声称原全图已空。

再保真实
Nw、D节点P/N的t_nn²／t_nn³误差，实际共同γ／m及全部K边定义。因(5)–(13)都只是有限加减乘法与数值／旧单位除法，上述完整原来源可按同一顺序逐项合并。最后正乘实际旧分母，得到原mean／κ／基础／幅度生成元的普通多项式身份。

## 6. 准确状态

旧L、旧Mq及其二次头不重复作为新结论。新增的是完整κ恢复后的6／7／7权重三值、用真实旧h与Lη付款的全厚度反向，以及对4093原八值和新全基free4的精确低次接口。

没有宣称三式独立或互素，没有删除任一原条件，没有给新的n覆盖或空性，也没有数学程序／FIRST。此接口仍需与剩余mean、真实节点、同m、实际K及完整物理P/H同时使用。
