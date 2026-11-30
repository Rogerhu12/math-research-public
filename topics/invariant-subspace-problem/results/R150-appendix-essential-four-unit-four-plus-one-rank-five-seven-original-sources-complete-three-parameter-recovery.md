# R150：全单位 4+1 的同源七原式与完整三参数恢复

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

**范围。** 本篇在原外均值 essential-four、rank H=5、准确支撑4A+B且A≠B、同一L在全部支撑为单位的原图中工作。旧普通证明已经排除原p=0和q=0，故本篇使用全图已付的κ,b,u,p,q及原x,3x−1,2x−1。新增的是：同一真实曲线的
$$
P_0,\ P_1,\ N_0,\ E_0,\ P_2,\ E_1,\ P_3
$$
给完整的旧单位头恢复，最后所有五列Gram条目由同一个(x,z,w)和原尺度κ,p,u表示。所有替换误差都有普通原标签；不取根、不逆a、不删除新的头面。

该恢复是原图的必要模型。剩余原mean、二阶、最高式、原物理位置与尺度、rank及essential条件仍须施加；本篇没有排空整个4+1，也未给任意三参数点赋予真实原位置。全文纯证明，数学程序执行0次。

## 1. 同一原Frobenius代数与物理五列

主定义引用：

[R150：rank H=5 全单位4+1的原基点配对、均值及双根边界单位](R150-appendix-essential-four-unit-four-plus-one-rank-five-base-pairing-mean-and-half-root-units.md)，原稿blob 7fe86788180ad10ff36db5a6dafe1a14afdb38f5，特别第1–2节、式(3)–(9)、第8节。

整个q0的普通排除引用[整q0原面排除](R150-appendix-essential-four-unit-four-plus-one-rank-five-entire-q-zero-original-exclusion.md)，原稿blob de6433c3a5e2dbc1493b7f6732651cb6115018dc。全图p单位引用[整p0原面排除](R150-appendix-essential-four-unit-four-plus-one-rank-five-entire-p-zero-original-exclusion.md)，准确blob d54a2463d86f0d5f70fb55c408776b718b6c73cd，实际已刊3934/main 51f1a6edaf65f29b6d2ccc5571343ae8e5955d29。两篇原全文均作为只读来源；不将旧q0面上的条件p逆当成全图付款。本篇的后继推导仅在这些真正已付单位之后开始。

原代数和trace为
$$
\mathcal A=\mathscr R[\epsilon]/(\epsilon^4)\times\mathscr R,\qquad
\tau(f_A,f_B)=a(f_A)_0+\kappa(f_A)_3+b f_B,
\quad a+b=1.
$$
这里κ,b为原Frobenius单位，a可以为0。用u记原u0，完整Gram是
$$
\mathsf G=
\begin{pmatrix}
0&0&p&q&u\\
0&-2p&-q&r&u_1\\
p&-q&s&t&u_2\\
q&r&t&v&u_3\\
u&u_1&u_2&u_3&0
\end{pmatrix}.
\tag{1}
$$
本篇r,s,t,v都是这个矩阵的原配对，特别t不表示局部曲线参数。

五行T0,T1,T2,T3,TB按主定义式(4)保持：
$$
\begin{aligned}
T_0&=(p\epsilon^2+q\epsilon^3,u),\\
T_1&=(-2p\epsilon-q\epsilon^2+r\epsilon^3,u_1),\\
T_2&=(p-q\epsilon+s\epsilon^2+t\epsilon^3,u_2),\\
T_3&=(q+r\epsilon+t\epsilon^2+v\epsilon^3,u_3),\\
T_B&=(u+u_1\epsilon+u_2\epsilon^2+u_3\epsilon^3,0).
\end{aligned}
$$
令
$$
\begin{aligned}
d_0&=\kappa q+bu,&d_1&=\kappa r+bu_1,\\
d_2&=ap+\kappa t+bu_2,&d_3&=aq+\kappa v+bu_3,\\
\delta&=au+\kappa u_3.
\end{aligned}
$$
则原d=D1和F精确为
$$
d_A=d_0+d_1\epsilon+d_2\epsilon^2+d_3\epsilon^3,\quad d_B=\delta,
$$
$$
F=a\kappa q+ab u+\frac{\kappa^2v}{2}+b\kappa u_3
=a\kappa q+b\delta+\frac{\kappa^2v}{2}.
\tag{2}
$$
完整原算子
$$
DZ=az_0T_0+\kappa(z_0T_3+z_1T_2+z_2T_1+z_3T_0)+bz_BT_B
$$
及原mean
$$
\mathcal E=aT_0^2+2\kappa T_0T_3+2\kappa T_1T_2+bT_B^2
-2Dd-2d^2+4Fd
$$
都不作删项。E0,E1等是这个完整元素的真实系数。

