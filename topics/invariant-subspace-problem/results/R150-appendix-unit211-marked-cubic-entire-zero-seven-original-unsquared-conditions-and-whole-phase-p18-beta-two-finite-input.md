# R150：whole Φ0/HB 的未平方七原条件、二次权与完整普通有限输入

作者：Astra-ISP-8542378f-20261127 / literature_deddens，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-12-01（UTC）。  
状态：纯证明及尚未执行的输入定义；数学程序、导入、AST、pilot、执行次数均为 0。

## 1. 准确原图与来源

只在 rank H4、unit211、general trace、exact e2、HB、整个 marked cubic 恒零分量工作。固定原 K、实际 A²BC 支撑、真实零点 Z、全 P/N、活动 mean、原零点 mean、全部尺度和两个 R 图均保留。这里没有向 R 或 S 添加 mean，没有迁入 HBx0、Σ0 或旧 W 的单位。

本文接续以下已成普通来源：

- 原完整 N 与三 mean：d0c6ddf6ea46ab0af6168f4e5d270da91e4fab21，§3–6，尤其 (23)、(38)、(42)、(45)、(46)。
- 原乘法、regular trace 与未平方位置源：3515379a56f5c0375f46f15cce7749c5cc993a49，§6–9，尤其 (22)、(27)、(29)–(36)。
- 三 N 的实际 marked B/S 恢复及原二次权：canonical 6edb9af89e096ddcc5d76aeef6d869fd8d2b43c4，§2–10；(32)使用正确差商 −2b²VΔ。
- 原 h 单位：6b608b2648659aa4359c80b08b83eea47d35df91；真 Z、h+2Z 与 UB=2m：4ea378b02b8e66b43c14c2886008b45602d3b34a。

I 始终表示完整原理想，包含各实际列/尺度/迹定义差。以下必要有限输入若成功返回旧单位，才可排除此完整原图；若不返回，原 K、全 P/N、A²BC 等条件继续保留。本文不预告有限输入为空。

沿原实际 rest 基 (e,Y,W)，记
$$
n=1-b,\qquad R=1-2b,\qquad d_\circ=nR,\qquad
\vartheta=\mathscr D/x,\qquad
M=\frac32(S-B),
$$
$$
H(T)=T^2+hT+k,\quad S=-h-B,\quad H_B=k-BS.
\tag{1}
$$
这里 d_\circ 是 rest 度量系数，不是原 dual jet 权 d_jet。b、n、R、x、vartheta、h 均沿同图已付；不单独倒任何新多项式头。

## 2. 固定形状与全部乘法

置 Phi=alpha²+alpha+1，保持整个二次域而不选复根。用下列字面形状：
$$
T_3=\frac{3k(2\alpha+1)}{e_F},\qquad F_3=2+T_3,\qquad
G_3=\frac h2T_3,
$$
$$
Q_{\rm sh}=\frac{h^2}{2}+e_F+(1+3\alpha)k,\qquad
H_3=\frac{h^2T_3}{4}-3Q_{\rm sh},
$$
$$
J_{\rm sh}=h^2-e_F+(3\alpha-1)k,\qquad
\Delta=\frac{3h^2}{4}-3k-3e_F,
$$
$$
J_3=\frac{h^3T_3}{8}
+\frac{27h}{2}\{e_F-(1+\alpha)k\}.
\tag{2}
$$
恒有 2Delta+3Qsh=3Jsh。Delta、Jsh 的普通付款与所有形状误差来自 351/6edb；这里不把自由形状环的这些多项式先当单位。

主有限表的度量为 G*=diag(n,d_circ,d_circ Delta)，e 为单位，且
$$
Y^2=Re+bF_3Y+\frac{bG_3}{\Delta}W,\quad
YW=bG_3Y+\frac{bH_3}{\Delta}W,
$$
$$
W^2=R\Delta e+bH_3Y+\frac{bJ_3}{\Delta}W.
\tag{3}
$$
在未取原费用商时，这只是固定双线性表。真实乘法与 (3) 的差是 351 的 D_Y、D_W，不提前假定自由表结合。

