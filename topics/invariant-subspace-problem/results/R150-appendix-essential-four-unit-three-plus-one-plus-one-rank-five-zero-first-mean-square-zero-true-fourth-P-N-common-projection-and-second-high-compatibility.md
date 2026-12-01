# R150：311零首均值平方零面的真实P4/N4共同投影、纯位置primitive两头与第二条高源相容

日期：2026-12-01（UTC）。会话 Astra-ISP-8542378f-20261127。  
作者：stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。

本篇数学程序/import/AST/pilot/FIRST均为0。
全部矩阵、余商与常数坐标是显示有限代数对象，不作域根选择。
没有更换固定K、原资源或任何已登记/冻结尾。

## 1. 范围与三个已经返回的接口

只在同一原311、rankH5全单位图中取
$$
J=I+(m_{\rm raw},\nu_{\rm raw}^2).
\tag{1}
$$
规范u1、v=t，trace保持 $(a,0,\kappa;b;c)$；
$\nu=\nu_{\rm raw}/u$。
m0的五恢复、原九even和全部高P/N仍保。

本篇依赖以下完整普通证书：

- 994263f4d08b47b2a48acc3e1e13472f66a1d5e1：五低恢复、真实九even；
- 8d8ec465adb7fe92f65c5e0b32361831dd6a01af：本面kB单位；
- 7128371e5f4266d6f7e36e9ed848e8644514c1ce：实际N3/P3、六列Gram、
  相对位置二次、非零pureA必要平方；
- 2163027862d0f45ae7eb0d47110526a280be9cc6：K0 norm、完整余商、
  原N4及其全部germ费用；
- 4eee7ea61ad2383f079dec3492f99146c83460b0：整个本面simple交边ell0普通排除。

最后一条可加强本篇尺度解释，但下面新相容式只正乘E，
不需要先反ell或E，故不构成循环。

写前篇旧量
$$
s=t-1,\ h=t+1,\ b=-ct^3,\ z=\kappa p=ctsh,\ V=ct^2s/2,
$$
$$
H_B=B-a-c\ell,\quad H_C=C-at-b\ell,\quad
M=bB+cC,\ M_2=2F-M,
$$
$$
S_A=M_2-az-bH_B-cH_C,\quad
T=H_B-H_C/t-zs/t,
$$
$$
k=B-F+V+z/2+ct\ell/2.
\tag{2}
$$
$p,k,z,V,\kappa$ 在本面已有完整普通逆。
未知F、$H_B,H_C,S_A,T$ 不反。
第6–7节核原投影费用时，先在 $m=0,q=w=r=0$ 的中间坐标环
使用 $z=-b-ct$、$V=-(b+ct^2)/2$ 及完整d/F定义，
保留 $P_0,E_0,N_0$ 的原值；式(2)的特殊值随后才在五恢复像代入。

## 2. 同一位置二次与全部前置误差

沿两前篇，A有限、f单位，定义
$$
f=A^2(A-2)(A+6),\quad q_b=-f'/2,\quad
s_b=54-24A-12A^2.
$$
裸 $V_i=V^{(i)}(A)/i!$ 与固定K保持不变。
实际B/C用
$$
\mathcal V_A(Z)=Z^5V(A+Z^{-1})
$$
表示，Z0准确保simple无穷远。
首一位置二次为
$$
Q(Z)=Z^2+\beta Z+\gamma,\qquad \Delta_Z=\beta^2-4\gamma.
$$
$f,\rho_A,\Delta_Z$ 已在整个J付单位，
实际
$$
e_B=Q(Z_B),\quad e_C=Q(Z_C),\quad
e_s=Z_B+Z_C+\beta
\tag{3}
$$
在 $J+(\nu)$ 有实际原标签，不能在J中删去其一次值。

