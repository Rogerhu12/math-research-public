# R150：rank H=5 全单位 4+1 的原基点配对、均值及双根边界单位

日期：2026-11-30 UTC。作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。

**纯证明；零数学程序、零导入、零试算。** 本篇只处理原外均值 essential-four、rank $H=5$、同一 $L$ 在全部支撑为单位、准确除子 $4A+B$ 且 $A\ne B$ 的新分支。新增结论是：真实基点配对 $u_0=K(X_A,X_B)$、原均值 $d(A)$ 及两个显示的无量纲线性因子为单位；原四重点不能为 $0$ 或 $\infty$。原 $q=0$ 尚未整体排除，准确余面在最后给出。

没有借用 rank $H=4$ 的“单位四重点加孤立零点”结果。这里单点的原 Frobenius 权始终为单位，它不能被改为孤立零点。所有 $q^3$、$p^3$、$p^2$ 厚度都以有限普通身份处理。

## 1. 精确原图和合法的局部规范

引用：

- [原外均值长度五代数与 rank 缺陷](R150-appendix-essential-four-outer-mean-length-five-algebra-and-rank-defects.md)；
- [原完整低梯度](R150-appendix-four-jet-complete-low-gradients-and-projected-quadric.md)；
- [固定 K、单五重原 mean 的维数无关恢复](R150-appendix-essential-four-local-five-unit-rank-five-actual-mean-and-diagonal-curvature-units.md)，只用其第1–2节的原张量与完整向量身份，不移入单五重分支特有的 $p,h$ 单位；
- [原曲线长度三 jet 分类](R150-appendix-classification-of-isotropic-length-three-curve-jets.md)，只用所显示的原 $K$、物理核及曲率系数。

原 mean catalecticant 为三，$\dim\operatorname{ess}(T_3)=4$，mean 在其外。rank $H=5$ 给同一个 $L\in\mathcal A^\times$。准确代数、实际代表及 trace 为
$$
\mathcal A=\mathscr R[\epsilon]/(\epsilon^4)\times\mathscr R,\qquad
X=u/L,\qquad \tau(f)=\nu(L^3f),\qquad \tau1=1.
\tag{1}
$$
在四重块上可取首项为一的局部参数，使
$$
\tau(f_A,f_B)=a(f_A)_0+\kappa(f_A)_3+b f_B,\qquad
a+b=1,\qquad \kappa,b\in\mathscr R^\times.
\tag{2}
$$
没有假定 $a$ 为单位。具体地，若旧参数为 $\delta$，取
$$
\epsilon=\delta+c_2\delta^2+c_3\delta^3,\quad
c_2=-\frac{\tau\delta^2}{2\kappa},\quad
c_3=-\frac{\tau\delta+c_2\tau\delta^2}{\kappa}.
$$
则 $\tau\epsilon=\tau\epsilon^2=0$、$\tau\epsilon^3=\kappa$。这是可逆三角换元，保同一原 $L,\nu,K$ 及所有实际矩。

设 $X_0,X_1,X_2,X_3$ 为相应真实 divided jets，$X_B$ 为单点代表。原对称性与 $K(X(z),X(z))=0$ 给完整五列 Gram
$$
\mathsf G=
\begin{pmatrix}
0&0&p&q&u_0\\
0&-2p&-q&r&u_1\\
p&-q&s&t&u_2\\
q&r&t&v&u_3\\
u_0&u_1&u_2&u_3&0
\end{pmatrix}.
\tag{3}
$$
这些是实际配对，不是自由 Gram。对应的行元素为
$$
\begin{aligned}
T_0&=(p\epsilon^2+q\epsilon^3,\ u_0),\\
T_1&=(-2p\epsilon-q\epsilon^2+r\epsilon^3,\ u_1),\\
T_2&=(p-q\epsilon+s\epsilon^2+t\epsilon^3,\ u_2),\\
T_3&=(q+r\epsilon+t\epsilon^2+v\epsilon^3,\ u_3),\\
T_B&=(u_0+u_1\epsilon+u_2\epsilon^2+u_3\epsilon^3,\ 0).
\end{aligned}
\tag{4}
$$
本篇的 $r,s,t,v$ 是(3)的四重块条目，与其它分拆论文中的同名字母无关。

## 2. 完整原 mean、最高式和二阶式

