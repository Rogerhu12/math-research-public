# R150：311零首均值整nu平方零面由真实P5/N5及六列dual普通排除

日期：2026-12-01（UTC）。会话 Astra-ISP-8542378f-20261127。  
作者：stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。

本篇全为纯手推导。数学程序/import/AST/pilot/FIRST均为0。
不调用、重播或续算任何已有数学入口。
原T1始终保留，不从五列正交推出物理向量为零。

## 1. 精确结论、原环与依赖

令I是原rank H5、全单位3+1+1图的完整ordinary来源理想。
它包含全部十六最高、十一二阶、整个mean和其它原物理约束。
本篇证明
$$
\boxed{1\in J:=I+(m_{\rm raw},\nu_{\rm raw}^2).}
\tag{1}
$$
因此，在整个原 $m_{\rm raw}=0$ 面，nu_raw有普通逆。
这不是整个m0、311或ISP已经排空。

用原已付u作同Gram除法，规范u1、v=t；
P/N及高系数同乘 $u^{-3}$，mean同乘 $u^{-2}$，
trace的kappa不变。
$m=m_{\rm raw}/u$、$\nu=\nu_{\rm raw}/u$。
证明先在 $m=0$ 内写出全部字面身份，
最后保mraw、nu_raw的普通来源和平方厚度。

所用既有完整来源为：

- e75f291baea3e8b5fa317966a8672289845d81d4：原Frobenius、完整D、P/N/mean与全高来源；
- 994263f4d08b47b2a48acc3e1e13472f66a1d5e1：m0五恢复及所有真实差；
- 8d8ec465adb7fe92f65c5e0b32361831dd6a01af：仅在J中的kB普通单位；
- 7128371e5f4266d6f7e36e9ed848e8644514c1ce：N3/P3的原g向量、
  实际第六列和Omega的完整普通逆；
- 303ee02c675847995792a0c174d2312b88bd181c：同一固定K、曲线及真实germ。

(mraw,praw)共同面原排除及整个u/v付款仍沿上述论文列明的旧证书。
本篇不使用新P4/N4相容、ell0排除、pureA必要多项式或E单头付款；
所以第五阶闭链与这些独立结论无循环。

在m0图，$p,\kappa,b,c,t,z,V$ 的旧逆已付，其中
$$
z=\kappa p=-b-ct,\qquad
V=-\frac{b+ct^2}{2}.
\tag{2}
$$
J中的k单位记为
$$
k=B-F+V+\frac z2+\frac{ct\ell}{2}.
\tag{3}
$$
不反F、ell、任何新高阶Gram系数或未知根。

## 2. 原D、真正P/N和第五系数的来源

原代数和trace为
$$
\mathcal A=R[\epsilon]/(\epsilon^3)\times R\times R,\qquad
\tau Z=aZ_0+\kappa Z_2+bZ_B+cZ_C,\quad a+b+c=1.
$$
实际五行仍为
$$
\begin{aligned}
T_0&=(p\epsilon^2;1;t),\\
T_1&=(-2p\epsilon+q\epsilon^2;w;r),\\
T_2&=(p+q\epsilon+s_A\epsilon^2;h_A;j_A),\\
T_B&=(1+w\epsilon+h_A\epsilon^2;0;\ell),\\
T_C&=(t+r\epsilon+j_A\epsilon^2;\ell;0).
\end{aligned}
\tag{4}
$$
这里$s_A$是原Gram的A2,A2系数；另写 $S_A=\kappa^2s_A$。
完整算子为
$$
DZ=(aZ_0+\kappa Z_2)T_0+\kappa Z_1T_1+\kappa Z_0T_2
+bZ_BT_B+cZ_CT_C.
$$
$d=D1$、$F=\tau d/2$ 全随原参数变动，不冻结D或trace。

原形式准确为
$$
P(Z)=\frac12\tau Z^3-\frac32(\tau Z)(\tau Z^2)+(\tau Z)^3,
$$
$$
N(Z)=\frac12\tau[(d-F)Z^2]-(\tau Z)\tau(dZ)
+F(\tau Z)^2+\frac14\tau(ZDZ),
$$
$$
B_N(X,Y)=\tau[(d-F)XY]-(\tau X)\tau(dY)-(\tau Y)\tau(dX)
+2F(\tau X)(\tau Y)+\frac12\tau(XDY).
\tag{5}
$$
BN是N的完整二次polar，故$DN(X)[Y]=B_N(X,Y)$。

