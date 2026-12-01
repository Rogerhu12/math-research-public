# R150：311等基边另一奇因子图中两个simple-mean的D头共同零面普通排除

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-12-01（UTC）。  
完整纯证明；零研究数学程序、导入、AST、pilot及执行。没有新FIRST输入或计算。

## 1. 准确原图与新结论

在原rank H5、全单位 $3A+B+C$、等基边 $u=v$ 图工作。
共同基边按同一原Gram整体单位尺度规范为 $u=v=1$，
保实际固定K、真实三个A-jet和两个simple点。
记
$$
g=3m-1,\qquad h=2m-1,\qquad e=m-1,\qquad
\delta=w-r,\qquad D=\kappa\delta^2.
\tag{1}
$$
本篇使用[第4150条](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-equal-base-edges-other-odd-factor-whole-face-nine-original-linear-D-sources-and-free-quadratic-recovery.md)
的完整原九行，canonical
**aa6cb1d3a193bae20638d01aa68cb7180ba65663**。
准确条件为
$$
\Psi=g\ell(c-b)-2e^2(B-C)=0,\qquad
\eta=(c-b)/n,\qquad L=\Lambda/(2z^2).
\tag{2}
$$
原 $m,g,h,e,n,z,\kappa,b,c$ 及 $1\pm\eta$ 均沿该图已付单位。
第4149条另已付实际 $\ell,\Lambda,L$；
下面的证明并不需要反L、delta或D。
没有使用eta0有限核心，更没有假设eta已经在一般图为单位。

置
$$
\theta=\eta(1-2L),\quad
w_0=(1+\theta)/2,\quad r_0=(\theta-1)/2,\quad
\nu_0=-mL\eta.
$$
两个真实mean的D系数是
$$
H_B=w_0(w_0-2\nu_0),\qquad
H_C=r_0(r_0-2\nu_0),
$$
$$
E_B=A_{EB}+DH_B,\qquad E_C=A_{EC}+DH_C.
\tag{3}
$$
本篇新结论为
$$
\boxed{1\in(I_{\Psi},H_B,H_C).}
\tag{4}
$$
其中 $I_\Psi$ 是同一个原全部P/N/mean及实际定义的理想，附加(2)。
(4)给两张真正的mean-D头开覆盖；
它不付 $H_B$ 或 $H_C$ 中任一个单头，也不声明整个Psi图排空。

在已刊九行及已完成eta0纯稿中，
没有把(3)共同零面预先删去或付成单位。
本篇只使用这一准确未付款的共同头面，
不重复九行一般恢复或eta0结果。

## 2. 共同头面的精确恢复与平方关系

以下先在九行的真实恢复坐标内写恒等式；
第7节把全部原误差乘回。

令
$$
d_H=H_B-H_C=\theta-2\nu_0=\eta(1+2eL),
\qquad
\epsilon_\theta=\theta^2-1.
$$
由 $w_0-r_0=1$ 有字面
$$
\boxed{
\epsilon_\theta=-4H_B+4w_0d_H.}
\tag{5}
$$
因此 $\epsilon_\theta$ 属于共同头理想，没有取根号。

定义一个不增加局部化的普通逆候选
$$
i_\eta=\eta(1-2L)^2.
$$
它满足
$$
\eta i_\eta=\theta^2=1+\epsilon_\theta.
\tag{6}
$$
所以eta只在当前共同头商内被付款。
在整个Psi图未把eta反演。

令
$$
L_*=-\frac1{2e},\qquad \delta_L=L-L_*.
$$
完整差是
$$
\boxed{
2e\,\delta_L=i_\eta d_H-(1+2eL)\epsilon_\theta.}
\tag{7}
$$
这里e为旧单位。
再由 $\theta=\eta(m/e-2\delta_L)$ 得
$$
\eta-\frac e m\theta=\frac{2e}{m}\eta\delta_L.
\tag{8}
$$
故在 $\theta=1$ 子面，准确
$$
\eta_*=\frac em,\qquad
\delta_\eta:=\eta-\eta_*
=\frac e m(\theta-1)+\frac{2e}{m}\eta\delta_L.
\tag{9}
$$
(7)(9)给全部恢复误差，不是只在两个约化点上取值。
星值支持
$$
1-\eta_*=1/m,\qquad 1+\eta_*=h/m
$$
均只由原m/h单位支付。

## 3. theta=1子面的全部实际坐标

代 $L=L_*,\eta=e/m$ 到同一九行模型，得
$$
n=\frac{2m^3}{g},\quad a=1-n,\quad
b=\frac{m^2}{g},\quad c=\frac{m^2h}{g},
\quad
z=-\frac{mhe}{g},\quad V=\frac{m^2h}{g},
$$
$$
\boxed{
B=-\frac{3e}{2},\qquad C=\frac{m+1}{2},\qquad
\ell=-\frac{he}{m^2},}
$$
$$
F=-\frac{m(m^2-4m+1)}{2g},\quad
M=\frac{m^2(m^2-m+1)}g,\quad
\Lambda=-\frac{m^2h^2e}{g^2},\quad
d_t=2F-am-M=\frac{m^4}{g},
$$
$$
w_0=1,\quad r_0=0,\quad \nu_0=1/2,\quad q_0=\frac z{2m}.
\tag{10}
$$
特别，原实际一次量仍为
$$
w=\delta,\qquad r=0,\qquad
\nu=\delta/2,\qquad q=\frac{z\delta}{2m\kappa}.
\tag{11}
$$
delta完全保留，不将其设0，也不借它的后来单位。