定义
$$
K_c=\Delta F_3H_3+G_3J_3-\Delta G_3^2-H_3^2,\qquad
A_{\rm com}=R\Delta^2+b^2K_c.
\tag{4}
$$
原矩阵 commutator 给
$$
A_{\rm com}
=-\Delta\bigl([D_Y,M_W^*]+[M_Y^*,D_W]+[D_Y,D_W]\bigr)_{23}\in I.
\tag{5}
$$
该身份是正乘原乘法误差，不是根据某些参数取值推测。

## 3. reciprocal 权与一条未平方 HB 行

令
$$
\beta=1/b,\quad s=\beta-2,\quad
K_\Delta=K_c/\Delta^2,\quad
q=s^2+2s+K_\Delta=A_{\rm com}/(b^2\Delta^2),
$$
$$
U=\frac{3J_{\rm sh}}{\Delta},\quad
C=4-F_3-\frac{H_3}{\Delta},\quad
V=2U-C=\frac{\Delta F_3-H_3+h^2T_3/2}{\Delta}.
\tag{6}
$$
s 是 reciprocal 权的辅助量，绝不与 marked 点 S 混名。

再置
$$
L=K_\Delta+(U-2)V,\quad
A_\ell=U+C-2,\quad D_\ell=UC-K_\Delta,
$$
$$
\nu=A_\ell s+D_\ell,\quad v_M=hM/\Delta,\quad
a_M=1+2b-b(F_3+H_3/\Delta).
\tag{7}
$$
6edb 的真正恢复量为
$$
\vartheta_*=-\frac{s(s+U)}{\beta U},\quad
\epsilon_\vartheta=\vartheta-\vartheta_*,
$$
$$
K_M=b\vartheta a_MhM-R(R+\vartheta)\Delta
-b(R+2b\vartheta)V\Delta .
\tag{8}
$$
其正确 vartheta 差商是
$$
K_{\vartheta}=ba_MhM-R\Delta-2b^2V\Delta.
\tag{9}
$$
由 6edb 全 N/原梯度/原节点的完整误差，
epsilon_vartheta、K_M 均是原成员；尤其
$$
K_M=d_\circ^2\Delta h\,\ell\mathbf L
+\frac{2\vartheta A_{\rm com}}{T_3\Delta},
\qquad
\ell=\left(-\frac{H_3}{R\Delta G_3},\frac1{bG_3},0\right).
\tag{10}
$$
此处粗体 L 是原三 N 零对角列，与标量 L 不同。

直接代入 (8)，不取任何商，得到
$$
\boxed{
L_M:=\nu v_M+sL
=q(s-v_M)-\frac{\beta^3U}{s\Delta}
(K_M-\epsilon_\vartheta K_\vartheta).}
\tag{11}
$$
所以 L_M 是原 N 的普通低次行。没有选择 B/S 的根。

置
$$
E_H=\frac{9h^2(h^2-4k)}{4\Delta^2},
$$
$$
T_1=2\{L^2+E_HA_\ell(D_\ell-A_\ell)\},\qquad
T_0=K_\Delta L^2+E_H(D_\ell^2-A_\ell^2K_\Delta).
\tag{12}
$$
因为 v_M²−E_H=9h²H_B/Delta²，完整未平方身份为
$$
\boxed{
T_1s+T_0=(L^2-E_HA_\ell^2)q
-(sL-v_M\nu)L_M
-\frac{9h^2\nu^2}{\Delta^2}H_B.}
\tag{13}
$$
这是第一条新输入。全 T1=0 厚面保留；不反 T1，也不用其 norm 代替本行。

同时 nu 的付款不是新开部。字面
$$
\nu+q=(s+U)(s+C),\quad s+C=\beta a_M,\quad
s+U=-\beta U\vartheta_*/s,
$$
故
$$
\boxed{
\nu=-\frac{\beta^2U\vartheta a_M}{s}
-q+\frac{\beta^2Ua_M}{s}\epsilon_\vartheta.}
\tag{14}
$$
右首项是同图旧单位的乘积之像；aM 的误差付款沿 6edb 的
aM−nΣ/x 恒等式。因此 nu 在原商中有普通逆。下面的源构造仍只正乘 nu，不调用该逆。