令$W_i$为原物理曲线在A处同一germ的divided Taylor列，
$T_i$为它对活动五列的真实评价。
高源定义为
$$
P_j=[T^j]P\left(\sum_{i\ge0}T_iT^i\right),\qquad
N_j=[T^j]N\left(\sum_{i\ge0}T_iT^i\right).
\tag{6}
$$
本篇用j3和j5。它们来自原全部最高/二阶式；
不是因为支撑为三重，就把第三或第五个原系数自动删掉。
若换原局部参数或乘实际germ单位，(6)由有限Taylor三角变换
返回原最高/二阶系数，乘子是该同一germ的实际系数。

## 3. 五恢复与旧N星的全部配对费用

994263给出的前五步完整差为
$$
b+ct^3=2P_0,\qquad
C-C_*=\frac{(1-2B)(b+ct^3)-E_0}{2ct},
$$
$$
C_*=t^2B-\frac{t(t-1)}2.
$$
在这前两步的准确像，
$$
\ell_*=\frac{t-1}{ct^2}\left(F-z+tB-\frac t2\right),\qquad
2N_0=-c^2t^4(\ell-\ell_*).
$$
在前三恢复像，
$$
\varepsilon_P=r-tw+(t-1)\nu=\frac{2P_1}{3ct^2},
$$
$$
w-\omega\nu=-\frac{E_1}{2V}+\frac{c(t-C)}V\varepsilon_P,\qquad
\omega=\frac{2F+3z/2+2VB}{V}.
\tag{7}
$$
所以在
$$
K_0:=I+(m_{\rm raw},\nu_{\rm raw})
$$
中，q,w,r均有明确普通来源；
$q=(\nu-bw-cr)/\kappa$ 保全。
每步前面尚未替换的费用沿有限差商返回，
不能在原公式里只换某一坐标而不换D、d、F。

为避免与固定核矩阵K混淆，后文只用$K_0$表示这个理想。
它含J，但没有把nu0和nu平方零的普通商等同。

原自零核 $K_\sigma(W(T),W(T))=0$ 给完整高行
$$
\begin{aligned}
T_3&=(-q+a_{13}\epsilon+a_{23}\epsilon^2;u_3;v_3),\\
T_4&=(-a_{13}-s_A/2+a_{14}\epsilon+a_{24}\epsilon^2;u_4;v_4),\\
T_5&=(-a_{14}-a_{23}+a_{15}\epsilon+a_{25}\epsilon^2;u_5;v_5).
\end{aligned}
\tag{8}
$$
特别T5常数是第5个真实自配对系数：
$$
K_\sigma(W_0,W_5)+K_\sigma(W_1,W_4)+K_\sigma(W_2,W_3)=0.
\tag{9}
$$

置
$$
c_3=\frac{a_{13}}{2p},\qquad
N_*=W_3-u_3W_0+c_3W_1.
$$
其Frobenius行恰为
$$
H_3:=T_3-u_3T_0+c_3T_1
=(-q+g_2\epsilon^2;g_B;g_C),
$$
$$
g_0=-q,\quad g_1=0,\quad
g_2=a_{23}-pu_3+c_3q,\quad
g_B=c_3w,\quad g_C=v_3-tu_3+c_3r.
\tag{10}
$$
7128371由完整原N3/P3给
$$
g_i\in K_0
$$
且每个都有原标签加nu倍数的字面表示。
不是仅在闭点上为零。
写
$$
\delta_a=a_{23}-pu_3=g_2-c_3q,\qquad
\delta_3=v_3-tu_3=g_C-c_3r;
\tag{11}
$$
所以两者亦有完整$K_0$来源。

可以在$q=w=r=0$中直接核旧接口：
$$
P_3=3\kappa V\delta_a+3u_3P_0+c_C\delta_3,
$$
$$
N_3=-\frac{bk}{t}\delta_3+\frac{E_0}{2}\tau T_3+\frac{2N_0v_3}{t},
\qquad c_C=\frac32c(t^2+2V).
\tag{12}
$$
原q/w/r费用全由(7)、(10)保，不反nu。

## 4. W5的实际前三Gram投影

