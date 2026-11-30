# unit211：整 marked 三次零面的真实 Y 混合矩单位与三个内部 Gram 的原 N 仿射恢复

日期：2026-11-30（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**完整纯证明；数学程序执行次数为 0。** 本篇继续同一固定 K、general-trace、exact-e2、HB、整 $\Phi_R\equiv0$ 原图。前篇已经支付实际零行 $Y=u_Z/U_B$ 的三个非零 value、全部 value 差及真实 A 一次系数。本篇使用这个实际生成元，并不另取自由四基。

新增的原恢复有两部分。首先，真实 B 行在 rest 代数上的二次插值最高系数是单位；原 B mean 与三个零点矩继而支付两个实际混合矩因子。其次，真实 $N(Y)$、$J(Y)$、$J_B$ 给出三个内部 Gram 配对的唯一仿射恢复。全部分母均为已经支付的实际单位，且三个剩余活动/confluent mean 代回后是明确的二次式，不反任何二次首项。

这里的 $J(Y)$ 由已刊唯一原 N 的真实位置公式指定，不是新的自由标量。所有固定 K、A²、尺度、其它完整 P/N 和原零点条件仍保留；本篇没有宣布当前图排空或有限。

## 1. 同一原来源与实际符号

使用以下完整来源：

- [真实零点、第二矩与 B 值二倍 mean](R150-appendix-unit211-marked-cubic-entire-zero-true-Z-self-polar-second-moment-and-B-value-twice-mean.md)，blob **4ea378b02b8e66b43c14c2886008b45602d3b34a**，特别是原尺度、$U_B=2m$ 及真实 Z 一 jet。
- [两零值厚面排除与实际零行生成元](R150-appendix-unit211-marked-cubic-entire-zero-two-zero-value-thick-face-exclusions-and-actual-zero-row-generator.md)，blob **9352372dd6ac6d3bb409293b3b4d4c5b855fb270**，§2(4)、§6(24)–(26)、§7(27)–(29) 和 §8(30)。
- [唯一原 N、J 除子与三个 mean 位置行](R150-appendix-unit211-marked-cubic-entire-zero-unique-original-N-J-double-root-divisor-and-three-remaining-mean-position-rows.md)，blob **6314110f8ffded624ca087f1fced6c1fbbd9ecdd**，§3(7)–(8)、§5(14)–(18)、§6(19)–(21)。
- [真实 pencil 剪切、倒数系数及权重头](R150-appendix-unit211-marked-cubic-entire-zero-real-pencil-shear-reciprocal-coefficients-and-weight-head-units.md)，blob **08eb76e9fa76eca36be2ddeeff47796ede055e06**；同图的 $1-b$、$1-2b$ 单位。
- [完整原 N、六 Gram 逆和全部 mean 极化](R150-appendix-unit211-general-R-complete-original-N-mean-six-Gram-inverse-and-thirteen-linear-compatibilities.md)，发表 blob **a5be88d5ad766175a70d02ef6157b602a98308e7**。

$\mathcal I$ 始终为同一完整原理想，包含所有原 P/N 系数、活动和 confluent mean、零点 mean、实际 K/列/尺度定义、HB 与整 $\Phi_R=0$。活动代数为
$$
\mathscr A=\mathscr R[\epsilon]/(\epsilon^2)\oplus\mathscr R\oplus\mathscr R,
\qquad
\tau=(a,d;b,c),\qquad a+b+c=1.
\tag{1}
$$
坐标顺序是 $(A0,A1,B,C)$。$d,b,c$ 为原单位，$n_A=(\epsilon,0,0)$；全单位为 $\mathbf1=e_A+e_B+e_C$。

采用前篇的实际零行
$$
Y=y e_A+\eta n_A+e_B+v e_C,\qquad Y_B=1.
\tag{2}
$$
$y,v,\eta,y-1,v-1,v-y$ 都已在同一完整原商中普通支付。特别，本文不反 $\eta(2y-1)$，也不预付任何其它 Gram 边。