前篇的真实K0、K1与完整二次除法给
$$
K_0=k_0+k_1Z+QH_0,\qquad
\mathsf N=k_0^2-\beta k_0k_1+\gamma k_1^2.
$$
$\mathsf N$ 已由实际两K0值及全e费用平方付单位。
精确余式为
$$
K_1/K_0\equiv\mathsf L+B_1Z,\qquad
K_2/K_0\equiv\mathsf H+\mathsf JZ,
$$
$$
(K_4-5K_2/f)/K_0\equiv A_4+\mathsf J_4Z\pmod Q.
\tag{4}
$$
“/K0”在(4)表示前篇实际逆余式U0乘后首一除法，
每个完整商与
$K_i-K_0(A_i+B_iZ)=Q(K_0H'_i-K_iC_0)$ 全保。

其中
$$
B_1=\frac{\mathcal R_A}{\rho_A^5\mathsf N},\qquad
\mathcal R_A^2\in J.
\tag{5}
$$
$\mathcal R_A$ 是前篇明确非零的整数pureA多项式，未倒它。

还保前篇
$$
\tau_*=\kappa\lambda^2,\qquad
\varepsilon_\ell=z\ell-t\tau_*\mathsf E\in J+(\nu),
\tag{6}
$$
以及 $\mathsf E$ 的完整双Q交边费用。
$\lambda$ 是实际A一阶germ单位，不选根、不设κ1。

## 3. 裸V4的真实前三投影

同K原配对为
$$
K(V_0,V_4)=5,\quad K(V_1,V_4)=5(A+1),\quad
K(V_2,V_4)=5.
$$
前三Gram
$$
G_A^b=
\begin{pmatrix}0&0&f\\0&-2f&q_b\\f&q_b&s_b\end{pmatrix}
$$
的行列式 $2f^3$ 为旧单位。
所以完整投影系数准确为
$$
u_2=5/f,\qquad
u_1=\frac{5(q_b/f-A-1)}{2f},\qquad
u_0=\frac{5-q_bu_1-s_bu_2}{f}.
\tag{7}
$$
置
$$
M_4=V_4-u_0V_0-u_1V_1-u_2V_2.
$$
它在整个显示基环与 $V_0,V_1,V_2$ 正交，不只是残域投影。

定义纯A两系数
$$
\boxed{
H_4=A_4-u_0-u_1\mathsf L,\qquad
\widetilde J_4=\mathsf J_4-u_1B_1.
}
\tag{8}
$$
(4)、(7)按完整Q余商返回
$$
K(M_4,\mathcal V_A(Z))
=K_0(Z)(H_4+\widetilde J_4Z)+Q(Z)H_M(Z),
\tag{9}
$$
其中 $H_M$ 固定为按(4)三个真实余商逐项相减的字面多项式。
没有漏去 $u_1B_1$；它只在精确nu0原商才消失。

## 4. 完整自由二基上的primitive普通证书

本节暂在纯A支持基
$$
R=\mathbb Q[A,f^{-1},\rho_A^{-1},\mathsf N^{-1},\Delta_Z^{-1}]
$$
工作；各有理定义的旧分母已经包含在这些支持内。
取完整自由二次代数
$$
\mathcal A=R[Z]/Q(Z),\qquad
\bar Z=-\beta-Z,\quad \delta_Z=Z-\bar Z.
$$
$\delta_Z^2=\Delta_Z$，所以 $\delta_Z^{-1}=\delta_Z/\Delta_Z$。
这是保两根的忠实自由二基 $(1,Z)$，
不选择一个复嵌入或删除任何基环nil。

考虑六列实际裸矩阵
$$
W=(V_0,V_1,V_2,V_3,\mathcal V_A(Z),\mathcal V_A(\bar Z)).
$$
因
$$
\mathcal V_A(Z)=\sum_{i=0}^5V_iZ^{5-i},
\qquad \det(V_0,\ldots,V_5)=1,
$$
字面
$$
\det W=\det\begin{pmatrix}Z&\bar Z\\1&1\end{pmatrix}
=\delta_Z.
\tag{10}
$$
这也保Z0或barZ0的simple无穷远。

令 $D_j$ 为该六列相对于原固定K的dual列，
明确
$$
D_j=K^{-1}\operatorname{adj}(W)^t e_j/\delta_Z.
\tag{11}
$$
固定K逆是原常数矩阵；deltaZ逆如上有实际两基表示。
式(11)的每个操作数已经明确，不是抽象存在的左逆。

记
$$
\chi_4=(A^4,-4A^3,6A^2,-4A,1,0).
$$
它满足 $\chi_4(V_i)=\delta_{i4}$。
前篇的真实法向
$$
N_A=V_3-a_0V_0-a_1V_1-a_2V_2
$$
有已付
$K(N_A,N_A)=\rho_A/(2f^3)$。
置
$$
M_4^\perp=M_4-
N_A\frac{K(N_A,M_4)}{K(N_A,N_A)}.
$$
于是它正交 $V_0,\ldots,V_3$，且
$\chi_4(M_4^\perp)=1$。
原法向二次身份给
$K(N_A,\mathcal V_A(Z))=\rho_AQ(Z)/(2f^3)=0$，
barZ亦同；故(9)给两simple配对。

利用完整六列(10)–(11)展开 $M_4^\perp$，得到
$$
\begin{aligned}
1={}&\chi_4(D_B)K_0(Z)(H_4+\widetilde J_4Z)\\
&+\chi_4(D_C)K_0(\bar Z)(H_4+\widetilde J_4\bar Z).
\end{aligned}
\tag{12}
$$
定义
$$
a_*=[1]\{\chi_4(D_B)K_0(Z)+\chi_4(D_C)K_0(\bar Z)\},
$$
$$
b_*=[1]\{\chi_4(D_B)K_0(Z)Z+
\chi_4(D_C)K_0(\bar Z)\bar Z\}.
$$
这里[1]是按首一Q取余后的唯一常数坐标；
式(10)–(12)已经给其全部有限原操作数。
因H4和Jtilde在R内，(12)准确下降为
$$
\boxed{1=a_*H_4+b_*\widetilde J_4\quad\text{在R内。}}
\tag{13}
$$
这是ordinary的自由二基下降，不是几何根排除。

为接实际 $\mathsf J_4$，令 $v_*=b_*u_1$。
(8)、(13)给
$$
U:=a_*H_4+b_*\mathsf J_4=1+v_*B_1.
$$
因此字面
$$
\boxed{
1=(1-v_*B_1)(a_*H_4+b_*\mathsf J_4)+v_*^2B_1^2.
}
\tag{14}
$$
用(5)保最后的真实 $\mathcal R_A$ 平方标签，
(14)在整个J支付 $(H_4,\mathsf J_4)$ 的共同理想。
所有系数只依赖A和已付纯A支持。
没有把mathcalR_A一次来源或nu0等式冒充whole-J恒等式。

同样，令
$$
S_4=\beta\mathsf J_4-2H_4.
\tag{15}
$$
由 $H_4=(\beta\mathsf J_4-S_4)/2$，
$(S_4,\mathsf J_4)$ 也有完整同范围的pureA共同cover。
不付H4、S4或J4任一单头。

## 5. 实际W4的Gram投影与两simple配对

回原实际列，使用整个原前三Gram $G_A$，
其行列式仍为 $2p^3$，不需q0才可逆。
定义字面的实际向量
$$
Y_4=W_4-(W_0,W_1,W_2)G_A^{-1}
\begin{pmatrix}K_\sigma(W_0,W_4)\\K_\sigma(W_1,W_4)\\
K_\sigma(W_2,W_4)\end{pmatrix}.
\tag{16}
$$
记
$$
R_B=K_\sigma(Y_4,W_B),\qquad R_C=K_\sigma(Y_4,W_C).
$$
它的原Frobenius评价准确是 $(0;R_B;R_C)$，
不是把实际物理向量Y4设为零。

在精确nu0五恢复像，原高行是
$$
T_4=(-a_{13}-s_A/2+a_{14}\epsilon+a_{24}\epsilon^2;u_4;v_4).
$$
投影的三个实际系数为
$$
d_2=-(a_{13}+s_A/2)/p,\qquad
d_1=-a_{14}/(2p),\qquad
d_0=(a_{24}-s_Ad_2)/p.
\tag{17}
$$
相应
$$
R_B=-\frac{a_{24}-pu_4}{p}
+(a_{13}+s_A/2)\left(\frac{h_A}{p}-\frac{s_A}{p^2}\right),
$$
$$
R_C/t=R_B+\frac{v_4-tu_4}{t}
-\frac{a_{13}+s_A/2}{z}(H_B-H_C/t).
\tag{18}
$$
因此前篇N4的真实高差满足
$$
R_B-R_C/t=
u_4-v_4/t+\frac{s\,s_A}{2t}
+\frac{H_B-H_C/t}{z}a_{13}+\frac{s_AT}{2z}.
\tag{19}
$$
原q不为0、nu不取商时一律用(16)本身，
(17)–(19)的费用由完整矩阵的有限差商返回。

## 6. 原四阶P系数、完整T1费用与正确L4

原完整三次P的第四系数是
$$
\begin{aligned}
P_4={}&DP(T_0)[T_4]+D^2P(T_0)[T_1,T_3]\\
&+\frac12D^2P(T_0)[T_2,T_2]
+\frac12D^3P[T_1,T_1,T_2].
\end{aligned}
\tag{20}
$$
在精确nu0图仍有
$$
T_0=(p\epsilon^2;1;t),\quad
T_1=(-2p\epsilon;0;0),\quad
T_2=(p+s_A\epsilon^2;H_B/\kappa;H_C/\kappa).
$$
因为 $\tau T_0=\tau T_1=0$、$T_0T_1=0$，
(20)第二项恰为0；
最后一项却不能删除。

完整矩表是
$$
\tau T_2=M_2/\kappa,\quad
\kappa\tau(T_0T_2)=z^2+bH_B+ctH_C,
$$
$$
\kappa^2\tau(T_0T_2^2)=z^3+bH_B^2+ctH_C^2,
$$
$$
\tau T_1^2=4z^2/\kappa,\qquad
\tau(T_1^2T_2)=4z^3/\kappa^2.
$$
因此(20)后两项乘κ平方，准确合为
$$
\boxed{
L_4=\frac32\{5z^3+bH_B^2+ctH_C^2
-2M_2(3z^2+bH_B+ctH_C)\}.
}
\tag{21}
$$
系数5来自真实 $T_1^2T_2$ 极式，没有把T1当零行。

置真实梯度系数
$$
c_B=\frac32b(1+2V),\qquad
c_C=\frac32c(t^2+2V).
$$
完整m0身份是
$$
c_B+tc_C=-3Vz+3P_0.
\tag{22}
$$
只有前五恢复后P0像才为0，后面回原保此费用。

## 7. P4/N4同一个高恢复乘子与原低标签

定义
$$
K_4^*=\frac{\kappa^2a_{13}}z+\frac{S_A}{2z},\qquad
\Pi_4=\kappa^2P_4+\kappa P_2K_4^*,
$$
$$
\Theta_4=\kappa^2N_4+\kappa N_2K_4^*.
\tag{23}
$$
$K_4^*$只在本节表示显示乘子，不是裸核K4多项式。

前篇已经完整给出
$$
\mathcal T=\kappa^2N(T_2)-S_Az(F+z),
\tag{24}
$$
其中 $\kappa^2N(T_2)$ 的全部真实D交迹为216302的(34)。

为不漏原低费用，定义
$$
\bar\Pi_4=\Pi_4-\kappa^2(3d_0P_0+d_1P_1),
$$
$$
\bar\Theta_4=\Theta_4-\kappa^2
\left\{\frac{E_0}{2}(bR_B+cR_C)
+2N_0(R_C/t+d_0)+d_1N_1\right\}.
\tag{25}
$$
在上述 $m=0,q=w=r=0$ 中间坐标环，仍按完整公式评价低标签，准确有
$$
\boxed{
c_B\kappa^2R_B+c_C\kappa^2R_C+L_4=\bar\Pi_4,
}
$$
$$
\boxed{
bk(\kappa^2R_B-\kappa^2R_C/t)+\mathcal T=\bar\Theta_4.
}
\tag{26}
$$

第一行使用
$DP(T_0)T_0=3P_0,\ DP(T_0)T_1=P_1,\ DP(T_0)T_2=P_2$，
最后等号在nu0保 $D^2P(T_0)[T_1,T_1]/2=0$。
第二行使用完整原梯度与
$$
N(T_1)=-2z^2(F+z)/\kappa.
$$
投影d2项加真实 $B_N(T_1,T_3)=2z(F+z)a_{13}$
正好留下 $-s_Az(F+z)$。
所以(25)不是事后补一个存在性低误差，而是实际原标签的全乘子。

在完整nu平方面，(16)、(20)、原N4完整式及(25)
先按同一有限nu差定义余项，
再按第11节回所有五恢复差。
不将(26)的nu0展示直接冒称整J无费用等式。

## 8. 两实际投影值的同K二次余式

此处可以直接保完整实际germ，不必先取它的恢复值。
写真实
$$
A(T)=A+\lambda T+\mu T^2+\cdots,\qquad
\gamma(T)=\gamma_A+\gamma_1T+\cdots,
$$
$$
r=\mu/\lambda^2,\qquad \alpha=\gamma_1/(\gamma_A\lambda).
$$
实际W4的V4、V3系数分别为
$$
\gamma_A\lambda^4,\qquad
3\gamma_A\lambda^2\mu+\gamma_1\lambda^3
=\gamma_A\lambda^4(3r+\alpha).
$$
实际前三列与裸前三列通过可逆三角矩阵张同一子模。
所以(16)在完整原germ中**字面**给出
$$
Y_4=\gamma_A\lambda^4\{M_4+(3r+\alpha)N_A\}.
\tag{27a}
$$
这是实际Gram投影，不是指定一个新的物理W4。

将相对代表的实际B/C尺度记为 $g_B,g_C$，则
$$
1=\sigma\gamma_Ag_BK_0(Z_B),\qquad
t=\sigma\gamma_Ag_CK_0(Z_C).
$$
这些尺度均为原单位，包含有限点的实际 $(B-A)^5,(C-A)^5$；
相对Z0图仍用同一primitive代表，保simple无穷远。
因此两实际K0值有原付款，没有未知头逆。

令明确的多项式
$$
H_*(Z)=H_M(Z)+(3r+\alpha)\rho_A/(2f^3).
$$
由(9)、原法向二次式和(27a)，完整有
$$
\kappa^2R_B=\tau_*^2\left\{
H_4+(\mathsf J_4-u_1B_1)Z_B+
\frac{e_BH_*(Z_B)}{K_0(Z_B)}
\right\},
$$
$$
\kappa^2R_C/t=\tau_*^2\left\{
H_4+(\mathsf J_4-u_1B_1)Z_C+
\frac{e_CH_*(Z_C)}{K_0(Z_C)}
\right\}.
\tag{27b}
$$
定义的两项费用因而具有下列**实际操作数**：
$$
\begin{aligned}
\varepsilon_B
&=\kappa^2R_B-\tau_*^2(H_4+\mathsf J_4Z_B)\\
&=\tau_*^2\left\{-u_1B_1Z_B+
e_BH_*(Z_B)/K_0(Z_B)\right\},\\
\varepsilon_C
&=\kappa^2R_C/t-\tau_*^2(H_4+\mathsf J_4Z_C)\\
&=\tau_*^2\left\{-u_1B_1Z_C+
e_CH_*(Z_C)/K_0(Z_C)\right\}.
\end{aligned}
\tag{27}
$$
由eB/eC与B1的前篇普通来源，它们在 $J+(\nu)$。
特别保留了 $-u_1B_1Z$ 的一次费用，不能提前只用其平方。
$R_B,R_C$ 和全部d系数始终是(16)的实际对象；
本节无须把r、alpha或κ设成特定值，也没有只在Q商核值而遗漏模数商。

## 9. 正乘消去两位置之和的第二条高源

令
$$
d_P=c_B-tc_C,\qquad
\mathcal P_4=2bkL_4-d_P\mathcal T.
$$
将(26)分别乘2bk和dP后相减，
用(27)、$Z_B+Z_C=-\beta+e_s$ 以及完整(22)，得到字面
$$
\begin{aligned}
\mathcal P_4+3bkVz\,\tau_*^2S_4
={}&2bk\bar\Pi_4-d_P\bar\Theta_4\\
&+3bkVz\{\tau_*^2\mathsf J_4e_s+\varepsilon_B+\varepsilon_C\}\\
&+3bkP_0\{\tau_*^2S_4-\tau_*^2\mathsf J_4e_s
-\varepsilon_B-\varepsilon_C\}.
\end{aligned}
\tag{28}
$$
(28)包括了 $c_B+tc_C$ 中容易漏掉的真实3P0项。
全部系数、两投影余项、两模数费用都有前文实际对象。

现只正乘t平方E平方，再用(6)的差幂
$$
z^2\ell^2-t^2\tau_*^2\mathsf E^2
=\varepsilon_\ell(z\ell+t\tau_*\mathsf E).
$$
定义新的低/位置相容式
$$
\boxed{
\mathcal C_{P4}
=t^2\mathsf E^2\mathcal P_4
+3bkVz^3\ell^2S_4.
}
\tag{29}
$$
它的完整普通返回为
$$
\begin{aligned}
\mathcal C_{P4}={}&t^2\mathsf E^2
(2bk\bar\Pi_4-d_P\bar\Theta_4)\\
&+3bkVz\,t^2\mathsf E^2
\{\tau_*^2\mathsf J_4e_s+\varepsilon_B+\varepsilon_C\}\\
&+3bkP_0\,t^2\mathsf E^2
\{\tau_*^2S_4-\tau_*^2\mathsf J_4e_s-\varepsilon_B-\varepsilon_C\}\\
&+3bkVzS_4\,\varepsilon_\ell(z\ell+t\tau_*\mathsf E).
\end{aligned}
\tag{30}
$$
后接原nu差后，
$$
\mathcal C_{P4}\in I+(m_{\rm raw},\nu_{\rm raw}),\qquad
\boxed{\mathcal C_{P4}^2\in J.}
\tag{31}
$$
这是第二条真实高源相容，来自完整P4/N4，而不是重报前篇N4的差关系。
本篇不预称它和旧必要曲线独立、有限或已排空；
是否有后继依赖必须按实际原组合判断。

## 10. ell付款后的准确尺度解释和所有零头

整个ell0已由4eee7的原五源常数链排空，
故ell只在本J内付为单位。
结合(6)的实际误差平方，
$\mathsf E$ 也能在本J支付：
取 $u_\ell(z\ell)=1+e_\ell^0$，则
$$
\mathsf E\,
t\tau_*u_\ell(1+\varepsilon_\ell u_\ell)-1
=e_\ell^0(1+\varepsilon_\ell u_\ell)
-\varepsilon_\ell^2u_\ell^2\in J.
\tag{32}
$$
这一步保epsell，未把nu0等式当成整个J的精确式。

因此精确nu0像的尺度可写
$$
\tau_*=\frac{z\ell}{t\mathsf E},
$$
整个J仍保(6)/(32)的nil费用。
不能裸设κ1或选择lambda平方根。
(29)–(30)本身只乘E，故即使按前置发表顺序暂未接(32)，
其必要来源仍完整成立。

式(14)/(15)只给两头共同cover。
$\mathsf J_4=0$、$S_4=0$、$H_4=0$ 的各个实际面均保；
没有任一个被未经付款删除。
本文也未把归一纯A函数的必要零面当作实际物理解。

## 11. 从nu0展示返回完整原普通理想

定义单个有限差算子
$$
\partial_\nu^0\left(\sum_{j=0}^NH_j\nu^j\right)
=\sum_{j=1}^NH_j\nu^{j-1}.
$$
操作数固定为：

- 原完整P4(20)与原完整N4；
- 原D、d、F、trace及真实T0至T4；
- 实际GA及其 $\operatorname{adj}(G_A)/(2p^3)$；
- 实际W4 germ和(16)投影；
- (23)–(30)中的每个实际乘法及已付inverse。

GA的唯一分母 $2p^3$ 在取nu差前已付款，
因此没有未说明的nu分母或无穷展开。
实际 $\mathcal C_{P4}$ 可字面写成
$$
C_I+\nu C_\nu,\qquad C_I\in J,
$$
其普通平方返回是
$$
\mathcal C_{P4}^2
=C_I(\mathcal C_{P4}+\nu C_\nu)+\nu^2C_\nu^2.
\tag{33}
$$
这里 $C_I,C_\nu$ 由上述完整有限操作数及差商定义，不只给规则名。

原五恢复差全部沿994263保：
b源P0、C源E0、ell源N0、r−tw+snu源P1、w−omega nu源E1；
D/F/trace/曲率所有参数一起变动。
任意幂、乘法与已付逆分别用字面有限差回填。
$\mathsf N,\rho_A,\Delta_Z$ 和Gram的逆必须接其原普通见证；
本文新增共同cover不提供未知单头逆。

u规范仅同Gram除u，P/N以及高系数乘 $u^{-3}$、mean乘 $u^{-2}$，
κtrace不变。
$\nu^2=\nu_{\rm raw}^2/u^2$，m0保mraw标签，
所有B/C无穷远通过实际相对向量保留。
最终(14)、(31)、(32)均仅属(1)范围。
没有注册或执行新FIRST；全X0、m0及整个311仍未由本篇宣布完成。