令
$$
d=\mathsf D1=aT_0+\kappa T_3+bT_B,\qquad
F=\frac12\tau d=a\kappa q+ab u_0+\frac{\kappa^2v}{2}+b\kappa u_3,
$$
$$
(\mathsf Df)=
a f_0T_0+\kappa(f_0T_3+f_1T_2+f_2T_1+f_3T_0)+b f_BT_B,
$$
$$
e=aT_0^2+2\kappa T_0T_3+2\kappa T_1T_2+bT_B^2,\qquad
\mathcal E=e-2\mathsf Dd-2d^2+4Fd.
\tag{5}
$$
六个原 mean 给整个代数元素 $\mathcal E=0$。准确来源与单五重第2节相同：原向量是
$\tau[X(Q-\mathcal E/4)]$，五个实际 jet/value 列和非退化 Frobenius 配对给原左逆；取 trace 后 $Q=0$。这个证明不要求 $a\ne0$，也没有限制原均值方向。记其五个实际系数为 $E_0,E_1,E_2,E_3,E_B$。

原完整中心三次为
$$
P(Z)=\frac12\tau Z^3-\frac32(\tau Z)(\tau Z^2)+(\tau Z)^3.
\tag{6}
$$
若 $Z=(z_0+z_1\epsilon+z_2\epsilon^2+z_3\epsilon^3,\ z_B)$，置
$$
x_Z=z_B-z_0,\qquad m_Z=\kappa z_3+b x_Z.
$$
共同平移不改变(6)，所以完整普通式为
$$
\boxed{
P(Z)=\frac{\kappa}{2}z_1^3-3\kappa m_Zz_1z_2
+m_Z^3-\frac{3b}{2}m_Zx_Z^2+\frac b2x_Z^3.
}
\tag{7}
$$
这是直接有限乘法，保全部 $a=0$、半权及所有局部低系数。

原二阶梯度的完整二次型，由
$N=T_{3,Ky}-F(yy^{\mathsf T}-2H)+4HKH$
和同一实际矩，准确为
$$
\boxed{
N(Z)=\frac12\tau((d-F)Z^2)
-(\tau Z)\tau(dZ)+F(\tau Z)^2+\frac14\tau(Z\mathsf DZ).
}
\tag{8}
$$
例如中心三次的极化项是
$\tau(dZ^2)/2-F\tau Z^2-(\tau Z)\tau(dZ)+2F(\tau Z)^2$；
再加后两原张量即为(8)。因此没有添加新的 mean 或任意参数偏导。

在四重点的同一个真实局部参数中定义
$$
P_j=[z^j]P(G(\cdot,z)),\qquad N_j=[z^j]N(G(\cdot,z)).
\tag{9}
$$
它们分别由原全部最高及十一二阶系数作有限三角运输取得。一般不能把 $P_j,N_j$ 当成任意行的函数值；后文只在 $T_0=0$ 的准确商中使用
$P_3=P(T_1)$、$N_2=N(T_1)$，因为这是实际物理展开的最低阶。

## 3. 固定 K 在 p=q=0 面上的准确两图

本节尚不使用新的配对单位。设四重点有限坐标为 $\zeta$，原 $L_A=L(A)$ 为单位。相同规范参数及单位代表给
$$
p=L_A^{-2}f(\zeta),\qquad
q=L_A^{-2}\{q_0(\zeta)+\gamma f(\zeta)\},
$$
$$
f(\zeta)=\zeta^2(\zeta-2)(\zeta+6),\qquad
q_0(\zeta)=2\zeta(\zeta^2+3\zeta-6).
\tag{10}
$$
$\gamma$ 是同一参数、同一 $L$ 的明确低阶系数组合，未反演它。未取商的普通恒等式是
$$
\boxed{
-32\zeta=
\left(\zeta+\frac{11}3\right)f+
\frac12\left[9-\left(\zeta+\frac{11}3\right)(\zeta+1)\right]q_0.
}
\tag{11}
$$
故 $p=q=0$ 在有限图准确迫 $\zeta=0$，不只迫某个幂为零。

在无穷远坐标 $\alpha=Y/X$，相同计算给
$$
f_\infty=\alpha^2+4\alpha^3-12\alpha^4,\qquad
q_\infty=\alpha+6\alpha^2-24\alpha^3,
$$
以及 $p=L_A^{-2}f_\infty$、$q=L_A^{-2}(q_\infty+\gamma_\infty f_\infty)$。普通返回为
$$
\boxed{
16\alpha=-24(11-36\alpha)f_\infty+
[27-(11-36\alpha)(1-12\alpha)]q_\infty.
}
\tag{12}
$$
因此另一图准确是 $A=\infty$。

