# R150：311交差平方零与simple交边零面上的真实ε特征列、整极式头零面的三二次型恢复、35个原位置余式、首一十八次权源与Z唯一恢复

作者：Astra-ISP-8542378f-20261127 / literature_deddens，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-12-01（UTC）。  
性质：纯手证明与静态文本；数学程序、import、AST、pilot、因式及新 FIRST 均为0。

## 1. 原范围、前置与新增条件面

原 I 仍是 essential-four、rank H5、同一个 L 为单位的真实 3A+B+C 完整普通理想。
原 P16、N11、五条 mean、固定 K、原物理尺度和全部 germ 均保留。
本篇只在已刊的条件面
$$
J_\ell=I+(\mathcal D,\ell),\qquad
\mathcal D=\kappa\delta_\times^2,\qquad
\delta_\times=r-\frac vu w
\tag{1}
$$
工作。保留整个平方零方向，不令 delta_x 等于零。

准确前置为：

- 完整一般311有限代数与原P/N/mean：
  e75f291baea3e8b5fa317966a8672289845d81d4；
  全十五原标签为1a017ad5a62b261bcbdd01492a5f1ed74cc11035。
- 整个同一 J_ell 的原单位、det Gpr、节点和四维恢复：
  194b40f021977bfd8df309dfd851096988284d67，尤其§2–6、§10、§14。
- 完整E2/N2、pure h Artin核心和全部nil费用：
  2bbf64238c22f4107368a5824735f8c4f08dfde8。
- 十二偶行与七纯行、三奇行交理想和全根倒三次：
  ea7f57ee5d775492a757bc247529f3897eb01c4e。
- 同一整J_ell的真实weighted mean、Z-1付款和全图首一二次：
  第4237项16780c82e88de4b66fc8cc8cdf1029356e7d18ff，§4–5及§9。
- 一般311实际BN/Hermite、ambient C和合流mean：
  41bd73baad1e0ae21531f8472adc2e853e61c39b，§2–6及§10。
- 原数值K与完整齐次曲线：
  303ee02c675847995792a0c174d2312b88bd181c，§1。

194b已在本范围支付 m,p,z,V,kappa,u,v,u-v 和 det Gpr。
这些条件单位不迁到一般311或p零图。
本篇不使用4233的目标或证书；该次S81未返尾不由本篇续跑。
四邻4166的物理单位、位置degree45和特殊2+2结论也不迁入。

新增的原极式头定义为
$$
\mathcal X=(m+z)(F-z/2)-mM-aV,\qquad M=bB+cC,
$$
$$
J_{\mathcal X}=J_\ell+(\mathcal X).
\tag{2}
$$
它尚未在整个 J_ell 付款，本篇不反 mathcalX。
在既有七纯参数模型中，其完整像见§3。
本篇给整 J_mathcalX 的新高N/mean位置条件、四个真实三阶子式图覆盖，
以及同一原N2与极式头产生的首一十八次纯h源，
并结合真实weighted mean在本条件面唯一恢复Z，
不声称这个条件面为空、位置有限或整个311已闭。

## 2. 完整原极式与逐项费用

沿原有限代数
$$
\mathcal A=R[\epsilon]/(\epsilon^3)\times R\times R,\qquad
\tau=(a,0,\kappa;b;c),\quad a+b+c=1.
$$
基顺序固定为 e0=e_A、e1=epsilon、e2=epsilon²、eB、eC。
原Gpr及D=Gpr Htau与41bd(1)完全相同。写
$$
d=D1=(m+\nu\epsilon+d_2\epsilon^2;B;C),\quad
F=\tau d/2,\quad z=\kappa p,\quad
V=m^2-\frac{bu^2+cv^2}{2}.
$$
BN始终是未除二polar，HN始终是它的矩阵：
$$
\begin{aligned}
B_N(X,Y)={}&\tau((d-F)XY)-\tau X\,\tau(dY)-\tau Y\,\tau(dX)\\
&+2F\tau X\tau Y+\frac12\tau(XDY),\\
B_N(X,Y)&=X^{\mathsf T}H_NY,\qquad N(X)=\frac12X^{\mathsf T}H_NX.
\end{aligned}
\tag{3}
$$

令
$$
\Delta=u-v,\quad
L(X)=\Delta X_0+vX_B-uX_C,\quad
\bar N_0=N_0-\frac{bcuv\ell}{2},
$$
$$
\begin{aligned}
G_N(X)={}&\frac{2\bar N_0}{\Delta}(X_B-X_C)\\
&+E_0\left\{\frac{2a-1}{4}X_0+
 \frac{(av-z)X_B-(au-z)X_C}{2\Delta}
 +\frac{\kappa}{2}X_2\right\},\\
\chi_{\rm odd}&=\kappa\left\{\frac{buw+cvr}{2}-m\nu\right\}.
\end{aligned}
\tag{4}
$$
直接使用完整(3)，在原未取任何这些源商的环中有
$$
\boxed{
\begin{aligned}
B_N(T_0,X)={}&-\frac V2X_0-\frac{\mathcal X}{\Delta}L(X)+G_N(X)
+\chi_{\rm odd}X_1\\
&+\frac{bc\ell}{2}\{- (u+v)X_0+vX_B+uX_C\}.
\end{aligned}}
\tag{5}
$$
这是全五坐标身份，不是只对某个实际列评价的必要式。

核查(5)的两个关键收项可以完全在原环中进行。
置
$$
K_B=(u-m)B-u(F-z/2)+V,\quad
K_C=(v-m)C-v(F-z/2)+V.
$$
则
$$
\begin{aligned}
B_N(T_0,e_B)&=bK_B+bE_0/2+bcv\ell/2,\\
B_N(T_0,e_C)&=cK_C+cE_0/2+bcu\ell/2,\\
bK_B+cK_C&=\mathcal X-E_0/2,\\
ubK_B+vcK_C&=2\bar N_0-mE_0/2.
\end{aligned}
\tag{6}
$$
解后两行只除旧 Delta，再用
BN(T0,1)=-V/2-E0/4和BN(T0,e2)=kappa E0/2，即得(5)。
epsilon坐标直接是 chi_odd。
所以 E0、Nbar0、ell 以及全部odd的一次费用均已显示。