记原 B 行及其 mean
$$
g=g_B=(p,s;0,l),\qquad x=\tau g.
\tag{3}
$$
$x$ 由整个 HBx0 排除在本图支付。$p,s,l$ 仍是实际配对，允许其各自为零。

原六 Gram 的记号固定为
$$
G=
\begin{pmatrix}
0&0&p&q\\
0&r&s&t\\
p&s&0&l\\
q&t&l&0
\end{pmatrix},\qquad
H_\tau=
\begin{pmatrix}
a&d&0&0\\
d&0&0&0\\
0&0&b&0\\
0&0&0&c
\end{pmatrix},
\qquad D=GH_\tau .
\tag{4}
$$
这里 $r$ 是原 Gram 项；下一节的零行比例写 $r_Z^{\rm row}$，避免与它混同。

完整原二次与线性泛函始终为
$$
N(W)=\frac12\tau((\mathbf d-f_{\rm tr})W^2)
-\tau W\,\tau(\mathbf dW)+f_{\rm tr}(\tau W)^2
+\frac14\tau(WDW),
$$
$$
\mathbf d=D\mathbf1,\qquad 2f_{\rm tr}=\tau\mathbf d,\qquad
J(W)=\frac{\tau(\mathbf dW)-2f_{\rm tr}\tau W}{2}.
\tag{5}
$$
$J_B=J(g)$ 是原 HB 源；真实 B mean 满足字面
$$
Q_g:=\tau(g^2)-2x^2=E_B+4J_B.
\tag{6}
$$

## 2. 真实二次插值的最高头，来自两个实际四基

令
$$
e=\mathbf1-e_B,\qquad
\mathscr A_\circ=e\mathscr A,\qquad
X=Y-e_B,\qquad
\tau_\circ=\tau|_{\mathscr A_\circ}.
$$
这是实际 rest 代数 $(A\text{ 双点})+C$，不是三个互异点。置
$$
n=1-b,\qquad u=\tfrac12-b.
$$
$n,u$ 均为同图旧单位。真实 $g$ 的 B 坐标为零，故唯一写成
$$
\boxed{g=A_g e+B_gX+C_gX^2.}
\tag{7}
$$
其三个系数直接由实际 value/germ 插值给出：
$$
C_g=\frac{l-p-(v-y)s/\eta}{(v-y)^2},\qquad
B_g=s/\eta-2yC_g,\qquad
A_g=p-y\,s/\eta+y^2C_g.
\tag{8}
$$
只用前篇已付 $\eta,v-y$。

### 2.1 两个实际行列式

沿唯一原 N 稿的真实 ruling 基，写
$$
\mathbf V=[v_0,v_1,v_2^*,v_3^*],\quad v_0=\lambda\mathbf1,\quad
v_3^*=\gamma e_B+\beta_s\mathbf1+E_v,
$$
$$
Q(T)=TF^*(T)v_0+F^*(T)v_1+TH(T)v_2^*+H(T)v_3^*+E_Q(T).
$$
$F_B,\lambda,\gamma,\det\mathbf V$ 都为已付单位，且
$$
g=F_B(Bv_0+v_1)+\delta_g,\qquad
\delta_g=H(B)(Bv_2+v_3)+E_Q(B)\in\mathcal I\mathscr A.
$$
这里后式保持剪切前真实两列，按原剪切逆可直接改回 $\mathbf V$。零行比例为
$$
r_Z^{\rm row}=U_B/\sigma_Z,\qquad
Y=Q(Z)/r_Z^{\rm row}.
$$
$Z,H(Z),r_Z^{\rm row}$ 已由真实零点证明支付。

在实际物理四坐标中，对
$\mathsf P=[\mathbf1,Y,g,e_B]$
作完整列展开，得到
$$
\boxed{
\det\mathsf P=
-\frac{\det\mathbf V\,F_B ZH(Z)}
{\lambda\,r_Z^{\rm row}\gamma}+E_{\det}.
}
\tag{9}
$$
$E_{\det}$ 完全显式：主四列分别取上述四列在 $\mathbf V$ 中的无误差部分，再在第 2、3、4 列中任选非空子集，分别换成
$$
E_Q(Z)/r_Z^{\rm row},\qquad \delta_g,\qquad -E_v/\gamma
$$
并对这七个行列式求和。故 $E_{\det}\in\mathcal I$，不以逐点秩代替普通单位。