在这两个完整条件图中，
$$
\begin{array}{c|c}
A&r=K(X_1,X_3)\\ \hline
0&-32/L_A^2\\
\infty&5/L_A^2
\end{array}
\tag{13}
$$
都是单位。低三角参数和原 $L$ 只给较低 jets；由于 $p=q=0$，这些较低项对(13)没有贡献。

若再加 $u_0=0$，同一个固定物理核给：

| $A$ | 原基点极式 | 精确单点 $B$ | $u_1=K(X_1,X_B)$ |
|---|---|---|---|
| $0$ | $k(0,z)=z^4(5-z)$ | $5$ | $-4000/(L_AL_B)$ |
| $\infty$ | $k(\infty,z)=-(1+z)$ | $-1$ | $5/(L_AL_B)$ |

第一行使用 $A\ne B$ 支付 $z$；$B=\infty$ 时原配对为非零常数，故不在该面。第二行已经含全部允许的单点。两行均是简单线性恢复，故原位置厚度也保留。特别在整个 $p=q=u_0=0$ 面，$\kappa,b,r,u_1$ 均为原单位。

## 4. u0=0 先产生两个必须保留的三次厚度

在准确商 $u_0=0$，有 $T_0=(p\epsilon^2+q\epsilon^3,0)$。由(7)，
$$
\boxed{P_0=\kappa^3q^3\pmod{(u_0)}.}
\tag{14}
$$
这一步只给 $q^3$，不能先把 $q$ 删除。

再取准确商 $u_0=q=0$，则 $T_0=(p\epsilon^2,0)$，
$T_0^2=0$、$\tau T_0=0$，且
$$
\mathsf DT_0=\kappa pT_1,\qquad
\tau(T_0\mathsf DT_0)=-2\kappa^2p^3.
$$
原(8)因此给
$$
\boxed{N_0=-\frac{\kappa^2p^3}{2}\pmod{(u_0,q)}.}
\tag{15}
$$
于是若完整原理想为 $I$，
$$
q^3\in I+(u_0),\qquad p^3\in I+(u_0,q).
\tag{16}
$$
以下先排 $p=q=u_0=0$，随后逐层提升(16)，而不是把这些三次式取根。

## 5. p=q=u0=0 上的全部低式

现在严格在该面工作。为缩短显示，记
$$
u=u_1,\quad z=u_2,\quad w=u_3,\quad
d_1=\kappa r+bu,\quad d_2=\kappa t+bz,\quad
d_3=\kappa v+bw,\quad Y=\kappa w.
$$
第3节已经支付 $\kappa,b,r,u$；没有支付 $z,w,t,v$。
由(5)，
$$
d_A=d_1\epsilon+d_2\epsilon^2+d_3\epsilon^3,\qquad
d_B=\kappa w,\qquad F=\frac{\kappa^2v}{2}+b\kappa w.
\tag{17}
$$
所需的原 mean 全项为
$$
\begin{aligned}
E_1={}&4Fd_1-2b\kappa wu,\\
E_B={}&2\kappa[uz-d_1z-d_2u]-2\kappa^2w^2+4F\kappa w,\\
E_3={}&2buz-2\kappa d_1t-2\kappa d_2r-2b\kappa w^2
       -4d_1d_2+4Fd_3.
\end{aligned}
\tag{18}
$$
例如 $e_A=bu^2\epsilon^2+2buz\epsilon^3$、$e_B=2\kappa uz$，
而
$$
(\mathsf Dd)_A=
b\kappa wu\,\epsilon+
(\kappa d_1s+b\kappa wz)\epsilon^2+
(\kappa d_1t+\kappa d_2r+b\kappa w^2)\epsilon^3.
$$
这直接核对(18)而不删其它原 mean。

此面 $T_0=0$，故由真实物理最低阶，
$$
P_3=P(T_1),\qquad N_2=N(T_1),\qquad T_1=(r\epsilon^3,u).
$$
置
$$
x=\frac{d_1}{u},\qquad c=\frac{\kappa r}{u}=x-b,
$$
则 $c$ 为已付单位。完整(7)、(8)给
$$
\boxed{
P_3=\frac{u^3}{2}f,\quad f=2x^3-3bx+b,
}
\tag{19}
$$
$$
N_2=\frac b2(Y-F)u^2-bYu\,d_1+Fd_1^2.
\tag{20}
$$
这里 $\tau(T_1\mathsf DT_1)=0$，因为
$\mathsf DT_1=buT_B$ 且 $\tau(T_1T_B)=0$，所以(20)确实含完整二阶原式。

## 6. 普通单位 g 与整幅 Gram 的矛盾