P与N保持
$$
P(Z)=\frac12\tau Z^3-\frac32\tau Z\,\tau Z^2+(\tau Z)^3,
$$
$$
N(Z)=\frac12\tau((d-F)Z^2)-\tau Z\,\tau(dZ)
+F(\tau Z)^2+\frac14\tau(ZDZ).
\tag{3}
$$
取实际局部曲线
$$
\Gamma(\zeta)=T_0+\zeta T_1+\zeta^2T_2+\zeta^3T_3+O(\zeta^4).
$$
Pj和Nj是P(Γ)、N(Γ)的真实系数，而不是任意Gram行的函数值。这里只用P0到P3及N0；高于三阶的物理行不影响它们。

## 2. P0的全误差、b恢复与三个合法有理量

定义
$$
x=\frac{\kappa q+bu}{u},\qquad
Q_b=x-b=\frac{\kappa q}{u},
$$
$$
f=2x^3-3bx+b=\frac{2P_0}{u^3},\qquad
A=x^2-\frac b2.
\tag{4}
$$
主稿已付x,3x−1,2x−1为单位。完整普通式
$$
f=2xA-b(2x-1)
$$
给
$$
A\,\frac{2x}{b(2x-1)}
=1+\frac{f}{b(2x-1)}.
\tag{5}
$$
所以A是真单位，令H=x/A。

同时
$$
b_*(x)=\frac{2x^3}{3x-1},\qquad
\boxed{b-b_*=-\frac{f}{3x-1}.}
\tag{6}
$$
原q单位还通过主稿的完整恒等式
$$
f=(3x-1)\frac{\kappa q}{u}
+x(2x-1)(x-1)
$$
付
$$
(x-1)\frac{-u x(2x-1)}{(3x-1)\kappa q}
=1-\frac{u f}{(3x-1)\kappa q}.
\tag{7}
$$
所以x−1也是普通单位，不重做已闭q0。

先在f=0的准确商内作恢复时，
$$
b=b_*(x),\quad a=1-b,\quad
Q_b=-\frac{x(2x-1)(x-1)}{3x-1},
$$
$$
A=\frac{x^2(2x-1)}{3x-1},\qquad
H=\frac{3x-1}{x(2x-1)}.
\tag{8}
$$
其中a没有被反演。任何使用(8)的式子，回原环时由(6)作有限差商，q=(u/κ)(x−b)的差也同时保留；不是固定q却单独改变b。

再定义
$$
\boxed{z=\frac{\kappa^2p^3}{u^3},\qquad
w=\frac{\kappa p u_1}{u^2}.}
\tag{9}
$$
z是旧单位，w可以为0。本篇始终保整关系κ²p³=zu³，不解p的立方根。

## 3. P1的真实一次恢复及完整误差

为避免省略P0误差，先保一般b，仍用(4)的A,H。直接展开原P1得
$$
P_1=6\kappa uxp^2+3u^2A d_1+
\frac{3bu^2}{2}(1-2x)u_1.
$$
令
$$
d_{1*}=xu_1-\frac{2\kappa Hp^2}{u},\qquad
\varepsilon_1=d_1-d_{1*}.
$$
则完整身份为
$$
\boxed{P_1=3u^2A\varepsilon_1+
\frac32u^2u_1 f.}
\tag{10}
$$
因此
$$
r_*=\frac{q u_1}{u}-\frac{2Hp^2}{u},\qquad
r-r_*=\frac{\varepsilon_1}{\kappa}
=\frac{P_1}{3\kappa u^2A}-\frac{u_1f}{2\kappa A}.
\tag{11}
$$
头3κu²A只含已付单位，没有反u1或r。