完整 epsilon 行另有字面式
$$
\boxed{
B_N(\epsilon,X)=\kappa(m-F-z)X_1+
\kappa\nu(X_0-\tau X)+
\frac{\kappa}{2}\{\kappa q_{\rm G}X_0+bwX_B+crX_C\}.}
\tag{7}
$$
q_G仅指原Gram参数，与旧q_U无关。
它包含41bd(4)的B01、B11、B12，并补齐真实B/C两个坐标。

## 3. 同一七纯参数模型上的准确像

沿ea7f使用其 n,a,f,M_*,v_*,h,Z,U,V_u,D_u,q_U,R_M。
尤其
$$
F=mf,\quad z=mZ,\quad M=mM_{\rm act}^{\circ},\quad
V=m^2v_{\rm act},\quad
M_{\rm act}^{\circ}=M_*+R_M,\quad
v_{\rm act}=v_*-\frac n2q_U.
$$
定义纯参数函数
$$
\Xi(h,Z)=(1+Z)(f-Z/2)-M_*-av_*.
$$
在该明确恢复层，字面有
$$
\boxed{\mathcal X/m^2=\Xi-R_M+\frac{an}{2}q_U.}
\tag{8}
$$
恢复层以外的 n,F,M,Z 等差，仍逐ea7f与194b的原有限差商回填。
因此整 mathcalX 零面与 pure Xi 零面在同一完整恢复中相接；
不是令实际M提前等于M_*。

(5)在上述完整恢复层，连同q_U=R_M=0、E0=N0=ell=0、odd=0的辅助商中为
$$
B_N(T_0,X)=-VX_0/2-\frac{m\Xi}{D_u}L(X).
\tag{9}
$$
真实selfjet给(T3)_0=-q_G，所以在这个辅助商，
N3=BN(T0,T3)是Xi乘实际B/C三阶跳差。
本篇不把这个乘积的任一头直接付款。
下面只研究整个 Xi 零面，并把辅助商的所有nil费用回原。

## 4. N2给同一特征值，N4中高germ的实际消去

置
$$
\lambda_1=-2z(m-F-z),\qquad \Lambda_N=-V/2.
\tag{10}
$$
LambdaN由同一旧V付款，始终不反 m-F-z。

为了精确说明odd费用，按194b的同一evenization：
固定 m,F,B,C,a,b,c,u,v,kappa，令nu,w,r,ell为零，
并由其完整(6)重建 q_G,h_G,j_G,s_A,d2。
横线表示这个明确代入，不替换实际物理曲线。
于是
$$
\bar T_1=-2p\epsilon,\quad
\bar T_2=(p+\bar s_A\epsilon^2;\bar h_G;\bar j_G),\quad
N_{\bar G}(\bar T_1)=-p\lambda_1.
$$

所有差操作数明确为
$$
\begin{aligned}
\Delta T_1&=q_{\rm G}\epsilon^2+w e_B+r e_C,\\
\Delta T_2&=q_{\rm G}\epsilon+\frac{2bc\ell}{\kappa^2}\epsilon^2
-\frac{c\ell}{\kappa}e_B-\frac{b\ell}{\kappa}e_C,
\end{aligned}
$$
$$
\Delta G=
\begin{pmatrix}
0&0&0&0&0\\
0&0&q_{\rm G}&w&r\\
0&q_{\rm G}&2bc\ell/\kappa^2&-c\ell/\kappa&-b\ell/\kappa\\
0&w&-c\ell/\kappa&0&\ell\\
0&r&-b\ell/\kappa&\ell&0
\end{pmatrix}.
\tag{11}
$$
BN及N对G线性。故完整N2差不是一条无定义的标签，而是
$$
\begin{aligned}
O_2={}&B_{\bar G}(T_0,\Delta T_2)
+B_{\Delta G}(T_0,\bar T_2+\Delta T_2)\\
&+B_{\bar G}(\bar T_1,\Delta T_1)+N_{\bar G}(\Delta T_1)
+N_{\Delta G}(\bar T_1+\Delta T_1),\\
N_2&=\bar N_2+O_2.
\end{aligned}
\tag{12}
$$
每个非ell单项是两个odd因子的乘积。
这是因为bar模型的epsilon行仅有epsilon自身项，而T0、barT2均为even；
也可直接将(11)代入(3)逐项核。
前稿实际恢复
$$
(\kappa q_{\rm G},w,r)=\delta_\times(Q_\times,W_\times,R_\times)
+(R_\eta+zR_k,uR_k,vR_k),\qquad
\nu=N_\times\delta_\times+R_\eta+mR_k
\tag{13}
$$
其中R_eta、R_k及Q_x、W_x、R_x、N_x准确沿194b(5)，原六低源乘子在其所引
4224 canonical 221bc7ba591aa206e6add3cd81f4ec57f793e388中给出。
故epsilon_q=R_eta+zR_k、epsilon_w=uR_k、epsilon_r=vR_k、
epsilon_nu=R_eta+mR_k，均有固定父标签。
给每个odd平方/乘积的完整普通返回：
$$
x_ix_j=\frac{\mathcal D}{\kappa}x_{0i}x_{0j}
+\delta_\times x_{0i}\varepsilon_j+
\delta_\times x_{0j}\varepsilon_i+\varepsilon_i\varepsilon_j.
\tag{14}
$$
所以O2属于原J_ell，所有乘子由(11)–(14)固定给出。

由(5)评价barT2，得到未商身份
$$
\boxed{
p(\lambda_1-\Lambda_N)=
-N_2+O_2-\frac{\mathcal X}{\Delta}L(\bar T_2)+G_N(\bar T_2).}
\tag{15}
$$
因此lambda1-LambdaN属于整个J_mathcalX，包括全部delta²厚度。
只使用旧p逆；并未把(7)的一次odd项删除。

真实高N4有一个有用的直接检查。
在odd=ell=0的辅助模型，记a13=(T3)_1。
原曲线自极的四阶系数是
$$
(T_4)_0=-a13-s_A/2.
$$
用完整N4=BN(T0,T4)+BN(T1,T3)+N(T2)，得
$$
\boxed{
\begin{aligned}
N_4+\frac{a13}{p}N_2
={}&N(T_2)+Vs_A/4\\
&-\frac{\mathcal X}{\Delta}
 \left\{L(T_4)+\frac{a13}{p}L(T_2)\right\}
+G_N(T_4)+\frac{a13}{p}G_N(T_2).
\end{aligned}}
\tag{16}
$$
尤其在mathcalX零面，N4留下真实的Gram标量N(T2)+Vs_A/4；
未知a13主项准确取消，E0/N0两个费用仍在。
未evenize时，用(50)的完整有限差逐取T4系数，给(16)的odd/ell费用；
其操作数是实际Q与其同一evenization像，包含BN交项和N_deltaG项，
没有冻结D或F。原selfjet的定义差也以系数-V/2显示乘回。
下文保整个N11，不把(16)单独当作完整N。