另一方面，实际 Hermite 代数给
$$
e_B=\frac{(Y-y)^2(Y-v)}{(1-y)^2(1-v)}
$$
及前篇真实四基行列式。因此字面
$$
\det[\mathbf1,Y,Y^2,e_B]=-\eta(v-y)^2.
$$
由 (7) 的全单位写法
$g=A_g\mathbf1+B_gY+C_gY^2-(A_g+B_g+C_g)e_B$，
有
$$
\boxed{
\det\mathsf P=-C_g\eta(v-y)^2.
}
\tag{10}
$$
(9) 的主项为旧单位，(10) 的其它因子也已支付，故 **$C_g$ 是实际普通单位**。这一付款不选 A、C 的某个值或某个复根，保原 A 的全部双结构。

等价地，实际混合差头
$$
\eta(l-p)-(v-y)s
$$
为单位。它来自同一四列行列式，不来自自由 Gram 假设。

## 3. rest 三次与全部三矩费用

保原矩误差
$$
\epsilon_j=\tau(Y^j)-\tfrac12\quad(j=1,2,3).
$$
其完整来源已在零行生成元稿 §2(4) 列出：
$$
\epsilon_1=-\frac{U_B-2m}{2U_B},\qquad
\epsilon_2=\frac{E_Z^{\rm phys}}{U_B^2}+2\epsilon_1(\epsilon_1+1),
$$
$$
\epsilon_3=
2(r_Z^{\rm row})^{-3}\{F_P(Z)-\rho U(Z)^3\}
+3\tau Y\,\epsilon_2-2\epsilon_1^2(\tau Y+1).
\tag{11}
$$
因此 $\tau_\circ(X^j)=u+\epsilon_j$，$j=1,2,3$。

真实 rest 特征多项式是
$$
p_\circ(T)=(T-y)^2(T-v)
=T^3-s_1T^2+s_2T-z_3,
$$
$$
s_1=2y+v,\qquad s_2=y^2+2yv,\qquad z_3=y^2v,\qquad
\kappa=s_1-1.
$$
特别 $z_3$ 是已付实际单位。定义
$$
\epsilon_p=\epsilon_3-s_1\epsilon_2+s_2\epsilon_1.
$$
由真实 $p_\circ(X)=0$ 精确得到
$$
\boxed{u(s_2-\kappa)=nz_3-\epsilon_p.}
\tag{12}
$$

置
$$
e_{43}=\epsilon_p+\kappa\epsilon_3-s_2\epsilon_2+z_3\epsilon_1,
\qquad e_4=\epsilon_3+e_{43}.
$$
再用同一实际三次递推，字面
$$
\boxed{
\tau_\circ(X^4-X^3)=-z_3/2+e_{43},\qquad
\tau_\circ(X^4)=u-z_3/2+e_4.
}
\tag{13}
$$
这只在自由三维 rest 中按首一多项式递推，不借 separability。

## 4. 两个混合矩因子和原最高 polar 的单位

定义实际混合矩
$$
\mathcal T=\tau(Yg)=\tau_\circ(Xg),
$$
以及完全原误差
$$
E_{\mathcal T}=A_g\epsilon_1+B_g\epsilon_2+C_g\epsilon_3,\qquad
E_x=B_g\epsilon_1+C_g\epsilon_2.
$$
由 (7) 逐项取迹：
$$
x=A_g/2+u(A_g+B_g+C_g)+E_x,
$$
$$
\mathcal T=u(A_g+B_g+C_g)+E_{\mathcal T}.
$$
故
$$
\delta_A:=A_g-2(x-\mathcal T)=2(E_{\mathcal T}-E_x)\in\mathcal I.
\tag{14}
$$