为了明确同一原N/mean来源，
令
$$
H_B^\circ=B-a-c\ell,\quad H_C^\circ=C-a-b\ell,\quad
H_t=bH_B^\circ+cH_C^\circ,\quad S_t=d_t-az-H_t.
$$
实际
$$
p=z/\kappa,\quad h_{\rm G}=H_B^\circ/\kappa,\quad
j=H_C^\circ/\kappa,\quad s=S_t/\kappa^2,
$$
$$
\begin{aligned}
T_0&=(p\epsilon^2;1;1),\\
T_1&=(-2p\epsilon+q\epsilon^2;\delta;0),\\
T_2&=(p+q\epsilon+s\epsilon^2;h_{\rm G};j),\\
T_B&=(1+\delta\epsilon+h_{\rm G}\epsilon^2;0;\ell),\\
T_C&=(1+j\epsilon^2;\ell;0).
\end{aligned}
\tag{12}
$$
trace始终是 $\tau=(a,0,\kappa;b;c)$，
完整算子为
$$
\mathcal D(Y)=aY_0T_0+
\kappa(Y_0T_2+Y_1T_1+Y_2T_0)+bY_BT_B+cY_CT_C.
\tag{13}
$$
$D=\kappa\delta^2$ 任意，完整 $\nu,q$ 未丢弃。
C节点没有epsilon一次项，
并且原4150的两个准确D系数均为零：
$$
B_{PC}=\frac32(1-C)r_0^2=0,\qquad
B_{EC}=r_0(r_0-2\nu_0)=0.
\tag{14}
$$
所以本支的 $P_C,E_C$ 全部等于以下实际常项，不是只取它们的D0值。

## 4. 两个完整原源的五次与八次

C节点的完整公式为
$$
2P_C=
2C^3-6C^2+3(1+a)C-2a+
b\ell(\ell^2-3-3C\ell+6C),
$$
$$
E_C=
-2C^2+(4F-2e)C+ah+2M-4F+
b\ell(\ell+2e-2B).
\tag{15}
$$
第二式是完整mean，包含原 $(Dd)_C$ 的全部交项。
它来自(12)(13)，或者直接来自4150已经完整核过的原行。

用(10)中 $b\ell=-he/g$，有
$$
2P_C=\frac{e^3}{4}-m^3
-\frac{he}{g}
\left(\frac{h^2e^2}{m^4}
+\frac{3(m+1)he}{2m^2}+3m\right).
\tag{16}
$$
定义两个整数多项式
$$
E_5=-3m^5-11m^4+25m^3-21m^2+8m-2,
$$
$$
\begin{aligned}
P_8={}&gm^4(e^3-4m^3)-4h^3e^3\\
&-6m^2(m+1)h^2e^2-12m^5he .
\end{aligned}
\tag{17}
$$
完整比例是
$$
\boxed{
2gm^2E_C=hE_5,\qquad 8gm^4P_C=P_8.}
\tag{18}
$$
第一式展开为
$$
2gm^2E_C
=-6m^6-19m^5+61m^4-67m^3+37m^2-12m+2
=hE_5.
$$
因此没有通过除一个未知C值或未知F值恢复原源。
m/g/h的逆均是旧单位。
原度准确为 $\deg E_5=5,\deg P_8=8$，
首项分别为 $-3m^5,-9m^8$。

## 5. 保持全部次数的普通常数终端

仅为证明固定整数矩阵非退化，
在 $\mathbb F_5[m]$ 手算(17)的系数。
令
$$
\bar E=3\overline{E_5}
=m^5+2m^4+2m^2+4m+4,
$$
$$
\bar P=\overline{P_8}
=m^8+m^7+4m^6+2m^3+2m^2+m+1.
\tag{19}
$$
五次、八次的最高项都保持，未出现共同无穷根的度下降问题。

完整短除是
$$
\bar P=(m^3+4m^2+m+1)\bar E+R_4,
\qquad R_4=m^4+3m+2,
$$
$$
\bar E=(m+2)R_4+Q_2,\qquad Q_2=m(4m+1),
$$
$$
R_4-4(m^2+m+1)Q_2=4m+2,
\qquad
Q_2-(m+1)(4m+2)=3.
\tag{20}
$$
所有等式都在 $\mathbb F_5[m]$ 字面成立。
最后常数3非零，所以(19)互素。
这里没有运行一个有限域程序或把有限域零点枚举当证明。