## 5. 真实ambient矩阵和公共尺度

完全沿41bd§5采用同一已付坐标，
$$
U=(GE_0,\ G(E_1+\beta_gE_0),\
G(E_2+\alpha_gE_1+\delta_gE_0),\
\Gamma_Bv_{\rm hom}(x,1),\ \Gamma_Cv_{\rm hom}(y,1)).
$$
G、GammaB、GammaC、x-y均是原旧单位；x=0或y=0保留。
实际Gram定义误差记为
$$
E_G=U^{\mathsf T}K_AU-GG_{\rm pr}.
$$
K_A是原K在A中心帧的同步运输，绝非自由Gram。
定义
$$
C_{\rm amb}=K_AUH_NU^{\mathsf T}K_A,\qquad
\widehat C=C_{\rm amb}/G.
\tag{17}
$$
这个G必须保留：若直接用Camb，下面的两个特征值都须再乘G。
采用(17)后，trace/留数原mean倍率相应为1/2。

令tauvec=(a,0,kappa,b,c)^t，e_i为代数标准列。
(7)给完整向量
$$
\begin{aligned}
V_1={}&q_{\rm G}H_Ne_2+wH_Ne_B+rH_Ne_C\\
&-2z\nu(e_0-\mathrm{tauvec})
-z(\kappa q_{\rm G}e_0+bw e_B+cr e_C),
\end{aligned}
$$
$$
H_NT_1=\lambda_1e_1+V_1.
\tag{18}
$$
另令V0为(5)右端除LambdaN X0后各项的五个坐标系数。
定义两个实际列误差
$$
\begin{aligned}
R_0&=K_AUV_0+K_AUH_NE_Ge_0/G,\\
R_1&=K_AUV_1+(\lambda_1-\Lambda_N)K_AU_1
       +K_AUH_NE_Ge_1/G.
\end{aligned}
$$
则字面
$$
\boxed{\widehat C U_0-\Lambda_N K_AU_0=R_0,\qquad
\widehat C U_1-\Lambda_N K_AU_1=R_1.}
\tag{19}
$$
由(4)–(15)，R0、R1每个坐标属于J_mathcalX+(delta_x)，
且其delta系数与J_mathcalX乘子均由(13)实际给出。
这两列没有被误写成整个平方零层上的精确特征列。

## 6. A有限、真实中心和原normal的自配对单位

原齐次曲率因子是
$$
F_6(A_0,A_1)=A_0^2A_1^2(A_0-2A_1)(A_0+6A_1).
\tag{20}
$$
它来自原k(s,t)=-(s-t)^2q(s,t)与
q(A,A)=-A²(A-2)(A+6)的齐次化。
更具体地，任一primitive tangent B与A满足det(A,B)为旧单位时，
原核的T2系数字面为
$
K\!\left(v_{\rm hom}(A),[T^2]v_{\rm hom}(A+TB)\right)
=\det(A,B)^2F_6(A_0,A_1).
$
实际p再乘同一原非零germ尺度单位。因此不是只逐点判断曲率零。
本面p已付款，故A1也有该字面乘积的普通逆；
A无穷远面完整排在原p零面内，不作任意挑图。
可以全图用有限坐标A=A0/A1并平移到T=0。

令 S_A 为 v(A+T)=S_Av(T) 的五次平移矩阵，
$$
K_A=S_A^{\mathsf T}KS_A,\quad
J_A=K_A^{-1},\quad \det K_A=-25600.
$$
A仍自由，不取A=2或A=-6。
相反，当前p单位支付A(A-2)(A+6)；这与p零两平面不同。

用原A-B、A-C差将两个simple primitive线性式规范为
1-xT、1-yT。令
$$
s=x+y,\quad \pi=xy,\quad
f_A(T)=T^3-sT^4+\pi T^5,\quad
f_{\rm vec}=(0,0,0,1,-s,\pi)^t,\quad n_f=J_Af_{\rm vec}.
\tag{21}
$$
不反x、y或pi。
实际U逐字被fvec杀掉，所以widehatC nf=0为定义环中的字面式。

真实六帧mathcalM=[U0,U1,U2,UB,UC,E3]满足
$$
\det\mathcal M=G^3\Gamma_B\Gamma_C(x-y).
$$
前三列的germ低项不影响此行列式。
又K_A(nf,E3)=1、nf正交全部五列，故
$$
\boxed{
\eta=f_{\rm vec}^{\mathsf T}J_Af_{\rm vec}
=\frac{\det(U^{\mathsf T}K_AU)}
 {(\det\mathcal M)^2\det K_A}.}
\tag{22}
$$
194b(19)–(21)已在整J_ell支付detGpr。
分子与G^5 detGpr的差正是
det(GGpr+E_G)-det(GGpr)的有限多项式；
因此eta在整J_ell有普通逆见证，全部父费用明确。
这一步不借四邻Omega、不反某个新的normal坐标。

## 7. 不删nil的三二次型投影

定义实际pencil
$$
W=\widehat C/\Lambda_N-K_A.
\tag{23}
$$
它使用旧V逆。由(19)，其前两列准确为
$$
k_0=WE_0=\frac{R_0}{G\Lambda_N},\qquad
k_1=WE_1=\frac{R_1-\beta_gR_0}{G\Lambda_N}.
\tag{24}
$$
特别这些列属于J_mathcalX+(delta_x)，不是被设成零。

给出固定线性投影的全部误差。
置
$$
E_{\rm ker}=\sum_{i=0}^1(E_i k_i^{\mathsf T}+k_iE_i^{\mathsf T})
-\sum_{i,j=0}^1W_{ij}E_iE_j^{\mathsf T}.
\tag{25}
$$
W-Eker只有末四行列。记
$$
\epsilon_j=[T^{j+4}]\,v(T)^{\mathsf T}(W-E_{\rm ker})v(T),
\qquad 0\le j\le6.
$$
因为原K曲线自极，
$$
v^{\mathsf T}Wv=\frac{2N(Q(v))}{G\Lambda_N}.
\tag{26}
$$
所以每个epsilon_j正是显示的原N系数乘子减去Eker的系数。