平方的完整矩费用为
$$
E_{g^2}=2A_gB_g\epsilon_1
+(B_g^2+2A_gC_g)\epsilon_2
+2B_gC_g\epsilon_3+C_g^2e_4.
$$
于是
$$
\tau(g^2)=A_g^2/2+u(A_g+B_g+C_g)^2-z_3C_g^2/2+E_{g^2}.
$$
代 (14) 后得到一个准确 ordinary 身份
$$
\boxed{
z_3C_g^2-4\mathcal T\left(\frac{n\mathcal T}{u}-2x\right)
=R_{\rm mix},
}
$$
$$
R_{\rm mix}=
\delta_A\{4(x-\mathcal T)+\delta_A\}
+\frac2u E_{\mathcal T}(E_{\mathcal T}-2\mathcal T)
+2E_{g^2}-2Q_g.
\tag{15}
$$
每一项都有 (6)、(11) 的原来源，保所有平方误差。特别
$$
1=\mathcal T\,
\frac{4(n\mathcal T-2ux)}{u z_3C_g^2}
+\frac{R_{\rm mix}}{z_3C_g^2}.
\tag{16}
$$
交换两个乘积因子给另一条同样的逆。因此
$$
\boxed{\mathcal T,\qquad n\mathcal T-2ux}
\tag{17}
$$
都在整个当前原商中支付。本文不由此支付 $p,l,s$ 的任何单项。

再定义
$$
E_{gE}=A_g(\epsilon_2-\epsilon_1)
+B_g(\epsilon_3-\epsilon_2)+C_g e_{43}.
$$
真实乘法给
$$
\tau_\circ(g(X^2-X))=-z_3C_g/2+E_{gE}.
$$
完整原 P 微分因此为
$$
\boxed{
\begin{aligned}
DP(Y)[g]={}&-3z_3C_g/4+\tfrac32E_{gE}-3\epsilon_1\mathcal T\\
&+\left(3\epsilon_1+3\epsilon_1^2-\tfrac32\epsilon_2\right)x.
\end{aligned}
}
\tag{18}
$$
故这个 **实际混合最高 polar** 也是单位；没有把 $DP(Y)$ 的 A 一次坐标或某个新曲率头取逆。

## 5. 原双点 rest kernel 的低迹恒等式

把实际 D 按 rest 与 B 分块：
$$
D=
\begin{pmatrix}
D_\circ&b g\\
\tau_\circ(g\,\cdot)&0
\end{pmatrix},\qquad
s=D_\circ e.
$$
在 rest 的真实坐标 $(A0,A1,C)$ 中，
$$
D_\circ=
\begin{pmatrix}
0&0&cq\\
dr&0&ct\\
aq+dt&dq&0
\end{pmatrix},\qquad
s=(cq,\ dr+ct,\ aq+dt).
\tag{19}
$$
因此
$$
\mathbf d|_\circ=s+bg,\qquad \mathbf d_B=x,\qquad
f_{\rm tr}=S_0/2+bx,
$$
其中
$$
S_0=\tau_\circ s,\qquad
S_1=\tau_\circ(Xs),\qquad
S_2=\tau_\circ((X^2-X)s),\qquad
K_{11}=\tau_\circ(XD_\circ X).
$$

### 5.1 不拆双点的 ordinary 证明

实际对称 kernel 为
$$
\mathcal G=
r\,n_A\otimes n_A+
q(e_A\otimes e_C+e_C\otimes e_A)
+t(n_A\otimes e_C+e_C\otimes n_A).
$$
乘法映射 $\mu$ 满足 $\mu(\mathcal G)=0$，因为
$n_A^2=e_Ae_C=n_Ae_C=0$ 字面成立。这正是 (4) 的实际原对角/first-germ 零项。