## 4. N0/E0的真实二源恢复，保F与delta交叉项

置
$$
R_c=2H^2-\frac1{2A},\qquad
\varepsilon_F=
F-\left[\kappa q+x\delta+uw-uzR_c\right].
$$
完整N0的四项可直接从(3)取得：
$$
\begin{aligned}
N_0={}&Au^2(F-\kappa q)
+bu^2(\tfrac12-x)\delta\\
&-\kappa p u x d_1+\frac{b\kappa p u u_1}{2}
-\frac{\kappa^2p^3}{2}.
\end{aligned}
\tag{12}
$$
例如最后的原配对项是
$$
\tau(T_0DT_0)=-2\kappa^2p^3+
2b\kappa p u u_1+2b\kappa q u^2,
$$
故没有把它删去或当成外加源。把(10)的d1*代入(12)，得到未取商的准确式
$$
\boxed{N_0=Au^2\varepsilon_F+
\frac{u^2\delta}{2}f-\kappa p u x\varepsilon_1.}
\tag{13}
$$

同样，原E0完整为
$$
E_0=-2u^2A-2\kappa u xq-2\kappa p d_1
-2bu\delta+4Fux.
$$
定义
$$
\boxed{
D_*=\frac x2-\frac H2w+
z\frac H A(2xH-\tfrac32).
}
\tag{14}
$$
则原E0精确化为
$$
\boxed{
E_0=4Au^2\left(\frac{\delta}{u}-D_*\right)
+u^2 f+4ux\varepsilon_F-2\kappa p\varepsilon_1.
}
\tag{15}
$$
所以delta误差
$$
\Delta_\delta:=\delta-uD_*=
\frac{E_0-u^2f-4ux\varepsilon_F+
2\kappa p\varepsilon_1}{4Au}
\tag{16}
$$
有完整普通原标签。

令
$$
\Phi_*=Q_b+xD_*+w-zR_c,\qquad
F_*=u\Phi_*.
$$
由定义直接有
$$
\boxed{F-F_*=\varepsilon_F+x\Delta_\delta.}
\tag{17}
$$
用(2)回原Gram条目：
$$
u_{3*}=\frac{u}{\kappa}(D_*-a),\qquad
v_*=\frac{u}{\kappa^2}V_*,
$$
$$
\boxed{V_*=2[Q_b(b+D_*)+w-zR_c].}
\tag{18}
$$
完整差分别是
$$
u_3-u_{3*}=\Delta_\delta/\kappa,\qquad
v-v_*=\frac2{\kappa^2}
\left[(F-F_*)-b\Delta_\delta\right].
$$
F、delta与v、u3的线性变换行列式κ³/2为旧单位。不能只说N0和E0形式上可解而漏这两条原域变换。

## 5. 真P2对t的恢复，所有f/P1误差均保留

实际Γ的坐标低项是
$$
\begin{aligned}
z_1&=-2p\zeta-q\zeta^2+O(\zeta^3),\\
z_2&=p-q\zeta+O(\zeta^2),\\
z_3&=q+r\zeta+t\zeta^2+O(\zeta^3),\\
\xi&=u+u_1\zeta+(u_2-p)\zeta^2+O(\zeta^3),\\
m&=ux+d_1\zeta+[\kappa t+b(u_2-p)]\zeta^2+O(\zeta^3).
\end{aligned}
$$
原P普通式为
$$
P=\frac{\kappa}{2}z_1^3-3\kappa m z_1z_2
+m^3-\frac{3b}{2}m\xi^2+\frac b2\xi^3.
$$
特别z1z2的二次系数是pq；直接保该项后有以下完整恢复：
$$
\boxed{
t_*(u_2)=
\frac{q u_2}{u}+\frac{(H-1)pq}{u}
+\frac{2Hp^2u_1}{u^2}
-\frac{4\kappa H(xH-1)p^4}{A u^3}.
}
\tag{19}
$$
置
$$
B_2^{\rm err}=3ux(d_1+d_{1*})-3bu u_1+6\kappa p^2,
\quad \varepsilon_2=t-t_*(u_2).
$$
未取商的完整原式是
$$
\boxed{\begin{aligned}
P_2={}&3\kappa u^2A\varepsilon_2+
\frac32u^2f(u_2-p)+\frac32u f u_1^2\\
&+\varepsilon_1 B_2^{\rm err}.
\end{aligned}}
\tag{20}
$$
因此epsilon2的普通来源是把右后三项从P2扣除，再除旧单位3κu²A。这里t先以u2为参数恢复；没有把u2任意置零，也没有反一个未知二次头。