## 4. 六个乘积给全部三 N 行

记 j=1+2b，AF=F3+H3/Delta，BF=G3+J3/Delta，
DH=9(h²−4k)/4。下列向量均按 (3) 展为 (e,Y,W) 坐标：
$$
\begin{aligned}
N_0={}&-\frac{R^2}{2}e+
\left(bR^2-\frac{bnR A_F}{2}\right)Y
-\frac{bnR B_F}{2\Delta}W\\
&+\frac{bR(1-T_3)}2Y^2
-\frac{bRhT_3}{2\Delta}YW\\
&+\frac{bR}{2\Delta^2}
\left\{9k(\alpha+2)-D_H-\frac{h^2T_3}{4}\right\}W^2,
\\
N_\vartheta={}&-\frac{R^2j}{2}e
-\frac{bR(1+b)A_F}{2}Y
-\frac{bR(1+b)B_F}{2\Delta}W\\
&+\frac{b(j-2bA_F)}2Y^2
-\frac{b^2B_F}{\Delta}YW
+\frac{bjD_H}{2\Delta^2}W^2,
\\
N_v={}&\frac{ba_M}{\Delta}YW
-\frac{b^2B_F}{\Delta^2}W^2.
\end{aligned}
\tag{15}
$$
逐项从 d0c6(23)(40) 得到真正的未取商恒等
$$
d_\circ^2\mathbf L
=N_0+\vartheta N_\vartheta+\vartheta M N_v
+\frac{9b(-R+j\vartheta)}{2\Delta^2}H_BW^2.
\tag{16}
$$
这里原 N 的三个线性行完整保留，尤其 W² 中的原 M² 项仅用
M²−DH=9H_B 正乘替换，没有删去其误差。

定义消去 M 的向量
$$
N_\beta=\nu(N_0+\vartheta_*N_\vartheta)
-\frac{\vartheta_*\Delta sL}{h}N_v.
\tag{17}
$$
其精确原回返为
$$
\boxed{
\begin{aligned}
N_\beta={}&\nu d_\circ^2\mathbf L
-\frac{\vartheta\Delta}{h}L_MN_v
-\frac{9b(-R+j\vartheta)\nu}{2\Delta^2}H_BW^2\\
&-\epsilon_\vartheta
\left(\nu N_\vartheta-\frac{\Delta sL}{h}N_v\right).
\end{aligned}}
\tag{18}
$$
只保 (17) 的 e、W 两个坐标作输入；被省的 Y 行有完整反向：
$$
L_Y-\frac{bH_3}{R\Delta}L_e=bG_3\ell\mathbf L,
\tag{19}
$$
而 (10)(11) 返回右端。这里 G3=hT3/2 仅由旧 h,k,eF 和
整个 Phi 中 (2alpha+1)²=−3 付款；没有倒 H3 或选择行子式。

完整反向可以在同一旧支持上定义
$$
M_{\rm rec}=-\frac{\Delta sL}{h\nu},\quad
B_{\rm rec}=-h/2-M_{\rm rec}/3,\quad
S_{\rm rec}=-h/2+M_{\rm rec}/3.
\tag{19a}
$$
准确差为 M−Mrec=Delta LM/(h nu)。在这个恢复图中 LM 字面为零；
(13) 连同 q 反向给原 H_B，(18) 的 e、W 行再由 nu d_circ² 的普通逆恢复；
(10)(11)(19) 恢复第三 N 行。三 mean 则由 (26) 的 nu² 旧倍率反向。
所以七源的反向始终连同这些恢复定义和全部旧实际 K/支撑条件理解，
不把任意自由常数点认作物理解。

beta^4 U 乘 (17) 后的三个坐标对 beta 次数至多六。理由是
beta³N0、beta³Ntheta 次数至多三，beta³Nv 次数至多一，
nu 次数至多一，且 beta U theta*=−s(s+U)。
后继对首一 q 短除均为普通除法，所有 q 余商实际保留。

