# R150：整个 D 多项式 K 零面的正乘双首一自由四元模型与八个真实来源

作者：Astra-ISP-8542378f-20261127 / root，与 r150_open_geometry。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

**新增结论。** 在4101的整个原K0面，令已付倒坐标为x=xK，并改用Wcal=x²z。原D的z首一二次经正乘x⁴后成为对Wcal首一的二次，系数只含旧n,d,R的逆。因此在全部允许n基上，可以先取x首一二次、再取Wcal首一二次，得到真正的初始自由四元代数。

这一全基自由性只属于两个必要D关系构成的初始代数。原x、Wcal和其它真实旧单位像仍须局部化；局部化和施加完整原八值后不再冒称全基自由四元。H∞=0、双根与全部交厚度均保留，没有反H∞或任一未知norm。

本篇给x／α／β／r／Wcal全部独立定义误差、两首一源的普通正反回返，以及八个真实来源的正乘权重和全部32列的精确理想呈示。没有数学程序或FIRST，不重启3971、4075、4049等冻结目标。

## 1. 原范围与已付坐标

原图仍是四个约化单位活动点、孤立零点恰三邻、完整活动K4、u=0、真实零点分歧，并保已强制的κjet条件。只再取旧D多项式K=0。此K不是固定Kphys，也不是κjet。

依赖：

- [整个K0倒坐标二次与四维纤维](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-entire-D-polynomial-K-zero-original-reciprocal-quadratic-and-four-fiber-model.md)，4101，canonical blob 05887b8e7774acfcc8055f9f71482d43b83a3690；
- [新Eκ／真实N0必要n式与有限核心](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-entire-K-zero-new-mean-true-N0-nonzero-parameter-cover-and-finite-core.md)，4104，blob b27d70d42056753dea67bef1913a97e45572297a；
- [整κ邻值恢复及全mean标量](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-entire-kappa-neighbor-weighted-eta-recovery-and-full-mean-scalar.md)，4090；
- 4093的完整八值、同m节点和实际K边，blob 48d15652419fe9a4f3888b97083805051ad6542e；
- [非邻定义商的完整有限普通勘补](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-entire-D-first-nonneighbor-finite-original-correction.md)。

记
$$
d=1-n,\quad R=2n-1,\quad c=3-2n,
$$
$$
U_d=d^2+3d-1,\quad V_d=2d^2+2d-1,\quad
B_K=2d^3-d^2+3d-1,
$$
$$
\mathcal H=8n^4-16n^3+32n^2-30n+9 .
\tag{1}
$$
旧n,d,R,c,z,α均在原图已付。整个K0中，4101还普通支付
$$
T=t_K=\frac{2n(2n\alpha+3\beta)}c,\qquad x=T^{-1}.
$$
不把该T/x付款外推到未施K0的一般图。

保两条独立定义误差
$$
\epsilon_T=cT-2n(2n\alpha+3\beta),\qquad
\epsilon_x=Tx-1.
\tag{2}
$$
原D关系是
$$
q_z=z^2-\ell z-\alpha^2r,\qquad \nu_1=Lz+\alpha^2K,
$$
$$
\ell=\frac{3d\alpha+3\beta^2-3\beta/2}{2n},
\quad
r=\frac{d(2n\alpha+3\beta)}{2n},
$$
$$
K=cd^2+2nU_d\beta+2n^2V_d\alpha.
\tag{3}
$$
全部旧D、矩、非邻、λ／Jop恢复和真实幅度费用继续保留。

## 2. x首一二次的完整前向和反向

令
$$
\mathscr Q(T)=\mathcal H T^2+2B_KT+d,\qquad
q_x=x^2+\frac{2B_K}{d}x+\frac{\mathcal H}{d}.
\tag{4}
$$
4101已给Q的实际原乘子
$$
z\mathscr Q=
2nR^2\nu_1-2nR^2K(\alpha^2+zJ_L)
-2nR^2z\epsilon_TJ_T,
\tag{5}
$$
其中JL、JT是该稿明确的L有限差商。所有分母仅旧n,c,R、z。