在 $\mathscr A_\circ\otimes\mathscr A_\circ$ 中，
$\ker\mu=(X\otimes e-e\otimes X)$，且真实首一三次的差商
$$
D_p(X_1,X_2)=X_1^2+X_1X_2+X_2^2-s_1(X_1+X_2)+s_2
$$
被 $X_1-X_2$ 所杀。因此 $\mathcal G D_p=0$。应用 $\tau_\circ\otimes\tau_\circ$ 得
$$
2\tau_\circ(X^2s)+K_{11}-2s_1S_1+s_2S_0=0,
$$
即
$$
\boxed{K_{11}+2S_2=2\kappa S_1-s_2S_0.}
\tag{20}
$$
这一论证在任意含幂零的系数环成立；没有用三个 distinct 点的求和公式。

若在暂把 Gram 对角项列为变量的大呈示中工作，令
$E_{\rm diag}=\mu(\mathcal G)$，其三个坐标就是相应原 K/对角定义误差。此时 (20) 的完整右端还须加
$$
R_{\rm diag}=
\tau_\circ\!\left(
E_{\rm diag}
\{nX^2+(\mu_1-s_1n)X+\mu_2-s_1\mu_1+s_2n\}
\right),
\quad \mu_j=\tau_\circ X^j.
\tag{21}
$$
这是对
$(\mathcal G-E_{\rm diag}\otimes e)D_p=0$
取迹所得。以下把 $R_{\rm diag}$ 保在误差中；在实际定义环 (19) 中它字面为零。

也可直接由 (19) 检查 (20)：若 $s=(s_A,s_{A1},s_C)$，则
$$
S_1=yS_0+d\eta s_A+c(v-y)s_C,
$$
$$
S_2=(y^2-y)S_0+d\eta(2y-1)s_A
+c(v-y)(v+y-1)s_C,
$$
$$
K_{11}=y^2S_0+2d\eta v s_A+2cy(v-y)s_C.
\tag{22}
$$
这里每个 dual 导数项均保留。

## 6. 真实 $N(Y)$ 与 $J(Y)$ 线性恢复 $S_0$

记
$$
\mathcal J=J(Y).
$$
它仍是 (5) 的原线性泛函值。由真实分块，有字面
$$
\boxed{
\mathcal J=\frac{S_1+b\mathcal T-S_0/2-2f_{\rm tr}\epsilon_1}{2}.
}
\tag{23}
$$

完整 N 在 Y 上展开，先得
$$
\begin{aligned}
4N(Y)={}&K_{11}+2S_2+2b\mathcal T-bz_3C_g+2bE_{gE}\\
&+4\epsilon_1(S_0/2-S_1-b\mathcal T)
+4f_{\rm tr}\epsilon_1^2-2f_{\rm tr}\epsilon_2.
\end{aligned}
\tag{24}
$$
这保了 $\tau Y\ne1/2$ 时的全部费用，不是仅在三矩商中代入。

用 (12)、(20)–(23)，整理成
$$
\boxed{
4N(Y)=4\kappa\mathcal J+2b(1-\kappa)\mathcal T-bz_3C_g
-\frac{nz_3}{u}S_0+R_N,
}
\tag{25}
$$
其中完整普通误差为
$$
\boxed{
R_N=R_{\rm diag}
+\frac{\epsilon_p}{u}S_0
+4\epsilon_1(\kappa f_{\rm tr}-2\mathcal J)
-4f_{\rm tr}\epsilon_1^2-2f_{\rm tr}\epsilon_2+2bE_{gE}.
}
\tag{26}
$$
只反已经支付的 $u$。新增恢复的系数 $nz_3/u$ 是旧单位，不涉及一个未知参数头。

真正 $N(Y)$ 的原来源为
$$
\boxed{
N(Y)=(r_Z^{\rm row})^{-2}
\{F_N(Z)-\rho m U(Z)^2\}.
}
\tag{27}
$$
$F_N(T)=N(Q(T))+\rho mU(T)^2$ 是完整原十一系数；$U(Z)$ 的实际定义误差也保留。这没有在 Z 新增一个活动 mean。

## 7. 把 $\mathcal J$ 固定为真实位置值，给全部三内边恢复差