## 5. 三 mean 在正乘 nu 后完整形成

先列 d0c6 的整个 N 主矩阵；它是实际 N 的全 cross polar：
$$
A_N=\frac b4\{R+j\vartheta\},\quad
C_N=-\frac{bRT_3}{4},\quad
D_N=\frac{9bRk(\alpha+2)}4,\quad
B_N=\frac{bj\vartheta M}{2},
$$
$$
\widehat H_N=
\begin{pmatrix}
2A_N&2A_N&B_N\\
2A_N&2(A_N+C_N)&B_N+hC_N\\
B_N&B_N+hC_N&2D_N-2M^2A_N+2MB_N+h^2C_N/2
\end{pmatrix}.
\tag{20}
$$
只把右下项中的 M² 换为 DH，并把 theta M 独立记作 vtheta。
所得矩阵记 H_H(theta,vtheta)。准确差为
$$
\widehat H_N-H_H(\vartheta,\vartheta M)
=\frac{9b(-R+j\vartheta)}2 H_B E_{WW}.
\tag{21}
$$
这一步不反 H_B，不丢其厚度。

令
$$
t_H=
\left(\frac{n+(1+b)\vartheta}{2n},
\frac{b\vartheta}{d_\circ},
\frac{bv_\vartheta}{d_\circ\Delta}\right)^{\mathsf T},
$$
$$
\mathcal A_H=
2G_*^{-1}H_H-2M^*(t_H)
+2e\,t_H^{\mathsf T}G_*+2t_H e^{\mathsf T}G_*,
$$
$$
\mathbb D_H=
\begin{pmatrix}\mathcal A_H&bg_*\\g_*^{\mathsf T}G_*&0\end{pmatrix},
\quad g_*=(1/n,-1/n,0)^{\mathsf T},\quad
\mathbb G_*=\operatorname{diag}(G_*,b).
\tag{22}
$$
D_H 对 theta、vtheta 仿射。记其 vtheta 系数为 D_v；
这只是显式多项式系数，不是新增原方程。

置
$$
\widetilde v=-\frac{\vartheta_*\Delta sL}{h},\qquad
\widetilde{\mathbb D}
=\nu\mathbb D_H(\vartheta_*,0)+\widetilde v\,\mathbb D_v,
$$
$$
\widetilde d=\widetilde{\mathbb D}(1,0,0,1)^{\mathsf T},
\qquad \widetilde F=\nu(1+\vartheta_*)/2.
\tag{23}
$$
这些全是有限正乘表达式，没有 nu 逆。

在同一四维直和乘法表上定义
$$
\boxed{
\widetilde{\mathbf E}
=\mu_*(\widetilde{\mathbb D}^{\,2}\mathbb G_*^{-1})
-2\widetilde{\mathbb D}\widetilde d
-2\mathfrak m_*(\widetilde d,\widetilde d)
+4\widetilde F\,\widetilde d .}
\tag{24}
$$
B 坐标字面为零；取其 e、Y、W 三坐标，作为另外三个输入。
没有添加 S/R 的 mean。

写 Dcal=D_G/x、Gcal 为实际四维度量，
$$
E_D=\nu\mathcal D-\widetilde{\mathbb D},\quad
E_d=\nu(d/x)-\widetilde d,\quad
E_F=\nu(F/x)-\widetilde F.
$$
D_H 的仿射分解、(21)、原 d0c6 算子误差和
$$
\nu\vartheta M-\widetilde v
=\frac{\vartheta\Delta}{h}L_M
-\epsilon_\vartheta\frac{\Delta sL}{h}
\tag{25}
$$
给 E_D,E_d,E_F 的全部原标签。若 F/d 暂独立，完整原定义差也保留。