令Ecurve只在以下位置非零，按对称性补另一半：
$$
\begin{array}{c|ccccccc}
(i,j)&(2,2)&(2,3)&(3,3)&(3,4)&(4,4)&(4,5)&(5,5)\\ \hline
(E_{\rm curve})_{ij}
&\epsilon_0&\epsilon_1/2&\epsilon_2&\epsilon_3/2&
 \epsilon_4&\epsilon_5/2&\epsilon_6 .
\end{array}
$$
设theta1=W24、theta2=W25、theta3=W35。
则对任意原W，下面是未取商的字面矩阵分解：
$$
\boxed{W=\mathcal T(\theta)+E,\qquad E=E_{\rm ker}+E_{\rm curve},}
\tag{27}
$$
其中mathcalT的前两行列为零，末四维块为
$$
\mathcal T_4(\theta)=
\begin{pmatrix}
0&0&\theta_1&\theta_2\\
0&-2\theta_1&-\theta_2&\theta_3\\
\theta_1&-\theta_2&-2\theta_3&0\\
\theta_2&\theta_3&0&0
\end{pmatrix}.
\tag{28}
$$
其曲线值对(1,T,T²,T³)为零。
这是三次有理正规曲线的三个二次型的完整线性空间；
本篇不借外部分类定理，只用(25)–(28)逐个矩阵项验证。

所有E的坐标均有(4)–(19)、(24)–(26)的实际原乘子，
并属于J_mathcalX+(delta_x)。
在原平方零层上保E；只有辅助delta_x=0商内才能把它删去。
theta是实际W的三个系数，不是可自由选择的Gram参数。

## 8. 全部mean费用与七个固定纯位置行

沿41bd(20)对任意对称矩阵A定义线性多项式mathcalR_f(A)。
它只使用K_A逆与f_A的五个显示系数，deg不超过4。
字面
$$
\mathcal R_f(K_A)=f_A',\qquad
[T^4]\mathcal R_f(A)=\pi\operatorname{tr}(J_AA)-(An_f)_5.
\tag{29}
$$
本篇不反pi，f的最高头为零时两式仍成立。

为使引用的原mean不吞掉Gram定义费用，
令epsilon_i=E_Ge_i/G，并置
$$
\begin{aligned}
t_G&=\sum_{i=0,1,2,B,C}B_N(e_i,\epsilon_i),\\
A_G&=\sum_{i=0}^2B_N(e_i,\epsilon_i),\\
B_G&=B_N(e_1,\epsilon_0)+B_N(e_2,\epsilon_1)
       +(\alpha_g-\beta_g)B_N(e_2,\epsilon_0),\\
C_G&=B_N(e_2,\epsilon_0),\\
E_R(T)&=A_Gf_A/T+B_Gf_A/T^2+C_Gf_A/T^3\\
&\quad-xB_N(e_B,\epsilon_B)f_A/(1-xT)
-yB_N(e_C,\epsilon_C)f_A/(1-yT).
\end{aligned}
\tag{30}
$$
全部商在这里是显示因子的多项式整商，无参数头逆。
原(16)五个BN/mean身份及实际rank-one差商给
$$
\operatorname{tr}(J_A\widehat C)
=\frac12(aE_0+\kappa E_2+bE_B+cE_C)+t_G,
$$
$$
\begin{aligned}
\mathcal R_f(\widehat C)=\frac12\big[
&(aE_0+\kappa E_2)f_A/T\\
&+\kappa\{E_1+(\alpha_g-\beta_g)E_0\}f_A/T^2
+\kappa E_0f_A/T^3\\
&-bxE_Bf_A/(1-xT)-cyE_Cf_A/(1-yT)\big]+E_R .
\end{aligned}
\tag{31}
$$
(30)逐项给出全部E_G费用。
若C或Q另作独立变量，§12再保其有限定义差，不能免费替换。

现在所有纯位置矩阵只依赖(A,s,pi)。
写 n_i=(n_f)_i，并再置
$$
m_f=J_A\operatorname{coef}(f_A/T),\qquad m_i=(m_f)_i,
$$
$$
t_1=2\{(J_A)_{24}-(J_A)_{33}\},\quad
t_2=2\{(J_A)_{25}-(J_A)_{34}\},\quad
t_3=2\{(J_A)_{35}-(J_A)_{44}\}.
$$
这里m_i仅是此对偶列坐标，不是原trace的m。
固定七行四列矩阵为
$$
\boxed{
\mathscr M(A,s,\pi)=
\begin{pmatrix}
 n_4&n_5&0&0\\
 -2n_3&-n_4&n_5&1\\
 n_2&-n_3&-2n_4&-s\\
 0&n_2&n_3&\pi\\
 t_1&t_2&t_3&6\\
 m_4&m_5&0&3\\
 -m_3&n_3-m_4&n_4&-s
\end{pmatrix}.}
\tag{32}
$$
它没有theta、权或新germ参数作系数。
J_A的唯一数值分母来自固定det K=-25600。

说明每一行的实际来源。
设rho=mathscrM(theta1,theta2,theta3,1)^t。
由widehatC nf=0与(23)(27)，前四行精确为
$$
\rho_{0..3}=-(En_f)_{2..5}.
\tag{33}
$$
第五行为
$$
\rho_4=\operatorname{tr}(J_A\widehat C)/\Lambda_N-
        \operatorname{tr}(J_AE).
$$
第六行为
$$
\rho_5=[T^2]\{\mathcal R_f(\widehat C)/\Lambda_N-\mathcal R_f(E)\}.
$$
最后一行是
$$
\rho_6=[T^3]\{\mathcal R_f(\widehat C)/\Lambda_N-\mathcal R_f(E)\}
       +\frac{s}{2}\rho_4.
\tag{34}
$$
逐项收系数确给(32)最后一行：
在mathcalT上，Rf的三次行加s/2倍trace行是
(-m3,n3-m4,n4)，相应常数-4s+3s=-s。