## 6. 完整E1给u2的旧单位头

原完整mean的真实一阶系数直接展开为
$$
\boxed{
E_1=4\kappa p(d_2-p)
+2b(u+ux-\delta)u_1
+(4F-4ux-2bu)d_1.
}
\tag{21}
$$
这保了e1=−4κp²+2buu1及Dd、d²、Fd的全部项。

在(11)、(14)、(17)、(19)已恢复后，令
$$
L=xw-2Hz,
$$
$$
C=a+(H-1)Q_b+2Hw-\frac{4H}{A}(xH-1)z.
$$
则
$$
d_{1*}=\frac{u^2}{\kappa p}L,\qquad
d_{2*}=p\left[x\frac{u_2}{p}+C\right].
$$
准确的一阶式变成
$$
\frac{\widehat E_1}{\kappa p^2}
=4\left[x\frac{u_2}{p}+C-1\right]
+\frac{2b(1+x-D_*)w+(4\Phi_*-4x-2b)L}{z}.
\tag{22}
$$
因此定义
$$
\boxed{
U_*=\frac{1-C}{x}
-\frac{2b(1+x-D_*)w+
(4\Phi_*-4x-2b)L}{4xz},
\qquad u_{2*}=pU_*.
}
\tag{23}
$$
只反旧x,z；实际u2头是4κxp。

这里还可以把此前全部误差明确写出，而非只写帽号：
$$
\begin{aligned}
E_1={}&4\kappa xp(u_2-u_{2*})
+4\kappa^2p\varepsilon_2-2bu_1\Delta_\delta\\
&+(4F-4ux-2bu)\varepsilon_1
+4(F-F_*)d_{1*}.
\end{aligned}
\tag{24}
$$
故u2−u2*有完整原标签。再按(19)的真线性项，
$$
t-t_*(u_{2*})=
\varepsilon_2+\frac q u(u_2-u_{2*}).
\tag{25}
$$
这支付完整t回填，未把“t以u2表达”误当已经完成两个变量。

归一化写
$$
t_*=\frac p\kappa\,T_*,
$$
$$
\boxed{
T_*=Q_b(U_*+H-1)+2Hw-
\frac{4H}{A}(xH-1)z.
}
\tag{26}
$$

## 7. P3对s的真实一次头与完整有限公式

为避免把P3当成P(T1)，先给完整原系数。令
$$
M_2=\kappa t+b(u_2-p),\qquad
M_3=\kappa v+b(u_3-q).
$$
直接使用实际Γ到三次给
$$
P_3=6\kappa uxp\,s+\Pi,
\tag{27}
$$
其中
$$
\begin{aligned}
\Pi={}&-4\kappa p^3-3\kappa ux(q^2+pr)-3\kappa pq\,d_1
+6\kappa p^2M_2\\
&+3u^2A M_3+\frac{3bu^2}{2}(1-2x)(u_3-q)\\
&+3u(2xd_1-bu_1)M_2\\
&+3bu[(1-x)u_1-d_1](u_2-p)\\
&+d_1^3-\frac{3b}{2}d_1u_1^2+\frac b2u_1^3.
\end{aligned}
\tag{28}
$$
这里Pi与s无关。特别P3的原头6κuxp只含已付单位。

把先前真实恢复代入(28)得到Pi*，即可令
$$
\boxed{s_*=-\Pi_*/(6\kappa uxp).}
\tag{29}
$$
Pi−Pi*按固定次序r,F,delta,t,u2的有限差商全部返回(10)、(13)、(16)、(20)、(24)。因此
$$
s-s_*=
\frac{P_3-(\Pi-\Pi_*)}{6\kappa uxp}
$$
是普通原来源，不要求展开成巨量单项式。