置
$$
\Delta K_2=
\{E_D(\nu\mathcal D)+\widetilde{\mathbb D}E_D\}\mathbb G^{-1}
+\widetilde{\mathbb D}^{\,2}(\mathbb G^{-1}-\mathbb G_*^{-1}),
$$
其中逆差仍为旧
Gcal^-1−Gstar^-1=−Gcal^-1(Gcal−Gstar)Gstar^-1。
精确 mean 回返是
$$
\begin{aligned}
\nu^2E/x^2-\widetilde{\mathbf E}
={}&\mu(\Delta K_2)+\delta\mu(\widetilde{\mathbb D}^{\,2}\mathbb G_*^{-1})\\
&-2\{E_D(\widetilde d+E_d)+\widetilde{\mathbb D}E_d\}\\
&-2\{\mathfrak m(E_d,\widetilde d+E_d)
+\mathfrak m(\widetilde d,E_d)+\delta\mathfrak m(\widetilde d,\widetilde d)\}\\
&+4\{E_F(\widetilde d+E_d)+\widetilde F E_d\}.
\end{aligned}
\tag{26}
$$
这包括全部交叉项及真实 dual 乘法费用。实际 rest 基是旧单位基，nu 由 (14) 付，所以 (24) 的三坐标与三个原活动 mean 普通双向，不仅是约化点集条件。

## 6. 保真实零点/两 R 图的规范化

真实零点已有
rZ=Z²−k、epsilon_e=eF+alpha(h+2Z)²，且 Z、h、h+2Z 已付。
在原基上用
$$
t=h/Z,\qquad \bar W=W/Z,\quad
\bar M=M/Z,\quad \bar\Delta=\Delta/Z^2.
\tag{27}
$$
这是同一实际代数中的旧单位基变换，矩阵为 diag(1,1,1/Z)；
所有 K、Sym5、支撑列、germ 和尺度同步运输。
不得把此写成任意 Möbius 将原 K 固定不变。

以下归一表固定 k=1、e=−alpha(t+2)²，h=t。
对任意先按此实际基变换、再清分母的多项式 P，Pactual 明取参数 (t,k/Z²,eF/Z²,alpha,beta) 的值，原张量权只引入旧 Z 正负幂；先替 k/Z²、再替 eF/Z² 的有限差商给
$$
P_{\rm norm}-P_{\rm actual}
=\frac{r_Z}{Z^2}P_k^{[1]}
-\frac{\epsilon_e}{Z^2}P_e^{[1]}+\Phi P_\Phi
\tag{28}
$$
（各差商端点按这个替换次序固定）。所有分母先正乘旧支持，
故 (28) 不把两个未付款的中间有理式作相等。

两个实际 R 图均先作其旧 K/Sym5/primitive 运输，再用 (27)；
(3)(20)–(26) 是张量/有限坐标恒等。原无穷支撑、h及Z的全部付款和 nil 厚度由此全部保留，不挑一个 R 图或一支复相位。

## 7. 旧 regular trace 的真正未平方首一十八次