令
$$
g=b-2x+2x^2.
$$
以下完整恒等式不需除 $x$ 或 $2x-1$：
$$
\boxed{2c^2=xf+g(2g-5x^2+3x).}
\tag{21}
$$
因此定义
$$
g^\dagger=\frac{2g-5x^2+3x}{2c^2}
$$
即有
$$
gg^\dagger=1-\frac{xf}{2c^2}.
\tag{22}
$$
$g$ 在原条件商中为单位，其逆只使用第3节已付的 $c$。

定义两个真实原组合
$$
A_1=\frac{E_1}{2u}=2Fx-bY,\qquad
B_1=-\frac{2}{bu^2}\left(N_2-\frac{d_1E_1}{4}\right)
=F+(x-1)Y.
$$
由(18)、(20)，
$$
\boxed{gY=2xB_1-A_1.}
\tag{23}
$$
更明确地，
$$
Y=g^\dagger(2xB_1-A_1)+\frac{xf}{2c^2}Y
$$
是普通来源。再由
$$
F=B_1-(x-1)Y,\qquad
w=Y/\kappa,\qquad v=2(F-bY)/\kappa^2
\tag{24}
$$
知 $F,w,v$ 全部属于这一面上的原理想。

为了不把(18)模项遗漏，设
$$
\bar E_B=E_B+2\kappa^2w^2-4F\kappa w,\qquad
L_B=-\frac{\bar E_B}{2\kappa u}=d_2-(1-x)z,
$$
$$
\bar E_3=E_3+2b\kappa w^2-4Fd_3.
$$
这些仍是原来源加上已返的 $F,w,v$ 倍。完整展开给
$$
\boxed{\bar E_3=4ugz+2u(b-4x)L_B.}
\tag{25}
$$
故同(22)，
$$
z=\frac{g^\dagger}{4u}\{\bar E_3-2u(b-4x)L_B\}
  +\frac{xf}{2c^2}z
$$
也是普通原来源；继而
$$
d_2=(1-x)z+L_B,\qquad t=(d_2-bz)/\kappa
\tag{26}
$$
返 $t=0$，全部过程没有反演 $z,w,t,v$。

现在(3)首行全零，余下四乘四矩阵为
$$
M=\begin{pmatrix}
0&0&r&u\\
0&s&t&z\\
r&t&v&w\\
u&z&w&0
\end{pmatrix}.
\tag{27}
$$
实际五个支撑 jets 在原六维非退化 $K$ 中独立，故限制 Gram 的四阶子式生成单位理想。在本首行零面，这等价于 $\det M$ 为单位。

这里还有直接保物理来源的证明：用同一实际第四阶 jet $X_4$ 补成六列
$\mathsf U=(X_0,X_1,X_2,X_3,X_B,X_4)$。
这是 $5A+B$ 的真实 confluent Vandermonde，故在原不同支撑与 $L_A,L_B$ 单位图上 $\det\mathsf U$ 为单位。首行除最后的 $h_4=K(X_0,X_4)$ 外全零，直接 Laplace 展开给
$$
(\det\mathsf U)^2\det K=-h_4^2\det M.
\tag{28}
$$
$\det K=-25600$ 为非零常数，所以 $\det M$ 是普通单位。补列只用于实际线性代数，没有添加该列的 mean 或最高条件。

另一方面，(24)–(26)已原样返回 $w=v=z=t=0$；此时(27)秩至多三，且 $\det M=0$。有限逐变量差商给
$\det M\in(w,v,z,t)$，所以用其原单位逆得到
$$
\boxed{1\in I+(u_0,q,p).}
\tag{29}
$$
这不是只在几何点使用秩：所用单位及每个被消去条目都有上面的普通来源。

## 7. 两次有限三阶提升，支付真实基点配对

令 $J_1=I+(u_0,q)$。由(16)，$p^3\in J_1$；由(29)，可写
$1=A+pB$，其中 $A\in J_1$。固定有限身份
$$
1=A(1+pB+p^2B^2)+p^3B^3
\tag{30}
$$
给 $1\in J_1$。

再令 $J_0=I+(u_0)$。由(16)有 $q^3\in J_0$，由上一段有
$1=A'+qB'$ 且 $A'\in J_0$。同一个三阶身份给 $1\in J_0$。因此
$$
\boxed{u_0=K(X_A,X_B)\in(\mathscr R/I)^\times.}
\tag{31}
$$
原位置恢复(11)、(12)和第3节的单点线性恢复，其所有未取商误差都通过有限差幂回原 $p,q,u_0$；(30)正是处理这些条件面与幂零厚度的固定提升。没有把 $q^3=0$ 或 $p^3=0$ 直接改为 $q=0$ 或 $p=0$。