实际前三Gram为
$$
G_A=
\begin{pmatrix}
0&0&p\\0&-2p&q\\p&q&s_A
\end{pmatrix},\qquad \det G_A=2p^3.
$$
以原p付款，定义完整实际系数
$$
\pi=G_A^{-1}
\begin{pmatrix}-a_{14}-a_{23}\\a_{15}\\a_{25}\end{pmatrix},
\qquad
Y_5=W_5-\pi_0W_0-\pi_1W_1-\pi_2W_2.
\tag{13}
$$
这是真实K_sigma投影，对q不取商。
逐行即
$$
\boxed{\pi_2=-\frac{a_{14}+a_{23}}p},\qquad
\pi_1=\frac{q\pi_2-a_{15}}{2p},\qquad
\pi_0=\frac{a_{25}-q\pi_1-s_A\pi_2}{p}.
\tag{14}
$$
因此其Frobenius行恰为
$$
Y=(0;R_B;R_C),\qquad
R_B=K_\sigma(Y_5,W_B),\quad R_C=K_\sigma(Y_5,W_C).
\tag{15}
$$
没有把原W5或Y5物理向量视作自由变量。

关键原常数费由(14)字面给
$$
\boxed{a_{14}+p(\pi_2+u_3)=-\delta_a.}
\tag{16}
$$
必须保delta_a；它是原来源，不是未取商的字面零。

## 5. 完整P5：T1保留后的精确费用

原三次的第五系数完整为
$$
\begin{aligned}
P_5={}&DP(T_0)[T_5]+D^2P(T_0)[T_1,T_4]
+D^2P(T_0)[T_2,T_3]\\
&+\frac12D^3P[T_1,T_1,T_3]
+\frac12D^3P[T_1,T_2,T_2].
\end{aligned}
\tag{17}
$$
定义下面具有全部实际操作数的费用：
$$
\begin{aligned}
\mathcal E_P={}&
D^2P(T_0)[T_2,H_3]+\frac12D^3P[T_1,T_1,H_3]\\
&+D^2P(T_0)[T_1,T_4-c_3T_2]\\
&-\frac{\pi_2+u_3}{2}D^2P(T_0)[T_1,T_1]
-3c_3P(T_1)+\frac12D^3P[T_1,T_2,T_2].
\end{aligned}
\tag{18}
$$
利用 $T_3=u_3T_0-c_3T_1+H_3$、
三次齐次Euler及
$P_2=DP(T_0)[T_2]+D^2P(T_0)[T_1,T_1]/2$，
逐项得到**未取nu商**的精确身份
$$
\boxed{
P_5=DP(T_0)[Y]+3\pi_0P_0+\pi_1P_1
+(\pi_2+2u_3)P_2+\mathcal E_P.}
\tag{19}
$$

这里不是删除T1。
在$q=w=r=0$的坐标像，
$$
T_1=-2p\epsilon,\qquad
T_0T_1=0,\quad \tau T_0=\tau T_1=0,
$$
$$
T_2=p+s_A\epsilon^2+\text{两个真实simple分量}.
$$
于是对任意实际H，
$$
D^2P(T_0)[T_1,H]=0,\qquad
P(T_1)=0,\qquad D^3P[T_1,T_2,T_2]=0.
\tag{20}
$$
(18)第一行线性含H3，其余项按(20)在$(q,w,r)$；
故
$$
\mathcal E_P\in K_0.
\tag{21}
$$
这个返回保留了所有非零T1参与的polar。

例如在该像且 $H_3=(\delta_a\epsilon^2;0;\delta_3)$ 时，
令 $M_2=2F-bB-cC$、$H_B=\kappa h_A$、$H_C=\kappa j_A$，
则第一行准确为
$$
-3(3z^2+bH_B+ctH_C)\delta_a
+\frac{3c}{\kappa}
\{t(H_C-M_2)-(3z^2+bH_B+ctH_C)\}\delta_3.
\tag{22}
$$
(22)只作显示核对；原返回用(18)的完整polar及实际D/trace。

## 6. 完整N5及不能遗漏的delta_a项

原二次的第五系数是
$$
N_5=B_N(T_0,T_5)+B_N(T_1,T_4)+B_N(T_2,T_3).
\tag{23}
$$
定义
$$
\boxed{
\mathcal E_N=B_N(T_2,H_3)+B_N(T_1,T_4-c_3T_2)
-(\pi_2+u_3)N(T_1).}
\tag{24}
$$
直接代入(13)和$T_3=u_3T_0-c_3T_1+H_3$，
并保 $N_2=B_N(T_0,T_2)+N(T_1)$，给出完整身份
$$
\boxed{
N_5=DN(T_0)[Y]+2\pi_0N_0+\pi_1N_1
+(\pi_2+u_3)N_2+\mathcal E_N.}
\tag{25}
$$