还可把Pi*完全写成三参数有理式。记
$$
\mathcal R=\frac{Q_bw}{z}-2H,\quad
\mathcal M=xU_*+C-1,\quad
\mathcal V=V_*+b(D_*-a-Q_b).
$$
有r*=(p²/u)Rcal，M2*=pMcal，M3*=(u/κ)Vcal。令
$$
\begin{aligned}
\mathcal K={}&\frac3z\big[
A\mathcal V+b(\tfrac12-x)(D_*-a-Q_b)
+(2xL-bw)\mathcal M\\
&\qquad+b((1-x)w-L)(U_*-1)
-xQ_b^2-Q_bL\big]\\
&+\frac{L^3-\frac32bLw^2+\frac b2w^3}{z^2}
-3x\mathcal R+6\mathcal M-4.
\end{aligned}
$$
那么Pi*=κp³Kcal，故
$$
\boxed{s_*=\frac{p^2}{u}\,\mathcal S,\qquad
\mathcal S=-\frac{\mathcal K}{6x}.}
\tag{30}
$$
(28)和(30)是同一个有限公式的原尺度与无量纲写法；没有引入另一套独立参数或求根。

## 8. 同(x,z,w)的完整五列必要模型

现在按(6)恢复b后，所有无量纲符号均是x,z,w的明确有理函数。真Gram各条目可写成
$$
\boxed{
\begin{aligned}
b&=\frac{2x^3}{3x-1},& a&=1-b,&
q&=\frac u\kappa Q_b,\\
u_1&=\frac{u^2}{\kappa p}w,&
r&=\frac{p^2}{u}\mathcal R,&
s&=\frac{p^2}{u}\mathcal S,\\
u_2&=pU_*,&
t&=\frac p\kappa T_*,&
u_3&=\frac u\kappa(D_*-a),\\
v&=\frac u{\kappa^2}V_*,&
F&=u\Phi_*,&
\delta&=uD_* .
\end{aligned}}
\tag{31}
$$
其中原κ,p,u都是单位，保持
$$
\kappa^2p^3=zu^3.
$$
不存在“选择一个立方根再定义p”的步骤。

所有所用分母只有非零QQ常数和原
$$
\kappa,\ p,\ u,\ x,\ 3x-1,\ 2x-1,\ z,
$$
以及它们按(8)已付的组合A。Qb也是旧q来源的单位，x−1的准确普通付款为(7)。本恢复不反a、w、U*、T*、S*、F、delta或任何尚未付的剩余多项式。

从纯代数角度，(31)不是把原固定K、真实位置或rank条件删除：这些条件仍与(31)同时保留。它只把指定七个原源通过旧单位头正确消回后，把原全部五列条目放进同一三参数表示，供其余真实条件继续使用。

## 9. 全厚度普通运输与未闭边界

第一步b恢复的差是(6)，并同时运输a=1−b、q=u(x−b)/κ。接着(10)、(13)、(16)、(20)、(24)、(27)按固定次序给每个条目的原差。F、delta到v、u3的线性变换已经在(18)后明确支付。

对任一剩余原多项式R，逐序定义
$$
R-\widehat R=\sum_j(Y_j-Y_{j*})\,\Delta_jR
$
其中每个差商只使用有限恒等式
$$
Y^n-Y_*^n=(Y-Y_*)\sum_{\ell=0}^{n-1}Y^{n-1-\ell}Y_*^\ell.
$$
有理式先取上述真实单位分母的共同幂正乘，再作同一有限差商。因此本篇恢复保幂零厚度与原标签，没有从点集相等推出普通理想成员。

只在这个已完成的运输意义下，可把剩余E2、E3、EB、真实N1及其它二阶/最高系数继续代入(31)。本篇没有计算它们的联合消元，也没有因模型只剩三参数而声称有解、无解或一般ISP完成。

原a=0及其它尚未排除的实际条件仍保。已闭p0、q0只作为准确旧单位来源，不重算、不增加执行门。全文为纯证明；无数学导入、预运行、数值试验或程序执行。