## 8. 原基点均值与两个完整线性单位

现在才使用新付的 $u_0$。令
$$
m_0=d(A)=\kappa q+bu_0,\qquad x=\frac{m_0}{u_0}.
\tag{32}
$$
这一节的 $x$ 与第5节的条件面变量分别定义；不把那里已关闭面上的 $r,u_1,c$ 单位搬到一般图。

由完整(7)，无需任何其它恢复就有
$$
P_0=\frac{u_0^3}{2}f,\qquad f=2x^3-3bx+b.
\tag{33}
$$
由于 $b$ 为旧 Frobenius 单位，
$$
x\,\frac{3b-2x^2}{b}=1-\frac fb.
\tag{34}
$$
故 $x$ 为原单位，继而原 $m_0=u_0x$ 为单位。又有
$$
b(3x-1)=2x^3-f,
\tag{35}
$$
从而 $3x-1$ 也为单位。这些均是同一个原 $P_0$ 的普通返回。

再由(7)对真实第一物理系数展开，得
$$
\boxed{
\begin{aligned}
P_1={}&6\kappa u_0x\,p^2
+\frac32\kappa u_0^2(2x^2-b)r\\
&+\frac32b u_0^2(2x^2-2x+a)u_1.
\end{aligned}}
\tag{36}
$$
这不是对某个自由参数取偏导：代入的方向恰是原 $T_1$，而且未删其单点分量 $u_1$。

考虑整个准确面 $2x-1=0$。由(33)有 $b=1/2$，从(32)得 $q=0$。于是
$$
P_1=3\kappa u_0p^2
\quad\bmod(I,2x-1).
\tag{37}
$$
所以这里必须保 $p^2$ 厚度。

再加 $p=0$ 时，第3节的两图付 $r$ 为单位，且 $a=b=1/2$。此时把
$m_Z=x_Z/2+\kappa z_3$ 代(7)，其不含 $z_1,z_2$ 的部分准确是
$$
(\kappa z_3)^2(\kappa z_3+3x_Z/2).
$$
实际局部曲线上 $z_3=rz+O(z^2)$，$x_Z=u_0+O(z)$；
另 $z_1=O(z^3)$、$z_2=O(z^2)$，所以其它两项不贡献二次系数。因此
$$
\boxed{P_2=\frac32\kappa^2u_0r^2
\quad\bmod(I,2x-1,p).}
\tag{38}
$$
这是单位，完整排空该面。把 $1=A+pB$ 与(37)的 $p^2$ 用
$1=A(1+pB)+p^2B^2$ 合成，准确得到
$$
\boxed{2x-1\in(\mathscr R/I)^\times.}
\tag{39}
$$
没有选择二次根，也没有丢掉(37)的双重厚度。

## 9. 原 q=0 的准确余面，不误报整 4+1 排空

定义(32)另给完整身份
$$
\boxed{
f=(3x-1)\frac{\kappa q}{u_0}
+x(2x-1)(x-1).
}
\tag{40}
$$
因此在 $q=0$ 商内，由已付 $x,2x-1$ 得
$$
x=b=1,\qquad a=0.
\tag{41}
$$
此处 $a=0$ 不损害四重块 Frobenius 非退化性，因为它的 top $\kappa$ 仍为单位。

若在此面再加 $p=0$，第3节付 $r$ 为单位，而(36)变成单位
$3\kappa u_0^2r/2$。所以
$$
1\in I+(q,p).
\tag{42}
$$
特别原四重点 $A=0$ 或 $A=\infty$ 均已排除，因为这两个真实位置有 $p=q=0$。其它曲率零点 $2,-6$ 没有因此删除。

在仍未排空的整个 $q=0$ 面，现在才可合法支付 $p$。完整(36)给
$$
\boxed{
r=-\frac{4p^2}{u_0},\qquad
P_1=\frac32\kappa u_0^2\left(r+\frac{4p^2}{u_0}\right)
\quad\bmod(I,q).
}
\tag{43}
$$
(41)、(43)只是准确的新剩余接口。$q$ 在一般图尚未付单位；本篇也没有把(43)用于 $q\ne0$，或把 $p$ 的条件逆移到整图。

所有后续必须继续施加同一真实核的完整 $P,N,\mathcal E$、位置、尺度、rank 和 essential 条件。准确 rank $H=5$ 的整个 $4+1$ 分支及其余长度五分拆仍未由本篇排空。全文没有执行任何数学程序或重新运行任何旧来源。