在$q=w=r=0$图，使用完整D可逐项得到
$$
N(T_1)=-\frac{2z^2(F+z)}{\kappa},\qquad
B_N(T_1,H)=2z(F+z)H_1
\tag{26}
$$
（$H_1$是H的epsilon系数）。
故$B_N(T_1,T_2)=0$、
$B_N(T_1,T_4)=2z(F+z)a_{14}$。
结合**精确**(16)，
$$
\mathcal E_N=B_N(T_2,H_3)-2z(F+z)\delta_a
\quad\pmod{(q,w,r)}.
\tag{27}
$$
特别不是把该常数余项直接宣布为0。

更具体的完整剩余操作数为
$$
\begin{aligned}
\mathcal R_N={}&
\{B_N(T_1,T_4)-2z(F+z)a_{14}\}
-c_3B_N(T_1,T_2)\\
&-(\pi_2+u_3)\{N(T_1)+2z^2(F+z)/\kappa\}.
\end{aligned}
\tag{28}
$$
所以
$$
\mathcal E_N=B_N(T_2,H_3)-2z(F+z)\delta_a+\mathcal R_N,
\qquad \mathcal R_N\in(q,w,r).
\tag{29}
$$
H3、delta_a及q/w/r的普通来源已明确，因此
$$
\boxed{\mathcal E_N\in K_0.}
\tag{30}
$$

为核完整D而非冻结N，仍在q/w/r0像令
$$
U_2=zM_2+bBH_B+cCH_C,\qquad
R_{02}=z^2+bH_B+ctH_C,
$$
$$
R_C^{\rm tr}=azt+tS_A+zH_C+bH_B\ell.
$$
则
$$
\begin{aligned}
B_N(T_2,\epsilon^2)&=-Fz-U_2+2FM_2+R_{02}/2,\\
B_N(T_2,1_C)&=\frac c\kappa
\{(C-F)H_C-M_2C-U_2+2FM_2+R_C^{\rm tr}/2\}.
\end{aligned}
\tag{31}
$$
它们给(27)中H3两项的全部显示系数；
原费用始终用(5)、(24)、(28)的实际算子。

## 7. 两simple配对的完整原返回，不反新行列式

置
$$
\Pi=P_5-3\pi_0P_0-\pi_1P_1-(\pi_2+2u_3)P_2-\mathcal E_P,
$$
$$
\Theta_0=N_5-2\pi_0N_0-\pi_1N_1-(\pi_2+u_3)N_2-\mathcal E_N.
\tag{32}
$$
它们都属于K0，并分别精确等于$DP(T_0)[Y]$、$DN(T_0)[Y]$。

令
$$
c_B=\frac32b(1+2V),\qquad c_C=\frac32c(t^2+2V).
$$
完整m0原梯度给
$$
\Pi=c_BR_B+c_CR_C,
$$
$$
\Theta_0=bk(R_B-R_C/t)
+\frac{E_0}{2}(bR_B+cR_C)+\frac{2N_0R_C}{t}.
\tag{33}
$$
特别E0和N0费用都保留。定义
$$
\Theta=\Theta_0-\frac{E_0}{2}(bR_B+cR_C)-\frac{2N_0R_C}{t}.
$$
于是$\Theta\in K_0$，字面$\Theta=bk(R_B-R_C/t)$。

原P0还给
$$
c_B+tc_C=-3Vz+3P_0.
$$
不用倒$-3Vz+3P_0$，直接正乘得到
$$
\boxed{
3bkVz\,R_B=-bk\Pi-tc_C\Theta+3bkP_0R_B,}
$$
$$
\boxed{
3bkVz\,R_C=-bkt\Pi+tc_B\Theta+3bkP_0R_C.}
\tag{34}
$$
$3bkVz$的每个因子均已在正确原范围付款。
右端包含的RB/RC只是原多项式乘子，不构成求逆或循环。
因此两配对有完整普通返回
$$
R_B,\ R_C\in K_0.
\tag{35}
$$

## 8. 原六列、Omega见证与一次实际法向修正