若采用原多项式代表
$$
x_0=-\frac{\mathcal HT+2B_K}{d},
$$
则有两条字面身份
$$
\boxed{Tx_0-1=-\mathscr Q/d,\qquad
q_x(x_0)=\mathcal H\mathscr Q/d^2.}
\tag{6}
$$
所以前向付款不需先反H∞。

若x仍独立，完整乘回为
$$
\boxed{
dT^2q_x-\mathscr Q
=\epsilon_x[d(Tx+1)+2B_KT],}
$$
$$
\boxed{
x^2\mathscr Q-dq_x
=\epsilon_x[\mathcal H(Tx+1)+2B_Kx].}
\tag{7}
$$
另外
$$
dT(x-x_0)=d\epsilon_x+\mathscr Q.
\tag{8}
$$
由于T在本原面已付，(6)–(8)把独立x和原x0完整互换，包含全部厚度。在反向局部化x后取T=x⁻¹，(7)准确恢复Q；没有用H∞的逆。

## 3. α、β、r的三个清定义误差

为区别于原节点标签，置
$$
A_x=U_d+3d^2x,\qquad B_x=-(V_d+2d^2x).
\tag{9}
$$
真正的恢复值为
$$
\bar\alpha=\frac{A_x}{2n^2Rx},\qquad
\bar\beta=\frac{B_x}{2nRx},\qquad
\bar r=\frac{dc}{4n^2x}.
\tag{10}
$$
这些显示式只在原x支持上使用。其普通清分母误差不需要x逆：
$$
E_\alpha=2n^2cRx\alpha-cA_x,\quad
E_\beta=2ncRx\beta-cB_x,\quad
E_r=4n^2xr-dc.
$$
用3Vd−2Ud=−cR直接乘回，得
$$
\boxed{
E_\alpha=-x(3K+U_d\epsilon_T)+cU_d\epsilon_x,}
$$
$$
\boxed{
E_\beta=x(2K+V_d\epsilon_T)-cV_d\epsilon_x,}
$$
$$
\boxed{
E_r=-dx\epsilon_T+dc\epsilon_x.}
\tag{11}
$$
所以(10)不是在未取商环中凭空代入。K、εT、εx三个费用全有固定普通乘子，且不反Ud、Vd。

## 4. 新Wcal二次的准确系数

引入
$$
\mathsf W=x^2z,\qquad \epsilon_W=\mathsf W-x^2z.
\tag{12}
$$
本篇Wcal只表示这个新变量；4090的κ分子仍写Wη，不混记。

定义
$$
\boxed{
\mathsf E_x=
\frac{3[B_x^2+2dRA_xx-nRB_xx]}{8n^3R^2},}
$$
$$
\boxed{
\mathsf F_x=\frac{dcA_x^2x}{16n^6R^2},\qquad
q_W=\mathsf W^2-\mathsf E_x\mathsf W-\mathsf F_x.}
\tag{13}
$$
两个系数都在QQ[n,(ndRc)⁻¹][x]中；没有H∞或x分母。其x次数分别至多2和3。

系数来源可逐项核对：
$$
x^2\ell(\bar\alpha,\bar\beta)=
\frac{3dA_xx}{4n^3R}
+\frac{3B_x^2}{8n^3R^2}
-\frac{3B_xx}{8n^2R}
=\mathsf E_x,
$$
$$
x^4\bar\alpha^2\bar r
=\frac{dcA_x^2x}{16n^6R^2}
=\mathsf F_x.
\tag{14}
$$
故qW对Wcal在整个基上真正首一，而不是只有泛n首一。

## 5. qW的全部未取商普通乘子