唯一原 N 稿已经给
$$
J(Q(T))=\frac{a^\sharp}{\lambda}(T-B)(T-S)^2+\widetilde E_J(T),
\qquad
a^\sharp=-\rho m\,v_N+\frac{e_\chi}{f_4},
$$
$$
v_N=\ell(\ell+2\tau_0f_4)/f_4,\qquad
e_\chi=\chi f_4+\rho m\ell^2.
$$
这里 $f_4$ 是 ruling 四次首系数，和 $f_{\rm tr}$ 不同。所有小误差均为该稿显示的完整原源。

因此定义 **实际几何值**
$$
\boxed{
\mathcal J_*=
-\frac{\rho m v_N}{\lambda\,r_Z^{\rm row}}
(Z-B)(Z-S)^2.
}
\tag{28}
$$
其准确差为
$$
\boxed{
e_J:=\mathcal J-\mathcal J_*=
\frac{\widetilde E_J(Z)}{r_Z^{\rm row}}
+\frac{e_\chi(Z-B)(Z-S)^2}
{f_4\lambda\,r_Z^{\rm row}}\in\mathcal I.
}
\tag{29}
$$
$Z-B,Z-S$ 由同一真实 $H(Z)$ 与原支撑差支付；故 $\mathcal J_*$ 亦为旧单位。本文没有把它当成可任取的新参数。

定义
$$
\boxed{
\begin{aligned}
S_0^*&=\frac{u}{nz_3}
\{4\kappa\mathcal J_*+2b(1-\kappa)\mathcal T-bz_3C_g\},\\
S_1^*&=2\mathcal J_*-b\mathcal T+S_0^*/2,\\
S_2^*&=\frac{(x-A_g)S_0^*-(B_g+C_g)S_1^*}{C_g}.
\end{aligned}}
\tag{30}
$$
它们都是同一实际位置/trace/尺度的表达式，并且对指定的 $\mathcal J_*$ 仿射。

令 $\Delta_i=S_i-S_i^*$。全部恢复差是
$$
\boxed{
\begin{aligned}
\Delta_0&=\frac{u}{nz_3}
\{R_N-4N(Y)+4\kappa e_J\},\\
\Delta_1&=\Delta_0/2+2e_J+2f_{\rm tr}\epsilon_1,\\
\Delta_2&=\frac{(x-A_g)\Delta_0-(B_g+C_g)\Delta_1
+2J_B-bQ_g}{C_g}.
\end{aligned}}
\tag{31}
$$
第三式直接由
$$
2J_B=\tau_\circ(sg)-S_0x+bQ_g,\qquad
\tau_\circ(sg)=A_gS_0+(B_g+C_g)S_1+C_gS_2
$$
得到。因而 (31) 的每项都真回原 N、原 B mean/HB 与三个零点矩，没有删掉 $J_B$ 项。

由 (22)，实际 s 的线性逆为
$$
\boxed{
\begin{aligned}
s_C&=\frac{S_2-(2y-1)S_1+y^2S_0}{c(v-y)^2},\\
s_A&=\frac{S_1-yS_0-c(v-y)s_C}{d\eta},\\
s_{A1}&=\frac{S_0-a s_A-c s_C}{d}.
\end{aligned}}
\tag{32}
$$
再由真实 kernel (19)：
$$
\boxed{
q=s_A/c,\qquad
t=(s_C-aq)/d,\qquad
r=(s_{A1}-ct)/d.
}
\tag{33}
$$
原 map $(q,t,r)\mapsto s$ 的行列式是 $-cd^2$，只用原 dual 权与 C 权，不借 a 的逆。

把 (32)–(33) 中 $S_i$ 换成 (30)，得到 $q_*,t_*,r_*$。所有差完全显式：先令
$$
\delta s_C=
\frac{\Delta_2-(2y-1)\Delta_1+y^2\Delta_0}{c(v-y)^2},
$$
$$
\delta s_A=
\frac{\Delta_1-y\Delta_0-c(v-y)\delta s_C}{d\eta},
\qquad
\delta s_{A1}=\frac{\Delta_0-a\delta s_A-c\delta s_C}{d},
$$
则
$$
\boxed{
q-q_*=\delta s_A/c,\quad
t-t_*=(\delta s_C-a\delta s_A/c)/d,\quad
r-r_*=\{\delta s_{A1}-c(t-t_*)\}/d.
}
\tag{34}
$$
这是三个内部实际 Gram 的 ordinary 恢复，而非把它们宣布为任意自由系数。