记活动五列Gram为G5，g按(10)的顺序取
$(g_0,g_1,g_2,g_B,g_C)$。
7128371已经给出完整原六列
$$
\mathsf V_6=(W_0,W_1,W_2,W_3,W_B,W_C)
$$
及真实单位
$$
\Delta_6=\sigma^6\det K\,(\det\mathsf V_6)^2.
$$
把W3改成N*是行列式1的原三角变换。
写
$$
\Omega=K_\sigma(N_*,N_*),\qquad
Q_g=g^t\operatorname{adj}(G_5)g.
$$
整环恒等式为
$$
\Delta_6=\Omega\det G_5-Q_g.
\tag{36}
$$
因为每个 $g_i=A_i+\nu B_i$ 的实际$A_i$属于$I+(m_{\rm raw})$，
$Q_g$的所有逐项乘积在J；不只在nu0约化像为0。

取旧实际见证 $d_6\Delta_6=1+E_6$，令
$$
\omega_\Omega=d_6\det G_5,\qquad
\varepsilon_\Omega=\Omega\omega_\Omega-1
=E_6+d_6Q_g\in J.
\tag{37}
$$
本篇不必另引一个没有操作数的Omega逆。

对实际Y5，置
$$
a_5=K_\sigma(N_*,Y_5),\qquad
\theta_5=\omega_\Omega a_5,\qquad
Z_5=Y_5-\theta_5N_*.
\tag{38}
$$
使用六列
$$
\mathsf B=(W_0,W_1,W_2,N_*,W_B,W_C),
$$
其六配对**全部字面**为
$$
\begin{array}{c|c}
\text{列}&K_\sigma(\text{列},Z_5)\\ \hline
W_0&-\theta_5g_0\\
W_1&-\theta_5g_1\\
W_2&-\theta_5g_2\\
N_*&-a_5\varepsilon_\Omega\\
W_B&R_B-\theta_5g_B\\
W_C&R_C-\theta_5g_C .
\end{array}
\tag{39}
$$
所以六行全在K0，且每行的所有原费用已列明。
这里W2项是实际$g_2$，绝不是先把它当字面0。
从来没有只用五行正交就推出Z5为零。

## 9. 六列dual给出实际ordinary常数1

p的原曲率付款使A在有限图；
这只是7128371已完成的同原chart覆盖，不删除simple无穷远。
写原同一germ
$$
W(T)=\gamma(T)V(A(T)),\qquad
A(T)=A+\lambda T+\cdots,\quad \gamma(0)=\gamma_A.
$$
$\gamma_A,\lambda$都是原单位。
取字面协向量
$$
\chi_5=(-A^5,5A^4,-10A^3,10A^2,-5A,1).
\tag{40}
$$
对 $V_i=V^{(i)}(A)/i!$ 有$\chi_5(V_i)=\delta_{i5}$。
因此对实际germ而非选定高jet，
$$
\chi_5(W_i)=0\ (i<5),\qquad
\chi_5(W_5)=\gamma_A\lambda^5.
$$
N*只在W0至W3张成的子模内，所以
$$
\boxed{\chi_5(Z_5)=\gamma_A\lambda^5.}
\tag{41}
$$
此值是旧单位，未反任何高阶Gram头。

六列B的行列式等于原V6。
在B/C有限图，它有原confluent Vandermonde表达
$$
\det\mathsf B=
\gamma_A^4\lambda^6\gamma_B\gamma_C
(B-A)^4(C-A)^4(C-B).
\tag{42}
$$
在齐次primitive代表 $(X_B:Y_B),(X_C:Y_C)$ 中，
用
$$
\ell_A(P)=X_P-AY_P,\qquad
\langle B,C\rangle=X_CY_B-X_BY_C
$$
替换三个差；它们皆为原不同支撑的单位。
式(42)于是完整保B或C在无穷远，未选择有限simple根。

定义每一列真实dual
$$
D_j=(\sigma K)^{-1}\operatorname{adj}(\mathsf B)^t e_j/
\det\mathsf B,\qquad j=0,1,2,*,B,C.
\tag{43}
$$
这是固定常数K逆、实际六列和已付原尺度的有限表达。
它满足完整$K_\sigma(\mathsf B_i,D_j)=\delta_{ij}$。
由(39)、(41)得到**字面的完整ordinary1**：
$$
\begin{aligned}
1=\frac1{\gamma_A\lambda^5}\Big[
&-\theta_5\{
\chi_5(D_0)g_0+\chi_5(D_1)g_1+\chi_5(D_2)g_2\\
&\hspace{24mm}+\chi_5(D_B)g_B+\chi_5(D_C)g_C\}\\
&-a_5\varepsilon_\Omega\chi_5(D_*)
+\chi_5(D_B)R_B+\chi_5(D_C)R_C
\Big].
\end{aligned}
\tag{44}
$$
(34)、(37)、(7)、(10)、(18)、(24)、(28)
把每项明确回到同一原I、mraw和nu_raw。
没有只给矩阵秩结论，也没有未指明操作数的“存在乘子”。