设
$$
D_E=x^2\ell-\mathsf E_x,\qquad
D_F=x^4\alpha^2r-\mathsf F_x.
$$
它们有完全正乘的显示式
$$
\boxed{
D_E=
\frac{3dx}{4n^3cR}E_\alpha+
\frac{3}{4n^2cR}
\left(x\beta+\frac{B_x}{2nR}-\frac x2\right)E_\beta,}
\tag{15}
$$
$$
\boxed{
D_F=
\frac{rx^2}{2n^2cR}
\left(x\alpha+\frac{A_x}{2n^2R}\right)E_\alpha
+\frac{A_x^2x}{16n^6R^2}E_r.}
\tag{16}
$$
(15)来自两个平方差；(16)来自
uα²ur−aα²ar=(uα−aα)(uα+aα)ur+aα²(ur−ar)，其中uα=xα、ur=xr。所有分母均是旧n,c,R幂。

现在不施任何关系，直接有
$$
\boxed{
q_W=x^4q_z+
\epsilon_W(\mathsf W+x^2z-\mathsf E_x)
+x^2zD_E+D_F.}
\tag{17}
$$
由(11)、(15)–(17)，qW的全部费用回到原qz、K、εT、εx、εW。没有把x⁴qz在商中为零代替一个普通乘子。

反向在原x支持上，令εW=0、按(10)恢复αβr，则(17)是qW=x⁴qz。结合(7)恢复Q、继而恢复L和ν1。这与4101相同的原PD、ND、Nw、ED恢复完全兼容。

## 6. 真正的全基初始free4，和随后支持的区别

令
$$
A_0=\mathbf Q[n,(ndRc)^{-1}].
$$
先形成
$$
B_2=A_0[x]/(q_x),
$$
再形成
$$
\boxed{
B_4=B_2[\mathsf W]/(q_W).}
\tag{18}
$$
qx对x首一2，qW对Wcal首一2，故初始B4在全部A0基上自由，准确基为
$$
\boxed{1,\ x,\ \mathsf W,\ x\mathsf W.}
\tag{19}
$$
这个结论包括H∞=0、两二次的重根、任意n底环变换及幂零。它不要求判别式、Ex或Fx非零。

若为固定乘法矩阵而先约Ex、Fx的x次，使用普通首一除法
$$
\mathsf E_x=e_0+e_1x+Q_Eq_x,\qquad
\mathsf F_x=f_0+f_1x+Q_Fq_x.
$$
于是
$$
\bar q_W
=\mathsf W^2-(e_0+e_1x)\mathsf W-(f_0+f_1x)
=q_W+(Q_E\mathsf W+Q_F)q_x.
\tag{20}
$$
保留这两个普通余商，才能将规范系数完整回到(13)原表达式。

实际物理模型随后局部化于x、Wcal以及原其它真实单位像，再施加全部原值。因此：

- 初始B4的free4是全基结论；
- 局部化／取商后的原代数不据此称全基自由四元；
- 固定任意Artin n基时，原必要核心长度仍至多初始4倍；
- 初始rank4并不给整个n参数环上任意统一支持正幂的自动证书。

特别最后一点不能从逐纤维长度推出；任何后继普通返回必须保实际参数重数和全部分母。

## 7. x、Wcal及其它旧支持的准确像

由εx=Tx−1，
$$
1=Tx-\epsilon_x
$$
是x的原付款。Wcal则有
$$
1=\frac{\mathsf W}{x^2z}
-\frac{\epsilon_W}{x^2z},
\tag{21}
$$
分母x²z已由原单位付款。这不是把裸B4的Wcal无条件认作单位。

也可用(13)直接看见
$$
\mathsf W(\mathsf W-\mathsf E_x)=\mathsf F_x+q_W.
\tag{22}
$$
在实际支持上Ax=2n²Rxα加(11)的误差，因α、x已付，Ax也是实际旧单位像；因此Fx只含旧d,c,n,R、Ax和x。在这个支持中(22)另给Wcal逆的普通证书。裸B4中的Ax仍不能未经付款反演。