### 7.1 精确的低源双向性

在已经保留真实定义、三矩及 $Q_g$ 的环中，(31)–(34) 给理想等式
$$
\boxed{
(\epsilon_1,\epsilon_2,\epsilon_3,Q_g,e_J,J_B,N(Y))
=
(\epsilon_1,\epsilon_2,\epsilon_3,Q_g,q-q_*,t-t_*,r-r_*).
}
\tag{35}
$$
若使用大 Gram 呈示，则两边同时加入 (21) 的原对角定义源。

反向不是维数计数：由 (19)、(22) 从三 Gram 差恢复 $\Delta_i$ 后，
$$
2e_J=\Delta_1-\Delta_0/2-2f_{\rm tr}\epsilon_1,
$$
$$
2J_B=C_g\Delta_2-(x-A_g)\Delta_0+(B_g+C_g)\Delta_1+bQ_g,
$$
$$
4N(Y)=R_N+4\kappa e_J-\frac{nz_3}{u}\Delta_0
$$
逐条返回左边。再由 (6) 返回原 $E_B$。这只涉及 (35) 明列的低源，不把其余完整 N 条件自动删除。

## 8. 剩余三个 mean 的实际二次式

下面把三原 mean 的完整替换写出，便于后继使用固定位置源，而不再留三个内部 Gram 未定量。

置
$$
G_*=
\begin{pmatrix}
0&0&p&q_*\\
0&r_*&s&t_*\\
p&s&0&l\\
q_*&t_*&l&0
\end{pmatrix},\qquad D_*=G_*H_\tau .
$$
并定义
$$
u_A^*=bp+cq_*,\qquad
u_1^*=dr_*+bs+ct_*,\qquad
y_C^*=aq_*+dt_*+bl,
$$
$$
f_*=\frac{a u_A^*+d u_1^*+bx+cy_C^*}{2}
=S_0^*/2+bx.
\tag{36}
$$
这些都是 (30)–(33) 的显示仿射函数。原 p、s、l 和 x 保实际 K 值。

由同一原 D/trace，三个剩余 mean 的具体式是
$$
\boxed{
\begin{aligned}
\mathcal E_{A0}^*={}&
bp^2+cq_*^2-2bp\,x-2cq_*y_C^*
-2(u_A^*)^2+4f_*u_A^*,\\
\mathcal E_{A1}^*={}&
2(bps+cq_*t_*)-2dr_*u_A^*-2bs\,x-2ct_*y_C^*\\
&-4u_A^*u_1^*+4f_*u_1^*,\\
\mathcal E_C^*={}&
aq_*^2+2dq_*t_*+bl^2
-2\{(aq_*+dt_*)u_A^*+dq_*u_1^*+bl\,x\}\\
&-2(y_C^*)^2+4f_*y_C^* .
\end{aligned}}
\tag{37}
$$
特别 A1 行含原 $dr_*u_A^*$ 项，不能把双点行当简单节点。

若暂把 $\mathcal J_*$ 作为带有实际定义 (28) 的符号，(37) 每式次数至多二；这不将 $\mathcal J_*$ 自由化，也不称任何二次首项已付。所有二次头零面均保留。

完整误差也普通而有限。把 (37) 的同一公式记为 $\Psi(q,t,r)$，原 mean 就是 $\Psi(q,t,r)$，替换后为 $\Psi(q_*,t_*,r_*)$。令
$\delta=(q-q_*,t-t_*,r-r_*)$，则字面
$$
\Psi(q,t,r)-\Psi(q_*,t_*,r_*)
=
\sum_i\delta_i\,\partial_i\Psi(q_*,t_*,r_*)
+\frac12\sum_{i,j}\delta_i\delta_j\,\partial_i\partial_j\Psi.
\tag{38}
$$
$\Psi$ 的全部系数已在 (37) 显示，二阶导数为常数系数。因此 (34) 给每条差的完整原标签；反向由同式恢复原 $E_0,E_1,E_C$。没有增加 R 或 S mean。