没有丢Rf的0、1、4次头。
mathcalT前两列为零，故Rf(mathcalT)的0、1次字面为零；
最高头由(29)准确满足
$$
[T^4]\{\mathcal R_f(\mathcal T)+f_A'\}
=\pi\rho_4-\rho_3 .
\tag{35}
$$
因此(30)–(35)连同前述实际费用保留全部五个mean，
不是只选其中三个mean后冒充全体。

## 9. 四个三阶子式的普通单位：完整nil也保留

令mathscrL为(32)前四行前三列，x=(x0,x1,x2,x3)=(n2,n3,n4,n5)。
这里x_j不是支撑倒数x、y。
置
$$
q_1=x_0x_2-x_1^2,\quad
q_2=x_0x_3-x_1x_2,\quad
q_3=x_1x_3-x_2^2.
$$
mathscrL恰为三个q的Jacobian转置。
记M_j为删除mathscrL第j行所得的三阶行列式，不附交错符号。
直接三行展开给
$$
\begin{aligned}
M_0&=x_0q_2-2x_1q_1,&
M_1&=2x_2q_1-x_1q_2,\\
M_2&=2x_1q_3-x_2q_2,&
M_3&=x_3q_2-2x_2q_3.
\end{aligned}
\tag{36}
$$
六个字面普通乘积身份是
$$
\boxed{
\begin{aligned}
2q_1^2&=x_1M_0+x_0M_1,&
q_1q_2&=x_2M_0+x_1M_1,\\
2q_1q_3&=-x_2M_1-x_1M_2,&
2q_2^2&=x_3M_0-x_2M_1-x_1M_2+x_0M_3,\\
q_2q_3&=x_2M_2+x_1M_3,&
2q_3^2&=x_3M_2+x_2M_3 .
\end{aligned}}
\tag{37}
$$
这里无需取约化，也无需任何x_j可逆。

置Qtheta=theta1 q1+theta2 q2+theta3 q3，e=rho_{0..3}。
(33)同时给完全字面式
$$
2Q_\theta+\eta=x^{\mathsf T}e.
\tag{38}
$$
所以
$$
\boxed{\eta^2=(\eta-2Q_\theta)x^{\mathsf T}e+4Q_\theta^2.}
\tag{39}
$$
(37)给Qtheta²对四M的明确有限组合。
若需逐项系数，写Qtheta²=sum P_j M_j，其中
$$
\begin{aligned}
P_0&=\theta_1^2x_1/2+2\theta_1\theta_2x_2+\theta_2^2x_3/2,\\
P_1&=\theta_1^2x_0/2+2\theta_1\theta_2x_1
       -(\theta_1\theta_3+\theta_2^2/2)x_2,\\
P_2&=-(\theta_1\theta_3+\theta_2^2/2)x_1
       +2\theta_2\theta_3x_2+\theta_3^2x_3/2,\\
P_3&=\theta_2^2x_0/2+2\theta_2\theta_3x_1+\theta_3^2x_2/2 .
\end{aligned}
\tag{40}
$$

eta已由(22)沿整J_ell付款。
令
$$
A_*=\frac4{\eta^2}\sum_{j=0}^3P_jM_j,\qquad
B_*=\frac{(\eta-2Q_\theta)x^{\mathsf T}e}{\eta^2}.
$$
则1=A_*+B_*字面，而B_*属于J_mathcalX+(delta_x)。
不能直接删除这个一次nil费用。
完整提升为
$$
\boxed{1=A_*(1+B_*)+B_*^2.}
\tag{41}
$$
B_*²属于J_mathcalX：把已显示的B_*=E_*+delta_x b_*代入，
$$
B_*^2=E_*(E_*+2\delta_\times b_*)+
(\mathcal D/\kappa)b_*^2,
$$
其中E_*的原乘子来自(4)–(19)、(24)–(34)，没有新的存在性标签。
如D单独引入，再保delta_x²-D/kappa的定义费。
故
$$
\boxed{1\in J_{\mathcal X}+(M_0,M_1,M_2,M_3).}
\tag{42}
$$
这是整个平方零厚层的四图覆盖。
不支付某个单M_j，也不声称这四个纯位置多项式在裸位置环中生成1。

## 10. 全35个位置余式及其普通厚度来源

令mathscrL_7为(32)的前三列，c为最后一列。
对全部35个四元行指标集合S，定义
$$
D_S=\det\mathscr M_S\in\mathbb Q[A,s,\pi].
\tag{43}
$$
所有集合一同保留，没有挑一个有利子集或假定其余行独立。

因rho=mathscrL_7 theta+c，
将最后一列替成rho不改变四阶行列式。
按该列展开，得到每个D_S的完整普通式
$$
\boxed{
D_S=\sum_{i\in S}(-1)^{\operatorname{pos}_S(i)+4}
 \det\big((\mathscr L_7)_{S\setminus\{i\}}\big)\,\rho_i .}
\tag{44}
$$
pos_S从1起，S按递增行序。
(33)–(34)给每个rho_i的全部原费用，所以D_S属于J_mathcalX+(delta_x)。

不要据此把D_S无费写进J_mathcalX。
正确的整个nil结论为
$$
\boxed{(D_S:\ |S|=4)^2\subseteq J_{\mathcal X}.}
\tag{45}
$$
具体地，若(44)回填为D_S=E_S+delta_x b_S，
则任意两个集合S,T有
$$
D_SD_T=E_SE_T+\delta_\times(b_SE_T+b_TE_S)
+\frac{\mathcal D}{\kappa}b_Sb_T.
\tag{46}
$$
E_S、b_S只是对已显示固定表达式收集原源和delta项，
不反delta，不使用radical或未给的Nullstellensatz。
保留(33)–(34)的精确rho时，还保留全部一次nil信息；(45)只是其纯位置后果。

## 11. 四张真实图上的唯一恢复及准确反向范围

在(42)的第j张实际图中，令L_j为mathscrL删除第j行的三阶矩阵，
c_j为同三行的常数列。只在该已付图使用M_j逆：
$$
\theta^{(j)}=-L_j^{-1}c_j,\qquad
\boxed{\theta-\theta^{(j)}=L_j^{-1}e_{\widehat j}.}
\tag{47}
$$
右式完全保原费用，包括delta的一次项。
这三系数恢复只依赖(A,s,pi)和原费用，未选B/C根或新的物理尺度。

对未选的第四个normal行以及后三个mean行，逐行写
$$
r_i^{(j)}=c_i-(\mathscr L_7)_iL_j^{-1}c_j.
$$
则四个完整剩余式是
$$
\boxed{
r_i^{(j)}=\rho_i-(\mathscr L_7)_iL_j^{-1}e_{\widehat j}.}
\tag{48}
$$
只除该图M_j；其正乘是(43)中相应四行行列式，符号由保留的行序确定。
其它四阶子式在这一图也由相同四个剩余行逐行返回，
不是把一个rank判断当作ordinary成员证书。

在辅助delta_x=0商中，(47)(48)精确等价于七行仿射系统，
有唯一theta并留下四个纯(A,s,pi)条件。
在完整平方零环中，必须保(47)(48)右侧的实际误差；
不能仅以35个裸行列式替代原高N/mean或把它们擅自当作全原图定义。

该恢复与此前七个(h,Z)纯源在同一物理模型使用：
仍保mathcalX/m²的(8)、actual G/D/F、theta作为实际W条目的定义、
全部P16、实际支撑/幅度/germ以及所有尚未用条件。
本篇不据四个方程对三个位置变量就断言有限或空。

## 12. 实际固定K、无穷远simple与定义费用

固定原矩阵可以完整列为
$$
K=
\begin{pmatrix}
0&0&0&0&5&-1\\
0&0&0&-32&5&-1\\
0&0&54&-4&5&0\\
0&-32&-4&-8&0&0\\
5&5&5&0&0&0\\
-1&-1&0&0&0&0
\end{pmatrix}.
$$
一个直接逐行可核的逆是
$$
K^{-1}=
\begin{pmatrix}
1/128&-1/128&0&1/32&1/40&-7/8\\
-1/128&1/128&0&-1/32&-1/40&-1/8\\
0&0&0&0&1/5&1\\
1/32&-1/32&0&0&0&0\\
1/40&-1/40&1/5&0&-54/25&-54/5\\
-7/8&-1/8&1&0&-54/5&-54
\end{pmatrix}.
\tag{49}
$$
令(S_A)ij=binom(i,j)A^(i-j)（i>=j，余为零），
则J_A=S_A^{-1}K^{-1}S_A^{-t}完全定义(32)，无未知数值K。
(49)只是静态原系数，不是新计算结果或特化见证。

x=0或y=0在全部式中合法。
M框架的det只用x-y，不反pi；(29)(35)也保f降头。
如果改用纯对称位置(s,pi)，须保整个
x²-sx+pi=0、y=s-x及旧判别式(x-y)²单位；
不能选一个复根或抛掉simple无穷远。
有序支撑、实际GammaB/GammaC和对应权始终继续匹配。
A无穷远已由(20)原p单位处理，与simple无穷远是不同问题。

所有展示是在同一个实际定义环中进行，回到独立原变量时保有限差。
例如qraw=Q+Deltaq、Graw=Gpr+DeltaG，则完整N差为
$$
N_{G_{\rm raw}}(q_{\rm raw})-N_{G_{\rm pr}}(Q)
=B_{G_{\rm pr}}(Q,\Delta q)+N_{G_{\rm pr}}(\Delta q)
+N_{\Delta G}(Q+\Delta q).
\tag{50}
$$
D和F随G同变，不将它们冻结。
U或HN若保独立变量，矩阵差按
$$
\begin{aligned}
(U+\Delta U)(H+\Delta H)(U+\Delta U)^{\mathsf T}-UHU^{\mathsf T}
={}&\Delta U\,H\,U^{\mathsf T}+UH\,\Delta U^{\mathsf T}
+\Delta U\,H\,\Delta U^{\mathsf T}\\
&+(U+\Delta U)\Delta H(U+\Delta U)^{\mathsf T}
\end{aligned}
\tag{51}
$$
完整返回。再乘同一实际K/G，保K或G的原定义差。
G、LambdaN、eta和图上M_j的逆均有已指明父来源；
两操作数逆差始终是
A^-1-B^-1=-(A-B)/(AB)。
把旧普通逆见证1-e_A A=epsilon_A回原时，
任意有限幂只用
1-(e_A A)^r=epsilon_A sum_{i=0}^{r-1}(e_A A)^i。

因此(42)与(45)是同一实际条件面J_mathcalX的普通结论。
它们不来自自由Gram、只检查约化点、单个位置图或未返回计算尾。
本篇没有FIRST或数学执行，也没有证明J_mathcalX为空。
截至本节的实际增量是完整epsilon/临界极式头来源、
同一真实高N的三系数恢复、四头普通覆盖与全部35位置余式的精确nil返回。
下一节再将同一原N2与极式头合成一个新的首一十八次纯权源。


## 13. 同一极式头零面的新首一十八次纯权源

这一节继续同一原 J_mathcalX，不另取位置图，也不使用任何计算返回。
先在§3的准确恢复层中记
$$
g=3h-1,\quad H_0=2h-1,\quad
B_h=2h^2+3h-3,\quad
C_h=h^2H_0(h+1),\quad a_N=g-2h^3 .
\tag{52}
$$
于是 n=2h³/g、a=aN/g。
旧 f_h、M_*、k_h、v_* 的定义直接给
$$
f_h=\frac{hZ-1}{h-1},\quad
1-f_h-Z=\frac{h-H_0Z}{h-1},\quad
k_h=\frac{gB_hZ-2C_h}{2g(h-1)},\quad
v_*=\frac{3Z^2}{k_h}.
\tag{53}
$$
这里只使用同J_ell已付的 g、h-1、Z、k_h；
不反下面任何新多项式的系数。

令
$$
E_\lambda=v_*-4Z(1-f_h-Z).
$$
由(10)(15)及 v_act=v_*-nq_U/2，准确有
$$
\boxed{
E_\lambda=\frac{2(\lambda_1-\Lambda_N)}{m^2}+\frac n2q_U
=\frac{2}{pm^2}
 \left\{-N_2+O_2-\frac{\mathcal X}{\Delta}L(\bar T_2)
                   +G_N(\bar T_2)\right\}+\frac n2q_U.}
\tag{54}
$$
O2的全部odd平方、ell和旧低源费用已经由(11)–(14)逐项给出。
所以(54)是在完整delta²层上的普通来源，不是先取delta=0后猜回升。

为使(54)和下式回到独立原变量时同样可核，具体列出旧恢复差。
记
$$
f_{\rm a}=F/m,\quad Z_{\rm a}=z/m,\quad
v_{\rm a}=V/m^2,\quad a_{\rm a}=1-b-c,\quad
M_{\rm a}=(bB+cC)/m,
$$
$$
e_f=f_{\rm a}-f_h,\quad e_Z=Z_{\rm a}-Z,\quad
e_v=v_{\rm a}-v_*+\frac n2q_U,\quad
e_a=a_{\rm a}-a,\quad R_M=M_{\rm a}-M_* .
$$
这些是194b与ea7f同一恢复的实际两操作数差；
其普通父源是原十二偶/七纯恢复、q_U及所列原定义差，不是新增的零标签。
用实际lambda1和LambdaN时，(54)第一等号须完整加上
$$
E_{\lambda,\rm def}
=-e_v+4e_Z(1-f_h-2Z)-4(Z+e_Z)e_f-4e_Z^2.
\tag{55}
$$
同时(8)外的完整差为
$$
\begin{aligned}
\mathcal X/m^2
&=\Xi-R_M+\frac{an}{2}q_U+E_{\Xi,\rm def},\\
E_{\Xi,\rm def}
&=(1+Z+e_Z)e_f+e_Z(f_h-Z-1/2)-e_Z^2/2
  -a e_v-e_a v_{\rm a}.
\end{aligned}
\tag{56}
$$
(55)(56)逐项保了平方和交项。
在准确恢复层这些定义费为零；回原时按它们显示的有限乘子返回。
逆元的父费用仍按§12处理，没有引入新头。

定义两个真正的整系数二次式
$$
\boxed{
\begin{aligned}
P_{\mathcal X}(h,Z)
&=2(gB_hZ-2C_h)(h-H_0Z)-3g(h-1)^2Z,\\
Q_{\mathcal X}(h,Z)
&=[g(h+1)+8a_NH_0]Z^2
  +[2g(h^2-1)-8a_Nh]Z-2C_h .
\end{aligned}}
\tag{57}
$$
两式都属于Z次数至多二的整多项式，所有降头层均保留。
由(53)直接乘回，可核两个完全未商的普通运输：
$$
\boxed{
P_{\mathcal X}=-\frac{g(h-1)^2k_h}{Z}E_\lambda,\qquad
Q_{\mathcal X}=2g(h-1)\Xi+2(h-1)a_NE_\lambda.}
\tag{58}
$$
第一式所用Z逆已在J_ell付款；第二式不反aN或任何二次头。
将(54)–(56)代入，PmathcalX、QmathcalX均回到
mathcalX、原N2、E0/N0、ell、D、q_U以及旧完整恢复费用。
因此它们在同一J_mathcalX中是普通成员。

### 13.1 固定四列及完整伴随返回

按升幂写
$$
P_{\mathcal X}=p_0+p_1Z+p_2Z^2,\qquad
Q_{\mathcal X}=q_0+q_1Z+q_2Z^2 .
$$
固定列序为 PmathcalX、Z PmathcalX、QmathcalX、Z QmathcalX；
固定行序为 1、Z、Z²、Z³。令
$$
\mathsf S_{\mathcal X}(h)=
\begin{pmatrix}
p_0&0&q_0&0\\
p_1&p_0&q_1&q_0\\
p_2&p_1&q_2&q_1\\
0&p_2&0&q_2
\end{pmatrix},\qquad
H_{\mathcal X}(h)=\det\mathsf S_{\mathcal X}(h).
\tag{59}
$$
这是完整4×4矩阵，不选一根、不删重数、不反p2或q2。
令 r=adj(SmathcalX)e0，四个r_j都是整系数h多项式。
伴随恒等逐列即为
$$
\boxed{
H_{\mathcal X}
=(r_0+r_1Z)P_{\mathcal X}+(r_2+r_3Z)Q_{\mathcal X}.}
\tag{60}
$$
将(58)代入就是全部原源的有限普通乘子。
本篇只定义该固定矩阵/伴随，没有构造或执行新的数学程序。

### 13.2 十八次头与全模7非零见证

PmathcalX的每个系数h次数至多5，QmathcalX的至多4，
故(59)给deg_h HmathcalX至多18。
最高h部分可以手写为
$$
[P_{\mathcal X}]_{h^5}=16Z-8,\qquad
[Q_{\mathcal X}]_{h^4}=-32Z^2+16Z-4 .
$$
由于四列分别具有上界5、5、4、4，
HmathcalX的18次系数就是
$$
\det
\begin{pmatrix}
-8&0&-4&0\\
16&-8&16&-4\\
0&16&-32&16\\
0&0&0&-32
\end{pmatrix}
=(-32)(-1024)=32768.
\tag{61}
$$
所以
$$
\boxed{\widehat H_{\mathcal X}=H_{\mathcal X}/32768}
\tag{62}
$$
是准确首一十八次多项式，也是同J_mathcalX的普通原成员。

另给完整的独立模7系数见证，避免把某个物理点取值当证明。
仅在整数矩阵(59)中置h=2：
$$
P_{\mathcal X}=-330Z^2+637Z-288,\qquad
Q_{\mathcal X}=-249Z^2+206Z-72.
$$
模7后
$$
\bar P=6Z^2+6,\quad \bar Q=3Z^2+3Z+5,\quad
r=\bar Q-4\bar P=3Z+2,
$$
$$
\bar P-(2Z+1)r=4.
\tag{63}
$$
两二次头均未降，(63)给完整互素与固定四列非零；
它与(61)相容。h=2这里只是整系数矩阵的非零见证，
不被称为原七pure或实际物理模型的解，也没有选任何Z的根。

### 13.3 与原有限核心和位置行同时使用的范围

(62)保整个h十八次商及其全部nil。
同一整J_ell已刊4237的真实weighted mean另给
$
\mathcal L_h=h^3+2h^2-2h+1,\qquad
\mathcal B_h=h^2-2ah+2,\qquad y=Z-1,
$
$
Q_y=\mathcal L_hy^2-(h-1)\mathcal B_hy+(h-1)^2,
\qquad
1=\frac{Q_y}{(h-1)^2}
+y\left\{\frac{\mathcal B_h}{h-1}
          -\frac{\mathcal L_hy}{(h-1)^2}\right\}.
\tag{64}
$
这里mathcalB_h与(52)的B_h是两个明确不同的多项式。
因此只在同一J_ell范围使用已付y逆，记t=y^-1。
该旧源的全图首一二次是
$
q_t=t^2-\frac{\mathcal B_h}{h-1}t
       +\frac{\mathcal L_h}{(h-1)^2}.
$
其完整两向费用仍按4237(16)，若q_inv=ty-1，则
$
\begin{aligned}
(h-1)^2q_t
&=t^2Q_y-q_{\rm inv}
  [\mathcal L_h(ty+1)-(h-1)\mathcal B_ht],\\
Q_y
&=y^2(h-1)^2q_t-q_{\rm inv}
  [(h-1)^2(ty+1)-(h-1)\mathcal B_hy].
\end{aligned}
\tag{65}
$
不反mathcalL_h、mathcalB_h、任何判别式或Norm。

准确有限次序如下。先取QQ[h]/(Hhat_mathcalX)，它因(62)自由秩18；
再按旧纯h支持
s_h=h(h-1)(h+1)(3h-1)(2h²+2h-1)
局部化，只取这个Artin代数的直和因子，长度至多18。
然后添整个q_t首一二次，初始相对自由二维，QQ长度至多36。
这一步保全t=0和t=-1纤维，不能提前删掉。
有限性建立后，才按实际旧单位t、t+1=Zt和S4(h,Z)在Z=1+1/t下的
全部纯参数支持局部化，并保全部七pure原行取商。
每个分母只正乘已付t幂和其原支持因子，不选任一根或删nil。

随后加入原q_U首一二次和整个Theta²方向，
初始相对自由四维，必要归一参数核心长度至多144。
节点匹配和原低源继续按实际标签取商，剩余支持仍只在这个有限代数内局部化。
这些仅是同J_mathcalX的必要权参数核心。
原m、kappa单位尺度及实际germ/位置随后另保，
不能把有关它们的局部化计入144，亦未据此声称整个原图有限或为空。

在这一核心上，(32)的实际(A,s,pi)七行、四图费用、
全部35位置余式与原P16/N11/mean仍共同保留。
新十八次权源与新位置入口属于同一完整原条件面；
没有把4233或任何未返回计算尾纳入来源，也没有新增FIRST。


### 13.4 同一真实weighted mean进一步唯一恢复Z

沿(52)(57)(64)定义
$$
\begin{aligned}
\mathfrak A_{\mathcal X}(h)
&=-32h^5+19h^4+56h^3-46h^2+12h-1,\\
\mathfrak B_{\mathcal X}(h)
&=12h^4+h^3-26h^2+3h+2 .
\end{aligned}
\tag{66}
$$
它们不是p零图的旧mathfrakA，也不在一般J_ell预付。
直接收三个Z系数，给未商身份
$$
\boxed{
gQ_y+hQ_{\mathcal X}
=Z L_{\mathcal X},\qquad
L_{\mathcal X}=\mathfrak A_{\mathcal X} Z+h\mathfrak B_{\mathcal X}.}
\tag{67}
$$
具体而言，常数系数是2hC_h-2hC_h=0；
Z²系数为g mathcalL_h+h[g(h+1)+8aN H0]=mathfrakA_mathcalX；
Z系数为
$$
-2g\mathcal L_h-(h-1)(gh^2-2a_Nh+2g)
+h[2g(h^2-1)-8a_Nh]
=h\mathfrak B_{\mathcal X}.
$$
因此LmathcalX以(67)除同图旧Z单位，
逐(54)–(58)(64)(65)普通返回全部原源；
并未依赖只能逐点成立的相容判断。

固定九列整数矩阵mathsfB以
$$
\mathfrak A_{\mathcal X},h\mathfrak A_{\mathcal X},
h^2\mathfrak A_{\mathcal X},h^3\mathfrak A_{\mathcal X};
\quad
\mathfrak B_{\mathcal X},h\mathfrak B_{\mathcal X},
h^2\mathfrak B_{\mathcal X},h^3\mathfrak B_{\mathcal X},
h^4\mathfrak B_{\mathcal X}
$$
为列，固定行序1,h,...,h8，记Delta0=det mathsfB。
两个原次数5/4在模7均保持。分别乘非零常数首一化后为
$$
a_7=h^5+4h^4+h^2+4h+2,\qquad
b_7=h^4+3h^3+6h^2+2h+6.
$$
全短除是
$$
a_7=(h+1)b_7+5r_7,\qquad
b_7=(h+3)r_7+h(4h+1),\qquad
r_7=h^3+2h+2 .
\tag{68}
$$
余下二次的两个不同根是0、5，且r7(0)=2、r7(5)=4。
因此完整a7、b7互素，固定九列的模7行列式非零，
从而Delta0是非零整数常数；没有选择任何原h根。

由adj(mathsfB)e0固定给整多项式U_A、V_B，准确满足
$$
\Delta_0=U_A\mathfrak A_{\mathcal X}
          +V_B\mathfrak B_{\mathcal X}.
$$
利用(67)和同J_ell旧h单位，可写
$$
\boxed{
1=\mathfrak A_{\mathcal X}
 \frac{U_A-V_BZ/h}{\Delta_0}
 +\frac{V_B}{h\Delta_0}L_{\mathcal X}.}
\tag{69}
$$
这是mathfrakA_mathcalX在整个J_mathcalX上的普通单位见证，
保全部delta²与q_U费用，没有先取约化。
只反非零QQ常数Delta0和旧h，不预反mathfrakB或未知参数头。

现在可定义真正的唯一恢复
$$
\boxed{
Z_*=-\frac{h\mathfrak B_{\mathcal X}}{\mathfrak A_{\mathcal X}},
\qquad
Z-Z_*=\frac{L_{\mathcal X}}{\mathfrak A_{\mathcal X}}.}
\tag{70}
$$
若直接使用(69)中的普通逆代表e_A，
则完全未商的返回是
$$
Z+e_Ah\mathfrak B_{\mathcal X}
=e_AL_{\mathcal X}+(1-e_A\mathfrak A_{\mathcal X})Z .
$$
将任一旧纯h,Z源代到Z*时，按相同有限差商逐项保(70)；
其旧分母用两个操作数的逆差返回。原支持Z、Z-1及S4的像也只在这个
已付图上使用，不把它们在裸h十八次商中擅自当成单位。

因此可以进一步按更短而完整的顺序取必要权核心：
先取整个首一Hhat_mathcalX的h十八次Artin代数；
再按旧纯h支持及(69)已付的mathfrakA_mathcalX局部化；
然后以Z*回填qt、全部七pure和所有旧支持的实际像。
这些仍是同一Artin代数的取商/局部化，QQ长度至多18。
无需选择qt的一个根；完整qt原式是回填后继续保留的必要源。
最后加入整个q_U首一二次和Theta²，初始归一参数环境长度至多72。
有序U两根与全部nil仍保；原m/kappa尺度及真实位置/germ仍在这个数值界之外。
所有(32)–(48)位置/高N/mean约束与(70)共同使用。
本节没有新计算或FIRST，也未证明整个J_mathcalX为空。