固定13列
$$
E_5,mE_5,\ldots,m^7E_5,\quad
P_8,mP_8,\ldots,m^4P_8
\tag{21}
$$
按0至12次系数构成整数13×13 Sylvester矩阵 $\mathcal S_{13}$。
(19)(20)及最高次数保持说明
$$
d_{13}:=\det\mathcal S_{13}\ne0 .
$$
用 $\mathcal S_{13}\operatorname{adj}(\mathcal S_{13})e_0
=d_{13}e_0$ 得
$$
d_{13}=U(m)E_5+V(m)P_8,\qquad
U,V\in\mathbb Z[m],\quad \deg U\le7,\quad\deg V\le4.
\tag{22}
$$
接(18)，在同一旧单位Q环中
$$
\boxed{
1=\frac{2gm^2U}{h\,d_{13}}E_C+
\frac{8gm^4V}{d_{13}}P_C.}
\tag{23}
$$
它是整个theta1恢复商上的原普通单位证书，
包括所有允许m纤维的nil厚度和所有D/δ/κ纤维。
没有以一次必要gcd等于1代替原比例回返。

## 6. 真实交换、两支普通拼合与全厚度

原全部P/N/mean与真实K对交换两个simple点
$$
(b,B,w)\leftrightarrow(c,C,r)
$$
不变，且 $a,m,\kappa,L,F,z,D$ 不变。
坐标同时满足
$$
\eta\mapsto-\eta,\qquad
\delta\mapsto-\delta,\qquad
\theta\mapsto-\theta.
$$
因此w0/r0与nu0/q0的相应符号变化恰好恢复同一个实际
$\nu,q,T_0,T_1,T_2$，并交换 $T_B,T_C$。
没有把delta的符号变化漏掉，也没有搬另一个支撑分拆的单位。

交换(23)及第7节全部误差，给theta−1子面相同普通证书。
令
$$
J=I_\Psi+(H_B,H_C).
$$
由两份完整返回可写
$$
1=A_++(\theta-1)B_+,\qquad
1=A_-+(\theta+1)B_-,
\qquad A_\pm\in J.
$$
乘这两个字面身份，得
$$
\begin{aligned}
1={}&A_+A_-+A_+(\theta+1)B_-+A_-(\theta-1)B_+\\
&+(\theta^2-1)B_+B_- .
\end{aligned}
\tag{24}
$$
最后一项由(5)属于J，其余也在J。
这证明(4)，并同时保全部底环nil；
没有把 $\theta^2=1$ 只当两个约化点。

## 7. 共同头外的完整原误差

先按4150的原顺序保完整偶三低恢复、P1/E1、Psi恢复、
同一实际trace/算子/Gram和 $(m,L,\eta)$ 的定义。
所有原 $\delta_n^2,\delta_\nu,\mathcal E$、P/N/mean差均按该文回填，
没有在本篇重新省略它们。

当前新增的共同头费用已经由(5)(7)(9)显式给出。
对所有系数表达式，先替 $L\to L_*$，后替 $\eta\to e/m$，
只用有限差幂和已付逆差：
$$
X^r-X_*^r=(X-X_*)\sum_{j=0}^{r-1}X^{r-1-j}X_*^j,
$$
$$
AB-A_*B_*=(A-A_*)B+A_*(B-B_*),
\qquad
s^{-1}-s_*^{-1}=-(s-s_*)/(ss_*).
\tag{25}
$$
原 $1\pm\eta$ 与星值 $1/m,h/m$ 同时保旧逆证。
没有反 $\theta-1$、eta或新的norm；
(6)的eta逆只是共同头商中的显式普通候选，已保其误差。

尤其在尚未取theta1商时，完整PC/EC与恢复常项的差为
$$
P_C-P_C^*=
(A_{PC}-A_{PC}^*)+
\frac{3(1-C)}8(\theta-1)^2D,
$$
$$
E_C-E_C^*=
(A_{EC}-A_{EC}^*)+
D\left(\frac{(\theta-1)^2}{4}-\nu_0(\theta-1)\right).
\tag{26}
$$
星号只指同一(10)参数替换，D保持为实际 $\kappa\delta^2$。
两常项差按(25)由 $\delta_L,\delta_\eta$ 返回；
所有D费用与theta幂都完整保留。
所以(18)(23)在未恢复环的误差明确属于
$(I_\Psi,H_B,H_C,\theta-1)$，没有利用一个未付D逆。

再把(26)和(5)(7)(9)依次代入(22)(23)，即得第6节的 $A_+,B_+$；
交换给 $A_-,B_-$。
有限伴随的每个系数也随同这些差正乘返回。
(24)最终给原全部标签及两个头的实际普通证书。

原整体v规范按P/N三次、mean二次单位尺度乘回，
并保 $u-v$ 的定义差。
kappa从未被规范成1，真实K与支撑/germ尺度没有改变。
所有实际几何和未用高P/N系数继续留在原理想。

## 8. 完成范围与可用接口

结论严格是
$$
(I_\Psi,H_B,H_C)=(1).
$$
因此原Psi图由 $H_B\ne0$ 与 $H_C\ne0$ 两个实际mean-D头图普通覆盖。
在各图可用对应完整mean恢复D，并保另一个mean和所有其余原源。

这不把任一单头移成全局单位，也不提供一个自由的原物理解。
本篇没有排空整个Psi图、等基边图或一般311，
没有重跑已成/冻结目标，没有新增数学执行。