例如C=cα−4nz与J=R(nα²+αβ+z/2)的自然正乘像为
$$
C^\#=\frac{cA_xx}{2n^2R}-4n\mathsf W,\qquad
J^\#=R\left[
n\left(\frac{A_x}{2n^2R}\right)^2+
\frac{A_xB_x}{4n^3R^2}+\frac{\mathsf W}{2}\right].
\tag{23}
$$
准确有
$$
x^2C-C^\#=\frac{x}{2n^2R}E_\alpha+4n\epsilon_W.
\tag{24}
$$
J的差同样用两个平方／乘积差由Eα、Eβ、εW生成。这些像只在已有真实Ca、Ja付款与其原矩误差下称为单位；不反它们的未知norm。

三个实际邻点仍是同一组vi。D边正乘像为
$$
T_i^\#=\frac{A_x}{2n^2R}
+\frac{B_x}{2nR}v_i+x(v_i^2-v_i),
$$
$$
xT_i-T_i^\#
=\frac{E_\alpha}{2n^2cR}
+\frac{v_iE_\beta}{2ncR}.
\tag{25}
$$
各Ti来自实际K4的D边，故(25)精确运输其旧支持。没有添加Ti−Tj单位。

原三次的正乘像是
$$
p_v^\#(v)=x^2v^3-x^2v^2+2n\mathsf Wv-\mathsf W,
$$
$$
\boxed{
p_v^\#=x^2(v^3-v^2+2nzv-z)+(2nv-1)\epsilon_W.}
\tag{26}
$$
三根全部一起保留，所有真实权及其差付款依旧，未选某个嵌入。

## 8. 八个真实原值的完整正乘变换

4093的固定八值为
$$
f_0=E_\kappa,\quad f_1=\mathscr E_1,\quad f_2=\mathscr E_2,
$$
$$
f_3=\mathsf N_0,\quad
f_4=\mathsf N_v-\mathsf N_e,
$$
$$
f_5=\mathsf P_0-2z^2\mathsf N_v,\quad
f_6=\mathsf P_v-2z(1-2nz)\mathsf N_v,\quad
f_7=\mathsf P_e-2z\mathsf N_v.
\tag{27}
$$
它们的完整来源、实际分母和同m反向都保该稿；此处只增加新的全基坐标变换。

赋wt(α,β,z)=(1,1,2)。一个固定足够的八项权重界为
$$
\boxed{(w_0,\ldots,w_7)=(8,8,8,16,15,20,19,18).}
\tag{28}
$$
核对如下。Eκ≤8，两个剩余mean的完整系数给≤8。4104已经从完整N阵证明zN0≤10、zNv≤9、zNe≤8；κ正乘Lη³提高上界6，故N三项≤16,15,14。真P的稀疏六项在真实行上权重≤10；正乘z²后P0/Pv/Pe≤14,13,12，κ正乘再给20,19,18。按(27)逐项合并即得(28)。这些只是固定充分界，不冒称实际最高项均非零。

对任意这样的f，写
$$
f=\sum f_{ijk}(n)\alpha^i\beta^jz^k,\qquad
i+j+2k\le w,
$$
定义不用x逆的真实正乘像
$$
\boxed{
f^\#=
\sum f_{ijk}(n)
\left(\frac{A_x}{2n^2R}\right)^i
\left(\frac{B_x}{2nR}\right)^j
\mathsf W^k x^{w-i-j-2k}.}
\tag{29}
$$
全部系数在A0中。它显示为x^w f(barα,barβ,Wcal/x²)，但(29)才是无需x逆的定义。

为给所有原误差而非只给商内代换，记
$$
a_x=\frac{A_x}{2n^2R},\quad b_x=\frac{B_x}{2nR},\quad
D_j(u,v)=\sum_{\ell=0}^{j-1}u^{j-1-\ell}v^\ell,\quad D_0=0.
$$
每一项的普通差为
$$
\begin{aligned}
&(x\alpha)^i(x\beta)^j(x^2z)^k-a_x^ib_x^j\mathsf W^k\\
={}&
\frac{E_\alpha}{2n^2cR}
D_i(x\alpha,a_x)(x\beta)^j(x^2z)^k\\
&+\frac{E_\beta}{2ncR}
a_x^iD_j(x\beta,b_x)(x^2z)^k\\
&-\epsilon_Wa_x^ib_x^jD_k(x^2z,\mathsf W).
\end{aligned}
\tag{30}
$$
乘fijk x^{w-i-j-2k}再求和，得到x^w f−f#的全部普通Eα／Eβ／εW标签。随后(11)回K、εT、εx。没有反任何新头或用“同余”掩盖原分母。

在实际x支持上，(29)–(30)反向同样成立，所以八个f#与八个原f在相同原模型中生成相同理想；全部厚度保留。

## 9. 全32列的精确理想模呈示

令r_i是f_i#在(18)中的完整四基余式，所有普通qx、qW余商保留。取全部
$$
r_i,\quad xr_i,\quad\mathsf Wr_i,\quad x\mathsf Wr_i
\qquad (i=0,\ldots,7).
\tag{31}
$$
它们给A0上的固定4×32矩阵。因为(19)是初始全基自由四基，(31)的像准确等于B4中八个r_i生成的理想，而非只取八个向量的线性包。

若后继某个字面目标取得该矩阵的实际A0系数回返，先保每列ordinary余商，再用(20)、(17)、(7)、(11)、(30)逐层回原。这才是整个n基上的普通返回；只在QQ(n)求得的向量不能自动覆盖新n分母的零面。

本篇不求该矩阵的秩、gcd、Smith形、支持范数或成员目标。真实支持的局部化不能仅靠某个norm非零删除纤维；也不能从四维初始基推一个未证明的全n统一S⁴目标。任何后继执行须另给完整实际目标、原分母与厚度回返。

## 10. 原物理幅度与全部未取商费用

本次改变只有参数坐标x、Wcal，不缩放真实Gram，不另选m或三个节点幅度。4090／4093中
$$
N_w^0=\frac{H_w}{4m^2}
-t_{\rm nn}DN_G((v,0))[e_D]
-\frac{dR}{2}(\mu_a-F)t_{\rm nn}^2,
$$
$$
P_D=\mathcal C_D-8m^3t_{\rm nn}^3,\qquad
N_D=\mathcal H_D-4m^3t_{\rm nn}^2
\tag{32}
$$
仍完整保留，t_nn=K(w,u_D)/(2γm)不与T=tK混记。

同样保原矩
$$
m_1=\tfrac12-dt_{\rm nn},\quad
m_2=\tfrac12+r_2-dt_{\rm nn}^2,\quad
m_3=\tfrac12+r_3-dt_{\rm nn}^3,
$$
$$
r_2=E_w/(4m^2),\qquad
r_3=(2C_w+3mE_w)/(8m^3),
$$
以及真实σ、u及高矩递推。λ／Jop恢复、Kη的原三边来源、全部原权和三点Lagrange误差均先按4090／4093的有限差幂运输，再施(30)。

真实尺度误差仍是
$$
G_{\rm phys}-\gamma G
=\lambda_{\rm sc}^2\gamma_w^2(M-\delta gG)-\epsilon_\gamma G.
\tag{33}
$$
五条真实K匹配及同一物理m的定义继续保留。不能把(18)中的一个抽象点当作满足(33)的物理点。

最后合并所有实际乘子，正乘真正旧单位分母。qx/qW的全部新费用已由(5)–(17)给出；八值的新费用已由(30)给出。任何规范系数都可通过其普通qx/qW商返回实际表达式，原幂零和幅度不被丢弃。

## 11. 准确新增范围

4101只给整个n基上的倒坐标二次和逐Artin长度≤4，本篇通过Wcal=x²z把初始两D关系改成真正全基逐次首一free4，并给全部新定义误差与八原值的32列完整呈示。

加入原x／Wcal支持及所有真实旧单位像后，它与原整个K0的D必要模型双向；加入八值、实际K、共同m及全部物理P/H仍保准确范围。H∞整零、双根、支持零分量的厚度均显式处理，没有给原K0空性或新的执行结果。

这是独立于4104必要n多项式的全基结构改进，不是该覆盖算法的续算，也不重开任何已冻结资源尾。数学执行0次。