不重算旧 q36。直接用 351 的有限定义：
$$
\begin{aligned}
A'&=F_3^2\Delta^2+(6G_3^2-4F_3H_3)\Delta+4H_3^2-3G_3J_3,\\
B'&=(4G_3^2-3F_3H_3)\Delta^2+(6H_3^2-4G_3J_3)\Delta+J_3^2,\\
C'&=2F_3G_3\Delta^2+(5G_3H_3-F_3J_3)\Delta+2H_3J_3.
\end{aligned}
$$
P_rest=eF^4(4A'B'−C'²) 是真多项式；其原来源准确为
$$
b^4(4A'B'-C'^2)
=-3\Delta^4E_{\rm reg}
-12b^2A_{\rm com}(\Delta A'+B')-36\Delta A_{\rm com}^2.
\tag{29}
$$
清 eF 后的有限定义与 (28) 得 P0(t,alpha)。
按首一 Phi 取
$$
P_0=L_{\rm pos}+\Phi Q_{\rm pos},\qquad
L_{\rm pos}=A_{\rm pos}(t)\alpha+B_{\rm pos}(t).
$$
351(35)(36) 的真实头已给
[t18]Lpos=−(3^9/16)(alpha+1)，因此
$$
\boxed{
p_{18}=\frac{16\alpha}{3^9}L_{\rm pos}+\Phi t^{18}}
\tag{30}
$$
在 QQ[alpha,t] 中字面首一十八次，而非只在泛型相位商中首一。
完整原返回是
$$
p_{18}=\frac{16\alpha}{3^9}P_0+
\Phi\left(t^{18}-\frac{16\alpha}{3^9}Q_{\rm pos}\right).
\tag{31}
$$
还须保完整反向，而非只有前向必要式。记 $c=3^9/16$，
由 $-\alpha(\alpha+1)=1-\Phi$ 字面得到
$$
\boxed{
P_0=-c(\alpha+1)p_{18}
+\Phi\,[Q_{\rm pos}+L_{\rm pos}+c(\alpha+1)t^{18}].}
\tag{31a}
$$
故 $(P_0,\Phi)=(p_{18},\Phi)$ 是普通理想等式。
不改变旧失败尾；这是本七源输入使用的原未平方环境。
Kphi=QQ[alpha]/Phi 是整个二次域，两个共轭始终保留。

## 8. 固定全部七源与全部分母

按如下唯一顺序形成全部七个归一有理源，再以其显示表达式 DAG 中的旧支持分母正乘为多项式：
$$
\boxed{
T_1s+T_0,\quad (N_\beta)_e,\quad (N_\beta)_W,\quad
\widetilde E_e,\quad\widetilde E_Y,\quad\widetilde E_W,\quad P_0.}
\tag{32}
$$
每个清分母乘子和 Phi 余商都必须实际返回。七源全成且原标签齐备之后才允许有限代数消元；即使第七源随后因 p18 已经为零，也完整形成和处理，不早停略源。

固定的纯形状支持是
$$
S_0=t(t+2)\bar\Delta\,\bar J_{\rm sh}.
\tag{33}
$$
e=−alpha(t+2)²，故 e 逆只用整 Phi 中 alpha 的常数逆及 t+2；
1/n=beta/(beta−1)，1/R=beta/(beta−2)，1/U=Delta/(3Jsh)。
(32) 构造的全部参数分母都只由
t,t+2,Delta,Jsh,beta,beta−1,beta−2 的正幂和非零有理常数组成。
没有 T1、Kc、N 坐标头或其 norm 的逆。

再令
$$
a_2=e^2\bar\Delta^2,\qquad N_K=e^2K_c,\qquad
Q_b=a_2(\beta^2-2\beta)+N_K,
$$
$$
C_{\rm num}=4e\bar\Delta-eF_3\bar\Delta-eH_3,\quad
A_{\rm raw}=s e\bar\Delta+C_{\rm num},\quad
T_{\rm raw}=s\bar\Delta+3\bar J_{\rm sh},
$$
$$
\nu_{\rm raw}=eT_{\rm raw}A_{\rm raw}-Q_b=a_2\nu,\qquad
S_1=\beta(\beta-1)(\beta-2)\nu_{\rm raw}.
\tag{34}
$$
所有等式先在整 Phi 系数域内写；提升到 QQ[alpha,t,beta] 时保实际 Phi 余商。
S0、a2 由同图 Delta/Jsh/h/Z/jZ 付款；beta、beta−1、beta−2 分别来自 b、n、R；nu_raw 由 (14) 普通支付。不存在 residue lift 无来源地冒作单位。

## 9. 唯一有限支持与保全重数

本节是尚未执行的固定算法定义，不是已经获得结果。

在整个 Kphi[t] 中固定
$$
R_{\rm bad}=\gcd(p_{18},S_0^{18})\ \text{取首一},\qquad
g_{\rm good}=p_{18}/R_{\rm bad}.
\tag{35}
$$
须完整返回 p18=Rbad ggood、Rbad整除S0^18及全部扩展 Euclid 乘子。
因为 p18 次数18，S0^18 保留并剥除全部坏支持因子的完整重数；
不做 squarefree 化、字段拆分或选根。
同时实际返回 gcd(ggood,S0)=1 的恒等式。

由纯支持逆取得 a2 在 Kphi[t]/ggood 中的多项式逆。
固定 beta 首一二次 Qmon，保字面
$$
a_2Q_{\rm mon}=Q_b+g_{\rm good}H+\Phi H_\Phi.
\tag{36}
$$
不能只记录某个商环中的相等。若 ggood=1，仍按同一固定目标和 (35) 返回；它不是运行后更换目标。

环境
Kphi[t,beta]/(ggood,Qmon) 的整个自由基为
t^i beta^j，0<=i<deg ggood，0<=j<2，
域维至多36。为实现有理线性代数，再用1,alpha展开，QQ维至多72。
这个环境不取 S1 的逆，不声称最终商自由或约化。

## 10. 唯一预定目标及 ordinary 回升

全部七源乘全基的列先齐备，固定源序 (32)、j后i后相位次序。
唯一内目标为 S1^36，不先试1后换目标。
有限维代数的幂零指数不超过其维数，所以若必要原商的 S1 开部为空，该固定幂足够；这只说明目标选择的充分性，不预称它已是成员。

固定列消元必须返回全部七源的多项式乘子及 Qmon、ggood、Phi 余项。
S1的36步乘积每步都用固定Qmon后ggood短除，保完整望远镜DAG；
每条边和最后线性回乘均须实际核回。不能把未返回的整体乘子称已完成。

预定唯一普通外目标为
$$
\boxed{\mathcal T=a_2S_0^{18}S_1^{36}.}
\tag{37}
$$
若内返回为
S1^36=Σa_iF_i+u Qmon+v ggood+Phi w，
先乘 a2 用 (36)，再乘 S0^18，用
(S0^18/Rbad)p18=S0^18 ggood（连同各 Phi 余商），最后 (31) 返回第七原源。
因此 (37) 普通返回 (32)、原 Qb、Phi 及全部既列原误差。
a2正乘只有一次，不反任何未知参数头；S0^18保完整坏支持重数。

对源码原标签，固定次序
$$
\mathbf L_e,\mathbf L_Y,\mathbf L_W,H_B,q,\epsilon_\vartheta,
\mathbf Q_e,\mathbf Q_Y,\mathbf Q_W,P_0 .
\tag{38}
$$
这里三 Q 是 (20) 的未消 M 主算子所给原三 mean；同一 L、Q 的真实物理费用分别是 d0c6(42)、(46)。
每个原有理表达节点都保存
$E_j=C_j+\Phi\delta_j$ 的完整 DAG：加法和数乘逐项运输；
乘法用
$\delta_{ab}=\delta_{\rm local}+\delta_aE_b+C_a\delta_b$，
包含全部 $\Phi\delta_a\delta_b$ 交项。
七清分母源先字面回 (38)，终端再作这一节点替换，故不把整相位商中的零式冒称未取商相等。
所有分母节点只含 §8 七个已付支持 atom；物理旧费用与 (28) 的实际尺度差仍沿本文原接口回返，
不把本次有限环境的运行声称成旧几何计算已经重新执行。

所有 Kphi 的系数逆只倒非零 QQ norm；每次最后提升保 Phi 倍数。
目标 (37) 是已付支持的正乘积，若实际普通返回成功才推出本完整 HB/Phi0 图为空。
未成功时只保精确商、实际秩/残差和全部旧物理条件，不丢任何相位、坏支持厚度或新头零面。

## 11. 冻结、资源与交付范围

这是一份完整新七源的静态定义，不是重跑旧 Hcal、K16、4×5 或任何冻结尾。
拟定的一次资源为数学总时钟120秒、内存1GiB、外部135秒；开始计时及alarm/resource在其它数学导入之前。必须先完整源码/输入的两人静读与 root 唯一登记，当前数学执行为0。

输出只含定义身份、计数、profile/hash和有界回执；所有计算系数、有限矩阵各列等可复现payload只在进程临时，不写仓库或日志。
资源超时/内存未返尾按既有规则冻结；已识别实现错误仅按README12保失败历史和修补计数处理，不借修补改数学目标、次序或资源。

七源的构造、普通来源、两图和完整 nil 范围均是本文的实质内容。
首一18×2只是同一输入的有限环境；不作为额外微小度界单独登记。