对于其余完整 N，(5) 对实际 G 线性，故还可直接使用
$$
N_G(W)-N_{G_*}(W)=N_{G-G_*}(W),
\tag{39}
$$
右端由三 Gram 差线性给出。仍须保整个
$N_{G_*}(Q(T))+\rho mU(T)^2$
的原十一系数或已刊等价的全二次条件；(35)、(37) 本身不代替它们。原 P 完整十六系数、实际 K/A² 及所有其它位置源也继续保留。

## 9. 三恢复式的固定 K 含义与全部无穷远图

所有输入均为同一实际物理列。沿当前 R 适配帧，可写
$$
w_A=\kappa_{\rm phys}\,v(A)/k_{RA},\quad
w_{A1}=\kappa_{\rm phys}\theta_A(v/k_R)'(A),\quad
w_B=\kappa_{\rm phys}v(B)/k_{RB},\quad
w_C=\kappa_{\rm phys}v(C)/k_{RC}.
$$
故 (3)、(4) 的实际量为
$$
p=\frac{\kappa_{\rm phys}^2k_{AB}}{k_{RA}k_{RB}},
\qquad
s=\frac{\kappa_{\rm phys}^2\theta_A}{k_{RB}}
\,\partial_A(k_{AB}/k_{RA}),
\qquad
l=\frac{\kappa_{\rm phys}^2k_{BC}}{k_{RB}k_{RC}},
$$
$$
q=\frac{\kappa_{\rm phys}^2k_{AC}}{k_{RA}k_{RC}},
\qquad
t=\frac{\kappa_{\rm phys}^2\theta_A}{k_{RC}}
\,\partial_A(k_{AC}/k_{RA}),
$$
$$
r=\kappa_{\rm phys}^2\theta_A^2
\left.
\partial_A\partial_{A'}
\frac{k(A,A')}{k_R(A)k_R(A')}
\right|_{A'=A}.
\tag{40}
$$
所有 first-germ 的 value 项由导数中的 $k_R^{-1}$ 保留。这里 $\kappa_{\rm phys}$ 不同于 (12) 的 $\kappa=s_1-1$。

零行坐标仍是前篇真实公式
$$
y=\frac{k_{RB}k_{ZA}}{k_{BZ}k_{RA}},\qquad
v=\frac{k_{RB}k_{ZC}}{k_{BZ}k_{RC}},
$$
$$
\eta=\frac{\theta_Ak_{RB}}{k_{BZ}k_{RA}^2}
\{k_{RA}\partial_Ak(Z,A)-k_{ZA}\partial_Ak(R,A)\}.
\tag{41}
$$
权重与 $d\eta$ 的三矩恢复也仍按前篇 §7(29) 保全部误差；并非任取迹。

于是 (34) 可直接理解为三个新的、明示旧单位分母的实际 K 配对兼容式。$\mathcal J_*$ 由 (28) 的同一 ruling/位置/尺度指定，$\mathcal T,C_g$ 由 (3)、(8)、(41) 的实际量指定。没有把自由 Gram 的一个解误认为物理解。

原固定坐标中任一 R/A/B/C/Z 位于无穷远时，同时运输
$K_M=\operatorname{Sym}^5(M)^{\mathsf T}K\operatorname{Sym}^5(M)$、
primitive 列和 (40)–(41) 的完整 germ。随后在当前实际 R 帧使用同一证明。$Z,H(Z)$ 的逆来自原真实零点，不由常数 Möbius 变换搬某个固定 K 的端点结论。

本篇的新内容是 (9)–(18) 的真实混合头普通付款，及 (25)–(35) 从原零点 N/B 条件到三个内部物理 Gram 的仿射恢复。三个尚余 mean 继续以 (37) 的完整二次式和全部头零面保存。非整零 marked 三次、e1、跨层 nil 和其它支撑类型不在本篇排除范围内。数学程序执行次数保持为 0。