## 10. 全恢复费用、inverse和nu平方厚度

为使(21)/(29)的$(q,w,r)$费用可逐项复原，
对任意所列实际多项式R固定
$$
\begin{aligned}
R-R|_{q=w=r=0}={}&
q\,\frac{R(q,w,r)-R(0,w,r)}q\\
&+w\,\frac{R(0,w,r)-R(0,0,r)}w\\
&+r\,\frac{R(0,0,r)-R(0,0,0)}r.
\end{aligned}
\tag{45}
$$
三个商均是字面的有限多项式差商，
不是对q/w/r作反演。
操作数是(18)后四项、(28)、原D/d/F/trace、
(4)、(8)及(13)的实际矩阵表达。
其唯一Gram分母来自$2p^3$和已经列明的旧单位。
所以这一步没有无穷展开或未付新头。

未取m0时采用实际坐标
$$
p=\frac{m-b-ct}{\kappa},\qquad
d_2=\frac{2F-am-bB-cC}{\kappa},\qquad
s_A=\frac{d_2-ap-bh_A-cj_A}{\kappa}.
$$
所以首个 $m\longmapsto0$ 费用也是字面的有限m差商；
D、d、F随这些真实表达式一起回填，trace权不改变。
这给原mraw标签，不是先只取约化再声称两个环相同。

按(7)的五步顺序，所有b/C/ell/r/w恢复用同一个有限差商规则，
原D、d、F、a、z、V及依赖的高系数全部随动。
逆元差使用
$$
u^{-1}-v^{-1}=-(u-v)u^{-1}v^{-1}
\tag{46}
$$
并把两个原inverse操作数保留。
这里所有需要的旧逆都已有对应原ordinary见证；
k和Omega等条件逆只在J范围接回，不迁入一般m0假设。

更明确地，若先在这些已付因子的局部化中读(44)，
将有限总分母正乘为D，所得D的原来源全部保。
每个旧因子$u_i$取已刊见证$v_i u_i=1+e_i$、$e_i\in J$；
对D的实际幂使用有限几何和
$$
(v_iu_i)^n-1=e_i\sum_{j=0}^{n-1}(v_iu_i)^j
$$
和有限乘积差，得真实见证$v_DD=1+e_D$，$e_D\in J$。
把它代回(44)即可去掉辅助局部化。
这里D是(7)、(13)、(34)、(37)、(43)、(44)的实际有限分母乘积，
不含任何新根或未知首项。

因此(44)返回原环的某个准确有限身份
$$
1=A+\nu_{\rm raw}R,\qquad A\in I+(m_{\rm raw}),
\tag{47}
$$
A与R由上述实际操作数组合并收集原标签定义。
最后不取约化或平方自由，而用字面
$$
\boxed{
1=A(2-A)+\nu_{\rm raw}^2R^2.}
\tag{48}
$$
这就证明(1)，保整个nu平方零厚度和所有允许的参数零纤维。

(48)也给整个原mraw0图的普通nu逆：
$$
\nu_{\rm raw}\,(\nu_{\rm raw}R^2)
=1-A(2-A)\quad\pmod{I+(m_{\rm raw})}.
\tag{49}
$$
这条新付款只涉及nu；
本篇中为了闭J使用的k、ell、pureA等条件单位没有因此自动迁移。
事实上本证明不需要ell或pureA单位。

## 11. 准确终点

本篇整排的是$m_{\rm raw}=0,\nu_{\rm raw}^2=0$原面，
等价地排其已付kappa下$X=\kappa\nu^2=0$整面。
它使用真实P5/N5、完整非零T1极式、原N3/P3误差和第六个实际列，
没有以Gram零行偷换物理向量为零。

新的nu单位可以接m0剩余原N1与P2；
整m0及一般311仍需原证，不能由本篇单独宣布完成。
无需再沿本X0分支准备数学执行或重跑旧目标。
